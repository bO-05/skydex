"""Final candidate table: novelty status and consistency flags (the flags only remove stars from the claim).
Usage: uv run --project ../pn-binaries python -I scripts/h06_final.py
"""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
c = pd.read_csv(ROOT / "results/candidates_novelty.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
for k in ("barlow_table1", "barlow_table5", "known_hsd_name", "known_hsd_spclass", "simbad_id", "simbad_otype", "phot_variable_best_class"):
    c[k] = c[k].fillna("").astype(str)
z = pd.read_csv(ROOT / "results/ztf_atlas.csv", dtype={"source_id": "int64"}, keep_default_na=False)
c = c.merge(z[["source_id", "ztf_chen2020", "atlas_heinze2018"]], on="source_id", how="left")
c["atlas_class"] = c.atlas_heinze2018.fillna("").astype(str).str.split("|").str[-1]
def status(r):
    if r.ztf_chen2020: return "known: ZTF periodic catalogue (Chen et al. 2020)"
    if r.atlas_class not in ("", "dubious"): return "known: ATLAS variable with a class and period (Heinze et al. 2018)"
    if r.barlow_table5: return "known: period in Barlow et al. (2022)"
    if str(r.on_skydex) == "True": return "known: already on Skydex"
    if str(r.dr4_eb_freq) not in ("", "nan"): return "known: Gaia DR4 eclipsing-binary table gives a period"
    if r.simbad_otype == "PN": return "known: binary central star of a planetary nebula (D. Jones list)"
    if r.simbad_otype in ("V*", "SB*"): return "SIMBAD lists it as variable or spectroscopic binary (period status not checked)"
    return "new"
c["status"] = c.apply(status, axis=1)
amp_z = c[["amp_ztf_g", "amp_ztf_r"]].max(axis=1)
off = c[["phase_off_ztf_g", "phase_off_ztf_r"]].abs().min(axis=1)
c["amp_ratio_ztf_gaia"] = amp_z / c.amp_gaia
c["flag_amp"] = (c.amp_ratio_ztf_gaia < 1 / 3) | (c.amp_ratio_ztf_gaia > 3)
c["flag_phase"] = off > 0.15
c["flag_split"] = (c.half_dphi_gaia.abs() > 3 * c.half_dphi_err_gaia) & (c.half_dphi_gaia.abs() > 0.1)
c["flag_long"] = c.period_d > 10
c["consistent"] = ~(c.flag_amp | c.flag_phase | c.flag_split | c.flag_long)
c["claimed"] = (c.status == "new") & c.consistent
c["varindex_candidate_barlow2022"] = c.barlow_table1 != ""
c["spectroscopic_class"] = c.known_hsd_spclass
c["atlas_dubious_flag"] = c.atlas_class == "dubious"
c.to_csv(ROOT / "results/final_table.csv", index=False)
print(c.status.value_counts().to_string())
print("flags among 'new':", {k: int(c.loc[c.status == 'new', k].sum()) for k in ("flag_amp", "flag_phase", "flag_split", "flag_long")}, "| claimed:", int(c.claimed.sum()))
n = c[c.claimed]
print("claimed: spectroscopically known hot subdwarfs:", int((n.spectroscopic_class != "").sum()), "| Barlow varindex candidates:", int(n.varindex_candidate_barlow2022.sum()),
      "| types:", n.light_curve_type.str.slice(0, 22).value_counts().to_dict())
print("period quartiles (d):", n.period_d.quantile([0.1, 0.25, 0.5, 0.75, 0.9]).round(3).tolist(), "| G quartiles:", n.Gmag.quantile([0.1, 0.5, 0.9]).round(1).tolist(),
      "| median Gaia semi-amp:", round(float(n.amp_gaia.median()), 3), "| amp_r > amp_g:", int((n.amp_ztf_r > n.amp_ztf_g).sum()), "of", int((n.amp_ztf_r.notna() & n.amp_ztf_g.notna()).sum()))
pd.set_option("display.width", 250)
print(n.sort_values("amp_gaia", ascending=False)[["source_id", "Gmag", "BP-RP", "period_d", "amp_gaia", "amp_ztf_g", "amp_ztf_r", "r21_gaia", "spectroscopic_class", "phot_variable_best_class", "simbad_otype"]].round(4).head(14).to_string(index=False))
