---
id: "skyhunt-g026-g011"
name: "Skyhunt G026 and G011"
batch_count: 2
short_description: "Two main-belt candidates. Six Sloan images may extend one orbit back to March 1999."
claim: "I propose two candidate links among isolated survey tracklets and identify a moving source consistent with G026 on two nights in March 1999."
claim_type: "link"
kind: "Main-belt asteroid candidates"
moving: true
discoverer: "David Hodge (@davidhodge)"
discovered_date: "2026-12-15"
viewer: "solar-orbit"
images: {"cutouts":[{"src":"findings/assets/skyhunt-g026-g011/sdss-745-r.webp","label":"SDSS · 1999-03-20 UTC · r · run 745","crosshair":[0.5,0.5]},{"src":"findings/assets/skyhunt-g026-g011/sdss-745-g.webp","label":"SDSS · 1999-03-20 UTC · g · run 745","crosshair":[0.555809772649335,0.4663213766050587]},{"src":"findings/assets/skyhunt-g026-g011/sdss-752-r.webp","label":"SDSS · 1999-03-21 UTC · r · run 752","crosshair":[0.5,0.5]},{"src":"findings/assets/skyhunt-g026-g011/sdss-752-g.webp","label":"SDSS · 1999-03-21 UTC · g · run 752","crosshair":[0.5565919792789911,0.4662075387485281]}],"cutout_label":"G026 · Sloan Digital Sky Survey DR17","fov_arcsec":42,"scale_label":"42″ across · North up, east left"}
coords: {"ra_deg":192.69116901417507,"dec_deg":-0.07753588246741851,"epoch_mjd":51257.334931658996}
identifiers: ["08033d","084f7e","08e36c","P10tzrS","P20JzIN","P20JYW2","H201185","P11Aqce","P11QLaJ","P21R3Ks","C1452K5","C1G1VY5","P22pZhv","P104Nao","P10mkA6","P10ny19","P10T8jQ","P21uSRF","P21vbsC","P11OshY","C0P0W95","P2272Qx","P128yHq","P12ptFF","P22pEDQ"]
summary_rows: [{"label":"Link candidates","value":"2"},{"label":"Survey positions","value":"85 on 25 nights"},{"label":"Fit positions","value":"62 on 19 nights"},{"label":"G026 image check","value":"6 SDSS frames · March 1999"}]
viewer_data: {"el":{"label":"G026","a":2.6233327875146935,"e":0.046944968811816444,"i":5.329053463773107,"node":151.07146893315758,"peri":289.3126983755592,"M0":44.808563027038815,"epoch":2460329.8818987887,"n":0.23196581805513006},"orbits":[{"label":"G026","a":2.6233327875146935,"e":0.046944968811816444,"i":5.329053463773107,"node":151.07146893315758,"peri":289.3126983755592,"M0":44.808563027038815,"epoch":2460329.8818987887,"n":0.23196581805513006},{"label":"G011","a":2.347042015461829,"e":0.10744580306476995,"i":6.125849068314778,"node":297.35188563381814,"peri":307.79789733463997,"M0":300.53824626296716,"epoch":2460729.9896145617,"n":0.27410867330740984}],"obs_jd":[2453634.80782,2453634.80866,2453635.81429,2453635.81513,2453640.81007,2453640.8109,2458395.93034,2458395.94273,2458395.9551,2458424.93363,2458424.96057,2460329.88941,2460329.90115,2460329.918435,2460329.9302,2460341.845524,2460341.857179,2460341.868872,2460341.880608,2461288.841793,2461288.847395,2461288.852976,2461288.858554,2461296.88998,2461296.90086,2461296.911797]}
reproduce: {"command":"cd findings/code/skyhunt-g026-g011 && python reproduce.py","files":[{"path":"findings/code/skyhunt-g026-g011/G026-timing-sensitivity.json","label":"Alternative exposure midpoints and predicted offsets"},{"path":"findings/code/skyhunt-g026-g011/G026-SDSS-calibrated.md","label":"Gaia measurements and timing checks"},{"path":"findings/code/skyhunt-g026-g011/G026-SDSS-calibrated.json","label":"SDSS measurements for four nights"},{"path":"findings/code/skyhunt-g026-g011/g011-decam.csv","label":"G011 exploratory DECam positions. May 26 is ambiguous."},{"path":"findings/code/skyhunt-g026-g011/gaia-check.json","label":"Alternative SDSS calibration using Gaia DR3"},{"path":"findings/code/skyhunt-g026-g011/catalog.json","label":"Tracklet IDs, fit membership and both orbital solutions"},{"path":"findings/code/skyhunt-g026-g011/reproduce.py","label":"Refit the two proposed links and check excluded nights"},{"path":"findings/code/skyhunt-g026-g011/REPRODUCE.md","label":"Data sources, software versions and instructions"},{"path":"findings/code/skyhunt-g026-g011/frames.json","label":"Source frame URLs, checksums and predictions"},{"path":"findings/code/skyhunt-g026-g011/plates.py","label":"SDSS centroid measurements and display reprojection"},{"path":"findings/code/skyhunt-g026-g011/measurements.json","label":"SDSS measured offsets and display coordinates"},{"path":"findings/code/skyhunt-g026-g011/decam.csv","label":"G026 candidate DECam matches and reference epochs"}],"data_inputs":"MPC ITF snapshots 2026-12-15 23:27 and 2026-12-16 06:28 UTC, JPL DE440 and DE441, SDSS DR17 and NOIRLab Source Catalog DR2."}
credit: {"observed_by":"Apache Point (705), Pan-STARRS (F51 and F52), Kitt Peak–Bok (V00), Subaru (T09), Sloan Digital Sky Survey and CTIO DECam (W84).","measured_by":"Original survey teams for all reported MPC positions. SDSS image checks by David Hodge with Codex. DECam source catalog measurements from NOIRLab. G011 image measurements by David Hodge with Codex, using Gaia DR3 for calibration.","found_by":"David Hodge (@davidhodge) with Skyhunt and OpenAI Codex. Credit here refers to proposed linkages."}
data: {"survey":"Minor Planet Center ITF, Sloan Digital Sky Survey, NOIRLab Source Catalog","release":"ITF 2026-12-15 23:27 UTC (fits) and 2026-12-16 06:28 UTC (verification), SDSS DR17, NSC DR2","usage_rules":"Public data. Image credit to the Sloan Digital Sky Survey. The MPC positions are referenced by tracklet."}
known_check: {"date":"2026-12-16","sources":["MPC obs_sbn via LIneA","MPC ITF","MPCORB","JPL numbered and unnumbered asteroid tables","Skydex tracklet search"],"result":"No flags in the nominal-orbit screen or shared tracklet identifiers in the Skydex entries reviewed. SKY-001 proximity flag examined below. All 85 positions appear once as isolated in the queried windows. No conflicts with published or accepted rows. Unprocessed submissions are invisible."}
reported_to: "MPC identification service, 2026-12-16 06:51 UTC. Receipt acknowledged for both links. Decisions pending."
---

