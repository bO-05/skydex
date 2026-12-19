#!/usr/bin/env python3
"""
Portable NASA JPL DE441 + Morrison et al. (2021) Table S15 (v. 2020) verification script.
Requires: numpy, skyfield, and JPL de441_part-1.bsp (downloadable from JPL NAIF / Skyfield).
Usage: python3 <script.py> [--ephem de441_part-1.bsp]
"""
import argparse, math
import numpy as np
from skyfield.api import load, wgs84, Star

R_SUN_KM = 696340.0
R_MOON_UMBRAL_KM = 1736.645  # IAU umbral radius k = 0.272281 * 6378.1366 km
R_MOON_MEAN_KM = 1737.4      # IAU mean lunar radius k = 0.27240
OMEGA_DEG_S = 360.0 / 86164.09053

# Official Morrison, Stephenson, Hohenkerk & Zawilski (2021, Proc. R. Soc. A 477: 20200776) Table S15 (v. 2020)
TABLE_S15 = [
    ( 400.0, 1000.0, 6535.116, -5671.519, -298.291, 1085.087),
    (1000.0, 1150.0, 1650.393,  -753.210,  184.811,  -25.346),
    (1150.0, 1300.0, 1056.647,  -459.628,  108.771,  -24.641),
    (1300.0, 1500.0,  681.149,  -421.345,   61.953,  -29.414),
    (1500.0, 1600.0,  292.343,  -192.841,   -6.572,   16.197),
    (1600.0, 1650.0,  109.127,   -78.697,   10.505,    3.018),
    (1720.0, 1800.0,   12.068,     2.507,   41.731,  -37.939),
]

def delta_t_s15(year: float) -> float:
    for k0, k1, a0, a1, a2, a3 in TABLE_S15:
        if k0 <= year <= k1:
            u = (year - k0) / (k1 - k0)
            return a0 + u * (a1 + u * (a2 + u * a3))
    u = (year - 1825.0) / 100.0
    return -320.0 + 32.5 * u * u

def circle_overlap(rs: float, rm: float, sep: float) -> float:
    if sep >= rs + rm: return 0.0
    if sep <= abs(rs - rm): return 1.0 if rm >= rs else (rm / rs) ** 2
    a1 = math.acos(max(-1.0, min(1.0, (sep*sep + rs*rs - rm*rm) / (2*sep*rs))))
    a2 = math.acos(max(-1.0, min(1.0, (sep*sep + rm*rm - rs*rs) / (2*sep*rm))))
    area = rs*rs*a1 + rm*rm*a2 - 0.5*math.sqrt(max(0.0, (-sep+rs+rm)*(sep+rs-rm)*(sep-rs+rm)*(sep+rs+rm)))
    return area / (math.pi * rs * rs)

def eval_eclipse(eph, ts, jd_tt_grid, lat, lon, dt_s, r_moon_km=R_MOON_UMBRAL_KM):
    t = ts.tt_jd(jd_tt_grid)
    lon_eff = lon - OMEGA_DEG_S * (dt_s - float(np.mean(t.delta_t)))
    obs = eph["earth"] + wgs84.latlon(lat, lon_eff)
    sun = obs.at(t).observe(eph["sun"]).apparent()
    moon = obs.at(t).observe(eph["moon"]).apparent()
    sep = sun.separation_from(moon).radians
    rs = np.arcsin(R_SUN_KM / sun.distance().km)
    rm = np.arcsin(r_moon_km / moon.distance().km)
    mag = (rs + rm - sep) / (2.0 * rs)
    alt = sun.altaz()[0].degrees
    obsc = np.array([circle_overlap(float(a), float(b), float(c)) for a, b, c in zip(rs, rm, sep)])
    return mag, obsc, alt, rs, rm

