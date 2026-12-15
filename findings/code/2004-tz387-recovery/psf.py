from phot import *
from scipy.optimize import least_squares
import gzip
from scipy.signal import fftconvolve


def test(k):
    file = Path("stamp" + str(624641 if k == 624642 else k) + ".tgz")
    target = rr.loc[k]
    z = {}
    with tarfile.open(file) as th:
        for f in th.getmembers():
            if f.name.endswith("survey-ccds-cutout.fits.gz"):
                with fits.open(
                    io.BytesIO(gzip.decompress(th.extractfile(f).read()))
                ) as h:
                    a = h[1].data
                    info = a[a["expnum"] == k][0]
            if str(k) not in f.name:
                continue
            if f.name.endswith("-psfimg.fits"):
                z["psf"] = fits.getdata(io.BytesIO(th.extractfile(f).read())).astype(
                    float
                )
            if "/images/" in f.name:
                arr, hd = fits.getdata(
                    io.BytesIO(th.extractfile(f).read()), header=True
                )
                z[f.name[-9:-6]] = arr.astype(float)
                if "ooi_" in f.name:
                    w = WCS(hd)
    img = z["ooi"]
    wt = z["oow"]
    mask = z["ood"]
    ps = z["psf"]
    ps /= np.sum(ps)
    dft = info["ccddecoff"] / 3600
    rat = info["ccdraoff"] / 3600 / np.cos(np.radians(target.xde))
    # DR10 applies an additive correction to the nominal CCD WCS
    x0, y0 = w.all_world2pix([[target.xra - rat, target.xde - dft]], 0)[0]
    y, x = np.indices(img.shape, dtype=float)
    u = x - x0
    v = y - y0
    D = np.hypot(u, v)
    good = (mask == 0) & (wt > 0) & np.isfinite(img)
    q = good & (D < 11)
    m = q & (D < 5)

    def model(a, b):
        return map_coordinates(
            ps, [v[q] + ps.shape[0] // 2 - b, u[q] + ps.shape[1] // 2 - a], order=3
        )

    W = np.sqrt(wt[q])
    Z = W * img[q]

    def fit(a, b):
        H = W[:, None] * np.stack([model(a, b), np.ones_like(W), u[q], v[q]], axis=1)
        par = np.linalg.lstsq(H, Z, rcond=None)[0]
        e = Z - H @ par
        sd = np.sqrt(np.linalg.inv(H.T @ H)[0, 0])
        return par[0], sd, e

    flux, sd, e = fit(0, 0)
    opt = least_squares(lambda a: fit(*a)[2], [0.0, 0.0], bounds=(-3, 3))
    lon, lat = w.all_pix2world([[x0 + opt.x[0], y0 + opt.x[1]]], 0)[0]
    de = (lon + rat - target.xra) * 3600 * np.cos(np.radians(target.xde))
    dn = (lat + dft - target.xde) * 3600
    mag = (
        info["ccdzpt"] - 2.5 * np.log10(flux / float(info["exptime"]))
        if flux > 0
        else np.nan
    )
    print(
        k,
        round(x0, 1),
        round(y0, 1),
        "flags",
        int(((D < 5) & ~good).sum()),
        "flux/sd/SNR/mag/east/north",
        np.round([flux, sd, flux / sd, mag, de, dn], 3),
        "resid",
        round(np.mean(e**2), 2),
    )
    return dict(
        expnum=k,
        date=target.dateobs_center,
        band=target.ifilter[0],
        x=x0,
        y=y0,
        bad_pixels=int(((D < 5) & ~good).sum()),
        flux=flux,
        sigma=sd,
        snr=flux / sd,
        approx_mag=mag,
        east=de,
        north=dn,
        chisq_per_pixel=np.mean(e**2),
        fwhm_pixels=info["fwhm"],
    )
