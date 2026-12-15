from pathlib import Path
import tarfile, io, warnings
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.stats import median_abs_deviation as mad

warnings.filterwarnings("ignore")
rr = pd.read_csv("fields.csv").set_index("expnum")
