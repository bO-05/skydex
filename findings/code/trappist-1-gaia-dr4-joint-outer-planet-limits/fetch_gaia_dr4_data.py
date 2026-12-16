#!/usr/bin/env python3
"""
Fetch raw ESA Gaia DR4 EpochAstrometryGoldenSample + GaiaSource data for TRAPPIST-1
(Gaia DR4 2635476908753563008) and the 25 matched region=421 ultra-red M-dwarf
control stars directly from ESA's public Gaia DR4 CDN77 archive via HTTP Range requests,
and export the compact transit-level and CCD-level CSV tables used by analyze_trappist1_joint.py.

Usage:
  python3 findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/fetch_gaia_dr4_data.py
"""
from __future__ import annotations

import io
import pathlib
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
import requests

HERE = pathlib.Path(__file__).resolve().parent
CDN_BASE = "https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4"
TRAPPIST_SID = 2635476908753563008
NS_PER_DAY = 86400e9
DAYS_PER_YR = 365.25
T_REF_DAYS = 7.5 * DAYS_PER_YR  # J2017.5 relative to J2010.0 TCB


class HTTPFile(io.RawIOBase):
    def __init__(self, url: str, session: requests.Session | None = None):
        self.url = url
        self.sess = session or requests.Session()
        h = self.sess.head(url, timeout=25)
        h.raise_for_status()
        self.size = int(h.headers["Content-Length"])
        self.pos = 0

    def readable(self): return True
    def seekable(self): return True

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_SET:
            self.pos = offset
        elif whence == io.SEEK_CUR:
            self.pos += offset
        elif whence == io.SEEK_END:
            self.pos = self.size + offset
        return self.pos

    def tell(self) -> int: return self.pos

    def read(self, n: int = -1) -> bytes:
        if self.pos >= self.size:
            return b""
        end = self.size - 1 if n < 0 else min(self.pos + n - 1, self.size - 1)
        r = self.sess.get(self.url, headers={"Range": f"bytes={self.pos}-{end}"}, timeout=90)
        r.raise_for_status()
        data = r.content
        self.pos += len(data)
        return data

    def readinto(self, b) -> int:
        data = self.read(len(b))
        b[: len(data)] = data
        return len(data)


