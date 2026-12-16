from view import *
def draw():
    series=np.load('trace.npz')['values']
    orig=np.load('clones.npz')['angles']
    fig=plt.figure(figsize=(10.5,6.5))
    fig.text(.067,.927,'SOLAR SYSTEM     /     ORBIT TEST                                    SUBARU    +    DECam',color=teal,fontsize=11,weight='bold')
    fig.text(.067,.830,'A possible 4∶3 resonance with Neptune',fontsize=23,weight='bold')
    fig.text(.067,.762,'For every four trips Neptune makes around the Sun, the candidate makes about three.',fontsize=12,color=muted)
    fig.text(.067,.714,'A resonance would keep their orbital timing within a limited range.',fontsize=12,color=muted)
    ax=fig.add_axes([.105,.257,.844,.37],facecolor=paper)
    t=series[:201,0]/1000
    ax.set_xlim(0,100);ax.set_ylim(0,360)
    ax.set_yticks(np.arange(0,361,90),['0°','90°','180°','270°','360°'])
    ax.set_xticks(np.arange(0,101,20))
    ax.set_xlabel('Thousands of years into the simulation',labelpad=8,color=muted,fontsize=10.5)
    ax.tick_params(colors=muted,length=0,pad=6,labelsize=10)
    ax.grid(axis='y',color='#ced6d5',lw=.9)
    ax.set_axisbelow(True)
    ax.text(0,1.076,'4∶3 resonant angle',transform=ax.transAxes,fontsize=10,weight='bold')
    ax.fill_between(t,orig[:201].min(1),orig[:201].max(1),color='#b9dcd5',alpha=.70)
    ax.plot(t,series[:201,1],color=teal,lw=2.1,label='Subaru alone')
    ax.plot(t,series[:201,6],color='#b44729',lw=1.8,ls='--',label='With the 2013 pair')
    ax.legend(loc='upper right',bbox_to_anchor=(1.02,1.22),ncol=2,frameon=False,fontsize=10,handlelength=2.6)
    fig.text(.067,.098,'The shaded region covers 64 variations of the Subaru fit. The curves show the first 100,000 years.',color=muted,fontsize=10.2)
    fig.text(.067,.052,'Both fits stayed bounded over 10 million simulated years. Omitting the first Subaru night changed that result.',color=muted,fontsize=10.2)
    fig.savefig('resonance.png',dpi=160)
    im=Image.open('resonance.png').convert('RGB');im.thumbnail((1200,900));im.save('resonance.webp',quality=90);im.thumbnail((630,440));im.save('review.png')
if __name__=='__main__':draw()
