from control import at, rr
from validation import check
from psf import test
import pandas as pd
import numpy as np
from pathlib import Path

if __name__ == "__main__":
    results = check(636035)
    assert results is not None
    pd.DataFrame([results]).to_csv("background.csv", index=False)
    pd.DataFrame([test(636035)]).to_csv("april.csv", index=False)
    maps = {str(k): at(k).ravel() for k in rr.index}
    v, u = np.mgrid[-18:19, -18:19]
    pd.DataFrame(dict(x=u.ravel(), y=v.ravel(), **maps)).to_csv(
        "scores.csv", index=False
    )
