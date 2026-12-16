"""Build the open-cluster member sample (Hunt & Reffert 2023), frozen cuts:
clusters: Type 'o', CST > 5, CMDCl50 > 0.5, distance dist50 < 1500 pc;
members: Prob > 0.7, inside the tidal radius, G < 15.5.
Usage: uv run --project ../pn-binaries python -I scripts/o01_sample.py
"""
from pathlib import Path
import pandas as pd
D = Path(__file__).resolve().parents[1] / "data/catalogs"

def read(fn):
    lines = [l.rstrip("\n") for l in open(fn, encoding="utf-8", errors="replace") if not l.startswith("#") and l.strip()]
    hdr = lines[0].split("\t")
    return pd.DataFrame([l.split("\t") for l in lines[3:]], columns=hdr).apply(lambda c: c.str.strip())

c = read(D / "hr23_clusters.tsv")
for k in ("CST", "N", "RA_ICRS", "DE_ICRS", "rt", "Plx", "dist50", "CMDCl50", "logAge50", "AV50"):
    c[k] = pd.to_numeric(c[k], errors="coerce")
good = c[(c.Type == "o") & (c.CST > 5) & (c.CMDCl50 > 0.5) & (c.dist50 < 1500)]
print("clusters:", len(c), "| pass cuts:", len(good))
m = read(D / "hr23_members_bright.tsv")
for k in ("Prob", "RA_ICRS", "DE_ICRS", "Gmag", "BPmag", "RPmag"):
    m[k] = pd.to_numeric(m[k], errors="coerce")
m["GaiaDR3"] = m["GaiaDR3"].astype("int64")
m = m[(m.inrt == "True") & m.Name.isin(set(good.Name))]
m = m.merge(good[["Name", "dist50", "logAge50", "AV50", "N"]], on="Name")
m.to_csv(D / "members_sample.csv", index=False)
print("members in sample:", len(m), "| clusters represented:", m.Name.nunique(), "| G<13:", int((m.Gmag < 13).sum()))
