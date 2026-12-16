"""Optional reconstruction of the reduced photometry from pinned archive products.

Usage: python3 -I -B derive.py ztf_lc.csv 0056.fits 0083.fits
Writes into an empty working directory. The verifier needs no downloads.
"""
import csv
import hashlib
import math
from pathlib import Path
from statistics import median
import struct
import sys

SHA = {
    'ztf': '23653a0efb13b02ae88580cd5fd709b3309c4eeb7ae39ecb1871d9ed64877ddd',
    56: 'bf262c285f533472b00c443d811590eceeb80993cf69a5f663523473d924cadd',
    83: 'b05d61a1ef13fdbac56f22c4b99735775a95e1eef272f85f6fa447ff914e7625',
}


def header(data, i):
    keys = {}
    while i < len(data):
        card = data[i:i+80].decode('ascii')
        i += 80
        if card.startswith('END '):
            return keys, ((i+2879)//2880)*2880
        if card[8] == '=':
            keys[card[:8].strip()] = card[10:].split('/')[0].strip(" '")
    raise ValueError('Missing END')


def tess(data, sector):
    # Fixed layout only for the two products whose hashes are checked below.
    p, start = header(data, 0)
    h, pos = header(data, start)
    assert int(p['TICID']) == 2053969695 and int(p['SECTOR']) == sector
    assert h['TIMESYS'] == 'TDB' and int(h['BJDREFI']) == 2457000
    assert round(float(h['TIMEDEL'])*86400) == 120 and int(h['NAXIS1']) == 100
    assert [h['TTYPE'+str(i)] for i in (1,8,10)] == ['TIME','PDCSAP_FLUX','QUALITY']
    assert ''.join(h['TFORM'+str(i)] for i in range(1,11)) == 'DEJEEEEEEJ'
    rows = [struct.unpack_from('>d24xf4xi', data, pos+100*j) for j in range(int(h['NAXIS2']))]
    valid = lambda t,f,q: q == 0 and math.isfinite(t) and math.isfinite(f)
    med = median(f for t,f,q in rows if valid(t,f,q))
    print(sector, p['DATE-OBS'], len(rows), med, h['CROWDSAP'])
    with open(f's{sector}.csv', 'x') as out:
        out.write('btjd_1e-8d,relative_ppm\n')
        for t,f,q in rows:
            if valid(t,f,q):
                out.write(f'{round(t*1e8)},{round(1e6*(f/med-1))}\n')
            else:
                out.write(',quality\n' if q else ',nonfinite\n')


def ztf(data):
    rows = list(csv.DictReader(data.decode().splitlines()))
    assert len({r['expid'] for r in rows if int(r['catflags']) == 0}) == sum(
        int(r['catflags']) == 0 for r in rows)
    with open('ztf.csv','x') as out:
        out.write('oid,band,flags,hjd_minus_2459000_5,mjd,mmag_minus_17,err_mmag,east_as,north_as\n')
        for r in rows:
            oid,band,flags = r['oid'],r['filtercode'][1],int(r['catflags'])
            if flags:
                out.write(f'{oid},{band},{flags},,,,,,\n')
                continue
            t = float(r['hjd'])-2459000.5
            m = 1000*(float(r['mag'])-17)
            e = 1000*float(r['magerr'])
            x = 3600*(float(r['ra'])-347.68283357018)*math.cos(math.radians(26.87231864243))
            y = 3600*(float(r['dec'])-26.87231864243)
            out.write(f"{oid},{band},0,{t},{r['mjd']},{m:.7f},{e:.7f},{x:.7f},{y:.7f}\n")


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    for k, path in zip(SHA, sys.argv[1:]):
        blob = Path(path).read_bytes()
        if hashlib.sha256(blob).hexdigest() != SHA[k]:
            sys.exit(f'Unexpected SHA-256 for {k}')
        if k == 'ztf':
            ztf(blob)
        else:
            tess(blob, k)
