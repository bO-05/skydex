"""Run the orbit and archived image-score checks. Use --images to retrieve pixels."""

import json, os, sys, subprocess, hashlib, urllib.request
from pathlib import Path


def run():
    os.chdir(Path(__file__).resolve().parent)
    for name in ["force", "robust", "orbit"]:
        subprocess.run([sys.executable, name + ".py"], check=True)
    if "--images" in sys.argv:
        for key, meta in json.loads(Path("inputs.json").read_text()).items():
            path = Path(key)
            if not path.exists():
                with urllib.request.urlopen(meta["url"], timeout=480) as f:
                    raw = f.read()
                if not raw.startswith(bytes([31, 139])):
                    raise ValueError("No gzip file returned for " + key)
                path.write_bytes(raw)
            if hashlib.sha256(path.read_bytes()).hexdigest() != meta["sha256"]:
                print(
                    "Archive bytes changed. Check survey version and cutout content:",
                    key,
                    flush=True,
                )
        subprocess.run([sys.executable, "pixels.py"], check=True)
    for name in ["stats", "reverse"]:
        subprocess.run([sys.executable, name + ".py"], check=True)


if __name__ == "__main__":
    run()
