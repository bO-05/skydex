#!/usr/bin/env python3
"""Offline verifier for ELG-55 follow-up: BRIGHTSKY masking, width normalization, and resolution-matched 8544 A shape test."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.stats import chi2 as chi2_dist, norm as norm_dist

C_KMS = 299792.458
b = json.loads((Path(__file__).parent / "elg55_audit_windows.json").read_text())

def cont_norm(w, f, iv, mk, w0, use_mask=True):
    v = C_KMS * (w - w0) / w0
    cm = ((v >= -1300) & (v <= -560)) | ((v >= 560) & (v <= 1300))
    cm &= (iv > 0) & np.isfinite(f)
    if use_mask:
        cm &= (mk == 0)
    p = np.polyfit(v[cm], f[cm], 1, w=np.sqrt(iv[cm]))
    resid = f[cm] - np.polyval(p, v[cm])
    keep = np.abs(resid * np.sqrt(iv[cm])) < 3.5
    if int(np.sum(keep)) >= 5:
        p = np.polyfit(v[cm][keep], f[cm][keep], 1, w=np.sqrt(iv[cm][keep]))
    c = np.polyval(p, v)
    fn = f / c
    en = np.where(iv > 0, (1.0 / np.sqrt(np.maximum(iv, 1e-30))) / np.abs(c), 1e9)
    return v, fn, en

sd = b["sdss_2010"]
ws = np.array(sd["wave"], float); fs = np.array(sd["flux"], float)
ivs = np.array(sd["ivar"], float); mks = np.array(sd["mask"], int)

# Combine 2021 + 2022 DESI inverse-variance weighted on DESI grid
kd = sorted(b["desi_epochs"].keys())
wd = np.array(b["desi_epochs"][kd[0]]["wave"], float)
f_num = np.zeros_like(wd); iv_tot = np.zeros_like(wd)
for k in kd:
    dk = b["desi_epochs"][k]
    wk = np.array(dk["wave"], float); fk = np.array(dk["flux"], float)
    ivk = np.array(dk["ivar"], float); mkk = np.array(dk["mask"], int)
    good = (ivk > 0) & (mkk == 0)
    fi = np.interp(wd, wk[good], fk[good])
    ivi = np.interp(wd, wk[good], ivk[good])
    f_num += fi * ivi; iv_tot += ivi
fd = np.where(iv_tot > 0, f_num / np.maximum(iv_tot, 1e-30), 0.0)
mkd = np.zeros_like(wd, int)

# 1. Check BRIGHTSKY bit 23 (8388608) pixel counts in 2010 SDSS across [-300,+460] km/s
bs_counts = {}
for name, w0 in [("8500.35", 8500.35), ("8544.44", 8544.44), ("8664.52", 8664.52)]:
    v = C_KMS * (ws - w0) / w0
    in_line = (v >= -300) & (v <= 460)
    n_tot = int(in_line.sum())
    n_bs = int(np.sum((mks[in_line] & 8388608) != 0))
    n_any = int(np.sum(mks[in_line] != 0))
    bs_counts[name] = (n_bs, n_any, n_tot)

# 2. Bin-free, resolution-matched (DESI R~4600 -> SDSS BOSS R~2100, sigma_kern = 54 km/s) pure-shape chi2 on clean 8544.44 A
vs85, fns85, ens85 = cont_norm(ws, fs, ivs, mks, 8544.44, use_mask=True)
vd85, fnd85, end85 = cont_norm(wd, fd, iv_tot, mkd, 8544.44, use_mask=True)
dv_d = float(np.median(np.diff(vd85)))
fnd_conv = gaussian_filter1d(fnd85 - 1.0, 54.0 / dv_d) + 1.0
sel = (vs85 >= -400) & (vs85 <= 500) & (mks == 0) & (ivs > 0)
y_obs = fns85[sel] - 1.0
y_err = ens85[sel]
y_mod = np.interp(vs85[sel], vd85, fnd_conv - 1.0)
alpha = float(np.sum(y_obs * y_mod / y_err**2) / np.sum(y_mod**2 / y_err**2))
chi2_val = float(np.sum(((y_obs - alpha * y_mod) / y_err)**2))
dof = int(sel.sum() - 1)
p_val = float(chi2_dist.sf(chi2_val, dof))
z_val = float(norm_dist.isf(p_val / 2.0))

# 3. Width-normalized C_norm = mean(BLUE) + mean(RED) - 2*mean(MID) on clean 8544.44 A
def c_norm_diff(bins_tuple):
    (b0, b1), (m0, m1), (r0, r1) = bins_tuple
    def mean_err(v, fn, en, mk, lo, hi):
        m = (v >= lo) & (v <= hi) & (mk == 0) & (en < 1e6)
        w = 1.0 / (en[m]**2)
        return float(np.sum(w * (fn[m] - 1.0)) / np.sum(w)), float(1.0 / np.sqrt(np.sum(w)))
    sb, sbe = mean_err(vs85, fns85, ens85, mks, b0, b1)
    sm, sme = mean_err(vs85, fns85, ens85, mks, m0, m1)
    sr, sre = mean_err(vs85, fns85, ens85, mks, r0, r1)
    db, dbe = mean_err(vd85, fnd_conv, end85, mkd, b0, b1)
    dm, dme = mean_err(vd85, fnd_conv, end85, mkd, m0, m1)
    dr, dre = mean_err(vd85, fnd_conv, end85, mkd, r0, r1)
    cs = sb + sr - 2*sm; cse = float(np.sqrt(sbe**2 + sre**2 + 4*sme**2))
    cd = db + dr - 2*dm; cde = float(np.sqrt(dbe**2 + dre**2 + 4*dme**2))
    dc = cd - cs; dce = float(np.sqrt(cse**2 + cde**2))
    return dc, dce, dc / dce

_, _, z_auth_bins = c_norm_diff(((-300, -120), (-120, 160), (160, 460)))
_, _, z_sym_bins = c_norm_diff(((-360, -120), (-120, 120), (120, 360)))

# Also verify clean 8544 disk EW detection in 2010 SDSS & 2021+2022 DESI
m85_s = (vs85 >= -400) & (vs85 <= 500) & (mks == 0) & (ivs > 0)
dw_s = np.gradient(ws)[m85_s]
ew_s = float(np.sum((fns85[m85_s] - 1.0) * dw_s))
ewe_s = float(np.sqrt(np.sum((ens85[m85_s] * dw_s)**2)))

print("ELG-55 (WDJ144819.48+322500.97) PRECESSION SENSITIVITY AUDIT")
print(f"  2010 SDSS BRIGHTSKY (bit 23) pixels in [-300,+460]: 8500={bs_counts['8500.35'][0]}/{bs_counts['8500.35'][2]}, 8544={bs_counts['8544.44'][0]}/{bs_counts['8544.44'][2]}, 8664={bs_counts['8664.52'][0]}/{bs_counts['8664.52'][2]}")
print(f"  2010 SDSS clean 8544 disk detection: EW = {ew_s:+.2f} +/- {ewe_s:.2f} A ({ew_s/ewe_s:+.2f} sig)")
print(f"  Bin-free resolution-matched 8544 pure-shape test: chi2 = {chi2_val:.2f}/{dof} dof (alpha={alpha:.3f}, p={p_val:.4f}, {z_val:.2f} sig)")
print(f"  Width-normalized clean 8544 (author bins): {z_auth_bins:+.2f} sig | (symmetric v=0 bins): {z_sym_bins:+.2f} sig")
assert bs_counts["8664.52"][0] == bs_counts["8664.52"][2] and bs_counts["8544.44"][0] == 0
assert ew_s / ewe_s > 6.0 and z_val < 3.0 and abs(z_sym_bins) < 1.5
print("ALL CHECKS PASSED")
