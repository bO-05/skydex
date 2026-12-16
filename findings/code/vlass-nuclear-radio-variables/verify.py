"""Offline checks of derived tables. Optional archive re-extraction is in remeasure.py."""
import csv
from datetime import date, timedelta
from hashlib import sha256
from math import asin, cos, degrees, hypot, radians, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
HASHES = {
    'catalog': 'a48b0ab7ac5c5211bcde9ecb16d0bcc50288bfdf753f837ed3657207140ffbd7',
    'ps1': 'b9483cc2f050b5f8fa7345717b4413a88e84e3ae6a2899215eaecb0b4718fc52',
    'racs': '39b6f55fd80229ce18fcae62a23c2ef39dd367e502e0a8c8135e60df4daab90d',
    'vlass': '6182db89fd6e39f1f047481e5383ddd78a4df626678f3db574d885fe3fd012dd',
}


def read(key):
    path = HERE/(key+'.csv')
    assert sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest() == HASHES[key], key
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def separation(a, d, b, e):
    a, d, b, e = map(radians, (a, d, b, e))
    return 7200*degrees(asin(hypot(sin((d-e)/2), sqrt(cos(d)*cos(e))*sin((a-b)/2))))


def designation(a, d):
    mm, ss = divmod(round(a*240, 2), 60)
    hh, mm = divmod(mm, 60)
    dm, ds = divmod(round(d*3600, 1), 60)
    dd, dm = divmod(dm, 60)
    return f'J{hh:02.0f}{mm:02.0f}{ss:05.2f}+{dd:02.0f}{dm:02.0f}{ds:04.1f}'


def main():
    cat, vl, ra, ps = (read(k) for k in ('catalog','vlass','racs','ps1'))
    assert len(cat) == 3 and len(vl) == 12 and len(ra) == 7 and len(ps) == 4
    epochs = [f'VLASS{i}.1' for i in range(1, 5)]
    changes, offsets, points = [], [], []
    for c in cat:
        name = c['name']
        a, d = float(c['ra_deg']), float(c['dec_deg'])
        print('\n', name, designation(a,d), a, d, c['tile'])
        if c['gaia_source_id']:
            distance = separation(a, d, float(c['gaia_ra']), float(c['gaia_dec']))
            print(f"  Gaia DR3 {c['gaia_source_id']} {distance:.3f} arcsec, "
                  f"pmDec {float(c['gaia_pmdec']):.2f} ± {float(c['gaia_pmdec_error']):.2f} mas/yr")
        for other in cat:
            if c != other:
                assert separation(a,d,float(other['ra_deg']),float(other['dec_deg'])) > 60
        for r in ps:
            if r['name'] == name:
                sep = separation(a,d,float(r['raMean']),float(r['decMean']))
                assert sep <= 3 and int(r['nDetections']) >= 3
                print(f"  PS1 {r['objID']} {sep:.3f} arcsec, PSF minus Kron in r "
                      f"{float(r['rMeanPSFMag'])-float(r['rMeanKronMag']):.3f}")
        rows = [v for v in vl if v['name'] == name]
        assert [v['epoch'] for v in rows] == epochs
        flux, err = [], []
        for v in rows:
            day = date.fromisoformat(v['date'])
            year = day.year + (day-date(day.year,1,1))/(date(day.year+1,1,1)-date(day.year,1,1))
            f, e = float(v['flux']), float(v['rms'])
            f0, e0 = float(v['search_flux']), float(v['search_rms'])
            assert e > 0 and (f/e >= 5) == (f0/e0 >= 5)
            assert c['tile'] in v['uri'] and v['epoch'] in v['uri']
            flux.append(f)
            err.append(e)
            offsets.append(abs(f-f0))
            point = f"[{year:.4f}, {f:.3f}, {e:.3f}]"
            points.append(point)
            print(f"  {day} {point}  S/N {f/e:.2f}  5 rms {5*e:.3f}  search {f0:.3f} ± {e0:.3f}")
        assert sum(f >= 5*e for f,e in zip(flux,err)) >= 2
        # Compare the first epoch to the second for the rise, last for the fades.
        j = 1 if name == 'J043435' else 3
        delta, sigma = flux[j]-flux[0], hypot(err[j],err[0])
        changes.append(delta)
        print(f"  Change {delta:+.3f} ± {sigma:.3f} mJy/beam ({delta/sigma:+.2f} local rms)")
        mid = 0
        for r in ra:
            if r['name'] != name:
                continue
            peak, e, noise = (float(r[k]) for k in ('peak_flux','e_peak_flux','noise'))
            raw, corrected = [separation(a,d,float(r['ra']),float(r[k])) for k in ('dec','dec_corr')]
            assert raw <= 30
            when = ''
            if r['band'] == 'mid':
                when = date(1858,11,17) + timedelta(days=int(float(r['scan_start_mjd'])))
                if raw <= 15:
                    assert min(peak/e,peak/noise) >= 5 and r['flag'] in ('0','1')
                    mid += 1
            print(f"  {r['band']} {r['MHz']} MHz {when} {r['gaussian_id']} SB {r['sbid']} "
                  f"{peak:.3f} ± {e:.3f}  peak/error {peak/e:.2f}, peak/noise {peak/noise:.2f} "
                  f"sep {raw:.2f} / {corrected:.2f} arcsec, beam {float(r['psf_maj']):.1f} × "
                  f"{float(r['psf_min']):.1f}, total {float(r['total_flux']):.3f} ± "
                  f"{float(r['e_total_flux']):.3f} mJy, flag {r['flag']}")
        assert mid == 1
    assert changes[0] < 0 < changes[1] and changes[2] < 0
    print(f'Largest absolute change from search measurements {max(offsets):.3f} mJy/beam')
    entry = HERE.parents[1]/(HERE.name+'.md')
    if entry.exists():
        text = entry.read_text(encoding='utf-8')
        assert 'batch_count: 3' in text and all(text.count(p) == 1 for p in points)
    print('Checks passed')


if __name__ == '__main__':
    main()
