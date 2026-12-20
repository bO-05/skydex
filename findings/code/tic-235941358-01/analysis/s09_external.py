"""Skydex entry, step 9: what other archives hold on TIC 235941358 = HIP 96780 = G 261-10 (ESA, JAXA, SRG, ground).

Every lookup is repeated here and recorded with its date; a failed query is recorded as an error, never as "no data".
 1. Spectra and RVs: Keck KOA (HIRES and every other instrument), ESO archive (ObsCore), TNG (HARPS-N, IA2 TAP), LAMOST
    DR9-DR11 LRS cone search, APOGEE DR17 / RAVE / GALAH / Gaia-ESO (VizieR), Keck HIRES RV catalogue (Butler et al.
    2017), CLLA (Carney et al. 1994), Gaia DR3 RV variability diagnostics.
 2. High-resolution imaging and multiplicity: ExoFOP-TESS (imaging/spectroscopy/files), MAST (all missions, 60"),
    WDS, MSC, TDSC, SB9, Hipparcos multiplicity flags, Robo-AO and SOAR survey tables, El-Badry et al. 2021 wide pairs,
    Kervella et al. 2022 PMa.
 3. Wide-field photometry, X-ray/UV/IR and space-mission coverage: see the section of that name below.
Archives that cannot be queried by script (OHP ELODIE/SOPHIE archive offline until 2027, Gemini archive login, SDSS DR19
needs the 0.6 GB mwmAllStar file) are recorded in MANUAL with the date and the way they were checked.
usage: python skydex/tic235941358/s09_external.py  -> out/skydex/external.json
"""
import csv, io, json, math, time, urllib.parse, urllib.request, warnings
from datetime import date
from pathlib import Path
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
RA, DEC = 295.0799388, 79.7201711
TIC, GDR3, HIP = 235941358, "2294770622181866496", 96780
UA = {"User-Agent": "catalog-check-script/0.1"}
VIZ = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?"     # CDS main site was down on 2026-12-16; the CfA mirror serves the same tables
out = dict(date=date.today().isoformat(), checks={})


def get(url, timeout=180, data=None):
    req = urllib.request.Request(url, headers=UA, data=data)
    return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace")


def run(section, name, fn, tries=3):
    for k in range(tries):                     # transient archive errors (502, timeouts) are retried
        try:
            r = fn(); break
        except Exception as ex:
            r = dict(status="ERROR", error=f"{type(ex).__name__}: {ex}"[:300]); time.sleep(20 * (k + 1))
    out["checks"].setdefault(section, {})[name] = r
    print(f"[{section}] {name}: {json.dumps(r, default=str)[:300]}", flush=True)


def vizier(source, radius_as=60, **kw):
    q = {"-source": source, "-out.all": "", "-out.max": "50", **kw}
    if not any(k in kw for k in ("Name", "Source1", "Source2", "HIP")):
        q.update({"-c": f"{RA} {DEC:+}", "-c.rs": str(radius_as)})
    rows = [l for l in get(VIZ + urllib.parse.urlencode(q)).splitlines() if l and not l.startswith("#")]
    if not rows: return dict(status="no rows", n=0)
    hdr = rows[0].split("\t"); data = [dict(zip(hdr, l.split("\t"))) for l in rows[3:]]
    return dict(status="rows" if data else "no rows", n=len(data), rows=data[:5])


def tap_pyvo(url, q, sync=True):
    import pyvo
    s = pyvo.dal.TAPService(url)
    t = (s.search(q, maxrec=500) if sync else s.run_async(q, maxrec=500)).to_table()
    return dict(status="rows" if len(t) else "no rows", n=len(t), rows=[{k: str(r[k]) for k in t.colnames} for r in t[:6]])


def gaia_tap(adql):
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql})
    return list(csv.DictReader(io.StringIO(get(url, 300))))


cone = lambda ra, de, r_deg: f"CONTAINS(POINT('ICRS',{ra},{de}),CIRCLE('ICRS',{RA},{DEC},{r_deg}))=1"

