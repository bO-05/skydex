#!/usr/bin/env python3
"""
Step 2: Deep El-Badry physics & multi-archive check for Gaia DR4 312367065858785024:
  - SIMBAD + ZTF retry + LS DR10 optical/residual cutouts + g-vs-z FITS centroid
  - Hierarchical triple-star & photocenter-dilution exclusion calculation
  - 2027-2029 radial velocity ephemeris (next periastron & max/min RV dates)
"""
import csv, io, json, math, os, statistics, urllib.parse, urllib.request
import numpy as np

ART = "."
OUT_DIR = "."

SID = "312367065858785024"
RA, DEC = 12.317617152950927, 30.383847364206513
PLX, E_PLX = 0.595044, 0.047729
P_D, E_P = 1172.7474, 10.8836
ECC, E_ECC = 0.43121, 0.06312
INC_DEG, E_INC = 121.4704, 2.6611
OMEGA_DEG = 80.3137   # arg_periastron
T0_GAIA = 270.8661    # days since Gaia DR4 ref_epoch JD 2457936.875 (J2017.5 -> TCB)
A0_MAS, E_A0 = 1.36964, 0.07266
M1, M2, M2_LO, M2_HI = 0.8628, 1.8548, 1.6041, 2.1626
G_MAG, BP_RP, M_G = 16.128, 0.882, 5.001

# 1. LS DR10 optical + residual cutouts + g-vs-z FITS centroid
for name, layer in [("ns312_lsdr10.jpg", "ls-dr10"), ("ns312_lsdr10_resid.jpg", "ls-dr10-resid")]:
    u = f"https://www.legacysurvey.org/viewer/jpeg-cutout?ra={RA:.6f}&dec={DEC:.6f}&size=180&layer={layer}&pixscale=0.262"
    raw = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"sky-search/0.1"}), timeout=30).read()
    open(os.path.join(ART, name), "wb").write(raw)
    print(f"[Cutout] saved {name} ({len(raw)} bytes)")

u_fits = f"https://www.legacysurvey.org/viewer/fits-cutout?ra={RA:.6f}&dec={DEC:.6f}&size=64&layer=ls-dr10&pixscale=0.262&bands=griz"
fraw = urllib.request.urlopen(urllib.request.Request(u_fits, headers={"User-Agent":"sky-search/0.1"}), timeout=30).read()
hdr_end = fraw.find(b"END" + b" "*77)
data_start = ((hdr_end + 80 + 2879)//2880)*2880
cube = np.frombuffer(fraw[data_start:data_start+4*64*64*4], dtype=">f4").reshape(4, 64, 64)
yy, xx = np.mgrid[0:64, 0:64]
rr = np.hypot(xx-32, yy-32)
m_ap, m_sky = rr <= 6.0, (rr >= 12.0) & (rr <= 22.0)
print("\n[LS DR10 griz FITS]:")
cents = {}
for bi, b in enumerate(["g","r","i","z"]):
    img = cube[bi].astype(np.float64)
    sub = img - np.median(img[m_sky])
    box = np.maximum(sub[28:37, 28:37], 0)
    by, bx = np.mgrid[28:37, 28:37]
    tot = box.sum()
    xc, yc = (bx*box).sum()/tot, (by*box).sum()/tot
    rms = math.sqrt((((bx-xc)**2 + (by-yc)**2)*box).sum()/tot) * 0.262
    ab = 22.5 - 2.5*math.log10(max(sub[m_ap].sum(), 1e-6))
    cents[b] = (xc, yc, ab, rms)
    print(f"  {b}: AB={ab:.3f} | centroid=({xc:.3f},{yc:.3f}) | rms_rad={rms:.3f}\"")
dx = (cents["z"][0]-cents["g"][0])*0.262
dy = (cents["z"][1]-cents["g"][1])*0.262
print(f"  z-g shift = ({dx:+.3f}\", {dy:+.3f}\") total={math.hypot(dx,dy):.3f}\"")

# 2. SIMBAD + ZTF retry
try:
    q_sim = f"SELECT TOP 3 main_id, otype, nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec), CIRCLE('ICRS',{RA:.6f},{DEC:.6f},0.003))=1"
    data = urllib.parse.urlencode({"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":q_sim}).encode()
    sim = list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request("https://simbad.cfa.harvard.edu/simbad/sim-tap/sync", data=data, headers={"User-Agent":"sky-search/0.1"}), timeout=25).read().decode())))
    print("\n[SIMBAD]:", sim)
except Exception as e:
    print("\n[SIMBAD] ERR:", e)

try:
    zurl = f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+{RA:.6f}+{DEC:.6f}+0.0006&BAD_CATFLAGS_MASK=32768&FORMAT=CSV"
    zrows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(zurl, headers={"User-Agent":"sky-search/0.1"}), timeout=40).read().decode("utf-8", errors="replace"))))
    print(f"\n[ZTF]: {len(zrows)} clean epochs")
    for fl in ("zg","zr","zi"):
        ms = [float(x["mag"]) for x in zrows if x.get("filtercode")==fl and x.get("mag")]
        if ms:
            print(f"  {fl}: N={len(ms)}, med={statistics.median(ms):.3f}, std={statistics.stdev(ms) if len(ms)>1 else 0:.3f}, range=[{min(ms):.3f},{max(ms):.3f}]")
