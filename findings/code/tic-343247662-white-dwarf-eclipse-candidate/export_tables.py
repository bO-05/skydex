"""Export both revision tables from the fresh fold_atlas.py _with_bjd.csv output and sector JSON. Run from a writable output directory."""
import sys
import csv
import json
from pathlib import Path
data = Path(__file__).resolve().parent
with open("atlas_forced_photometry_fold.csv","w",newline="") as dst:
    out = csv.writer(dst)
    out.writerow("mjd_utc,bjd_tdb,band,flux_ujy,flux_err_ujy,mag5sig,chi_n,phase".split(","))
    # Use the freshly computed phase. Last digits may differ from historical rounding.
    with open(sys.argv[1]) as new:
        for r in csv.DictReader(new):
            phase = float(r["phase"])
            bjd = float(r["bjd_tdb"])
            out.writerow([r["MJD"],f"{bjd:.7f}",r["F"],r["uJy"],r["duJy"],r["mag5sig"],r["chi/N"],f"{phase:.8f}"])
with (data/"tic343247662_ephemeris.json").open() as src, open("tess_eclipse_times.csv","w",newline="") as dst:
    out = csv.writer(dst)
    out.writerow("sector,cadence_s,cycle_label,tc_btjd,tc_bjd_tdb,sigma_min,n_in_eclipse,chi2r_sector,o_minus_c_s_published".split(","))
    for r in json.load(src)["sectors"]:
        t = r["tc_btjd"]
        out.writerow([r["sector"],r["cad"],r["n_cycle"],t,f"{t+2457000:.7f}",r["sig_min"],r["n_in"],f"{r['chi2r']:.4f}",f"{r['o_minus_c_s']:.3f}"])