## Evidence

An orbit fitted to survey reports from 2005–2026 put G026 in two Sloan Digital Sky Survey fields six years before the first observation used in the fit. The r and g images show a faint source moving northwest against the stars on both nights. The panels show the predicted positions in the 1999 images. The orbit view shows both candidates. The observation markers refer to G026.

| SDSS night (UTC) | Run | Elapsed time | Predicted motion | Measured motion | Vector difference |
|---|---:|---:|---:|---:|---:|
| 1999 Mar 20 | 745 | 286.5 s | 2.74″ | 2.72″ | 0.05″ |
| 1999 Mar 21 | 752 | 286.6 s | 2.77″ | 2.67″ | 0.11″ |

These are candidate earlier detections. All six frames were located using predictions made from the existing 42 G026 survey positions. The orbit fits below exclude every archival image measurement. The direction on both nights is consistent with the predicted motion. The vector differences measure agreement between two displacements. Absolute astrometric uncertainty remains to be established.

The motion table uses the SDSS frame WCS. A separate recalibration using 48–64 Gaia DR3 stars per image gave motion-vector errors of 0.086″ and 0.120″. The corresponding plate RMS was 0.024″ to 0.039″. That scatter excludes target centroid and timing uncertainty. Matching nearby station 645 records on the two 1999 nights suggests times about 27 s earlier than our row estimates. The resulting shift is about 0.26″. Under that convention, offsets range from 0.34″ to 0.47″ against the full orbit and from 0.53″ to 0.66″ against the restricted orbit. The two motion-vector errors change by less than 0.001″. Absolute astrometry remains provisional.

## Measured

The [MPC Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) contains 25 short sequences of observations for these two candidates. For each proposed orbit I used only observing seasons with two or more nights for the principal fit. Gaps of more than 237 days separate seasons.

| Candidate | Full ITF span (UTC) | Tracks | Positions | Fit nights | Fit positions | RMS | Largest error on omitted positions |
|---|---|---:|---:|---:|---:|---:|---:|
| G026 | 2005 Sep 21 – 2026 Sep 13 | 13 | 42 | 9 | 26 | 0.142″ | 0.428″ |
| G011 | 2012 Oct 23 – 2026 Sep 5 | 12 | 43 | 10 | 36 | 0.172″ | 0.456″ |

