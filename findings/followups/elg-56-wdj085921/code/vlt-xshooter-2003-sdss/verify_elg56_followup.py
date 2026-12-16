#!/usr/bin/env python3
"""Offline verifier for ELG-56 follow-up: ESO VLT/X-SHOOTER (115.28GM.001) + 2003 SDSS baseline."""
import json
from pathlib import Path
import numpy as np

C_KMS = 299792.458
b = json.loads((Path(__file__).parent / "elg56_vlt_sdss_windows.json").read_text())

def measure_ew(win, w0, bary_kms, cont_wins, line_win_kms=None, line_win_A=None, use_qual=True, deg=1):
    w = np.array(win["wave"], float)
    f = np.array(win["flux"], float)
    e = np.array(win["err"], float)
    q = np.array(win["qual"], int)
    good = np.isfinite(f) & np.isfinite(e) & (e > 0)
    if use_qual:
        good &= (q == 0)
    cm = np.zeros_like(w, bool)
    for lo, hi in cont_wins:
        cm |= (w >= lo) & (w <= hi)
    cm &= good
    p = np.polyfit(w[cm] - w0, f[cm], deg, w=1.0 / e[cm])
    c = np.polyval(p, w - w0)
    fn = f / c
    en = e / np.abs(c)
    v = C_KMS * (w - w0) / w0 + bary_kms
    if line_win_kms is not None:
        lm = good & (v >= line_win_kms[0]) & (v <= line_win_kms[1])
    else:
        lm = good & (w >= w0 + line_win_A[0]) & (w <= w0 + line_win_A[1])
    idx = np.where(lm)[0]
    dw = np.gradient(w)[idx]
    ew = float(np.sum((fn[idx] - 1.0) * dw))
    ew_err = float(np.sqrt(np.sum((en[idx] * dw) ** 2)))
    return ew, ew_err, ew / ew_err

b_v2 = b["vlt_meta"]["vis_n2"]["barycor"]
b_uvb = b["vlt_meta"]["uvb_n1"]["barycor"]

# 1. VLT Night 2 Ca II triplet (air wavelengths, [-500,+500] km/s + blue/red horns)
lines_v2 = [
    ("8498.02", b["vlt_n2_caii_8498"], 8498.02, [(8460, 8482), (8514, 8535)]),
    ("8542.09", b["vlt_n2_caii_8542"], 8542.09, [(8500, 8522), (8562, 8588)]),
    ("8662.14", b["vlt_n2_caii_8662"], 8662.14, [(8620, 8642), (8682, 8706)]),
]
tot_ew, tot_var, blue_ew, blue_var, red_ew, red_var = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
ratios = []
for name, win, w0, cw in lines_v2:
    ew, ee, _ = measure_ew(win, w0, b_v2, cw, line_win_kms=(-500, 500))
    eb, ebe, _ = measure_ew(win, w0, b_v2, cw, line_win_kms=(-420, 50))
    er, ere, _ = measure_ew(win, w0, b_v2, cw, line_win_kms=(50, 280))
    tot_ew += ew; tot_var += ee**2
    blue_ew += eb; blue_var += ebe**2
    red_ew += er; red_var += ere**2
    ratios.append(ew)

tot_err = float(np.sqrt(tot_var))
blue_err = float(np.sqrt(blue_var))
red_err = float(np.sqrt(red_var))
r_norm = [x / ratios[1] for x in ratios]

# 2. VLT Night 1 UVB: Ca II K (quadratic continuum over Balmer H-eps/H-zeta wing), Fe II 5169, Mg II 4481 (DAZ)
ew_k, ee_k, z_k = measure_ew(b["vlt_n1_uvb_caik"], 3933.66, b_uvb, [(3910, 3924), (3944, 3960)], line_win_A=(-8.0, 8.0), deg=2)
ew_fe, ee_fe, z_fe = measure_ew(b["vlt_n1_uvb_feii"], 5169.03, b_uvb, [(5145, 5158), (5180, 5195)], line_win_A=(-8.0, 8.0))
ew_mg, ee_mg, z_mg = measure_ew(b["vlt_n1_uvb_mgii"], 4481.20, b_uvb, [(4464, 4476), (4486, 4498)], line_win_A=(-2.0, 2.0))

