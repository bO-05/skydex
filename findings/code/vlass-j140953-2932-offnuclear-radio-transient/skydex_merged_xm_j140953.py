"""Prior-claim check for VLASS J140953+2932 (standard library + read-only git).
Run python3 -I -B skydex_merged_xm_j140953.py CLONE
Scan tracked findings at clean HEAD. Exclude untracked files. Count sparse
assets separately. Use --remote to read missing text via gh and optionally
--compare-to=COMMIT to include changed files at that revision, counting versions.
Checks per file
  1. positions: frontmatter-style ra_deg/dec_deg pairs in .md; RA/Dec columns in .csv/.tsv/.psv (header names normalised,
     units in brackets dropped); RA/Dec key pairs anywhere in .json. Cone: 30" (also count within 600").
  2. text: case-insensitive search for the aliases below and for RA/Dec written in text near the target.
Report counts of errors, decode fallbacks and unparsed rows. Suppress unrelated paths and snippets."""
import csv, io, json, math, os, re, subprocess, sys, urllib.parse, datetime

RA0, DE0 = 212.474365, 29.543761                      # Gaia-tied VLASS position (J2000)
CONE, WIDE = 30.0, 600.0
ALIASES = ["J140953", "J1409+29", "1409+29", "J1409+2932", "KISS F1410", "F1410-6183", "KISSR 468", "KISSR468", "KISSB 154",
           "SDSS J140953", "1453089278503345152", "ILTJ140953", "WISEA J140953"]
TEXT_RE = [re.compile(r"212\.47[0-9]*[\s,;|/]+\+?29\.54"), re.compile(r"14[:h ]0?9[:m ]5[0-9][^\n]{0,20}\+?29[:d ]3[0-9]")]
TEXT_EXT = {"md", "csv", "tsv", "psv", "json", "txt", "py", "sh", "yaml", "yml", "dat", "ecsv", "log"}
RA_KEYS = {"ra", "ra_deg", "raj2000", "ra_icrs", "radeg", "ra_j2000", "ra(deg)", "ra_degrees", "ra_gaia", "ra_2000"}
DE_KEYS = {"dec", "dec_deg", "dej2000", "de_icrs", "decdeg", "dec_j2000", "dec(deg)", "decl", "dec_degrees", "dec_gaia", "dec_2000", "de", "dedeg"}

def sep(a, d):
    a1, d1, a2, d2 = map(math.radians, (a, d, RA0, DE0))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c)))) * 3600

def norm(h):
    return re.sub(r"\s+", "", re.sub(r"\s*[\[(][^\])]*[\])]", "", h.strip().lower()))

stats = {"files_scanned": 0, "text_files": 0, "binary_or_other_skipped": {}, "read_errors": [], "decode_fallbacks": [],
         "json_parse_errors": [], "positions": 0, "positions_by_kind": {"md": 0, "table": 0, "json": 0},
         "table_files_with_coord_columns": 0, "table_rows_unparsed": 0, "finding_entries": 0, "finding_entries_with_coords": 0}
near, alias_hits, text_coord_hits = [], {a: [] for a in ALIASES}, []

def add_pos(ra, de, path, kind):
    stats["positions"] += 1; stats["positions_by_kind"][kind] += 1
    if abs(de - DE0) < 0.2:
        s_ = sep(ra, de)
        if s_ < WIDE:
            near.append((s_, path, kind))

