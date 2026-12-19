"""Sort the TESS-confirmed stars with no VSX period into: published period, reported variable without a tabulated
period, and no earlier report found. Sources: results/a3_candidates.csv (SIMBAD, Gaia DR3/DR4 tables),
results/a3_vizier_lit.csv (28 VizieR catalogues), results/a3_zenodo_openalex.csv, and Skydex/Zenodo entries found by
searching the Skydex repository for each Gaia id on 2026-12-17.
Usage: uv run --project ../pn-binaries python -I scripts/h18_classify.py
"""
import re
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
u = pd.read_csv(ROOT / "results/a3_vet.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
v = pd.read_csv(ROOT / "results/a3_vizier_lit.csv", dtype={"source_id": "int64"}, keep_default_na=False).set_index("source_id").vizier
z = pd.read_csv(ROOT / "results/a3_zenodo_openalex.csv", dtype={"source_id": "int64"}, keep_default_na=False).set_index("source_id")
MANUAL = {  # found by Gaia id in the Skydex repository (origin/main, 2026-12-17) or on Zenodo
    4786550561005182080: ("Skydex gaia-short-period-followup-targets", 65.38464 / 1440),
    5842699035034520320: ("Skydex southern-sdb-subluminous-short-period-binaries (@SinatrasC)", 6.41597 / 24),
    6404530097924835968: ("Skydex bps-cs-22956-0094-clock; Fetherolf+ 2023", 0.388434),
    5858922535341463808: ("Zenodo 10.5281/zenodo.24984299 (Flanagan 2026), 2.17 h orbit", 2.17 / 24),
    5353877945092382336: ("planetary-nebula central star, Skydex gaia-dr4-ztf-pn-binary-central-stars tables", np.nan),
    5911656865276078080: ("PN HaTr 7, known binary central star (0.3221 d)", 0.3221),
}
# table -> (label, period column, unit in days)
PER = {"J/MNRAS/499/5508/table1": ("Sahoo+ 2020", "Period", 1), "J/MNRAS/499/5508/table3": ("Sahoo+ 2020", "Period", 1), "J/MNRAS/499/5508/table4": ("Sahoo+ 2020", "Period", 1),
       "J/MNRAS/499/5508/table5": ("Sahoo+ 2020", "Period", 1), "J/MNRAS/499/5508/table6": ("Sahoo+ 2020", "Period", 1), "J/MNRAS/499/5508/tablea1": ("Sahoo+ 2020", "Period", 1),
       "J/MNRAS/499/5508/tablea2": ("Sahoo+ 2020", "Period", 1), "J/MNRAS/499/5508/tablea3": ("Sahoo+ 2020", "Period", 1),
       "J/MNRAS/519/2486/table1": ("Sahoo+ 2023", "Per", 1), "J/MNRAS/519/2486/table6": ("Sahoo+ 2023", "Per", 1), "J/MNRAS/519/2486/table8": ("Sahoo+ 2023", "Per", 1),
       "J/MNRAS/519/2486/table13": ("Sahoo+ 2023", "Per", 1), "J/MNRAS/519/2486/table14": ("Sahoo+ 2023", "Per", 1),
       "J/A+A/693/A268/tablea4": ("Ranaivomanana+ 2025", "PerG", 1 / 24), "J/A+A/693/A268/tablea5": ("Ranaivomanana+ 2025", "PerG", 1 / 24),
       "J/A+A/693/A268/tablea6": ("Ranaivomanana+ 2025", "PerG", 1 / 24), "J/A+A/693/A268/tablea7": ("Ranaivomanana+ 2025", "PerG", 1 / 24),
       "J/MNRAS/522/29/table2": ("Green+ 2023", "Porb", 1), "J/ApJS/276/57/table5": ("Gao+ 2025", "Per", 1), "J/AJ/168/83/table1": ("Olmschenk+ 2024", "Per", 1),
       "J/ApJS/268/4/table1": ("Fetherolf+ 2023", "Pvar", 1), "J/AJ/156/241/table4": ("ATLAS, Heinze+ 2018", "ls-Pday", 1), "B/vsx/vsx": ("VSX (current)", "Period", 1),
       "II/366/catv2021": ("ASAS-SN", "Per", 1), "J/MNRAS/519/5271": ("ASAS-SN g", "Per", 1), "J/A+A/674/A22/catalog": ("Gavras+ 2023 compilation", "pPer", 1),
       "J/ApJS/279/50/table2": ("Kostov+ 2025 TESS eclipsing binaries", "Per", 1), "J/MNRAS/469/3688": ("CSS", "Per", 1), "J/ApJS/237/28": ("WISE, Chen+ 2018", "Per", 1),
       "J/MNRAS/503/3975": ("WISE, Petrosky+ 2021", "Per", 1), "J/A+A/652/A120/eb-cat": ("IJspeert+ 2021", "Per", 1), "J/A+A/691/A242/obaf-eb1": ("IJspeert+ 2024", "Per", 1)}
VAR = {"J/MNRAS/499/5508/table2": "Sahoo+ 2020 pulsator candidate", "J/MNRAS/499/5508/table7": "Sahoo+ 2020 TESS variable", "J/MNRAS/499/5508/tablea4": "Sahoo+ 2020 pulsator",
       "J/MNRAS/519/2486/table4": "Sahoo+ 2023 pulsator candidate", "J/MNRAS/519/2486/table11": "Sahoo+ 2023 TESS variable", "J/MNRAS/519/2486/table15": "Sahoo+ 2023 pulsator",
       "J/MNRAS/519/2486/table16": "Sahoo+ 2023 variable", "J/A+A/704/A317/tequila": "TEQUILA TESS variable (Ogunwale+ 2025)", "J/A+A/693/A268/tablea9": "Ranaivomanana+ 2025 candidate CV",
       "B/gcvs": "GCVS/NSV", "J/ApJ/928/20": "Barlow+ 2022"}
FLAG = {"J/A+A/648/A44/tabled1": "Gaia DR2 large-amplitude variable (Mowlavi+ 2021)"}
OA_VAR = ("New Hot Subdwarf Variables from Gaia eDR3", "SEARCHING FOR SHORT-PERIOD WHITE DWARF", "Hot subdwarfs in close binaries observed from space", "A search for variable subdwarf B stars")
TARGET_LISTS = ("J/A+A/650/A205", "J/A+A/652/A120/oba-cat", "J/A+A/691/A242/tessobaf", "J/A+A/691/A223", "J/A+A/707/A6", "J/A+A/686/A25")  # input or spectroscopic lists, no variability claim
unhandled = set()
rows = []
for r in u.itertuples():
    per, var, flag = [], [], []
    if r.source_id in MANUAL:
        per.append((MANUAL[r.source_id][0], MANUAL[r.source_id][1]))
    for c, lab in (("dr4_eb", "Gaia DR4 eclipsing-binary table"), ("dr3_eb", "Gaia DR3 eclipsing-binary table")):
        x = getattr(r, c)
        if pd.notna(x):
            per.append((lab, 1 / float(x)))
    for h in v.get(r.source_id, "").split(" || "):
        if not h or h == "?":
            continue
        t, body = h.split(": ", 1); kv = dict(p.split("=", 1) for p in body.split("; ") if "=" in p)
        key = t if t in PER else next((k for k in PER if t.startswith(k)), None)
        if key:
            lab, col, unit = PER[key]
            try:
                p = float(kv.get(col, "nan")) * unit
            except ValueError:
                p = np.nan
            if p > 0:
                per.append((lab, p)); continue
            if lab.startswith(("VSX", "ASAS-SN", "Kostov", "IJspeert", "CSS", "WISE")):
                var.append(lab + ", no period read"); continue
            if lab.startswith("Gavras"):
                if kv.get("pCat", "") and not kv.get("pCat", "").startswith(("COMP_VAR_VSX", "GAIA_WD")):
                    flag.append("in " + kv["pCat"])
                continue
        fk = None
        vk = t if t in VAR else next((k for k in VAR if t.startswith(k)), None)
        if vk:
            var.append(VAR[vk])
        fk = next((k for k in FLAG if t.startswith(k)), None)
        if fk:
            flag.append(FLAG[fk])
        if not key and not vk and not fk and not t.startswith(TARGET_LISTS):
            unhandled.add(t)
    oa = " ".join(str(z.at[r.source_id, c]) for c in ("openalex_id", "openalex_name")) if r.source_id in z.index else ""
    for s in OA_VAR:
        if s.lower() in oa.lower():
            var.append("named in: " + s)
    if r.simbad_otype in ("V*", "EB*"):
        var.append("SIMBAD type " + r.simbad_otype)
    if isinstance(r.vsx_type, str) and r.vsx_type:
        var.append("VSX type " + r.vsx_type + ", no period")
    if isinstance(r.dr4_class, str) and r.dr4_class:
        flag.append("Gaia DR4 class " + r.dr4_class)
    lit = [p for _, p in per if p == p and p > 0]
    ratio = min((x / r.P_gaia for x in lit), key=lambda q: min(abs(q / k - 1) for k in (1, 2, 0.5)), default=np.nan)
    rows.append(dict(source_id=r.source_id, verdict="published period" if per else "reported variable, no period" if var else "no published period found",
                     lit_period=" | ".join(f"{a}: {p:.5f} d" if p == p else a for a, p in dict(per).items()), lit_ratio=ratio,
                     lit_variable=" | ".join(dict.fromkeys(var)), lit_flag=" | ".join(dict.fromkeys(flag))))
o = u.merge(pd.DataFrame(rows), on="source_id")
o.to_csv(ROOT / "results/a3_final.csv", index=False)
print(o.verdict.value_counts().to_string()); print("tables with hits not used:", sorted(unhandled))
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 150)
k = o[o.verdict == "published period"]
print(k[["source_id", "P_gaia", "lit_ratio", "lit_period"]].round(4).to_string(index=False))
n = o[o.verdict == "no published period found"]
print("no published period found:", len(n), "| with a Gaia DR4 class or Mowlavi flag:", int((n.lit_flag != "").sum()), "| by status:", n.status.value_counts().to_dict())
print("reported variable:", o[o.verdict == "reported variable, no period"].lit_variable.value_counts().head(12).to_string())
