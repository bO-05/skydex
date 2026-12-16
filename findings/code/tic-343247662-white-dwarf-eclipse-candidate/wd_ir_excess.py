# Predicted WD-alone J/Ks from Bergeron DA grid, scaled to observed Gaia G; compare with VHS DR5 resolved photometry.
import numpy as np, sys
rows=[]
for ln in open('dl_bergeron/Table_DA'):
    p=ln.split()
    if len(p)>=50:
        try: rows.append([float(x) for x in p[:50]])
        except ValueError: pass
a=np.array(rows)
cols="Teff logg M Mbol BC U B V R I J2 H2 Ks2 Y Jm Hm Km W1 W2 W3 W4 S36 S45 S58 S80 su sg sr si sz pg pr pi pz py G2 BP2 RP2 G3 BP3 RP3 FUV NUV smu smv smg smr smi smz".split()
d={c:a[:,i] for i,c in enumerate(cols)}
def interp(teff,logg,col):
    out=[]
    for lg in sorted(set(d['logg'])):
        m=d['logg']==lg
        out.append((lg,np.interp(teff,d['Teff'][m],d[col][m])))
    lgs,vals=zip(*out); return np.interp(logg,lgs,vals)
G_obs,plx=16.618868,8.2381; mu=5*np.log10(1000/plx)-5
J_obs,eJ,K_obs,eK=16.8266,0.0273,17.0770,0.1262   # VHS DR5 ap3 (2" diam, aperture-corrected)
print(f"distance modulus {mu:.3f}")
for lab,t,g in [("GF21",14500,7.85),("V24",16300,8.00)]:
    G=interp(t,g,'G3'); J2=interp(t,g,'J2'); K2=interp(t,g,'Ks2'); Jm=interp(t,g,'Jm'); Km=interp(t,g,'Km')
    # VISTA from 2MASS (Gonzalez-Fernandez+2018: J_V=J_2M-0.031(J-Ks), Ks_V=Ks_2M+0.006(J-Ks))
    jk=J2-K2; JV=J2-0.031*jk; KV=K2+0.006*jk
    Jp=G_obs-(G-JV); Kp=G_obs-(G-KV)
    print(f"{lab} Teff {t} logg {g}: model M_G {G:.3f} -> G_pred {G+mu:.3f} (obs {G_obs:.3f}); G-J {G-JV:+.3f} G-Ks {G-KV:+.3f}; MKO J-K {Jm-Km:+.3f}")
    print(f"   predicted WD-alone J_V {Jp:.3f}  Ks_V {Kp:.3f}  (abs-scaled: J {JV+mu:.3f} Ks {KV+mu:.3f})")
    for band,obs,e,pred in [("J",J_obs,eJ,Jp),("Ks",K_obs,eK,Kp)]:
        ratio=10**(-0.4*(obs-pred)); er=ratio*0.4*np.log(10)*e
        print(f"   {band}: obs {obs:.3f}±{e:.3f}  obs-pred {obs-pred:+.3f}  flux ratio obs/WD {ratio:.2f}±{er:.2f}  excess {ratio-1:+.2f}±{er:.2f}")
        # 2-sigma and 3-sigma upper limits on companion flux (fraction of WD), and companion abs mag
        for ns in (2,3):
            fx=max(ratio-1,0)+ns*er if ratio>1 else max(ratio-1+ns*er,0)
            fx=(ratio-1)+ns*er
            if fx>0: print(f"     {ns}sig companion <= {fx:.2f} x WD  ->  {band}_comp >= {pred-2.5*np.log10(fx):.2f}, M_{band} >= {pred-2.5*np.log10(fx)-mu:.2f}")
# reference anchors (well-known): Proxima Cen M5.5 ~0.12 Msun K=4.38 d=1.302pc; TRAPPIST-1 M8 ~0.09 Msun K=10.30 d=12.43pc
for nm,K,dpc in [("Proxima(M5.5,0.12Msun)",4.38,1.302),("TRAPPIST-1(M8,0.09Msun)",10.30,12.43)]:
    MK=K-5*np.log10(dpc/10); print(f"anchor {nm}: M_K {MK:.2f} -> Ks at 121 pc {MK+mu:.2f}; total with WD {-2.5*np.log10(10**(-0.4*(MK+mu))+10**(-0.4*17.0)):.2f}")
