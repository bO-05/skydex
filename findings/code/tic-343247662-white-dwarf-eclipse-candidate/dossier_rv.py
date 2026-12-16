"""Hypothetical RV curves and observing windows for TIC 343247662."""
import json

import astropy.units as u
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from astropy.coordinates import AltAz, EarthLocation, SkyCoord, get_sun  # noqa: E402
from astropy.time import Time  # noqa: E402

G, MSUN = 6.674e-11, 1.989e30
SITE = EarthLocation.from_geodetic(-70.7366 * u.deg, -30.2407 * u.deg, 2722 * u.m)
from pathlib import Path
from astropy.utils import iers
iers.conf.auto_download = False
OUT = Path("outputs/dossiers")
OUT.mkdir(parents=True,exist_ok=True)
base = Path(__file__).resolve().parent


def K(P_d, m_other, m_tot, i_deg):
    return (2 * np.pi * G / (P_d * 86400)) ** (1 / 3) * m_other * MSUN * np.sin(np.radians(i_deg)) / \
        (m_tot * MSUN) ** (2 / 3) / 1e3


def nights(name, ra, dec):
    coo = SkyCoord(ra * u.deg, dec * u.deg)
    t = Time("2026-12-14T00:00") + np.arange(0, 200 * 24 * 12) * 5 * u.min
    fr = AltAz(obstime=t, location=SITE)
    ok = (coo.transform_to(fr).alt.deg > 30) & (get_sun(t).transform_to(fr).alt.deg < -12)
    night = (t - 16 * u.hour).datetime64.astype("datetime64[D]")             # local-evening date (UTC-4)
    df = pd.DataFrame(dict(night=night, ok=ok, t=t.isot))
    g = df[df.ok].groupby("night").agg(hours=("ok", lambda x: len(x) * 5 / 60), first_utc=("t", "min"),
                                       last_utc=("t", "max")).reset_index()
    g.to_csv(f"{OUT}/{name}_nights.csv", index=False)
    m = g.assign(month=g.night.astype(str).str[:7]).groupby("month").hours.agg(["count", "mean"]).round(1)
    print(f"{name}: nights with time at alt>30 & Sun<-12 at Cerro Pachon, per month (count, mean hours):")
    print(m.to_string())
    return g


summary = {}
# ---------------- TIC 343247662 ----------------
ph = np.linspace(0, 1, 400)
e = json.load(open(base/"tic343247662_ephemeris.json"))
P = e["P_d"]
fig, ax = plt.subplots(figsize=(6, 3.4))
res = []
for m2, c in [(0.05, "C0"), (0.08, "C1"), (0.12, "C2")]:
    k1 = K(P, m2, 0.57 + m2, 84)
    ax.plot(ph, -k1 * np.sin(2 * np.pi * ph), c, lw=2, label=f"(a) WD + {m2} Msun at 3.17 h: K1 = {k1:.0f}")
    res.append(("a", m2, k1))
kd = K(2 * P, 0.55, 1.10, 88)
ph2 = ph
ax.plot(ph2, -kd * np.sin(2 * np.pi * ph2), "k", lw=1.5,
        label=f"(b) 0.55+0.55 DWD at 6.34 h: K = {kd:.0f} each, double-lined")
ax.plot(ph2, kd * np.sin(2 * np.pi * ph2), "k", ls="--", lw=1)
ax.set_xlabel("Phase of each model (different periods, no shared time axis)")
ax.set_ylabel("RV - gamma (km/s)"); ax.legend(fontsize=6.3, loc="lower left")
ax.set_title("TIC 343247662: hypothetical RV scales (88° pair does not eclipse)", fontsize=9)
plt.tight_layout(); plt.savefig(f"{OUT}/tic343247662_rv.png", dpi=150); plt.close()
res.append(("b", 0.55, kd))
print("TIC 343247662 K:", [(a, b, round(c)) for a, b, c in res])
summary["tic343247662"] = [dict(scenario=a, m2=b, K=c) for a, b, c in res]
nights("tic343247662", 240.86561614, -65.86409733)
json.dump(summary, open(f"{OUT}/rv_predictions.json", "w"), indent=1, default=float)