def scan_text(path, text, tag=""):
    ext = path.rsplit(".", 1)[-1].lower()
    low = text.lower(); real = path; path = path + tag
    for a in ALIASES:
        if a.lower() in low:
            i = low.index(a.lower()); alias_hits[a].append((path, text[max(0, i - 60): i + 60].replace("\n", " ")))
    for rx in TEXT_RE:
        for m in rx.finditer(text):
            text_coord_hits.append((path, m.group(0)))
    if ext == "md":
        top = real.count("/") == 1 and not os.path.basename(real).startswith("_")
        found = False
        for m in re.finditer(r"\bra_deg:\s*([-+\d.eE]+)\s*\n\s*dec_deg:\s*([-+\d.eE]+)", text):
            try:
                add_pos(float(m.group(1)), float(m.group(2)), path, "md"); found = True
            except ValueError:
                stats["read_errors"].append((path, "unparsable ra_deg/dec_deg"))
        if top:
            stats["finding_entries"] += 1; stats["finding_entries_with_coords"] += found
    elif ext in ("csv", "tsv", "psv"):
        delim = {"csv": ",", "tsv": "\t", "psv": "|"}[ext]
        rows = csv.reader(io.StringIO(text), delimiter=delim)
        try:
            hdr = [norm(h) for h in next(rows)]
        except StopIteration:
            return
        except csv.Error as e:
            stats["read_errors"].append((path, f"csv header: {e}")); return
        ri = [i for i, h in enumerate(hdr) if h in RA_KEYS]; di = [i for i, h in enumerate(hdr) if h in DE_KEYS]
        if not ri or not di:
            return
        stats["table_files_with_coord_columns"] += 1
        try:
            for row in rows:
                try:
                    add_pos(float(row[ri[0]]), float(row[di[0]]), path, "table")
                except (ValueError, IndexError):
                    stats["table_rows_unparsed"] += 1
        except csv.Error as e:
            stats["read_errors"].append((path, f"csv body: {e}"))
    elif ext == "json":
        try:
            obj = json.loads(text)
        except ValueError as e:
            stats["json_parse_errors"].append((path, str(e)[:80])); return
        stack = [obj]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                ks = {norm(k): v for k, v in o.items() if isinstance(k, str)}
                r_ = [v for k, v in ks.items() if k in RA_KEYS and isinstance(v, (int, float))]
                d_ = [v for k, v in ks.items() if k in DE_KEYS and isinstance(v, (int, float))]
                if r_ and d_:
                    add_pos(float(r_[0]), float(d_[0]), path, "json")
                stack.extend(o.values())
            elif isinstance(o, list):
                stack.extend(o)

def handle(path, data, tag=""):
    stats["files_scanned"] += 1
    ext = path.rsplit(".", 1)[-1].lower() if "." in os.path.basename(path) else ""
    if ext not in TEXT_EXT:
        stats["binary_or_other_skipped"][ext or "(none)"] = stats["binary_or_other_skipped"].get(ext or "(none)", 0) + 1
        return
    stats["text_files"] += 1
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        stats["decode_fallbacks"].append(path + tag); text = data.decode("utf-8", "replace")
    scan_text(path, text, tag)

def git(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", ROOT] + list(a), capture_output=True)
    if r.returncode:
        sys.exit(f"git {' '.join(a)} failed: {r.stderr.decode()[:200]}")
    return r.stdout.decode()

ROOT = [a for a in sys.argv[1:] if not a.startswith("--")][0]
CMP = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--compare-to=")]
remote = "--remote" in sys.argv
if CMP and not remote:
    sys.exit("Use --remote with --compare-to")
print("run", datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"))
print(f"target: VLASS J140953+2932 at RA {RA0} Dec {DE0} (deg, J2000); cone {CONE:.0f}\", also counting within {WIDE:.0f}\"")
print("aliases:", ALIASES)
head = git("log", "-1", "--format=%H %cI").strip()
print("clone HEAD (merged revision scanned):", head)
tracked = [p for p in git("ls-files", "-z", "findings").split("\0") if p]
modified = git("status", "--porcelain", "--untracked-files=no", "--", "findings").splitlines()
print(f"tracked files under findings/: {len(tracked)}; modified tracked files: {len(modified)}")
if modified:
    sys.exit("ERROR: tracked findings differ from HEAD")
untracked = [p for p in git("ls-files", "--others", "--exclude-standard", "-z", "--", "findings").split("\0") if p]
print("Tracked only. Excluded untracked files under findings/:", len(untracked))
print("Other rows redacted as unrelated unpublished work.")
def fetch(path, ref):
    q = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw",
                        f"repos/macrogrants/skydex/contents/{urllib.parse.quote(path)}?ref={ref}"], capture_output=True)
    return (None, q.stderr.decode()[:80]) if q.returncode else (q.stdout, None)
