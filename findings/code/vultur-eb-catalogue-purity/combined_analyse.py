import pandas as pd, numpy as np, math
base='./results/'
p=pd.read_csv(base+'purity_psf/psf.csv'); s=pd.read_csv(base+'purity_psf/psf_shift.csv')
kt=pd.read_csv(base+'kostov_purity/table.csv'); it=pd.read_csv(base+'ijspeert_purity/table.csv')
rows=[]
for _,r in kt.iterrows():
    sub=p[(p.group=='unvetted')&(p.stratum==r.stratum)] if r.stratum!='validated-control' else p[p.group=='validated']
    clean=int((sub.psf_verdict=='PSF-CLEAN').sum()); off=int((sub.psf_verdict=='PSF-OFFSET-FLAG').sum())
    rows.append(dict(catalogue='Kostov-unvetted' if r.stratum!='validated-control' else 'Kostov-validated-control',
      stratum=r.stratum,population=r.population,sampled=r.sampled,measurable=r.measurable,credible=r.credible,
      purity_credible=r.purity_measurable,psf_tested=len(sub),psf_clean=clean,psf_offset=off,
      psf_other=len(sub)-clean-off,clean_frac_of_credible=clean/len(sub) if len(sub) else np.nan,
      localised_purity_raw=r.purity_measurable*clean/len(sub) if len(sub) else np.nan))
for _,r in it.iterrows():
    rows.append(dict(catalogue='IJspeert',stratum=r.stratum,population=r.population,sampled=r.sampled,
      measurable=r.measurable,credible=r.credible,purity_credible=r.purity,psf_tested=r.psf_tested,
      psf_clean=r.psf_clean,psf_offset=r.psf_offset,psf_other=r.psf_inconclusive,
      clean_frac_of_credible=r.psf_clean/r.psf_tested,localised_purity_raw=r.localised_purity_est))
df=pd.DataFrame(rows); df.to_csv(base+'purity_psf/table.csv',index=False)
k=df[df.catalogue=='Kostov-unvetted']
print(df.to_string())
print('Kostov pop-weighted localised raw', (k.population*k.localised_purity_raw).sum()/k.population.sum())
i=df[df.catalogue=='IJspeert']
print('IJspeert pop-weighted localised raw', (i.population*i.localised_purity_raw).sum()/i.population.sum())
print('shift clean', s.groupby('group').apply(lambda x:(x.psf_verdict=='PSF-CLEAN').sum()))
assert len(p)==173 and p.tic.is_unique and len(s)==173
print('recount ok', p.groupby(['group','psf_verdict']).size().to_dict())
