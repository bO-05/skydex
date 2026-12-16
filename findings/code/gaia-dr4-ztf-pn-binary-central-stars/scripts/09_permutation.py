"""Rule 4: permutation FAP (1,000 shuffles, full frequency range) for both series of each screen survivor.

Usage: uv run python -I scripts/09_permutation.py <screen csv> <gaia dir> <ztf dir> <out csv> [nproc] [nperm]
"""
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd  # noqa: E402

import pnlib  # noqa: E402


def one(args):
    sid, band, gdir, zdir, nperm = args
    out = dict(source_id=sid)
    try:
        t, m, e = pnlib.load_gaia(Path(gdir) / f"{sid}.csv", "g")
        out["perm_fap_gaia"] = pnlib.permutation_fap(t, m, e, nperm, seed=1)
        z = pnlib.load_ztf(Path(zdir) / f"{sid}.csv")
        t, m, e = z[band.replace("ztf_", "")]
        out["perm_fap_ztf"] = pnlib.permutation_fap(t, m, e, nperm, seed=2)
    except Exception as ex:  # noqa: BLE001
        out["note"] = str(ex)[:100]
    return out


if __name__ == "__main__":
    src, gdir, zdir, dst = sys.argv[1:5]
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    nperm = int(sys.argv[6]) if len(sys.argv) > 6 else 1000
    scr = pd.read_csv(src, dtype={"source_id": "int64"})
    jobs = [(int(r.source_id), r.band, gdir, zdir, nperm) for r in scr.itertuples()]
    res = []
    with Pool(nproc) as pool:
        for k, r in enumerate(pool.imap_unordered(one, jobs)):
            res.append(r)
            print(k + 1, len(jobs), r, flush=True)
    out = scr.merge(pd.DataFrame(res), on="source_id", how="left")
    out["tierA"] = (out.perm_fap_gaia < 1e-2) & (out.perm_fap_ztf < 1e-2)
    out.to_csv(dst, index=False)
    print("Tier A after rule 4:", int(out.tierA.sum()), "of", len(out))
