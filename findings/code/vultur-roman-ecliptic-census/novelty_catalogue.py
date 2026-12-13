import sys, json, re, glob
sys.path.insert(0,'<workspace>')
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
d=pd.read_csv('table.csv'); COSD=np.cos(np.radians(-19.93))
def nearest(ra,dec,label):
    ra=np.asarray(ra,float); dec=np.asarray(dec,float); ok=np.isfinite(ra)&np.isfinite(dec)
    if ok.sum()==0: d[label+'_sep']=np.nan; return
    tree=cKDTree(np.c_[ra[ok]*COSD,dec[ok]])
    dist,_=tree.query(np.c_[d.ra.values*COSD,d.dec.values]); d[label+'_sep']=dist*3600

# Skydex: parse coords from fetched 1083/ecliptic entries (frontmatter + tables)
pts=[]
for fn in glob.glob('roman-*.md'):
    txt=open(fn).read()
    for m in re.finditer(r'ra_deg:\s*([0-9.]+)\s*\n\s*dec_deg:\s*(-?[0-9.]+)',txt):
        pts.append((fn,float(m.group(1)),float(m.group(2))))
    # summary rows with ra/dec numbers near field centre
print('skydex frontmatter coords',pts)
near=[p for p in pts if abs(p[1]-303.12)<2 and abs(p[2]+19.93)<2]
print('near field',near)
nearest([p[1] for p in near],[p[2] for p in near],'skydex_entry')

from vizier_http import cone_query
CATS=[('vsx','B/vsx/vsx','Name,Type,Period,_RAJ2000,_DEJ2000'),
('gaia_eb','I/358/veb','Source,_RAJ2000,_DEJ2000'),
('gaia_rr','I/358/vrrlyr','Source,_RAJ2000,_DEJ2000'),
('gaia_lpv','I/358/vlpv','Source,_RAJ2000,_DEJ2000'),
('gaia_vclass','I/358/vclassre','Source,_RAJ2000,_DEJ2000,Class')]
log={}
for name,src,cols in CATS:
    try:
        t=cone_query(src,cols,303.1226,-19.9260,1800,max_rows=300000,pace=0.5)
        rc='_RAJ2000' if '_RAJ2000' in t.colnames else '_RA'; dc='_DEJ2000' if '_DEJ2000' in t.colnames else '_DE'
        ra=np.array(t[rc],float); dec=np.array(t[dc],float)
        labels=[]
        for col in ('Name','Type','Period','Class','Source'):
            if col in t.colnames: labels.append([str(x) for x in t[col]])
        lab=['/'.join(x) for x in zip(*labels)] if labels else ['hit']*len(t)
        if len(ra):
            tree=cKDTree(np.c_[ra*COSD,dec]); dist,idx=tree.query(np.c_[d.ra.values*COSD,d.dec.values])
            d[name+'_sep']=dist*3600; d[name+'_label']=[lab[i] if dist[k]*3600<5 else '' for k,i in enumerate(idx)]
        else:
            d[name+'_sep']=np.nan; d[name+'_label']=''
        log[name]=f'rows={len(t)}'; print(name,len(t),'hits<1.5',int((d[name+"_sep"]<1.5).sum()),flush=True)
    except Exception as e:
        log[name]=f'ERR {str(e)[:200]}'; d[name+'_sep']=np.nan; d[name+'_label']='QUERY_FAILED'; print(name,'ERR',e,flush=True)
cat_cols=[c+'_sep' for c,_,_ in CATS]
d['catalogue_min_sep']=d[cat_cols].min(axis=1); d['known']=d.catalogue_min_sep<1.5
d['skydex_known']=d.skydex_entry_sep<1.5
d.to_csv('ledger.csv',index=False); json.dump(log,open('catalogue_log.json','w'),indent=1)
print(d.groupby('class').agg(n=('event_id','size'),known=('known','sum'),skydex=('skydex_known','sum'),shallow=('shallow_clean','sum')))
