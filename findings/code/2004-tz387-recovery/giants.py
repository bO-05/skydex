import numpy as np, pandas as pd, rebound, glob
from jplephem.spk import SPK
import erfa

eph = SPK.open(
    str(
        __import__("pathlib").Path(__import__("skyfield_data").__file__).parent
        / "data"
        / "de421.bsp"
    )
)
G = 0.000295912208286
masses = np.array(
    [
        1,
        1 / 6023600,
        1 / 408524,
        1 / 328901,
        1 / 3098708,
        1 / 1047.349,
        1 / 3497.9,
        1 / 22902.98,
        1 / 19412.24,
    ]
)
rot = erfa.rx(np.radians(23.439291111), np.eye(3))


def base(t=2461200.5, inner=True):
    s = rebound.Simulation()
    s.G = G
    for i, m in zip([10, 1, 2, 3, 4, 5, 6, 7, 8], masses):
        if not inner and i < 5:
            continue
        R, V = eph[0, i].compute_and_differentiate(t)
        x, y, z = (rot @ R) / 149597870.7
        vx, vy, vz = (rot @ V) / 149597870.7
        s.add(m=m, x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
    s.N_active = s.N
    return s


def add(s, df):
    for x in df.itertuples():
        s.add(
            primary=s.particles[0],
            a=x.a,
            e=x.e,
            inc=np.radians(x.i),
            Omega=np.radians(x.N),
            omega=np.radians(x.w),
            M=np.radians(x.M),
        )
    s.move_to_com()
