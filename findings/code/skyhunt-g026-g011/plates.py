"""Measure G026 in preselected SDSS frames. Work offline with raw frames named in frames.json."""
from pathlib import Path
import json, sys, hashlib, warnings
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import least_squares
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from PIL import Image
warnings.simplefilter("ignore",FITSFixedWarning)
def mad(a):
    return np.median(abs(a-np.median(a)))*1.4826
def dra(a,b):
    return ((a-b+180.)%360.)-180.
def measure(z,center):
    file=Path(z['file'])
    if hashlib.sha256(file.read_bytes()).hexdigest()!=z['sha256']:
        raise ValueError('Changed frame '+file.name)
    h=fits.getheader(file)
    raw=fits.getdata(file).astype(float)
    w=WCS(h)
    ra,dec=z['ra'],z['dec']
    x,y=map(float,w.all_world2pix(ra,dec,0))
    # 21 x 21 pixels, soft-L1 fit with a constant sky, Gaussian PSF and 4 pixel search bound.
    ix,iy=round(x),round(y)
    r=10
    if min(ix,iy)<r or ix+r>=raw.shape[1] or iy+r>=raw.shape[0]:
        raise ValueError("Centroid window crosses edge of "+file.name)
    arr=raw[iy-r:iy+r+1,ix-r:ix+r+1]
    yy,xx=np.mgrid[-r:r+1,-r:r+1];yy=yy+iy-y;xx=xx+ix-x
    noise=mad(arr)
    def objective(v):
        base,amp,m,n,s=v
        return ((base+amp*np.exp(-.5*((xx-m)**2+(yy-n)**2)/s**2)-arr)/noise).flatten()
    fit=least_squares(objective,[np.median(arr),np.max(arr)-np.median(arr),0,0,1.8],loss="soft_l1",f_scale=2,bounds=([-np.inf,0,-4,-4,.8],[np.inf,np.inf,4,4,4]))
    if not fit.success:raise ValueError('Fit failed')
    _,_,dx,dy,s=fit.x
    a,d=map(float,w.all_pix2world(x+dx,y+dy,0))
    cosd=np.cos(np.deg2rad(dec))
    east=dra(a,ra)*3600*cosd
    north=(d-dec)*3600
    n=448
    width=42
    # Reproject onto one shared field per night. North up, east left. Markers are supplied separately.
    v,u=np.indices((n,n),dtype=float)+.5
    cx,cy=center
    u,v=w.all_world2pix(cx+(n/2-u)*width/n/3600/cosd,cy+(n/2-v)*width/n/3600,0)
    lo=np.floor([u.min(),v.min()]).astype(int)-8
    hi=np.ceil([u.max(),v.max()]).astype(int)+8
    if np.any(lo<0) or np.any(hi>raw.shape[::-1]):raise ValueError('Cutout over edge')
    crop=raw[lo[1]:hi[1],lo[0]:hi[0]]
    layer=map_coordinates(gaussian_filter(crop,.85),[v-lo[1],u-lo[0]],order=3)
    norm=(layer-np.median(layer))/mad(layer)
    lum=np.clip(.20+.265*np.arcsinh(norm*.52),0,1.)
    plate=f"sdss-{z['run']}-{z['band']}.webp"
    Image.fromarray((255*lum).astype('uint8')).save(plate,quality=87,method=6)
    return dict(**z,plate=plate,x=x,y=y,crosshair=[.5-dra(ra,cx)*3600*cosd/width,.5-(dec-cy)*3600/width],east_arcsec=east,north_arcsec=north,fwhm_arcsec=s*.396*2.355)
if __name__=='__main__':
    src=json.loads(Path("frames.json").read_text())
    out=[]
    for run in sorted(set(z['run'] for z in src)):
        rows=[z for z in src if z['run']==run]
        assert [z['band'] for z in rows]==['r','i','g']
        center=(rows[0]['ra'],rows[0]['dec'])
        block=[measure(z,center) for z in rows]
        a,b=block[0],block[-1]
        pred=np.array([dra(b['ra'],a['ra'])*np.cos(np.deg2rad(a['dec'])),b['dec']-a['dec']])*3600
        meas=pred+np.array([b[c]-a[c] for c in ('east_arcsec','north_arcsec')])
        print(run, 'predicted',pred,np.linalg.norm(pred),'measured',meas,np.linalg.norm(meas),'difference',np.linalg.norm(meas-pred))
        out.extend(block)
    Path('centroids.json').write_text(json.dumps(out,indent=2)+'\n')
