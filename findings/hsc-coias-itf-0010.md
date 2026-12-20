---
id: hsc-coias-itf-0010
name: "COIAS H495293 + H430117 + H495294 + H489648"
short_description: "An unlinked COIAS object beyond Neptune in Subaru HSC images of 2015 and 2016, with three more nights measured"
subtitle: "Candidate link · four unlinked COIAS tracklets of July 2015 and September 2016 and our positions on four nights · about 43 au away"
claim: "Four tracklets that the COIAS project reported from Subaru Hyper Suprime-Cam images of 2015 July 15, 22 and 23 and 2016 September 7, still unlinked in the Minor Planet Center's Isolated Tracklet File on 2026-12-14, and eleven positions we measured in HSC images of 2015 July 14 and 2016 August 28, September 5 and 7 fit one distant body (about 43 au from the Sun; a 57.4 ± 0.8 au, e 0.46): a candidate link of an uncatalogued body that COIAS reported first. An orbit that does not use the 2016 tracklet passes within 0.24″ of it."
claim_type: link and precovery of unlinked tracklets
status: candidate
kind: trans-neptunian-object-candidate
moving: true
discoverer: "Sergiy Usatyuk (@Rasbora1337)"
discovered_date: "2026-11-30"
viewer: sky-cutout
identifiers:
  - "H495293, H430117, H495294, H489648 (COIAS's tracklets at station T09 in the MPC's Isolated Tracklet File)"
  - "search-v2-0010 (working name; trkSub c10a0714 in the attached ADES file)"
coords:
  ra_deg: 352.7296841
  dec_deg: -0.5593102
  epoch_mjd: 57217.597510
images:
  cutouts:
  - src: findings/assets/hsc-coias-itf-0010/2015-07-14_g_ours.webp
    label: "2015-07-14 · HSC g · 180 s · visit 34508 · our position · S/N 16.5"
    crosshair: [0.5, 0.5]
  - src: findings/assets/hsc-coias-itf-0010/2015-07-15_r_coias.webp
    label: "2015-07-15 · HSC r · visit 34788 · COIAS H495293, at COIAS's position"
    crosshair: [0.5, 0.5]
  - src: findings/assets/hsc-coias-itf-0010/2015-07-22_z_coias.webp
    label: "2015-07-22 · HSC z · visit 36516 · COIAS H430117, at COIAS's position"
    crosshair: [0.5, 0.5]
  - src: findings/assets/hsc-coias-itf-0010/2015-07-23_y_coias.webp
    label: "2015-07-23 · HSC y · visit 36846 · COIAS H495294, at COIAS's position"
    crosshair: [0.5, 0.5]
  - src: findings/assets/hsc-coias-itf-0010/2016-08-28_g_ours.webp
    label: "2016-08-28 · HSC g · 150 s · visit 84480 · our position · S/N 13.3"
    crosshair: [0.5, 0.5]
  - src: findings/assets/hsc-coias-itf-0010/2016-09-05_i_ours.webp
    label: "2016-09-05 · HSC i · 200 s · visit 85380 · our position · S/N 23.4"
    crosshair: [0.5, 0.5]
  - src: findings/assets/hsc-coias-itf-0010/2016-09-07_r_ours.webp
    label: "2016-09-07 · HSC r · 150 s · visit 86134 · our position · S/N 26.0"
    crosshair: [0.5, 0.5]
  fov_arcsec: 20
  scale_label: "20″ · north up, east left"
summary_rows:
  - label: link
    value: "7 nights in 14 months"
    dim: "25 positions: COIAS's 12 on 2015 July 15, 22 and 23 and 2 on 2016 September 7; our 3 on 2015 July 14 and 8 on 2016 August 28, September 5 and 7 · fit RMS 0.10″"
  - label: distance
    value: "about 43 au"
    dim: "43.29–43.35 au in August 2015 · a 57.4 ± 0.8 au · e 0.46 ± 0.01 · i 4.47° · q 31.0 ± 0.3 au"
  - label: first
    value: "COIAS"
    dim: "its tracklets were reported to the MPC from Subaru station T09 before ours; still unlinked on 2026-12-14"
  - label: MPC
    value: "positions submitted 2026-12-02 and 2026-12-17"
    dim: "our 3 positions of 2015-07-14 and our 8 of 2016; not processed yet; no link or designation in the MPC's files of 2026-12-14"
