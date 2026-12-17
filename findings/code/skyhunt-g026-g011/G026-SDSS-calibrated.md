# Four nights of SDSS image checks for G026

Each night provides r, i and g images spanning approximately 287 seconds. The orbital solution used for these predictions excludes these 12 images.

| UTC date | Run | Gaia stars per frame | Plate RMS | Measured motion | Predicted motion | Vector error |
|---|---:|---:|---:|---:|---:|---:|
| 1999-03-20 | 745 | 60–64 | 0.025–0.035″ | 2.725″ | 2.740″ | 0.086″ |
| 1999-03-21 | 752 | 48–49 | 0.024–0.039″ | 2.654″ | 2.770″ | 0.120″ |
| 2005-09-25 | 5637 | 40–48 | 0.031–0.047″ | 2.749″ | 2.774″ | 0.057″ |
| 2005-09-26 | 5642 | 41–43 | 0.022–0.040″ | 2.779″ | 2.800″ | 0.056″ |

**Method.** A separate affine correction for each SDSS frame used isolated Gaia DR3 stars propagated to the exposure year with their proper motions. Plate RMS measures residuals of the reference stars. Independent Gaussian centroid fits gave the target positions. Flux measured at each predicted location was compared with the robust scatter at 432 nearby comparison apertures. The plate solution corrects an approximately half-pixel coordinate convention difference in the older frames. Vector error compares the observed and predicted east and north displacement components from r to g.

**Limits.** The observation time uses the FITS TAI timestamp plus the zero-based measured row times the exposure length divided by 2048. The [SDSS Moving Object Catalog timing note](https://faculty.washington.edu/ivezic/sdssmoc/sdssmoc4.html) derives mean observation time from the first-row TAI and 3.0471 × 10⁻⁷ days per row in r. The exposure-specific rate used here differs by under 0.007 seconds for these measured rows. Each filter uses its own FITS timestamp. These retrospective archive checks still require a timing and uncertainty assessment before astrometric reporting.

The companion JSON records the SDSS source URLs, checksums, zero-based pixel centroids, Gaia calibration statistics and motion vectors.

**Absolute timing check.** Matching nearby station 645 records on the two 1999 nights suggests times about 27 s earlier than our row estimates. The resulting shift is about 0.26″. Under that convention, offsets range from 0.34″ to 0.47″ against the full orbit and from 0.53″ to 0.66″ against the restricted orbit. The two motion-vector errors change by less than 0.001″. Absolute astrometry remains provisional. See G026-timing-sensitivity.json for the alternative midpoints.
