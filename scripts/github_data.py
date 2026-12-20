"""
Live GitHub data for the Sfrank1e profile README.

- Contribution calendar: parsed from the public page github.com/users/<user>/contributions
  (same numbers as the profile graph, including private contributions if the profile shows them).
- Repos and languages: GitHub REST API (uses GITHUB_TOKEN when present, works without it).

Successful fetches are cached to assets/data.json so a failed run still builds from the last good data.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "Sfrank1e")
ORGS = ["nghich-ngom-lung-tung", "Catholic-Pilgrimage"]
THESIS_ORG = "Catholic-Pilgrimage"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
CACHE = Path(__file__).resolve().parent.parent / "assets" / "data.json"


def _get(url: str, api: bool = False) -> bytes:
    headers = {"User-Agent": "Sfrank1e-profile-builder"}
    if api:
        headers["Accept"] = "application/vnd.github+json"
        if TOKEN:
            headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read()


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


def _public_repos() -> list[dict]:
    repos = list(_api(f"/users/{USERNAME}/repos?per_page=100&type=owner"))
    for org in ORGS:
        try:
            repos += list(_api(f"/orgs/{org}/repos?per_page=100&type=public"))
        except Exception as exc:  # org may hide repos
            print("org fetch failed:", org, exc)
    keep = []
    for r in repos:
        if r.get("fork") or r.get("archived") or r.get("private"):
            continue
        if r["full_name"].lower() == f"{USERNAME}/{USERNAME}".lower():
            continue
        keep.append(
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
    return keep


def fetch_repos_and_languages() -> dict:
    repos = _public_repos()
    lang_bytes: dict[str, int] = {}
    complete_langs = True
    for r in repos:
        try:
            for name, size in _api(f"/repos/{r['full_name']}/languages").items():
                lang_bytes[name] = lang_bytes.get(name, 0) + int(size)
        except Exception as exc:
            print("languages failed:", r["full_name"], exc)
            complete_langs = False
    repos.sort(key=lambda r: r["pushed_at"], reverse=True)
    out: dict = {"repos": repos}
    if complete_langs and lang_bytes:
        out["languages"] = lang_bytes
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
        data.update(fetch_repos_and_languages())
    except Exception as exc:
        print("repo fetch failed, using cache:", exc)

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
