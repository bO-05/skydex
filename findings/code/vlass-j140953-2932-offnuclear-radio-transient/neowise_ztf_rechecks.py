"""Re-checks for VLASS J140953+2932 (standard library only):
  (a) NEOWISE target season means and 3-sigma nuLnu limits, with and without the exposures whose
      magnitude has no error (profile-fit upper limits in the NEOWISE source table; low S/N). Reports the censored rows.
  (b) Account for the rounded ZTF season table. The original clipping rule is unknown.
Usage: python3 -I -B neowise_ztf_rechecks.py [neowise_target_exposures.csv] [ztf_companion_qso_seasons.txt] [ztf_companion_qso_lc.csv]"""
import csv, math, sys, statistics as st
from pathlib import Path

NEO = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("neowise_target_exposures.csv")
ZTFS = sys.argv[2] if len(sys.argv) > 2 else Path(__file__).with_name("ztf_companion_qso_seasons.txt")
ZTFLC = sys.argv[3] if len(sys.argv) > 3 else "ztf_companion_qso_lc.csv"
F0 = {"w1": 309.54, "w2": 171.787}; NU = {"w1": 2.998e14 / 3.368, "w2": 2.998e14 / 4.618}; DL = 333 * 3.0857e24

def good(r):
    return (int(r["qual_frame"]) > 0 and float(r["qi_fact"]) >= 0.9 and float(r["saa_sep"]) > 5 and r["moon_masked"].strip() == "00"
            and r["cc_flags"].strip() == "0000" and int(r["nb"]) == 1 and int(r["na"]) == 0)

rows = list(csv.DictReader(open(NEO)))
g = sorted([r for r in rows if good(r) and r["w1mpro"].strip()], key=lambda r: float(r["mjd"]))
print(f"(a) NEOWISE: {len(rows)} rows, {len(g)} after cuts")
for b in ("w1", "w2"):
    cens = [r for r in g if r[b + "mpro"].strip() and not r[b + "sigmpro"].strip()]
    print(f"    {b.upper()} rows after cuts with a magnitude but no error: {len(cens)} "
          + "; ".join(f"MJD {float(r['mjd']):.2f} mag {r[b + 'mpro']} snr {r[b + 'snr']}" for r in cens))
seasons, cur = [], [g[0]]
for a, c in zip(g, g[1:]):
    if float(c["mjd"]) - float(a["mjd"]) > 100:
        seasons.append(cur); cur = []
    cur.append(c)
seasons.append(cur)
print(f"    seasons: {len(seasons)}")

def season_stats(s, b, drop_censored):
    m = [float(r[b + "mpro"]) for r in s if r[b + "mpro"].strip() and (r[b + "sigmpro"].strip() or not drop_censored)]
    f = [10 ** (-0.4 * x) for x in m]
    mu = st.mean(f); e = st.stdev(f) / math.sqrt(len(f)) if len(f) > 1 else float("nan")
    return st.mean(float(r["mjd"]) for r in s), -2.5 * math.log10(mu), 1.0857 * e / mu

for drop in (False, True):
    print(f"    --- {'censored rows DROPPED' if drop else 'all rows (original analysis)'}")
    for b in ("w1", "w2"):
        S = [season_stats(s, b, drop) for s in seasons]
        pre = [x for x in S if x[0] < 58027]
        w = [1 / x[2] ** 2 for x in pre]; base = sum(wi * x[1] for wi, x in zip(w, pre)) / sum(w); eb = 1 / math.sqrt(sum(w))
        fb = F0[b] * 10 ** (-0.4 * base); lims = []
        for mjd, mag, e in S:
            if mjd < 58027:
                continue
            f = F0[b] * 10 ** (-0.4 * mag); df = f - fb; ef = math.hypot(f * e / 1.0857, fb * eb / 1.0857)
            lims.append((max(df, 0) + 3 * ef) * 1e-23 * 4 * math.pi * DL ** 2 * NU[b])
        print(f"    {b.upper()}: baseline {base:.3f} +- {eb:.3f}; {len(lims)} post-2017-10 seasons; 3-sigma nuLnu limit median {st.median(lims):.3e}, max {max(lims):.3e} erg/s")

print("(b) ZTF companion light curve")
if len(sys.argv) <= 3 and not Path(ZTFLC).exists():
    print("    SKIP: ztf_companion_qso_lc.csv is not bundled. See Reproduce for the IRSA query.")
    ok = None
else:
    lc = list(csv.DictReader(open(ZTFLC)))
    ok = [r for r in lc if r["catflags"].strip() == "0"]
    print(f"    rows {len(lc)}; catflags == 0: {len(ok)} (zg {sum(r['filtercode'] == 'zg' for r in ok)}, zr {sum(r['filtercode'] == 'zr' for r in ok)}); "
          f"rows without magerr among them: {sum(1 for r in ok if not r['magerr'].strip())}")
seas = {"zg": [], "zr": []}
for line in open(ZTFS):
    p = line.split()
    if p and p[0] in seas and p[1] != "chi2":
        seas[p[0]].append((float(p[1]), int(p[2]), float(p[3]), float(p[4])))
if ok is not None:
    print("    omitted field 1673:", sum(r["field"] == "1673" for r in ok))
total = 0
for band, seasons in seas.items():
    used = sum(row[1] for row in seasons)
    if ok is None:
        print(f"    {band}: in rounded season table {used}")
    else:
        field = [r for r in ok if r["field"] == "628" and r["filtercode"] == band]
        print(f"    {band}: field 628 {len(field)}, in rounded season table {used}, additional omissions {len(field)-used}")
    missing = [(year, n) for year, n, mag, err in seasons if not math.isfinite(err)]
    print("    seasons without an error (year, count):", missing)
    total += used - sum(n for year, n in missing)
print("    measurements in seasons with errors:", total)
print("    Binning and clipping incompletely documented. Changes in blended light may depend on seeing.")
