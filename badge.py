"""Copyright-safe stock ticker badges: deterministic letter badges, no brand logos.
Usage: python3 badge.py AAPL MSFT NVDA --out examples
"""
import argparse, os

def ticker_color(ticker: str) -> str:
    t = ticker.strip().upper()
    h = 0
    for ch in t:
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    return f"hsl({h % 360} 62% 42%)"

def ticker_badge_svg(ticker: str, size: int = 64) -> str:
    t = "".join(c for c in ticker.strip().upper() if c.isalnum() or c == ".")[:5] or "?"
    font = 26 if len(t) <= 2 else 21 if len(t) == 3 else 17 if len(t) == 4 else 14
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 64 64" role="img" aria-label="{t}">'
            f'<rect width="64" height="64" rx="14" fill="{ticker_color(t)}"/>'
            f'<text x="32" y="33" text-anchor="middle" dominant-baseline="middle" '
            f'font-family="system-ui,Arial,sans-serif" font-size="{font}" '
            f'font-weight="700" fill="#fff">{t}</text></svg>')

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Generate ticker letter badges as SVG")
    p.add_argument("tickers", nargs="+")
    p.add_argument("--out", default="examples")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for t in a.tickers:
        path = os.path.join(a.out, t.upper() + ".svg")
        open(path, "w").write(ticker_badge_svg(t))
        print(path)