sparse_nontext, sparse_fetched, sparse_skipped = {}, 0, 0
for p in tracked:
    fp = os.path.join(ROOT, p)
    if not os.path.exists(fp):                 # not checked out (sparse checkout excludes findings/assets/*)
        ext = p.rsplit(".", 1)[-1].lower()
        if ext not in TEXT_EXT:
            stats["files_scanned"] += 1; sparse_nontext[ext] = sparse_nontext.get(ext, 0) + 1; continue
        if not remote:
            sparse_skipped += 1
            continue
        data, err = fetch(p, head.split()[0])
        if err:
            stats["files_scanned"] += 1; stats["read_errors"].append((p, "fetch: " + err)); continue
        sparse_fetched += 1; handle(p, data); continue
    try:
        with open(fp, "rb") as fh:
            data = fh.read()
    except OSError as e:
        stats["files_scanned"] += 1; stats["read_errors"].append((p, f"read: {e.strerror}")); continue
    handle(p, data)
print(f"not checked out locally (sparse checkout of findings/assets/*): {sum(sparse_nontext.values())} non-text files not scanned {sparse_nontext}; "
      f"{sparse_skipped} text files omitted, {sparse_fetched} fetched at HEAD")

if CMP:
    base = head.split()[0]
    r = subprocess.run(["gh", "api", f"repos/macrogrants/skydex/compare/{base}...{CMP[0]}"], capture_output=True)
    if r.returncode:
        sys.exit("COMPARE ERROR: " + r.stderr.decode()[:200])
    else:
        cmpj = json.loads(r.stdout)
        files = [f for f in cmpj["files"] if f["filename"].startswith("findings/")]
        print(f"compare {base[:12]}...{CMP[0][:12]}: status {cmpj['status']}, ahead by {cmpj['ahead_by']} commits, {len(cmpj['files'])} files changed "
              f"({'list may be truncated at 300' if len(cmpj['files']) >= 300 else 'complete list'}); under findings/: {len(files)}")
        for f in files:
            fn = f["filename"]
            if f["status"] == "removed":
                print("   removed at the newer commit"); continue
            if fn.rsplit(".", 1)[-1].lower() not in TEXT_EXT:
                handle(fn, b"", " @newer"); continue      # counted as non-text, not fetched
            data, err = fetch(fn, CMP[0])
            if err:
                stats["files_scanned"] += 1; stats["read_errors"].append((fn + " @newer", "fetch: " + err)); continue
            handle(fn, data, " @newer")

print(f"files scanned: {stats['files_scanned']} (text {stats['text_files']}; non-text skipped by extension: {stats['binary_or_other_skipped']})")
print(f"finding entries (findings/*.md, excl. templates) at HEAD{' and newer' if CMP else ''}: {stats['finding_entries']}, with ra_deg/dec_deg: {stats['finding_entries_with_coords']}")
print(f"positions parsed: {stats['positions']} {stats['positions_by_kind']}; table files with RA/Dec columns: {stats['table_files_with_coord_columns']}; "
      f"table rows without numeric RA/Dec: {stats['table_rows_unparsed']}")
print(f"errors: read/parse {len(stats['read_errors'])}, json parse {len(stats['json_parse_errors'])}, "
      f"utf-8 decode fallbacks {len(stats['decode_fallbacks'])}")
print(f"positions within {CONE:.0f} arcsec: {sum(n[0] < CONE for n in near)}")
print(f"positions within {WIDE:.0f} arcsec: {len(near)}")
for a in ALIASES:
    print(f"alias {a!r}: {len(alias_hits[a])} files")
print(f"RA/Dec written in text near the target (regex): {len(text_coord_hits)}")

if stats["read_errors"] or stats["json_parse_errors"] or stats["decode_fallbacks"]:
    sys.exit(1)
