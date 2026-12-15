"""Rebuild the two independent searches, joint fit, night test and phase bins.
Python 3.12, numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, astropy 8.0.3, requests 2.34.2.
Run without arguments to fetch public Gaia DR4 and ZTF data or pass the two
previously downloaded CSVs in that order. No external services receive results.
The 426-test family size is from the survey ledger, not inferred from this star.
"""
from pathlib import Path
from functools import lru_cache
import io,hashlib,sys,json,requests,zipfile
import numpy as np
import pandas as pd
from astropy.coordinates import EarthLocation,SkyCoord
from astropy.utils import iers
from astropy.time import Time
from astropy.timeseries import LombScargle
import astropy.units as u
from scipy.fft import fft
from scipy.signal import find_peaks
from scipy.linalg import qr
from scipy.stats import f as fdist,beta
from scipy.optimize import minimize_scalar

sid="4549377759636651264"
ref=2458500.
cfg=dict(min_af=5,reject_transit_bits=49152,min_visits=40,min_days=365,
         family_targets=3499,gaia_alpha=.025,ztf_alpha=.025,oversampling=5,
         frequency_min=1.,frequency_max=720.)
iers.conf.auto_download=False
site=EarthLocation.from_geodetic(-116.859,33.357,1706)
class Host:
    ra,dec,pmra,pmdec,ref_epoch=266.96503276050055,16.828509661519032,-2.1064645779004634,-23.069821555458322,2017.5

def fetch():
    if len(sys.argv)==3:
        return [Path(p).read_bytes() for p in sys.argv[1:]]
    if len(sys.argv)!=1:raise SystemExit("Expected either zero or two CSV paths")
    r=requests.get("https://gea.esac.esa.int/data-server/data",params=dict(
        ID=sid,RELEASE="Gaia DR4",FORMAT="csv",RETRIEVAL_TYPE="EPOCH_PHOTOMETRY",
        DATA_STRUCTURE="DATAMODEL_GAIA",USE_ZIP_ALWAYS="true",VALID_DATA="false"),timeout=300)
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as arc:
        name,=[n for n in arc.namelist() if n.lower().endswith(".csv")]
        g=arc.read(name)
    r=requests.get("https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+266.96503032+16.82848403+0.00103217&FORMAT=csv",timeout=600)
    r.raise_for_status()
    return g,r.content

# Original target CSV hashes. The original Gaia CSV was split from a batch.
# Identical archive measurements may have different serialization on re-fetch.
expected=['45cda2b31663894683ee0b813a2570c8bcb9af2deaf636c7c15354c068f1f1d4', '6f066291436a04d46b8d078c1cd3c4c95a88b010bdfabc10b01f7d4383563f66']
def normalize(sid):
    d=pd.read_csv(io.BytesIO(gaia_bytes),dtype={"source_id":str,"transit_id":str})
    assert set(d.source_id)=={sid} and d.transit_id.is_unique
    finite=np.isfinite(d.g_obs_time)&np.isfinite(d.g_flux)&np.isfinite(d.g_flux_error)
    d['reason']=np.select([~finite,d.g_flux_error<=0,d.g_n_obs.fillna(0)<cfg['min_af'],
        d.transit_proc_flags.isna(),(d.transit_proc_flags.fillna(0).astype(int)&cfg['reject_transit_bits'])!=0],
        ['nonfinite','bad_error','too_few_af','no_flags','centroid_or_attitude'],default='ok')
    t=Time(2455197.5,d.g_obs_time.fillna(0).to_numpy(),format='jd',scale='tcb').tdb
    d['jd1']=np.where(d.g_obs_time.isna(),np.nan,t.jd1)
    d['jd2']=np.where(d.g_obs_time.isna(),np.nan,t.jd2)
    scale=d.loc[d.reason=='ok','g_flux'].median()
    if not scale>0: raise ValueError('nonpositive or absent median')
    d['flux']=d.g_flux/scale-1
    d['sigma']=d.g_flux_error/scale
    d['survey']='Gaia DR4'
    d['band']='G'
    d['integration_s_approx']=4.4*d.g_n_obs
    d=d.sort_values(['jd1','jd2']).reset_index(drop=True)

    return d

