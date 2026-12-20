const fs = require("fs");
const path = require("path");

const FONT_MONO =
  "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace";

function buildReelTexts(values, x, fill) {
  return values
    .map(
      (val, idx) =>
        `<text x="${x}" y="${(16.2 + idx * 18).toFixed(1)}" text-anchor="middle" font-family="${FONT_MONO}" font-size="10.5" font-weight="800" fill="${fill}">${val}</text>`
    )
    .join("");
}

function getVietnamClockMarkup() {
  // Vietnam is UTC+7 year-round (no DST)
  const vn = new Date(Date.now() + 7 * 60 * 60 * 1000);
  const h = vn.getUTCHours();
  const m = vn.getUTCMinutes();
  const s = vn.getUTCSeconds();

  const delayS1 = s % 10;
  const delayS10 = s;
  const delayM1 = (m % 10) * 60 + s;
  const delayM10 = m * 60 + s;
  const delayHr = h * 3600 + m * 60 + s;

  // Accent shifts subtly by Ho Chi Minh City time of day
  let accent = "#facc15"; // late night / night owl (23:00 - 05:59)
  if (h >= 6 && h < 18) {
    accent = "#34d399"; // daytime active
  } else if (h >= 18 && h < 23) {
    accent = "#38bdf8"; // evening build
  }

  const hours = Array.from({ length: 24 }, (_, i) =>
    String(i).padStart(2, "0")
  );
  const digits6 = ["0", "1", "2", "3", "4", "5"];
  const digits10 = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"];

  const clockCss = `
    @keyframes clkReel10 { from { transform: translateY(0px); } to { transform: translateY(-180px); } }
    @keyframes clkReel6 { from { transform: translateY(0px); } to { transform: translateY(-108px); } }
    @keyframes clkReel24 { from { transform: translateY(0px); } to { transform: translateY(-432px); } }
    @keyframes clkColon { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0.25; } }
    .clk-s1 { animation: clkReel10 10s steps(10, end) infinite; animation-delay: -${delayS1}s; }
    .clk-s10 { animation: clkReel6 60s steps(6, end) infinite; animation-delay: -${delayS10}s; }
    .clk-m1 { animation: clkReel10 600s steps(10, end) infinite; animation-delay: -${delayM1}s; }
    .clk-m10 { animation: clkReel6 3600s steps(6, end) infinite; animation-delay: -${delayM10}s; }
    .clk-hr { animation: clkReel24 86400s steps(24, end) infinite; animation-delay: -${delayHr}s; }
    .clk-colon { animation: clkColon 1s linear infinite; }
  `;

  const clockPill = `<!-- LIVE_CLOCK_START -->
    <g transform="translate(292, 26)">
      <defs>
        <clipPath id="clkClip"><rect x="23" y="4" width="66" height="17"/></clipPath>
      </defs>
      <rect width="124" height="25" rx="12.5" fill="rgba(15,23,42,0.78)" stroke="rgba(56,189,248,0.42)" stroke-width="1"/>
      <circle cx="14.5" cy="12.5" r="5" fill="none" stroke="${accent}" stroke-width="1.35"/>
      <path d="M 14.5 9.6 L 14.5 12.5 L 16.8 13.8" fill="none" stroke="${accent}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>
      <g clip-path="url(#clkClip)">
        <g class="clk-hr">${buildReelTexts(hours, 33.5, "#f8fafc")}</g>
        <text class="clk-colon" x="45.0" y="15.8" text-anchor="middle" font-family="${FONT_MONO}" font-size="10.5" font-weight="900" fill="${accent}">:</text>
        <g class="clk-m10">${buildReelTexts(digits6, 51.5, "#f8fafc")}</g>
        <g class="clk-m1">${buildReelTexts(digits10, 58.8, "#f8fafc")}</g>
        <text class="clk-colon" x="65.2" y="15.8" text-anchor="middle" font-family="${FONT_MONO}" font-size="10.5" font-weight="900" fill="${accent}">:</text>
        <g class="clk-s10">${buildReelTexts(digits6, 71.7, "#cbd5e1")}</g>
        <g class="clk-s1">${buildReelTexts(digits10, 79.0, "#cbd5e1")}</g>
      </g>
      <text x="93" y="15.8" font-family="${FONT_MONO}" font-size="9.2" font-weight="800" letter-spacing="0.9" fill="${accent}">ICT</text>
    </g>
    <!-- LIVE_CLOCK_END -->`;

  return { clockCss, clockPill };
}

let cachedTemplate = null;

function loadHeroTemplate() {
  if (!cachedTemplate) {
    const svgPath = path.join(process.cwd(), "assets", "hero-cinema.svg");
    cachedTemplate = fs.readFileSync(svgPath, "utf8");
  }
  return cachedTemplate;
}

module.exports = (req, res) => {
  try {
    const baseSvg = loadHeroTemplate();
    const { clockCss, clockPill } = getVietnamClockMarkup();

    const withStyle = baseSvg.replace("</style>", `${clockCss}\n  </style>`);
    const finalSvg = withStyle.replace(
      /<!-- LIVE_CLOCK_START -->[\s\S]*?<!-- LIVE_CLOCK_END -->/,
      clockPill
    );

    res.setHeader("Content-Type", "image/svg+xml; charset=utf-8");
    res.setHeader(
      "Cache-Control",
      "no-store, no-cache, must-revalidate, proxy-revalidate, max-age=0"
    );
    res.setHeader("CDN-Cache-Control", "no-store");
    res.setHeader("Vercel-CDN-Cache-Control", "no-store");
    res.setHeader("Pragma", "no-cache");
    res.setHeader("Expires", "0");
    res.status(200).send(finalSvg);
  } catch (err) {
    res.status(500).send(`Hero SVG error: ${err.message}`);
  }
};
