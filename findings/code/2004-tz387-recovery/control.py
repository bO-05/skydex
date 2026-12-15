from phot import *
import gzip
from scipy.signal import fftconvolve


def at(k):
    f = Path("stamp" + str(k if k != 624642 else 624641) + ".tgz")
    r = rr.loc[k]
    z = {}
    with tarfile.open(f) as h:
        for p in h.getmembers():
            if "survey-ccds-cutout" in p.name:
                c = fits.getdata(io.BytesIO(gzip.decompress(h.extractfile(p).read())))
                c = c[c["expnum"] == k]
                if not len(c):
                    return
                c = c[0]
            if str(k) not in p.name:
                continue
            if p.name.endswith("psfimg.fits"):
                ps = fits.getdata(io.BytesIO(h.extractfile(p).read())).astype(float)
            if "/images/" in p.name:
                data, hd = fits.getdata(
                    io.BytesIO(h.extractfile(p).read()), header=True
                )
                z[p.name[-9:-6]] = data.astype(float)
                if "ooi_" in p.name:
                    w = WCS(hd)
    if not z:
        return
    a = z["ooi"]
    wt = z["oow"]
    m = z["ood"]
    g = (m == 0) & (wt > 0) & np.isfinite(a)
    y, x = np.mgrid[-18:19, -18:19]
    dx, dy = w.all_world2pix(
        r.xra + (x * 0.262 - c["ccdraoff"]) / 3600 / np.cos(np.radians(r.xde)),
        r.xde + (y * 0.262 - c["ccddecoff"]) / 3600,
        0,
    )
    if (
        min(
            dx[18, 18],
            dy[18, 18],
            a.shape[0] - 1 - dy[18, 18],
            a.shape[1] - 1 - dx[18, 18],
        )
        < 11
    ):
        return
    YY, XX = np.mgrid[-10:11, -10:11]
    ap = XX**2 + YY**2 <= 100
    ps = ps[
        ps.shape[0] // 2 - 10 : ps.shape[0] // 2 + 11,
        ps.shape[1] // 2 - 10 : ps.shape[1] // 2 + 11,
    ]
    ps /= ps.sum()
    kernel = (ps - ps[ap].mean()) * ap
    num = fftconvolve(np.where(g, a, 0), kernel[::-1, ::-1], mode="same")
    var = fftconvolve(np.where(g, 1.0 / wt, 0), kernel[::-1, ::-1] ** 2, mode="same")
    usable = fftconvolve(g, ap.astype(float), mode="same") > ap.sum() - 0.2
    sn = map_coordinates(num / np.sqrt(np.maximum(var, 1.0e-12)), [dy, dx], order=3)
    ok = map_coordinates(usable.astype(float), [dy, dx], order=0) > 0.5
    sn[~ok] = np.nan
    if not ok[18, 18]:
        return
    return sn