def local_peak(eph, ts, jd_tt_max, lat, lon, dt_s, r_moon_km=R_MOON_UMBRAL_KM):
    g0 = jd_tt_max + np.linspace(-4/24, 4/24, 241)
    m0, _, _, _, _ = eval_eclipse(eph, ts, g0, lat, lon, dt_s, r_moon_km)
    t0 = float(g0[int(np.argmax(m0))])
    g1 = t0 + np.linspace(-6/1440, 6/1440, 721)  # 1-second resolution
    m1, o1, a1, rs, rm = eval_eclipse(eph, ts, g1, lat, lon, dt_s, r_moon_km)
    idx = int(np.argmax(m1))
    tot_s = int(np.sum((m1 >= 1.0) & (rm >= rs) & (a1 > -0.85)))
    lmt = ((((float(g1[idx]) - dt_s/86400.0) + 0.5) % 1.0) * 24.0 + lon/15.0) % 24.0
    return float(m1[idx]), float(o1[idx]), tot_s, lmt, float(a1[idx]), float(g1[idx])

JD_MAX_1488 = 2264739.764479  # NASA SE#08285 (9 July 1488 CE)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ephem", default="de441_part-1.bsp")
    args = ap.parse_args()
    ts = load.timescale()
    eph = load(args.ephem)
    dt_s15 = delta_t_s15(1488.52)
    print(f"9 July 1488 CE (SE#08285) Cairo Error Budget (Table S15 = +{dt_s15:.1f} s):")
    for site, lat, lon in [("Tahrir", 30.0444, 31.2357), ("al-Azhar", 30.0457, 31.2627), ("Citadel", 30.0298, 31.2602)]:
        for k_lbl, rm in [("k=0.272281", R_MOON_UMBRAL_KM), ("k=0.27240", R_MOON_MEAN_KM)]:
            last_tot = None
            for dt in range(95, 130):
                m, _, tot_s, _, _, _ = local_peak(eph, ts, JD_MAX_1488, lat, lon, float(dt), rm)
                if tot_s > 0:
                    last_tot = dt
            m_s15, o_s15, _, _, _, pk_jd = local_peak(eph, ts, JD_MAX_1488, lat, lon, dt_s15, rm)
            print(f"  {site:8s} | {k_lbl:10s} | last tot dT=+{last_tot}s | m(S15)={m_s15:.4f} ({o_s15*100:.2f}%)")
    # Bracket the northern limit on Tahrir's meridian with the same S15 model.
    print("North limit check at 31.2357°E (IAU umbral radius):")
    for lat in (29.76, 29.77, 30.0444):
        mag, _, tot_s, _, _, _ = local_peak(eph, ts, JD_MAX_1488, lat, 31.2357, dt_s15)
        print(f"  {lat:.4f}°N  m={mag:.6f}  totality={tot_s} s")
    # Overhead bright planets at peak (Tahrir)
    _, _, _, lmt, alt_s, pk_jd = local_peak(eph, ts, JD_MAX_1488, 30.0444, 31.2357, dt_s15)
    t_pk = ts.tt_jd(pk_jd)
    obs = eph["earth"] + wgs84.latlon(30.0444, 31.2357 - OMEGA_DEG_S*(dt_s15 - float(t_pk.delta_t)))
    sun = obs.at(t_pk).observe(eph["sun"]).apparent()
    print(f"Overhead sky at peak ({int(lmt):02d}:{int((lmt%1)*60):02d} LMT, Sun alt {alt_s:.2f} deg):")
    for nm, body in [("Venus", eph["venus"]), ("Jupiter", eph["jupiter barycenter"]), ("Mercury", eph["mercury"]), ("Sirius", Star(ra_hours=(6,45,8.9), dec_degrees=(-16,42,58.0)))]:
        app = obs.at(t_pk).observe(body).apparent()
        alt, az, _ = app.altaz()
        print(f"  {nm:8s}: alt={alt.degrees:+6.2f} deg, az={az.degrees:6.2f} deg, elong={sun.separation_from(app).degrees:5.1f} deg")

if __name__ == "__main__":
    main()
