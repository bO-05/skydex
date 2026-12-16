import numpy as np
import pandas as pd
from scipy.stats import norm

d = pd.read_csv("scores.csv")
a = pd.read_csv("april.csv").iloc[0]
b = pd.read_csv("fields.csv").set_index("expnum").loc[636035]
ra = b.xra + a.east / (3600 * np.cos(np.radians(b.xde)))
dec = b.xde + a.north / 3600
print(
    "April centroid (deg)",
    ra,
    dec,
    "offset (arcsec)",
    np.hypot(a.east, a.north),
    "fixed S/N",
    a.snr,
)
print(
    "April model–Horizons separation in arcsec",
    3600
    * np.hypot(
        (b.xra - b.horizons_ra) * np.cos(np.radians(b.xde)), b.xde - b.horizons_dec
    ),
)
zone = (d.x**2 + d.y**2 >= 81).to_numpy()
keys = [k for k in d.columns[2:] if k != "636035"]
m = d[keys].values.T
rank = np.array(
    [
        norm.ppf((np.searchsorted(np.sort(s[zone]), s) + 0.5) / (zone.sum() + 1))
        for s in m
    ]
)
print("Exposure order", keys, "fixed values", m[:, 684])
for name, S in [("clipped", np.clip(m, -3, 3)), ("rank", rank)]:
    for group, u in [("all five", S), ("March", S[:2]), ("May and July", S[2:])]:
        y = u.sum(axis=0)
        print(
            name,
            group,
            "score",
            y[684],
            "as strong or stronger",
            int(sum(y[zone] >= y[684])),
            "of",
            sum(zone),
        )
