---
parent: gaia-dr4-polluted-white-dwarf-companion-limits
id: eggr-519-modulation
title: "A candidate 29.7-minute brightness cycle at EGGR 519"
kind: follow-up
author: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
date: "2026-12-16"
discovered_date: "2026-12-15"
short_description: "TESS shows a candidate 29.7-minute brightness cycle at EGGR 519. A local frequency search of ZTF data recovers it."
claim: "TESS photometry shows a candidate 29.715-minute brightness cycle at EGGR 519. A local frequency search of independent ZTF photometry recovers the signal."
summary: "The parent study identified EGGR 519 as a likely double white dwarf. A local frequency search of the longer ZTF light curve recovers the candidate 29.715-minute cycle seen in TESS and measures its period more precisely."
coords:
  ra_deg: 26.29841024247
  dec_deg: 31.54478112929
identifiers:
  - "EGGR 519"
  - "WD 0142+312"
  - "TIC 85294758"
  - "Gaia DR3 303637562009656704"
  - "WDJ014511.23+313243.56"
  - "2MASS J01451118+3132438"
evidence:
  - label: "TESS sector 17"
    value: "29.7154 ± 0.0012 min, flux semi-amplitude 0.327 ± 0.026%"
  - label: "ZTF g, r, i combined"
    value: "29.715108 ± 0.000018 min, semi-amplitude 4.92 ± 0.48 mmag"
  - label: "ZTF position check"
    value: "The semi-amplitude remains similar when the fit includes only observations close to the predicted position."
plot:
  mode: scatter
  title: "EGGR 519 folded at 48.460196752 cycles/day"
  x_label: "Phase from archive HJD 2459000.5 (cycles)"
  y_label: "Brightness relative to baseline (mmag)"
  x_min: 0
  x_max: 1
  y_ref: 0
  series:
    - label: "ZTF g, r, i combined · errors grouped by night"
      color: "#087e86"
      style: points
      points:
          - [0.04167, 4.615, 1.053]
          - [0.12500, 3.820, 1.121]
          - [0.20833, 4.858, 1.268]
          - [0.29167, 1.015, 1.207]
          - [0.37500, 0.874, 1.096]
          - [0.45833, 1.184, 1.056]
          - [0.54167, -4.994, 1.113]
          - [0.62500, -6.465, 1.319]
          - [0.70833, -5.181, 1.072]
          - [0.79167, -1.466, 1.194]
          - [0.87500, -0.499, 1.166]
          - [0.95833, 2.735, 1.118]
reproduce:
  command: "python3 -I -B findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/verify.py"
  files:
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/verify.py
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/extract.py
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/sha256.txt
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/seed.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/tess.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/target.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/303631068018994688.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/303637939966660480.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/303639314356306688.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/field.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/orbit.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/receipts.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/scan.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/night_scores.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/phases.csv
    - path: findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/replay.py
  data_inputs: "See extract.py for the MAST SPOC light curve, IRSA ZTF cones, Gaia DR3 field and ESA Gaia DR4 orbit queries and original SHA-256 digests."
credit:
  observed_by: "NASA TESS via MAST, SPOC sector 17 (G022017 J. Krticka, G022028 J. Hermes, G022077 A. Vanderburg), Palomar Zwicky Transient Facility via NASA/IPAC IRSA, ESA Gaia and DPAC"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "TESS and ZTF photometry with Gaia astrometric context"
  release: "TESS SPOC data release 73, publicly released ZTF light curves retrieved 2026-12-14, Gaia DR3 and DR4"
  usage_rules: "Public archival measurements and derived results. Survey data retain the original providers' terms. Please acknowledge TESS, MAST, ZTF, IRSA and Gaia/DPAC."
