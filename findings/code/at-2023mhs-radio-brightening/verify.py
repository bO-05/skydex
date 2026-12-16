"""Offline numerical checks. Run from anywhere with Python 3.9+ and -I -B."""
from datetime import date, timedelta
from math import sin, cos, radians, asin, degrees, hypot, log, isclose
from statistics import median
from pathlib import Path
import json

root = Path(__file__).resolve().parent
data = json.loads((root/"inputs.json").read_text())
radio = json.loads((root/"photometry.json").read_text())
vlass, ask = radio[:3], radio[3]
mjd0 = date(1858,11,17)


def separation(first, second):
    a, d = map(radians, first)
    u, v = map(radians, second)
    return 7200 * degrees(asin(hypot(sin((d-v)/2), (cos(d)*cos(v))**0.5*sin((a-u)/2))))


def sexagesimal(a,b,c):
    return a+b/60+c/3600


def day(row):
    return date.fromisoformat(row["date"])


def check(value, expected, tol=1e-7):
    if not isclose(value, expected, abs_tol=tol):
        raise ValueError((value,expected))


position = data["position"]
hms,dms = data["tns_hms_dms"]
opt = [15*sexagesimal(*hms), sexagesimal(*dms)]
galaxy = data["adopted_galaxy_position"]
print("Search position, adopted galaxy position, TNS degrees:",position,galaxy,opt)
for label,target in (("adopted galaxy position",galaxy),("TNS",opt)):
    offset = separation(position, target)
    print(f"Search to {label}: {offset:.4f} arcsec")
    assert offset < 1
alerts = data["positive_alerts"]
g_alerts = [row for row in alerts if row[1]==1]
assert len(alerts)==9 and len(g_alerts)==7 and sum(row[1]==2 for row in alerts)==2
t,_,mag,err = min(g_alerts, key=lambda row: row[2])
ref = mjd0+timedelta(days=int(t))
print(f"Brightest of {len(g_alerts)} g measurements in {len(alerts)} positive ZTF alerts: {ref} {mag:.3f} +/- {err:.3f}")
z = data["sdss_z"]
print(f"SDSS z = {z:.8f}")
for row in radio:
    dt = (day(row)-ref).days
    print(row["date"],row["MHz"],"MHz, beam arcsec",*[round(b,2) for b in row["beam"]],
          "days",dt,"rest days",round(dt/(1+z),2))
    if "fit" in row:
        east,north,flux = row["fit"]
        offset = hypot(east,north)
        print(f"  Fixed-aperture beam fit: E {east:.4f}, N {north:.4f}, offset {offset:.4f} arcsec, {flux:.4f} mJy")
        if row is ask:
            check(offset,0.844,0.0005)
        assert offset < min(row["beam"])
print("Radio dates separated by",(day(ask)-day(vlass[-1])).days,"days in 2024")
fluxes = []
for row, stamp, mjd in zip(vlass,data["stamps"],data["dates_mjd"]):
    f = sum(row["weighted_terms"])
    print(f'  At optical position: {sum(row["at_tns"]):.6f} mJy/beam')
    noise = row["ann_mad"]
    fluxes.append(f)
    assert day(row) == mjd0+timedelta(days=int(mjd)) == date.fromisoformat(stamp[0])
    check(row["peak"],stamp[3],0.00051)
    print(f'{row["date"]}: {f:.6f} +/- {noise:.6f}, S/N {f/noise:.4f}, peak {row["peak"]:.6f}')
    print(f'  Stamp: {stamp[1]} +/- {stamp[2]}, S/N {stamp[1]/stamp[2]:.4f}')
    assert abs(f-stamp[1]) < noise
assert [f/r["ann_mad"] >= 5 for f,r in zip(fluxes,vlass)] == [False,False,True]
v = fluxes[-1]
delta = v-fluxes[1]
noise = hypot(vlass[1]["ann_mad"],vlass[2]["ann_mad"])
inflated = hypot(noise,0.1*hypot(v,fluxes[1]))
print(f"2021 to 2024: {delta:.5f} +/- {noise:.5f}, {delta/noise:.3f} sigma")
print(f"With independent 10% terms: +/- {inflated:.5f}, {delta/inflated:.3f} sigma")

n,g,gg,f,gf = ask["at_tns"]
print("Optical-position ASKAP fit", (n*gf-g*f)/(n*gg-g*g))
n,g,gg,f,gf = ask["sums"]
s = (n*gf-g*f)/(n*gg-g*g)
blank = ask["blanks"]
center = median(blank)
sigma = 1.4826*median(abs(x-center) for x in blank)
a = data["askap"]
check(s,a["fixed"])
check(sigma,a["sigma"])
print(f"ASKAP {s:.6f} +/- {sigma:.6f}, S/N {s/sigma:.4f}, {len(blank)} blank fits")
print(f'Older sigma {a["previous_sigma"]:.6f}, S/N {s/a["previous_sigma"]:.4f}')
older_offset = a["older_moving_aperture_arcsec"]
print(f'Older moving-aperture fit {a["older_moving_aperture_mJy"]:.5f} mJy, offset {older_offset:.5f} arcsec')
check(older_offset,0.892,0.0005)
exceedances = sum(abs(x) >= 5*sigma for x in blank)
print(f"Absolute comparison amplitudes >= 5 sigma: {exceedances}/{len(blank)}, max {max(map(abs,blank)):.6f} mJy")
assert len(blank)==300 and exceedances==0 and s/sigma >= 5 and older_offset < min(ask["beam"])
log_ratio = log(ask["MHz"]/vlass[-1]["MHz"])
# First-order propagation for independent local errors at the fixed position.
alpha_error = hypot(sigma/s, vlass[-1]["ann_mad"]/v)/abs(log_ratio)
print(f"Fixed-position alpha uncertainty (local only): {alpha_error:.4f}")
check(alpha_error,0.13,0.005)
for label,estimate in (("fixed",v),("stamp",data["stamps"][-1][1]),("peak",vlass[-1]["peak"])):
    alpha = log(s/estimate)/log_ratio
    print(f"Apparent alpha ({label}): {alpha:.4f}")
    assert -2 <= alpha <= 2.5

for survey,mhz,count,rms,status in data["racs"]:
    rows = data["field_checks"][survey]
    assert len(rows)==count and min(row[0] for row in rows)>15
    check(median(row[1] for row in rows),rms)
    print(survey,mhz,count,status,"5 sigma",5*rms)
    if survey=="mid":
        print("RACS-mid",data["racs_mid"],"amplitude / threshold",s/(5*rms))
        assert s > 5*rms

# Validate the rounded viewer data when the entry is present.
entry = root.parent.parent / (root.name + ".md")
if entry.exists():
    points = [json.loads(line.strip()[2:]) for line in entry.read_text().splitlines()
              if line.startswith("          - [")]
    assert len(points) == len(radio) == 4
    for row, point, value, error in zip(radio, points, fluxes+[s],
                                        [r["ann_mad"] for r in vlass]+[sigma]):
        assert point[0] == (day(row)-ref).days
        check(point[1],value,0.000005)
        check(point[2],error,0.000005)
    print("Viewer values verified")
print("Proposed 5-sigma test at 0.13 mJy/beam:",5*0.13)
