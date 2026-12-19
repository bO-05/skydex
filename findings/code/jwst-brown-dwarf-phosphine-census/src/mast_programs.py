from astroquery.mast import Observations
import pandas as pd, warnings
warnings.filterwarnings('ignore')
cols=['obs_id','proposal_id','target_name','target_classification','instrument_name','filters','s_ra','s_dec','t_min','dataRights','calib_level']
progs=['2302','2124','4668','1189','1230','2327','4084','8441','3558','5814','3670','4539','5118','6084','7793','2288','3486','4524','1250','2473','3762','4233','2565']
out=[]
for p in progs:
    t=Observations.query_criteria(obs_collection='JWST',proposal_id=p,instrument_name='NIRSPEC*',calib_level=3)
    if len(t):
        d=t[cols].to_pandas(); out.append(d)
        print(p,len(d),d.target_name.nunique(),sorted(d.filters.unique()))
    else: print(p,0)
df=pd.concat(out); df.to_csv('data/mast_bd_programs_raw.csv',index=False)
