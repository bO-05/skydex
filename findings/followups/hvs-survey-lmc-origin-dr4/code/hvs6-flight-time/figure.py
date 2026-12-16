"""Plot the eight sensitivity runs from audit.py. Requires Matplotlib and NumPy."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "encounters.csv").open()))
ink, fog, amber = "#152D3A", "#4B626F", "#944212"
fig = plt.figure(figsize=(10.8, 6.3), facecolor="white")
ax = fig.add_axes([0.095, 0.238, 0.855, 0.494])
fig.text(.043, .925, "HVS 6    /    GAIA DR4                                     LARGE MAGELLANIC CLOUD", color=fog, fontsize=11, weight="bold")
fig.text(.043, .839, "Could the star have made the trip in time?", fontsize=22, weight="bold", color=ink)
fig.text(.043, .777, "Paths that came within 5 kpc of the Cloud’s centre, out of 4,096 per model", color=fog, fontsize=13)
ax.set(xlim=(0,240), ylim=(-6,366), xticks=np.arange(0,241,30), yticks=[0,100,200,300])
ax.axvspan(15,103, color="#FFEACC", alpha=.85)
ax.axvline(62, color="#B86228", lw=1.6, ls="--", ymax=.51)
ax.axvline(103, color="#B86228", lw=1.1, ymax=.84)
ax.text(59,279,"Estimated age",color=amber,ha="center",fontsize=12,weight="bold")
ax.text(59,241,"62 million years",color=amber,ha="center",fontsize=12)
ax.text(59,207,"1σ range  15–103",color=amber,ha="center",fontsize=11)
ax.text(121,340,"No paths by 103 Myr",fontsize=11,color=ink,ha="center",weight="bold")
for label, color, level in [("Kreuzer","#00776C",303),("Han","#344BB1",209)]:
    curves = np.array([[int(row["inside_5kpc"]) for row in rows if row["distance"]==label
                        and float(row["mw_1e12_msun"])==mw and int(row["lmc_1e11_msun"])==lmc]
                       for mw in (0.8,1.5) for lmc in (1,2)])
    x = np.arange(1,401)
    ax.fill_between(x, curves.min(axis=0), curves.max(axis=0), color=color, alpha=.15)
    for curve in curves:
        ax.plot(x,curve,color=color,lw=1.45,alpha=.96)
    ax.text(226,level,label,ha="center",va="center",color=color,weight="bold",fontsize=11,
            bbox=dict(facecolor="white",edgecolor="none",pad=2.5))
ax.annotate("First entries\nby 145–153 Myr",xy=(147,4),xytext=(131,88),ha="center",
            bbox=dict(facecolor="white",edgecolor="none",pad=2),arrowprops=dict(arrowstyle="->",color=ink,linewidth=1.1),color=ink,fontsize=11)
ax.spines[:].set_visible(False)
ax.tick_params(colors=fog, length=0, pad=7, labelsize=11)
ax.grid(axis="y",color="#D5DEE2",linewidth=.8)
ax.set_axisbelow(True)
ax.set_xlabel("Millions of years before today",color=ink,fontsize=12,labelpad=10)
fig.text(.043,.078,"Each colour spans four gravity models at one distance estimate. The age range is not a hard limit.",fontsize=11,color=ink)
fig.text(.043,.032,"Alhwyn  •  ESA Gaia / DPAC  •  Han et al. (2025)  •  Kreuzer et al. (2020)  •  Model by A. Panigrahi",fontsize=10,color=fog)
dest = here.parents[1]/"assets"/here.name
dest.mkdir(exist_ok=True,parents=True)
fig.savefig(dest/"flight.png",dpi=140)
