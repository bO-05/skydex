#!/usr/bin/env python3
"""Recount all EB-catalogue purity panel headlines from attached ledgers.

Panels: Kostov+IJspeert, ASAS-SN, VSX, Gaia ECL + leakage, Prsa
calibration, OGLE, Chen (Gaia neighbour blend-risk, NOT PSF
localisation; do not compare its 0.500 like-for-like), Kepler.
Consolidated from per-panel reproduce scripts 2026-12-14 to stay
under the 100-file PR cap; panel code unchanged.
"""

# ===== reproduce.py =====
import csv, pathlib, collections, statistics
H = pathlib.Path(__file__).parent
def rows(name): return list(csv.DictReader(open(H / name)))
k, i = rows("kostov_ledger_350.csv"), rows("ijspeert_ledger_330.csv")
kp, ks, ip = rows("kostov_psf_173.csv"), rows("kostov_psf_shift_173.csv"), rows("ijspeert_psf_72.csv")
ct = rows("combined_table_19.csv")
assert len(k) == 350 and len(i) == 330 and len(kp) == len(ks) == 173 and len(ip) == 72
print("Kostov credible", collections.Counter((r["group"], r["credible"]) for r in k))
print("IJspeert credible", collections.Counter((r["group"], r["credible"]) for r in i))
print("Kostov PSF", collections.Counter((r["group"], r["psf_verdict"]) for r in kp))
print("Kostov PSF shift control", collections.Counter((r["group"], r["psf_verdict"]) for r in ks))
print("IJspeert PSF", collections.Counter((r["group"], r["psf_verdict"]) for r in ip))
for cat in ["Kostov-unvetted", "IJspeert"]:
    rr = [r for r in ct if r["catalogue"] == cat]
    pop = sum(float(r["population"]) for r in rr)
    wp = sum(float(r["population"]) * float(r["purity_credible"]) for r in rr) / pop
    wl = sum(float(r["population"]) * float(r["localised_purity_raw"]) for r in rr) / pop
    print(cat, "population", int(pop), "weighted signal purity", round(wp, 4),
          "weighted localised purity raw", round(wl, 4))
for name, rr, g in [("Kostov unvetted", kp, "unvetted"), ("Kostov validated", kp, "validated"),
                    ("IJspeert", ip, "ijspeert"), ("Prsa control", ip, "prsa-control")]:
    vals = [float(r["offset_px"]) for r in rr if r["group"] == g and r["offset_px"]]
    print(name, "median offset px", round(statistics.median(vals), 3), "n", len(vals))
print("OK")

# ===== asassn_reproduce.py =====
import csv, pathlib, collections, statistics, json
H = pathlib.Path(__file__).parent
def rows(n): return list(csv.DictReader(open(H / n)))
led, tab = rows("asassn_ledger_390.csv"), rows("asassn_table.csv")
psf, sh = rows("asassn_psf_274.csv"), rows("asassn_psf_shift_274.csv")
assert len(led) == 390 and len(psf) == len(sh) == 274
meas = [r for r in led if r["group"] == "asassn" and r["status"] == "ok"]
cred = [r for r in meas if r["credible_amended"] == "True"]
print("ASAS-SN measurable", len(meas), "amended credible", len(cred))
print("ASAS-SN PSF", collections.Counter(r["psf_verdict"] for r in psf if r["group"] == "asassn"))
print("Prsa control PSF", collections.Counter(r["psf_verdict"] for r in psf if r["group"] != "asassn"))
print("Phase-shift clean", sum(r["psf_verdict"] == "PSF-CLEAN" for r in sh), "/", len(sh))
pop = json.load(open(H / "asassn_population.json"))["population_by_stratum"]
tot = sum(pop.values())
sig = sum(pop[r["stratum"]] * float(r["purity"]) for r in tab if r["stratum"] in pop) / tot
loc = sum(pop[r["stratum"]] * float(r["localised_est"]) for r in tab if r["stratum"] in pop) / tot
print("eligible population", tot, "weighted signal purity", round(sig, 4),
      "weighted localised purity", round(loc, 4))
