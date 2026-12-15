"""Reproduce the J0933 field screen. Python 3, astropy, numpy, requests."""

from pathlib import Path
import hashlib
import requests
import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord
from astropy.wcs import WCS
from astropy.table import Table
from io import BytesIO


def get(name, url, digest):
    p = Path(name)
    if not p.exists():
        response = requests.get(url, timeout=120, stream=True)
        response.raise_for_status()
        payload = response.raw.read()
        if hashlib.sha256(payload).hexdigest() != digest:
            raise ValueError(url)
        p.write_bytes(payload)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
    return p


def tap(url, q):
    response = requests.get(
        url,
        params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="votable", QUERY=q),
        timeout=120,
    )
    response.raise_for_status()
    if b"OVERFLOW" in response.content or b"ERROR" in response.content:
        raise ValueError(response.text[:500])
    return Table.read(BytesIO(response.content), format="votable")


lat = get(
    "gll_psc_v41.fit",
    "https://fermi.gsfc.nasa.gov/ssc/data/access/lat/psc/gll_psc_v41.fit",
    "057fc22a17c20d7e05500da78d93566f98b59b0648d86dea0f625b8e71c281de",
)
evt = get(
    "evt.gz",
    "https://cxc.cfa.harvard.edu/cdaftp/byobsid/3/14813/primary/acisf14813N003_evt2.fits.gz",
    "6487145979d5b126bc0be55741c96b8cdbae14a0174e1ad7751120fbe5cc3663",
)
a = fits.getdata(lat, 1)
base = (a["Flags"] == 0) & (abs(a["GLAT"]) > 3) & (a["Conf_95_SemiMajor"] > 0)
sel = (
    base
    & (a["Variability_Index"] < 30)
    & (a["LP_beta"] > 0)
    & (a["LP_SigCurv"] >= 10)
    & (a["LP_EPeak"] >= 500)
    & (a["LP_EPeak"] <= 5000)
)
base &= a["GLON"] > 180
sel &= base
for mask in [base, sel]:
    print(len(a[mask]), np.unique(a["CLASS1"][mask], return_counts=True))
blank = sel.copy()
for col in ("CLASS1", "CLASS2", "ASSOC1", "ASSOC2"):
    blank &= a[col] == ""
s = a[blank][np.argmax(a["LP_SigCurv"][blank])]
print(len(a[blank]), s["Source_Name"], s["ASSOC_FGL"])
for k in [
    "RAJ2000",
    "DEJ2000",
    "Conf_95_SemiMajor",
    "Conf_95_SemiMinor",
    "Conf_95_PosAng",
    "LP_SigCurv",
    "LP_EPeak",
    "Unc_LP_EPeak",
    "Variability_Index",
    "Energy_Flux100",
    "Unc_Energy_Flux100",
]:
    print(k, s[k])
print("annual sqrt TS minimum", min(s["Sqrt_TS_History"]))
for f in np.split(s["Flux_History"].astype(float), 2):
    print("mean", f.mean())
center = SkyCoord(float(str(s["RAJ2000"])), float(str(s["DEJ2000"])), unit="deg")
cone = " WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',143.4451,-62.5446,0.04))"
x = tap(
    "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync",
    "SELECT name,ra,dec,error_ellipse_r0,b_flux_ap,b_flux_ap_lo,b_flux_ap_hi,conf_flag,extent_flag FROM csc"
    + cone,
)
g = tap(
    "https://gea.esac.esa.int/tap-server/tap/sync",
    "SELECT source_id,ra,dec FROM gaiadr3.gaia_source" + cone,
)
sky = SkyCoord(x["ra"], x["dec"], unit="deg")
sep = sky.match_to_catalog_sky(SkyCoord(g["ra"], g["dec"], unit="deg"))[1].arcsec
pa = center.position_angle(sky).rad - np.deg2rad(float(s["Conf_95_PosAng"]))
r = center.separation(sky).deg * np.hypot(
    np.cos(pa) / s["Conf_95_SemiMajor"], np.sin(pa) / s["Conf_95_SemiMinor"]
)
print(
    "CSC",
    len(x),
    "Gaia",
    len(g),
    "inside",
    sum(r < 1),
    "control",
    sum((r >= 1) & (r < 2.5)),
)
h = fits.getheader(evt, 1)
e = fits.getdata(evt, 1)
w = WCS(naxis=2)
for attr, key in [
    ("ctype", "TCTYP"),
    ("crval", "TCRVL"),
    ("crpix", "TCRPX"),
    ("cdelt", "TCDLT"),
]:
    setattr(w.wcs, attr, [h[key + str(i)] for i in (11, 12)])
print(h["DATE-OBS"], h["OBSERVER"], h["TIMEDEL"])
energy = e["energy"]
early = e["time"] < (h["TSTART"] + h["TSTOP"]) / 2
for j in np.where(r < 2.5)[0]:
    print(x[j], r[j], sep[j], center.separation(sky[j]).arcsec)
    u, v = w.all_world2pix(sky[j].ra.deg, sky[j].dec.deg, 1)
    d = np.hypot(e["x"] - u, e["y"] - v) * abs(w.wcs.cdelt[0]) * 3600
    for lo, hi in [(500, 2000), (2000, 7000), (500, 7000)]:
        band = (energy >= lo) & (energy < hi)
        on = band & (d < 2)
        off = band & (d >= 5) & (d < 15)
        print(
            lo,
            hi,
            "on/off by half",
            [(int(np.sum(on & t)), int(np.sum(off & t))) for t in (early, ~early)],
            "net",
            np.sum(on) - np.sum(off) / 50,
        )
    print("energies eV", np.sort(energy[on]))
    print(
        "compare",
        x["name"][j],
        r[j],
        sep[j],
        np.sum(on),
        np.sum(on & (energy < 2000)),
        np.histogram(energy[on], bins=[500, 1000, 1500, 2000, 2500, 3000, 7000])[0],
    )
