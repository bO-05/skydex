---
id: tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements
name: "TYC 9263-765-1 (TIC 263630223)"
batch_count: null
short_description: "15.84-min rapid pulsation across 7 TESS sectors (2023-2026) paired with Nd III / Pr III enrichment in VLT/UVES"
claim: "TYC 9263-765-1 (TIC 263630223, Gaia DR4 5799134769442832640) shows a confirmed 15.84-minute (90.92 to 90.91 d^-1) rapid pulsation across all seven 200-second TESS sectors (2023-2026) localized to the target star, paired with confirmed Nd III, Pr III, Nd II, and Ba II absorption enrichment in public ESO VLT/UVES spectra (Program 111.2558.001, PI S. Borisov); roAp vs delta Scuti classification and full priority remain open."
claim_type: candidate
kind: rapid-pulsator-chemically-peculiar-candidate
known_host: true
moving: false

discoverer: "Project Aletheia (@0100001001101111)"
discovered_date: "2026-12-14"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null

coords:
  ra_deg: 231.188989
  dec_deg: -69.452825
  epoch_mjd: 60068.0

identifiers:
  - "TYC 9263-765-1"
  - "TIC 263630223"
  - "Gaia DR4 5799134769442832640"
  - "GALAH 190211004301273"
  - "2MASS J15244536-6927101"
  - "UCAC4 103-090763"
  - "GSC 09263-00765"

summary_rows:
  - label: TESS rapid pulse
    value: "15.84 min (90.92->90.91 d^-1)"
    dim: "All 7 200s sectors (S65-S102, 2023-2026, 58,960 SAP pts); 283->128->153 ppm"
  - label: Nyquist & PRF check
    value: "chi^2 5.9 vs 215.2 · PRF +52.9"
    dim: "LTT favors 90.92 over 341.08 d^-1; target beats all 328 Gaia neighbors"
  - label: VLT/UVES rare earths
    value: "Nd+Pr 608 mA · Pr10 675 mA"
    dim: "0/100 shifts beat rest (ESO 111.2558.001, PI S. Borisov); synthesis open"
  - label: class & priority
    value: "AMBIGUOUS_ROAP_VS_DSCT"
    dim: "0 prior pulse reports (ADS 401); emailed PI S. Borisov; no UVES priority claimed"

