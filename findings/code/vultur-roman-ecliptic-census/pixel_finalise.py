import csv, statistics as st
forced=list(csv.DictReader(open('forced_raw.csv')))
diff={(r['sample'],r['id']):r for r in csv.DictReader(open('diff_centroid.csv'))}
nb={r['id']:r for r in csv.DictReader(open('neighbour_capability.csv'))}
rows=[]
for r in forced:
    d=diff.get((r['sample'],r['id']),{})
    snr=float(r['target_dip_snr']) if r['target_dip_snr'] not in ('','nan') else float('nan')
    off=float(d['offset_pix']) if d else float('nan')
    # verdict for science targets; controls labelled as such
    if r['sample'] in ('lmc_ab','ecliptic'):
        if snr>=3 and off<=1.0: verdict='localised-on-target'
        elif snr>=2 and off<=1.5: verdict='probably-on-target'
        elif snr<1: verdict='inconclusive-pixel'
        else: verdict='ambiguous-pixel'
    else:
        verdict='control'
    n=nb.get(r['id'],{})
    rows.append({**r,'diff_offset_pix':d.get('offset_pix',''),'diff_cx':d.get('diff_cx',''),'diff_cy':d.get('diff_cy',''),
        'diff_A':d.get('diff_A',''),'diff_A_fixed':d.get('diff_A_fixed',''),
        'nb_capability':n.get('capability_class_lt5',''),'nb_req_depth':n.get('req_depth_lt5',''),
        'verdict':verdict})
# science table only for table.csv, full in table_all.csv
sci=[r for r in rows if r['sample'] in ('lmc_ab','ecliptic')]
for fn,data in [('table.csv',sci),('table_all.csv',rows)]:
    with open(fn,'w',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=list(data[0].keys())); w.writeheader(); w.writerows(data)
from collections import Counter,defaultdict
print('science',len(sci),Counter(r['verdict'] for r in sci))
print('A',Counter(r['verdict'] for r in sci if r['grade'].startswith('A')))
print('B',Counter(r['verdict'] for r in sci if r['grade'].startswith('B')))
print('ecliptic',Counter(r['verdict'] for r in sci if r['sample']=='ecliptic'))
g=defaultdict(list)
for r in rows: g[r['sample']].append(r)
for k,v in g.items():
    d=[float(r['target_dip_pix']) for r in v if r['target_dip_pix']!='nan']
    s=[float(r['target_dip_snr']) for r in v if r['target_dip_snr']!='nan']
    o=[float(r['diff_offset_pix']) for r in v if r['diff_offset_pix'] not in ('','nan')]
    print(k,len(v),'pixdip_med',round(st.median(d),4),'snr_med',round(st.median(s),2),
          'snr>3',sum(x>3 for x in s),'snr>2',sum(x>2 for x in s),'off_med',round(st.median(o),3),'off<=1',sum(x<=1 for x in o))
for id_ in ['RLMCE 09-008781','RLMCE 13-011631']:
    r=[x for x in sci if x['id']==id_][0]
    print(id_,r['grade'],'cat',r['depth_cat'],'pix',r['target_dip_pix'],'err',r['target_dip_err'],'snr',r['target_dip_snr'],'off',r['diff_offset_pix'],r['verdict'])
for r in sci:
    if r['sample']=='ecliptic': print(r['id'],'cat',round(float(r['depth_cat']),3),'pix',round(float(r['target_dip_pix']),3),'snr',round(float(r['target_dip_snr']),1),'off',r['diff_offset_pix'],r['verdict'])
# recount checks
assert len(sci)==48 and len(rows)==108
assert len({r['id'] for r in sci})==48
print('recount ok')
