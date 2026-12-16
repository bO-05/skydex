---
id: fl16y-chandra-counts
name: "Chandra source counts around 292 unassociated Fermi fields"
batch_count: 292
short_description: "46 X-ray sources inside the gamma-ray ellipses, compared with 55.3 from nearby sky by area alone."
claim: "The pooled inner count falls below the area-scaled outer count in this FL16Y screen, both with and without the previously reported J0933 field."
claim_type: null-result
kind: X-ray counterpart catalog audit
moving: false
discoverer: "Stephen Lantin (@astrobiopunk)"
discovered_date: "2026-12-15"
viewer: data-plot
viewer_data:
  plot:
    x_label: "Outer edge in squared ellipse radius"
    y_label: "Chandra sources per equal-area bin"
    series:
      - label: "292 fields excluding J0933"
        style: points
        points: [[1,46],[2,60],[3,51],[4,55]]
summary_rows:
  - {label: "Inner ellipses", value: "46 sources in 10 fields"}
  - {label: "Outer rings", value: "166 sources over 3× the nominal area"}
  - {label: "No rows in either region", value: "272 fields"}
reproduce:
  command: "python3 findings/code/fl16y-chandra-counts/audit.py"
  files:
    - {path: findings/code/fl16y-chandra-counts/audit.py, label: "Count and refresh the sample"}
    - {path: findings/code/fl16y-chandra-counts/fields.csv, label: "All selected ellipses including J0933"}
    - {path: findings/code/fl16y-chandra-counts/matches.csv, label: "All 218 inner and outer positions including J0933"}
  data_inputs: "FSSC gll_psc_v41.fit and HEASARC TAP csc master sources, queried 2026-12-15"
credit:
  observed_by: "Fermi LAT and Chandra"
  measured_by: "Fermi LAT team and Chandra Source Catalog team"
  found_by: "Stephen Lantin with AI assistance"
data:
  survey: "Fermi LAT and Chandra Source Catalog"
  release: "FL16Y and CSC 2.2"
  usage_rules: "Public catalog data, derived positions and counts only"
known_check:
  date: "2026-12-15"
  sources: ["Skydex", "FL16Y", "CSC 2.2", "ATNF 2.9.0"]
  result: "J0933 was reported separately. No ATNF position inside the ten other occupied inner ellipses. Catalog completeness varies."
reported_to: "not yet"
---

## Evidence

How often does a positional search for pulsar counterparts turn up X-ray sources just outside the search region? I used each Fermi 95% ellipse as the inner region and doubled both axes to define the outer boundary. The ring between them has three times the nominal inner area. Dividing it into three equal-area bins makes it possible to see whether a single ring drives the comparison.

I set aside [J0933](https://skydex.org/j0933-chandra) because I had already reported that field. The full selection recovers both of its inner sources. Recounting the archived queries reproduced the original field counts. A separate tangent-plane calculation gave the same inner and outer assignments for every retained row.

## Measured

| Sample | Squared radius 0–1 | 1–2 | 2–3 | 3–4 |
| --- | ---: | ---: | ---: | ---: |
| Excluding J0933 | 46 | 60 | 51 | 55 |
| All 293 fields | 48 | 60 | 53 | 57 |

Bins include their outer edge. All 218 CSC names are distinct. These are exact counts of catalog rows for fixed boundaries. No uncertainties in source positions or ellipse fits were propagated.

## Inferred

Uniform local density and equal sensitivity per unit area would predict 166/3 = 55.3 inner sources for the 292 fields. The observed 46 fall below that benchmark. Even the nearest equal-area control alone contains 60. Including J0933 gives 48 against 170/3 = 56.7.

## Confidence

The counts are reproducible. The area comparison has limited physical meaning. Only 20 of the 292 fields have a row within twice the ellipse radius. J0855.4-0720 alone contributes 18 inner and 33 outer rows. Chandra pointings, chip gaps, exposure and crowding can change the effective area substantially. No significance, individual association probability or limit on the pulsar population follows from this comparison.

## Left out

I required blank ASSOC1, ASSOC2, CLASS1 and CLASS2, zero Flags, Variability_Index below 30, positive LP_beta, LP_SigCurv at least 2, LP_EPeak from 500 to 5000 MeV inclusive and positive Conf_95_SemiMinor. All CSC rows within the boundary count, including extended and variable sources. No optical veto, event extraction or pulsation test entered the count. An unassociated catalog label can lag a published identification.

## Open questions

Would the comparison survive masking both regions to the same Chandra sensitivity threshold? Empty cones can lack coverage. Individual counterparts remain possible even where the pooled count shows no excess.

## Reproduce

Run the command above with Python 3.12 for the frozen tables. To rebuild in a fresh copy, install NumPy, Astropy and requests and append the path to the [Fermi LAT FL16Y](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/fl16y/) file gll_psc_v41.fit (SHA-256 057fc22a17c20d7e05500da78d93566f98b59b0648d86dea0f625b8e71c281de). This replaces the tables using 293 [HEASARC CSC](https://heasarc.gsfc.nasa.gov/w3browse/chandra/csc.html) cone queries. The script rotates each angular offset by the catalog position angle east of north and divides by the corresponding semiaxes. The live catalog can change.

## Corrections

None at publication.
