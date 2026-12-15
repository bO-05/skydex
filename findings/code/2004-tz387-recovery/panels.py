"""Plot the three calibrated image products with common orientation and centered coordinates."""

import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from scipy.ndimage import map_coordinates


def draw(array, filename, vmin, vmax):
    color = LinearSegmentedColormap.from_list(
        "sky", ["#050e1a", "#182c40", "#507086", "#b1c7d0", "#ffffff"]
    )
    y, x = np.indices((512, 512))
    u = (255.5 - x) / 512 * 37 + array.shape[1] // 2
    v = (255.5 - y) / 512 * 37 + array.shape[0] // 2
    a = map_coordinates(array, [v, u], order=1, mode="nearest")
    img = Image.fromarray(
        color((a - vmin) / (vmax - vmin), bytes=True)[:, :, :3].copy()
    )
    img.save(filename + ".webp", quality=90)


if __name__ == "__main__":
    z = np.load("test636035.npz")
    for key, name in [("diff", "april"), ("ref", "reference")]:
        draw(z[key], name, -2.5, 7)
    m = pd.read_csv("scores.csv").drop(columns=["x", "y", "636035"])
    draw(
        np.clip(m.values, -3, 3).sum(axis=1).reshape(37, 37), "other-nights", -4.5, 9.5
    )
