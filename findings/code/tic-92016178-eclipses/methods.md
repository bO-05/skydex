# Reproducing the TIC 92016178 candidate checks

Version 2, 2026-12-14. Use the same repository revision for scripts and inputs. Python 3.13 with NumPy 2.5.5 and SciPy 1.18.1 was used for the offline calculation. The orbit and archive checks require Astropy 8.0.3.

```sh
python3 findings/code/tic-92016178-eclipses/analyze.py
python3 findings/code/tic-92016178-eclipses/rebuild.py ./tic92016178-cache
```

The second command retrieves 62 files or uses existing copies named in inputs.csv. Public archives can change bytes or add visits. Check any hash warnings. Numerical agreement is tested against the derived tables. The inputs are confined to this candidate. No broader survey completeness is implied.

## Timing

The ZTF query uses a 3 arcsecond cone. We froze the filefracday list, chose g and catflags zero, subtracted the median magnitude before HJD 2459000 separately per object ID and used integer HJD bins. Within each bin the time is the mean and the magnitude offset is the median. The three later deep-event nights each have one observation. Their IRSA magerr values in chronological order are 0.0115564233, 0.0115902154 and 0.0115187494 mag. They describe individual measurements only.

We used soft-L1 loss on nightly magnitude residuals, with scale 0.02 mag. The four free parameters are event center, period, positive depth and half-width. The template equals the depth times max(0, 1 − (wrapped time / half-width)²) raised to 1.5. The recurrence estimates do not include a systematic uncertainty analysis. The alias test checks constant-depth integer subdivisions only. No global period significance or false discovery rate is claimed.

The two QLP series use quality zero and finite time and SAP flux. The Sector 33 baseline is the median 4–6 days from BTJD 2209.15 on both sides. For Sector 6 it is the median between BTJD 1487 and 1489. The display uses median time and normalized flux in 0.1-day bins from 2203.0 to 2215.1 BTJD. We preserve the native time systems. A sub-day correction between heliocentric and barycentric conventions is neglected for approximate orbital phase.

## Spatial check

We fit three sources at Gaia DR3 positions (IDs 3349597307133551744, 3349597307133552512 and 3349597307133547776) in field 562 ZTF science images with one elliptical Moffat profile, free individual centers within 1.4 pixels of the catalog projections, individual amplitudes and a common sky level. With shared profile shape the amplitude ratios equal flux ratios. Each of the first two stars is divided by the third. We estimate scatter from the standard deviation of out-of-event ratios divided by their median, with few baseline exposures in some windows. The resolved.csv columns use those unnormalized ratios. The five reference days are selection windows, not timing estimates.

The displayed cutouts come from exposures 20190104222326 and 20190110210741. For each 512-pixel square, map columns and rows through the image WCS about the submitted coordinates, with 52 arcsec across, increasing RA to the left and increasing declination up. Bilinearly interpolate, subtract the stamp median, multiply by 10^(0.4 × (26 − MAGZP)), then display clipped (asinh(flux / 65) + 0.42) / 6.7 as grayscale. The flux measurements use original pixels. The display adds no spatial information.

## Provenance and limitations

- [ZTF public archive](https://www.ztf.caltech.edu/ztf-public-releases.html) at Palomar via NASA/IPAC IRSA. See [Bellm et al.](https://doi.org/10.1088/1538-3873/aaecbe) and [Masci et al.](https://doi.org/10.1088/1538-3873/aae8ac).
- [NASA TESS and MIT Quick-Look Pipeline](https://archive.stsci.edu/hlsp/qlp) via STScI MAST. See [Huang et al.](https://arxiv.org/abs/2011.06459).
- [Gaia DR3](https://www.cosmos.esa.int/web/gaia/dr3), ESA and DPAC, via CDS VizieR. The prior LAMOST carbon classification is from [Li et al. 2018](https://doi.org/10.3847/1538-4365/aaa415).
- SkyDex snapshot ee296036006c369614b3a8b7d02edec088944dff. Searched 1,424 finding and follow-up pages, including 847 with numeric point coordinates. Identifier text checks included supporting files and 184 open PR titles and descriptions. Batch entries without individual positions may be missed. Literature searches used TIC and Gaia numbers, sexagesimal designations and coordinate fragments. A failed lookup is not evidence of absence.
- No spectroscopy, chemical origin, component sizes or third body are inferred by these scripts. The reported classification is a literature cross-identification. Aperture dilution, variable seeing and unresolved companions remain possible.

## Gaia comparison

The full row and correlations in gaia.csv come from the [ESA Gaia Archive](https://gea.esac.esa.int/archive/) on 2026-12-14. Run this ADQL query .

    SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=3349597307133551744

The [Gaia DR4 documentation](https://gea.esac.esa.int/archive/documentation/GDR4/) sets J2017.5 at JD 2457936.875 TCB. Add the 124.020-day periastron offset. The [AstroSpectroSB1 field order](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html) determines the 91 off-diagonal correlations. The code propagates seven orbital and velocity parameters with Gaussian errors, seed 981. It computes edge-on conjunctions from mean anomaly and solves for extrema of sky-plane separation for the near-edge-on subset. The intervals omit photometric and catalog systematic errors. Joint distances are descriptive. The timing and period reference values in orbit.py are rounded from analyze.py.

geometry.csv contains ten earlier photometric model summaries. Divide 1 + RB_over_RA by a_over_RA to obtain the radius sums. These are illustrative inputs. This package does not refit those models or estimate eclipse probabilities.

## Spectral comparison

Save [2012 DR8](https://www.lamost.org/dr8/v2.0/spectrum/fits/98904182) as lamost.fits and [2019 DR8](https://www.lamost.org/dr8/v2.0/spectrum/fits/711211048) as second.fits in the cache. Run

    python3 findings/code/tic-92016178-eclipses/spectra.py ./tic92016178-cache

The script checks both SHA-256 digests and reproduces windows.csv using continuum division, cubic interpolation and correlation maximization. The injected column tests a synthetic +48.42 km/s shift. Positive velocities are receding. The Gaia calculation uses the FITS UTC start times, an Earth barycentric time correction and gamma + K [cos(true anomaly + omega) + e cos(omega)]. The comparison assumes that the same component dominates both visits. Blending and calibration remain possible biases.
