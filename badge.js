// Copyright-safe stock ticker badges: deterministic letter badges, no brand logos.
export function tickerColor(ticker) {
  const t = String(ticker).trim().toUpperCase();
  let h = 0;
  for (let i = 0; i < t.length; i++) h = (h * 31 + t.charCodeAt(i)) >>> 0;
  return `hsl(${h % 360} 62% 42%)`;
}
export function tickerBadgeSvg(ticker, size = 64) {
  const t = String(ticker).trim().toUpperCase().replace(/[^A-Z0-9.]/g, "").slice(0, 5) || "?";
  const font = t.length <= 2 ? 26 : t.length === 3 ? 21 : t.length === 4 ? 17 : 14;
  const esc = t.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 64 64" role="img" aria-label="${esc}"><rect width="64" height="64" rx="14" fill="${tickerColor(t)}"/><text x="32" y="33" text-anchor="middle" dominant-baseline="middle" font-family="system-ui,Arial,sans-serif" font-size="${font}" font-weight="700" fill="#fff">${esc}</text></svg>`;
}
if (typeof module !== "undefined") module.exports = { tickerColor, tickerBadgeSvg };
