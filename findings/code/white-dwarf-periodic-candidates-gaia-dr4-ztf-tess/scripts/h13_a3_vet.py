"""Per-candidate checks for TESS-confirmed Gaia-only periods with no catalogued period (frozen rules, Controls item 3):
Gaia DR4 neighbours, split halves, a second period method (phase-dispersion minimisation), day aliases.
The scan-angle check is replaced by the TESS confirmation itself: TESS shares nothing with Gaia's scan law.
Usage: uv run --project ../pn-binaries python -I scripts/h13_a3_vet.py
Writes results/a3_vet.csv.
"""
import io, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd, requests
import pnlib
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"

def nb(r):
    q = (f"SELECT source_id, phot_g_mean_mag, DISTANCE(POINT(ra,dec),POINT({r.ra},{r.dec}))*3600 AS sep FROM gaiadr4.gaia_source "
         f"WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({r.ra},{r.dec},{30/3600}))")
    for k in range(4):
        try:
            x = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=120)
            if x.status_code == 200 and x.text.startswith("source_id"):
                d = pd.read_csv(io.StringIO(x.text), dtype={"source_id": "int64"})
                me = d[d.source_id == r.source_id]
                if not len(me):
                    return dict(source_id=r.source_id, nb_note="target not in cone")
                g0 = float(me.phot_g_mean_mag.iloc[0]); o = d[d.source_id != r.source_id]
                c3 = o[o.sep < 3]; c21 = o[o.sep < 21]
                flux21 = float(np.sum(10 ** (-0.4 * (c21.phot_g_mean_mag.dropna() - g0))))
                return dict(source_id=r.source_id, nb_n3=len(c3), nb_dG3=float((c3.phot_g_mean_mag - g0).min()) if len(c3) else np.nan,
                            nb_sep3=float(c3.sep.min()) if len(c3) else np.nan, nb_n21=len(c21), nb_flux21=flux21)
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    return dict(source_id=r.source_id, nb_note="query failed")

def sinfit(t, m, e, f):
    w = 1 / e**2
    A = np.c_[np.ones_like(t), np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    cov = np.linalg.pinv((A * w[:, None]).T @ A); c = cov @ (A * w[:, None]).T @ m
    chi = np.sum(w * (m - A @ c) ** 2) / max(1, len(t) - 3)
    amp = np.hypot(c[1], c[2]); aerr = np.sqrt(chi * (cov[1, 1] + cov[2, 2]) / 2)
    return amp, aerr, (np.arctan2(-c[2], -c[1]) / (2 * np.pi)) % 1, aerr / amp / (2 * np.pi)

def pdm_best(t, m, nbin=10, chunk=2000):
    freq = pnlib.freq_grid(t)[::2]; var = np.var(m, ddof=1); th = np.empty(len(freq))
    for i in range(0, len(freq), chunk):
        f = freq[i:i + chunk]; ph = (np.outer(f, t) % 1.0 * nbin).astype(np.int16); s = np.zeros(len(f))
        for b in range(nbin):
            k = ph == b; n = k.sum(1); mean = np.where(k, m, 0.0).sum(1) / np.maximum(n, 1)
            s += np.where(k, (m - mean[:, None]) ** 2, 0.0).sum(1)
        th[i:i + chunk] = s / (len(t) - nbin) / var
    j = int(np.argmin(th)); return float(freq[j]), float(th[j]), float(np.median(th))

def one(a):
    sid, f = a
    t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g")
    amp, aerr, _, _ = sinfit(t, m, e, f); tm = np.median(t); h = [sinfit(t[s], m[s], e[s], f) for s in (t <= tm, t > tm)]
    fb, th, med = pdm_best(t, m)
    # harmonic content: amplitude at 2f over amplitude at f, and at f/2 (true period may be twice the Gaia one)
    w = 1 / e**2
    A = np.c_[np.ones_like(t), *[g(2 * np.pi * k * f * t) for k in (1, 2, 0.5) for g in (np.cos, np.sin)]]
    c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
    return dict(source_id=sid, n_gaia=len(t), amp_gaia=float(amp), amp_err=float(aerr), amp_h1=float(h[0][0]), amp_h2=float(h[1][0]),
                half_dphi=float(((h[1][2] - h[0][2] + 0.5) % 1) - 0.5), half_dphi_err=float(np.hypot(h[0][3], h[1][3])),
                pdm_f=fb, pdm_ratio=fb / f, pdm_theta=th, pdm_theta_med=med,
                r21=float(np.hypot(c[3], c[4]) / np.hypot(c[1], c[2])), rsub=float(np.hypot(c[5], c[6]) / np.hypot(c[1], c[2])))

if __name__ == "__main__":
    u = pd.read_csv(ROOT / "results/a3_candidates.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
    with ThreadPoolExecutor(4) as ex:
        nbs = pd.DataFrame(list(ex.map(nb, u.itertuples())))
    with Pool(10) as pool:
        ch = pd.DataFrame(pool.map(one, [(int(r.source_id), float(r.f_gaia_fit)) for r in u.itertuples()]))
    out = u.merge(nbs, on="source_id", how="left").merge(ch, on="source_id", how="left")
    out["tess_amp_ppt"] = out.sectors.fillna("").astype(str).map(lambda s: float(np.median([float(x) for x in re.findall(r"amp=([\d.]+)ppt", s)] or [np.nan])))
    P = out.P_gaia
    out["day_alias"] = [min(abs(p / x - 1) for x in (1.0, 0.5, 1 / 3, 0.99727, 0.49863)) < 0.01 for p in P]
    out.to_csv(ROOT / "results/a3_vet.csv", index=False)
    print("stars", len(out), "| neighbour query failed:", int(out.get("nb_note", pd.Series(dtype=str)).notna().sum()))
    print("neighbour within 3 arcsec:", int((out.nb_n3 > 0).sum()), "| of those, neighbour not >2.5 mag fainter:", int((out.nb_dG3 < 2.5).sum()))
    print("split-half phase differs by > 0.1 cycle and > 3 sigma:", int(((out.half_dphi.abs() > 0.1) & (out.half_dphi.abs() > 3 * out.half_dphi_err)).sum()))
    r = out.pdm_ratio
    harm = np.array([min(abs(x / k - 1) for k in (1, 0.5, 2, 1 / 3, 3)) < 0.01 for x in r])
    print("PDM best frequency = LS frequency (1%):", int((abs(r - 1) < 0.01).sum()), "| a 2:1, 1:2, 3:1 or 1:3 harmonic:", int(harm.sum()) - int((abs(r - 1) < 0.01).sum()), "| neither:", int((~harm).sum()))
    print("day alias:", int(out.day_alias.sum()))
