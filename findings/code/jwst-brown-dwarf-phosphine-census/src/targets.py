"""Curated object list -> targets.csv. One row per object; spectra files listed per grating.
Sources: K26 = Kothari+2026 (arXiv:2604.05104) Tables 3-4 (Teff, logg derived; [M/H]bulk retrieved);
H26 = Hsu+2026 (2609.28746) Table 1 SpT and metallicity class; B25 = Burgasser+2025 (2510.03916);
F25 = Faherty+2025 (2509.18635); M26 = Meisner+2026 (2609.29365); R24 = Rowland+2024; SIMBAD (CfA mirror) SpT.
Teff 'spt' = uniform SpT->Teff relation (approx Kirkpatrick+2021 trend), uncertainty ~ +-100 K."""
import pandas as pd, numpy as np
SPT2T={'L0':2250,'L1':2100,'L2':2000,'L3':1850,'L4':1750,'L5':1650,'L6':1550,'L7':1450,'L8':1400,'L9':1350,
       'T0':1300,'T1':1270,'T2':1240,'T3':1200,'T4':1150,'T5':1100,'T6':1000,'T7':880,'T8':750,'T9':600,'Y0':450,'Y1':400,'Y2':350,'Y4':285}
def spt2teff(s):
    import re
    m=re.search(r'([LTY])(\d(?:\.\d)?)',s)
    if not m: return np.nan
    k=m.group(1); v=float(m.group(2)); lo=int(np.floor(v)); hi=lo+1
    a=SPT2T.get(f'{k}{lo}'); b=SPT2T.get(f'{k}{hi}', a)
    if a is None: return np.nan
    if b is None: b=a
    return a+(b-a)*(v-lo)