viewer_data:
  plot:
    mode: spectrum
    title: "TYC 9263-765-1 (TIC 263630223): TESS 200s Amplitude Spectrum Across 2023, 2025 & 2026"
    x_label: "Frequency (cycles / day)"
    y_label: "Pulsation Semi-Amplitude (ppm)"
    highlight_x: 90.923
    series:
      - label: "TESS S65 (May 2023 · 283 ppm @ 90.923 d^-1)"
        color: "#0284c7"
        style: line
        points:
          - [90.68, 17.6]
          - [90.6825, 18.7]
          - [90.685, 20.8]
          - [90.6875, 23.6]
          - [90.69, 27.1]
          - [90.6925, 30.8]
          - [90.695, 34.7]
          - [90.6975, 38.5]
          - [90.7, 42.1]
          - [90.7025, 45.4]
          - [90.705, 48.3]
          - [90.7075, 50.7]
          - [90.71, 52.6]
          - [90.7125, 53.9]
          - [90.715, 54.6]
          - [90.7175, 54.9]
          - [90.72, 54.6]
          - [90.7225, 53.9]
          - [90.725, 52.8]
          - [90.7275, 51.5]
          - [90.73, 49.8]
          - [90.7325, 47.9]
          - [90.735, 45.8]
          - [90.7375, 43.5]
          - [90.74, 40.9]
          - [90.7425, 38.2]
          - [90.745, 35.2]
          - [90.7475, 32.1]
          - [90.75, 28.8]
          - [90.7525, 25.6]
          - [90.755, 22.6]
          - [90.7575, 20.3]
          - [90.76, 19.1]
          - [90.7625, 19.3]
          - [90.765, 21.0]
          - [90.7675, 23.8]
          - [90.77, 27.0]
          - [90.7725, 30.3]
          - [90.775, 33.3]
          - [90.7775, 35.7]
          - [90.78, 37.4]
          - [90.7825, 38.1]
          - [90.785, 37.7]
          - [90.7875, 36.3]
          - [90.79, 33.7]
          - [90.7925, 30.1]
          - [90.795, 25.6]
          - [90.7975, 20.7]
          - [90.8, 16.3]
          - [90.8025, 14.2]
          - [90.805, 16.4]
          - [90.8075, 21.9]
          - [90.81, 28.9]
          - [90.8125, 36.1]
          - [90.815, 43.1]
          - [90.8175, 49.2]
          - [90.82, 54.3]
          - [90.8225, 58.0]
          - [90.825, 60.1]
          - [90.8275, 60.5]
          - [90.83, 59.0]
          - [90.8325, 55.6]
          - [90.835, 50.3]
          - [90.8375, 43.2]
          - [90.84, 34.5]
          - [90.8425, 24.6]
          - [90.845, 14.2]
          - [90.8475, 7.8]
          - [90.85, 15.2]
          - [90.8525, 26.9]
          - [90.855, 38.8]
          - [90.8575, 50.0]
          - [90.86, 60.0]
          - [90.8625, 68.2]
          - [90.865, 74.3]
          - [90.8675, 77.9]
          - [90.87, 78.8]
          - [90.8725, 76.6]
          - [90.875, 71.3]
          - [90.8775, 62.8]
          - [90.88, 51.3]
          - [90.8825, 37.2]
          - [90.885, 22.1]
          - [90.8875, 16.1]
          - [90.89, 31.6]
          - [90.8925, 54.4]
          - [90.895, 79.6]
          - [90.8975, 105.8]
          - [90.9, 132.3]
          - [90.9025, 158.4]
          - [90.905, 183.4]
          - [90.9075, 206.7]
          - [90.91, 227.7]
          - [90.9125, 246.0]
          - [90.915, 261.0]
          - [90.9175, 272.3]
          - [90.92, 279.8]
          - [90.9225, 283.1]
          - [90.925, 282.2]
          - [90.9275, 277.1]
          - [90.93, 267.9]
          - [90.9325, 254.9]
          - [90.935, 238.4]
          - [90.9375, 218.8]
          - [90.94, 196.5]
          - [90.9425, 172.2]
          - [90.945, 146.2]
          - [90.9475, 119.4]
          - [90.95, 92.2]
          - [90.9525, 65.4]
          - [90.955, 39.5]
          - [90.9575, 15.7]
          - [90.96, 10.3]
          - [90.9625, 29.1]
          - [90.965, 46.4]
          - [90.9675, 60.7]
          - [90.97, 71.9]
          - [90.9725, 79.9]
          - [90.975, 84.6]
          - [90.9775, 86.1]
          - [90.98, 84.7]
          - [90.9825, 80.6]
          - [90.985, 74.2]
          - [90.9875, 65.9]
          - [90.99, 56.2]
          - [90.9925, 45.5]
          - [90.995, 34.5]
          - [90.9975, 24.2]
          - [91.0, 16.2]
          - [91.0025, 14.2]
          - [91.005, 18.7]
          - [91.0075, 25.0]
          - [91.01, 30.7]
          - [91.0125, 35.0]
          - [91.015, 37.6]
          - [91.0175, 38.2]
          - [91.02, 36.9]
          - [91.0225, 33.7]
          - [91.025, 28.9]
          - [91.0275, 22.6]
          - [91.03, 15.0]
          - [91.0325, 6.6]
          - [91.035, 2.9]
          - [91.0375, 12.1]
          - [91.04, 21.4]
          - [91.0425, 30.3]
          - [91.045, 38.6]
          - [91.0475, 46.1]
          - [91.05, 52.4]
          - [91.0525, 57.4]
          - [91.055, 61.1]
          - [91.0575, 63.4]
          - [91.06, 64.4]
          - [91.0625, 64.2]
          - [91.065, 62.9]
          - [91.0675, 60.7]
          - [91.07, 58.0]
          - [91.0725, 55.0]
          - [91.075, 52.0]
          - [91.0775, 49.5]
          - [91.08, 47.4]
          - [91.0825, 45.9]
          - [91.085, 44.9]
          - [91.0875, 44.1]
          - [91.09, 43.3]
          - [91.0925, 42.1]
          - [91.095, 40.3]
          - [91.0975, 37.7]
          - [91.1, 34.0]
          - [91.1025, 29.4]
          - [91.105, 23.8]
          - [91.1075, 17.4]
          - [91.11, 10.8]
          - [91.1125, 6.5]
          - [91.115, 10.5]
          - [91.1175, 18.4]
          - [91.12, 26.9]
          - [91.1225, 35.3]
          - [91.125, 43.3]
          - [91.1275, 50.6]
          - [91.13, 57.0]
          - [91.1325, 62.2]
          - [91.135, 66.2]
          - [91.1375, 68.8]
          - [91.14, 70.0]
          - [91.1425, 69.7]
          - [91.145, 67.9]
          - [91.1475, 64.8]
          - [91.15, 60.4]
          - [91.1525, 54.9]
          - [91.155, 48.5]
          - [91.1575, 41.3]
          - [91.16, 33.6]
      - label: "TESS S93 (Jun 2025 · 211 ppm @ 90.917 d^-1)"
        color: "#f59e0b"
        style: line
        points:
          - [90.68, 36.9]
          - [90.6825, 41.0]
          - [90.685, 44.9]
          - [90.6875, 48.4]
          - [90.69, 51.4]
          - [90.6925, 53.8]
          - [90.695, 55.5]
          - [90.6975, 56.4]
          - [90.7, 56.6]
          - [90.7025, 56.0]
          - [90.705, 54.6]
          - [90.7075, 52.7]
          - [90.71, 50.1]
          - [90.7125, 47.3]
          - [90.715, 44.2]
          - [90.7175, 41.1]
          - [90.72, 38.3]
          - [90.7225, 36.0]
          - [90.725, 34.2]
          - [90.7275, 33.1]
          - [90.73, 32.5]
          - [90.7325, 32.4]
          - [90.735, 32.4]
          - [90.7375, 32.3]
          - [90.74, 31.9]
          - [90.7425, 31.1]
          - [90.745, 29.7]
          - [90.7475, 27.7]
          - [90.75, 25.1]
          - [90.7525, 22.2]
          - [90.755, 19.0]
          - [90.7575, 16.0]
          - [90.76, 13.8]
          - [90.7625, 13.3]
          - [90.765, 14.8]
          - [90.7675, 17.7]
          - [90.77, 21.3]
          - [90.7725, 24.9]
          - [90.775, 28.3]
          - [90.7775, 31.1]
          - [90.78, 33.3]
          - [90.7825, 34.7]
          - [90.785, 35.3]
          - [90.7875, 34.9]
          - [90.79, 33.8]
          - [90.7925, 31.9]
          - [90.795, 29.3]
          - [90.7975, 26.1]
          - [90.8, 22.5]
          - [90.8025, 18.8]
          - [90.805, 15.1]
          - [90.8075, 11.9]
          - [90.81, 9.6]
          - [90.8125, 9.0]
          - [90.815, 9.7]
          - [90.8175, 11.2]
          - [90.82, 12.8]
          - [90.8225, 14.4]
          - [90.825, 15.7]
          - [90.8275, 17.2]
          - [90.83, 18.9]
          - [90.8325, 21.2]
          - [90.835, 24.3]
          - [90.8375, 28.2]
          - [90.84, 32.8]
          - [90.8425, 37.8]
          - [90.845, 42.9]
          - [90.8475, 48.0]
          - [90.85, 52.6]
          - [90.8525, 56.5]
          - [90.855, 59.4]
          - [90.8575, 61.0]
          - [90.86, 61.1]
          - [90.8625, 59.6]
          - [90.865, 56.2]
          - [90.8675, 50.9]
          - [90.87, 43.6]
          - [90.8725, 34.3]
          - [90.875, 23.2]
          - [90.8775, 10.9]
          - [90.88, 8.0]
          - [90.8825, 22.6]
          - [90.885, 39.8]
          - [90.8875, 58.0]
          - [90.89, 76.7]
          - [90.8925, 95.7]
          - [90.895, 114.3]
          - [90.8975, 132.3]
          - [90.9, 149.3]
          - [90.9025, 164.8]
          - [90.905, 178.5]
          - [90.9075, 190.1]
          - [90.91, 199.2]
          - [90.9125, 205.8]
          - [90.915, 209.5]
          - [90.9175, 210.4]
          - [90.92, 208.3]
          - [90.9225, 203.3]
          - [90.925, 195.6]
          - [90.9275, 185.3]
          - [90.93, 172.6]
          - [90.9325, 157.9]
          - [90.935, 141.4]
          - [90.9375, 123.6]
          - [90.94, 104.9]
          - [90.9425, 85.6]
          - [90.945, 66.3]
          - [90.9475, 47.3]
          - [90.95, 29.0]
          - [90.9525, 12.3]
          - [90.955, 6.6]
          - [90.9575, 19.3]
          - [90.96, 31.2]
          - [90.9625, 41.2]
          - [90.965, 48.9]
          - [90.9675, 54.2]
          - [90.97, 57.3]
          - [90.9725, 58.1]
          - [90.975, 56.8]
          - [90.9775, 53.5]
          - [90.98, 48.6]
          - [90.9825, 42.3]
          - [90.985, 35.1]
          - [90.9875, 27.4]
          - [90.99, 20.2]
          - [90.9925, 15.2]
          - [90.995, 15.1]
          - [90.9975, 19.6]
          - [91.0, 25.6]
          - [91.0025, 31.6]
          - [91.005, 36.7]
          - [91.0075, 40.7]
          - [91.01, 43.3]
          - [91.0125, 44.3]
          - [91.015, 43.9]
          - [91.0175, 41.9]
          - [91.02, 38.5]
          - [91.0225, 33.7]
          - [91.025, 27.9]
          - [91.0275, 21.2]
          - [91.03, 13.9]
          - [91.0325, 7.2]
          - [91.035, 6.7]
          - [91.0375, 13.3]
          - [91.04, 21.0]
          - [91.0425, 28.4]
          - [91.045, 35.2]
          - [91.0475, 41.2]
          - [91.05, 46.2]
          - [91.0525, 50.0]
          - [91.055, 52.7]
          - [91.0575, 54.1]
          - [91.06, 54.3]
          - [91.0625, 53.3]
          - [91.065, 51.3]
          - [91.0675, 48.3]
          - [91.07, 44.6]
          - [91.0725, 40.2]
          - [91.075, 35.5]
          - [91.0775, 30.6]
          - [91.08, 25.7]
          - [91.0825, 21.2]
          - [91.085, 17.4]
          - [91.0875, 14.5]
          - [91.09, 12.6]
          - [91.0925, 11.8]
          - [91.095, 11.6]
          - [91.0975, 11.5]
          - [91.1, 11.0]
          - [91.1025, 10.1]
          - [91.105, 8.6]
          - [91.1075, 6.4]
          - [91.11, 3.7]
          - [91.1125, 0.7]
          - [91.115, 3.2]
          - [91.1175, 7.0]
          - [91.12, 10.9]
          - [91.1225, 14.8]
          - [91.125, 18.5]
          - [91.1275, 22.0]
          - [91.13, 25.0]
          - [91.1325, 27.5]
          - [91.135, 29.4]
          - [91.1375, 30.7]
          - [91.14, 31.3]
          - [91.1425, 31.2]
          - [91.145, 30.5]
          - [91.1475, 29.2]
          - [91.15, 27.4]
          - [91.1525, 25.2]
          - [91.155, 22.7]
          - [91.1575, 20.0]
          - [91.16, 17.2]
      - label: "TESS S99 (Jan 2026 · 128 ppm @ 90.914 d^-1 + 90.74 d^-1)"
        color: "#ec4899"
        style: line
        points:
          - [90.68, 55.6]
          - [90.6825, 57.3]
          - [90.685, 58.3]
          - [90.6875, 58.5]
          - [90.69, 57.7]
          - [90.6925, 55.8]
          - [90.695, 52.9]
          - [90.6975, 48.8]
          - [90.7, 43.8]
          - [90.7025, 37.7]
          - [90.705, 30.9]
          - [90.7075, 23.4]
          - [90.71, 15.8]
          - [90.7125, 9.3]
          - [90.715, 9.1]
          - [90.7175, 15.6]
          - [90.72, 23.6]
          - [90.7225, 31.6]
          - [90.725, 39.2]
          - [90.7275, 46.0]
          - [90.73, 51.9]
          - [90.7325, 56.7]
          - [90.735, 60.2]
          - [90.7375, 62.4]
          - [90.74, 63.1]
          - [90.7425, 62.5]
          - [90.745, 60.5]
          - [90.7475, 57.2]
          - [90.75, 52.7]
          - [90.7525, 47.1]
          - [90.755, 40.6]
          - [90.7575, 33.4]
          - [90.76, 25.8]
          - [90.7625, 18.1]
          - [90.765, 10.7]
          - [90.7675, 6.2]
          - [90.77, 9.2]
          - [90.7725, 15.4]
          - [90.775, 21.4]
          - [90.7775, 26.9]
          - [90.78, 31.4]
          - [90.7825, 35.0]
          - [90.785, 37.5]
          - [90.7875, 38.9]
          - [90.79, 39.3]
          - [90.7925, 38.6]
          - [90.795, 37.1]
          - [90.7975, 34.8]
          - [90.8, 31.9]
          - [90.8025, 28.4]
          - [90.805, 24.7]
          - [90.8075, 21.0]
          - [90.81, 17.4]
          - [90.8125, 14.4]
          - [90.815, 12.3]
          - [90.8175, 11.6]
          - [90.82, 12.4]
          - [90.8225, 14.4]
          - [90.825, 17.1]
          - [90.8275, 20.4]
          - [90.83, 24.0]
          - [90.8325, 28.0]
          - [90.835, 32.3]
          - [90.8375, 36.8]
          - [90.84, 41.5]
          - [90.8425, 46.3]
          - [90.845, 50.9]
          - [90.8475, 55.2]
          - [90.85, 59.0]
          - [90.8525, 62.2]
          - [90.855, 64.4]
          - [90.8575, 65.6]
          - [90.86, 65.6]
          - [90.8625, 64.3]
          - [90.865, 61.7]
          - [90.8675, 57.7]
          - [90.87, 52.5]
          - [90.8725, 46.3]
          - [90.875, 39.6]
          - [90.8775, 33.3]
          - [90.88, 29.0]
          - [90.8825, 29.0]
          - [90.885, 34.2]
          - [90.8875, 43.1]
          - [90.89, 54.0]
          - [90.8925, 65.7]
          - [90.895, 77.4]
          - [90.8975, 88.7]
          - [90.9, 99.1]
          - [90.9025, 108.3]
          - [90.905, 116.0]
          - [90.9075, 121.9]
          - [90.91, 126.0]
          - [90.9125, 128.1]
          - [90.915, 128.0]
          - [90.9175, 125.8]
          - [90.92, 121.6]
          - [90.9225, 115.4]
          - [90.925, 107.3]
          - [90.9275, 97.6]
          - [90.93, 86.5]
          - [90.9325, 74.3]
          - [90.935, 61.3]
          - [90.9375, 47.9]
          - [90.94, 35.0]
          - [90.9425, 23.8]
          - [90.945, 18.2]
          - [90.9475, 22.0]
          - [90.95, 31.1]
          - [90.9525, 41.2]
          - [90.955, 50.7]
          - [90.9575, 59.0]
          - [90.96, 65.8]
          - [90.9625, 71.1]
          - [90.965, 74.6]
          - [90.9675, 76.4]
          - [90.97, 76.5]
          - [90.9725, 75.0]
          - [90.975, 72.0]
          - [90.9775, 67.6]
          - [90.98, 62.1]
          - [90.9825, 55.7]
          - [90.985, 48.6]
          - [90.9875, 41.0]
          - [90.99, 33.2]
          - [90.9925, 25.4]
          - [90.995, 18.1]
          - [90.9975, 11.7]
          - [91.0, 7.7]
          - [91.0025, 8.5]
          - [91.005, 12.1]
          - [91.0075, 16.0]
          - [91.01, 19.3]
          - [91.0125, 21.8]
          - [91.015, 23.5]
          - [91.0175, 24.5]
          - [91.02, 24.9]
          - [91.0225, 24.7]
          - [91.025, 24.2]
          - [91.0275, 23.7]
          - [91.03, 23.3]
          - [91.0325, 23.1]
          - [91.035, 23.4]
          - [91.0375, 24.1]
          - [91.04, 25.1]
          - [91.0425, 26.2]
          - [91.045, 27.3]
          - [91.0475, 28.3]
          - [91.05, 28.9]
          - [91.0525, 29.1]
          - [91.055, 28.9]
          - [91.0575, 28.1]
          - [91.06, 26.9]
          - [91.0625, 25.1]
          - [91.065, 22.9]
          - [91.0675, 20.4]
          - [91.07, 17.6]
          - [91.0725, 14.6]
          - [91.075, 11.6]
          - [91.0775, 8.9]
          - [91.08, 6.9]
          - [91.0825, 6.2]
          - [91.085, 7.0]
          - [91.0875, 8.6]
          - [91.09, 10.5]
          - [91.0925, 12.2]
          - [91.095, 13.7]
          - [91.0975, 14.9]
          - [91.1, 15.7]
          - [91.1025, 16.3]
          - [91.105, 16.5]
          - [91.1075, 16.6]
          - [91.11, 16.6]
          - [91.1125, 16.6]
          - [91.115, 16.6]
          - [91.1175, 16.8]
          - [91.12, 17.3]
          - [91.1225, 18.0]
          - [91.125, 19.0]
          - [91.1275, 20.2]
          - [91.13, 21.6]
          - [91.1325, 23.0]
          - [91.135, 24.6]
          - [91.1375, 26.2]
          - [91.14, 27.7]
          - [91.1425, 29.1]
          - [91.145, 30.3]
          - [91.1475, 31.4]
          - [91.15, 32.3]
          - [91.1525, 32.9]
          - [91.155, 33.3]
          - [91.1575, 33.3]
          - [91.16, 33.0]