vals = [float(r["offset_px"]) for r in psf if r["group"] == "asassn" and r["offset_px"]]
print("ASAS-SN median PSF offset px", round(statistics.median(vals), 3), "n", len(vals))
assert abs(sig - 0.8655) < 0.001 and abs(loc - 0.8294) < 0.001
print("OK")

# ===== vsx_reproduce.py =====
import csv, pathlib, collections, json
H = pathlib.Path(__file__).parent
def rows(n): return list(csv.DictReader(open(H / n)))
led, tab = rows("vsx_ledger_440.csv"), rows("vsx_table.csv")
psf = rows("vsx_psf_150.csv")
assert len(led) == 440 and len(psf) == 150
eb = [r for r in led if r["group"] == "vsx-eb"]
meas = [r for r in eb if r["morph_status"] == "ok"]
cred = [r for r in meas if r["morph_credible"] == "True"]
print("VSX sampled", len(eb), "morphology measurable", len(meas), "credible", len(cred))
for g in ("rot-control", "prsa-control"):
    d = [r for r in led if r["group"] == g and r["morph_status"] == "ok"]
    print(g, "measurable", len(d), "credible",
          sum(r["morph_credible"] == "True" for r in d))
print("VSX PSF", collections.Counter(r["psf_verdict"] for r in psf if r["group"] == "vsx-eb"))
print("PSF shift", collections.Counter(r["psf_verdict"] for r in psf if r["group"].endswith("-shift")))
pop = {k: v["population"] for k, v in json.load(open(H / "vsx_population.json")).items()
       if isinstance(v, dict)}
tot = sum(pop.values())
sig = sum(pop[r["stratum"]] * float(r["morph_purity"]) for r in tab if r["stratum"] in pop) / tot
loc = sum(pop[r["stratum"]] * float(r["localised_morph"]) for r in tab if r["stratum"] in pop) / tot
print("auditable population", tot, "weighted signal purity", round(sig, 4),
      "weighted localised purity", round(loc, 4))
assert abs(sig - 0.9065) < 0.001 and abs(loc - 0.5338) < 0.001
print("OK")

# ===== gaia_reproduce.py =====
import csv, pathlib, collections, json
H=pathlib.Path(__file__).parent
def rows(n): return list(csv.DictReader(open(H/n)))
led=rows("gaia_ledger_380.csv"); leak=rows("gaia_leakage_ledger_100.csv")
assert len(led)==380 and len(leak)==100
for name,rr in [("Gaia ECL",led),("Leakage",leak)]:
    print(name, collections.Counter((r.get("stratum"),r.get("credible")) for r in rr))
pop=json.load(open(H/"gaia_population.json")); tab={r["stratum"]:r for r in rows("gaia_table.csv")}
tot=sum(v["auditable_pop"] for v in pop.values())
wp=sum(pop[k]["auditable_pop"]*float(tab[k]["purity"]) for k in pop)/tot
wl=sum(pop[k]["auditable_pop"]*float(tab[k]["localised_est"]) for k in pop)/tot
print("Gaia auditable pop",round(tot),"weighted signal",round(wp,4),"localised",round(wl,4))
print("Leakage table",rows("gaia_leakage_table.csv"))
print("OK")

# ===== prsa_reproduce.py =====
import csv, pathlib, collections, statistics
H = pathlib.Path(__file__).parent
def rows(n): return list(csv.DictReader(open(H / n)))
led = rows("prsa_ledger_197.csv")
tab = rows("prsa_table.csv")
psf = rows("prsa_psf_94.csv")
shift = rows("prsa_psf_shift_94.csv")
assert len(led) == 197 and len(tab) == 8 and len(psf) == len(shift) == 94
meas = [r for r in led if r["status"] == "ok"]
cred = [r for r in led if r["credible"] == "True"]
print("Prsa sampled", len(led), "measurable", len(meas), "credible", len(cred))
print("Period recovered measurable", sum(r["period_match"] == "True" for r in meas), "/", len(meas))
print("Credible by Morph", collections.Counter((r["morph_bin"], r["credible"]) for r in led))
print("PSF", collections.Counter(r["psf_verdict"] for r in psf),
      "median offset px", round(statistics.median(float(r["offset_px"]) for r in psf), 3))
