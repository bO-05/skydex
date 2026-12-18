"""Skydex entry, step 5: TRICERATOPS false-positive probabilities for TIC 235941358 (audit action 7).

Runs in a separate environment (TRICERATOPS 1.1.0 pins numpy 1.26):  <venv with triceratops 1.1.0>/python skydex/tic235941358/s05_tri.py [runs]
Input light curve: out/skydex/windows.csv (detrended windows from s01_fit.py), 2-min SPOC and 200-s TESS-SPOC points,
folded on the fitted ephemeris (fit_rho.json), binned to 5 min within +-0.25 d of mid-transit; exptime = 5 min.
Star: TIC values replaced by the adopted Gaia-based values (R 0.78, M 0.79, Teff 5510).
Apertures: SPOC 2-min apertures of sectors 17-26 (from the target pixel files).
Variants (each run `runs` times, N = 1e6 draws):
  default      all TIC neighbours allowed (as TRICERATOPS would by itself)
  localised    pixel test: the dip comes from within 13" of the target (99.7%); every neighbour (>= 42") set to tdepth 0
  loc+poss1    as localised, and background-star scenarios (BTP, BEB, BEBx2P) dropped: POSS-I 1953 shows no star brighter
               than G ~ 19.6 at the TESS-epoch position (s03_archival.py); a BEB needs T <~ 17.8
  loc+poss1+rv as loc+poss1, and target-hosted eclipsing-binary scenarios (EB, EBx2P, PEB, PEBx2P) dropped: Gaia DR4 epoch
               RVs (40 epochs) limit K < 0.5 km/s at P, a stellar eclipser would give K > 7 km/s
  loc+gaiacc, loc+poss1+rv+gaiacc
               as localised / loc+poss1+rv, with the Gaia DR4 close-companion recovery curve (Ziegler et al. 2026,
               arXiv:2612.17811; 91% recovery level, written by s08_crossdata.py to out/skydex/export/gaia_dr4_contrast_curve.csv)
               passed as a contrast curve (TESS band). Gaia DR4 lists no source within 5" of the target. This is a
               statistical recovery rate, not high-resolution imaging: a sensitivity test, not a validation input.
usage: <python> s05_tri.py [runs] [--only=name1,name2]  (with --only, other variants are kept from the existing json)
Writes out/skydex/triceratops.json
"""
import csv, json, sys, time, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
import triceratops.triceratops as tr

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else 10
ONLY = next((a.split("=", 1)[1].split(",") for a in sys.argv[1:] if a.startswith("--only=")), None)
CC = str(HERE / "export" / "gaia_dr4_contrast_curve.csv")
TIC = 235941358
SECTORS = np.array([17, 18, 19, 20, 24, 25, 26])
fit = json.load(open(HERE / "fit_rho.json"))
P, T0 = fit["P_d"][1], fit["T0_btjd"][1]
t, y = [], []
for r in csv.DictReader(open(HERE / "windows.csv")):
    if r["group"] not in ("2min", "200s"): continue
    tt = float(r["btjd"]); ph = (tt - T0 + 0.5 * P) % P - 0.5 * P
    if abs(ph) < 0.25: t.append(ph); y.append(1 + float(r["rel_flux_ppm"]) * 1e-6)
t, y = np.array(t), np.array(y)
edges = np.arange(-0.25, 0.25 + 1e-9, 5 / 1440)
idx = np.digitize(t, edges) - 1
tb = np.array([t[idx == i].mean() for i in range(len(edges) - 1) if (idx == i).sum() > 5])
yb = np.array([y[idx == i].mean() for i in range(len(edges) - 1) if (idx == i).sum() > 5])
oot = np.abs(tb) > 0.05
err = float(np.std(yb[oot]))
depth = float(1 - yb[np.abs(tb) < 0.012].mean())
print(f"folded: {t.size} points -> {tb.size} bins of 5 min, sigma {err * 1e6:.0f} ppm, central depth {depth * 1e6:.0f} ppm")

