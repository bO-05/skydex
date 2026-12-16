---
id: j0933-chandra
name: "2CXO J093344.5-623317"
short_description: "A soft X-ray source inside a suspected gamma-ray pulsar’s error ellipse"
claim: "Of two Chandra sources inside the FL16Y J0933.7-6232 ellipse, I prioritize 2CXO J093344.5-623317 for pulsar timing searches based on its soft photons, position and Gaia separation."
claim_type: link
kind: Candidate X-ray counterpart of a gamma-ray pulsar candidate
moving: false
discoverer: "Stephen Lantin (@astrobiopunk)"
discovered_date: "2026-12-15"
viewer: data-plot
coords: {ra_deg: 143.435756, dec_deg: -62.554910}
identifiers: ["2CXO J093344.5-623317", "CXOGSG J093344.5-623317"]
images: {survey: auto, fov_arcsec: 36}
viewer_data:
  plot:
    mode: spectrum
    x_label: "Band midpoint (keV)"
    y_label: "Events per 0.5 keV in 2 arcsec"
    series:
      - label: "2CXO J093344.5-623317"
        style: points
        points: [[0.75,7],[1.25,7],[1.75,0],[2.25,1],[2.75,1]]
reproduce:
  command: "python3 findings/code/j0933-chandra/analyze.py"
  files:
    - {path: findings/code/j0933-chandra/analyze.py, label: "Fermi selection, catalog cones and Chandra aperture counts"}
  data_inputs: "FSSC gll_psc_v41.fit, Chandra acisf14813N003_evt2.fits.gz, HEASARC csc and ESA Gaia DR3"
credit:
  observed_by: "Chandra ACIS ObsID 14813 (PI Pablo Saz Parkinson), Fermi LAT and ESA Gaia"
  measured_by: "CXC, Fermi LAT Collaboration and Gaia DPAC. Event extraction and comparison by Stephen Lantin with OpenAI Codex assistance."
  found_by: "Stephen Lantin (@astrobiopunk), counterpart prioritization only"
data:
  survey: "Chandra, Fermi LAT, Gaia"
  release: "Chandra public N003 Level 2, HEASARC CSC, FL16Y v41, Gaia DR3"
  usage_rules: "Public archive data. Only derived measurements and code included."
known_check:
  date: "2026-12-15"
  sources: ["Skydex", "NED", "SIMBAD", "VSX", "ATNF 2.9.0", "HEASARC", "Gaia DR3", "CASDA RACS-low2", "OpenAlex", "arXiv", "Swift-XRT unassociated source survey"]
  result: "Known Chandra source and previously proposed pulsar field. No priority claim for either or for the pairing. No pulsations established here."
reported_to: "not yet"
---

## Evidence

Start a position-constrained pulsation search at the southern of the two Chandra positions. It is closer to the Fermi centroid and its photons are much softer. Both sources merit testing. The gamma-ray source could also have a counterpart below Chandra's detection limit.

