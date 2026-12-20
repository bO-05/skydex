"""Run Eureka! S2-S4 on one visit/detector with FROZEN.md settings.

Usage: python src/run_eureka.py <visit> <nrs1|nrs2> [--stages 234] [--tag default]
Expects rateints in data/<visit>/<det>/. Outputs go to runs/<visit>/<det>/<tag>/.
Bulky intermediates (S2 calints) are written to runs/.../Stage2 and can be deleted after S3.
"""
import argparse, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("CRDS_PATH", os.path.join(ROOT, "crds_cache"))
os.environ.setdefault("CRDS_SERVER_URL", "https://jwst-crds.stsci.edu")

# Frozen extraction settings (FROZEN.md); variants come in via --tag/overrides.
FROZEN = dict(spec_hw=5, bg_hw=8, ywindow="[2,30]", xwindow="[5,2043]")
CHANNELS = {"nrs1": (2.87, 3.71), "nrs2": (3.82, 5.17)}
BIN = 0.02  # micron


def write(path, d):
    with open(path, "w") as f:
        for k, v in d.items():
            f.write(f"{k:20s} {v}\n")


def configs(visit, det, tag, ov):
    top = os.path.join(ROOT, "runs", visit, det, tag)
    os.makedirs(top, exist_ok=True)
    raw = os.path.join(ROOT, "data", visit, det)
    s = {**FROZEN, **ov}
    s2 = dict(suffix="rateints", skip_wavecorr=True, skip_flat_field=True, skip_photom=True,
              skip_extract_1d=True, hide_plots=True, testing_S2=False, topdir=top,
              inputdir=os.path.relpath(raw, top), outputdir="Stage2")
    s3 = dict(ncpu=8, nfiles=s.get("nfiles", 99), max_memory=0.6, indep_batches=False, suffix="calints",
              calibrated_spectra=False, ywindow=s["ywindow"], xwindow=s["xwindow"],
              src_pos_type="gaussian", record_ypos=True, dqmask=True, expand=1,
              ff_outlier=False, bg_thresh="[5,5]", bg_hw=s["bg_hw"], bg_deg=0,
              bg_method="mean", p3thresh=5, spec_hw=s["spec_hw"], fittype="meddata",
              median_thresh=5, window_len=13, prof_deg=3, p5thresh=10, p7thresh=10,
              curvature="correct", isplots_S3=1, nplots=3, vmin=0.97, vmax=1.03,
              time_axis="'y'", testing_S3=False, hide_plots=True, save_output=True,
              save_fluxdata=False, verbose=False, topdir=top, inputdir="Stage2",
              outputdir="Stage3")
    lo, hi = CHANNELS[det]
    nch = int(round((hi - lo) / BIN))
    s4 = dict(nspecchan=nch, compute_white=True, s4_order=None, wave_min=lo, wave_max=hi,
              wave_input=None, allapers=False, maed_sigma=7, maed_box_width=21,
              recordDrift=True, correctDrift=False, clip_unbinned=False, clip_binned=True,
              sigma=5, box_width=31, maxiters=5, boundary="fill", fill_value="mask",
              compute_ld=False, isplots_S4=1, vmin=0.97, vmax=1.03, time_axis="'y'",
              hide_plots=True, verbose=False, topdir=top, inputdir="Stage3",
              outputdir="Stage4")
    for n, d in (("S2", s2), ("S3", s3), ("S4", s4)):
        write(os.path.join(top, f"{n}_{tag}.ecf"), d)
    return top


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("visit"); ap.add_argument("det")
    ap.add_argument("--stages", default="234"); ap.add_argument("--tag", default="frozen")
    ap.add_argument("--set", nargs="*", default=[], help="override k=v")
    a = ap.parse_args()
    ov = dict(kv.split("=", 1) for kv in a.set)
    top = configs(a.visit, a.det, a.tag, ov)
    os.chdir(top)
    import eureka.S2_calibrations.s2_calibrate as s2
    import eureka.S3_data_reduction.s3_reduce as s3
    import eureka.S4_generate_lightcurves.s4_genLC as s4
    name = a.tag
    if "2" in a.stages:
        s2.calibrateJWST(name, ecf_path=top)
    if "3" in a.stages:
        s3.reduce(name, ecf_path=top)
    if "4" in a.stages:
        s4.genlc(name, ecf_path=top)
    print("DONE", a.visit, a.det, top)


if __name__ == "__main__":
    main()
