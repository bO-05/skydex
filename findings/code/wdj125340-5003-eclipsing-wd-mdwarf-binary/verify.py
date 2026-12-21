#!/usr/bin/env python3
"""Standard-library verifier for 2A-BLS Survivor A / WDJ125340.20-500311.25."""
import csv
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_manifest():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    for entry in manifest["files"]:
        p = ROOT / entry["path"]
        assert p.is_file(), f"Missing file: {entry['path']}"
        raw = p.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
        assert len(raw) == entry["bytes"]


def solve_linear_system(a_mat, b_vec):
    """Gaussian elimination with partial pivoting."""
    n = len(b_vec)
    aug = [list(a_mat[i]) + [1.0 if i == j else 0.0 for j in range(n)] + [b_vec[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        for k in range(len(aug[col])):
            aug[col][k] /= div
        for r in range(n):
            if r == col:
                continue
            fac = aug[r][col]
            for k in range(len(aug[r])):
                aug[r][k] -= fac * aug[col][k]
    sol = [aug[i][-1] for i in range(n)]
    inv = [aug[i][n : 2 * n] for i in range(n)]
    return sol, inv


def wls(design, y, y_err):
    k = len(design[0])
    w = [1.0 / (e * e) for e in y_err]
    xtwx = [[sum(design[i][a] * w[i] * design[i][b] for i in range(len(y))) for b in range(k)] for a in range(k)]
    xtwy = [sum(design[i][a] * w[i] * y[i] for i in range(len(y))) for a in range(k)]
    beta, cov = solve_linear_system(xtwx, xtwy)
    chi2 = sum(((y[i] - sum(design[i][a] * beta[a] for a in range(k))) / y_err[i]) ** 2 for i in range(len(y)))
    return beta, [math.sqrt(cov[a][a]) for a in range(k)], chi2


def parse_plot_series(md_text):
    series = {}
    cur = None
    in_plot = False
    for ln in md_text.splitlines():
        if ln.startswith("  plot:"):
            in_plot = True
            continue
        if in_plot and ln and not ln.startswith(" "):
            break
        if not in_plot:
            continue
        m_lbl = re.match(r"\s+- label:\s*(.+)", ln)
        if m_lbl:
            cur = m_lbl.group(1).strip()
            series[cur] = []
            continue
        m_pt = re.match(r"\s+- \[([+-]?\d+(?:\.\d+)?),\s*([+-]?\d+(?:\.\d+)?)\]", ln)
        if m_pt and cur is not None:
            series[cur].append([float(m_pt.group(1)), float(m_pt.group(2))])
    return series


def check_gaia_harmonics(gaia_rows):
    out = {}
    for band in ("g", "bp", "rp"):
        pts = [
            (float(r["phase_lin"]), float(r[f"{band}_flux"]), float(r[f"{band}_flux_err"]))
            for r in gaia_rows
            if r[f"{band}_flux"] and abs(float(r["phase_lin"])) > 0.05
        ]
        med = statistics.median(p[1] for p in pts)
        mad = 1.4826 * statistics.median(abs(p[1] - med) for p in pts)
        clean = [p for p in pts if abs(p[1] - med) < max(3.5 * mad, 4.0 * p[2])]
        for _ in range(3):
            des = [
                [1.0, -math.cos(2 * math.pi * ph), math.sin(2 * math.pi * ph), math.cos(4 * math.pi * ph)]
                for ph, _, _ in clean
            ]
            beta, _, _ = wls(des, [p[1] for p in clean], [p[2] for p in clean])
            clean = [
                p
                for p, row in zip(clean, des)
                if abs(p[1] - sum(row[k] * beta[k] for k in range(4))) / p[2] < 3.5
            ]
        des = [
            [1.0, -math.cos(2 * math.pi * ph), math.sin(2 * math.pi * ph), math.cos(4 * math.pi * ph)]
            for ph, _, _ in clean
        ]
        beta, errs, _ = wls(des, [p[1] for p in clean], [p[2] for p in clean])
        out[band] = (100.0 * beta[1] / beta[0], 100.0 * errs[1] / beta[0], beta[1] / errs[1])
    return out


def main():
    check_manifest()
    meas = json.loads((ROOT / "measurements.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "searches.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "archive.json").read_text(encoding="utf-8"))

    timings = list(csv.DictReader((ROOT / "eclipse_timings.csv").open(encoding="utf-8")))
    ep = [float(r["epoch_E"]) for r in timings]
    tmid = [float(r["t_mid_bjd_tdb"]) for r in timings]
    terr = [float(r["err_d"]) for r in timings]
    b1, _, chi1 = wls([[1.0, e] for e in ep], tmid, terr)
    b2, _, chi2 = wls([[1.0, e, 0.5 * e * e] for e in ep], tmid, terr)
    dpdt = b2[2] / b2[1]
    assert abs(b1[1] - 0.17835688893) < 1e-10 and abs(chi1 - 8.56) < 0.05
    assert abs(dpdt - 1.377e-10) < 0.02e-10 and abs(chi2 - 1.04) < 0.05

    gaia = list(csv.DictReader((ROOT / "gaia_dr4_epoch.csv").open(encoding="utf-8")))
    ecl = max(gaia, key=lambda r: float(r["g_mag"]))
    t_ecl = float(ecl["g_bjd_tdb"])
    e_gaia = meas["gaia_dr4_eclipse"]["epoch_E"]
    t_quad_pred = b2[0] + b2[1] * e_gaia + 0.5 * b2[2] * e_gaia * e_gaia
    oc_quad_s = (t_ecl - t_quad_pred) * 86400.0
    assert abs(float(ecl["g_mag"]) - 18.182) < 0.002 and abs(oc_quad_s - 130.3) < 0.5

    harm = check_gaia_harmonics(gaia)
    assert abs(harm["g"][0] - 2.61) < 0.05 and harm["g"][2] > 35.0
    assert abs(harm["bp"][0] - 2.00) < 0.05 and abs(harm["rp"][0] - 2.89) < 0.05

    sm = list(csv.DictReader((ROOT / "skymapper_dr4_epochs.csv").open(encoding="utf-8")))
    sm_med = {
        flt: statistics.median(
            float(r["mag_psf"])
            for r in sm
            if r["filter"] == flt and r["flags"] == "0" and abs(float(r["phase_lin"])) > 0.05
        )
        for flt in ("u", "r", "i", "z")
    }
    by_f_58162 = {r["filter"]: float(r["mag_psf"]) for r in sm if r["night_mjd"] == "58162"}
    assert abs((by_f_58162["u"] - sm_med["u"]) - 0.016) < 0.01
    assert abs((by_f_58162["z"] - sm_med["z"]) - 0.650) < 0.01

    tess = list(csv.DictReader((ROOT / "tess_phase_binned.csv").open(encoding="utf-8")))
    exp_pts = [[float(r["phase_center"]), float(r["flux_e_s"])] for r in tess]
    md_path = ROOT / "wdj125340-5003-eclipsing-wd-mdwarf-binary.md"
    if not md_path.is_file():
        md_path = ROOT.parents[1] / "wdj125340-5003-eclipsing-wd-mdwarf-binary.md"
    md_text = md_path.read_text(encoding="utf-8")
    series = parse_plot_series(md_text)
    assert series["TESS S99+S101 binned 120s PDCSAP"] == exp_pts
    print(
        f"VERIFIED Survivor A: P={b1[1]:.9f} d (chi2={chi1:.2f} lin, {chi2:.2f} quad), "
        f"Gaia G irr={harm['g'][0]:.2f}% ({harm['g'][2]:.1f} sigma), dm_z=+{by_f_58162['z']-sm_med['z']:.2f}, 46 plot pts & digests OK."
    )


if __name__ == "__main__":
    main()
