"""Fresh 30 arcsec match. Run python3 -I -B skydex_cone_j140953.py CLONE.
Scan tracked files only, with the original extraction scope and cap. Also check aliases in full Markdown.
Requires git (read-only inventory) and the Python standard library.
"""
import csv
import math
from pathlib import Path
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone

ROOT = Path(sys.argv[1])
TARGET = 212.474365, 29.543761
ALIASES = ("J140953", "J1409+29", "1409+29", "F1410-6183", "KISS F1410",
           "KISSR 468", "KISSR468", "KISSB 154", "1453089278503345152")
RA = {"ra", "ra_deg", "raj2000", "ra_icrs", "radeg", "ra_j2000", "ra (deg)"}
DEC = {"dec", "dec_deg", "dej2000", "de_icrs", "decdeg", "dec_j2000", "dec (deg)", "decl"}
counts = Counter()

def git(*args):
    result = subprocess.run(["git", "--no-optional-locks", *args], cwd=ROOT, capture_output=True)
    if result.returncode:
        sys.exit("ERROR git " + args[0] + ": " + result.stderr.decode(errors="replace"))
    return result.stdout.decode()

def match(ra, dec, file, row):
    try:
        ra, dec = float(ra), float(dec)
        if not (0 <= ra <= 360 and -90 <= dec <= 90):
            raise ValueError
    except ValueError:
        counts["invalid_pairs"] += 1
        return
    counts[file.suffix + "_positions"] += 1
    d1, d2, delta = map(math.radians, (dec, TARGET[1], ra - TARGET[0]))
    h = math.sin((d1-d2)/2)**2 + math.cos(d1)*math.cos(d2)*math.sin(delta/2)**2
    arcsec = 7200 * math.degrees(math.asin(math.sqrt(min(1, h))))
    if arcsec < 30:
        counts["hits"] += 1
        print("J140953 cone match at separation (arcsec)", arcsec)

def markdown(file, stream):
    body = stream.read()
    for name in ALIASES:
        if name.lower() in body.lower():
            print("J140953 alias", name)
            counts["alias_hits"] += 1
    ra, dec = [re.search(r"\n\s*" + k + r"_deg:\s*([-\d.]+)", body[:20000]) for k in ("ra", "dec")]
    if ra and dec:
        match(ra[1], dec[1], file, "first pair")
    else:
        counts["md_no_pair"] += 1

def table(file, stream):
    rows = csv.reader(stream)
    header = [col.strip().lower() for col in next(rows, [])]
    i, j = [next((n for n, col in enumerate(header) if col in names), None) for names in (RA, DEC)]
    if i is None or j is None:
        counts["csv_no_columns"] += 1
        return
    for n, row in enumerate(rows, 1):
        if n > 20001:
            counts["csv_capped"] += 1
            break
        if len(row) <= max(i, j):
            counts["short_rows"] += 1
        else:
            match(row[i], row[j], file, n)

print(datetime.now(timezone.utc).isoformat(timespec="seconds"), "HEAD", git("rev-parse", "HEAD").strip())
print("VLASS J140953+2932 RA, Dec (deg)", TARGET, "cone <30 arcsec. Aliases:", ALIASES)
print("findings/*.md (including template, first ra_deg and dec_deg in first 20000 characters),",
      "findings/code/*/*.csv (first recognized columns, at most 20001 data rows)")
if git("status", "--porcelain", "--untracked-files=no", "--", "findings"):
    sys.exit("ERROR tracked findings differ from HEAD")
tracked = set(git("ls-files", "-z", "--", "findings").split("\0"))
others = set(git("ls-files", "-z", "--others", "--exclude-standard", "--", "findings").split("\0"))
def in_scope(path):
    return re.fullmatch(r"findings/[^/]+\.md|findings/code/[^/]+/[^/]+\.csv", path)

print("Tracked only. Excluded untracked inputs in scope:", sum(bool(in_scope(path)) for path in others))
print("Other rows redacted as unrelated unpublished work.")
for path in sorted(tracked):
    if not in_scope(path):
        continue
    file = Path(path)
    try:
        with (ROOT / file).open(encoding="utf-8", newline="") as stream:
            (markdown if file.suffix == ".md" else table)(file, stream)
        counts[file.suffix + "_read"] += 1
    except (OSError, UnicodeError, csv.Error) as exc:
        print("ERROR", file.suffix, type(exc).__name__)
        counts["errors"] += 1
print("Read:", counts[".md_read"], "Markdown,", counts[".csv_read"], "CSV. Read/decode/CSV errors:", counts["errors"])
print("Missing pairs:", counts["md_no_pair"], "Markdown,", counts["csv_no_columns"], "CSV without recognized columns.")
print("Short rows:", counts["short_rows"], "invalid pairs:", counts["invalid_pairs"], "capped tables:", counts["csv_capped"])
print("Positions:", counts[".md_positions"], "Markdown +", counts[".csv_positions"], "CSV =",
      counts[".md_positions"] + counts[".csv_positions"], "including repeats")
print("Matches <30 arcsec:", counts["hits"], "Markdown alias hits:", counts["alias_hits"])
sys.exit(int(bool(counts["errors"])))
