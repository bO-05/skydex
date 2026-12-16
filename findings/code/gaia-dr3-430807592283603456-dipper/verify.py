"""Stdlib-only check of the measured numbers. Run: python3 -I verify.py"""
import csv, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(here, "ztf_dr23_lightcurve.csv"), encoding="utf-8")))
for r in R: r["hmjd"] = float(r["hmjd"]); r["mag"] = float(r["mag"])
print("epochs (HMJD >= 58800, catflags 0):", len(R))
for b in "gr":
    for f in sorted({r["field"] for r in R if r["band"] == b}):
        m = sorted(r["mag"] for r in R if r["band"] == b and r["field"] == f)
        if len(m) < 20: continue
        med = st.median(m)
        print(f"{b} field {f}: n {len(m)} median {med:.2f} faintest {m[-1]:.2f} depth {m[-1]-med:.2f} frac >0.5 mag below median {sum(x > med + 0.5 for x in m)/len(m):.3f}")
g = [r for r in R if r["band"] == "g"]; rr = [r for r in R if r["band"] == "r"]
pairs = []
for a in g:
    best = min((x for x in rr if x["field"] == a["field"]), key=lambda x: abs(x["hmjd"] - a["hmjd"]), default=None)
    if best and abs(best["hmjd"] - a["hmjd"]) < 0.06: pairs.append((best["mag"], a["mag"] - best["mag"]))
xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]; mx, my = st.mean(xs), st.mean(ys)
slope = sum((x - mx) * (y - my) for x, y in pairs) / sum((x - mx) ** 2 for x in xs)
print(f"g-r vs r pairs {len(pairs)}, slope d(g-r)/dr = {slope:.3f} (interstellar dust ~0.4, grey ~0)")
# catalogue photometry used in the write-up (AllWISE, 2MASS), for the colour indices
J, H, K, W1, W2, W3, W4 = 12.929, 12.053, 11.442, 10.658, 10.347, 9.552, 6.871
print(f"K-W3 {K-W3:.2f}  K-W4 {K-W4:.2f}  W1-W2 {W1-W2:.2f}  W2-W3 {W2-W3:.2f}  W3-W4 {W3-W4:.2f}")