out = dict(P=P, T0=T0, n_points=int(t.size), n_bins=int(tb.size), bin_sigma_ppm=err * 1e6, depth_ppm=depth * 1e6, variants={})
if ONLY and (HERE / "triceratops.json").exists():
    out["variants"] = json.load(open(HERE / "triceratops.json"))["variants"]
target = tr.target(ID=TIC, sectors=SECTORS)
target.update_star(TIC, "mass", 0.79); target.update_star(TIC, "rad", 0.78); target.update_star(TIC, "Teff", 5510)
aps = target.get_spoc_apertures()
keep = [i for i, a in enumerate(aps) if a is not None]
target.sectors = SECTORS[keep]; aps = [aps[i] for i in keep]
print("apertures for sectors", list(target.sectors))
target.calc_depths(tdepth=depth, all_ap_pixels=aps)
stars0 = target.stars.copy()
out["stars"] = stars0[["ID", "Tmag", "ra", "dec", "sep (arcsec)", "fluxratio", "tdepth"]].head(25).to_dict("records")
print(stars0[["ID", "Tmag", "sep (arcsec)", "fluxratio", "tdepth"]].head(12).to_string())
variants = {
    "default": dict(localise=False, drop=[]),
    "localised": dict(localise=True, drop=[]),
    "loc+poss1": dict(localise=True, drop=["BTP", "BEB", "BEBx2P"]),
    "loc+poss1+rv": dict(localise=True, drop=["BTP", "BEB", "BEBx2P", "EB", "EBx2P", "PEB", "PEBx2P"]),
    "loc+gaiacc": dict(localise=True, drop=[], cc=CC),
    "loc+poss1+rv+gaiacc": dict(localise=True, drop=["BTP", "BEB", "BEBx2P", "EB", "EBx2P", "PEB", "PEBx2P"], cc=CC),
}
for name, v in variants.items():
    if ONLY and name not in ONLY: continue
    target.stars = stars0.copy()
    if v["localise"]:
        far = target.stars["sep (arcsec)"] > 13.0
        target.stars.loc[far, "tdepth"] = 0.0
    fpp, nfpp, scen = [], [], []
    for k in range(RUNS):
        np.random.seed(1000 * len(name) + k)
        t1 = time.time()
        target.calc_probs(time=tb, flux_0=yb, flux_err_0=err, P_orb=P, N=1000000, exptime=5 / 1440, drop_scenario=v["drop"], verbose=0,
                         contrast_curve_file=v.get("cc"), filt="TESS")
        fpp.append(float(target.FPP)); nfpp.append(float(target.NFPP))
        pr = target.probs.groupby("scenario")["prob"].sum().to_dict()
        scen.append({kk: float(vv) for kk, vv in pr.items()})
        print(f"  {name} run {k + 1}/{RUNS}: FPP {target.FPP:.4f}, NFPP {target.NFPP:.2e} ({time.time() - t1:.0f} s)", flush=True)
    mean_s = {kk: float(np.mean([s.get(kk, 0) for s in scen])) for kk in scen[0]}
    out["variants"][name] = dict(drop=v["drop"], localised=v["localise"], contrast_curve="Gaia DR4 recovery curve (Ziegler et al. 2026)" if v.get("cc") else None, runs=RUNS, FPP=fpp, NFPP=nfpp,
                                 FPP_mean=float(np.mean(fpp)), FPP_sd=float(np.std(fpp)), NFPP_mean=float(np.mean(nfpp)),
                                 NFPP_max=float(np.max(nfpp)), scenario_probs_mean=mean_s)
    print(f"{name}: FPP {np.mean(fpp):.4f} +- {np.std(fpp):.4f}, NFPP {np.mean(nfpp):.2e}; top scenarios "
          + ", ".join(f"{kk} {vv:.3f}" for kk, vv in sorted(mean_s.items(), key=lambda x: -x[1])[:5]), flush=True)
    json.dump(out, open(HERE / "triceratops.json", "w"), indent=1, default=str)
