# Environment (built 2026-12-18)

- `.venv/`: conda prefix env, Python 3.12 (the system Python is 3.10, which `jwst` 3.x does not support).
- Versions: **jwst 3.0.0**, **Eureka! 1.5** (from GitHub `kevin218/Eureka`, the PyPI name is `eureka-bang`), batman 2.5.1, numpy 2.5.5.

## Workarounds on this Intel Mac (osx-64)
1. Set `SDKROOT=$(xcrun --show-sdk-path)` and `CPLUS_INCLUDE_PATH=$SDKROOT/usr/include/c++/v1` before pip. Without them, C++ extensions (stcal) fail with `'cmath' file not found`.
2. `jaxlib>=0.5` has no osx-64 wheels, so the following were installed without their jax-dependent paths:
   - `planet-harmonica` is **omitted**. It is only used for non-spherical transit shapes, which FROZEN.md does not use.
   - `celerite2` was built with `--no-build-isolation --no-deps`. It is only used for GP systematics, which FROZEN.md does not use.
3. `batman-package` was rebuilt from source (`--no-cache-dir --no-binary :all:`) against numpy 2.

## Rebuild
```bash
source ~/opt/anaconda3/etc/profile.d/conda.sh && conda create -y -p ./.venv python=3.12 pip
export SDKROOT=$(xcrun --show-sdk-path); export CPLUS_INCLUDE_PATH="$SDKROOT/usr/include/c++/v1"
./.venv/bin/python -m pip install jwst astroquery xarray pybind11 scikit-build-core setuptools_scm cmake
./.venv/bin/python -m pip install --no-deps "eureka-bang @ git+https://github.com/kevin218/Eureka.git"
./.venv/bin/python -m pip install -r reqs2.txt      # Eureka deps minus harmonica/celerite2
./.venv/bin/python -m pip install --no-build-isolation --no-deps celerite2
./.venv/bin/python -m pip install --no-cache-dir --no-build-isolation --force-reinstall --no-deps --no-binary :all: batman-package
```
