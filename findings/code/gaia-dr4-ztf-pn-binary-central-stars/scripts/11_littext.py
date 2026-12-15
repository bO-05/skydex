"""Turn saved arXiv HTML into plain text (unicode minus -> '-') and grep it for patterns.
Usage: uv run python -I scripts/11_littext.py <dir> <regex> [context chars]
"""
import re, sys, html
from pathlib import Path
d, pat = Path(sys.argv[1]), re.compile(sys.argv[2], re.I)
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 80
for f in sorted(d.glob("*.html")):
    s = f.read_text(encoding="utf-8", errors="replace")
    s = re.sub(r"<(script|style|annotation)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = s.replace("−", "-").replace("–", "-").replace("‐", "-").replace(" ", " ")
    s = re.sub(r"\s+", " ", s)
    (d / (f.stem + ".txt")).write_text(s, encoding="utf-8")
    hits = [m.start() for m in pat.finditer(s)]
    print(f"== {f.name}: {len(hits)} hits")
    for h in hits[:12]:
        print("   ...", s[max(0, h - ctx): h + ctx].encode("ascii", "replace").decode())
