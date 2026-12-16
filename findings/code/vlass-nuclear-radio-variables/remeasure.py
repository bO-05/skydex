"""Optional online comparison of the VLASS table with CADC Quick Look cutouts."""
import csv
from hashlib import sha256
from math import cos, degrees, floor, hypot, isfinite, radians, sin
from pathlib import Path
from statistics import median
import struct
from urllib.parse import urlencode
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent


def measure(data, ra, dec):
    """Read the particular unrotated SIN primary arrays used here."""
    cards = {}
    for i in range(0, len(data), 80):
        card = data[i:i+80].decode('ascii')
        if card[:8].strip() == 'END':
            start = (i // 2880 + 1) * 2880
            break
        if card[8:10] == '= ':
            value = card[10:].strip()
            cards[card[:8].strip()] = (value.split("'")[1].strip() if value.startswith("'")
                                        else value.split('/')[0].strip())
    def f(key):
        return float(cards[key])
    assert (cards['CTYPE1'], cards['CTYPE2'], cards['BUNIT']) == ('RA---SIN', 'DEC--SIN', 'Jy/beam')
    assert (f('BITPIX'), f('BSCALE'), f('BZERO'), f('CRVAL3')) == (-32, 1, 0, 3e9)
    assert [f(k) for k in ('PC1_1','PC1_2','PC2_1','PC2_2')] == [1, 0, 0, 1]
    assert f('NAXIS3') == f('NAXIS4') == 1
    w, h = int(cards['NAXIS1']), int(cards['NAXIS2'])
    plane = data[start:start+4*w*h]
    values = struct.unpack(f'>{w*h}f', plane)
    da, d, d0 = radians(ra-f('CRVAL1')), radians(dec), radians(f('CRVAL2'))
    x = f('CRPIX1') - 1 + degrees(cos(d)*sin(da))/f('CDELT1')
    y = f('CRPIX2') - 1 + degrees(sin(d)*cos(d0)-cos(d)*sin(d0)*cos(da))/f('CDELT2')
    assert min(x, y, w-1-x, h-1-y) >= 30
    flux = sum(1000*values[j*w+i]*(1-abs(x-i))*(1-abs(y-j))
               for i in (floor(x), floor(x)+1) for j in (floor(y), floor(y)+1))
    sky = [1000*v for k,v in enumerate(values) if isfinite(v) and 12 < hypot(k%w-x,k//w-y) <= 30]
    center = median(sky)
    rms = 1.4826*median(abs(v-center) for v in sky)
    return dict(date=cards['DATE-OBS'][:10], flux=f'{flux:.3f}', rms=f'{rms:.3f}',
                major=f"{3600*f('BMAJ'):.2f}", minor=f"{3600*f('BMIN'):.2f}",
                plane_sha256=sha256(plane).hexdigest())


def main():
    with (HERE/'catalog.csv').open() as stream:
        sources = {r['name']: r for r in csv.DictReader(stream)}
    with (HERE/'vlass.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        src = sources[row['name']]
        query = urlencode(dict(ID=row['uri'], CIRCLE=f"{src['ra_deg']} {src['dec_deg']} 0.01"))
        with urlopen('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync?'+query,
                     timeout=90) as response:
            result = measure(response.read(300000), float(src['ra_deg']), float(src['dec_deg']))
        print(row['name'], result)
        assert all(result[k] == row[k] for k in result), 'Archive data or result changed'


if __name__ == '__main__':
    main()
