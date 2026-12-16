from pathlib import Path
import numpy as np,io,zipfile
from astropy.io import fits
for s in [107,110]:
 with zipfile.ZipFile(Path('cutouts')/f'{s}.zip') as z, fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h:
  a=h[1].data
  header=h[2].header
  ok=(a['QUALITY']==0)&np.isfinite(a['TIME'])&np.isfinite(a['FLUX']).all((1,2))
  t=a['TIME'][ok]-1449.0856-73.06531*(39+(s==110))+18.14
  im=a['FLUX'][ok].astype(float)
 ref=np.median(im[abs(t)>1.5],axis=0)
 y,x=np.indices(ref.shape)
 design=np.stack([ref,np.ones_like(ref),x,y,*np.gradient(ref)],axis=-1).reshape(-1,6)
 f=im.reshape(len(t),-1)@np.linalg.pinv(design)[0]
 def trial(tc):
  u=t-tc
  sel=abs(u)<1.4
  u=u[sel]
  if min(np.histogram(u,np.arange(-1.4,1.41,.2))[0])<45:return np.nan,np.nan
  # Symmetric smooth dip, unit central depth, full width one day
  shape=np.cos(np.pi*u.clip(-.5,.5))**2
  a,b,c,d=np.linalg.lstsq(np.array([np.ones_like(u),u,u*u,-shape]).T,f[sel],rcond=None)[0]
  return d/a,c
 tests=np.array([trial(tc)[0] for tc in np.arange(np.ceil(min(t)),max(t),.1) if abs(tc)>2])
 best=max((trial(tc)[0],tc) for tc in np.arange(-.1,.101,.001))
 print(s,'fixed, best(depth, dt), control N max rms',trial(0)[0],best,np.isfinite(tests).sum(),np.nanmax(tests),np.nanstd(tests))
 from astropy.wcs import WCS
 u,v=WCS(header).all_world2pix(84.2009361823,-23.7214835749,0)
 rad=np.hypot(x-u,y-v)
 sky=np.median(im[:,rad>2.7],1)
 aperture=im[:,rad<1.45].sum(1)-sky*(rad<1.45).sum()
 ap=aperture/np.median(aperture)
 projected=f
 f=ap
 print('aperture fitted',trial(0),trial(6.7))
 g=abs(t-6.7)<1.4
 print('range',ap[g].min(),ap[g].max(),t[g][ap[g].argmax()])
 print('extreme times',t[g][ap[g]<.9])
 bad=abs(ap-1)>.1
 print('excluded at',t[bad][:15],bad.sum())
 t=t[~bad]
 for f in [projected[~bad],ap[~bad]]:
  tests=np.array([trial(tc)[0] for tc in np.arange(np.ceil(min(t)),max(t),.1) if abs(tc)>2])
  print('trimmed depth, N, max, std',trial(0)[0],np.isfinite(tests).sum(),np.nanmax(tests),np.nanstd(tests))