# ---------------------------------------------------------------- 1. spectra and RVs
for tab in ("koa_hires", "koa_nirc2", "koa_nirspec", "koa_osiris", "koa_kpf", "koa_nires", "koa_lris"):
    cols = "koaid,targname,date_obs,progid,elaptime,deckname,iodin,sig2nois,datlevel" if tab == "koa_hires" else "koaid,targname,date_obs"
    run("spectra", f"Keck KOA {tab} (72\")", lambda tab=tab, cols=cols: tap_pyvo("https://koa.ipac.caltech.edu/TAP", f"SELECT {cols} FROM {tab} WHERE {cone('ra', 'dec', 0.02)}"))
def eso(ra, de, r_deg):
    q = f"SELECT obs_collection,instrument_name,dp_id FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',s_ra,s_dec),CIRCLE('ICRS',{ra},{de},{r_deg}))=1"
    rows = list(csv.DictReader(io.StringIO(get("https://archive.eso.org/tap_obs/sync?" + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q})))))
    return dict(status="rows" if rows else "no rows", n=len(rows), rows=rows[:5])
run("spectra", "ESO archive ObsCore (108\")", lambda: eso(RA, DEC, 0.03))
run("spectra", "ESO positive control (Orion Nebula, 180\")", lambda: dict(eso(83.82, -5.39, 0.05), rows=[]))
run("spectra", "TNG archive incl. HARPS-N (IA2, +-100\" box)", lambda: tap_pyvo("http://archives.ia2.inaf.it/vo/tap/tng",
    "SELECT INSTRUMENT,OBJECT,DATE_OBS FROM tng.TNG_TAP WHERE DEC_RAD BETWEEN 1.39087 AND 1.39191 AND RA_RAD BETWEEN 5.1472 AND 5.1532", sync=False))
run("spectra", "TNG positive control (KELT-9)", lambda: tap_pyvo("http://archives.ia2.inaf.it/vo/tap/tng", "SELECT TOP 3 INSTRUMENT,OBJECT FROM tng.TNG_TAP WHERE OBJECT LIKE '%KELT-9%'", sync=False))
for rel in ("dr9/v2.0", "dr10/v2.0", "dr11/v1.0"):
    def lam(rel=rel):
        txt = get(f"https://www.lamost.org/{rel}/voservice/conesearch?ra={RA}&dec={DEC}&sr=0.01")
        return dict(status="rows" if "<TR>" in txt.upper() else "no rows", n=txt.upper().count("<TR>"))
    run("spectra", f"LAMOST {rel} LRS cone (36\")", lam)
for src, label in (("J/AJ/153/208", "Keck HIRES RVs, Butler et al. 2017"), ("III/286", "APOGEE DR17"), ("III/283", "RAVE DR6"),
                   ("J/MNRAS/506/150", "GALAH DR3"), ("J/A+A/666/A121", "Gaia-ESO DR5"), ("V/164", "LAMOST DR10 (VizieR)")):
    run("spectra", f"{label} ({src}, 60\")", lambda src=src: vizier(src))
run("spectra", "CLLA, Carney et al. 1994 (J/AJ/107/2240)", lambda: vizier("J/AJ/107/2240/table6", Name="G261-10*"))
run("spectra", "Gaia DR3 RV diagnostics", lambda: dict(status="rows", rows=gaia_tap(
    f"SELECT rv_nb_transits, radial_velocity, radial_velocity_error, rv_chisq_pvalue, rv_renormalised_gof, rv_amplitude_robust, vbroad, vbroad_error, "
    f"vbroad_nb_transits, grvs_mag, ruwe FROM gaiadr3.gaia_source WHERE source_id = {GDR3}")))

# ---------------------------------------------------------------- 2. imaging and multiplicity
def exofop():
    j = json.loads(get(f"https://exofop.ipac.caltech.edu/tess/target.php?id={TIC}&json"))
    keys = ("imaging", "spectroscopy", "stellar_companions", "time_series", "files", "tois", "ctois")
    return dict(status="ok", counts={k: len(j.get(k) or []) for k in keys})
run("imaging", "ExoFOP-TESS target page", exofop)


