# Stock Logo Library — copyright-safe ticker badges (SVG) for stock dashboards, watchlists and finance UIs. No brand logos bundled.

Generate a clean letter badge for any stock ticker, with a stable color derived
from the ticker itself. Same ticker, same color, every time — in JavaScript or Python,
zero dependencies.

**Why letter badges instead of company logos?** Company logos are trademarks.
Redistributing them without a licence is a copyright risk, so this library ships
none. If you hold rights to real logos, drop them in your own folder and use these
badges as the fallback for tickers you have no logo for.

## Quick start

JavaScript (browser or Node, ES module):

```js
import { tickerBadgeSvg, tickerColor } from "./badge.js";
const svg = tickerBadgeSvg("NVDA");        // 64x64 SVG string
const color = tickerColor("NVDA");         // stable hsl() color
```

Python (standard library only):

```bash
python3 badge.py AAPL MSFT NVDA --out examples
# writes examples/AAPL.svg, examples/MSFT.svg, examples/NVDA.svg
```

Open `index.html` through any static server to see all 100 sample tickers rendered.

## What's inside

- `badge.js` — `tickerBadgeSvg()` + `tickerColor()`, no dependencies
- `badge.py` — same generator for Python, plus a small CLI
- `tickers.json` — 100 sample ticker symbols (symbols only, no logos, no prices)
- `examples/` — a few pre-generated SVG badges
- `index.html` — demo grid of all 100 badges

## Using your own licensed logos

Keep your logo files outside this repo, map ticker → file in your app, and fall
back to `tickerBadgeSvg(ticker)` when a logo is missing or fails to load. That way
the UI never shows a broken image and never ships a logo you have no right to share.

## Topics

stocks · ticker · badge · svg · finance · vietnam

Built by [Sepxo Labs](https://sepxolabs.com/) — see the badges in context on
[Wall Street Radar](https://wsr-preview.sepxolabs.com/), our US-market dashboard.
MIT licensed; the badges you generate are yours to use.