print("PSF shift control", collections.Counter(r["psf_verdict"] for r in shift))
pop = sum(float(r["population"]) for r in tab)
wp = sum(float(r["population"]) * float(r["purity"]) for r in tab) / pop
wl = sum(float(r["population"]) * float(r["localised_purity"]) for r in tab) / pop
print("Prsa population", int(pop), "weighted credible", round(wp, 4), "weighted localised", round(wl, 4))
ceiling = 40 / 94
print("PSF-clean ceiling", round(ceiling, 4))
print("Control-corrected localised: Kostov raw 0.0188 ->", round(0.0188 / ceiling, 4),
      "; IJspeert raw 0.1756 ->", round(0.1756 / ceiling, 4))
print("OK")

# ===== ogle_reproduce.py =====
import csv, pathlib, collections, statistics
H = pathlib.Path(__file__).parent
def rows(n): return list(csv.DictReader(open(H / n)))
led = rows("ogle_ledger_330.csv")
tab = rows("ogle_table.csv")
psf = rows("ogle_psf_179.csv")
shift = rows("ogle_psf_shift_179.csv")
inj = rows("ogle_injection.csv")
assert len(led) == 330 and len(psf) == len(shift) == 179
og = [r for r in led if r["group"] == "ogle"]
ct = [r for r in led if r["group"] != "ogle"]
meas = [r for r in og if r["status"] == "ok"]
print("OGLE sampled", len(og), "measurable", len(meas),
      "period-anchored credible", sum(r["credible_amended"] == "True" for r in meas),
      "blind credible", sum(r["credible"] == "True" for r in meas))
print("Blind credible period-matched",
      sum(r["credible"] == "True" and r["pmatch"] == "True" for r in meas),
      "of", sum(r["credible"] == "True" for r in meas),
      "; contact blind period-matched",
      sum(r["credible"] == "True" and r["type"] == "C" and r["pmatch"] == "True" for r in meas),
      "of", sum(r["credible"] == "True" and r["type"] == "C" for r in meas))
print("Prsa control credible", sum(r["credible_amended"] == "True" for r in ct), "/", len(ct))
for g in ("ogle", "prsa-control"):
    s = [r for r in psf if r["group"] == g]
    print("PSF", g, collections.Counter(r["psf_verdict"] for r in s),
          "median offset px",
          round(statistics.median(float(r["offset_px"]) for r in s if r["offset_px"]), 3))
    sh = [r for r in shift if r["group"] == g]
    print("PSF shift", g, collections.Counter(r["psf_verdict"] for r in sh))
aud = [r for r in tab if r["population"]]
pop = sum(float(r["population"]) for r in aud)
wp = sum(float(r["population"]) * float(r["purity"]) for r in aud) / pop
wl = sum(float(r["population"]) * float(r["localised_est"]) for r in aud) / pop
print("Auditable population", int(pop), "weighted signal purity", round(wp, 4),
      "weighted localised", round(wl, 4))
br = [r for r in aud if r["stratum"].endswith("|<14")]
bp = sum(float(r["population"]) for r in br)
print("Bright Imag<14 population", int(bp),
      "signal", round(sum(float(r["population"]) * float(r["purity"]) for r in br) / bp, 4),
      "localised", round(sum(float(r["population"]) * float(r["localised_est"]) for r in br) / bp, 4))
for d in sorted({r["inj_depth"] for r in inj}, key=float):
    s = [r for r in inj if r["inj_depth"] == d]
    print("Injection depth", d, "period recovered",
          sum(r["recovered"] == "True" for r in s), "/", len(s))
print("OK")

# ===== chen_reproduce.py =====
import csv, pathlib, statistics
H = pathlib.Path(__file__).parent
def rows(n): return list(csv.DictReader(open(H / n)))
led = rows("chen_ledger_180.csv")
tab = rows("chen_table.csv")
assert len(led) == 180
sample = [r for r in led if r["role"] == "sample"]
ctrl = [r for r in led if r["role"] != "sample"]
def meas(r): return not r["unmeas_merged"]
def cred(r): return r["credible_merged"] == "True"
def local(r):
    try: sep = float(r["gaia_nearest_sep"])
    except ValueError: sep = 99.0
    return cred(r) and r["capable_neigh_5as"] != "True" and sep <= 2