reproduce:
  command: "python3 findings/code/tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements/reproduce_summary.py"
  files:
    - path: findings/code/tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements/reproduce_summary.py
      label: Verify 7-sector TESS drift vs Nyquist alias chi^2, PRF scores, and UVES REE sums
    - path: findings/code/tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements/audited_measurements.json
      label: Independently audited 9-sector TESS, 4-sector PRF, and ESO UVES measurement tables
  repo: null
  data_inputs: "TESS QLP v01 FFI light curves (hlsp_qlp_tess_ffi_s0065/66/93/99/100/101/102-0000000263630223_tess_v01_llc.fits) & TESScut 7x7 stamps via MAST; JPL Horizons TESS (-95) ephemeris; ESO VLT/UVES Phase-3 spectra ADP.2023-09-25T11:38:29.400 (red) & ADP.2023-09-25T11:38:29.410 (blue) from Program 111.2558.001 / 0111.D-0046(A) (PI S. Borisov, doi:10.18727/archive/50)."

credit:
  observed_by: "NASA TESS Mission (MIT QLP / MAST); PI S. Borisov, ESO VLT/UVES Program 111.2558.001 / 0111.D-0046(A)"
  measured_by: "Project Aletheia (with two independent zero-shared-code Codex hostile audits)"
  found_by: "Project Aletheia (@0100001001101111)"