# object: (target-name aliases, SpT, mh_class, Teff_lit, Teff_src, mh_pub, mh_src, logg, logg_src, role)
# role: census (T/Y), earlyT (T0-T4.5), Lneg (L dwarf negative control), excl
O={
# ---- GO 2302 (+2124 G395H for some), Kothari+2026 parameters
'SDSS J1624+0029':(['SDSSJ1624+00'],'T6','d',1037,'K26',-0.18,'K26',4.89,'K26','census'),
'WISE J1501-4004':(['WISEJ1501-40'],'T6','d',1010,'K26',0.15,'K26',5.21,'K26','census'),
'SDSS J1346-0031':(['SDSSPJ1346-00'],'T6.5','d',978,'K26',0.04,'K26',4.71,'K26','census'),
'ULAS J1029+0935':(['ULASJ1029+09'],'T8','d',766,'K26',0.36,'K26',5.39,'K26','census'),
'WISE J0247+3725':(['WISEJ0247+37'],'T8','d',679,'K26',0.27,'K26',5.36,'K26','census'),
'WISE J0430+4633':(['WISEJ0430+46'],'T8','d',560,'K26',-0.30,'K26',4.88,'K26','census'),
'WISE J1959-3338':(['WISEPAJ1959-33'],'T8','d',762,'K26',0.25,'K26',5.15,'K26','census'),
'WISE J0313+7807':(['WISEPAJ0313+78'],'T8.5','d',591,'K26',0.16,'K26',5.01,'K26','census'),
'WISE J2159-4808':(['WISEA2159-48'],'T9','d',571,'K26',-0.02,'K26',4.94,'K26','census'),
'WISE J2102-4429':(['WISEJ2102-44'],'T9','d',590,'K26',0.36,'K26',5.28,'K26','census'),
'WISE J0359-5401':(['WISEJ0359-54'],'Y0','d',454,'K26',0.02,'K26',4.49,'K26','census'),
'WISE J0734-7157':(['WISEJ0734-71'],'Y0','d',481,'K26',0.16,'K26',4.56,'K26','census'),
'WISE J1206+8401':(['WISEJ1206+84'],'Y0','d',456,'K26',0.32,'K26',4.60,'K26','census'),
'WISE J2209+2711':(['WISEJ2209+27','WISEJ220905.73+271143.9'],'Y0','d',350,'K26',0.47,'K26',4.28,'K26','census'),
'WISE J2056+1459':(['WISEPCJ2056+14'],'Y0','d',463,'K26',0.13,'K26',4.09,'K26','census'),
'WISE J0825+2805':(['WISEJ0825+28','J082507.37+280548.2'],'Y0.5','d',363,'K26',0.64,'K26',4.33,'K26','census'),
'WISE J1405+5534':(['WISEPC1405+55','J140518.39+553421.3'],'Y0.5','d',405,'K26',0.11,'K26',4.38,'K26','census'),
'CWISEP J1047+5457':(['CWISEPJ1047+54'],'Y1','d',415,'K26',0.68,'K26',5.12,'K26','census'),
'CWISEP J1446-2317':(['CWISEPJ1446-23'],'Y1','d',375,'K26',0.67,'K26',4.81,'K26','census'),
'WISE J2354+0240':(['WISEAJ2354+02','J235402.79+024014.1'],'Y1','d',371,'K26',0.23,'K26',4.65,'K26','census'),
'WISE J0535-7500':(['WISEJ0535-75','J053516.80-750024.9'],'Y1','d',395,'K26',0.23,'K26',4.37,'K26','census'),
'WISE J1541-2250':(['WISEPAJ1541-22','J154151.66-225025.2'],'Y1','d',381,'K26',0.70,'K26',4.37,'K26','census'),
# ---- other local T/Y (GO 2124, 1189, 1230, 4084, 4539, 5118, 6084, 7793, 8441, 5814, 3762)
'WISE J0146+4234':(['J014656.66+423410.0-COPY'],'Y0+T9','d',np.nan,'',np.nan,'',np.nan,'','census'),
'2MASS J0415-0935':(['J041521.21-093500.6-COPY'],'T8','d',677,'Filippazzo+2015 (via H26)',np.nan,'',4.83,'Filippazzo+2015','census'),
'WISE J0503-5648':(['J050305.68-564834.0-COPY'],'Y?','d',np.nan,'',np.nan,'',np.nan,'','census'),
'L 34-26 B (WISE J0751-7634)':(['J075108.79-763449.6'],'T9','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J1711+3500':(['J171104.60+350036.8'],'T8+T9.5','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J1935-1546':(['J193518.59-154620.3','J193518.59-154620.3-COPY'],'Y','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J2220-3628':(['J222055.31-362817.4'],'Y0','d',np.nan,'',np.nan,'',np.nan,'','census'),
'2MASS J0348-6022':(['J03480772-6022270'],'T7','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J0458+6434AB':(['J045853.89+643452.9'],'T8.5','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J1828+2650':(['J182831.08+265037.7'],'Y2','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J0855-0714':(['WISE0855-0714'],'Y4','d',285,'lit (Luhman+2024)',np.nan,'',np.nan,'','census'),
'WISE J0049+2151':(['WISE0049+2151'],'T8.5','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J0325+0831':(['WISE0325+0831'],'T7','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J2209-2734':(['WISE2209-2734'],'T?','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J2255-3118':(['WISE-J225540.75-311842.0'],'T8','d',np.nan,'',np.nan,'',np.nan,'','census'),
'Ross 19B':(['Ross19B-update'],'T9.5','d',np.nan,'',np.nan,'',np.nan,'','census'),
'CWISE J1055+5443':(['W1055'],'Y0','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISEA J1930-2059':(['WISEAJ193054.55-205949.4'],'Y1','d',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J0350-5658':(['WISEJ035000.32-565830.2'],'Y1','d',np.nan,'',np.nan,'',np.nan,'','census'),
'2MASS J1019+6529':(['2MASS-J10190575+6529526'],'T6','d',np.nan,'',np.nan,'',np.nan,'','census'),
'2MASS J1237+6526':(['2MASS-J12373919+6526148'],'T6.5','d',np.nan,'',np.nan,'',np.nan,'','census'),
'SIMP J0136+0933':(['SIMP-J013656.5+093347.3'],'T2.5','d',np.nan,'',np.nan,'',np.nan,'','earlyT'),
'GJ 229B (HD 42581B)':(['HD-42581B-NIRSPEC'],'T7pec','d',np.nan,'',np.nan,'',np.nan,'','census'),
'GJ 570D':(['GJ570D','GL570D'],'T7.5','d',np.nan,'',np.nan,'',np.nan,'','census'),
# ---- GO 4668 metal-poor (Hsu+2026 classes) + GO 3558
'Wolf 1130C':(['Wolf1130B'],'sdT8','sd',621,'B25',-0.70,'Mace+2018 (via 2608.14786)',np.nan,'','census'),
'WISEA J1534-1043':(['W1534-1043'],'esdY','esd',np.nan,'',-2.22,'F25',np.nan,'','census'),
'WISEA J1553+6933':(['J1553+6933'],'sdT4','sd',960,'M26',-1.16,'M26',np.nan,'','earlyT'),
'HD 126053B':(['HIP70319B'],'sdT7.5','sd',np.nan,'',np.nan,'',np.nan,'','census'),
'GJ 576B':(['GJ576B'],'d/sdT5.5','d/sd',np.nan,'',np.nan,'',np.nan,'','census'),
'ULAS J1416+1348B':(['J1416+1348B'],'sdT7','d/sd',np.nan,'',np.nan,'',np.nan,'','census'),
'ULAS J1316+0755':(['J1316+0755'],'sdT6.5','sd',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J0836-1859':(['J0836-1859'],'d/sdT8','d/sd',np.nan,'',np.nan,'',np.nan,'','census'),
'WISE J0448-1935':(['J0448-1935'],'sdT5','sd',np.nan,'',np.nan,'',np.nan,'','census'),
'CWISEP J0414-5854':(['J0414-5854','J0414-5854-UPDATED'],'esdT6','esd',np.nan,'',np.nan,'',np.nan,'','census'),
'CWISEP J1810-1010':(['J1810-1010'],'esdT3','esd',np.nan,'',np.nan,'',np.nan,'','earlyT'),
'HIP 38939B':(['HIP38939B','HIP-38939-B'],'d/sdT4.5','d/sd',np.nan,'',np.nan,'',np.nan,'','earlyT'),
'HIP 70849B':(['HIP70849B'],'T4.5','d',np.nan,'',np.nan,'',np.nan,'','earlyT'),
'HN Peg B':(['HNPegB','V-HN-PEG-B'],'T2.5','d',np.nan,'',np.nan,'',np.nan,'','earlyT'),
'2MASS J2030+0749':(['J2030+0749'],'T1.5','d',np.nan,'',np.nan,'',np.nan,'','earlyT'),
'2MASS J0645-6646':(['J0645-6646'],'d/sdT0','d/sd',np.nan,'',np.nan,'',np.nan,'','earlyT'),
# ---- L dwarfs: negative controls
'Gl 584C':(['Gliese584C'],'L8','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J1416+1348A':(['J1416+1348A'],'d/sdL7','d/sd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J0532+8246':(['J0532+8246'],'esdL8','esd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J1626+3925':(['J1626+3925'],'usdL4','esd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'SDSS J0104+1535':(['J0104+1535'],'usdL1.5','esd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J0452-3608B':(['J0452-3608B'],'esdL0','esd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'J0616-6407':(['J0616-6407'],'esdL1','esd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'J1126-5003':(['J1126-5003'],'L4.5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J1256-0224':(['J1256-0224'],'esdL3.5','esd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J1256-6202':(['J1256-6202'],'sdL3','sd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J1412+1216':(['J1412+1216'],'sdL5','sd',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J0624-4521':(['0624-4521'],'L6.5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J2148+4003':(['2148+4003'],'L7','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J0047+6803':(['2MASS-J00470038+6803543'],'L9pec','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J0355+1133':(['2MASS-J03552337+1133437'],'L5gamma','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J0642+4101':(['2MASS-J06420559+4101599'],'L9','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J1741-4642':(['2MASS-J17410280-4642218'],'L5gamma','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J2244+2043':(['2MASS-J22443167+2043433'],'L7gamma','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'2MASS J2206-4217':(['2MASSW-J2206450-421721'],'L2','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'GJ 499C':(['GJ499C'],'L5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'HD 46588B':(['HD-46588-B'],'L9','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'HD 16270B':(['HD16270B'],'L1.5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'HD 37216B':(['HD37216B'],'L5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'HD 89744B':(['HD89744B'],'L0.5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'HD 12051B (HIP 9269B)':(['HIP9269B'],'L6','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'LSPM J0632+5053B':(['LSPMJ0632+5053B'],'L1.5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'NLTT 1011B':(['NLTT1011B'],'L2','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
'SDSS J1416+5006':(['SDSSJ141659.78+500626.4'],'L4.5','d',np.nan,'',np.nan,'',np.nan,'','Lneg'),
}
MHCLS={'d':0.0,'d/sd':-0.3,'sd':-0.7,'esd':-1.3}
inv=pd.read_csv('data/inventory.csv')
inv=inv[(inv.n44>5)&(inv.snr44>5)]
rows=[]
for name,(al,spt,cls,teff,tsrc,mh,msrc,lg,lsrc,role) in O.items():
    sub=inv[inv.target.isin(al)]
    best={}
    for g in ['PRISM','G395H','G395M']:
        s=sub[sub.grating==g].sort_values('snr44',ascending=False)
        best[g]=(s.file.iloc[0],round(s.snr44.iloc[0],1)) if len(s) else ('',np.nan)
    tf=teff if np.isfinite(teff) else spt2teff(spt.replace('sd','').replace('esd','').replace('usd',''))
    rows.append(dict(object=name,role=role,spt=spt,mh_class=cls,teff=round(tf) if np.isfinite(tf) else np.nan,teff_src=tsrc if np.isfinite(teff) else 'SpT relation (+-100 K)',
        mh=mh,mh_src=msrc,mh_nominal=mh if np.isfinite(mh) else MHCLS[cls],logg=lg,logg_src=lsrc,
        programs=','.join(sorted(set(sub.prog.astype(str)))),ra=sub.ra.iloc[0] if len(sub) else np.nan,dec=sub.dec.iloc[0] if len(sub) else np.nan,
        prism_file=best['PRISM'][0],prism_snr=best['PRISM'][1],g395h_file=best['G395H'][0],g395h_snr=best['G395H'][1],g395m_file=best['G395M'][0],g395m_snr=best['G395M'][1]))
df=pd.DataFrame(rows)
missing=df[(df.prism_file=='')&(df.g395h_file=='')&(df.g395m_file=='')]
print('no usable spectrum:',list(missing.object))
df=df[~df.object.isin(missing.object)]
df.to_csv('targets.csv',index=False)
print(df.role.value_counts()); print(len(df))
print(df[['object','role','spt','teff','mh_nominal','logg','programs','prism_snr','g395h_snr','g395m_snr']].to_string())
# ---- extragalactic-field brown dwarfs (MSA PRISM; 2608.14786 = Hainline+2026)
extra=[dict(object='JADES-GS-BD-11',role='census',spt='T6',mh_class='sd',teff=644,teff_src='Hainline+2025 (via 2608.14786)',mh=-0.7,mh_src='2608.14786',mh_nominal=-0.7,logg=np.nan,logg_src='',programs='8060',ra=53.2003083,dec=-27.764157,prism_file='../x1d_msa/jw08060-o010_s000140057_nirspec_clear-prism_x1d.fits',prism_snr=4.0,g395h_file='',g395h_snr=np.nan,g395m_file='',g395m_snr=np.nan),
       dict(object='JADES-GS-BD-5',role='census',spt='Y0-Y1',mh_class='d',teff=400,teff_src='2608.14786',mh=np.nan,mh_src='',mh_nominal=0.0,logg=np.nan,logg_src='',programs='5997',ra=53.0840201,dec=-27.8393745,prism_file='../x1d_msa/jw05997-o003_s000190413_nirspec_clear-prism_x1d.fits',prism_snr=91.6,g395h_file='',g395h_snr=np.nan,g395m_file='',g395m_snr=np.nan),
       dict(object='MoM-239450',role='census',spt='Y0-Y1',mh_class='sd',teff=500,teff_src='2608.14786',mh=np.nan,mh_src='2608.14786 (sub-solar, value not extracted)',mh_nominal=-0.7,logg=np.nan,logg_src='',programs='5224',ra=150.0981632,dec=2.2127382,prism_file='../x1d_msa/jw05224-o003_s000239450_nirspec_clear-prism_x1d.fits',prism_snr=5.1,g395h_file='',g395h_snr=np.nan,g395m_file='',g395m_snr=np.nan)]
df=pd.concat([df,pd.DataFrame(extra)],ignore_index=True)
# manual Teff for Y objects lacking a parseable SpT
for o,t in [('WISEA J1534-1043',450),('WISE J1935-1546',450),('WISE J0503-5648',450)]:
    df.loc[df.object==o,['teff','teff_src']]=[t,'SpT relation (Y, +-100 K)']
df.to_csv('targets.csv',index=False)
print('final',len(df),df.role.value_counts().to_dict())
