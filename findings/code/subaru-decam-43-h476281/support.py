from forced import *
import json
def report():
    positions=pd.read_csv('precovery.csv')
    r=pd.read_csv('pred.csv')
    out=[]
    for row in r[r.expnum.isin([250174,250186,250206])].itertuples():
        if not Path(str(row.expnum)+'.fz').exists():continue
        m,valid=maps(row)
        R=m.shape[-1]//2
        for j in positions.itertuples():
            y=(j.dec_deg-row.dec)*3600/.262+R
            x=(j.ra_deg-row.ra)*np.cos(np.radians(row.dec))*3600/.262+R
            s=[float(map_coordinates(data,[[y],[x]])[0]) for data in m]
            out.append([row.expnum,j.expnum,*s])
    tab=pd.DataFrame(out,columns=['examined','at','raw','difference','reference'])
    print(tab.round(2).to_string(index=False))
    tab.to_csv('static.csv',index=False)
    p=positions.iloc[0];q=positions.iloc[1]
    d=np.array([q.east-p.east,q.north-p.north])
    measured=np.array([(q.ra_deg-p.ra_deg)*3600*np.cos(np.radians((p.dec_deg+q.dec_deg)/2)),(q.dec_deg-p.dec_deg)*3600])
    print('hours', (q.mjd_mid-p.mjd_mid)*24,'motion',np.linalg.norm(measured),'model',np.linalg.norm(measured-d),'error',np.linalg.norm(d))
    print('span',pd.read_csv('F-residuals.csv').jd_utc.max()-p.mjd_mid-2400000.5)
if __name__=='__main__':report()
