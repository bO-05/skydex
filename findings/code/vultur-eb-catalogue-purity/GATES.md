# Frozen gates — written before PSF run, 2026-12-13
Population: kostov_purity ledger credible rows only.
- Kostov unvetted credible: ALL 131 (strata <=10:10, 10-12:23, 12-13:34, 13-14:28, 14-15:18, >15:18)
- Validated controls credible: ALL 42
No subsampling. Period/duration/t0 exactly as in kostov ledger BLS.
PSF machinery identical to ijspeert_purity sandbox_psf.py:
TESSCut 5x5, first <=3 sectors, QUALITY==0, in-eclipse dd<0.5q,
out 1.5q<dd<0.45, median difference image / sum(out), Gaussian fit,
median offset/SNR across sectors. Clean: offset<0.35px AND amp_snr>=2.5.
Offset-flag: offset>=0.35 AND snr>=2.5. Else inconclusive/no-result.
Negative control: same targets, t0 shifted +0.25P (phase control),
same gates; clean verdicts there = false-localisation rate.
Localised purity per stratum = credible purity (measurable basis,
kostov table) x PSF-clean fraction among credible PSF-tested in stratum.
Population-weighted using kostov stratum populations.
PSF-clean is lower bound (validated control clean rate calibrates).
No headline change after seeing results; all verdicts reported.
