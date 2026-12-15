#!/usr/bin/env python3
"""Chen ZTF EB purity: catalogue-cone workstream only. Gates: GATES.md (frozen)."""
import csv, json, math, os, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

from vizier_http import cone_query

BASE = "."  # run in a working directory holding the Chen inputs
SAMPLE = f"{BASE}/sample.csv"
OUT = f"{BASE}/catalogue.csv"
LOG = f"{BASE}/catalogue.log"
CKPT = f"{BASE}/catalogue_checkpoint.jsonl"

FIELDS = ["ID","vsx_match","vsx_type","vsx_period","vsx_sep",
 "asassn_match","asassn_type","asassn_period","gaia_eb_match","gaia_eb_period","gaia_eb_n",
 "gaia_nearest_sep","gaia_nearest_gmag","gaia_n_2as","gaia_n_5as","gaia_n_10as",
 "gaia_brightest_neigh_dg_5as","capable_neigh_5as","cone_errors",
 "shuffle_vsx_match","shuffle_asassn_match","shuffle_gaia_eb_match"]

def sep_as(ra1, dec1, ra2, dec2):
    p = math.pi/180
    d = math.sin(dec1*p)*math.sin(dec2*p) + math.cos(dec1*p)*math.cos(dec2*p)*math.cos((ra1-ra2)*p)
    return math.degrees(math.acos(max(-1.0, min(1.0, d))))*3600

def val(t, col, i):
    c = t[col]
    mask = getattr(c, "mask", None)
    if mask is not None and bool(mask[i]):
        return None
    v = c[i]
    if isinstance(v, bytes):
        v = v.decode(errors="replace")
    return v

def fnum(v):
    if v is None: return None
    try:
        x = float(v)
    except Exception:
        return None
    return x if math.isfinite(x) else None

def nearest_var(t, ra, dec, type_col, per_col):
    """Return (match, type, period, sep) for nearest row within 5as, sep computed."""
    best = None
    for i in range(len(t)):
        r2, d2 = fnum(val(t,"RAJ2000",i)), fnum(val(t,"DEJ2000",i))
        if r2 is None or d2 is None: continue
        s = sep_as(ra, dec, r2, d2)
        if s <= 5.0 and (best is None or s < best[0]):
            typ = val(t, type_col, i)
            best = (s, str(typ).strip() if typ is not None else "", fnum(val(t, per_col, i)))
    if best is None:
        return False, "", "", ""
    return True, best[1], ("" if best[2] is None else best[2]), round(best[0],3)

def do_row(row):
    ra, dec = float(row["RAJ2000"]), float(row["DEJ2000"])
    sra = (ra + 1.0) % 360.0
    out = {k: "" for k in FIELDS}
    out["ID"] = row["ID"]
    errors = 0
    err_detail = []

    def q(src, cols, r, d, rad, label):
        nonlocal errors
        try:
            return cone_query(src, cols, r, d, rad, pace=0.25)
        except Exception as e:
            errors += 1
            err_detail.append(f"{label}: {e}")
            return None

    # VSX
    t = q("B/vsx/vsx","OID,Name,Type,Period,RAJ2000,DEJ2000",ra,dec,5,"vsx")
    if t is not None:
        m,typ,per,s = nearest_var(t,ra,dec,"Type","Period")
        out.update(vsx_match=m, vsx_type=typ, vsx_period=per, vsx_sep=s)
    # ASAS-SN
    t = q("II/366/catv2021","ASASSN-V,RAJ2000,DEJ2000,Per,Type",ra,dec,5,"asassn")
    if t is not None:
        m,typ,per,s = nearest_var(t,ra,dec,"Type","Per")
        out.update(asassn_match=m, asassn_type=typ, asassn_period=per)
    # Gaia EB (no coords: any row = match)
    t = q("I/358/veb","Source,Freq",ra,dec,5,"gaia_eb")
    if t is not None:
        out["gaia_eb_match"] = len(t) > 0
        out["gaia_eb_n"] = len(t)
        if len(t) > 0:
            fr = fnum(val(t,"Freq",0))
            out["gaia_eb_period"] = (1.0/fr) if fr else ""
    # Gaia source 10as
    t = q("I/355/gaiadr3","Source,RA_ICRS,DE_ICRS,Gmag",ra,dec,10,"gaia_src")
    if t is not None:
        srcs = []
        for i in range(len(t)):
            r2,d2,g = fnum(val(t,"RA_ICRS",i)), fnum(val(t,"DE_ICRS",i)), fnum(val(t,"Gmag",i))
            if r2 is None or d2 is None: continue
            srcs.append((sep_as(ra,dec,r2,d2), g))
        srcs = [x for x in srcs if x[0] <= 10.0]
        srcs.sort(key=lambda x: x[0])
        out["gaia_n_2as"] = sum(1 for s,_ in srcs if s <= 2.0)
        out["gaia_n_5as"] = sum(1 for s,_ in srcs if s <= 5.0)
        out["gaia_n_10as"] = len(srcs)
        if srcs:
            nsep, ng = srcs[0]
            out["gaia_nearest_sep"] = round(nsep,3)
            out["gaia_nearest_gmag"] = "" if ng is None else ng
            neigh = [(s,g) for s,g in srcs[1:] if s <= 5.0 and g is not None]
            if neigh and ng is not None:
                out["gaia_brightest_neigh_dg_5as"] = round(min(g for _,g in neigh) - ng, 3)
                out["capable_neigh_5as"] = any(g <= ng + 2.0 for _,g in neigh)
            else:
                out["capable_neigh_5as"] = False
        else:
            out["capable_neigh_5as"] = False
    # Shuffle control +1 deg RA
    t = q("B/vsx/vsx","OID,Name,Type,Period,RAJ2000,DEJ2000",sra,dec,5,"shuffle_vsx")
    if t is not None:
        out["shuffle_vsx_match"] = nearest_var(t,sra,dec,"Type","Period")[0]
    t = q("II/366/catv2021","ASASSN-V,RAJ2000,DEJ2000,Per,Type",sra,dec,5,"shuffle_asassn")
    if t is not None:
        out["shuffle_asassn_match"] = nearest_var(t,sra,dec,"Type","Per")[0]
    t = q("I/358/veb","Source,Freq",sra,dec,5,"shuffle_gaia_eb")
    if t is not None:
        out["shuffle_gaia_eb_match"] = len(t) > 0

    out["cone_errors"] = errors
    out["_err_detail"] = err_detail
    return out