viewer_data:
  export_pill: "Candidate link · COIAS tracklets + our positions on four nights · Subaru HSC, 2015 and 2016"
reproduce:
  command: null
  files:
    - path: findings/code/hsc-coias-itf-0010/0010_2015-07-14.psv
      label: "ADES (PSV): our 3 positions of 2015-07-14 (HSC g, visits 34500, 34508, 34516); names in the header are placeholders"
    - path: findings/code/hsc-coias-itf-0010/0010_2015-07-14.xml
      label: "The same 3 positions as ADES XML"
    - path: findings/code/hsc-coias-itf-0010/0010_2016.psv
      label: "ADES (PSV): our 8 positions of 2016 August 28 (g), September 5 (i) and September 7 (r); names in the header are placeholders"
    - path: findings/code/hsc-coias-itf-0010/0010_2016.xml
      label: "The same 8 positions as ADES XML"
    - path: findings/code/hsc-coias-itf-0010/coias_itf_lines.txt
      label: "COIAS's 14 positions as the MPC's Isolated Tracklet File gave them on 2026-12-14 (their report, not ours)"
    - path: findings/code/hsc-coias-itf-0010/link_0010.json
      label: "The proposed link: the four COIAS tracklets and our four, with the fits of the 15 positions of 2015 and of all 25 (state vector and covariance)"
    - path: findings/code/hsc-coias-itf-0010/acknowledgements.md
      label: "Acknowledgement texts of HSC-SSP and the Subaru Telescope, Pan-STARRS1, COIAS"
  repo: null
  data_inputs: "HSC-SSP public data release 3 (PDR3), single-exposure warps of the DEEP2-3 field, 2015 July, and calibrated single exposures of the Wide layer, 2016 August and September; Gaia DR3 as reference stars for 2016; the MPC's Isolated Tracklet File (COIAS's tracklets)"
credit:
  observed_by: "Subaru Telescope (8.2 m, Maunakea; MPC code T09) with Hyper Suprime-Cam, for the Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP); the observers' names in the ADES file are those COIAS gives for T09"
  measured_by: "2015 July 15, 22 and 23 and 2016 September 7: the COIAS project (citizen science on HSC-SSP images, led by S. Urakawa), as reported to the MPC; 2015 July 14, 2016 August 28 and September 5, and two further exposures of 2016 September 7: AI agent sessions directed by the poster"
  found_by: "COIAS (the four tracklets); the link, the nights of 2015 July 14, 2016 August 28 and September 5: Sergiy Usatyuk (@Rasbora1337), with AI agent sessions under the poster's direction"
data:
  survey: "Hyper Suprime-Cam Subaru Strategic Program, Deep layer field DEEP2-3 (2015) and Wide layer (2016), public data release 3"
  release: "HSC-SSP PDR3 (2021), warps as served in November 2026, calibrated single exposures (CORR) as served on 2026-12-16"
  usage_rules: "Public data release; the HSC-SSP acknowledgement is required in publications (acknowledgements.md)"