except Exception as e:
    print("\n[ZTF] ERR:", e)

# 3. Photocenter dilution & Hierarchical Triple Exclusion (El-Badry test)
# Pecaut & Mamajek (2013) approximate M_G for solar-metallicity MS stars:
#   0.86 M_sun -> M_G ~ 5.55; 0.93 M_sun -> M_G ~ 4.95; 0.80 M_sun -> M_G ~ 6.10; 1.85 M_sun -> M_G ~ 1.4
def mg_ms(m):
    # smooth log-mass approximation for 0.5-1.5 M_sun MS: L ~ M^4.2 => M_G ~ 4.67 - 10.5*log10(M)
    return 4.67 - 10.5 * math.log10(m)

print("\n[El-Badry Hierarchical Triple & Photocenter-Dilution Test]:")
print(f"  Observed system: M_G = {M_G:.2f}, BP-RP = {BP_RP:.3f}, G-K = {G_MAG - 14.517:.3f}, J-K = {14.948 - 14.517:.3f}")
mg1 = mg_ms(M1)
for label, m2_tot, split in [
    ("Single MS M2=1.855", M2, [M2]),
    ("Equal MS inner binary 0.927+0.927 (M2=1.855)", M2, [M2/2, M2/2]),
    ("Lower-1sigma equal MS binary 0.802+0.802 (M2=1.604)", M2_LO, [M2_LO/2, M2_LO/2]),
    ("Asymmetric MS binary 1.00+0.60 (M2=1.60)", 1.60, [1.00, 0.60]),
]:
    f1 = 10**(-0.4 * mg1)
    f2 = sum(10**(-0.4 * mg_ms(x)) for x in split)
    mg_comb = -2.5 * math.log10(f1 + f2)
    l_ratio = f2 / f1
    q = m2_tot / M1
    # Photocenter amplitude reduction factor = |(q/(1+q)) - (l/(1+l))| / (q/(1+q))
    dil = abs((q/(1+q)) - (l_ratio/(1+l_ratio))) / (q/(1+q))
    print(f"  {label}: M_G_combined={mg_comb:.2f} (obs={M_G:.2f}), flux_ratio F2/F1={l_ratio:.2f}, photocenter_factor={dil:.2f}")

# 4. Compute RV curve over 2026-2029 (JD 2461400 = Dec 2026)
# K1_pred = 212.908 * M2 * sin(i) / ((M1+M2)^(2/3) * P_d^(1/3) * sqrt(1 - e^2))
K1 = 212.908 * M2 * math.sin(math.radians(INC_DEG)) / (((M1+M2)**(2/3)) * (P_D**(1/3)) * math.sqrt(1 - ECC**2))
jd_ref_dr4 = 2457936.875  # J2017.5
jd_p0 = jd_ref_dr4 + T0_GAIA
# Find next periastron after JD 2461392 (2026-12-18)
jd_now = 2461392.5
n_cyc = math.ceil((jd_now - jd_p0) / P_D)
jd_next_p = jd_p0 + n_cyc * P_D

def jd_to_iso(jd):
    # simple Meeus JD -> YYYY-MM-DD
    Z = int(jd + 0.5)
    alpha = int((Z - 1867216.25)/36524.25)
    A = Z + 1 + alpha - int(alpha/4)
    B = A + 1524
    C = int((B - 122.1)/365.25)
    D = int(365.25*C)
    E = int((B - D)/30.6001)
    day = B - D - int(30.6001*E)
    mo = E - 1 if E < 14 else E - 13
    yr = C - 4716 if mo > 2 else C - 4715
    return f"{yr:04d}-{mo:02d}-{day:02d}"

print(f"\n[RV Ephemeris (K1_pred = {K1:.2f} km/s, peak-to-peak = {2*K1:.1f} km/s)]:")
print(f"  Next periastron (cycle {n_cyc}): JD {jd_next_p:.1f} ({jd_to_iso(jd_next_p)})")
# Sample RV(t) over next 1200 days to find max and min RV dates
om = math.radians(OMEGA_DEG)
best_max = (-1e9, 0)
best_min = (1e9, 0)
for dt in range(0, int(P_D), 5):
    jd = jd_now + dt
    M_anom = 2*math.pi * ((jd - jd_p0) % P_D) / P_D
    E_anom = M_anom
    for _ in range(15):
        E_anom = M_anom + ECC * math.sin(E_anom)
    nu = 2 * math.atan2(math.sqrt(1+ECC)*math.sin(E_anom/2), math.sqrt(1-ECC)*math.cos(E_anom/2))
    rv_rel = K1 * (math.cos(nu + om) + ECC * math.cos(om))
    if rv_rel > best_max[0]: best_max = (rv_rel, jd)
    if rv_rel < best_min[0]: best_min = (rv_rel, jd)
print(f"  Max RV (+{best_max[0]:.1f} km/s): {jd_to_iso(best_max[1])} (JD {best_max[1]:.1f})")
print(f"  Min RV ({best_min[0]:.1f} km/s):  {jd_to_iso(best_min[1])} (JD {best_min[1]:.1f})")
