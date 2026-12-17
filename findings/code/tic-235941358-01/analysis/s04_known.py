"""Skydex entry, step 4: is TIC 235941358 already known?  (fresh check, results with date in known.json)

Sources: ExoFOP-TESS TOI and CTOI tables (by TIC and by a 120" cone), ExoFOP target page (json), NASA Exoplanet
Archive TAP (ps, pscomppars, toi; by TIC and 60" cone), MAST SPOC Data Validation products (TCEs) for the TIC,
SIMBAD TAP (identifiers and 30" cone), arXiv API and OpenAlex full-text search for the TIC and Gaia ids.
A failed lookup is recorded as an error, never as "no match".  usage: python skydex/tic235941358/s04_known.py
"""
import csv, datetime as dt, io, json, math, re, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
TIC, GAIA = 235941358, "2294770622181866496"
RA, DEC = 295.0751872, 79.7193250       # TIC (J2000, epoch 2000)
UA = {"User-Agent": "catalog-check-script/0.1"}
out = dict(date=dt.date.today().isoformat(), tic=TIC, checks={})


def get(url, timeout=120, data=None):
    req = urllib.request.Request(url, headers=UA, data=data)
    return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace")


def sep(ra1, de1, ra2, de2):
    r = math.radians
    c = math.sin(r(de1)) * math.sin(r(de2)) + math.cos(r(de1)) * math.cos(r(de2)) * math.cos(r(ra1 - ra2))
    return math.degrees(math.acos(min(1, max(-1, c)))) * 3600


def hms(s):
    s = str(s).strip()
    if ":" not in s: return float(s)
    h, m, x = (float(v) for v in s.split(":")); sign = -1 if s.startswith("-") else 1
    return sign * (abs(h) + m / 60 + x / 3600)


def run(name, fn):
    try:
        out["checks"][name] = fn()
    except Exception as ex:
        out["checks"][name] = dict(status="ERROR", error=f"{type(ex).__name__}: {ex}"[:300])
    print(name, json.dumps(out["checks"][name])[:400])


def exofop_table(kind):
    url = ("https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv" if kind == "toi"
           else "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv")
    rows = list(csv.DictReader(io.StringIO(get(url, 300))))
    if len(rows) < 1000: raise RuntimeError(f"only {len(rows)} rows: truncated?")
    tkey = "TIC ID" if "TIC ID" in rows[0] else [k for k in rows[0] if "TIC" in k][0]
    rak = [k for k in rows[0] if k.strip().lower().startswith("ra")][0]
    dek = [k for k in rows[0] if k.strip().lower().startswith("dec")][0]
    by_tic = [r for r in rows if str(r[tkey]).strip() == str(TIC)]
    near = []
    for r in rows:
        try:
            d = sep(RA, DEC, hms(r[rak]) * (15 if ":" in str(r[rak]) else 1), hms(r[dek]))
        except Exception:
            continue
        if d < 120: near.append(dict(id=r.get("TOI") or r.get("CTOI"), tic=r[tkey], sep_arcsec=round(d, 1), period=r.get("Period (days)")))
    # positive control: a known TOI host must be found by the same code path
    ctrl = [r for r in rows if str(r[tkey]).strip() == ("307210830" if kind == "toi" else str(rows[0][tkey]).strip())]
    return dict(status="MATCH" if by_tic else "CLEAR", rows=len(rows), by_tic=by_tic, within_120as=near,
                control_found=bool(ctrl), control=("TIC 307210830 (TOI-175 / L 98-59)" if kind == "toi" else "first row TIC"))


def exofop_target():
    j = json.loads(get(f"https://exofop.ipac.caltech.edu/tess/target.php?id={TIC}&json", 120))
    keep = {}
    for k in ("tois", "ctois", "planet_parameters", "imaging", "spectroscopy", "observing_notes", "files", "tags"):
        if k in j: keep[k] = j[k] if not isinstance(j[k], list) else j[k][:20]
    return dict(status="OK", keys=list(j.keys()), subset=keep)


