import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
d = pd.read_csv(sys.argv[1]); P = float(sys.argv[2]); title = sys.argv[3]; out = sys.argv[4]; T14 = float(sys.argv[5]) if len(sys.argv) > 5 else 3.3
if abs(P - 0.1320661355) < 1e-7:
    title = "TIC 343247662: fixed TESS ephemeris, estimated band medians, formal errors"
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
for a, f, col in [(ax[0], "c", "#1f77b4"), (ax[1], "o", "#d62728")]:
    s = d[d["F"] == f]; fo = s[np.abs(s["phase"]) > 0.03]["uJy"].median()
    tmin = s["phase"]*P*1440; rel = s["uJy"]/fo
    a.errorbar(tmin, rel, yerr=s["duJy"]/fo, fmt=".", ms=3, color=col, alpha=0.5, elinewidth=0.5)
    a.axvspan(-T14/2, T14/2, color="0.85", zorder=0, label="TESS T14 = %.1f min" % T14)
    a.set_xlim(-15, 15); a.set_ylim(-0.6, 1.8); a.set_xlabel("minutes from predicted mid-eclipse (TESS ephemeris)")
    a.set_title("ATLAS %s, %d pts (%d–%d)" % (f, len(s), 1858.87 + s["MJD"].min()/365.25, 1858.87 + s["MJD"].max()/365.25)); a.legend(loc="lower left", fontsize=8)
ax[0].set_ylabel("relative flux")
fig.suptitle(title, fontsize=10); fig.tight_layout(); fig.savefig(out, dpi=130)