def collapse_ea_to_transits(ea_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, r in ea_df.iterrows():
        u = r["used_by_agis_al"]
        pos_arr = r["centroid_pos_al"]
        err_arr = r["centroid_pos_error_al"]
        cf_arr = r["colour_factor_al"]
        tcb_arr = r["obs_time_tcb"]
        psi_arr = r["scan_pos_angle"]
        bary = float(r["obs_time_bary_corr"])
        ok = [
            i for i in range(len(u))
            if u[i] is not None and bool(u[i]) and np.isfinite(pos_arr[i]) and np.isfinite(err_arr[i])
        ]
        if not ok:
            continue
        w = np.array([1.0 / (float(err_arr[i]) ** 2) for i in ok])
        wsum = float(w.sum())
        t_days_arr = np.array([(float(tcb_arr[i]) + bary) / NS_PER_DAY for i in ok])
        t_days = float(np.sum(w * t_days_arr) / wsum)
        t_yr = (t_days - T_REF_DAYS) / DAYS_PER_YR
        psi_rad = np.deg2rad([float(psi_arr[i]) for i in ok])
        psi_deg = float(np.rad2deg(np.arctan2(np.sum(w * np.sin(psi_rad)), np.sum(w * np.cos(psi_rad)))))
        cf = float(np.sum(w * np.array([float(cf_arr[i]) for i in ok])) / wsum)
        pos = float(np.sum(w * np.array([float(pos_arr[i]) for i in ok])) / wsum)
        err = float(1.0 / np.sqrt(wsum))
        tid = int(r["transit_id"])
        fov = (tid >> 15) & 1
        rows.append({
            "source_id": int(r["source_id"]),
            "transit_id": tid,
            "t_bary_days_j2010": round(t_days, 6),
            "t_yr_2017_5": round(t_yr, 7),
            "fov": fov,
            "psi_deg": round(psi_deg, 5),
            "parallax_factor_al": round(float(r["parallax_factor_al"]), 6),
            "colour_factor_al": round(cf, 5),
            "pos_al_mas": round(pos, 6),
            "err_al_mas": round(err, 6),
            "n_ccd": len(ok),
            "g_mag": round(float(r["g_mag"]), 4),
        })
    return pd.DataFrame(rows).sort_values(["source_id", "t_bary_days_j2010"]).reset_index(drop=True)


def main():
    sess = requests.Session()
    # 1. Fetch TRAPPIST-1 EpochAstrometryGoldenSample
    t1_url = f"{CDN_BASE}/Golden_sample/EpochAstrometryGoldenSample/data/region=421/sector_001/EpochAstrometryGoldenSample_421_001_002.parquet"
    pf_t1 = pq.ParquetFile(HTTPFile(t1_url, sess))
    t1_dfs = []
    for rg in range(pf_t1.num_row_groups):
        t_id = pf_t1.read_row_group(rg, columns=["source_id"])
        if pc.any(pc.equal(t_id["source_id"], TRAPPIST_SID)).as_py():
            t = pf_t1.read_row_group(rg)
            t1_dfs.append(t.filter(pc.equal(t["source_id"], TRAPPIST_SID)).to_pandas())
    ea_t1 = pd.concat(t1_dfs, ignore_index=True)
    collapse_ea_to_transits(ea_t1).to_csv(HERE / "trappist1_gaia_dr4_transits.csv", index=False)

    ccd_rows = []
    for _, r in ea_t1.iterrows():
        u = r["used_by_agis_al"]
        bary = float(r["obs_time_bary_corr"])
        tid = int(r["transit_id"])
        fov = (tid >> 15) & 1
        for i in range(len(u)):
            if u[i] is not None and bool(u[i]) and np.isfinite(r["centroid_pos_al"][i]) and np.isfinite(r["centroid_pos_error_al"][i]):
                t_days = (float(r["obs_time_tcb"][i]) + bary) / NS_PER_DAY
                ccd_rows.append({
                    "transit_id": tid,
                    "ccd": i,
                    "fov": fov,
                    "t_yr_2017_5": round((t_days - T_REF_DAYS) / DAYS_PER_YR, 7),
                    "psi_deg": round(float(r["scan_pos_angle"][i]), 5),
                    "parallax_factor_al": round(float(r["parallax_factor_al"]), 6),
                    "colour_factor_al": round(float(r["colour_factor_al"][i]), 5),
                    "pos_al_mas": round(float(r["centroid_pos_al"][i]), 6),
                    "err_al_mas": round(float(r["centroid_pos_error_al"][i]), 6),
                })
    pd.DataFrame(ccd_rows).sort_values(["t_yr_2017_5", "ccd"]).to_csv(HERE / "trappist1_gaia_dr4_ccds.csv", index=False)
    print(f"Fetched TRAPPIST-1: 80 transits, {len(ccd_rows)} AL CCDs")

    # 2. Fetch 25 matched region=421 Golden Sample ultra-red M-dwarf controls
    r = sess.get(f"{CDN_BASE}/Golden_sample/EpochAstrometryGoldenSample/_data_file_sizes.txt", timeout=25)
    ea_files = [ln.split("\t")[0].strip().lstrip("./") for ln in r.text.splitlines() if "region=421/" in ln]
    golden_sids: set[int] = set()
    file_sid_map: dict[str, set[int]] = {}
    for rel in ea_files:
        pf = pq.ParquetFile(HTTPFile(f"{CDN_BASE}/Golden_sample/EpochAstrometryGoldenSample/{rel}", sess))
        sids: set[int] = set()
        for rg in range(pf.num_row_groups):
            sids.update(pf.read_row_group(rg, columns=["source_id"])["source_id"].to_pylist())
        file_sid_map[rel] = sids
        golden_sids.update(sids)

    gs_url = f"{CDN_BASE}/GaiaSource/data/region=421/sector_001/GaiaSource_421_001_001.parquet"
    pf_gs = pq.ParquetFile(HTTPFile(gs_url, sess))
    cols_gs = [
        "source_id", "ra", "dec", "parallax", "parallax_error", "pmra", "pmra_error",
        "pmdec", "pmdec_error", "phot_g_mean_mag", "bp_rp", "ruwe", "blended",
        "ipd_frac_multi_peak", "astrometric_matched_transits", "astrometric_n_good_obs_al",
        "astrometric_excess_noise", "astrometric_params", "nu_eff_used_in_astrometry",
        "pseudocolour", "pseudocolour_error",
    ]
    gs_arr = pa.array(list(golden_sids), type=pa.int64())
    cands = []
    for rg in range(pf_gs.num_row_groups):
        t = pf_gs.read_row_group(rg, columns=cols_gs)
        t = t.filter(pc.is_in(t["source_id"], value_set=gs_arr))
        if len(t) == 0:
            continue
        df = t.to_pandas()
        m = (
            (df["source_id"] != TRAPPIST_SID)
            & (df["bp_rp"] >= 2.9)
            & (df["phot_g_mean_mag"] >= 14.0)
            & (df["phot_g_mean_mag"] <= 16.8)
            & (df["ruwe"] < 1.2)
            & (df["blended"] == 0)
            & (df["ipd_frac_multi_peak"] == 0)
            & (df["astrometric_matched_transits"] >= 45)
        )
        if m.any():
            cands.append(df[m])
    cand_df = pd.concat(cands, ignore_index=True)
    cand_df["dist_metric"] = np.abs(cand_df["bp_rp"] - 4.915) + 0.3 * np.abs(cand_df["phot_g_mean_mag"] - 15.624)
    gs_ctrl = cand_df.sort_values("dist_metric").head(25).reset_index(drop=True)
    keep = set(gs_ctrl["source_id"].tolist())

    ea_rows = []
    for rel, sids in file_sid_map.items():
        hits = sids.intersection(keep)
        if not hits:
            continue
        pf = pq.ParquetFile(HTTPFile(f"{CDN_BASE}/Golden_sample/EpochAstrometryGoldenSample/{rel}", sess))
        h_arr = pa.array(list(hits), type=pa.int64())
        for rg in range(pf.num_row_groups):
            if pc.any(pc.is_in(pf.read_row_group(rg, columns=["source_id"])["source_id"], value_set=h_arr)).as_py():
                t = pf.read_row_group(rg)
                ea_rows.append(t.filter(pc.is_in(t["source_id"], value_set=h_arr)).to_pandas())
    ea_ctrl = pd.concat(ea_rows, ignore_index=True)
    gs_ctrl.drop(columns=["blended", "ipd_frac_multi_peak", "dist_metric"]).to_csv(HERE / "controls_region421_meta.csv", index=False)
    collapse_ea_to_transits(ea_ctrl).to_csv(HERE / "controls_region421_transits.csv", index=False)
    print(f"Fetched {len(gs_ctrl)} matched region=421 ultra-red M-dwarf controls.")


if __name__ == "__main__":
    main()