data:
  survey: "NASA TESS Full-Frame Images (MIT QLP) & ESO VLT/UVES Phase-3 Science Archive"
  release: "TESS QLP S12, S39, S65, S66, S93, S99-S102; ESO UVES ADP.2023-09-25T11:38:29.400 & .410 (Program 111.2558.001, PI S. Borisov)"
  usage_rules: "Public NASA/MAST TESS HLSP QLP data and public ESO Phase-3 archive (doi:10.18727/archive/50). Credit PI S. Borisov and ESO Program 111.2558.001; no priority claimed on the UVES spectrum."

known_check:
  date: "2026-12-14"
  sources: ["SIMBAD", "AAVSO VSX", "VizieR (82 tables, Renson III/260, Skiff B/mk, Balona 2022)", "Holdsworth et al. (2021, 2024)", "Rolo et al. (2026)", "Zhou DSCT V13 (153,323 stars)", "arXiv", "OpenAlex", "Zenodo", "ESO telbib", "SkyDex"]
  result: "NOVELTY_UNCHECKED: Star is known and GALAH DR3/DR4 (plus Kos et al. 2025) previously reported elevated [Nd/Fe]. Zero prior reports of the 15.84-min pulsation were found in VSX, Holdsworth+2021/2024, Rolo+2026, Zhou 153k DSCT, or SkyDex; Green et al. (2023) Table 2 lists score = 0.000000. Authorized NASA ADS full-text API returned HTTP 401, and we emailed PI S. Borisov on 2026-12-14 to check for any in-progress publication."