def mast_all():
    from astroquery.mast import Observations
    from astropy.coordinates import SkyCoord; import astropy.units as u
    t = Observations.query_region(SkyCoord(RA, DEC, unit="deg"), radius=60 * u.arcsec)
    from collections import Counter
    return dict(status="ok", n=len(t), collections=dict(Counter(str(x) for x in t["obs_collection"])),
                non_tess=sorted(set(f"{r['obs_collection']}/{r['instrument_name']}" for r in t if r["obs_collection"] not in ("TESS", "HLSP"))))
run("imaging", "MAST all missions (60\")", mast_all)
for src, label in (("B/wds/wds", "WDS"), ("J/ApJS/235/6", "MSC (Tokovinin 2018)"), ("I/276", "Tycho Double Star Catalogue"), ("B/sb9", "SB9"),
                   ("J/AJ/155/161", "Robo-AO, Ziegler et al. 2018a"), ("J/AJ/156/259", "Robo-AO, Ziegler et al. 2018b"), ("J/AJ/159/139", "Robo-AO, Lamman et al. 2020"),
                   ("J/AJ/159/19", "SOAR TESS survey I"), ("J/AJ/162/192", "SOAR TESS survey II"), ("J/AJ/155/235", "SOAR speckle, Tokovinin et al. 2018"),
                   ("J/AJ/160/7", "SOAR speckle, Tokovinin et al. 2020")):
    run("imaging", f"{label} ({src}, 60\")", lambda src=src: vizier(src))
run("imaging", "Hipparcos multiplicity (I/239/hip_main)", lambda: vizier("I/239/hip_main", 30, **{"-out": "HIP,MultFlag,Ncomp,CCDM,Hpscat,HpMax,HPMin,Period,HvarType"}))
run("imaging", "El-Badry et al. 2021 wide binaries (as Source1)", lambda: vizier("J/MNRAS/506/2269/catalog", Source1=GDR3))
run("imaging", "El-Badry et al. 2021 wide binaries (as Source2)", lambda: vizier("J/MNRAS/506/2269/catalog", Source2=GDR3))
run("imaging", "Kervella et al. 2022 PMa (J/A+A/657/A7)", lambda: vizier("J/A+A/657/A7/tablea1", 10))

MANUAL = {
    "OHP ELODIE/SOPHIE archive": "not queryable on 2026-12-16: atlas.obs-hp.fr answers 403, 'public data archive for SOPHIE and ELODIE temporarily unavailable; new archive expected early 2027'",
    "Gemini archive (NIRI, 'Alopeke)": "not queryable without login on 2026-12-16 (jsonsummary requires authentication); ExoFOP, where TESS follow-up imaging is posted, lists none",
    "SDSS-V DR19 Milky Way Mapper": "not observed: no match by Gaia DR3 id, catalogid 27021599489235629 or a 36\" box in DR19 mwmAllStar-0.6.0 (392,840 BOSS + 1,122,272 APOGEE rows); online SkyServer DR19 was down",
    "USNO/GSU INT4 speckle catalogue (final, 2020)": "no entry (not even an unresolved one) in the 19h file",
    "Rastegaev et al. 2008 speckle survey of metal-poor stars": "not in the sample (selection [m/H] < -1; CLLA gives -0.86)",
    "Gehren et al. 2004 (A&A 413, 1045; NLTE Na/Mg/Al)": "lists the star (SIMBAD); values not retrieved (journal page blocked to scripts)",
}
out["manual"] = MANUAL

# ---------------------------------------------------------------- 3. photometry, X-ray/UV/IR, mission coverage
import numpy as np
from astropy.timeseries import LombScargle
from astropy.coordinates import SkyCoord
import astropy.units as u
RAW = HERE / "raw" / "cross"; RAW.mkdir(parents=True, exist_ok=True)
P, T0, DUR = 15.958665, 2459737.88841, 1.40 / 24
c0 = SkyCoord(RA, DEC, unit="deg")
out["position"] = dict(l_deg=float(c0.galactic.l.deg), b_deg=float(c0.galactic.b.deg),
                       ecl_lat_deg=float(c0.barycentrictrueecliptic.lat.deg), ecl_lon_deg=float(c0.barycentrictrueecliptic.lon.deg))


