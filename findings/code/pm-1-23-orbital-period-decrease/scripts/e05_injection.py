"""Injection test: add a known quadratic timing drift to the time stamps of 10 systems, rerun the whole
timing pipeline, and compare recovered minus baseline quadratic coefficients with the injected value.

Usage: uv run python -I etv/scripts/e05_injection.py
"""
import subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]
NAMES = ["HFG 1", "Cr 1", "HaTr 7", "Hen 2-428", "K 1-2", "DS 1", "Abell 46", "ETHOS 1", "LTNF 1", "NGC 6326"]
s = pd.read_csv(ROOT / "etv/sample.csv", dtype={"source_id": "int64"})
sub = s[s.Name.isin(NAMES)]
sub.to_csv(ROOT / "etv/results/inj_sample.csv", index=False)
base = pd.read_csv(ROOT / "etv/results/oc_models.csv", dtype={"source_id": "int64"}).set_index("Name")
rows = []
for c_day in (2e-9, 6e-9, 2e-8, -6e-9):
    pre = str(ROOT / f"etv/results/inj_{c_day:+.0e}")
    subprocess.run([sys.executable, "-I", str(ROOT / "etv/scripts/e03_timing.py"), str(ROOT / "etv/results/inj_sample.csv"), pre, "10", f"inject:{c_day}"], check=True, capture_output=True)
    subprocess.run([sys.executable, "-I", str(ROOT / "etv/scripts/e04_models.py"), pre, pre + "_models.csv", "-"], check=True, capture_output=True)
    m = pd.read_csv(pre + "_models.csv", dtype={"source_id": "int64"}).set_index("Name")
    c_yr = c_day * 365.25**2
    for n in NAMES:
        if n in m.index and m.analysed[n] == True:  # noqa: E712
            rows.append(dict(Name=n, injected_cyc_yr2=c_yr, recovered_minus_base=m.quad_cyc_yr2[n] - base.quad_cyc_yr2[n], quad_err=m.quad_err[n],
                             detected=bool(m.detect_period_change[n]), sigma=m.quad_sigma[n]))
out = pd.DataFrame(rows)
out["ratio"] = out.recovered_minus_base / out.injected_cyc_yr2
out.to_csv(ROOT / "etv/results/injection.csv", index=False)
pd.set_option("display.width", 200)
print(out.round(6).to_string(index=False))
print(out.groupby("injected_cyc_yr2").agg(median_ratio=("ratio", "median"), detected=("detected", "sum"), n=("ratio", "size")))
