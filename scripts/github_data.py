"""
Live GitHub data for the Sfrank1e profile README.

- Contribution calendar: parsed from the public page github.com/users/<user>/contributions
  (same numbers as the profile graph, including private contributions if the profile shows them).
- Repos and languages: GitHub REST API (uses GITHUB_TOKEN when present, works without it).

Successful fetches are cached to assets/data.json so a failed run still builds from the last good data.
"""

from __future__ import annotations

import json
import math
import os
import re
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "Sfrank1e")
ORGS = ["nghich-ngom-lung-tung", "Catholic-Pilgrimage"]
THESIS_ORG = "Catholic-Pilgrimage"
STATS_TOKEN = os.environ.get("STATS_TOKEN", "").strip()
PUBLIC_TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
TOKEN = STATS_TOKEN or PUBLIC_TOKEN
CACHE = Path(__file__).resolve().parent.parent / "assets" / "data.json"
EXCLUDED_LANGS = {
    "HTML",
    "CSS",
    "SCSS",
    "Less",
    "EJS",
    "Dockerfile",
    "Makefile",
    "Batchfile",
    "Procfile",
}


def _get_with_token(url: str, api: bool = False, token: str = "") -> bytes:
    headers = {"User-Agent": "Sfrank1e-profile-builder"}
    if api:
        headers["Accept"] = "application/vnd.github+json"
        if token:
            headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read()


def _get(url: str, api: bool = False) -> bytes:
    if not api:
        return _get_with_token(url, api=False)
    # Try primary token first; if a fine-grained user PAT returns 403 on org public endpoints,
    # fall back cleanly to GITHUB_TOKEN (in Actions) or unauthenticated public REST!
    tokens_to_try: list[str] = []
    if STATS_TOKEN:
        tokens_to_try.append(STATS_TOKEN)
    if PUBLIC_TOKEN and PUBLIC_TOKEN not in tokens_to_try:
        tokens_to_try.append(PUBLIC_TOKEN)
    tokens_to_try.append("")

    last_exc: Exception | None = None
    for tok in tokens_to_try:
        try:
            return _get_with_token(url, api=True, token=tok)
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code in (401, 403) and tok != "":
                continue
            raise
    if last_exc:
        raise last_exc
    return _get_with_token(url, api=True, token="")


def _api(path: str):
    return json.loads(_get(f"https://api.github.com{path}", api=True).decode("utf-8"))


def fetch_calendar(user: str) -> dict:
    html = _get(f"https://github.com/users/{user}/contributions").decode("utf-8")

    total_match = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    total = int(total_match.group(1).replace(",", "")) if total_match else 0

    tips: dict[str, int] = {}
    for tip_for, text in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)</tool-tip>', html):
        m = re.search(r"(\d+)\s+contribution", text)
        tips[tip_for] = int(m.group(1)) if m else 0

    days = []
    for td in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        d = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', td)
        lvl = re.search(r'data-level="(\d)"', td)
        cid = re.search(r'\bid="([^"]+)"', td)
        if not d:
            continue
        days.append(
            {
                "date": d.group(1),
                "level": int(lvl.group(1)) if lvl else 0,
                "count": tips.get(cid.group(1), 0) if cid else 0,
            }
        )
    days.sort(key=lambda x: x["date"])
    return {"total": total, "days": days}


def fetch_yearly_totals(user: str, cached_years: dict | None = None) -> dict[str, int]:
    """
    Fetch yearly contribution totals from 2023..current_year.
    Completed past years are cached permanently; current year refreshes every run!
    """
    cur_year = datetime.now(timezone.utc).year
    out: dict[str, int] = dict(cached_years or {})
    for yr in range(2023, cur_year + 1):
        key = str(yr)
        if yr < cur_year and key in out and out[key] > 0:
            continue
        url = f"https://github.com/users/{user}/contributions?from={yr}-01-01&to={yr}-12-31"
        html = _get(url).decode("utf-8")
        m = re.search(r"([\d,]+)\s+contributions?\s+in\s+" + key, html)
        if m:
            out[key] = int(m.group(1).replace(",", ""))
        elif key not in out:
            out[key] = 0
    return out


def fetch_pr_count(user: str) -> int:
    data = _api(f"/search/issues?q=author:{user}+type:pr&per_page=1")
    return int(data.get("total_count") or 0)


