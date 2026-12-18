#!/usr/bin/env python3
"""Rebin ATLAS forced photometry into 30-day bins (standard library only).

Input: the text file returned by the ATLAS forced photometry server
(https://fallingstar-data.com/forcedphot/, queue parameters ra, dec, mjd_min=57000).
Usage: python3 -I -B atlas_bins.py ATLAS_TXT OUT_CSV

Cuts: err flag == 0, 0 < duJy <= 200, chi/N <= 3, mag5sig >= 17.5.
Per filter (c, o): median and 1.4826 x MAD of every kept flux.
Bins: floor(MJD / 30) * 30, at least 3 points; inverse-variance mean; formal error
1/sqrt(sum w); adopted error = max(formal, MAD / sqrt(n)); z = (mean - median) / error.
The CSV header records the SHA-256 of the input file, the number of data rows, per-filter statistics
(kept exposures, exposures left out of bins with < 3 points, first and last kept MJD) and every gap
longer than 30 days between consecutive kept exposures (both filters together).
"""
import csv, hashlib, statistics, sys


def main(src, out):
    raw = open(src, "rb").read()
    rows = []
    n_rows = 0
    for line in raw.decode().splitlines():
        if not line or line.startswith("#"):
            continue
        n_rows += 1
        q = line.split()
        if len(q) < 19 or q[6] != "0":
            continue
        mjd, ujy, du, f, chi, m5 = float(q[0]), float(q[3]), float(q[4]), q[5], float(q[7]), float(q[16])
        if du <= 0 or du > 200 or chi > 3 or m5 < 17.5:
            continue
        rows.append((mjd, ujy, du, f))
    with open(out, "w", newline="") as fh:
        fh.write("# input_sha256 %s\n" % hashlib.sha256(raw).hexdigest())
        fh.write("# rows_total %d kept_total %d\n" % (n_rows, len(rows)))
        t = sorted(r[0] for r in rows)
        for a, b in zip(t, t[1:]):
            if b - a > 30:
                fh.write("# gap_over_30d %.4f %.4f\n" % (a, b))
        body = []
        for f in ("c", "o"):
            x = [r for r in rows if r[3] == f]
            fl = [r[1] for r in x]
            med = statistics.median(fl)
            mad = 1.4826 * statistics.median([abs(v - med) for v in fl])
            bins = {}
            for r in x:
                bins.setdefault(int(r[0] // 30), []).append(r)
            unbinned = sum(len(v) for v in bins.values() if len(v) < 3)
            fh.write("# filter %s n_good %d median_uJy %.3f mad_uJy %.3f unbinned %d first_mjd %.4f last_mjd %.4f\n"
                     % (f, len(x), med, mad, unbinned, min(r[0] for r in x), max(r[0] for r in x)))
            for k in sorted(bins):
                v = bins[k]
                if len(v) < 3:
                    continue
                w = [1 / r[2] ** 2 for r in v]
                m = sum(wi * r[1] for wi, r in zip(w, v)) / sum(w)
                formal = 1 / sum(w) ** 0.5
                e = max(formal, mad / len(v) ** 0.5)
                body.append([f, k * 30, len(v), round(min(r[0] for r in v), 4), round(max(r[0] for r in v), 4),
                             round(m, 3), round(formal, 3), round(e, 3), round((m - med) / e, 3)])
        wr = csv.writer(fh)
        wr.writerow(["filter", "bin_start_mjd", "n", "first_mjd", "last_mjd", "mean_uJy", "formal_err_uJy", "err_uJy", "z"])
        wr.writerows(body)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