# 3. VLT Night 2 H-alpha NLTE core depth using exact ELG-56 outer continuum sidebands |lambda - 6562.8| in [75, 125] A
wha = np.array(b["vlt_n2_halpha"]["wave"], float)
fha = np.array(b["vlt_n2_halpha"]["flux"], float)
eha = np.array(b["vlt_n2_halpha"]["err"], float)
qha = np.array(b["vlt_n2_halpha"]["qual"], int)
cm_ha = (((wha >= 6438) & (wha <= 6488)) | ((wha >= 6638) & (wha <= 6688))) & (qha == 0)
c_ha = np.polyval(np.polyfit(wha[cm_ha] - 6562.80, fha[cm_ha], 1, w=1.0 / eha[cm_ha]), wha - 6562.80)
fnha = fha / c_ha; enha = eha / np.abs(c_ha)
vha = C_KMS * (wha - 6562.80) / 6562.80 + b_v2
core_m = (np.abs(wha - 6563.6) <= 0.8) & (qha == 0)
ha_core_mean = float(np.mean(fnha[core_m]))
ha_core_err = float(np.sqrt(np.sum(enha[core_m]**2)) / core_m.sum())
ha_core_min = float(np.min(fnha[(np.abs(wha - 6563.6) <= 2.0) & (qha == 0)]))

# 4. 2003 SDSS Ca II red horn & H-alpha core (matching ELG-56 sb=[75,125] A)
ew03_8544, ee03_8544, z03_8544 = measure_ew(b["sdss_2003_caii"], 8544.44, 0.0, [(8500, 8524), (8564, 8588)], line_win_kms=(50, 280), use_qual=False)
w03h = np.array(b["sdss_2003_halpha"]["wave"], float)
f03h = np.array(b["sdss_2003_halpha"]["flux"], float)
cm03 = ((w03h >= 6440) & (w03h <= 6490)) | ((w03h >= 6640) & (w03h <= 6690))
f03n = f03h / np.polyval(np.polyfit(w03h[cm03] - 6564.61, f03h[cm03], 1), w03h - 6564.61)
ha03_min = float(np.min(f03n[(w03h >= 6558) & (w03h <= 6571)]))

print("ELG-56 (WDJ085921.91+043812.35) VLT/X-SHOOTER + 2003 SDSS VERIFICATION")
print(f"  VLT N2 Ca II triplet [-500,+500]: EW = {tot_ew:+.2f} +/- {tot_err:.2f} A ({tot_ew/tot_err:+.1f} sig), ratio = {r_norm[0]:.3f}:{r_norm[1]:.3f}:{r_norm[2]:.3f}")
print(f"  VLT N2 BLUE[-420,+50] = {blue_ew:+.2f} +/- {blue_err:.2f} A | RED[+50,+280] = {red_ew:+.2f} +/- {red_err:.2f} A | BLUE/RED = {blue_ew/red_ew:.2f}")
print(f"  VLT N1 UVB Ca II K 3934 (deg=2 Balmer arch): EW = {ew_k:+.3f} +/- {ee_k:.3f} A ({z_k:+.2f} sig)")
print(f"  VLT N1 UVB Fe II 5169:   EW = {ew_fe:+.3f} +/- {ee_fe:.3f} A ({z_fe:+.2f} sig)")
print(f"  VLT N1 UVB Mg II 4481:   EW = {ew_mg:+.3f} +/- {ee_mg:.3f} A ({z_mg:+.2f} sig) -> DAZ!")
print(f"  VLT N2 H-alpha core (6563.6 +/- 0.8 A): {ha_core_mean:.3f} +/- {ha_core_err:.3f}, min = {ha_core_min:.3f} (2003 SDSS min = {ha03_min:.3f})")
print(f"  2003 SDSS Ca II 8544 RED horn: EW = {ew03_8544:+.2f} +/- {ee03_8544:.2f} A ({z03_8544:+.2f} sig)")
assert tot_ew / tot_err > 60.0 and blue_ew / red_ew > 1.5
assert z_k > 5.0 and z_fe > 4.5 and z_mg < -5.5
assert ha_core_mean < 0.52 and abs(z03_8544) < 2.0
print("ALL CHECKS PASSED")