reported_to: "Emailed PI S. Borisov (ESO Program 111.2558.001) on 2026-12-14 to check for any in-progress publication"
---

## Evidence

**Attribution & Priority Notice:** The optical spectra analyzed here are public ESO VLT/UVES Phase-3 products from **ESO Program `111.2558.001` (`0111.D-0046(A)`), PI S. Borisov** (`doi:10.18727/archive/50`). We emailed **PI S. Borisov** on `2026-12-14` to check whether a publication on this program's targets is in progress, and we explicitly **do NOT claim priority on the UVES spectrum** or full literature priority prior to an authorized NASA ADS full-text check and PI response.

Two separate zero-shared-code Codex hostile audits independently verified both halves of this signal on **`TYC 9263-765-1`** (`TIC 263630223`, `Gaia DR4 5799134769442832640`):

1. **Confirmed `15.84-minute` (`90.92 -> 90.91 d^-1`) rapid pulsation across all seven 200-second TESS sectors (2023-2026):**
   - Across `58,960` quality-zero `SAP_FLUX` measurements in Sectors `65, 66, 93, 99, 100, 101, 102` (plus long-cadence `S12`/`S39` which sample too slowly to resolve the mode directly), every single 200-second sector has its largest fast oscillation peak near `90.92 -> 90.91 d^-1` (`1.0523 mHz`, `15.838 min`).
   - Half-sector amplitudes agree within every sector (`269/299`, `271/254`, `209/208`, `144/109`, `101/118`, `166/161`, `136/172 ppm`), survive `DET_FLUX`/`KSPSAP_FLUX`, momentum-dump excision (`+/-0.10 d` around quality bit 32), background/centroid regression, and `39` local QLP control sectors (including `11` matched camera/CCD records, none exceeding `2.47 sigma`).
   - **Nyquist reflection (`341.08 d^-1`) rejected via light-travel-time modulation:** Rebuilding barycentric times from raw TESScut spacecraft cadence + JPL Horizons TESS (`-95`) vectors resolves a `103-131 s` range discrepancy in QLP S100-S102 timestamps and tests the super-Nyquist reflection (`2 * 216 - 90.92 = 341.08 d^-1`). A linear trend fitted to the `7` independent sector frequencies yields **`chi^2 = 5.90` (`dof = 5`) at `90.92 d^-1` vs `chi^2 = 215.2` at `341.08 d^-1`** (and coherent S65-S66 fit improves weighted squared error by `558.9` vs `502.8`).
   - **Pixel-level PRF localization favors `TIC 263630223` over all `328` Gaia neighbors within `95"`:** Fitting interpolated MAST TESS Pixel Response Functions across signed `7x7` pixel sine/cosine maps in Sectors `65, 66, 93, 99` places the joint pulse center `0.94" W, 0.51" N` of the target (`0.37" W, 0.07" N` without field registration). Replacing `TIC 263630223` with the strongest neighbor (`Gaia DR3 5799134769442838656` at `8.55"`) worsens the 4-sector weighted fit score by **`+52.9`** (`+57.1` at fixed `90.92 d^-1`), with `260/260` joint recovery on off-line noise injections; all other `327` neighbors lose by `+327.6` or more.
   - **Apparent frequency decline & weaker 2026 signal:** The main mode was lower in 2026 (`S99-S102` joint fit `90.913905 +/- 0.000270 d^-1`) than in 2023 (`S65-S66` `90.922796 +/- 0.000424 d^-1`; `S99 - S65 = -0.009525 +/- 0.002178 d^-1`, linear slope `(-8.94 +/- 1.35) x 10^-6 d^-2`). S99-S102 also contain a weaker mode at **`90.742801 +/- 0.000767 d^-1`** (`52.8 ppm`), whose source localization remains unestablished (`+2.6` in S99, `-3.9` in S101).
