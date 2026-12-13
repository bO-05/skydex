import json, csv, numpy as np
from scipy.optimize import nnls
targets=json.load(open('targets_reduced.json')); sources=json.load(open('sources.json'))
z=np.load('cutouts.npz'); HALF=20
yy,xx=np.mgrid[-HALF:HALF+1,-HALF:HALF+1]; rr=np.hypot(xx,yy)
MASK=rr<=12; X,Y=xx[MASK],yy[MASK]
def design(srcs,fx,fy,sig=0.6):
    cols=[]
    for s in srcs:
        cx,cy=fx+s['dx'],fy+s['dy']
        cols.append(np.exp(-((X-cx)**2+(Y-cy)**2)/(2*sig**2))+0.08*np.exp(-((X-cx)**2+(Y-cy)**2)/(2*1.8**2)))
    cols.append(np.ones_like(X,dtype=float))
    return np.array(cols).T
def amps(ti,kind,srcs,sig=0.6):
    t=targets[ti]; arr=z[f'{ti}_{kind}'].astype(float); out=[]; resid=[]
    for e,cut in zip(t[kind],arr):
        fx=e['x']-round(e['x']); fy=e['y']-round(e['y'])
        D=design(srcs,fx,fy,sig); d=cut[MASK]
        ok=np.isfinite(d)
        # weights: sqrt variance approx bg + flux
        w=1/np.sqrt(np.clip(d,1,None)+4)
        a,_=nnls(D[ok]*w[ok,None],d[ok]*w[ok])
        out.append(a); resid.append(np.nanstd((d-D@a)[ok]))
    return np.array(out),np.array(resid)
rng=np.random.default_rng(7); rows=[]
for ti,t in enumerate(targets):
    srcs=sources[ti]; tix=[i for i,s in enumerate(srcs) if s['is_target']][0]
    # choose sigma by out resid
    best=None
    for sig in (0.5,0.6,0.7):
        ao,ro=amps(ti,'eout',srcs,sig)
        if best is None or np.median(ro)<best[0]: best=(np.median(ro),sig,ao,ro)
    _,sig,ao,ro=best; ai,ri=amps(ti,'ein',srcs,sig)
    # normalise per epoch by total neighbour+target amplitude? No: use median scale of bright neighbours if exist
    # scale factor per epoch from sources with flux_ratio>1 (excluding target), else 1
    bright=[i for i,s in enumerate(srcs) if not s['is_target'] and s['flux_ratio']>1]
    def norm(a):
        if not bright: return a
        ref=np.median(np.median(ao[:,bright],axis=0))
        scale=np.median(a[:,bright],axis=1)/ref
        return a/np.clip(scale,0.8,1.25)[:,None]
    ai_n,ao_n=norm(ai),norm(ao)
    def dip(a_in,a_out,j):
        mi,mo=np.median(a_in[:,j]),np.median(a_out[:,j])
        return 1-mi/mo if mo>0 else np.nan
    def dip_err(a_in,a_out,j):
        vals=[]
        for b in range(200):
            bi=a_in[rng.integers(0,len(a_in),len(a_in))]; bo=a_out[rng.integers(0,len(a_out),len(a_out))]
            vals.append(dip(bi,bo,j))
        return np.nanstd(vals)
    td=dip(ai_n,ao_n,tix); te=dip_err(ai_n,ao_n,tix)
    nb_info=[]
    for j,s in enumerate(srcs):
        if s['is_target']: continue
        d=dip(ai_n,ao_n,j); e=dip_err(ai_n,ao_n,j)
        # contribution to target catalogue dip approx: flux_ratio * neighbour dip / (1+sum overlap?) crude upper
        nb_info.append((j,s,d,e))
    # most significant neighbour dip weighted by capability
    nb_best=max(nb_info,key=lambda x: abs(x[2]/x[3])*min(x[1]['flux_ratio'],3)) if nb_info else None
    rows.append(dict(id=t['id'],sample=t['sample'],grade=t['grade'],det=t['det'],ra=t['ra'],dec=t['dec'],
        depth_cat=t['depth'],dur_h=t['dur_h'],n_src=len(srcs),psf_sig=sig,
        target_dip_pix=float(td),target_dip_err=float(te),target_dip_snr=float(td/te) if te>0 else np.nan,
        resid_out=float(np.median(ro)),resid_in=float(np.median(ri)),
        nb_best_sep=nb_best[1]['sep'] if nb_best else '',nb_best_flux_ratio=nb_best[1]['flux_ratio'] if nb_best else '',
        nb_best_dip=float(nb_best[2]) if nb_best else '',nb_best_dip_err=float(nb_best[3]) if nb_best else '',
        nb_best_dip_snr=float(nb_best[2]/nb_best[3]) if nb_best and nb_best[3]>0 else '',
        nb_max_contrib=float(max([s['flux_ratio']*d for _,s,d,e in nb_info],default=np.nan)) if nb_info else ''))
    print(t['sample'],t['id'],'cat',round(t['depth'],3),'pixdip',round(float(td),3),'+/-',round(float(te),3),
          'nb', (round(float(nb_best[2]),3),round(float(nb_best[1]['flux_ratio']),2)) if nb_best else None,flush=True)
with open('forced_raw.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('wrote',len(rows))
