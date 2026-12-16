"""Finder chart: DSS2 Red (SkyView) image, Gaia DR3 sources (G < Glim) propagated to epoch 2027.0, target crosshair,
labelled neighbours, N/E arrows, scale bar. Cluster (astropy, internet).
Usage: dossier_finder.py <name> <ra> <dec> <pmra> <pmdec> <size_arcsec> <out.png> [Glim=19] [extra_label_sid:label ...]"""
import io
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.wcs import WCS  # noqa: E402

name, ra, dec, pmra, pmdec, size, outp = sys.argv[1], *map(float, sys.argv[2:7]), sys.argv[7]
glim = float(sys.argv[8]) if len(sys.argv) > 8 else 19.0
extra = dict(a.split(":", 1) for a in sys.argv[9:])
EP = 2027.0 - 2016.0
url = ("https://skyview.gsfc.nasa.gov/current/cgi/runquery.pl?Survey=DSS2+Red&Pixels=500&Return=FITS"
       f"&Position={ra},{dec}&Size={size / 3600}")
raw = subprocess.run(["curl", "-sSL", "-m", "180", url], capture_output=True).stdout
h = fits.open(io.BytesIO(raw))
img, w = h[0].data.astype(float), WCS(h[0].header)
q = (f"SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag AS g FROM gaiadr3.gaia_source WHERE "
     f"1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{dec},{size / 3600 * 0.75})) AND phot_g_mean_mag < {glim}")
out = subprocess.run(["curl", "-sS", "-m", "90", "https://gea.esac.esa.int/tap-server/tap/sync", "--data-urlencode",
                      "REQUEST=doQuery", "--data-urlencode", "LANG=ADQL", "--data-urlencode", "FORMAT=csv",
                      "--data-urlencode", f"QUERY={q}"], capture_output=True, text=True).stdout
s = pd.read_csv(io.StringIO(out)).fillna({"pmra": 0, "pmdec": 0})
s["ra27"] = s.ra + s.pmra / 3.6e6 / np.cos(np.radians(s.dec)) * EP
s["de27"] = s.dec + s.pmdec / 3.6e6 * EP
fig = plt.figure(figsize=(5.2, 5.6))
ax = fig.add_subplot(projection=w)
lo, hi = np.nanpercentile(img, [5, 99.7])
ax.imshow(img, cmap="gray_r", vmin=lo, vmax=hi, origin="lower")
x, y = w.world_to_pixel_values(s.ra27.values, s.de27.values)
ax.scatter(x, y, s=60, facecolors="none", edgecolors="C0", lw=0.7)
tx, ty = w.world_to_pixel_values(ra + pmra / 3.6e6 / np.cos(np.radians(dec)) * EP, dec + pmdec / 3.6e6 * EP)
r = 22
ax.plot([tx - 2.2 * r, tx - 0.6 * r], [ty, ty], "r", lw=1.6); ax.plot([tx + 0.6 * r, tx + 2.2 * r], [ty, ty], "r", lw=1.6)
ax.plot([tx, tx], [ty - 2.2 * r, ty - 0.6 * r], "r", lw=1.6); ax.plot([tx, tx], [ty + 0.6 * r, ty + 2.2 * r], "r", lw=1.6)
for row, xi, yi in zip(s.itertuples(), x, y):
    lab = extra.get(str(row.source_id))
    d = np.hypot((row.ra - ra) * np.cos(np.radians(dec)), row.dec - dec) * 3600
    inside = 0 <= xi < img.shape[1] and 0 <= yi < img.shape[0]
    if inside and (lab or (d > 12 and row.g < glim - 2.5 and d < size * 0.45)):
        ax.text(xi + 8, yi + 8, lab or f"G={row.g:.1f}", color="C0" if not lab else "C2", fontsize=7)
pix = abs(w.wcs.cdelt[0] if w.wcs.has_cd() is False else w.pixel_scale_matrix[0, 0]) * 3600
L = 30 / pix
ny, nx = img.shape
ax.plot([nx * 0.06, nx * 0.06 + L], [ny * 0.05, ny * 0.05], "k", lw=2)
ax.text(nx * 0.06, ny * 0.07, '30"', fontsize=8)
ax.set_title(f"{name}  (DSS2 R; circles: Gaia DR3 G<{glim:g} at epoch 2027.0)\n"
             f"RA/Dec (J2000, ep 2027.0) at crosshair; field {size / 60:.1f}'", fontsize=8)
ax.set_xlim(-0.5, nx - 0.5); ax.set_ylim(-0.5, ny - 0.5)
ax.coords[0].set_axislabel("RA"); ax.coords[1].set_axislabel("Dec")
plt.tight_layout(); plt.savefig(outp, dpi=150)
print("saved", outp, "| DSS image epoch header DATE-OBS:", h[0].header.get("DATE-OBS", "?"), "| N gaia", len(s))