2. **Confirmed heavy-element (`Nd III / Pr III / Nd II / Ba II`) absorption excess in public ESO VLT/UVES archive spectra (`111.2558.001`, PI S. Borisov):**
   - Independently re-measured from ESO Archive range-verified Phase-3 products `ADP.2023-09-25T11:38:29.400` (red, `131,593` samples, median `SNR = 77.8`) and `ADP.2023-09-25T11:38:29.410` (blue, `71,248` samples) at barycentric Fe velocity `+1.28 km/s` (`+20.50 km/s` topocentric, Fe stack width `22.0 km/s`).
   - All principal rare-earth window sums outrank **100/100** displaced velocity shifts (`+/-25` to `+/-221 km/s`) under both upper and lower continua and survive leave-one-window-out removal:
     - **Primary 15 REE windows:** `908.2 mA` upper / `788.9 mA` lower (vs `578.7 / 458.1 mA` max across 100 shifts; `0/100` beat rest).
     - **7 core `Nd III + Pr III` windows:** `608.0 mA` upper / `550.1 mA` lower (vs `374.8 / 321.6 mA` max shift; `0/100` beats; vs `128.1 mA` median of 19 program peers and `45.5-54.5 mA` in normal controls `HD 40136`/`HD 33256`).
     - **10 extra `Pr III` windows (Mashonkina et al. 2009 Table 2):** `674.5 mA` upper / `607.4 mA` lower (vs `382.3 / 314.3 mA` max shift; `0/100` beats; vs `117.7 mA` median of 19 peers).
     - **`Nd II` (5 windows):** `382.8 mA` upper / `351.9 mA` lower (`0/100` beats; vs `135.2 mA` peer median); **`Ba II` (3 windows):** `316.9 mA` upper / `298.9 mA` lower (`0/100` beats; comparable to `315.8 mA` peer median).
   - **No unresolved double-lined companion detected at UVES epoch:** Broad 17-interval cross-correlation yields max secondary peak ratio `0.094-0.115` (vs `0.685-0.733` for double-lined control `TYC 8936-577-1`), and the older GALAH spectrum correlates at `r = 0.984` with UVES with no secondary peak at GALAH DR4's flagged `-74 km/s` offset (though a faint `<= 20%` light-ratio companion at `-74 km/s` is not ruled out).

