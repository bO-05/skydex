from phot import *
from scipy.ndimage import uniform_filter
from scipy.optimize import least_squares


def unit(img, mask):
    return (img - np.median(img[mask])) / mad(img[mask], scale="normal")


def check(k):
    fn = Path("stamp" + str(k if k != 624642 else 624641) + ".tgz")
    if not fn.is_file():
        return
    r = rr.loc[k]
    try:
        with tarfile.open(fn) as h:
            images = {
                int(p.name.split("images/decam-")[1].split("-")[0]): fits.open(
                    io.BytesIO(h.extractfile(p).read())
                )
                for p in h.getmembers()
                if "/images/decam-" in p.name and p.name.endswith("_ooi_.fits")
            }
    except Exception as e:
        print(k, str(e))
        return
    if k not in images:
        print(k, "no chip")
        return
    y, x = np.mgrid[-27:28, -27:28]
    ra = r.xra + x * 0.262 / (3600 * np.cos(np.radians(r.xde)))
    de = r.xde + y * 0.262 / 3600
    sky = (np.hypot(x, y) > 8) & (abs(x) < 22) & (abs(y) < 22)
    central = np.hypot(x, y) <= 3

    def take(h):
        w = WCS(h[1].header, naxis=2)
        a, c = w.all_world2pix(ra, de, 0)
        data = h[1].data.astype(float)
        img = map_coordinates(np.nan_to_num(data), [c, a], order=3, cval=np.nan)
        return img

    h = images[k]
    img = take(h)
    mag0 = h[0].header.get("MAGZERO", np.nan)
    S = np.clip(h[1].header.get("FWHM", 4.0) / 2.355, 1.3, 3.2)
    m = float(h[0].header["MJD-OBS"]) + float(h[0].header["EXPTIME"]) / 172800
    print(
        "timing sec",
        k,
        round((r.jd - 2400000.5 - 69.18 / 86400 - m) * 86400, 2),
        end=" ",
    )
    if not np.all(np.isfinite(img[sky | central])):
        print("off")
        return
    refs = []
    for a, b in images.items():
        if a in [624641, 624642, 636035, 636049, 647361, 659532, 659919]:
            continue
        if abs(b[0].header["MJD-OBS"] - m) < 2:
            continue
        im = take(b)
        if np.isfinite(im).mean() > 0.91:
            refs.append(unit(im, sky & np.isfinite(im)))
    if len(refs) < 2:
        print(k, "no ref")
        return
    template = np.nan_to_num(np.nanmedian(refs, axis=0))
    U = unit(img, sky)
    M = np.stack(
        [
            np.ones_like(x),
            x,
            y,
            template,
            gaussian_filter(template, 1.0),
            gaussian_filter(template, 2.0),
            gaussian_filter(template, 3.5),
            *np.gradient(gaussian_filter(template, 1.5)),
        ],
        axis=-1,
    )
    ok = sky.copy()
    for it in range(4):
        model = M @ np.linalg.lstsq(M[ok], U[ok], rcond=None)[0]
        dif = U - model
        ok = sky & (abs(dif) < 4 * mad(dif[sky], scale="normal"))

    def score(i):
        im = unit(i, sky)
        g = gaussian_filter(im, S) - gaussian_filter(np.clip(im, -4, 4), 8)
        return unit(g, sky)

    raw, ref, diff = map(score, [U, template, dif])
    ix = np.unravel_index(np.argmax(np.where(central, diff, -np.inf)), x.shape)
    best = diff[ix]
    np.savez(
        "test" + str(k), U=U, template=template, dif=dif, raw=raw, ref=ref, diff=diff
    )
    print(
        k,
        "nref",
        len(refs),
        "width",
        round(S, 2),
        "raw/ref/diff",
        np.round([raw[27, 27], ref[27, 27], diff[27, 27]], 2),
        "peak",
        round(best, 2),
        "xy",
        x[ix],
        y[ix],
    )
    return dict(
        expnum=k,
        filter=r.ifilter[0],
        mjd=m,
        refcount=len(refs),
        sigma=S,
        raw=raw[27, 27],
        ref=ref[27, 27],
        difference=diff[27, 27],
        peak=best,
        east=x[ix] * 0.262,
        north=y[ix] * 0.262,
    )
