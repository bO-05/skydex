import numpy as np, pandas as pd, sys
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter,maximum_filter
from scipy.stats import median_abs_deviation as mad
def standard(d):
    return (d-np.nanmedian(d))/mad(d,axis=None,scale='normal',nan_policy='omit')
def get(r):
    # Local sky grids, positive east and north
    size=169 if r.mjd>=56800 else 251
    yy,xx=np.mgrid[-size:size+1,-size:size+1]
    u,v=xx*.262,yy*.262
    a=r.ra+u/(3600*np.cos(np.radians(r.dec)));d=r.dec+v/3600
    with fits.open(str(r.expnum)+'.fz',memmap=False) as f:
        head=f[0].header; c=next(h for h in f if h.header.get('CCDNUM')==r.ccdnum)
        assert int(head['EXPNUM'])==r.expnum and abs(float(head['MJD-OBS'])-r.mjd)<.0001 and abs(head['EXPTIME']-r.exptime)<1
        w=WCS(c.header)
        x,y=w.all_world2pix(a,d,0)
        print('exp',r.expnum,'pix',round(x[size,size]),round(y[size,size]),'ccd',r.ccdnum,'ZP',head.get('MAGZERO'),'FWHM',c.header.get('FWHM'))
        im=map_coordinates(np.nan_to_num(c.data.astype(float)),[y,x],order=3,cval=np.nan)
    sig=r.fwhm/2.355/.262
    valid=np.isfinite(im)
    im=np.nan_to_num(im-np.nanmedian(im))
    noise=mad(im[valid],scale='normal')
    refname='ref'+str(int(r.mjd))+'.fits'
    with fits.open(refname) as f:
        j=f[0].header['BANDS'].index(r.filter)
        x,y=WCS(f[0].header,naxis=2).all_world2pix(a,d,0)
        template=map_coordinates(np.nan_to_num(f[0].data[j].astype(float)),[y,x],order=3)
    # fit a low-order local matching kernel well outside the search region
    def sm(t):return gaussian_filter(template,t)
    B=[np.ones_like(u),u,v,template,sm(1),sm(1.8),sm(2.8),sm(5)]
    for t in [1.0,2.0]:
        m=sm(t)
        B.extend(np.gradient(m))
        B.append(np.gradient(np.gradient(m,axis=0),axis=1))
        B.append(np.gradient(np.gradient(m,axis=0),axis=0)-np.gradient(np.gradient(m,axis=1),axis=1))
    B=np.stack(B,axis=-1)
    allowed=valid&(np.hypot(xx,yy)>45)&(abs(xx)<size-15)&(abs(yy)<size-15)&(abs(im)<60*noise)
    mask=allowed
    for _ in range(3):
        model=B@np.linalg.lstsq(B[mask],im[mask],rcond=None)[0]
        diff=im-model
        mask=allowed&(abs(diff)<4*noise)
    def filt(x):
        m=gaussian_filter(x,sig)-gaussian_filter(x,11.)
        return (m-np.median(m[allowed]))/mad(m[allowed],scale='normal')
    return np.stack([filt(im),filt(diff),filt(model),im,model,diff])
def grid(row):
    out=Path('map'+str(row.expnum)+'.npy')
    if not out.exists():np.save(out,get(row))
    return np.load(out)
def region(m,row):
    R=m.shape[-1]//2
    y,x=np.mgrid[-R:R+1,-R:R+1]*.262
    c=np.cos(np.radians(row.angle));s=np.sin(np.radians(row.angle))
    if row.mjd<56800:return (abs(c*x+s*y)<(7.5 if row.mjd<56590 else 8.5))&(abs(-s*x+c*y)<1.4)
    return np.hypot(x,y)<=1.
def scan(rows):
    z=np.array([grid(row) for row in rows.itertuples()])
    model=standard(z[:,1].sum(0))
    R=len(model)//2
    k=region(model,rows.iloc[0]);i,j=np.unravel_index(np.argmax(np.where(k,model,-np.inf)),model.shape)
    print('group',int(rows.mjd.iloc[0]),'N',len(z),'at nominal',round(model[R,R],2),'peak',round(model[i,j],2),'offset',np.round(np.array([j-R,i-R])*.262,3))
    print('nominal raw,diff,ref',z[:,:3,R,R].round(2),'peak',z[:,:3,i,j].round(2))
    return model,z
if __name__=='__main__':
    q=pd.read_csv('pred.csv')
    for g,rows in q.groupby(q.mjd.astype(int)):
        rows=rows[rows.expnum.isin([int(t.stem) for t in Path().glob('*.fz')])]
        if len(rows):scan(rows)