known_check:
  date: "2026-12-14"
  sources:
    - "MPC Isolated Tracklet File of 2026-12-14 15:12 UTC (8,933,159 lines): all 12 lines of H495293, H430117 and H495294 and the 2 of H489648 are still there, unlinked. H489648 lies on the object's path on 2016 September 7; we saw it only after this entry was first posted, because our earlier look at the file covered July 2015 alone. No other tracklet comes within 1′ of the object's path in July 2015: of 31 other tracklets with lines within 10′ of it (2015 July 8–30), the nearest, H430096, passes 67″ away moving 6.3″/h, against the object's 1.2–1.6″/h. The four tracklets and our trkSub appear in neither the MPC's identifications file nor its new identifications list"
    - "MPCORB.DAT and DAILY.DAT of 2026-12-14 15:12 UTC (1,639,029 orbits; 1,599,614 distinct bodies), each moved two-body to the four nights of 2015: no orbit within 1′ on all four nights. On 2016 September 7 none comes within 3′ of H489648. Only 2014 HO104 came within 1′, on one night (3.6″ on July 15, 2–6′ on the others); JPL's ephemeris puts it 388″ or more from every position: a different body"
    - "MPChecker at our position of 2015-07-14 and at the first position of each COIAS night of 2015 (not of 2016), asked 2026-12-14, with (14570) Burkam, 0.67° away on 2015-07-14, found at its place as a control: no known object within 1′; the nearest is 2015 RV330, 1.2′ from the July 22 position. JPL's small-body identification service did not answer that night (time-outs of 120 s, three times at each place, and of 300 s once more at the control). MPChecker asked again on 2026-12-14 at about 15:30 UTC at the same four places found the control again and no known object within 1′; JPL's service timed out once more (120 s) and was not asked again. So JPL's service is not part of this check"
    - "Skydex findings, read whole in a local copy of the public repository (commit 51d3e791, 2026-12-14 00:54 UTC) by a separate session: no entry has positions near the object in 2015, and no file there names H495293, H430117 or H495294 (searched 2026-12-14, and again at Skydex commit 6811e07d, 15:04 UTC) or H489648 (searched 2026-12-15 in both copies). Its possible orbits spread over degrees in other years, so whether another entry holds it then cannot be told"
  result: "Not linked or designated by the MPC as of 2026-12-14. Not checked: a 2021 master's thesis (Su, National Central University, Taiwan) on HSC-SSP Deep-layer TNO candidates, whose text could not be reached from here."
reported_to: "Minor Planet Center: our positions of 2015-07-14 were submitted by the poster, in the poster's own name, on 2026-12-02 (not through COIAS; no link or designation in the MPC's files of 2026-12-14). COIAS reported its four tracklets earlier. Our 8 positions of 2016 were submitted by the poster on 2026-12-17 (submission 2026-12-17T16:09:05.509_0000CQLF). The link has not been proposed formally."
---

## Evidence

The COIAS project (citizen science on public Subaru Hyper Suprime-Cam images) reported four tracklets of a slow
moving object to the Minor Planet Center: **H495293** (2015 July 15, r), **H430117** (July 22, z) and **H495294**
(July 23, y) from the HSC-SSP Deep field DEEP2-3, and **H489648** (2016 September 7, r) from its Wide layer,
14 positions from station T09. On 2026-12-14 all four are still unlinked in the MPC's Isolated Tracklet File.

We found the same object on **2015 July 14**, one night before COIAS's first, in three single HSC g exposures of 180 s
(visits 34500, 34508 and 34516), and measured it in each: S/N 11.7, 16.5 and 13.0, g about 24.9. With COIAS's
positions of 2015 that makes four nights over 9.0 days, and one fit of those 15 positions leaves an RMS of 0.11″ and no
residual above 3σ (find_orb gives the same 0.11″).

We also found it on **2016 August 28** (three g exposures of 150 s, S/N 9.5 to 13.3) and **2016 September 5** (i, one of 30 s and two
of 200 s, S/N 12 to 23), and measured two exposures of **2016 September 7** that COIAS did not report (r, S/N 11 and 26). With H489648 and
these, the object has seven nights over 14 months, and one fit of all 25 positions leaves an RMS of 0.10″ (χ² 17 for 44 degrees of
freedom), with no residual above 3σ.