## Measured

- **Stellar parameters (catalog):** `Gaia DR4 G = 10.6717`, `BP-RP = 0.767`, `parallax = 2.52694 +/- 0.00638 mas` (`M_G = 2.685` raw), `RUWE = 0.965`, `phot_variable_flag = NON_VARIABLE`. Literature/catalog `T_eff` values span `5,853 K` (Gaia DR3 photometry), `6,335 K` (GALAH DR3), `6,447 K` (GALAH DR4, `flagSp = 24`), and `7,049 K` (Gaia DR4 RVS); treat `~6,400 K` as indicative. `27` Gaia DR4 single-star RVS epoch velocities over `1,814.6 d` span `-2.45` to `+6.19 km/s` (weighted linear slope `+0.09 +/- 0.21 km/s/yr`).
- **TESS 200-second `SAP_FLUX` independent fits (reconstructed Horizons barycentric times, `58,960` clean points):**
  - `S65` (`2023-05-04`, `10,205` pts): `90.923227 +/- 0.001222 d^-1`, `283.3 +/- 15.1 ppm`
  - `S66` (`2023-06-02`, `8,645` pts): `90.923883 +/- 0.001319 d^-1`, `263.7 +/- 19.2 ppm`
  - `S93` (`2025-06-03`, `9,431` pts): `90.916984 +/- 0.001727 d^-1`, `210.5 +/- 16.6 ppm`
  - `S99` (`2026-01-05`, `7,292` pts): `90.913702 +/- 0.001803 d^-1`, `128.3 +/- 17.1 ppm`
  - `S100` (`2026-02-02`, `8,049` pts): `90.916795 +/- 0.003322 d^-1`, `108.3 +/- 17.6 ppm`
  - `S101` (`2026-03-01`, `8,317` pts): `90.910505 +/- 0.002383 d^-1`, `164.2 +/- 15.4 ppm`
  - `S102` (`2026-03-27`, `7,021` pts): `90.916883 +/- 0.001872 d^-1`, `153.0 +/- 13.0 ppm`
  - *(Long-cadence `S12` 1800s and `S39` 600s are inconclusive/excluded from drift fits.)*