def arrays(d):
    z=d.loc[d.reason=='ok']
    t=(z.jd1.to_numpy()-2457000)+z.jd2.to_numpy()
    if len(t)<cfg['min_visits'] or np.ptp(t)<cfg['min_days']: raise ValueError('insufficient visits or span')
    return t-t[0],z.flux.to_numpy(),z.sigma.to_numpy()

def gate(n,nfreq):
    # Fixed-grid beta(1,(n-3)/2) null under independent Gaussian errors.
    return -np.expm1(2*np.log(cfg['gaia_alpha']/cfg['family_targets']/nfreq)/(n-3))

def attenuation(d,f):
    # Approximate g_n_obs CCDs as consecutive ungated exposures.
    n=d.g_n_obs.to_numpy()
    u=f*4.85/86400
    return np.sinc(f*4.4/86400)*np.sinc(n*u)/np.sinc(u)

def select(sid):
    host=Host()
    d=pd.read_csv(io.BytesIO(ztf_bytes),dtype={'oid':str,'expid':str})
    if len(d)!=2484 or d.oid.nunique()!=5:
        raise ValueError("ZTF cone changed since DR24. Retrieve the original release.")
    epoch=Time(d.mjd.to_numpy(),format='mjd',scale='utc',location=site)
    dt=epoch.jyear-host.ref_epoch
    ra=host.ra+host.pmra*dt/3.6e6/np.cos(np.deg2rad(host.dec))
    dec=host.dec+host.pmdec*dt/3.6e6
    coord=SkyCoord(ra,dec,unit='deg')
    d['sep_arcsec']=coord.separation(SkyCoord(d.ra.to_numpy(),d.dec.to_numpy(),unit='deg')).arcsec
    d['oid_sep']=d.groupby('oid').sep_arcsec.transform('median')
    mid=epoch+d.exptime.to_numpy()/2*u.s
    bjd=mid.tdb+mid.light_travel_time(coord,'barycentric')
    d['jd1']=bjd.jd1;d['jd2']=bjd.jd2
    d['hjd_check_sec']=(d.hjd.to_numpy()-(mid+mid.light_travel_time(coord,'heliocentric')).utc.jd)*86400
    d['reason']=np.select([~np.isfinite(d.oid_sep)|(d.oid_sep>.8),~np.isfinite(d.sep_arcsec)|(d.sep_arcsec>1.5),
        ~np.isfinite(d.mag+d.magerr+d.exptime)|(d.magerr<=0)|(d.exptime<=0),d.catflags!=0,
        ~np.isfinite(d.hjd_check_sec)|(abs(d.hjd_check_sec)>.1)],
        ['offset_oid','offset_row','invalid','catflags','timing'],default='ok')
    ok=d[d.reason=='ok'].sort_values(['magerr','oid'])
    d.loc[ok[ok.duplicated('expid')].index,'reason']='duplicate'
    good=d[d.reason=='ok']
    scale=d.oid.map(good.groupby('oid').mag.median())
    d['flux']=10**(-.4*(d.mag-scale))
    d['sigma']=np.log(10)*.4*d.magerr*d.flux
    d['survey']='ZTF IRSA'
    d=d.sort_values('mjd')

    print("ZTF input cuts",d.reason.value_counts().to_dict())
    d=d[(d.reason=='ok')&d.filtercode.isin(['zg','zr','zi'])].copy()
    d=d[d.groupby('oid').oid.transform('size')>=10]
    d=d[d.groupby('filtercode').oid.transform('size')>=40].copy()
    d['t']=(d.jd1-2457000)+d.jd2
    d.t-=d.t.min()
    if len(d)<100 or d.t.max()<365: raise ValueError('insufficient')
    return d

@lru_cache(2)
def kernel(n,width=16):
    beta=np.pi*np.sqrt((.75*width)**2-.8)
    k=np.arange(n)-n//2
    u=np.sqrt(beta**2-(np.pi*width*k/(2*n))**2)
    return beta,k%(2*n),u/(width*np.sinh(u))