**H489648 belongs.** An orbit through the 15 positions of 2015 and our six of 2016 August 28 and September 5, which uses neither H489648
nor any weaker night, passes 0.12″ and 0.24″ from its two positions (COIAS's are given to 0.1″). An unrelated tracklet of that night moving like
this one would lie so near by chance in fewer than one case in a million. Our own measurements of the same two exposures lie within 0.02″ of that
orbit. When this entry first included H489648, it leaned on two weaker nights of ours, 2015 November 8 and 2016 August 1; it no longer does,
and both agree with the new orbit (see Left out).

**How the new nights were found.** The place and its error were written down for every exposure first: about 0.1″ from all earlier positions, the two weaker nights and
H489648 among them. On each night exactly one star-like source lies there in every exposure with usable pixels at the place; it moves with the orbit between exposures, has the expected
brightness, and nothing is there in images of other dates. The same search at 500 places moved at random by 15–150″ found nothing that passes, on
either night.

The pictures are 20″ across, north up, east left. The first is our night of 2015 at our position; the next three are COIAS's
nights of 2015, centred on COIAS's reported positions (rounded to 0.1″ in their report); the last three are 2016 August 28, September 5 and 7 at
our positions.

## Measured

- **Our positions of 2015.** Each exposure on its own, in the public PDR3 warps: the body fitted with a Gaussian of the visit's
  seeing on the difference from a template (the median of the same band on other nights). Uncertainties 0.042–0.063″ per coordinate. The astrometry is the
  release's own (Pan-STARRS1 PV3 reference catalogue, calibrated to Gaia DR1). Times are mid-exposure from the warps'
  DATE-AVG (TAI) converted to UTC; on nine exposures this agrees with COIAS's reported times within 0.35 s.
- **Our positions of 2016.** Each exposure on its own, in the release's calibrated single-CCD images: the body fitted with the CCD's own stellar profile, drawn out by its motion
  during the exposure, on a plate solution of 23–47 Gaia DR3 stars. The release's own astrometry gives the same places within 0.02″. On 41 positions of 34
  catalogued asteroids in exposures of the same nights the code lies (−0.019 ± 0.009, +0.012 ± 0.004)″ from JPL's places, along and across their motion; 0.025″ is therefore added to
  every error, which makes them 0.027–0.050″ per coordinate. On the two exposures COIAS measured on 2016 September 7 ours lie
  0.12″ and 0.25″ from COIAS's. All eight are visible in their stamps.
- **Each position of 2015** is visible in its stamp to the AI session that measured it, and at 300 random places on the same
  difference image at most one gives as much signal.
- **Method check.** The same code on known objects, chosen before their pixels were fetched: 66 exposures of 17
  numbered main-belt asteroids lie (−0.008, +0.022)″ from JPL's positions, with no timing error along their motion; 12
  exposures of catalogued trans-Neptunian objects lie (−0.031, +0.007)″ from theirs.
- **Against COIAS.** On 18 of COIAS's own exposures our code measures positions (+0.14 ± 0.03, −0.07 ± 0.04)″ from
  COIAS's. Part of that may be the rounding of their report (0.01 s, 0.1″).

## Inferred

- **Distance.** The four nights of 2015 fit a body 40–46 au from the Sun (best 43.6 au), inclination 4.3–4.6°, beyond Neptune.
  They do not determine the orbit: orbits with a from 38 to 1,260 au fit (find_orb's best is a 45 ± 11 au).
- **Orbit.** All 25 attached positions give a 57.42 ± 0.85 au, e 0.459 ± 0.013, i 4.469°, perihelion 31.05 ± 0.27 au (1σ; heliocentric, at 2015 August 19). Without H489648 they
  give a 57.4 ± 0.9 au. The last version of this entry, with 17 positions, left a open from 46 au upward. Two seasons 14 months apart still
  leave the orbit less certain than these formal errors may suggest: it has not been tested on a third season.
- **Uncatalogued is not new.** COIAS reported it first. Whether it is a known object or a new one, and whose it is,
  is for the Minor Planet Center to say.

## Confidence

- **Two seasons, four nights and three.** The MPC's published criteria ask, for a link over two oppositions, for three nights in one and two in the
  other; the link now has four and three. It has not been proposed there. Since 2026-12-11 the MPC takes positions from public archives only from
  submitters it has verified.
- **One measuring session each.** The positions of 2016 were measured by one AI session; its second code gave the same image centres to 0.01″, but no second
  session measured them. Our three positions of 2015 were measured and looked at by one AI session; no second session
  measured these three exposures again. An earlier, independent session had found the object on July 14 in the
  night's exposures combined (signal 23.8 in its own measure), at the same place: its positions and those of the
  session that first measured these nights lie 0.006–0.047″ apart on every night both measured.
- **Precovery of a reported object.** Our night adds to COIAS's tracklets; it does not replace them.

## Left out

- Two positions of 2015 August 10 (narrow band NB0816, 900 s): they pass our rules only at the edge (3 of 301 random
  places give as much signal), the night's third exposure lies on a star's halo, and the MPC has no band code for
  NB0816. With them the arc of 2015 would be 26.9 days.
- 2015 July 20 (a faint template source under the object in one of two exposures), 2015 November 8 (masked rows,
  and the remaining exposure fails the chance test) and 2016 August 1 (one usable exposure). The last
  two agree with the orbit of the attached positions. They are still not attached, because each fails our rules for a reportable night.
- 2016 August 28, visit 84448 (30 s): the body is there, at S/N 6.6, under our limit of 7. 2016 September 5, visits 85338 and 85364: the place lies on bad
  pixels; visits 85350, 85374 and 85376: it falls outside their CCDs. 2016 September 7, visits 86020 and 86074: measured, but they are COIAS's.

## Open questions

- Does the 2021 thesis of Su (National Central University; 43 TNO candidates from HSC-SSP Deep and UltraDeep data,
  39 described as new) list this object? Its text could not be reached from here.
- Its orbit to better than a few tenths of an au: that needs a third season.

## Reproduce

Our eleven positions (ADES PSV and XML) and COIAS's fourteen, as the ITF gives them, are attached with the proposed
link. The HSC-SSP PDR3 images are public (with a free account) in the HSC-SSP data archive. Our positions of 2016 are from visits 84450, 84464 and 84480 (August 28), 85314,
85316 and 85380 (September 5), 86018 and 86134 (September 7). The pictures are cut from those images. The measuring code is not published with this entry.

AI disclosure: the search, the measurements, the fit and the checks were run by AI agent sessions directed by the
poster.

## Credit and acknowledgements

The object was found and reported first by the **COIAS** project ("Come On! Impacting ASteroids", Japan Spaceguard
Association and University of Aizu, led by S. Urakawa), whose volunteers measured its four tracklets in HSC-SSP
images. All seven nights were observed with Hyper Suprime-Cam on the Subaru Telescope for the Hyper Suprime-Cam Subaru
Strategic Program.

The Hyper Suprime-Cam (HSC) collaboration includes the astronomical communities of Japan and Taiwan, and Princeton
University. The HSC instrumentation and software were developed by the National Astronomical Observatory of Japan
(NAOJ), the Kavli Institute for the Physics and Mathematics of the Universe (Kavli IPMU), the University of Tokyo, the
High Energy Accelerator Research Organization (KEK), the Academia Sinica Institute for Astronomy and Astrophysics in
Taiwan (ASIAA), and Princeton University. Funding was contributed by the FIRST program from the Japanese Cabinet
Office, the Ministry of Education, Culture, Sports, Science and Technology (MEXT), the Japan Society for the Promotion
of Science (JSPS), Japan Science and Technology Agency (JST), the Toray Science Foundation, NAOJ, Kavli IPMU, KEK,
ASIAA, and Princeton University. This work is based on data collected at the Subaru Telescope and retrieved from the
HSC data archive system, which is operated by the Subaru Telescope and Astronomy Data Center (ADC) at NAOJ. We are
honored and grateful for the opportunity of observing the Universe from Maunakea, which has the cultural, historical
and natural significance in Hawaii.

Astrometric reference: Pan-STARRS1 (through the release's calibration) for 2015, Gaia DR3 (ESA, Gaia DPAC) for 2016. Known-object check: the Minor Planet Center's
files and MPChecker, and JPL's Horizons ephemerides. The providers' texts, verbatim, are in the
attached `acknowledgements.md`.

## Corrections

- 2026-12-14: first posting.
- 2026-12-15: a fourth COIAS tracklet, H489648 of 2016 September 7, was found in the Minor Planet Center's unlinked file on the
  object's path, where this entry had said three; names, counts, arc, fits and the attached line and link files now
  include it.
- 2026-12-17: the object found on 2016 August 28 and September 5 and measured on two more exposures of September 7; H489648 thereby confirmed
  without our two weaker nights, and the orbit closed; text, counts, pictures and link file changed, files `0010_2016` added.
- 2026-12-17, later: our positions of 2016 were submitted to the MPC; the MPC row and `reported_to` say so.