The six SDSS DR17 images cover r, i and g on each night. I fit a Gaussian centroid on a constant local sky using the original pixel values. The displayed 42″ fields use the frame WCS, a common center per night, mild Gaussian smoothing and an asinh display stretch. Approximate exposure times account for drift scanning. The quoted displacements use the more widely separated r and g exposures. The public images and data are credited to the [Sloan Digital Sky Survey](https://www.sdss4.org/dr17/).

Seven entries in the NOIRLab Source Catalog DR2 fall within 0.52″ of the full G026 solution. Two DECam detections on 2018 Aug 10 moved 1.44″ in 171 s against a prediction of 1.52″. Their motion vectors differ by 0.12″. These matches came from a targeted search, with the orbit fixed before comparison.

Two additional 2025 Apr 30 DECam exposures show a moving source near the predicted G011 positions. The measured displacement is 3.87″ in 1,230 s, compared with a prediction of 3.99″. The May observations remain exploratory. A separate streak-contaminated exposure was excluded.

## Inferred

The fitted heliocentric semimajor axes are 2.6233 au for G026 and 2.3470 au for G011. Each is consistent with a main-belt orbit. If the March 1999 identification holds, the G026 record spans approximately 27.5 years. Both labels are local review identifiers.

## Confidence

Skyhunt searched 237,709 overlapping fields. After removing a historical positive control and a possible known-object match, 386 sets of observations grouped into 326 connected groups by shared tracklet. Nineteen survived a selection requiring a decade of coverage, ten nights and a worst 2026 prediction error no greater than 0.30″. The selection used the 2026 data, so these errors describe retrospective consistency.

A separate implementation used ASSIST and REBOUND with JPL planetary and asteroid perturbations. Both proposed links met the MPC night counts after dropping one-night seasons. In two further tests, dropping each season in turn or dropping all one-night seasons at once, both maximum prediction errors remained below an exploratory 0.65″ threshold. This threshold was chosen after inspecting results. It is an internal ranking criterion. The tests share starting solutions and survey observations. This preselected sample gives no calibrated false-positive rate. The original season test used the full set, including one-night seasons.

A stricter test used only the 19 proposed tracks. Leaving out one night at a time gave worst errors of 0.324″ for G026 and 0.450″ for G011. Leaving out whole seasons gave maxima of 5.016″ and 0.438″ respectively. Without 2005 the G026 fit starts in 2018. The uncertainty along its largest axis reaches 29.37″ in that extrapolation, assuming 0.30″ independent measurement errors per coordinate. G011 is less sensitive to a missing season. Reversing the time order within each track increased RMS above 15″ for both candidates.

The December 15, 2026 snapshots of [MPCORB](https://www.minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz) and the [JPL element tables](https://ssd.jpl.nasa.gov/sb/elem_tables.html) produced no flags. The screen retained objects within 0.075 au in heliocentric position or 0.5° in geocentric direction at the catalog epoch, then tested those orbits at the observation times. It flagged overall RMS at most 60″ or any complete track within 30″. This can miss uncertain and missing orbits. New designations, overlapping submissions and unpublished matches remain possible.

A duplicate search of the [MPC numbered and unnumbered observation archives](https://minorplanetcenter.net/iau/ECS/MPCAT-OBS/MPCAT-OBS.html) scanned 550,814,973 lines. Both files end on 2026 Apr 14. For the 48 of 62 fit positions within that date range, no published sky position matched within 10 seconds and 10 arcseconds. Fourteen positions fall after the cutoff. This historical search excludes pending observations.

A separate 2026 Dec 16 UTC check used the [MPC obs_sbn table](https://docs.minorplanetcenter.net/mpc-ops-docs/data-and-services/schema/obs-sbn/) via [LIneA](https://userquery.linea.org.br/metadata/mpc_sbn/obs_sbn/). Across all stations, each of the 85 survey positions matched just its original isolated observation within 10 s and 10″. No accepted or published observation matched. All 85 original records remained byte-identical in the 06:28 UTC ITF. Unprocessed submissions and replication delays remain possible.

A [reported coordinate issue in Stripe 82](https://skydex.org/mpc-itf-stripe82-ra-reflection) prompted a sign check on the Apache Point 705 records. The listed right ascensions fit the local scan geometry better than their reflections. I found no common tracklet with the [Skydex snapshot](https://github.com/macrogrants/skydex/tree/6f04056d40209ba8f262213705aa90c5bac5ab04) reviewed.

The Skydex checker flagged proximity to [SKY-001](https://skydex.org/sky-001). The two coordinates are about 86 arcminutes apart at epochs 8,057 days apart. The proposed orbits differ in semimajor axis (2.623 vs 2.849 au) and inclination (5.33° vs 9.90°), and they share no tracklet IDs.

## Left out

The two principal fits leave out 16 positions from four G026 nights and seven from two G011 nights. The data table records the full list and the fit membership. No new archival measurements were added to the ITF links. For G026, an additional 2003 Sloan visit and two 2005 visits were examined. The 2003 signal was too weak for the motion claim. I excluded a weak 2022 CFHT candidate from the quantitative case. Other candidates from the original search are outside this two-object report. Additional image checks vary in quality. The illustrated Sloan nights show the earliest coherent G026 sequences I found.

## Open questions

Could either chain belong to an object with an uncertain existing orbit? Could a submission still in processing overlap these detections? Can independent astrometry from the March 1999 frames reproduce both sequences? Discoverer attribution and official identification remain open.

## Reproduce

Use the attached catalog and instructions to verify the 62-position fits and the 23 omitted positions. The scripts use the archived track IDs, site coordinates and content checksums. The image list supplies direct SDSS frame links, source digests and predictions for independent centroid checks. NOIRLab catalog IDs and residuals are in the G026 DECam table. A separate table lists G011 image candidates. The independent orbit calculations use uniform 0.3″ weights per coordinate. These are modeling assumptions. The original 80-column records do not include individual uncertainties. Skyhunt used Codex for search implementation, verification and preparation of this report.

## Corrections

No corrections recorded.