def nea():
    base = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?"
    res = {}
    for name, adql in [
        ("ps_by_tic", f"select pl_name, hostname, tic_id from ps where tic_id = 'TIC {TIC}'"),
        ("pscomppars_box", f"select pl_name, hostname, ra, dec from pscomppars where dec between {DEC-60/3600} and {DEC+60/3600} and ra between {RA-60/3600/math.cos(math.radians(DEC))} and {RA+60/3600/math.cos(math.radians(DEC))}"),
        ("toi_by_tic", f"select toi, tid, tfopwg_disp, pl_orbper from toi where tid = {TIC}"),
        ("toi_box", f"select toi, tid, ra, dec, pl_orbper from toi where dec between {DEC-120/3600} and {DEC+120/3600} and ra between {RA-120/3600/math.cos(math.radians(DEC))} and {RA+120/3600/math.cos(math.radians(DEC))}"),
        ("control_ps_L98-59", "select pl_name from ps where tic_id = 'TIC 307210830' and default_flag = 1"),
    ]:
        txt = get(base + urllib.parse.urlencode({"query": adql, "format": "csv"}), 120)
        rows = list(csv.DictReader(io.StringIO(txt)))
        res[name] = rows
    st = "MATCH" if any(res[k] for k in ("ps_by_tic", "pscomppars_box", "toi_by_tic", "toi_box")) else "CLEAR"
    return dict(status=st, control_found=bool(res["control_ps_L98-59"]), **res)


def mast_dv():
    from astroquery.mast import Observations
    obs = Observations.query_criteria(target_name=str(TIC), obs_collection="TESS")
    prods = Observations.get_product_list(obs)
    names = sorted(set(str(x) for x in prods["productFilename"] if re.search(r"_dv[rtm]\.(pdf|xml)$|_dvs\.pdf$", str(x))))
    runs = sorted(set(re.sub(r"-0000000\d+.*", "", n) for n in names))
    return dict(status="TCE" if names else "NO_DV", n_files=len(names), runs=runs, files=names[:30])


def simbad():
    base = SIMBAD_BASE
    adql = (f"SELECT b.main_id, b.otype, b.ra, b.dec, DISTANCE(POINT('ICRS', b.ra, b.dec), POINT('ICRS', {RA}, {DEC}))*3600 AS sep "
            f"FROM basic AS b WHERE CONTAINS(POINT('ICRS', b.ra, b.dec), CIRCLE('ICRS', {RA}, {DEC}, {60/3600})) = 1")
    rows = list(csv.DictReader(io.StringIO(get(base + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}), 120))))
    ids = list(csv.DictReader(io.StringIO(get(base + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
        "QUERY": f"SELECT i2.id FROM ident AS i1 JOIN ident AS i2 ON i1.oidref = i2.oidref WHERE i1.id = 'TIC {TIC}'"}), 120))))
    bib = list(csv.DictReader(io.StringIO(get(base + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
        "QUERY": f"SELECT r.bibcode, r.title FROM has_ref AS h JOIN ref AS r ON r.oidbib = h.oidbibref JOIN ident AS i ON i.oidref = h.oidref WHERE i.id = 'TIC {TIC}'"}), 120))))
    return dict(status="OK", cone_60as=rows, identifiers=[r["id"] for r in ids], references=bib)


SIMBAD_BASE = "https://simbad.cds.unistra.fr/simbad/sim-tap/sync?"


def simbad_any():
    global SIMBAD_BASE
    errs = []
    for b in ("https://simbad.cds.unistra.fr/simbad/sim-tap/sync?", "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?"):
        SIMBAD_BASE = b
        try:
            r = simbad(); r["mirror"] = b; return r
        except Exception as ex:
            errs.append(f"{b}: {ex}")
    raise RuntimeError("; ".join(errs))


def literature():
    res = {}
    for q in (f'"{TIC}"', f'"{GAIA}"', '"HIP 96780"', '"G 261-10"', '"BD+79 642"'):
        x = get("http://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": f"all:{q}", "max_results": 20}), 60)
        res[f"arxiv {q}"] = re.findall(r"<title>(.*?)</title>", x, re.S)[1:]
        j = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q.strip('"'), "per-page": 20}), 60))
        res[f"openalex {q}"] = [w.get("display_name") for w in j.get("results", [])]
        z = json.loads(get("https://zenodo.org/api/records?" + urllib.parse.urlencode({"q": q, "size": 20}), 60))
        res[f"zenodo {q}"] = [h["metadata"]["title"] for h in z.get("hits", {}).get("hits", [])]
    return dict(status="MATCH" if any(res.values()) else "CLEAR", **res)


run("exofop_toi", lambda: exofop_table("toi"))
run("exofop_ctoi", lambda: exofop_table("ctoi"))
run("exofop_target", exofop_target)
run("nasa_exoplanet_archive", nea)
run("mast_spoc_dv", mast_dv)
run("simbad", simbad_any)
run("literature", literature)
json.dump(out, open(HERE / "known.json", "w"), indent=1)
