#!/usr/bin/env python3
"""Per-sector TESS SPOC eclipse depths of TIC 343247662 at the final ephemeris, and the SPOC crowding keywords.

Builds tess_sector_depths.csv. The last two columns (search_bls_box_depth_120s, exploratory_fold_box_depth) are not
measured here: they are copied from search_log_extracts_2026-12-13.json beside this script. Needs numpy and astropy.
Light curves are fetched from the public MAST/STScI AWS bucket (about 31 MB):
    python3 -I -B tess_sector_depths.py --fetch lc_dir      # download the seven SPOC light curves
    python3 -I -B tess_sector_depths.py lc_dir out.csv       # measure
Method: QUALITY == 0, finite TIME/PDCSAP/SAP values and errors, SAP > 0 and PDCSAP_ERR > 0. Each light curve and its
errors are divided by the same trend (0.05-d medians of the out-of-eclipse points, |dt| > 15 min). Within |dt| < 20 min
a weighted linear fit gives baseline B and amplitude D with the eclipse shape held fixed (cadence-integrated trapezoid,
T14 = 3.295 min, T23 = 0.830 min, from our all-sector fit); depth = D / B with its error from the full 2x2 covariance,
scaled by sqrt(reduced chi2) when that exceeds 1. The shape is fixed, so the errors do not include shape uncertainty
and are approximate. 'core' and 'box' depths are inverse-variance window means (|dt| < 0.5 min and |dt| < 1.65 min)
against |dt| = 5-20 min. Secondary: the same template at phase 0.5. Odd/even: by cycle parity.
SAP agreement with CROWDSAP x PDCSAP depth is a consistency check of the SPOC pipeline, not an independent test of
the (model-based) crowding correction."""
import ast
import csv
import json
from pathlib import Path
import os
import sys
import urllib.request

FILES = ["s0065/tess2023124020739-s0065-0000000343247662-0259-s_lc.fits",
         "s0066/tess2023153011303-s0066-0000000343247662-0260-s_lc.fits",
         "s0093/tess2025154050500-s0093-0000000343247662-0290-s_lc.fits",
         "s0101/tess2026060005000-s0101-0000000343247662-0303-s_lc.fits",
         "s0101/tess2026060005000-s0101-0000000343247662-0303-a_fast-lc.fits",
         "s0103/tess2026111101500-s0103-0000000343247662-0305-s_lc.fits",
         "s0103/tess2026111101500-s0103-0000000343247662-0305-a_fast-lc.fits"]
URL = "https://stpubdata.s3.amazonaws.com/tess/public/tid/{s}/0000/0003/4324/7662/{f}"
if sys.argv[1] == "--fetch":
    os.makedirs(sys.argv[2], exist_ok=True)
    for sf in FILES:
        s, f = sf.split("/")
        dest = os.path.join(sys.argv[2], f)
        if not os.path.exists(dest):
            urllib.request.urlretrieve(URL.format(s=s, f=f), dest)
    sys.exit(0)

import numpy as np  # noqa: E402
from astropy.io import fits  # noqa: E402

P, T0 = 0.1320661355, 2460975.319594 - 2457000.0
T14, T23 = 3.2954415343270123, 0.8298812675923324


def shape(dt, cad_s):
    sub = (np.arange(7) - 3) / 7 * cad_s / 60
    x = np.abs(dt[:, None] + sub[None, :])
    m = np.where(x <= T23 / 2, 1.0, np.where(x >= T14 / 2, 0.0, (T14 / 2 - x) / ((T14 - T23) / 2)))
    return m.mean(axis=1)


def trend(t, y, dt):
    oot = np.abs(dt) > 15
    idx = np.digitize(t, np.arange(t.min(), t.max() + 0.05, 0.05))
    cen, med = [], []
    for k in np.unique(idx[oot]):
        s = oot & (idx == k)
        if s.sum() > 10:
            cen.append(np.median(t[s])); med.append(np.median(y[s]))
    return np.interp(t, cen, med)


