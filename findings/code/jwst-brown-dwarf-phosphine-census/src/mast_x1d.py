from astroquery.mast import Observations
import pandas as pd, warnings, numpy as np
warnings.filterwarnings('ignore')
d=pd.read_csv('data/mast_bd_programs_raw.csv',dtype={'proposal_id':str})
d=d[d.filters.isin(['CLEAR;PRISM','F290LP;G395H','F290LP;G395M'])&(d.dataRights=='PUBLIC')&~d.proposal_id.isin(['4233','2565','2327'])]
print(len(d))
obs=Observations.query_criteria(obs_collection='JWST',obs_id=list(d.obs_id))
prods=Observations.get_product_list(obs)
p=prods.to_pandas()
p=p[p.productFilename.str.endswith('_x1d.fits')&(p.calib_level==3)]
print(len(p), p['size'].sum()/1e6,'MB')
p.to_csv('data/x1d_products.csv',index=False)
