import glob, numpy as np, pandas as pd
from astropy.io import fits
rows=[]
for f in sorted(glob.glob('data/x1d/*.fits')):
    h=fits.open(f)
    H=h[0].header
    for ext in h[1:]:
        if ext.name!='EXTRACT1D': continue
        d=ext.data; w=d['WAVELENGTH']; fl=d['FLUX']; e=d['FLUX_ERROR']
        m=(w>4.1)&(w<4.4)&np.isfinite(fl)&np.isfinite(e)&(e>0)
        rows.append(dict(file=f.split('/')[-1],prog=H.get('PROGRAM'),target=H.get('TARGPROP'),grating=H.get('GRATING'),exptype=H.get('EXP_TYPE'),
           ra=H.get('TARG_RA'),dec=H.get('TARG_DEC'),slit=ext.header.get('SLTNAME',H.get('FXD_SLIT')),src=ext.header.get('SOURCE_ID'),
           wmin=np.nanmin(w),wmax=np.nanmax(w),n44=m.sum(),snr44=np.nanmedian(fl[m]/e[m]) if m.sum() else np.nan,
           texp=H.get('EFFEXPTM'),date=H.get('DATE-OBS')))
df=pd.DataFrame(rows); df.to_csv('data/inventory.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
print(df[['file','target','grating','exptype','slit','wmin','wmax','n44','snr44']].to_string())
