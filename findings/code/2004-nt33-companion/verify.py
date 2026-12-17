"""Run with the dependencies of the pinned NT33 repository installed."""
from pathlib import Path
import subprocess
import sys
import tempfile
import csv
import math

repo = Path(sys.argv[1]).resolve()
here = Path(__file__).parent
commit = '764471a006fbd9a38546cbc2867cccc9ee0664f5'
if subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()!=commit:
    raise ValueError('Check out the pinned snapshot first')
with tempfile.TemporaryDirectory() as folder:
    subprocess.run([sys.executable,str(repo/'analysis/run.py'),'--check','--out',folder],check=True)
    for name in ['positions.csv','exposures.csv','visits.csv']:
        if (Path(folder)/name).read_bytes() != (here/name).read_bytes():
            raise ValueError('Rebuilt values differ in '+name)
        print((here/name).read_text())
with (here/'positions.csv').open() as f:
    a,b=[r for r in csv.DictReader(f) if r['band']=='reference']
print('Direction difference (deg)',abs(float(a['pa_deg'])-float(b['pa_deg'])))
with (here/'visits.csv').open() as f:
    for r in csv.DictReader(f):
        for k in ['observed','fixed_sky']:
            print(r['utc'],k, math.hypot(float(r[k+'_east_mas']),float(r[k+'_north_mas']))/1000,'arcsec')