- **Key UVES red windows (upper / lower area in mA, offset in km/s from Fe):** `Nd III 5294.113`: `96.0 / 89.1` (`-1.19`), `Nd III 6145.068`: `92.9 / 88.0` (`-0.36`), `Nd III 5845.020`: `77.1 / 70.9` (`-0.17`), `Pr III 5284.693`: `103.0 / 95.9` (`-0.26`).

## Inferred

- **Status (`AMBIGUOUS_ROAP_VS_DSCT`):** `TYC 9263-765-1` is a confirmed rapid pulsator (`15.84 min`) with a chemically peculiar F-type spectrum showing strong rare-earth (`Nd III`, `Pr III`, `Nd II`) absorption — making it a strong **rapidly oscillating Ap/Fp (roAp) candidate**, while a **high-frequency delta Scuti pulsator** (or composite atmosphere) remains possible.
- **Explicit non-claims:** We do **NOT** claim magnetic confirmation, calibrated element abundances, single-star status, a surface rotation period, an orbital/binary clock cause for the 2023-2026 frequency shift, or priority on the ESO UVES spectrum.

## Confidence

- **Existence and target localization of the `15.84 min` TESS pulsation:** High (verified across all 7 200-second sectors from 2023 to 2026, Horizons timing reconstruction rejecting the `341.08 d^-1` reflection, and 4-sector signed-pixel PRF localization beating all 328 Gaia neighbors).
- **Heavy-element absorption excess in ESO VLT/UVES `111.2558.001`:** High at the wavelength-pattern level (`0/100` velocity shifts beat rest across primary 15, core 7 Nd+Pr, extra 10 Pr III, and 5 Nd II masks).
- **Physical pulsation class (`AMBIGUOUS_ROAP_VS_DSCT`), abundance scale, and literature priority:** Open — full spectral synthesis, spectropolarimetry, authorized NASA ADS full-text search, and PI S. Borisov confirmation are required.

## Left out

- Long-cadence TESS Sectors `12` (`1800 s`) and `39` (`600 s`) are excluded from the frequency-drift fit because they cannot resolve `90.92 d^-1` directly.
- Raw FITS light curves (`~3.3 MB`), `7x7` TESScut cubes (`~33 MB`), and ESO UVES FITS spectra are kept out of git; exact MAST/ESO product IDs and audited tables are provided under `findings/code/tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements/`.
- Two sibling ESO `111.2558.001` candidates (`TYC 9268-1267-1` and `UCAC4 243-181189`) were held after Codex audit (`HOLD_LOW_SNR_OR_BLENDS`) and are excluded here.

## Open questions

1. **Full radiative-transfer spectral synthesis:** Model normal, composite-binary, neutron-capture, and magnetic Ap/Fp atmospheres at matched `T_eff`, `log g`, and broadening, fitting Fe/H first and predicting held-out `Nd II/III` and `Pr II/III` lines (with hyperfine structure, blends, and NLTE).
2. **Spectropolarimetry & high-cadence photometry (`<= 20 s`):** Measure longitudinal magnetic field `B_z` (distinguishing magnetic roAp from non-magnetic delta Scuti), test the `90.743 d^-1` secondary mode source, and track future phase/frequency evolution.
3. **Priority & multi-epoch RV check:** Complete authorized NASA ADS full-text search, await PI S. Borisov's reply regarding ESO Program `111.2558.001`, and obtain repeat high-resolution RVs to test the older GALAH DR4 `flagSp = 24` companion flag.

## Reproduce

- Run `python3 findings/code/tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements/reproduce_summary.py` (Python standard library only) to verify the 7-sector weighted linear drift (`chi^2 = 5.9` vs `49.6` constant and `215.2` for the `341.08 d^-1` Nyquist reflection), 4-sector PRF neighbor advantages, and UVES rare-earth window sums.
- Public archive inputs: MAST HLSP QLP v01 (`TIC 263630223`, Sectors 65, 66, 93, 99-102), MAST TESScut (`ra=231.1886331, dec=-69.4529041`), JPL Horizons TESS (`-95`), and ESO Science Archive Phase-3 UVES `ADP.2023-09-25T11:38:29.400` & `ADP.2023-09-25T11:38:29.410` (Program `111.2558.001`, PI S. Borisov).

## Corrections

- `2026-12-14`: Initial SkyDex candidate submission integrating two independent Codex hostile audits (TESS 7-sector 200-s pulsation + ESO `111.2558.001` UVES heavy-element pattern), crediting PI S. Borisov and holding physical class (`AMBIGUOUS_ROAP_VS_DSCT`) and priority open pending synthesis, ADS full-text check, and PI response.