def rob(x): return float(1.4826 * np.median(np.abs(x - np.median(x))))


def fold_limit(t, r, label):
    """In-transit mean offset (flux, ppm) and its error, including night-to-night noise; t in BJD, r in mag residuals."""
    ph = ((t - T0) / P + 0.5) % 1 - 0.5; intr = np.abs(ph * P) < DUR / 2
    res = dict(n=int(t.size), n_in_transit=int(intr.sum()), expected_in_transit=float(t.size * DUR / P),
               epochs_in_transit=int(np.unique(np.round((t[intr] - T0) / P)).size))
    if intr.sum():
        nights = np.floor(t - 0.5); ub, inv, cnt = np.unique(nights, return_inverse=True, return_counts=True)
        nm = np.bincount(inv, weights=r) / cnt; s_night = rob(nm[cnt >= 3]) if (cnt >= 3).sum() > 5 else 0.0
        s = math.hypot(rob(r) / math.sqrt(intr.sum()), s_night / math.sqrt(max(1, res["epochs_in_transit"])))
        d = float(np.mean(r[intr]) - np.median(r[~intr]))
        res.update(depth_ppm=-d / 1.0857 * 1e6, err_ppm=s / 1.0857 * 1e6, limit_3sigma_ppm=3 * s / 1.0857 * 1e6)
    return res


def lc_summary(t, r, minP=1.0, maxP=100.0):
    ls = LombScargle(t, r); f, pw = ls.autopower(minimum_frequency=1 / maxP, maximum_frequency=1 / minP, samples_per_peak=10)
    i = int(np.argmax(pw)); b = np.floor(t / DUR); ub, inv, cnt = np.unique(b, return_inverse=True, return_counts=True)
    bm = (np.bincount(inv, weights=r) / cnt)[cnt >= 3]
    return dict(n=int(t.size), span_yr=float((t.max() - t.min()) / 365.25), rms_mmag=rob(r) * 1e3,
                rms_1p4h_bins_mmag=rob(bm) * 1e3 if bm.size > 5 else None, ls_best_period_d=float(1 / f[i]), ls_power=float(pw[i]),
                ls_fap=float(ls.false_alarm_probability(pw[i], minimum_frequency=1 / maxP, maximum_frequency=1 / minP)),
                power_at_lunar_month=float(ls.power(1 / 29.5306)))


A3 = "https://asassn-v3.ifa.hawaii.edu/v3/stars/"


def asassn_lc(gaia_id):
    fn = RAW / f"asassn_v3_gaiadr3_{gaia_id}.csv"
    if not fn.exists():
        sid = json.loads(get(A3 + f"gaia/dr3/{gaia_id}"))["matches"][0]["star_id"]
        fn.write_text(get(A3 + f"{sid}/lc?format=csv", 300), encoding="utf-8")
    rows = list(csv.DictReader(l for l in open(fn, encoding="utf-8") if not l.startswith("#")))
    keep = [r for r in rows if (int(r["quality"]) & 0x617) == 0 and r["detected"] == "1" and r["mag_err"] and float(r["mag_err"]) < 0.05]
    grp = np.array([f"{r['field']}_{r['camera']}_{r['band']}" for r in keep]); mag = np.array([float(r["mag"]) for r in keep])
    res = mag.copy()
    for g in np.unique(grp): res[grp == g] -= np.median(mag[grp == g])
    return dict(t=np.array([float(r["bjd"]) for r in keep]), r=res, band=np.array([r["band"] for r in keep]),
                key=np.array([f"{r['camera']}_{r['image_num']}_{r['band']}" for r in keep]))