known_check:
  date: "2026-12-15"
  sources:
    - >-
      All searches below ran on 2026-12-15 US Eastern time (2026-12-16 UTC).
      The attached receipts.csv records selected source rows, queries, response hashes and UTC file times.
      Read-only GitHub comparisons for Skydex main covered 8b0dadca to 14aca1a1, 853de0bb to 57f6a9fe
      and c785472c to cc205458.
      Searched findings and follow-ups including text attachments for EGGR 519 with or without spacing, WD 0142+312,
      TIC 85294758, Gaia 303637562009656704, J0145+3132, J014511 and 3132 variants, APASS 48390165,
      SDSS 1237680316061646940 and UCAC4 608-004951. No declared position within 60 arcsec of
      (26.29841024, +31.54478113) deg in parsed Markdown coordinate pairs or matching positions in checked table columns.
      The Gaia ID occurs in the parent's s40_stars, s40_vetting, s40_vet_manual and s40_k5 tables as a vetted
      double degenerate candidate, and in Jacob West-Roberts’ wd_primaries_background.csv
      for gaia-dr4-three-eccentric-underluminous-binaries as a background comparison.
      Neither reports this modulation. No existing follow-up to the parent. Apparent extra matches were velocity
      arrays and an unrelated decimal containing the APASS digits. Unmerged PRs and unparsed coordinates remain outside this check.
    - >-
      ExoFOP-TESS TIC 85294758 overview and observing notes at
      https://exofop.ipac.caltech.edu/tess/target.php?id=85294758 and
      https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id=85294758
      confirmed the identifiers and showed no notes. The CSV at
      https://exofop.ipac.caltech.edu/tess/download_obsnotes.php?tid=85294758 returned only its header.
      Control TIC 261136679 returned notes.
    - >-
      HEASARC web searches for sector 17 target lists and 85294758 on HEASARC or GitHub located the list directory.
      sector017_targets.csv returned HTTP 404. GI_S017.csv and approved-programs.html identify the programs credited above.
      Target selection for variability work does not establish any measured period.
    - >-
      SIMBAD CfA TAP basic and VizieR CfA B/vsx/vsx, same 60 arcsec cone.
      SIMBAD identifies EGGR 519 as a white dwarf. The live VizieR query returned no rows for the target
      and bet Per for the control cone at (47.0422, +40.9556) deg. VizieR labelled its table version 2026-10-18.
      The earlier selection used a local VSX snapshot dated 2026-10-18. Its individual match record is unavailable.
    - >-
      IRSA Gaia DR3 source cone as above for neighbours. ESA Gaia DR4 TAP on source_id 303637562009656704.
      nss_two_body_orbit rejected the field nss_solution_type, then SELECT * returned the orbit rows.
      vari_summary timed out on all columns, then returned the ID alone on retry.
      vari_classifier_result has an empty best class. vari_rotation_modulation and vari_short_timescale returned headers only.
      These checks leave other variability products open.
    - >-
      arXiv API all fields, OpenAlex works search and Zenodo records, each with quoted terms joined by OR,
      "EGGR 519", "WD 0142+312", "85294758", "303637562009656704", "J01451118+3132438", "26.29841 31.54478".
      No arXiv or Zenodo hits. OpenAlex returned Maxted et al. on velocities, Zuckerman et al. on metal lines
      and Kilic et al. on binaries. All services returned hits for the control "WD 1856+534".
      Coordinate text is not a cone search.
    - >-
      Indexed web queries included "EGGR 519" "period" TESS white dwarf rotation,
      "WD 0142+312" white dwarfs Kilic binary photometric variability,
      "85294758" TESS white dwarf rotation "303637562009656704",
      "014511.6" "3132" white dwarf ZTF period 29.7 min,
      "WDJ014511.23+313243.56" period TESS, "TIC 85294758" variability,
      "303637562009656704" ZTF TESS variability, "0142+312" "29.7" photometry white dwarf
      and "EGGR 519" TESS "29.7". Recovered SIMBAD identifiers and Kilic et al. (2020), no matching short period.
    - >-
      Literature checks by WD 0142+312, EGGR 519, J014511, author and title in indexed papers, arXiv and Crossref
      located the stellar and magnetic studies cited below. VizieR J/ApJ/898/84 in the same 60 arcsec cone
      returned Gaia 303637562009656704. None of the checked material identified this short brightness cycle.
    - "Web searches for MAST TESS mission acknowledgements, IRSA and Caltech ZTF public releases, and ESA Gaia DPAC citations located the provider references below. These were attribution checks only."
  result: "Prior work covers the star and the binary orbit. The completed searches found no earlier independent report of the short photometric period. Catalogue coverage and indexing are incomplete. No priority claim."
