"""Download Gaia DR4 epoch photometry (DataLink, DATAMODEL_STANDARD csv) for a list of DR4 source ids.

Usage: uv run python -I scripts/04_get_gaia_epochs.py <csv with source_id column> <outdir> [batch] [part/nparts]
Writes one <source_id>.csv per source; skips ones already present.
"""
import io
import sys
import time
import zipfile
from pathlib import Path

import pandas as pd
import requests

URL = "https://gea.esac.esa.int/data-server/data"

src, outdir = sys.argv[1], Path(sys.argv[2])
batch = int(sys.argv[3]) if len(sys.argv) > 3 else 100
part, nparts = (int(x) for x in sys.argv[4].split("/")) if len(sys.argv) > 4 else (0, 1)
outdir.mkdir(parents=True, exist_ok=True)
ids = pd.read_csv(src, dtype={"source_id": "Int64"})["source_id"].dropna().astype("int64").unique().tolist()
todo = [i for i in ids if not (outdir / f"{i}.csv").exists() and not (outdir / f"{i}.none").exists()]
todo = todo[part::nparts]
print("total", len(ids), "todo", len(todo), flush=True)


def save(text):
    df = pd.read_csv(io.StringIO(text), dtype={"source_id": "int64"})
    n = 0
    for sid, d in df.groupby("source_id"):
        d.to_csv(outdir / f"{int(sid)}.csv", index=False)
        n += 1
    return n


for i in range(0, len(todo), batch):
    chunk = todo[i : i + batch]
    params = {
        "ID": "Gaia DR4 " + ",".join(str(x) for x in chunk),
        "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY",
        "DATA_STRUCTURE": "DATAMODEL_STANDARD",
        "FORMAT": "csv",
    }
    got = 0
    for k in range(4):
        try:
            r = requests.post(URL, data=params, timeout=600)
            if r.status_code != 200:
                print("status", r.status_code, r.text[:200].replace("\n", " "), flush=True)
                time.sleep(10 * (k + 1))
                continue
            if r.content[:2] == b"PK":
                with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                    for name in z.namelist():
                        got += save(z.read(name).decode("utf-8", errors="replace"))
            else:
                got += save(r.text)
            break
        except Exception as e:  # noqa: BLE001
            print("error", e, flush=True)
            time.sleep(10 * (k + 1))
    for sid in chunk:
        if not (outdir / f"{sid}.csv").exists():
            (outdir / f"{sid}.none").write_text("")
    print(i, len(chunk), "saved", got, flush=True)