def fit(dt, y, w, cad, sel):
    X = np.vstack([np.ones(sel.sum()), -shape(dt[sel], cad)]).T * np.sqrt(w[sel])[:, None]
    b = y[sel] * np.sqrt(w[sel])
    cf, *_ = np.linalg.lstsq(X, b, rcond=None)
    r = b - X @ cf
    cov = np.linalg.inv(X.T @ X) * max(float(r @ r / (sel.sum() - 2)), 1.0)
    B, D = cf
    gradient = np.array([-D / B**2, 1 / B])
    var = gradient @ cov @ gradient
    return D / B, np.sqrt(var)


# The two historical columns require the dated extract, independent of the new fits.
extract = Path(__file__).with_name("search_log_extracts_2026-12-13.json")
logs = json.loads(extract.read_text())
search = {int(q["sector"]): float(q["depth"]) for q in logs["search_rows_TIC_343247662"]}
fold = ast.literal_eval(logs["exploratory_fold_TIC_343247662"]["per_sector_depths"])

rows = []
for sf in FILES:
    fn = os.path.join(sys.argv[1], os.path.basename(sf))
    with fits.open(fn) as h:
        H0, H1, d = h[0].header, h[1].header, h[1].data
        t = np.array(d["TIME"], float); q = np.array(d["QUALITY"])
        cols = {k: np.array(d[k], float) for k in ("PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "SAP_FLUX", "SAP_FLUX_ERR")}
    cad = 20 if "fast" in os.path.basename(fn) else 120
    ok = (q == 0) & np.isfinite(t) & (cols["SAP_FLUX"] > 0) & (cols["PDCSAP_FLUX_ERR"] > 0)
    for v in cols.values():
        ok &= np.isfinite(v)
    t = t[ok]; c = {k: v[ok] for k, v in cols.items()}
    dt = (((t - T0) / P + 0.5) % 1 - 0.5) * P * 1440
    dts = (((t - T0) / P) % 1 - 0.5) * P * 1440
    cyc = np.round((t - T0) / P).astype(int)
    r = dict(sector=int(H0["SECTOR"]), cadence_s=cad, spoc_file=os.path.basename(fn), n_good_cadences=int(ok.sum()),
             crowdsap=float(H1["CROWDSAP"]), flfrcsap=float(H1["FLFRCSAP"]))
    for lab, fk in (("pdcsap", "PDCSAP_FLUX"), ("sap", "SAP_FLUX")):
        tr = trend(t, c[fk], dt); y = c[fk] / tr; w = (tr / c[fk + "_ERR"]) ** 2
        win = np.abs(dt) < 20
        r[lab + "_template_depth"], r[lab + "_template_depth_err"] = fit(dt, y, w, cad, win)
        if lab == "pdcsap":
            oo = win & (np.abs(dt) > 5)
            fo = np.average(y[oo], weights=w[oo])
            for name, lim in (("core_0p5min", 0.5), ("box_1p65min", T14 / 2)):
                inn = np.abs(dt) < lim
                r["pdcsap_%s_depth" % name] = 1 - np.average(y[inn], weights=w[inn]) / fo
            r["pdcsap_secondary_depth"], r["pdcsap_secondary_err"] = fit(dts, y, w, cad, np.abs(dts) < 20)
            r["pdcsap_odd_depth"], r["pdcsap_odd_err"] = fit(dt, y, w, cad, win & (cyc % 2 == 1))
            r["pdcsap_even_depth"], r["pdcsap_even_err"] = fit(dt, y, w, cad, win & (cyc % 2 == 0))
    r["crowdsap_x_pdcsap_depth"] = r["crowdsap"] * r["pdcsap_template_depth"]
    # Display the sector-level fold once, on the 120-s row.
    r["search_bls_box_depth_120s"] = search[r["sector"]] if cad == 120 else ""
    r["exploratory_fold_box_depth"] = fold[r["sector"]] if cad == 120 else ""
    rows.append(r)
with open(sys.argv[2], "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader()
    for r in sorted(rows, key=lambda q: (q["sector"], -q["cadence_s"])):
        wr.writerow({k: ("%.5f" % v if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})
