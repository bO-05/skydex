"""From a clean copy, run python replay.py. Add --long for full integrations."""
from pathlib import Path
import subprocess, sys,os,shutil,hashlib,json,tempfile
here=Path(__file__).resolve().parent
os.chdir(here)
os.environ['MPLCONFIGDIR']=str(here/'mpl')
os.environ['OPENBLAS_NUM_THREADS']='1'
def run(p):
 print('Running',p,flush=True)
 subprocess.run([sys.executable,p+'.py'],check=True)
def get(r):
 path=Path(r['local'])
 other=Path('offline')/path
 if not path.exists():
    if other.exists():shutil.copyfile(other,path)
    elif 'slice' in r:
        a,b,c=r['slice']
        with subprocess.Popen(['curl','--fail','-sSL',r['url']],stdout=subprocess.PIPE) as p:
            try:
                raw=p.stdout.read(c)
                assert len(raw)==c
                path.write_bytes(raw[:a]+raw[b:c])
            finally:p.terminate()
    else:subprocess.run(['curl','--fail','-sSL',r['url'],'-o',str(path)],check=True)
 if hashlib.sha256(path.read_bytes()).hexdigest()!=r['sha256']:raise RuntimeError('Archive bytes changed for '+str(path)+'. Use the offline copy.')
for r in json.load(open('receipts.json')):get(r)
for r in json.load(open('receipts.json')):
 if r['local'].endswith('.fz'):
    Path('map'+Path(r['local']).stem+'.npy').unlink(missing_ok=True)
for p in ['verify','predict','linkage','quality','forced','controls','combined','support','middlecheck','check_other','future','view']:run(p)
if '--long' in sys.argv:
 for p in ['clones','resonance','dynamics_plot']:run(p)
