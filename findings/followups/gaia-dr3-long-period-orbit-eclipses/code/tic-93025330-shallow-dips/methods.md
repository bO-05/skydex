# Reproducing the TESS follow-up

Run from the repository root with Python 3, NumPy and SciPy. The second block also needs Astropy, curl and network access.

```sh
d=findings/followups/gaia-dr3-long-period-orbit-eclipses/code/tic-93025330-shallow-dips
python3 "$d/analyze.py"
```

Optional regeneration in an empty working directory using the same shell variable:

```sh
d="$PWD/$d"
work=$(mktemp -d)
cd "$work"
python3 "$d/rebuild.py"
python3 "$d/controls.py"
cmp photometry.csv "$d/photometry.csv"
```

The archive can change. Check timestamps, quality flags and bin counts if the bytes differ. The offline check always reads the table beside analyze.py.

## Inputs and estimator

Use Jack Wallner’s [v2 tables](https://doi.org/10.5281/zenodo.24985641), row 2963493353677882112. In lp_keeps.csv the deep epoch is BJD TDB 2458887.4964544848 and the period is 73.06418659459585 days. In lp_second_eclipse.csv the conditional opposite phase is 0.7516238968782928 with standard deviation 0.0124673139912264. The reported detection flag is false. The weaker feature at 0.876 is distinct from the predicted phase. The chart uses epoch + (32 or 33 + conditional phase) × period.

[MAST TESSCut](https://mast.stsci.edu/tesscut/) coordinates are 84.2009361823°, −23.7214835749°. Use 9×9 pixels for sectors 5, 32 and 108 and 7×7 for sectors 107 and 110. Time is BJD TDB minus 2457000. Keep quality-zero finite frames. Subtract the median sky beyond 2.7 pixels, sum within 1.45 pixels, divide by the median 0.65 to 1.30 d from prediction, then average in half-hour bins with at least 55% of nominal sampling. The flux-weighted centroid uses positive difference-image weights above 25% of peak after subtracting that threshold. Core half-width is 0.20 d.

Fit a symmetric trapezoid and linear baseline with soft-L1 loss. Midpoints and loss precision reflect numerical estimates. No exposure integration, physical radii or formal timing uncertainties are implied. The seasonal test fixes cycle counts before comparing the end-to-end span of observed minus computed times.

## Independent extraction

controls.py uses the same images with a different estimator. Regress frames against a reference image, its gradients and a sky plane. Fit a cosine-squared dip with a quadratic baseline around the earlier TESS-only timing estimate, BTJD 1449.0856 + 73.06531 × cycle − 18.14 at cycles 39 and 40. The template has a one-day full width. Controls step by 0.1 d beyond ±2 d. Windows overlap. The >10% outlier cut was chosen after inspection. This test measures sensitivity to extraction and artifacts, not a survey false-alarm probability. NASA TESS and STScI MAST supplied the archival images. TESSCut is described by [Brasseur et al.](https://doi.org/10.21105/joss.01366).