[Acero et al. (2026)](https://doi.org/10.3847/1538-4357/ae74d3) highlighted 4FGL J0933.8−6232 for pulsar searches and list previous searches including Einstein@Home. The [Swift field inventory](https://e1-swiftweb24.swift.psu.edu/unassociated/source.php?source=4FGLJ0933.8-6232) already lists both Chandra sources (Stroh & Falcone 2013). This comparison uses the updated LAT ellipse and an extraction from the archived events. The two Chandra catalog names for the southern detection refer to the same sky source.

## Measured

[FL16Y](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/psc/) J0933.7−6232 is centered at 143.4451°, −62.5446°. Its 95% semiaxes are 0.0153° and 0.0149°, PA −70.92° east of north. LP curvature significance is 19.014229, fitted peak 2138.5513 ± 81.74544 MeV and variability index 14.609069. The minimum annual square root of TS is 10.969046. Mean catalog photon fluxes for years 1–8 and 9–16 are approximately 5.743 and 5.753 × 10⁻⁹ cm⁻² s⁻¹ respectively.

Chandra ACIS observed on 2012-12-04. Counts below use 2″ apertures at CSC coordinates with 5–15″ background annuli. The last column gives the nearest Gaia DR3 separation without motion correction.

| 2CXO | Offset from LAT | Fraction of 95% radius | 0.5–2 keV | 2–7 keV | Annulus 0.5–7 keV | Gaia |
|---|---:|---:|---:|---:|---:|---:|
| J093344.5−623317 | 40.23″ | 0.750 | 14 | 2 | 34 | 6.33″ |
| J093346.3−623155 | 45.43″ | 0.843 | 1 | 8 | 29 | 8.74″ |

The southern source has CSC error semimajor axis 0.83571″ and broad aperture flux 1.8 × 10⁻¹⁵ erg cm⁻² s⁻¹ (catalog bounds 1.2–2.4 in the same units scaled by 10⁻¹⁵). CSC confusion and extent flags are false. The graph shows raw counts through 3 keV. No southern aperture events fell from 3 to 7 keV. The counts have Poisson noise and no response correction.

## Inferred

Dividing by the geometric area ratio of 50 gives 0.68 expected background events and 15.32 net for the southern source, assuming uniform exposure and background. Splitting at the elapsed-time midpoint gives 7 and 9 aperture events against 21 and 13 annular events. The northern source gives 4 and 5 against 16 and 13. Both persist. The soft distribution is compatible with thermal emission but does not establish a temperature or source class.

## Confidence

Strong pulsar search field, tentative X-ray link. The exploratory LAT screen used Galactic longitude above 180°, absolute latitude above 3°, positive 95% major axis and zero flags. Of 2,524 rows, 43 had variability index below 30, positive LP beta, curvature significance at least 10 and peak 500–5000 MeV. Those include 24 MSP and 6 PSR labels, versus 77 and 9 before the spectral and variability cuts. Other classes also pass. I took the highest curvature significance among four rows with both class and both association fields blank. The threshold was tightened after inspecting the broader search. These fractions cannot give a posterior probability.

There are 11 CSC sources between one and 2.5 ellipse radii, or about 2.10 expected inside under uniform density. Two inside is ordinary. As a post hoc check, one inside and zero outside have both at least 80% of aperture events below 2 keV and no Gaia source within 3″. Small numbers, variable sensitivity and tuning make this descriptive only. A faint active star, distant AGN or unrelated compact object remains plausible.

## Left out

No ATNF 2.9.0 pulsar was found inside this ellipse in a static position match. Neither CASDA AS110.racs_low2_v02 nor racs_low2_v_v01 returned a row within 18″ of the southern position. Continuum catalogs cannot rule out a radio pulsar. OpenAlex and arXiv searches used IDs and decimal positions. Zenodo timed out on some queries and ExoFOP returned target pages of uncertain relevance. No comprehensive novelty or deep optical exclusion is claimed. The Skydex checker returned no SIMBAD entry within 30″ or VSX entry within 20″. Some Gaia orbit and exoplanet queries failed. The checker displays “Extragalactic” for the NED match at 0.1″. Direct inspection of NEDTAP.objdir shows the same 2CXO identifier with blank prefphytype and z. The displayed class is a fallback label in check_ned. No galaxy classification follows from this match. Moving-object searches were omitted for this persistent field.

## Open questions

Can a position-constrained LAT search recover coherent pulses at either location, with a separate validation interval and trials correction including binary parameters? Deep optical imaging or spectroscopy could identify a contaminant. ACIS TIMEDEL is 3.14104 s, too coarse to test millisecond pulsations.

## Reproduce

Run the command above with Python 3, NumPy, SciPy, Astropy and requests in a writable directory with network access. The script pins the two files by SHA-256 and queries live 0.04° CSC and Gaia cones. It uses spherical position angles, the event table tangent projection and half-open energy intervals. Compare the two in-ellipse rows and the surrounding control rows. Ancillary literature, ATNF and radio checks are separate. See the [FL16Y description](https://arxiv.org/abs/2602.22148) and [Abdollahi et al. 2022](https://doi.org/10.3847/1538-4365/ac6751). Checker revision 71ee9fa.

## Corrections

None at submission.