def asassn():
    tg = asassn_lc(GDR3)
    comps = {g: asassn_lc(g) for g in ("2294768972914303616", "2292145228932902144", "2291764278217280512", "2292140281129940608")}  # G 9.7-11 within 40'
    res = {}
    for band in ("g", "V"):
        s = (tg["band"] == band); t, r = tg["t"][s], tg["r"][s]
        clip = np.abs(r) < 5 * rob(r); t, r = t[clip], r[clip]
        res[band] = dict(raw=lc_summary(t, r), fold=fold_limit(t, r, band))
        # differential: target minus the median of the comparison stars in the same image
        cm = {}
        for c in comps.values():
            for k, v in zip(c["key"], c["r"]): cm.setdefault(k, []).append(v)
        kk = tg["key"][s][clip]; ok = np.array([len(cm.get(k, [])) >= 3 for k in kk])
        dr = r[ok] - np.array([np.median(cm[k]) for k in kk[ok]]); td = t[ok]
        clip2 = np.abs(dr) < 5 * rob(dr)
        res[band]["differential"] = dict(lc_summary(td[clip2], dr[clip2], 3.0, 60.0), fold=fold_limit(td[clip2], dr[clip2], band))
    nb = asassn_lc("2294770553462431488"); s = nb["band"] == "g"
    res["neighbour_68as_g"] = lc_summary(nb["t"][s], nb["r"][s], 1.0, 100.0)
    return dict(status="data", source="ASAS-SN Sky Patrol V3 (Shappee et al. in prep.; Kochanek et al. 2017)", **res)
run("photometry", "ASAS-SN Sky Patrol V3", asassn)


def hipparcos():
    fn = RAW / "hip96780_epoch_phot.html"
    if not fn.exists(): fn.write_text(get(f"https://hipparcos-tools.cosmos.esa.int/cgi-bin/HIPcatalogueSearch.pl?hipepId={HIP}"), encoding="utf-8")
    import re
    rows = re.findall(r"^\s*(\d{4}\.\d+)\|\s*([\d.]+)\|\s*([\d.]+)\|\s*(\d*)\s*$", fn.read_text(encoding="utf-8"), flags=re.M)
    t = np.array([float(a) + 2440000 for a, b_, c_, d_ in rows if not d_ or int(d_) == 0]); hp = np.array([float(b_) for a, b_, c_, d_ in rows if not d_ or int(d_) == 0])
    e = np.array([float(c_) for a, b_, c_, d_ in rows if not d_ or int(d_) == 0])
    r = hp - np.median(hp)
    return dict(status="data", n_all=len(rows), median_hp=float(np.median(hp)), median_err_mmag=float(np.median(e) * 1e3),
                **lc_summary(t, r), fold=fold_limit(t, r, "Hp"))
run("photometry", "Hipparcos epoch photometry (ESA hipparcos-tools)", hipparcos)
run("photometry", "NSVS / ROTSE-I summary (II/287)", lambda: vizier("II/287/skydot", 5))

# X-ray, UV, IR
def hiligt(mission):
    u_ = ("https://xmmuls.esac.esa.int/ULSnewservice_passthru?" + urllib.parse.urlencode(dict(mission=mission, ra=RA, dec=DEC, label="X", bands="all", FORMAT="JSON",
          ulsig=3, model="bbody", specparam=0.1, nh="1.0E20", usecat="y")))
    j = json.loads(get(u_, 300)); j = j if isinstance(j, list) else [j]
    keep = ("_exptime", "_ul_flux", "_ul_rate", "_src_counts", "_bck_counts", "_elow", "_ehigh", "_start_date", "_end_date", "_ul")
    return dict(status="ok", n=len(j), rows=[{k: v for k, v in x.items() if k in keep or k.startswith("_ul")} for x in j[:6]])
for m in ("RosatSurvey", "XMMpnt", "XMMslew"):
    run("xray_uv_ir", f"ESA HILIGT upper limits: {m}", lambda m=m: hiligt(m))
for src, label, r in (("J/A+A/588/A103", "ROSAT 2RXS", 600), ("IX/10A", "ROSAT 1RXS BSC", 600), ("IX/29", "ROSAT 1RXS FSC", 600),
                      ("IX/69", "XMM 4XMM-DR13", 600), ("J/A+A/682/A34", "eROSITA eRASS1 (German half only)", 1800),
                      ("J/A+A/661/A38", "SRG/ART-XC ARTSS1", 1800), ("J/A+A/687/A183", "SRG/ART-XC 4-12 keV survey (Sazonov+2024)", 1800),
                      ("II/335", "GALEX GUVcat", 10), ("II/328/allwise", "AllWISE", 5), ("II/297", "AKARI IRC PSC", 30), ("II/298", "AKARI FIS BSC", 60)):
    run("xray_uv_ir", f"{label} ({src}, {r}\")", lambda src=src, r=r: vizier(src, r))


