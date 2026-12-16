import sys, numpy as np, pandas as pd
d = pd.read_csv(sys.argv[1]); P = float(sys.argv[2]); half = float(sys.argv[3])/1440/P/2
for filt in ["o", "c", "both"]:
    s = d if filt == "both" else d[d["F"] == filt]
    fo = {f: s[(s["F"] == f) & (np.abs(s["phase"]) > 3*half)]["uJy"].median() for f in "oc"}
    rel = s["uJy"].values / s["F"].map(fo).values
    offs = np.linspace(-4*half, 4*half, 161); dep = []
    for o in offs:
        ii = np.abs(s["phase"].values - o) < 0.6*half
        dep.append(1 - rel[ii].mean() if ii.sum() else np.nan)
    dep = np.array(dep); k = np.nanargmax(dep)
    # centroid of the depth curve above half max
    m = dep > 0.5*dep[k]; cen = np.sum(offs[m]*dep[m])/np.sum(dep[m])
    print("%-4s peak depth %.2f at phase offset %+.4f (%+.2f min); half-max centroid %+.2f min" % (filt, dep[k], offs[k], offs[k]*P*1440, cen*P*1440))
# split by year (does the dip stay on ephemeris?)
d["yr"] = (d["MJD"] - 59580)//365.25
for y, s in d.groupby("yr"):
    fo = {f: s[(s["F"] == f) & (np.abs(s["phase"]) > 3*half)]["uJy"].median() for f in "oc"}
    rel = s["uJy"].values / s["F"].map(fo).values; ii = np.abs(s["phase"].values) < 0.6*half
    print("season %d (MJD %.0f-%.0f): n=%d in=%d mean in-eclipse rel flux %.2f" % (2022+y, s["MJD"].min(), s["MJD"].max(), len(s), ii.sum(), rel[ii].mean() if ii.sum() else np.nan))