reported_to: "not yet"
---

## Evidence

TESS sector 17 photometry shows a brightness cycle with a period of **29.7154 ± 0.0012 minutes** and a flux semi-amplitude of **0.327 ± 0.026%**. A local frequency search of independent ZTF g, r and i photometry recovers the cycle at **29.715108 ± 0.000018 minutes** with a semi-amplitude of **4.92 ± 0.48 mmag**. The periods agree within the TESS uncertainty. Fitting the TESS data at the ZTF frequency gives the same flux semi-amplitude of 0.327 ± 0.026%.

The nearest other Gaia DR3 source lies 31.29 arcsec away at J2016.0. We predicted the target’s position at each ZTF observation using the DR3 position and proper motion (+308.699, −147.367) mas/yr. Restricting the fit to the 2,090 points within 0.5 arcsec of the predicted position gives a semi-amplitude of 4.94 ± 0.48 mmag.

In the parent study, @lbillings-pixel with Claude (Anthropic) identified WDJ014511.23+313243.56 as a likely double white dwarf in `s40_vet_manual.csv`. [Bédard et al. (2017)](https://doi.org/10.3847/1538-4357/aa8bb6) examined the overluminous system. [Kilic et al. (2020)](https://doi.org/10.1093/mnras/staa466) argued for binarity from the discrepancy between spectroscopic and photometric fits. This follow-up adds the short brightness cycle and leaves the parent study’s companion limits unchanged.

Earlier work includes radial velocities from [Maxted et al. (2000)](https://doi.org/10.1046/j.1365-8711.2000.03840.x), the metal-line survey of [Zuckerman et al. (2003)](https://doi.org/10.1086/377492), LAMOST spectroscopy from [Zhang et al. (2013)](https://doi.org/10.1088/0004-6256/146/2/34) and the 100 pc sample of [Kilic et al. (2020)](https://doi.org/10.3847/1538-4357/ab9b8d). Jacob West-Roberts included the source in the comparison table `wd_primaries_background.csv`.

## Measured

| Photometry | Accepted points | Period in minutes | Sinusoidal semi-amplitude |
| --- | ---: | ---: | ---: |
| TESS sector 17, corrected flux | 11,903 | 29.7154 ± 0.0012 | 0.327 ± 0.026% |
| ZTF combined | 2,097 | 29.715108 ± 0.000018 | 4.92 ± 0.48 mmag |
| ZTF g | 850 | fixed at combined fit | 5.19 ± 0.66 mmag |
| ZTF r | 1,118 | fixed at combined fit | 4.78 ± 0.69 mmag |
| ZTF i | 129 | fixed at combined fit | Inconclusive alone, rough upper limit 8.40 mmag |

Accepted TESS observations span 22.06 days from 1764.690 to 1786.750 in BJD TDB minus 2457000. Accepted ZTF observations span 1,703.66 days on 709 nights from HJD 2458280.947 to 2459984.609. The fitted ZTF frequency is 48.460197 ± 0.000029 cycles/day.

The graph uses archive HJD and phase `frac[(HJD − 2459000.5) × 48.460196752]`. Using 29.715 minutes for the fold would introduce 0.30 cycle of drift across the ZTF baseline. Points are weighted means of negative magnitude residuals, so brighter points lie higher. Bars give errors grouped by night with the fitted offsets held fixed.

## Inferred

Gaia DR4 gives 44.450 ± 0.007 days for the orbital solution and 44.450 ± 0.006 days for the alternative fit to the same system. The short brightness cycle is distinct from this orbit.

## Confidence

**Source of the variation.** Neither light curve resolves the known pair, and the catalogue positions cannot locate the varying light within a blend. Either component or a blended source could vary. Dilution and differences between passbands complicate comparisons of the amplitudes.

**Period agreement.** ZTF recovers the signal in a local frequency search. At the original rounded TESS period of 29.7155 minutes, the ZTF fit gives only 0.55 ± 0.53 mmag, with a rough upper limit of 1.61 mmag. The frequency difference from the ZTF optimum accumulates 1.09 cycles across the accepted observations.

At the current TESS period of 29.7154178 minutes, the ZTF fit still gives only 0.934 ± 0.484 mmag (Δχ² = 7.71), and the offset accumulates 0.86 cycle. Rounding alone cannot explain the weak fixed-frequency fits. We have no absolute phase connection between surveys.

**Seasonal recurrence.** At the frequency estimated from the full data set, the five well-sampled ZTF seasons give semi-amplitudes of 4.74–5.48 mmag. Phase offsets from the joint fit range from −0.061 to +0.042 cycle. These fits support recurrence only over the sampled intervals.

**Uncertainties.** The errors are local linear estimates grouped by integer MJD for ZTF and by quarter-day blocks for TESS. Amplitude errors assume a fixed frequency. Period errors describe the selected peak and exclude alias uncertainty. Both rough upper limits use the fitted amplitude plus twice its standard error and have no calibrated coverage near zero amplitude.

**Aliases and competing peaks.** The joint ZTF fit improves χ² by 211.14 over offsets alone. Strong daily aliases at approximately ±1 and ±2 cycles/day give Δχ² of 113.72–140.87. The i band alone favours a different local peak at 48.45667 cycles/day. In the earlier g, r and i scan over 5–200 cycles/day, the strongest r-band peak was at 5.0056 cycles/day. A comparison star shares that peak, suggesting a possible systematic.

**Comparison stars.** The same local frequency search on three field stars gives peak Δχ² of 13.98, 45.72 and 26.95 in ascending Gaia ID order. Their sampling and noise differ from the target’s. Gaia 303639314356306688 shares all 2,097 accepted exposures. On those exposures it gives 2.87 ± 0.42 mmag at 5.005635 cycles/day and 0.20 ± 0.44 mmag at the candidate frequency. Subtracting its magnitudes from the target’s and adding the measurement variances leaves 4.94 ± 0.41 mmag at the candidate frequency.

**Local randomisation.** We assigned a random sign to each night’s offset residuals, keeping all filters together. On a separate coarse grid of 81 frequencies, none of 999 trials reached the observed maximum Δχ² of 188.69. The plus-one estimate is 0.001 for this window under the assumption of independent, sign-symmetric nights.

**Earlier controls.** In the earlier night-sign test, 2,884/5,000 trials equalled or exceeded the statistic at the rounded seed. On the 801-frequency grid, 0/5,000 reached the observed maximum Δχ² of 210.899 (plus-one estimate 1/5,001).

Two sets of 200 random-phase injections at the rounded seed used a 3.583 mmag semi-amplitude. Median fixed-frequency Δχ² was 115.87 for equal amplitudes and 144.48 with g, r and i scaled by 1.3, 1.0 and 0.9.

These controls tested the fit on already selected data containing the signal. They cannot calibrate blind recovery or completeness. Neither randomisation accounts for the original target search, aliases outside the window or persistent systematics.

**Possible mechanisms.** Rotation with magnetic spots, pulsation and a harmonic of a period twice as long remain possible.

[Bagnulo & Landstreet (2022), Table 2](https://arxiv.org/pdf/2208.02655#page=17) list a magnetic-field nondetection for WD 0142+312 from spectropolarimetry by [Schmidt & Smith (1995)](https://doi.org/10.1086/175962). The nondetection cannot exclude weak fields.

Adding a sinusoid to the ZTF fit at half the fitted frequency gives a weak improvement (Δχ² = 2.05), and the second harmonic is marginal (Δχ² = 9.73). The observations do not establish a spin period.

## Left out

**TESS.** Of the 18,012 cadences in sector 17, 6,107 lacked a time or flux value and two additional rows were flagged. The earlier TESScut inspection reportedly placed the target on non-science rows in sector 85, so only sector 17 enters the fit.

We set aside the reported sector 17 centroid because the target-pixel file is unavailable here for rechecking. TESS pointing and background effects remain untested. There is no independent pixel localisation or second-sector measurement here.

**ZTF.** Catalogue flags account for all 213 rejected ZTF rows out of 2,310, including four after the last accepted exposure through HJD 2460169.862. The final season contributes only two points to the joint fit and has no separate fit.

We did not estimate a global false-alarm probability.

## Open questions

**Does the g-band signal persist?**

Obtain one continuous run of differential g-band photometry spanning at least six cycles, with exposures shorter than a tenth of a cycle. Fit a sinusoid at 48.460197 cycles/day with free phase. A semi-amplitude upper limit below 3 mmag at 95% confidence, calibrated with signal injections through the same reduction, would challenge persistence at the measured strength.

## Reproduce

From the Skydex root, run

```bash
python3 -I -B findings/followups/gaia-dr4-polluted-white-dwarf-companion-limits/code/eggr-519-modulation/verify.py
```

The standard-library script verifies input hashes and prints fits, controls and graph points. It uses the original TESS frequency in `seed.csv` to centre both searches after rounding the corresponding period. It refits the sector’s two-minute PDCSAP flux with equal weights after division by a 179-sample running median. The TESS grid spans ±0.2 cycles/day in steps of 0.002. The ZTF grid spans ±0.01 in steps of 0.000025. Local parabolic interpolation refines each peak.

ZTF uses unique exposures, zero catalogue flags, finite magnitudes and positive finite uncertainties. The joint sinusoid shares coefficients across g, r and i with inverse-variance weights and an offset for each object ID and season. Seasons are 365.25-day intervals from MJD 58150. Separate seasonal fits require more than 50 points.

The verifier runs the 81-frequency randomisation, recounts the earlier trials from `night_scores.csv` against refitted thresholds and repeats the injections using `phases.csv`. To regenerate those two files in an empty directory, run `python3 -I -B` with the path to `replay.py`. Only this optional step needs NumPy for the original random streams. The separate broad Lomb–Scargle maxima in `scan.csv` are historical results. The verifier uses the recorded r-band frequency for the matched comparison without repeating the broad search.

`extract.py` records the original queries and hashes. To rebuild the extracts, save each original ZTF response under its attached CSV name, the MAST file as `s17.fits`, and the Gaia responses as `field.csv` and `orbit.csv`. Run the extractor from an empty directory with the download directory as its argument. Live archive results can change. The bundled extracts suffice offline.

NASA’s Explorer Program funded [TESS (Ricker et al. 2015)](https://doi.org/10.1117/1.JATIS.1.1.014003). We obtained [SPOC (Jenkins et al. 2016)](https://doi.org/10.1117/12.2233418) photometry through [MAST](https://archive.stsci.edu/publishing/mission-acknowledgements) at STScI, operated by AURA under NASA contract NAS 5-26555. The sector 85 report used [TESScut (Brasseur et al. 2019)](https://ascl.net/1905.007). The [sector target list](https://heasarc.gsfc.nasa.gov/docs/tess/data/target_lists/sector017_targets_lists/GI_S017.csv) and [program register](https://heasarc.gsfc.nasa.gov/docs/tess/approved-programs.html) identify the guest investigators. The [ExoFOP-TESS observing notes](https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id=85294758) were empty when checked.

We used [publicly released ZTF light curves](https://www.ztf.caltech.edu/ztf-public-releases.html) from the Samuel Oschin Telescope at Palomar, retrieved through [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) (Bellm et al. 2019, Masci et al. 2019). NSF grants AST-1440341 and AST-2034437 supported ZTF. Of the accepted rows, 776 belong to program 1 and 1,321 to other programs. The target extract retains the program IDs.

We used data from ESA’s [Gaia mission (Gaia Collaboration 2016)](https://doi.org/10.1051/0004-6361/201629272), [DR3 (Gaia Collaboration 2023)](https://doi.org/10.1051/0004-6361/202243940) and [DR4 (Gaia Collaboration 2026)](https://arxiv.org/abs/2612.06191). The [Gaia Data Processing and Analysis Consortium](https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/) processed the data with funding from national institutions, particularly those participating in the Gaia Multilateral Agreement.