def galex_mast():
    from astroquery.mast import Catalogs
    t = Catalogs.query_region(c0, radius=10 * u.arcsec, catalog="Galex")
    return dict(status="rows" if len(t) else "no rows", rows=[{k: str(x[k]) for k in ("objID", "nuv_mag", "nuv_magerr", "fuv_mag", "nuv_artifact", "distance_arcmin") if k in t.colnames} for x in t[:3]])
run("xray_uv_ir", "GALEX (MAST catalogue, 10\")", galex_mast)

# PLATO fields (centres from the PLATO definition papers: LOPS2 RA 95.31, Dec -47.89; provisional LOPN1 RA 277.18, Dec +52.86; ~49 deg wide)
out["plato"] = {k: float(c0.separation(SkyCoord(a, d, unit="deg")).deg) for k, (a, d) in dict(LOPS2=(95.31043, -47.88693), LOPN1=(277.18023, 52.85952)).items()}
print("PLATO field-centre separations (deg):", out["plato"])

MANUAL.update({
    "ESA CHEOPS": "no visit: DACE public CHEOPS table (dace-query 3.0.2, 9,062 visits) has nothing within 0.05 deg (2026-12-16); and the star cannot be scheduled: its ecliptic latitude (+75.3 deg) keeps it within 120 deg of the Sun all year, CHEOPS's Sun-exclusion limit",
    "Swift XRT (LSXPS)": "serendipitous, 9-10' off-axis, 12.1 ks stacked 2015-2018: 7 counts vs 4.27 background; 3-sigma rate < 1.39e-3 ct/s (0.3-10 keV), ~ < 4.6e-14 erg/cm2/s for a 0.1 keV blackbody (swifttools SXPS.getUpperLimits, cat=LSXPS; 2SXPS gives 1.25e-3)",
    "SuperWASP DR1": "no coverage: the public archive (NASA Exoplanet Archive superwasptimeseries) reaches Dec +65.9 at most, and wasp.cerit-sc.cz finds nothing within 3 deg",
    "KELT": "no coverage: NASA Exoplanet Archive kelttimeseries reaches Dec +44.5 at most",
    "ZTF": "field covered but the star saturates (G = 10.2): no light curve within 5\"; only halo artefacts in ztf_objects_dr23",
    "NSVS / ROTSE-I light curves": "only catalogue summaries reachable (SkyDOT server unreachable on 2026-12-16)",
    "HATNet, ATLAS, MASCARA/bRing": "not checked: no public light-curve server (HATNet), account needed (ATLAS forced photometry), too faint (MASCARA/bRing V < 8.4)",
    "SPHEREx": "public DR1/QR3 spectral images cover the star (MJD 60886-61308) but were not measured (would give a 0.75-5 um SED; not needed for the candidate)",
    "Keck/HIRES archive spectra": "4 public raw (lev0) frames: 1997-10-01 (2 x 250 s, 4240-6720 A, S/N ~40) and 2000-11-30 (2 x 300 s, 6720-9130 A, S/N ~50), no iodine cell, R ~ 48,000, programmes U17H/U02H; not reduced here",
})

# ---------------------------------------------------------------- ground-based follow-up feasibility (for the report, not the entry)
out["feasibility"] = dict(depth_ppm=673, duration_h=1.40, V=10.3,
                          max_altitude_deg={site: 90 - abs(lat - DEC) for site, lat in dict(OHP=43.93, La_Palma=28.76, Kitt_Peak=31.96, Mauna_Kea=19.82, Lick=37.34, Palomar=33.36, SAO_Zelenchukskaya=43.65, CMO_SAI=43.75, Calar_Alto=37.22).items()})

json.dump(out, open(HERE / "external.json", "w"), indent=1, default=str)
print("wrote", HERE / "external.json")