def main():
    t0 = time.time()
    with open(SAMPLE) as f:
        rows = [r for r in csv.DictReader(f) if r.get("role") == "sample"]
    assert len(rows) == 160, len(rows)
    done = {}
    if os.path.exists(CKPT):
        for line in open(CKPT):
            line = line.strip()
            if line:
                d = json.loads(line); done[d["ID"]] = d
    todo = [r for r in rows if r["ID"] not in done]
    print(f"sample=160 done={len(done)} todo={len(todo)}", flush=True)
    ck = open(CKPT, "a")
    n = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(do_row, r): r["ID"] for r in todo}
        for fut in as_completed(futs):
            d = fut.result()
            done[d["ID"]] = d
            ck.write(json.dumps(d) + "\n"); ck.flush()
            n += 1
            if n % 20 == 0 or n == len(todo):
                print(f"{n}/{len(todo)} elapsed={time.time()-t0:.0f}s errors_so_far="
                      f"{sum(int(x['cone_errors']) for x in done.values())}", flush=True)
    ck.close()
    ordered = [done[r["ID"]] for r in rows]
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for d in ordered:
            w.writerow({k: d.get(k,"") for k in FIELDS})
    # Log
    total_q = 160*7
    total_err = sum(int(d["cone_errors"]) for d in ordered)
    def cnt(k): return sum(1 for d in ordered if d.get(k) is True)
    def blank(k): return sum(1 for d in ordered if d.get(k) == "")
    elapsed = time.time()-t0
    lines = [
        "Chen ZTF EB purity — catalogue cones (catalogue_cones.py)",
        f"run_end_epoch={time.time():.0f} elapsed_s={elapsed:.1f} (this run; checkpoint-resumed rows excluded from timing)",
        f"sample_rows=160 queries_planned={total_q} (160x[VSX,ASAS-SN,GaiaEB,GaiaSrc10as,shuffleVSX,shuffleASASSN,shuffleGaiaEB])",
        f"cone_errors_total={total_err} error_rate={total_err/total_q:.4%}",
        f"rows_with_errors={sum(1 for d in ordered if int(d['cone_errors'])>0)}",
        f"vsx_match={cnt('vsx_match')}/160 blank(error)={blank('vsx_match')}",
        f"asassn_match={cnt('asassn_match')}/160 blank(error)={blank('asassn_match')}",
        f"gaia_eb_match={cnt('gaia_eb_match')}/160 blank(error)={blank('gaia_eb_match')} gaia_eb_n_total={sum(int(d['gaia_eb_n']) for d in ordered if d.get('gaia_eb_n')!='')}",
        f"shuffle_vsx_match={cnt('shuffle_vsx_match')}/160 blank={blank('shuffle_vsx_match')}",
        f"shuffle_asassn_match={cnt('shuffle_asassn_match')}/160 blank={blank('shuffle_asassn_match')}",
        f"shuffle_gaia_eb_match={cnt('shuffle_gaia_eb_match')}/160 blank={blank('shuffle_gaia_eb_match')}",
        f"gaia_no_source_10as={sum(1 for d in ordered if d.get('gaia_n_10as')==0)} gaia_blank(error)={blank('gaia_n_10as')}",
        f"capable_neigh_5as={cnt('capable_neigh_5as')}/160",
        "notes: separations computed from returned RA/Dec (haversine); veb has no coords, match=any row in 5as cone, period=1/Freq of first returned row, count in gaia_eb_n; match fields blank (not False) when that cone errored; capable per GATES.md (neighbour <=5as excl. nearest, G<=G_nearest+2).",
    ]
    for d in ordered:
        for e in d.get("_err_detail", []):
            lines.append(f"ERROR {d['ID']} {e}")
    with open(LOG, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)

if __name__ == "__main__":
    main()