def monthly_breakdown(days: list[dict]) -> list[tuple[str, int]]:
    """Aggregate rolling 12-month days into the 12 chronological month buckets."""
    buckets: dict[str, int] = {}
    order: list[str] = []
    for d in days:
        ym = d["date"][:7]  # YYYY-MM
        if ym not in buckets:
            buckets[ym] = 0
            order.append(ym)
        buckets[ym] += int(d["count"])
    recent_12 = order[-12:]
    abbr = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return [(abbr[int(ym.split("-")[1])], buckets[ym]) for ym in recent_12]


def calendar_stats(days: list[dict]) -> dict:
    counts = [d["count"] for d in days]
    best = max(days, key=lambda d: d["count"]) if days else {"date": "", "count": 0}

    # Current streak, GitHub style: today may still be empty
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["count"] == 0:
        idx -= 1
    streak_end = days[idx]["date"] if idx >= 0 and days[idx]["count"] > 0 else ""
    streak_start = streak_end
    while idx >= 0 and days[idx]["count"] > 0:
        streak_start = days[idx]["date"]
        current += 1
        idx -= 1

    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)

    return {
        "best_date": best["date"],
        "best_count": best["count"],
        "current_streak": current,
        "streak_start": streak_start,
        "streak_end": streak_end,
        "longest_streak": longest,
        "active_days": sum(1 for c in counts if c > 0),
    }


def _collect_repos() -> tuple[list[dict], list[str], str]:
    """
    Return (public_showcase_repos, language_scan_full_names, lang_scope).
    - When STATS_TOKEN is provided, scans private + public repos via /user/repos while
      keeping private repository names strictly out of public_showcase_repos / data.json.
    - Otherwise scans all public repos (including Sfrank1e/Sfrank1e Python scripts) + ORGS.
    """
    allowed_owners = {USERNAME.lower(), *(o.lower() for o in ORGS)}
    seen: dict[str, dict] = {}
    if STATS_TOKEN:
        lang_scope = "ALL REPOS"
        for page in range(1, 4):
            batch = list(
                _api(
                    f"/user/repos?affiliation=owner,organization_member&visibility=all&per_page=100&page={page}"
                )
            )
            for r in batch:
                owner_login = (r.get("owner") or {}).get("login", "").lower()
                if owner_login in allowed_owners:
                    seen[r["full_name"].lower()] = r
            if len(batch) < 100:
                break
        for org in ORGS:
            try:
                for r in _api(f"/orgs/{org}/repos?per_page=100&type=all"):
                    seen.setdefault(r["full_name"].lower(), r)
            except Exception:
                try:
                    for r in _api(f"/orgs/{org}/repos?per_page=100&type=public"):
                        seen.setdefault(r["full_name"].lower(), r)
                except Exception as exc:
                    print("org fetch failed:", org, exc)
    else:
        lang_scope = "PUBLIC"
        for r in _api(f"/users/{USERNAME}/repos?per_page=100&type=owner"):
            seen[r["full_name"].lower()] = r
        for org in ORGS:
            try:
                for r in _api(f"/orgs/{org}/repos?per_page=100&type=public"):
                    seen.setdefault(r["full_name"].lower(), r)
            except Exception as exc:
                print("org fetch failed:", org, exc)

    public_keep: list[dict] = []
    lang_scan: list[str] = []
    profile_repo_key = f"{USERNAME}/{USERNAME}".lower()

    for key, r in seen.items():
        if r.get("fork") or r.get("archived"):
            continue
        lang_scan.append(r["full_name"])
        if r.get("private") or key == profile_repo_key:
            continue
        public_keep.append(
            {
                "full_name": r["full_name"],
                "name": r["name"],
                "owner": r["owner"]["login"],
                "description": r.get("description") or "",
                "language": r.get("language") or "",
                "stars": int(r.get("stargazers_count") or 0),
                "pushed_at": r.get("pushed_at") or "",
                "url": r.get("html_url") or "",
            }
        )
    return public_keep, lang_scan, lang_scope


def _weights_from_raw_bytes(raw_bytes: dict[str, int]) -> dict[str, float]:
    return {
        name: round(math.sqrt(int(size)), 2)
        for name, size in raw_bytes.items()
        if name not in EXCLUDED_LANGS and int(size) > 0
    }


