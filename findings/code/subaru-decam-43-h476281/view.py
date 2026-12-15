from forced import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from matplotlib.ticker import MultipleLocator
ink='#172d3b';dark='#0a1c2e';muted='#456071';teal='#086a68';paper='#f8f7f3';gold='#ffb965'
cmap=LinearSegmentedColormap.from_list("sky",["#061122","#11283f","#25445d","#698799","#c0d4d6","#fff9df"],N=256)
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'font.size':11,'axes.edgecolor':'none','figure.facecolor':paper})
def plot(mid=True):
    q=pd.read_csv('pred.csv');sel=q[q.expnum.isin([250174,250186,250206] if mid else [250174,250206])]
    df=pd.read_csv('precovery.csv')
    loc=sel.iloc[0];xmid=loc.ra+(-15.335/2+2.62)/(3600*np.cos(np.radians(loc.dec)));ymid=loc.dec+(-4.9995/2+.65)/3600
    n=len(sel);height=3.06*n+2.5
    fig=plt.figure(figsize=(10.4,height))
    def txt(x,y,s,size=11,c=ink,w='normal'):
        fig.text(x,1-y/height,s,fontsize=size,color=c,weight=w,va='top')
    txt(.048,.33,'CERRO TOLOLO    /    DECam                                        03 NOV 2013     •     r BAND',11,teal,'bold')
    txt(.048,.70,'A faint source follows the predicted path',23,ink,'bold')
    txt(.048,1.19,'Each row shows the same sky. The marks follow one orbit at a constant offset.',12,muted)
    for j,r in enumerate(sel.itertuples()):
        top=1.68+j*3.06
        m,ok=maps(r)
        R=m.shape[-1]//2
        x0=(r.ra-xmid)*3600*np.cos(np.radians(loc.dec))
        y0=(r.dec-ymid)*3600
        xx=np.linspace(17,-17,481);yy=np.linspace(-6.65,6.65,189)
        xx,yy=np.meshgrid(xx,yy)
        img=map_coordinates(m[1],[(yy-y0)/.262+R,(xx-x0)/.262+R],order=3)
        ax=fig.add_axes([.236,1-(top+2.89)/height,.715,2.89/height])
        ax.imshow(img,cmap=cmap,origin='lower',vmin=-2.5,vmax=4.2,extent=[-17,17,-6.65,6.65],aspect='auto')
        ax.set_axis_off()
        x=-(x0+2.62);y=y0+.65
        for dx,dy in [(1,0),(-1,0),(0,-1),(0,1)]:
            ax.plot([x+dx*1.32,x+dx*2.10],[y+dy*1.32,y+dy*2.10],lw=1.35,color=gold)
        if j==0:
            ax.plot([10.5,15.5],[-5.27,-5.27],lw=1.4,color='white')
            ax.text(13,-4.88,'5″',ha='center',color='white',size=10)
        txt(.048,top+.90,r.dateobs_center[11:19],14,ink,'bold')
        txt(.048,top+1.34,'UTC',11,teal,'bold')
        txt(.048,top+1.75,'Exp. '+str(r.expnum),10,muted)
        txt(.048,top+2.00,str(int(r.exptime))+' seconds',10,muted)
    txt(.048,height-.64,'Blanco 4 m   /   NOIRLab Astro Data Archive   /   2013B-0453     •     North up, east left',10,muted)
    txt(.048,height-.37,'Legacy Surveys DR10 sky subtracted. Filtered for point sources. Same contrast scale in each row.',9.6,muted)
    fig.savefig('motion.png',dpi=171)
    thumb=Image.open('motion.png').convert('RGB');thumb.thumbnail((1050,1400));thumb.save('motion.webp',quality=85)
    thumb.thumbnail((595,710));thumb.save('thumb.png')
if __name__=='__main__':plot(Path('250186.fz').exists())
