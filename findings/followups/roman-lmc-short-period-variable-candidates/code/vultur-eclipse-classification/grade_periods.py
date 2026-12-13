"""Period-alias scoring, EB suite at candidate period, grading."""
import numpy as np, pandas as pd
BASE = '<results>/roman_eclipse_full/'
OUT = '<results>/roman_eclipse_shallow/'
df = pd.read_csv(OUT + 'features.csv')
led = pd.read_csv(BASE + 'ledger.csv')

def load_rel(det):
    z = np.load(BASE + f'lc_det{det}.npz', allow_pickle=True)
    flux = np.where(z['sep'] < 0.5, z['flux'], np.nan)
    rel = flux / np.nanmedian(flux, axis=1, keepdims=True) - 1
    for mask in [z['mjd'] < 61370, z['mjd'] > 61370]:
        rel[:, mask] -= np.nanmedian(rel[:, mask], axis=1, keepdims=True)
    return z, z['mjd'], rel

cache = {}
def get(det):
    if det not in cache: cache[det] = load_rel(det)
    return cache[det]

def depth_at(t, y, t0, dur_d):
    m = np.abs(t - t0) <= dur_d / 2
    return -np.nanmedian(y[m]) if np.isfinite(y[m]).sum() >= 3 else np.nan

rows = []
for _, r in df.iterrows():
    z, mjd, rel = get(int(r.det))
    i = int(np.where(z['target_id'] == r.id)[0][0]); y = rel[i]
    dur_d = r.dur_h / 24
    cand_P = np.nan; cand_note = ''; sec_phase_depth = np.nan
    odd_depth = even_depth = np.nan; n_pred_covered = 0; n_pred_dip = 0
    if r.second_S > 9 and r.second_depth_ratio > 0.4:
        dt = abs(r.second_t - r.t_mid)
        # alias scoring: P = dt/n, n=1.. while P>=0.15; score predicted
        # epochs covered by A/B data: fraction showing dip >0.4*depth
        best = None
        for n in range(1, int(dt / 0.15) + 1):
            P = dt / n
            epochs = r.t_mid + P * np.arange(-int(14 / P) - 1, int(2 / P) + 2)
            covered = dip = 0
            for e in epochs:
                if abs(e - r.t_mid) < dur_d or abs(e - r.second_t) < dur_d:
                    continue
                d = depth_at(mjd, y, e, dur_d)
                if np.isfinite(d):
                    covered += 1
                    if d > 0.4 * r.depth_meas: dip += 1
            score = (dip, -covered)  # most confirming, fewest empty predictions
            if best is None or score > best[0]:
                best = (score, P, n, covered, dip)
        _, cand_P, n_alias, n_pred_covered, n_pred_dip = best
        cand_note = f'dt={dt:.4f}d n={n_alias}'
        # secondary at phase 0.5, odd/even cycles (relative to primary)
        sec_vals, odd_vals, even_vals = [], [], []
        for k in range(-int(14 / cand_P) - 1, int(2 / cand_P) + 2):
            dsec = depth_at(mjd, y, r.t_mid + (k + 0.5) * cand_P, dur_d)
            if np.isfinite(dsec): sec_vals.append(dsec)
            d = depth_at(mjd, y, r.t_mid + k * cand_P, dur_d)
            if np.isfinite(d):
                (odd_vals if k % 2 else even_vals).append(d)
        sec_phase_depth = np.median(sec_vals) if sec_vals else np.nan
        odd_depth = np.median(odd_vals) if odd_vals else np.nan
        even_depth = np.median(even_vals) if even_vals else np.nan
    rows.append(dict(id=r.id, period_cand_d=cand_P, period_note=cand_note,
                     pred_covered=n_pred_covered, pred_dip=n_pred_dip,
                     sec_phase_depth=sec_phase_depth,
                     sec_phase_ratio=sec_phase_depth / r.depth_meas
                     if np.isfinite(sec_phase_depth) else np.nan,
                     odd_depth=odd_depth, even_depth=even_depth))
per = pd.DataFrame(rows)
df = df.merge(per, on='id')
# Period status: B-B second dip gives P=dt (or dt/2); A-B repeat only
# gives an alias comb dt/n, unresolved with two epochs.
def pstatus(r):
    if not (r.second_S > 9 and r.second_depth_ratio > 0.4):
        return 'single-dip, no period'
    dt = abs(r.second_t - r.t_mid)
    if r.second_seg == 'B':
        return f'repeat in B, P~{dt:.4f}d or submultiple'
    return f'repeat A-B dt={dt:.3f}d, alias comb unresolved'
df['period_status'] = df.apply(pstatus, axis=1)
df['bright_nb_flag'] = df.nb_brightest_flux_ratio > 3

# colour comparison (parent 1006 colour column)
for lab, sub in [('shallow127', led[led.shallow_clean == True]),
                 ('deep EB-like uncat', led[(led['class'] == 'EB-like') &
                     led.known.isna() & (led.depth_meas >= 0.05)]),
                 ('known EB', led[led.known.notna()])]:
    print(lab, len(sub), 'col median', round(sub.col.median(), 3),
          'IQR', round(sub.col.quantile(.25), 3), round(sub.col.quantile(.75), 3))

# ---- grading ----
def grade(r):
    reasons = []
    if r.nb_ratio > 0.5: reasons.append('nb_ratio>0.5')
    if r.centroid_shift_pix > 0.2: reasons.append('centroid>0.2pix')
    if not (0.5 < r.aper_ratio < 2.0): reasons.append('aper_ratio extreme')
    if reasons: return 'D-suspect', ';'.join(reasons)
    eb = []
    if r.sec_ratio > 0.5: eb.append('secondary>0.5depth')
    if np.isfinite(r.sec_phase_ratio) and r.sec_phase_ratio > 0.5:
        eb.append('phase0.5 secondary')
    if r.ls_amp_ratio > 0.5: eb.append('ellipsoidal/sinusoid amp>0.5depth')
    if r.flat_ratio > 1.3: eb.append('V-shaped flat_ratio>1.3')
    if r.depth_meas >= 0.04: eb.append('depth>=4%')
    if eb: return 'C-EB-leaning', ';'.join(eb)
    if (r.depth_meas < 0.03 and r.sec_ratio < 0.3 and r.flat_ratio < 1.2
            and r.nb_ratio < 0.3 and r.centroid_shift_pix < 0.05
            and r.ls_amp_ratio < 0.3):
        return 'A-transit-priority', 'shallow,flat,no secondary/ellipsoidal,nb_ratio low'
    return 'B-ambiguous', 'passes gates, EB/transit not separated'

g = df.apply(grade, axis=1, result_type='expand')
df['grade'] = g[0]; df['grade_reasons'] = g[1]
df = df.sort_values(['grade', 'depth_meas'])
df.to_csv(OUT + 'table.csv', index=False)
print(df.grade.value_counts().to_string())
print(df[df.period_cand_d.notna()][
    ['id', 'depth_meas', 'second_seg', 'second_S', 'period_cand_d', 'period_note',
     'pred_covered', 'pred_dip', 'sec_phase_ratio', 'odd_depth', 'even_depth',
     'grade']].to_string())
print(df[df.grade == 'A-transit-priority'][
    ['id', 'det', 'depth_meas', 'dur_h', 'f146', 'col1006', 'sec_ratio',
     'flat_ratio', 'nb_ratio', 'centroid_shift_pix', 'ls_amp_ratio',
     'second_S']].to_string())
for tid in ['RLMCE 13-011631', 'RLMCE 09-008781']:
    print(df[df.id == tid].T.to_string())