def fetch_repos_and_languages(cached: dict | None = None) -> dict:
    repos, lang_scan, lang_scope = _collect_repos()
    lang_bytes: dict[str, int] = {}
    lang_weights: dict[str, float] = {}
    complete_langs = True

    for full_name in lang_scan:
        try:
            for name, size in _api(f"/repos/{full_name}/languages").items():
                sz = int(size)
                if sz <= 0:
                    continue
                lang_bytes[name] = lang_bytes.get(name, 0) + sz
                if name not in EXCLUDED_LANGS:
                    lang_weights[name] = lang_weights.get(name, 0.0) + math.sqrt(sz)
        except Exception as exc:
            print("languages failed:", full_name, exc)
            complete_langs = False

    repos.sort(key=lambda r: r["pushed_at"], reverse=True)
    out: dict = {"repos": repos}
    if not STATS_TOKEN and cached and cached.get("lang_scope") == "ALL REPOS" and cached.get("language_weights"):
        out["languages"] = cached["languages"]
        out["language_weights"] = cached["language_weights"]
        out["lang_scope"] = "ALL REPOS"
    elif complete_langs and lang_bytes:
        out["languages"] = lang_bytes
        out["language_weights"] = {k: round(v, 2) for k, v in lang_weights.items()}
        out["lang_scope"] = lang_scope
    elif cached and cached.get("languages"):
        # Local rate-limit fallback: preserve cached bytes + include local Sfrank1e/Sfrank1e Python scripts
        merged = dict(cached["languages"])
        local_py = sum(p.stat().st_size for p in Path(__file__).resolve().parent.glob("*.py"))
        if merged.get("Python", 0) < 602273 + local_py:
            merged["Python"] = 602273 + local_py
        out["languages"] = merged
        out["language_weights"] = cached.get("language_weights") or _weights_from_raw_bytes(merged)
        out["lang_scope"] = cached.get("lang_scope", "PUBLIC")
    return out


def load_data() -> dict:
    """Fetch everything live; fall back to the cached copy for any part that fails."""
    cached = {}
    if CACHE.exists():
        cached = json.loads(CACHE.read_text(encoding="utf-8"))

    data = dict(cached)
    try:
        cal = fetch_calendar(USERNAME)
        if cal["days"]:
            data["calendar"] = cal
            data["stats"] = calendar_stats(cal["days"])
            data["monthly"] = monthly_breakdown(cal["days"])
    except Exception as exc:
        print("calendar fetch failed, using cache:", exc)

    try:
        data["yearly"] = fetch_yearly_totals(USERNAME, data.get("yearly"))
    except Exception as exc:
        print("yearly fetch failed, using cache:", exc)

    try:
        data["pr_count"] = fetch_pr_count(USERNAME)
    except Exception as exc:
        print("pr count failed, using cache:", exc)

    try:
        data.update(fetch_repos_and_languages(data))
    except Exception as exc:
        print("repo fetch failed, using cache:", exc)
        if "languages" in data and "language_weights" not in data:
            merged = dict(data["languages"])
            local_py = sum(p.stat().st_size for p in Path(__file__).resolve().parent.glob("*.py"))
            merged["Python"] = max(merged.get("Python", 0), 602273 + local_py)
            data["languages"] = merged
            data["language_weights"] = _weights_from_raw_bytes(merged)
            data["lang_scope"] = data.get("lang_scope", "PUBLIC")

    if "calendar" not in data:
        raise SystemExit("No contribution data available (live fetch failed and no cache).")

    data["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return data


def short_date(iso: str, ref_year: int | None = None) -> str:
    """'2026-10-28' or ISO datetime -> 'Oct 28' (adds year when different from ref_year)."""
    if not iso:
        return ""
    d = date.fromisoformat(iso[:10])
    ref = ref_year or date.today().year
    return d.strftime("%b %d").replace(" 0", " ") + ("" if d.year == ref else f", {d.year}")


if __name__ == "__main__":
    out = load_data()
    print("total:", out["calendar"]["total"], "| stats:", out["stats"])
    print("repos:", [r["full_name"] for r in out.get("repos", [])])
    print("languages:", out.get("languages"))
