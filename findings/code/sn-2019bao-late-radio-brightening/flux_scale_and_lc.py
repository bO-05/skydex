import json, math, statistics as st, sys
d = json.load(open(sys.argv[1]))
eps = [k for k in d if k != "note"]
ref = eps[0]
def match(s, lst, tol=8.0):
    for t in lst:
        if math.hypot(s[0]-t[0], s[1]-t[1]) <= tol: return t
    return None
# sources present in all epochs, exclude target (within 20")
common = []
for s in d[ref]["src"]:
    if math.hypot(s[0], s[1]) < 20: continue
    row = {}
    for e in eps:
        m = match(s, d[e]["src"])
        if m: row[e] = m[2]
    if len(row) == len(eps): common.append(row)
print("sources in all", len(eps), "epochs:", len(common))
for e in eps:
    ratios = [r[e] / st.median([r[x] for x in eps]) for r in common]
    print(f"{e}: median flux ratio to all-epoch median {st.median(ratios):.3f} (n={len(ratios)}, MAD {st.median([abs(x-st.median(ratios)) for x in ratios]):.3f})")
# light curve at SN 2019bao (value at position, mJy/beam, image noise only)
lc = [("2023-07-05",0.206,0.190),("2024-09-11",0.434,0.198),("2025-03-07",0.385,0.315),("2025-06-29",0.737,0.212),
      ("2025-09-22",1.088,0.233),("2025-11-18",0.773,0.210),("2026-01-20",0.606,0.254),("2026-04-02",1.266,0.255),
      ("2026-05-28",2.600,0.195),("2026-07-25",1.274,0.207),("2026-09-25",1.623,0.227)]
def wmean(rows):
    w = [1/s**2 for _,_,s in rows]; m = sum(v*wi for (_,v,_),wi in zip(rows,w))/sum(w); return m, 1/math.sqrt(sum(w))
base = wmean(lc[0:3]); late = wmean([lc[7], lc[9], lc[10]]); late4 = wmean(lc[7:11])
print(f"baseline 2023-07..2025-03: {base[0]:.3f} +- {base[1]:.3f}")
print(f"2026 Apr/Jul/Sep (excluding May): {late[0]:.3f} +- {late[1]:.3f}; rise {late[0]-base[0]:.3f} +- {math.hypot(late[1],base[1]):.3f} = {(late[0]-base[0])/math.hypot(late[1],base[1]):.2f} sigma")
print(f"2026 Apr-Sep incl. May: {late4[0]:.3f} +- {late4[1]:.3f}")
m = lc[8]; nb = wmean([lc[7], lc[9]])
print(f"May minus mean(Apr,Jul) = {m[1]-nb[0]:.3f} +- {math.hypot(m[2],nb[1]):.3f} = {(m[1]-nb[0])/math.hypot(m[2],nb[1]):.2f} sigma")
chi = sum(((v-late4[0])/s)**2 for _,v,s in lc[7:11]); print(f"constant fit to Apr-Sep 2026: chi2 {chi:.1f} / 3 dof")
