#!/usr/bin/env python3
"""Amended period-anchored gate v3 (disclosed in report/GATES amendment).
Scan phase (200 bins, bin means) at catalogue period x{0.5,1,2},
duration fractions {0.04,0.08,0.16}; best depth.
Credible: depth>1000ppm AND depth>5*derr AND n_in>=10.
No phase-control ratio: secondary/quadrature controls are invalid
for EB/EW (expected signal / continuous variation).
Null: same scan at catalogue period x1.37 and x0.71."""
import os,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT=f"{BASE}/results/asassn_purity"
NB=200
def scan(t,y,period):
    ph=((t/period)%1.0); idx=np.minimum((ph*NB).astype(int),NB-1)
    sums=np.bincount(idx,weights=y,minlength=NB); cnts=np.bincount(idx,minlength=NB).astype(float)
    scatter=1.4826*np.median(np.abs(y-np.median(y)))
    best=None
    s2=np.concatenate([sums,sums]); c2=np.concatenate([cnts,cnts])
    cs=np.concatenate([[0],np.cumsum(s2)]); cc=np.concatenate([[0],np.cumsum(c2)])
    total_s,total_c=sums.sum(),cnts.sum()
    for frac in (0.04,0.08,0.16):
        w=max(1,int(round(frac*NB)))
        in_s=cs[w:w+NB]-cs[:NB]; in_c=cc[w:w+NB]-cc[:NB]
        # out: bins with centre distance >2*half and <0.4 phase: approximate
        # by excluding w*2 bins centred on in-window from total
        ex_w=min(NB,int(round(2*frac*NB)))
        # exclusion window start offset so in-window centred
        off=(ex_w-w)//2
        ex_s=np.array([cs[i-off+ex_w]-cs[i-off] if i-off>=0 else cs[i-off+ex_w+NB]-cs[i-off+NB]
                       for i in range(NB)])
        ex_c=np.array([cc[i-off+ex_w]-cc[i-off] if i-off>=0 else cc[i-off+ex_w+NB]-cc[i-off+NB]
                       for i in range(NB)])
        out_s=total_s-ex_s; out_c=total_c-ex_c
        with np.errstate(invalid="ignore",divide="ignore"):
            depth=np.where((in_c>=10)&(out_c>=50),out_s/out_c-in_s/in_c,np.nan)
        if np.all(np.isnan(depth)): continue
        j=int(np.nanargmax(depth))
        cand=dict(depth=float(depth[j]),phase=float((j+w/2)/NB),frac=frac,
                  dur=float(frac*period),n_in=int(in_c[j]),
                  derr=float(scatter/np.sqrt(in_c[j])))
        if best is None or cand["depth"]>best["depth"]: best=cand
    return best

def evaluate(t,y,cat_period):
    cands=[]
    for mult in (1.0,0.5,2.0):
        P=cat_period*mult
        if P<0.2 or P>24: continue
        b=scan(t,y,P)
        if b: b.update(period=P,mult=mult); cands.append(b)
    if not cands: return None
    b=max(cands,key=lambda z:z["depth"])
    P=b["period"]; ph0=(t[0]/P)%1.0
    b["t0"]=float(t[0]+((b["phase"]-ph0)%1.0)*P)
    b["credible"]=bool(b["depth"]*1e6>1000 and b["depth"]>5*b["derr"] and b["n_in"]>=10)
    return b

if __name__=="__main__":
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls_merged.csv")
    ok=set(bls.loc[bls.status=="ok","tic"].astype(int)); rows=[]
    for _,r in samp.iterrows():
        tic=int(r.tic); path=f"{OUT}/qlp_cache/lc_{tic}.npz"
        if tic not in ok or not os.path.exists(path):
            rows.append(dict(tic=tic,status="no LC")); continue
        d=np.load(path); t,y=d["t"],d["y"]
        b=evaluate(t,y,float(r.cat_period_d))
        row=dict(tic=tic,status="ok",v3_period_d=b["period"],v3_mult=b["mult"],
                 v3_duration_d=b["dur"],v3_t0_btjd=b["t0"],v3_depth_ppm=b["depth"]*1e6,
                 v3_depth_err_ppm=b["derr"]*1e6,v3_n_in=b["n_in"],credible_v3=b["credible"])
        for tag,factor in (("shuffle1",1.37),("shuffle2",0.71)):
            bs=evaluate(t,y,float(r.cat_period_d)*factor)
            row[f"{tag}_credible"]=bool(bs and bs["credible"])
            row[f"{tag}_depth_ppm"]=bs["depth"]*1e6 if bs else np.nan
        rows.append(row); print(tic,row["credible_v3"],flush=True)
    pd.DataFrame(rows).sort_values("tic").to_csv(f"{OUT}/period_gate2.csv",index=False)
    print("done",len(rows))
