"""Compare our per-visit spectrum with Hu+2025 Eureka per-visit spectra (0.004 um), rebinned to our channels.
Usage: python src/compare_hu.py <our visit tag e.g. o004> <hu visit e.g. c3>"""
import sys, glob, numpy as np
from astropy.table import Table
tag, hv = sys.argv[1:3]
H = 'published/hu2025/spectra/nirspec_eureka_by_visit/'
for d in ['nrs1', 'nrs2']:
    h = Table.read(glob.glob(H + f'*g395_{d}_{hv}.txt')[0], format='ascii.ecsv')
    hw = np.array(h['wavelength']); hd = np.array(h['rp^2_value']) * 1e6
    he = 0.5 * (np.array(h['rp^2_errorneg']) + np.array(h['rp^2_errorpos'])) * 1e6
    for tool in ['eureka', 'box']:
        s = np.genfromtxt(f'spectra/{tag}_{d}_{tool}.csv', delimiter=',', names=True)
        bd, be = [], []
        for lo, hi in zip(s['wave_lo'], s['wave_hi']):
            m = (hw >= lo) & (hw < hi) & np.isfinite(hd)
            w = 1 / he[m] ** 2
            bd.append(np.sum(w * hd[m]) / w.sum() if m.any() else np.nan); be.append(1 / np.sqrt(w.sum()) if m.any() else np.nan)
        bd, be = np.array(bd), np.array(be)
        ok = np.isfinite(bd)
        diff = s['depth_ppm'][ok] - bd[ok]; off = np.median(diff)
        corr = np.corrcoef(s['depth_ppm'][ok], bd[ok])[0, 1]
        print(f"{tag} vs Hu {hv} {d} {tool}: offset {off:+.0f} ppm, rms(diff) {np.std(diff - off):.0f} ppm, "
              f"our err {np.median(s['err_ppm']):.0f}, Hu binned err {np.median(be[ok]):.0f}, corr {corr:.3f}")
