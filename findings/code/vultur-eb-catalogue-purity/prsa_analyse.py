import pandas as pd,numpy as np,json,math
s=pd.read_csv('sample.csv'); b=pd.read_csv('bls.csv'); c=pd.read_csv('catalogue.csv')
p=pd.read_csv('psf.csv'); ps=pd.read_csv('psf_shift.csv')
pop=json.load(open('population.json'))
m=s.merge(b.drop(columns=['stratum','group','tmag']),on='tic',how='left')
m=m.merge(c,on='tic',how='left')
m=m.merge(p[['tic','psf_verdict','offset_px','amp_snr','sigma_px','sectors_used']],on='tic',how='left')
m=m.merge(ps[['tic','psf_verdict','offset_px']].rename(columns={'psf_verdict':'psf_shift_verdict','offset_px':'psf_shift_offset_px'}),on='tic',how='left')
ratio=m.period_d/m.cat_period_d
m['period_exact']=np.abs(ratio-1)<0.01
m['period_alias']=np.abs(ratio-0.5)<0.005
m['period_match']=m.period_exact|m.period_alias
m.to_csv('ledger.csv',index=False)
def wilson(k,n):
    if n==0: return (np.nan,np.nan)
    z=1.96; ph=k/n; den=1+z*z/n; cen=(ph+z*z/(2*n))/den
    half=z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/den
    return (cen-half,cen+half)
rows=[]
for strat,sub in sorted(m.groupby('stratum')):
    meas=sub[sub.status=='ok']; cred=meas[meas.credible==True]
    clean=(cred.psf_verdict=='PSF-CLEAN').sum(); lo,hi=wilson(len(cred),len(meas))
    rows.append(dict(stratum=strat,population=pop['population_by_stratum'][strat],sampled=len(sub),
        measurable=len(meas),credible=len(cred),purity=len(cred)/len(meas) if len(meas) else np.nan,
        ci_lo=lo,ci_hi=hi,psf_clean=int(clean),psf_tested=len(cred),
        psf_offset=int((cred.psf_verdict=='PSF-OFFSET-FLAG').sum()),
        psf_inconclusive=int((cred.psf_verdict=='INCONCLUSIVE').sum()),
        psf_noresult=int((cred.psf_verdict=='NO-RESULT').sum()),
        localised_purity=(len(cred)/len(meas))*(clean/len(cred)) if len(cred) and len(meas) else 0.0,
        period_match_credible=int(cred.period_match.sum())))
t=pd.DataFrame(rows); t.to_csv('table.csv',index=False)
w=sum(r.population*r.purity for r in t.itertuples())/t.population.sum()
wl=sum(r.population*r.localised_purity for r in t.itertuples())/t.population.sum()
print(t.to_string()); print('pop-weighted purity',w,'localised',wl)
print('measurable',(m.status=='ok').sum(),'credible',(m.credible==True).sum())
print('psf',p.psf_verdict.value_counts().to_dict(),'median offset',p.offset_px.median())
print('shift',ps.psf_verdict.value_counts().to_dict())
cred=m[m.credible==True]
print('period match cred',cred.period_match.sum(),'/',len(cred),'exact',cred.period_exact.sum(),'alias',cred.period_alias.sum())
ok=m[m.status=='ok']; print('period match all ok',ok.period_match.sum(),'/',len(ok))
print('by morph'); print(m.groupby('morph_bin').agg(n=('tic','count'),meas=('status',lambda x:(x=='ok').sum()),cred=('credible','sum'),match=('period_match','sum')))
print('vsx21',m.vsx_sep_arcsec.notna().sum(),'vsx3',(m.vsx_sep_arcsec<=3).sum(),'shuffle',m.vsx_shuffle_sep_arcsec.notna().sum(),'asassn21',m.asassn_sep_arcsec.notna().sum())
print('median depth cred ppm',cred.depth_ppm.median(),'noncred ok',ok[ok.credible!=True].depth_ppm.median())
print('noncred period match',(ok[ok.credible!=True].period_match).sum(),'/',(ok.credible!=True).sum())
# failure mode among non-credible period-matched
nc=ok[(ok.credible!=True)&(ok.period_match)]
print('noncred matched control/depth median ratio',(nc.control_max_ppm/nc.depth_ppm).median(),'n',len(nc))
json.dump({'pop_weighted_purity':w,'pop_weighted_localised':wl},open('summary.json','w'),indent=1)
