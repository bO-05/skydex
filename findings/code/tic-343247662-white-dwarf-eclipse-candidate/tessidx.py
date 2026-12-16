"""Index of every SPOC 2-min ('lc') and 20-s ('fast-lc') light curve, from MAST's bulk-download scripts.

Files are fetched from the AWS open-data mirror (stpubdata), not the MAST portal, so we do not compete with
other jobs' MAST portal downloads.
"""
from __future__ import annotations

import io
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests

SCRIPT = "https://archive.stsci.edu/missions/tess/download_scripts/sector/tesscurl_sector_{s}_{kind}.sh"
S3 = "https://stpubdata.s3.amazonaws.com/tess/public/tid/s{s:04d}/{a}/{b}/{c}/{d}/{fn}"
PAT = re.compile(r"(tess\d{13}-s(\d{4})-(\d{16})-(\d{4})-[a-z]_(?:fast-)?(?:lc|tp)\.fits)")   # lc or tp (pixel) files


def s3_url(fn: str) -> str:
    m = PAT.search(fn)
    s, tid = int(m.group(2)), m.group(3)
    return S3.format(s=s, a=tid[0:4], b=tid[4:8], c=tid[8:12], d=tid[12:16], fn=m.group(1))


def sector_files(sector: int, kind: str, tries: int = 4) -> pd.DataFrame:
    for k in range(tries):
        try:
            r = requests.get(SCRIPT.format(s=sector, kind=kind), timeout=300)
            if r.status_code == 404:
                return pd.DataFrame(columns=["tic", "sector", "cadence", "fname"])
            r.raise_for_status()
            break
        except Exception:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(15 * (k + 1))
    fns = sorted({m.group(1) for m in PAT.finditer(r.text)})
    tic = np.array([int(PAT.search(f).group(3)) for f in fns], dtype=np.int64)
    return pd.DataFrame({"tic": tic, "sector": np.int16(sector), "cadence": "20s" if kind == "fast-lc" else "120s",
                         "fname": fns})


def build(out: Path, sectors=range(1, 120)) -> pd.DataFrame:
    parts = []
    for s in sectors:
        for kind in ("lc", "fast-lc"):
            d = sector_files(s, kind)
            if len(d):
                parts.append(d)
                print(f"s{s:03d} {kind}: {len(d)}", flush=True)
    df = pd.concat(parts, ignore_index=True)
    df.to_parquet(out)
    return df


def fetch(fname: str, dest: Path, tries: int = 4) -> Path:
    """Download one light curve from S3 (cached)."""
    p = dest / fname
    if p.exists() and p.stat().st_size > 0:
        return p
    dest.mkdir(parents=True, exist_ok=True)
    for k in range(tries):
        try:
            r = requests.get(s3_url(fname), timeout=180)
            r.raise_for_status()
            tmp = p.with_suffix(".part")
            tmp.write_bytes(r.content)
            tmp.rename(p)
            return p
        except Exception:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def read_lc(path: Path, flux: str = "PDCSAP_FLUX") -> dict:
    """Quality-masked, median-normalised SPOC light curve (BTJD)."""
    from astropy.io import fits
    with fits.open(path, memmap=False) as h:
        d, hd = h[1].data, h[0].header
        t = np.asarray(d["TIME"], float)
        f = np.asarray(d[flux], float)
        e = np.asarray(d[flux + "_ERR"], float)
        q = np.asarray(d["QUALITY"], int)
        ok = np.isfinite(t) & np.isfinite(f) & np.isfinite(e) & (q == 0)
        med = np.nanmedian(f[ok]) if ok.any() else np.nan
        return {"t": t[ok], "f": f[ok] / med, "e": e[ok] / med, "tic": int(hd.get("TICID", 0)),
                "sector": int(hd.get("SECTOR", 0)), "tmag": float(hd.get("TESSMAG", np.nan) or np.nan),
                "ra": float(hd.get("RA_OBJ", np.nan) or np.nan), "dec": float(hd.get("DEC_OBJ", np.nan) or np.nan),
                "teff": float(hd.get("TEFF", np.nan) or np.nan), "radius": float(hd.get("RADIUS", np.nan) or np.nan),
                "crowdsap": float(h[1].header.get("CROWDSAP", np.nan) or np.nan),
                "exptime_s": float(h[1].header.get("TIMEDEL", np.nan)) * 86400.0}


def to_npz(fits_path: Path, out_dir: Path) -> Path:
    """Compact per-file npz: t (BTJD, f8), PDCSAP f/e and SAP fsap (median-normalised, f4), centroids, background."""
    from astropy.io import fits
    with fits.open(fits_path, memmap=False) as h:
        d, hd, h1 = h[1].data, h[0].header, h[1].header
        t = np.asarray(d["TIME"], float)
        q = np.asarray(d["QUALITY"], int)
        f = np.asarray(d["PDCSAP_FLUX"], float)
        ok = np.isfinite(t) & (q == 0) & np.isfinite(f)
        med = np.nanmedian(f[ok]) if ok.any() else np.nan
        sap = np.asarray(d["SAP_FLUX"], float)
        smed = np.nanmedian(sap[ok]) if ok.any() else np.nan
        arr = dict(t=t[ok], f=(f[ok] / med).astype(np.float32),
                   e=(np.asarray(d["PDCSAP_FLUX_ERR"], float)[ok] / med).astype(np.float32),
                   fsap=(sap[ok] / smed).astype(np.float32),
                   bkg=(np.asarray(d["SAP_BKG"], float)[ok] / smed).astype(np.float32),
                   cx=np.asarray(d["MOM_CENTR1"], np.float32)[ok], cy=np.asarray(d["MOM_CENTR2"], np.float32)[ok])
        meta = dict(tic=int(hd.get("TICID", 0)), sector=int(hd.get("SECTOR", 0)), camera=int(hd.get("CAMERA", 0)),
                    ccd=int(hd.get("CCD", 0)), tmag=float(hd.get("TESSMAG") or np.nan),
                    ra=float(hd.get("RA_OBJ") or np.nan), dec=float(hd.get("DEC_OBJ") or np.nan),
                    teff=float(hd.get("TEFF") or np.nan), radius=float(hd.get("RADIUS") or np.nan),
                    crowdsap=float(h1.get("CROWDSAP") or np.nan), flfrcsap=float(h1.get("FLFRCSAP") or np.nan),
                    exptime_s=float(h1.get("TIMEDEL", np.nan)) * 86400.0, cdpp1h=float(h1.get("CDPP1_0") or np.nan))
    cad = "20s" if meta["exptime_s"] < 60 else "120s"
    out = out_dir / f"tic{meta['tic']}" / f"tic{meta['tic']}_s{meta['sector']:03d}_{cad}.npz"
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez(out, **arr, **{k: np.asarray(v) for k, v in meta.items()})
    return out
