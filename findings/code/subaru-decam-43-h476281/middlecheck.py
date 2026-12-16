from forced import *
import json
def assess():
    q=pd.read_csv('pred.csv')
    a,b,c=[next(q[q.expnum==k].itertuples()) for k in (250174,250186,250206)]
    d=pd.read_csv('photo.csv').set_index('expnum').loc[250186]
    z,ok=maps(b)
    R=len(ok)//2
    y,x=np.mgrid[-R:R+1,-R:R+1]
    delta=np.hypot(d.east-2.62,d.north-.65)
    amp=float(map_coordinates(z[1],[[.65/.262+R],[2.62/.262+R]])[0])
    count=int((ok&(z[1]>=amp)).sum())
    targets=np.array([(v.ra-b.ra)*3600*np.cos(np.radians(b.dec)) for v in (a,b,c)])
    north=np.array([(v.dec-b.dec)*3600 for v in (a,b,c)])
    checks=[]
    for j,v in enumerate((a,b,c)):
        m,_=maps(v)
        vals=map_coordinates(m[1],[R+(.65+north-north[j])/.262,R+(2.62+targets-targets[j])/.262])
        checks.append(vals.tolist())
    res=dict(fixed_east=2.62,fixed_north=.65,offset_arcsec=delta,contrast=amp,hits=count,valid=int(ok.sum()),fraction=float(count/ok.sum()),fixed_position_contrasts=checks)
    print(res)
    Path('middle.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':assess()