m = [r for r in sample if meas(r)]
print("Chen sampled", len(sample), "measurable", len(m),
      "credible", sum(cred(r) for r in m),
      "blend-risk-clean", sum(local(r) for r in m))
for t in ("EA", "EW"):
    s = [r for r in m if r["Type"] == t]
    print(t, "credible", sum(cred(r) for r in s), "/", len(s),
          "blend-risk-clean", sum(local(r) for r in s))
print("SR control credible", sum(cred(r) for r in ctrl), "/", len(ctrl),
      "; frozen-literal sample credible",
      sum(r["credible_frozen"] == "True" for r in sample if not r["unmeas_frozen"]),
      "/", sum(1 for r in sample if not r["unmeas_frozen"]))
print("Capable neighbour", sum(r["capable_neigh_5as"] == "True" for r in sample),
      "; VSX", sum(r["vsx_match"] == "True" for r in sample),
      "ASAS-SN", sum(r["asassn_match"] == "True" for r in sample),
      "Gaia DR3 EB", sum(r["gaia_eb_match"] == "True" for r in sample),
      "; shuffle VSX/ASAS-SN/Gaia",
      sum(r["shuffle_vsx_match"] == "True" for r in sample),
      sum(r["shuffle_asassn_match"] == "True" for r in sample),
      sum(r["shuffle_gaia_eb_match"] == "True" for r in sample))
fails = [r for r in m if not cred(r)]
print("Failures", len(fails),
      "depth under 0.08 mag", sum(float(r["depth_merged"]) < 0.08 for r in fails),
      "median failure depth", round(statistics.median(float(r["depth_merged"]) for r in fails), 3),
      "median credible depth",
      round(statistics.median(float(r["depth_merged"]) for r in sample if cred(r)), 3))
pop = sum(float(r["population"]) for r in tab)
for key, label in (("purity", "signal"), ("localised_purity", "blend-risk-clean"),
                   ("frozen_purity", "frozen-literal signal")):
    print("Population-weighted", label,
          round(sum(float(r["population"]) * float(r[key]) for r in tab) / pop, 4))
print("Sampling frame population", int(pop), "of 419,650 catalogue rows")
print("OK")

# ===== kepler panel =====
led, tab = rows("kepler_ledger_189.csv"), rows("kepler_table.csv")
assert len(led) == 189 and len(tab) == 8
meas = [r for r in led if r["status"] == "ok"]
cred = [r for r in meas if r["credible"] == "True"]
print("Kepler sampled", len(led), "measurable", len(meas), "credible", len(cred))
print("Period recovered measurable",
      sum(r["period_recovered"] == "True" for r in meas), "/", len(meas))
for m in ("<0.3", "0.3-0.6", "0.6-0.8", ">0.8"):
    s = [r for r in led if r["stratum"].startswith(m)]
    print("morph", m, "credible", sum(r["credible"] == "True" for r in s), "/", len(s),
          "period recovered", sum(r["period_recovered"] == "True" for r in s))
loc = [r for r in cred if r["offset_target_px"] not in ("", "nan")]
clean = [r for r in loc if float(r["offset_target_px"]) < 0.5 and float(r["diff_snr"]) >= 5]
print("TPF localisation clean", len(clean), "/", len(loc),
      "median offset px", round(statistics.median(float(r["offset_target_px"]) for r in loc), 3))
print("Phase-shift clean",
      sum(1 for r in loc if r["shift_offset_target_px"]
          and float(r["shift_offset_target_px"]) < 0.5 and float(r["shift_snr"]) >= 5),
      "/", len(loc))
pop = sum(int(r["pop_n"]) for r in tab)
sig = sum(int(r["pop_n"]) * float(r["purity"]) for r in tab) / pop
locp = sum(int(r["pop_n"]) * (float(r["localised"]) if r["localised"] else 0) for r in tab) / pop
print("Kepler auditable population", pop, "weighted signal purity", round(sig, 4),
      "weighted localised purity", round(locp, 4))
assert abs(sig - 0.4106) < 0.001 and abs(locp - 0.3836) < 0.001
print("OK")