def transform(t,v,f0,df,n,width=16):
    beta,bins,corr=kernel(n,width)
    x=t*(df*2*n)
    j=np.floor(x).astype(int)[:,None]+np.arange(1-width//2,width//2+1)
    w=np.i0(beta*np.sqrt(np.maximum(0,1-(2*(x[:,None]-j)/width)**2)))
    b=(j%(2*n)).ravel()
    v=v*np.exp(-2j*np.pi*(f0+df*(n//2))*t)
    z=np.zeros(2*n,complex)
    np.add.at(z,b,(v[:,None]*w).ravel())
    return fft(z,overwrite_x=True)[bins]*corr

def scan(t,y,e,lo=1.,hi=720.,oversample=5,block=131072):
    t=np.asarray(t)-np.min(t)
    df=1/(oversample*np.ptp(t))
    w=1/np.square(e)
    w=w/w.sum()
    y=y-np.dot(w,y)
    var=np.dot(w,y*y)
    if not var>0: raise ValueError('constant flux')
    n=int((hi-lo)/df)+1
    peaks=[]
    for start in range(0,n,block):
        f0=lo+start*df
        a=transform(t,w,f0,df,block)
        b=transform(t,w,2*f0,2*df,block)
        c=transform(t,w*y,f0,df,block)
        cc=.5*(1+b.real)-a.real**2
        ss=.5*(1-b.real)-a.imag**2
        cs=.5*b.imag-a.real*a.imag
        power=(ss*c.real**2+cc*c.imag**2-2*cs*c.real*c.imag)/((cc*ss-cs**2)*var)
        power=power[:n-start]
        idx=find_peaks(np.r_[-np.inf,power,-np.inf])[0]-1
        k=idx[np.argsort(power[idx])[-40:]]
        peaks.extend(zip(power[k],f0+df*k))
    return sorted(peaks,reverse=True),df,n

def prepare(d):
    groups=[]
    chi=0.
    for band,g in d.groupby('filtercode'):
        t=g.t.to_numpy(); e=g.sigma.to_numpy(); y=g.flux.to_numpy().copy()
        w=e**-2
        pieces=[]
        for oid in g.oid.unique():
            mask=g.oid.to_numpy()==oid
            y[mask]-=np.average(y[mask],weights=w[mask])
            pieces.append((t[mask],w[mask]))
        chi+=np.dot(w,y*y)
        groups.append((t,w,y,pieces))
    return groups,chi

def periodogram(groups,chi,start,df,block):
    improve=np.zeros(block)
    for t,w,y,pieces in groups:
        b=transform(t,w,2*start,2*df,block)
        cc=.5*(w.sum()+b.real)
        ss=.5*(w.sum()-b.real)
        cs=.5*b.imag
        for x,v in pieces:
            a=transform(x,v,start,df,block)
            cc-=a.real**2/v.sum()
            ss-=a.imag**2/v.sum()
            cs-=a.real*a.imag/v.sum()
        c=transform(t,w*y,start,df,block)
        det=cc*ss-cs*cs
        if np.any(det<=0): raise ValueError('singular')
        improve+=(ss*c.real**2+cc*c.imag**2-2*cs*c.real*c.imag)/det
    return improve/chi

def direct(d):
    t=d.t.to_numpy()
    e=d.sigma.to_numpy()
    y=d.flux.to_numpy()/e
    x=pd.get_dummies(d.oid,dtype=float).to_numpy()/e[:,None]
    bands=pd.get_dummies(d.filtercode,dtype=float).to_numpy()/e[:,None]
    duration=d.exptime.to_numpy()/86400
    def chi(a):
        coef=np.linalg.lstsq(a,y,rcond=None)[0]
        return np.sum((y-a@coef)**2)
    null=chi(x)
    def power(f,integrate=True):
        angle=2*np.pi*f*t
        z=bands*np.sinc(f*duration[:,None]) if integrate else bands
        return 1-chi(np.column_stack([x,z*np.cos(angle[:,None]),z*np.sin(angle[:,None])]))/null
    return power

def run(sid):

    d=select(sid)
    groups,chi=prepare(d)
    span=d.t.max()
    df=1/(cfg['oversampling']*span)
    n=int(719/df)+1
    rank=2*len(groups)
    residual=len(d)-d.oid.nunique()-rank
    limit=beta.isf(cfg['ztf_alpha']/cfg['family_targets']/n,rank/2,residual/2)
    block=131072
    peaks=[]
    for start in range(0,n,block):
        f=1+start*df
        p=periodogram(groups,chi,f,df,block)[:n-start]
        k=find_peaks(np.r_[-np.inf,p,-np.inf])[0]-1
        k=k[np.argsort(p[k])[-40:]]
        peaks.extend(zip(p[k],f+df*k))
    peaks.sort(reverse=True)
    power=direct(d)
    fits=[]
    for p,f in peaks:
        if any(abs(f-m['frequency'])<1/span for m in fits): continue
        assert abs(power(f,False)-p)<1e-7
        opt=minimize_scalar(lambda x:-power(f+x),bounds=(max(-df,1-f),min(df,720-f)),method='bounded',options={'xatol':1e-12})
        fr=f+opt.x
        fits.append(dict(frequency=fr,period_min=1440/fr,power=-opt.fun,grid_power=p,grid_frequency=f,delta_chi2=-opt.fun*chi))
        if len(fits)>=30 and p<limit: break

    return pd.DataFrame(fits).sort_values("power",ascending=False),n,limit,peaks[0][0]

def search_gaia(sid):
    t,y,e=arrays(normalize(sid))
    n=len(t);base=np.ptp(t)
    ls=LombScargle(t,y,e)
    raw,df,nfreq=scan(t,y,e,lo=cfg['frequency_min'],hi=cfg['frequency_max'],oversample=cfg['oversampling'])
    limit=gate(n,nfreq)
    chi=np.sum(((y-np.average(y,weights=e**-2))/e)**2)

    fits=[]
    for p,f in raw:
        if any(abs(f-r['frequency'])<1/base for r in fits): continue
        res=minimize_scalar(lambda z:-ls.power(f+z,method='cython'),bounds=(max(-df,1-f),min(df,720-f)),method='bounded',options={'xatol':1e-12})
        fr=f+res.x
        fits.append(dict(frequency=fr,period_min=1440/fr,grid_frequency=f,grid_power=p,power=-res.fun,
            delta_chi2=-res.fun*chi,amplitude=np.linalg.norm(ls.model_parameters(fr)[1:])))
        if len(fits)>=30 and p<limit: break
    ranked=pd.DataFrame(fits).sort_values('power',ascending=False)

    return ranked,nfreq,limit,raw[0][0]

def check(t,y,e,offsets,bands,groups,freq,atten,seed,reps=19999):
    phase=2*np.pi*freq*t
    nuisance=pd.get_dummies(offsets,dtype=float).to_numpy()/e[:,None]
    filters=pd.get_dummies(bands,dtype=float).to_numpy()*atten[:,None]/e[:,None]
    basis=np.column_stack([filters*np.cos(phase[:,None]),filters*np.sin(phase[:,None])])
    q,_=qr(nuisance,mode='economic')
    y0=y/e-q@(q.T@(y/e))
    residual=basis-q@(q.T@basis)
    if np.linalg.matrix_rank(residual)<basis.shape[1]:raise ValueError('singular period')
    v,R=qr(residual,mode='economic')
    coef=np.linalg.solve(R,v.T@y0)
    k=basis.shape[1]
    null=y0@y0
    improvement=np.sum((v.T@y0)**2)
    df=len(y)-nuisance.shape[1]-k
    nominal=fdist.sf(improvement*df/(k*(null-improvement)),k,df)
    # Under block sign symmetry of errors, flip residuals from the null
    # fit jointly within observing blocks. This is approximate for fitted offsets.
    inv=np.unique(groups,return_inverse=True)[1]
    weights=np.zeros((inv.max()+1,k))
    np.add.at(weights,inv,v*y0[:,None])
    assert np.isclose(np.square(weights.sum(axis=0)).sum(),improvement)
    rng=np.random.default_rng(seed)
    extreme=0
    for i in range(0,reps,512):
        signs=2.*rng.integers(2,size=(min(512,reps-i),len(weights)),dtype=np.int8)-1
        extreme+=np.sum(np.square(signs@weights).sum(axis=1)>=improvement)
    power_by_block=np.square(weights).sum(axis=1)
    return dict(frequency=freq,period_min=1440/freq,n=len(y),blocks=len(weights),null_chi2=null,delta_chi2=improvement,
                df=df,nominal_p=nominal,permutations=reps,extreme=extreme,block_p=(1+extreme)/(1+reps),
                max_block_share=power_by_block.max()/power_by_block.sum(),
                amplitudes=','.join(f'{a:.7g}' for a in np.hypot(*coef.reshape(2,-1))))

def samples():
    g=normalize(sid)
    g=g[g.reason=='ok'].copy()
    g['filtercode']='G'
    g['oid']='Gaia'
    g['block']=np.cumsum(np.r_[0,np.diff(g.jd1+g.jd2)>.25])-100000
    z=select(sid)
    z['block']=np.floor(z.mjd-.8)
    q=pd.concat([g,z],ignore_index=True)
    q['time']=(q.jd1-ref)+q.jd2
    return q
def design(d,f,harmonics=(1,)):
    a=pd.get_dummies(d.oid,dtype=float).to_numpy()
    b=pd.get_dummies(d.filtercode,dtype=float).to_numpy()
    G=d.filtercode.eq('G').values
    parts=[a]
    for m in harmonics:
        arg=2*np.pi*m*f*d.time.to_numpy()
        h=np.sinc(m*f*d.exptime.fillna(0).to_numpy()/86400)
        h[G]=attenuation(d[G],m*f)
        parts.extend([b*(h*np.cos(arg))[:,None],b*(h*np.sin(arg))[:,None]])
    return np.column_stack(parts)
def fit(d,f,harmonics=(1,)):
    X=design(d,f,harmonics)
    e=d.sigma.to_numpy()
    A=X/e[:,None]
    y=d.flux.to_numpy()/e
    c=np.linalg.lstsq(A,y,rcond=None)[0]
    err=y-A@c
    return err@err,c,A,err
def optimize(d,f0):
    res=minimize_scalar(lambda z:fit(d,f0+z*1e-4)[0],bounds=(-1,1),method='bounded',options={'xatol':1e-8})
    f=f0+res.x*1e-4
    chi,c,A,err=fit(d,f)
    step=1e-9
    diff=(design(d,f+step)-design(d,f-step))@c/(2*step*d.sigma.to_numpy())
    J=np.column_stack([A,diff])
    infl=np.linalg.pinv(J)[-1]*err
    groups=np.unique(d.block,return_inverse=True)[1]
    clusters=np.bincount(groups,weights=infl)
    sigma=np.linalg.norm(clusters)*np.sqrt(len(clusters)/(len(clusters)-1)*(len(err)-1)/(len(err)-len(c)-1))
    return dict(frequency=f,period_min=1440/f,local_se_min=1440*sigma/f**2,chi2=chi,dof=len(d)-len(c)-1,
        add_subharmonic=chi-fit(d,f,[.5,1])[0],add_harmonic=chi-fit(d,f,[1,2])[0])


def main():
    global gaia_bytes,ztf_bytes
    gaia_bytes,ztf_bytes=fetch()
    for data,digest in zip((gaia_bytes,ztf_bytes),expected):
        actual=hashlib.sha256(data).hexdigest()
        print("Input",actual,"original serialization",actual==digest)
    gaia,ng,cg,pg=search_gaia(sid)
    ztf,nz,cz,pz=run(sid)
    for survey,modes,n,cut,power in [('Gaia',gaia,ng,cg,pg),('ZTF',ztf,nz,cz,pz)]:
        print(survey,"grid count, threshold, maximum",n,cut,power)
        print(modes.head(5).to_string(index=False))
    q=samples()
    g=q[q.filtercode=='G']
    z=q[q.filtercode!='G']
    assert len(g)==123 and len(z)==2348
    f0=float(gaia.frequency.iloc[0])
    print("ZTF chi-square difference for second Gaia mode",fit(z,gaia.frequency.iloc[1])[0]-fit(z,f0)[0])
    seed=int(hashlib.sha256(f"fixed-v1:{sid}:ztf:{f0:.14g}".encode()).hexdigest()[:16],16)
    test=check(z.t.to_numpy(),z.flux.to_numpy(),z.sigma.to_numpy(),z.oid,z.filtercode,
               z.block.to_numpy(),f0,np.sinc(f0*z.exptime.to_numpy()/86400),seed,99999)
    print("ZTF at Gaia peak",test,"Bonferroni upper bound on Holm p",min(1,426*test["block_p"]))
    sets={'joint':q,'G':g,'ztf':z,'offset_under_0.5':z[z.sep_arcsec<.5],
        'primary_field':z[z.field==587],'alternate_field':z[z.field!=587]}
    for label,d in [('G',g),('ztf',z)]:
        _,c,A,err=fit(d,f0)
        score=A[:,-2*d.filtercode.nunique():]*(d.flux.to_numpy()/d.sigma.to_numpy()-A[:,:d.oid.nunique()]@c[:d.oid.nunique()])[:,None]
        grp=pd.DataFrame(score,index=d.block).groupby(level=0).sum()
        top=grp.index[np.argsort(np.linalg.norm(grp,axis=1))[-3:]]
        sets[label+'_drop3blocks']=d[~d.block.isin(top)]
        sets[label+'_early']=d[d.time<d.time.median()]
        sets[label+'_late']=d[d.time>=d.time.median()]
    summary=pd.DataFrame([dict(sample=k,n=len(v),**optimize(v,f0)) for k,v in sets.items()])

    print(summary.to_string(index=False))
    f=summary.frequency.iloc[0]
    diagnostics=[]
    plot={}
    for label,d in sets.items():
        chi,c,A,err=fit(d,f)
        h=np.linalg.pinv(A)*err
        blocks=np.unique(d.block,return_inverse=True)[1]
        B=np.zeros((blocks.max()+1,len(c)))
        np.add.at(B,blocks,h.T)
        cov=B.T@B
        bands=sorted(d.filtercode.unique())
        for j,key in enumerate(bands):
            n=d.oid.nunique()
            pos=[n+j,n+len(bands)+j]
            beta=c[pos]
            C=cov[np.ix_(pos,pos)]
            amp=np.linalg.norm(beta)
            phase=np.arctan2(beta[1],beta[0])/(2*np.pi)
            grad=np.array([-beta[1],beta[0]])/(2*np.pi*amp**2)
            diagnostics.append(dict(subset=label,band=key,n=d.filtercode.eq(key).sum(),semiamp=amp,
                amp_se=np.sqrt(beta@C@beta)/amp,phase=phase,phase_se=np.sqrt(grad@C@grad)))
            if label!='joint':continue

            loc=d.filtercode.eq(key).values
            offset=(A[:,:n]@c[:n])*d.sigma.to_numpy()
            y=(d.flux.to_numpy()-offset)[loc]
            e=d.sigma.to_numpy()[loc]
            t=d.time.to_numpy()[loc]
            bins=int(12 if key in ('G','zi') else 20)
            phase0=t*f%1
            centers=[]
            for i in range(bins):
                mask=np.floor(bins*phase0)==i
                if mask.sum()<2:continue
                u=y[mask]
                w=e[mask]**-2
                m=np.average(u,weights=w)
                se=np.sqrt(max(1,np.sum(w*(u-m)**2)/(len(w)-1))/w.sum())
                centers.append((np.average(phase0[mask],weights=w),m,se))

            plot[key]=[[float(x),float(100*m),float(100*se)] for x,m,se in centers]
    print(pd.DataFrame(diagnostics).to_string(index=False))
    print("PHASE_BINS",json.dumps(plot))

if __name__=="__main__":
    main()
