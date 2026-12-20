# Reproducing `gaia-dr4-312367065858785024`

- `vet_3123670.py`: Downloads Legacy Survey DR10 optical/residual cutouts and `griz` FITS cube (`z-g` centroid shift), queries SIMBAD and ZTF DR22 (`3,757` clean epochs), computes El-Badry photocenter-dilution / hierarchical-triple exclusion, and generates the 2027–2030 RV ephemeris.
- Primary Gaia DR4 query: `gaiadr4.gaia_source`, `gaiadr4.nss_two_body_orbit`, and `gaiadr4.nss_masses` for `source_id = 312367065858785024` on ESA Gaia TAP (`https://gea.esac.esa.int/tap-server/tap/sync`).
