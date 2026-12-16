"""Closed unmerged PRs, J140953 name only. Standard library.
python3 -I -B closed_pr_scan.py --live  (requires gh, read-only)
python3 -I -B closed_pr_scan.py --receipt < ORIGINAL_LOG
The latter reprocesses the original multi-object receipt, which is private.
It cannot recheck raw PR text or establish any position-search result.
"""
import json
import re
import subprocess
import sys
import urllib.request

def archived():
    lines = sys.stdin.read().splitlines()
    # The original closed listing was incorrectly labelled "open PRs".
    listed = int(re.fullmatch(r"open PRs (\d+)", lines[0])[1])
    closed = int(re.fullmatch(r"closed unmerged (\d+)", lines[1])[1])
    files, total, errors = map(int, re.fullmatch(r"md files scanned (\d+) hits (\d+) errors (\d+)", lines[-1]).groups())
    rows = lines[2:-1]
    if errors or len(rows) != total or any(not r.startswith(("NAME ", "POS ")) for r in rows):
        sys.exit("Incomplete receipt")
    hits = sum(r.startswith("NAME ") and r.rsplit(" :: ", 1)[-1].casefold() == "j140953" for r in rows)
    print("Historical multi-object receipt, name rows rechecked offline. No fresh PR text or position check.")
    print("Other rows redacted as unrelated unpublished work. Unrelated hits:", total - hits)
    return listed, closed, files, hits, errors

def live():
    def gh(*args):
        return json.loads(subprocess.check_output(["gh", *args]))
    repo = "macrogrants/skydex"
    listed = gh("pr", "list", "-R", repo, "--state", "closed", "--limit", "3000", "--json", "number,mergedAt")
    closed = [p for p in listed if not p.get("mergedAt")]
    files = hits = errors = 0
    for pr in closed:
        try:
            changes = gh("api", f"repos/{repo}/pulls/{pr['number']}/files?per_page=100", "--paginate")
        except (subprocess.CalledProcessError, ValueError):
            errors += 1
            continue
        for f in changes:
            if f["filename"].startswith("findings/") and f["filename"].endswith(".md"):
                files += 1
                try:
                    with urllib.request.urlopen(f["raw_url"], timeout=30) as resp:
                        hits += "j140953" in resp.read().decode().casefold()
                except (OSError, UnicodeError):
                    errors += 1
    print("Live J140953 name search only")
    return len(listed), len(closed), files, hits, errors

if sys.argv[1:] == ["--receipt"]:
    result = archived()
elif sys.argv[1:] == ["--live"]:
    result = live()
else:
    sys.exit(__doc__)
print("Closed PRs listed: %d, unmerged: %d, changed findings Markdown files: %d" % result[:3])
print("J140953 name hits: %d, errors: %d" % result[3:])
sys.exit(int(bool(result[-1])))
