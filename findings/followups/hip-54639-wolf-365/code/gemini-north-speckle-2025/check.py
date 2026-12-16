"""HIP 54639 speckle checks. No downloads. Use --fits-dir DIR with local CADC cubes to refit."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.fft import fft2, fftshift, ifftshift
from scipy.ndimage import gaussian_filter, gaussian_filter1d, maximum_filter
from scipy.signal.windows import tukey

HERE = Path(__file__).resolve().parent
Y, X = np.mgrid[-128:128, -128:128]
R = np.hypot(X, Y)
BIN = np.rint(R).astype(int)
PHI = np.arctan2(Y, X)
RINGS = [np.where(BIN == k) for k in range(BIN.max() + 1)]
TARGET = range(255, 261)


def read_cube(directory, seq, band):
    from astropy.io import fits
    channel = {832: "r", 562: "b"}[band]
    fn = directory / f"N20250218A{seq:04d}{channel}.fits"
    star = {254: "HR 4281", 261: "HR 4414"}.get(seq, "Gaia DR3 3817965105665685504")
    window = np.outer(tukey(256, .18), tukey(256, .18)).astype("f")
    trace = None
    with fits.open(fn, memmap=False) as hdus:
        h, frames = hdus[0].header, hdus[0].data
        if (h["OBJECT"].strip() != star or h["DATE-OBS"] != "2025-02-18"
                or h["INSTRUME"] != "Alopeke" or not h["FILTER"].endswith(str(band))
                or frames.shape != (1000, 256, 256) or h["EXPTIME"] != .06):
            raise ValueError(f"Check header or frame count in {fn}")
        if seq == 254:
            smooth = gaussian_filter(frames[:120].astype("f"), (0, 2, 2))
            sky = np.percentile(smooth, 20, axis=(1, 2), keepdims=True)
            weight = np.maximum(0, smooth - sky)**2
            xy = [(weight * g).sum((1, 2)) / weight.sum((1, 2)) for g in (X, Y)]
            trace = np.column_stack(xy).round(7)
        block_power = []
        for block in np.array_split(frames, 10):
            data = block.astype("f")
            data -= np.median(data[:, ::8, ::8], axis=(-1, -2), keepdims=True)
            power = abs(fft2(data * window))**2
            block_power.append(fftshift(power.mean(axis=0, dtype=float)))
    return np.mean(np.array(block_power, dtype="f"), axis=0, dtype=float).astype("f").astype(float), trace


def whiten(ps, band, lo=10, hi=None):
    """Flatten radial power and remove broad angular modes within each ring."""
    floor = np.median(ps[(R > 113) & (R < 125)] if band == 832 else ps[R > 159])
    profile = gaussian_filter1d([np.median(ps[ring]) for ring in RINGS], 1.)
    normal = np.maximum(profile[BIN], floor)
    residual = np.clip(ps / normal, 0, 2)
    for k in (0, 2, 4):
        for g in ((np.cos(k * PHI), np.sin(k * PHI)) if k else [np.ones_like(R)]):
            num = np.bincount(BIN.ravel(), (residual * g).ravel())
            den = np.bincount(BIN.ravel(), (g * g).ravel())
            residual -= g * (num / np.maximum(1, den))[BIN]
    eta = np.clip(1 - floor / normal, 0, 1)
    hi = hi or (86 if band == 832 else 110)
    w = np.clip((R - lo) / 5, 0, 1) * np.clip((hi - R) / 10, 0, 1)
    w[(Y == 0) | (X == 0)] = 0
    return residual, eta, w


def response(ps, band, refs=(), **kwargs):
    residual, eta, weight = whiten(ps, band, **kwargs)
    if refs:
        residual -= eta * np.mean([whiten(p, band)[0] for p in refs], axis=0)
    a = ifftshift(np.pad(residual * eta * weight, 128))
    return 100 * fftshift(fft2(a)).real / np.sum(eta**2 * weight)


def measure(image, band, fixed):
    """Search one half-plane of the symmetric response at half-pixel spacing."""
    y, x = (np.indices(image.shape) - 256) / 2
    radius = np.hypot(x, y)
    valid = (radius > (5 if band == 832 else 12)) & (radius <= 32)
    valid &= ((y > 0) | ((y == 0) & (x >= 0))) & (image == maximum_filter(image, 7))
    i, j = np.unravel_index(np.argmax(np.where(valid, image, -np.inf)), image.shape)
    u, v = np.rint(np.asarray(fixed) * 2).astype(int)
    return np.array([x[i, j], y[i, j], radius[i, j], image[i, j], image[256 + v, 256 + u]])


def refit(directory):
    powers, traces, results = {}, {}, {}
    for band in (832, 562):
        powers[band] = {}
        for seq in range(254, 262):
            p, t = read_cube(directory, seq, band)
            powers[band][seq] = p
            if seq == 254:
                t = t[2:115]
                traces[band] = t - t.mean(0)
    transform = np.linalg.lstsq(traces[832], traces[562], rcond=None)[0]
    for band, cubes in powers.items():
        fixed = (-14, 14) if band == 832 else results[832, "stack"][:2] @ transform
        print(band, "test position", fixed)
        science = [cubes[k] for k in TARGET]
        stack = np.mean(science, axis=0)
        maps = {str(k): response(p, band) for k, p in cubes.items()}
        maps["stack"] = response(stack, band)
        maps["early"] = response(np.mean(science[:3], axis=0), band)
        maps["late"] = response(np.mean(science[3:], axis=0), band)
        maps["reference correction"] = response(stack, band, [cubes[254], cubes[261]])
        if band == 832:
            for key in (254, 261):
                maps[f"corrected with {key}"] = response(stack, band, [cubes[key]])
            maps["middle frequencies"] = response(stack, band, lo=24, hi=56)
            maps["higher frequencies"] = response(stack, band, lo=48, hi=78)
        for label, m in maps.items():
            results[band, label] = measure(m, band, fixed)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fits-dir", type=Path, help="Directory containing the 16 local FITS files")
    args = parser.parse_args()
    with (HERE / "peaks.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream))[1:]
    table = {(int(b), key): np.array(vals, float) for b, key, *vals in rows}
    if args.fits_dir:
        rebuilt = refit(args.fits_dir)
        if set(rebuilt) != set(table):
            raise ValueError("Unexpected labels in table")
        for key, vals in rebuilt.items():
            if not np.allclose(vals, table[key], atol=[0, 0, .0051, .001, .001], rtol=0):
                raise ValueError(f"Review {key}: measured {vals}, table {table[key]}")
        print("All measurement rows reproduced")
    red = np.stack([table[832, str(k)] for k in TARGET])
    np.testing.assert_allclose(np.hypot(*red[:, :2].T), red[:, 2], atol=.0051)
    print("Red peak radius range (pixels)", red[:, 2].min(), red[:, 2].max())
    print("Red peaks within 1 pixel of (-14,14)", sum(np.linalg.norm(red[:, :2] - [-14, 14], axis=1) <= 1))
    for case in ("early", "late", "stack", "254", "261", "reference correction"):
        print(case, "red peak xy and score at fixed offset", table[832, case][[0, 1, 4]])
    blue = np.stack([table[562, str(k)] for k in TARGET])
    print("Blue peaks within 1 pixel of predicted position",
          sum(np.linalg.norm(blue[:, :2] - [14.6974, 14.5947], axis=1) <= 1))


if __name__ == "__main__":
    main()
