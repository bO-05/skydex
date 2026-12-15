"""Independent MPC80 ingestion and gravity fit with Kete, using all 18 observations."""
from pathlib import Path
import json
import numpy as np
import kete
from kete.orbit_fitting import MPCObservation,mpc_obs_to_observations,fit_orbit
def run():
    data=Path('F.mpc').read_text().splitlines()
    rows=MPCObservation.from_lines(data)
    print('Kete',kete.__version__,len(rows))
    # Kete 3.3.0 legacy reader uses [44:55]. Preserve both decimals through column 56.
    assert len(rows)==len(data)
    for row,line in zip(rows,data):
        row.dec=kete.conversion.dec_dms_to_degrees(line[44:56].strip())
    obs=mpc_obs_to_observations(rows,debias=False,apply_over_obs_reweight=False)
    assert len(obs)==len(data)
    j=json.load(open('F.json'));t=j['epoch_jd_tdb']
    z=np.array(j['barycentric_icrf_au_au_per_day'])
    state=kete.State(desig="check",jd=t,pos=z[:3].tolist(),vel=z[3:].tolist(),frame=kete.Frames.Equatorial,center_id=0)
    fit=fit_orbit(state,obs,max_reject_passes=0)
    err=np.array(fit.residuals)
    print("converged",fit.converged,"RMS by group", [float(np.sqrt(np.mean(np.sum(r*r,axis=1)))) for r in [err[:10],err[10:]]])
    assert fit.converged
    from kete.orbit_fitting import Observation
    uniform=[Observation.optical(v.observer,v.ra,v.dec,.2,.2) for v in obs]
    alt=fit_orbit(state,uniform,max_reject_passes=0)
    residuals=np.asarray(alt.residuals)
    assert alt.converged and len(residuals)==18
    print("Equal weights RMS",np.sqrt(np.sum(residuals**2)/len(residuals)),alt.state)
    print('observations',len(fit.observations),'RMS',np.sqrt(np.sum(err*err)/len(err)),fit.state)
    assert len(fit.observations)==len(data)
    np.savetxt('kete-residuals.csv',err,delimiter=',',header='east_arcsec,north_arcsec',comments='')
if __name__=='__main__':run()
