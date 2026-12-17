"""Parkes UWL switched-calibration test. Run with Python 3.10+ from any directory."""
import argparse
import csv
import statistics
from pathlib import Path

def summarize(rows):
    scans = sorted((r for r in rows if r['tag']=='mid'), key=lambda r:r['date_obs'])
    assert len(scans)==len({r['filename'] for r in scans})==70
    groups = [[], []]
    for r in scans:
        ratio = 2*float(r['r5'])/(float(r['r4'])+float(r['r6']))
        assert abs(ratio-float(r['contrast'])) < 1e-9
        assert (ratio<.2)==(float(r['onoff'])<.2)
        groups[int(ratio<.2)].append(r)
    assert groups[1]==scans[9:58]
    for label,group in zip(['Comparison','Low'],groups):
        values=[100*float(r['contrast']) for r in group]
        q1,med,q3=statistics.quantiles(values,method='inclusive')
        print(f'{label}: {len(group)} scans, {len(set(r["projid"] for r in group))} projects')
        print(f'Median {med:.2f}%, IQR {q1:.2f}–{q3:.2f}%, range {min(values):.2f}–{max(values):.2f}%')
    assert len({r['projid'] for r in groups[1]})==8
    for r in scans:
        if r['filename'] in ('uwl_210702_175952.cf','uwl_210702_225730.cf'):
            print(r['src_name'],r['date_obs'],round(100*float(r['contrast']),3),r['url'])
    print('Extra subintegrations checked separately:')
    for r in rows:
        if r['tag']!='mid':
            print(r['filename'],r['tag'],round(100*float(r['contrast']),3))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--archive', choices=['pair','all'],help='Optional CSIRO range downloads. Requires numpy and astropy.')
    args=parser.parse_args()
    with Path(__file__).with_name('scans.csv').open() as stream:
        rows=list(csv.DictReader(stream))
    summarize(rows)
    if args.archive:
        from archive import verify
        verify([r for r in rows if args.archive=='all' or
                (r['tag']=='mid' and r['filename'] in ('uwl_210702_175952.cf','uwl_210702_225730.cf'))])
