"""Post-freeze AUDIT (not part of frozen test): are Kothari+2026 Table 5 PH3 VMRs consistent with our amplitudes?
Expected slab amplitude a_exp = f_cal * VMR_K / 1e-7, f_cal = Wolf 1130C a_obs(G395H)/1.0 (published 0.100 ppm);
conservative f_cal = 1 (slab exact). sigma = max(sigma_formal, sigma_shift) (empirical)."""
import pandas as pd, numpy as np
c = pd.read_csv('results/census_raw.csv')
w = c[(c.object == 'Wolf 1130C') & (c.grating == 'G395H')].iloc[0]
fcal = w.a_ph3 / 1.0
K = {'WISE J1405+5534': -8.10, 'WISE J0313+7807': -7.29, 'ULAS J1029+0935': -6.79, 'WISE J2102-4429': -7.06,
     'WISE J2159-4808': -7.59, 'WISE J1959-3338': -7.01, 'WISE J1206+8401': -7.52, 'WISE J0734-7157': -7.79,
     'WISE J2354+0240': -8.27, 'WISE J0359-5401': -8.65}
LAB = {'WISE J1405+5534': 'Major', 'WISE J0313+7807': 'Major', 'ULAS J1029+0935': 'Major', 'WISE J2102-4429': 'Major',
       'WISE J2159-4808': 'Major', 'WISE J1959-3338': 'Major', 'WISE J1206+8401': 'Major', 'WISE J0734-7157': 'Detection',
       'WISE J2354+0240': 'Minor', 'WISE J0359-5401': 'Indication'}
rows = []
for o, lv in K.items():
    for _, r in c[c.object == o].iterrows():
        s = max(r.sig_formal, r.sig_shift)
        for f, tag in [(fcal, 'Wolf-cal'), (1.0, 'slab')]:
            ae = f * 10 ** lv / 1e-7
            rows.append(dict(object=o, K26_class=LAB[o], logVMR_K26=lv, grating=r.grating, a_obs=round(r.a_ph3, 3), sigma=round(s, 3),
                             scale=tag, a_exp=round(ae, 3), tension_sigma=round((ae - r.a_ph3) / s, 1)))
d = pd.DataFrame(rows); d.to_csv('results/audit_kothari.csv', index=False)
print(f'f_cal (Wolf 1130C) = {fcal:.2f}')
print(d.to_string(index=False))
