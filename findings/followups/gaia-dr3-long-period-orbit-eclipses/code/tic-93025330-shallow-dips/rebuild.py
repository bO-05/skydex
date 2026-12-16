"""Download TESSCut if missing. Write local photometry.csv for comparison."""
from pathlib import Path
import sys,zipfile,io,csv,subprocess,time
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
from analyze import predicted
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path('cutouts')
D.mkdir(exist_ok=True)
def get(s):
 p=D/f'{s}.zip'
 if not p.exists():
  n=7 if s in (107,110) else 9
  url=f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=84.2009361823&dec=-23.7214835749&y={n}&x={n}&units=px&sector={s}'
  tmp=p.with_suffix('.part')
  subprocess.run(['curl','-fsSL','--retry','2','--max-time','150',url,'-o',str(tmp)],check=True)
  assert zipfile.is_zipfile(tmp)
  tmp.replace(p);time.sleep(3)
 return p
def extract(s):
 with zipfile.ZipFile(get(s)) as z,fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h:
  assert int(h[0].header['SECTOR'])==s
  u,v=WCS(h[2].header).all_world2pix(84.2009361823,-23.7214835749,0)
  a=h[1].data;g=(a['QUALITY']==0)&np.isfinite(a['TIME'])&np.isfinite(a['FLUX']).all((1,2))
  f=a['FLUX'][g].astype(float);x=a['TIME'][g];step=h[1].header['TIMEDEL']
 y,j=np.indices(f.shape[1:]);rad=np.hypot(j-u,y-v)
 assert rad.min()<.8
 t=x-predicted(s)
 sky=f-np.median(f[:,rad>2.7],1)[:,None,None]
 ref=(abs(t)>.65)&(abs(t)<1.3)
 flux=sky[:,rad<1.45].sum(1);flux/=np.median(flux[ref])
 im=np.median(sky[ref],0)-np.median(sky[abs(t)<.2],0)
 w=np.maximum(im-.25*im.max(),0)
 print(s,'offset in pixels',np.hypot(np.average(j,weights=w)-u,np.average(y,weights=w)-v))
 bins=np.floor(t*48+.5)
 for k in range(-62,63):
  mask=bins==k
  if mask.sum()>=.55/(48*step):yield s,round(np.mean(x[mask]),8),round(np.mean(flux[mask]),8),int(mask.sum())
with open('photometry.csv','w') as f:
 w=csv.writer(f);w.writerow(['sector','btjd','flux','samples'])
 for s in [5,32,108,107,110]:w.writerows(extract(s))
