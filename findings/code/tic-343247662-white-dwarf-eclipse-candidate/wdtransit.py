"""White dwarf transit models and memory-bounded torch searches.

Times/periods/durations are days, radii are solar radii, masses solar masses,
fluxes fractional, and cadences seconds. No astronomy package is required.
"""
from dataclasses import dataclass, asdict
import math
import time
import numpy as np
import torch
from scipy.ndimage import median_filter
from scipy.special import roots_legendre

DAY = 86400.0
RSUN = 6.957e8
REARTH_RSUN = 6.371e6 / RSUN
GMSUN = 1.32712440018e20
DURATIONS_120 = np.array([1, 2, 4, 6, 10, 20, 40]) / 1440
DURATIONS_20 = np.array([.67, 1, 2, 4, 8]) / 1440


def wd_radius(mass=.6):
    """Nauenberg zero-temperature, mu_e=2 relation (solar units)."""
    m = np.asarray(mass, dtype=float)
    if np.any((m <= 0) | (m >= 1.44)):
        raise ValueError('mass must be between 0 and 1.44 solar masses')
    return .0112 * np.sqrt((1.44/m)**(2/3) - (m/1.44)**(2/3))


def semimajor_axis(period, mass=.6):
    return (GMSUN * mass * (np.asarray(period)*DAY/(2*np.pi))**2)**(1/3)/RSUN


def transit_duration(period, radius_ratio, impact=0., mass=.6):
    """First-to-fourth contact duration of a circular, transiting orbit."""
    a = semimajor_axis(period, mass)/wd_radius(mass)
    b = np.asarray(impact)
    chord = np.maximum((1+np.asarray(radius_ratio))**2-b*b, 0)
    return np.asarray(period)/np.pi * np.arcsin(np.clip(np.sqrt(chord / (a*a-b*b)), 0, 1))


def uniform_overlap(z, k):
    """Analytic occulted fraction of a unit uniform disk, for any k >= 0."""
    z = np.abs(np.asarray(z, dtype=float))
    if k < 0:
        raise ValueError('negative radius')
    out = np.zeros_like(z)
    inside = z <= abs(1-k)
    out[inside] = min(1., k*k)
    partial = (z < 1+k) & ~inside
    d = z[partial]
    if len(d):
        a = np.arccos(np.clip((d*d+1-k*k)/(2*d), -1, 1))
        b = np.arccos(np.clip((d*d+k*k-1)/(2*d*k), -1, 1))
        radical = np.maximum((-d+1+k)*(d+1-k)*(d-1+k)*(d+1+k), 0)
        out[partial] = (a+k*k*b-.5*np.sqrt(radical))/np.pi
    return out


def occulted_fraction(z, k, u=(.3, .2), device='cpu', order=96):
    """Quadratic limb-darkened disk integration, splitting at ring contacts.

    Gauss-Legendre integration over radial annuli avoids pixel aliasing for tiny
    bodies and grazing transits. Uniform intensity uses exact circle overlap.
    Computation is float64 and chunked; output is a numpy array.
    """
    if k < 0 or order < 16:
        raise ValueError('invalid radius or integration order')
    u1, u2 = u
    if min(1, 1-u1-u2) < 0 or u1 < 0 or u1+2*u2 < 0:
        raise ValueError('limb darkening must be positive and monotonic')
    shape = np.shape(z)
    zz = np.abs(np.asarray(z, dtype=float)).reshape(-1)
    if u1 == 0 and u2 == 0:
        return uniform_overlap(zz, k).reshape(shape)
    nodes, weights = roots_legendre(order)
    x = torch.as_tensor(nodes, device=device, dtype=torch.float64)[None, :]
    w = torch.as_tensor(weights, device=device, dtype=torch.float64)[None, :]
    norm = 1-u1/3-u2/6
    result = np.zeros(len(zz))
    active = np.flatnonzero(zz < 1+k)
    for idx in np.array_split(active, max(1, math.ceil(len(active)/4096))):
        if not len(idx):
            continue
        d = torch.as_tensor(zz[idx], device=device, dtype=torch.float64)[:, None]
        # Whole rings from zero to k-d, followed by partial rings |k-d| to k+d.
        full_end = torch.clamp(k-d, 0, 1)
        lo = torch.clamp(torch.abs(k-d), 0, 1)
        hi = torch.clamp(k+d, 0, 1)
        total = torch.zeros_like(d[:, 0])
        for left, right, whole in [(torch.zeros_like(d), full_end, True), (lo, hi, False)]:
            r = left+(right-left)*(x+1)/2
            mu = torch.sqrt(torch.clamp(1-r*r, min=0))
            intensity = 1-u1*(1-mu)-u2*(1-mu)**2
            if whole:
                angle = torch.ones_like(r)
            else:
                c = (r*r+d*d-k*k)/(2*r*d).clamp_min(1e-300)
                angle = torch.acos(c.clamp(-1, 1))/np.pi
            total += torch.sum(w*(right-left)*r*intensity*angle, dim=1)/norm
        result[idx] = total.cpu().numpy()
    return np.clip(result.reshape(shape), 0, 1)


def transit_flux(t, period, epoch, radius_ratio, impact=0., mass=.6,
                 u=(.3, .2), cadence=120., supersample=None, device='cpu'):
    """Circular orbit with exposure integration, including arbitrarily large Rp.

    Midpoint quadrature uses <=1 second subexposures by default (also for 1800s
    exposures). Only near-transit times enter disk quadrature.
    """
    t = np.asarray(t, dtype=float)
    if period <= 0 or cadence < 0 or impact < 0:
        raise ValueError('invalid orbital/exposure parameters')
    n = max(1, int(math.ceil(cadence))) if supersample is None else int(supersample)
    if n < 1:
        raise ValueError('supersample must be positive')
    a = float(semimajor_axis(period, mass)/wd_radius(mass))
    if impact >= a or radius_ratio+1 >= a:
        raise ValueError('body/impact inconsistent with detached circular orbit')
    out = np.ones(t.shape)
    flat_t, flat_out = t.reshape(-1), out.reshape(-1)
    dt = (flat_t-epoch+period/2) % period-period/2
    contact = float(transit_duration(period, radius_ratio, impact, mass))
    active = np.flatnonzero(np.abs(dt) <= (contact+cadence/DAY)/2)
    offsets = ((np.arange(n)+.5)/n-.5)*cadence/DAY
    for indices in np.array_split(active, max(1, math.ceil(len(active)*n/100000))):
        if not len(indices):
            continue
        phase = 2*np.pi*(dt[indices, None]+offsets)/period
        z = np.sqrt((a*np.sin(phase))**2+(impact*np.cos(phase))**2)
        loss = occulted_fraction(z, radius_ratio, u, device=device)
        loss[np.cos(phase) < 0] = 0
        flat_out[indices] = 1-loss.mean(axis=1)
    return out


@dataclass
class Simulation:
    family: str
    cadence: float
    period: float
    epoch: float
    duration: float
    depth: float
    radius_ratio: float = 0.
    impact: float = 0.
    mass: float = .6
    tail_fraction: float = 0.
    tail_tau: float = 0.
    fragment_periods: tuple = ()
    seed: int = 0

    def parameters(self):
        return asdict(self)

    def event_catalog(self, start, stop):
        """Stable epoch parameters: identical events for overlapping time calls."""
        events = []
        periods = self.fragment_periods or (self.period,)
        for frag, p in enumerate(periods):
            for n in range(math.floor((start-self.epoch)/p)-2,
                           math.ceil((stop-self.epoch)/p)+3):
                rng = np.random.default_rng(np.random.SeedSequence([self.seed, frag, n+1000000]))
                center = self.epoch+n*p+frag*.19*p
                depth = self.depth
                if self.family == 'debris':
                    center += rng.normal(0, 2/1440)
                    depth = min(.98, depth*rng.lognormal(-.5*.6**2, .6))
                    if rng.random() < .25:
                        depth = 0.
                events.append((center, depth, frag))
        return events

    def flux(self, t, device='cpu'):
        t = np.asarray(t, float)
        if not len(t):
            return np.array([], float)
        if self.family != 'debris':
            out = transit_flux(t, self.period, self.epoch, self.radius_ratio,
                               self.impact, self.mass, cadence=self.cadence, device=device)
            if self.tail_fraction:
                # Tail begins at core egress and is exposure-integrated analytically.
                center = self.epoch+self.duration/2
                dt = (t-center) % self.period
                half = self.cadence/(2*DAY)
                def primitive(x):
                    return -self.tail_tau*np.exp(-np.maximum(x, 0)/self.tail_tau)
                # Include the preceding cycle when the exposure straddles phase 0.
                tail = np.zeros(len(t))
                for shift in (-self.period, 0, self.period):
                    lo, hi = dt+shift-half, dt+shift+half
                    tail += (primitive(hi)-primitive(lo))/max(2*half, 1e-12)
                out *= 1-self.depth*self.tail_fraction*tail
            return out
        out = np.ones(len(t))
        # Duration is a practical width: 1 ingress + 3 egress e-folding times.
        ingress, egress = self.duration/10, self.duration*.3
        half = self.cadence/(2*DAY)
        def integral(x):
            return np.where(x < 0, ingress*np.exp(np.minimum(x, 0)/ingress),
                            ingress+egress*(-np.expm1(-np.maximum(x, 0)/egress)))
        for center, depth, _ in self.event_catalog(t.min(), t.max()):
            if depth == 0:
                continue
            dt = t-center
            active = (dt > -12*ingress-half) & (dt < 12*egress+half)
            profile = (integral(dt[active]+half)-integral(dt[active]-half))/max(2*half, 1e-12)
            out[active] *= 1-depth*profile
        return out


def simulate(family, rng, cadence, epoch=0., mass=.6):
    """Draw physically consistent intact/core or variable fragment models.

    Rejection sampling enforces both depth and duration ranges; consequently
    the accepted period distribution is not uniform. Durations are contacts,
    depths are instantaneous central-event losses, before exposure smearing.
    """
    names = {'rocky': 'rocky', 'intact': 'rocky', 'hz': 'rocky',
             'core': 'core', 'chthonian': 'core', 'debris': 'debris'}
    if family not in names:
        raise ValueError('unknown family')
    family = names[family]
    seed = int(rng.integers(0, 2**31))
    if family == 'debris':
        p = float(np.exp(rng.uniform(np.log(4/24), np.log(25/24))))
        fragments = tuple(p*(1+rng.uniform(-.004, .004)) for _ in range(int(rng.integers(1, 4))))
        return Simulation(family, cadence, p, epoch, rng.uniform(3, 60)/1440,
                          rng.uniform(.1, .7), mass=mass, fragment_periods=fragments, seed=seed)
    pmin, pmax, dmin, dmax, depmin, depmax = ((4/24, 10., 1., 4., .15, 1.)
        if family == 'rocky' else (1/24, 4.5/24, .8, 2.5, .05, .3))
    for _ in range(20000):
        p = float(np.exp(rng.uniform(np.log(pmin), np.log(pmax))))
        k = rng.uniform(.35, 1.7) if family == 'rocky' else rng.uniform(.21, .6)
        b = rng.uniform(0, 1+k)
        duration = float(transit_duration(p, k, b, mass))
        if not dmin <= duration*1440 <= dmax:
            continue
        depth = float(occulted_fraction(b, k))
        if depmin <= depth <= depmax:
            tail = rng.uniform(0, .3) if family == 'core' and rng.random() < .5 else 0.
            return Simulation(family, cadence, p, epoch, duration, depth, k, b, mass,
                              tail, rng.uniform(1, 5)/1440 if tail else 0., seed=seed)
    raise RuntimeError('no physically consistent draw; check requested mass')


def earth_model(period=1., epoch=0., cadence=120., duration=1.5/1440, mass=.6):
    """One Earth radius; solve impact parameter for the requested duration."""
    k = float(REARTH_RSUN/wd_radius(mass))
    a = float(semimajor_axis(period, mass)/wd_radius(mass))
    s = np.sin(np.pi*duration/period)**2
    b2 = ((1+k)**2-s*a*a)/(1-s)
    if b2 < 0:
        raise ValueError('duration exceeds central Earth transit at this period')
    b = math.sqrt(b2)
    return Simulation('earth', cadence, period, epoch, duration,
                      float(occulted_fraction(b, k)), k, b, mass)


def clean_lightcurve(t, f, e=None):
    t, f = np.asarray(t, float), np.asarray(f, float)
    e = np.ones_like(f) if e is None else np.asarray(e, float)
    if t.ndim != 1 or t.shape != f.shape or t.shape != e.shape:
        raise ValueError('time, flux and errors must be matching vectors')
    valid = np.isfinite(t)&np.isfinite(f)&np.isfinite(e)&(e > 0)
    idx = np.flatnonzero(valid)
    idx = idx[np.argsort(t[idx], kind='stable')]
    if len(idx) < 5:
        raise ValueError('at least five valid measurements required')
    return t[idx], f[idx], e[idx]


def detrend(t, f, window_hours=6., device='cpu'):
    """Additive, gap-aware >=6h running median; retains negative noisy flux.

    Uniform interpolation is only for estimating the trend, never for search.
    The CPU scipy median operation is used even for CUDA search; device is an
    accepted orchestration parameter. A median is robust, not a guarantee of
    zero distortion for high duty cycles or dense overlapping debris.
    """
    if window_hours < 6:
        raise ValueError('detrending window must be >=6 hours')
    t, f = np.asarray(t, float), np.asarray(f, float)
    if len(t) < 5 or np.any(np.diff(t) <= 0):
        raise ValueError('detrend needs sorted unique time samples')
    dt = np.median(np.diff(t))
    trend = np.empty_like(f)
    edges = np.r_[0, np.flatnonzero(np.diff(t) > window_hours/24)+1, len(t)]
    for start, stop in zip(edges[:-1], edges[1:]):
        tt, ff = t[start:stop], f[start:stop]
        grid = np.arange(tt[0], tt[-1]+dt/2, dt)
        n = max(3, int(math.ceil(window_hours/24/dt)) | 1)
        med = median_filter(np.interp(grid, tt, ff), size=n, mode='reflect')
        trend[start:stop] = np.interp(tt, grid, med)
    return f-trend+np.median(f), trend


def robust_sigma(f):
    f = np.asarray(f, float)
    return max(float(1.4826022185*np.median(np.abs(f-np.median(f)))), 1e-12)


def add_white_noise(t, f, cadence, sigma_2min, rng):
    """Raise white scatter to target; never reduce an already noisier curve."""
    measured = robust_sigma(np.diff(f))/np.sqrt(2)
    target = sigma_2min*np.sqrt(120/cadence)
    added = np.sqrt(max(0., target*target-measured*measured))
    return np.asarray(f)+rng.normal(0, added, len(f)), float(added)


def frequency_grid(baseline, duration, min_period=1/24, max_period=10.,
                   extend_half_baseline=False):
    """Spacing gives accumulated phase drift <=duration/3 over baseline."""
    if baseline <= 0 or duration <= 0 or min_period <= 0:
        raise ValueError('positive baseline, duration and period required')
    upper = max(max_period, baseline/2) if extend_half_baseline else max_period
    upper = min(upper, baseline/2)
    if upper <= min_period:
        raise ValueError('baseline too short for two periods')
    lo, hi = 1/upper, 1/min_period
    n = math.ceil(np.log(hi/lo)/np.log1p(duration/(3*baseline)))
    return np.geomspace(lo, hi, n+1)


def memory_plan(n_samples, n_bins, budget_mb=512, max_batch=128):
    """Conservative scratch allocation estimate, independent of total grid.

    40 B per (frequency,sample) covers float64 phases, int64 indices and
    intermediates; 96 B per (frequency,bin) covers counts/sums/rolling sums.
    Includes 64 B per sample and 2x safety factor. Excludes torch context and
    output spectra (40 B/frequency); search retains only selected peak rows.
    """
    fixed = 64*n_samples
    per = 40*n_samples+96*n_bins
    budget = int(budget_mb*2**20)
    if 2*(fixed+per) > budget:
        raise ValueError('memory budget too small for one frequency')
    batch = max(1, min(max_batch, (budget//2-fixed)//per))
    return {'batch_size': int(batch), 'estimated_peak_bytes': int(2*(fixed+batch*per)),
            'budget_bytes': budget}


@dataclass
class SearchResult:
    period: float
    epoch: float
    duration: float
    depth: float
    snr: float
    signal_residue: float
    sde: float
    n_in: int
    frequencies_evaluated: int
    runtime_s: float
    mode: str
    peaks: list
    metadata: dict


def _fold_scan(t, y, w, frequencies, durations, device, budget_mb, phase_resolution,
               sparse=False, retain=64):
    """Weighted box improvement using torch scatter_add and circular sums."""
    dev = torch.device(device)
    tt = torch.as_tensor(t-t[0], device=dev, dtype=torch.float64)
    ww = torch.as_tensor(w, device=dev, dtype=torch.float64)
    yy = torch.as_tensor(y, device=dev, dtype=torch.float64)
    total_w = ww.sum()
    total_y = (ww*yy).sum()
    freq = np.unique(np.asarray(frequencies, float))
    # Ascending frequencies, bins vary by at most ~20% within each group.
    groups = np.floor(np.log(freq/freq[0])/np.log(1.2)).astype(int)
    rows = []
    moment_n, moment_sum, moment_sq = 0, 0., 0.
    for group in np.unique(groups):
        ff = freq[groups == group]
        nbin = max(16, int(math.ceil(1/ff[0]/phase_resolution)))
        plan = memory_plan(len(t), nbin, budget_mb, max_batch=1024)   # reviewer: larger batches, fewer launches
        batch = plan['batch_size']
        for start in range(0, len(ff), batch):
            f = torch.as_tensor(ff[start:start+batch], device=dev, dtype=torch.float64)
            b = len(f)
            idx = torch.floor(torch.remainder(f[:, None]*tt[None, :], 1)*nbin).long().clamp_max(nbin-1)
            sums = torch.zeros((b, nbin), dtype=torch.float64, device=dev)
            sums.scatter_add_(1, idx, (yy*ww)[None, :].expand(b, -1))
            counts = torch.zeros_like(sums)
            if sparse:
                counts[:] = total_w/nbin
            else:
                counts.scatter_add_(1, idx, ww[None, :].expand(b, -1))
            cs = torch.nn.functional.pad(torch.cumsum(torch.cat([sums, sums], 1), 1), (1, 0))
            cw = torch.nn.functional.pad(torch.cumsum(torch.cat([counts, counts], 1), 1), (1, 0))
            best = torch.full((b,), -float('inf'), device=dev, dtype=torch.float64)
            bestbin = torch.zeros(b, device=dev, dtype=torch.long)
            bestwidth = torch.ones_like(bestbin)
            bins = torch.arange(nbin, device=dev)[None, :]
            for dur in durations:
                width = torch.round(dur*f*nbin).long().clamp(1, max(1, nbin//4))
                end = bins+width[:, None]
                ss = torch.gather(cs, 1, end)-cs[:, :nbin]
                wi = torch.gather(cw, 1, end)-cw[:, :nbin]
                wo = total_w-wi
                # Positive dip depth = out-of-transit mean minus in-transit mean.
                depth = (total_y-ss)/wo.clamp_min(1e-20)-ss/wi.clamp_min(1e-20)
                score = depth*torch.sqrt((wi*wo/total_w).clamp_min(0))
                score[(wi < (1e-20 if sparse else 2*w.min())) | (wo <= 0) | (dur*f[:, None] > .25)] = -float('inf')
                value, loc = torch.max(score, dim=1)
                update = value > best
                best = torch.where(update, value, best)
                bestbin = torch.where(update, loc, bestbin)
                bestwidth = torch.where(update, width, bestwidth)
            vals = best.cpu().numpy()
            good = np.isfinite(vals)
            power = np.maximum(vals[good], 0)**2
            moment_n += len(power)
            moment_sum += power.sum()
            moment_sq += (power*power).sum()
            pick = np.argsort(vals)[-min(retain, b):]
            locs, widths = bestbin.cpu().numpy(), bestwidth.cpu().numpy()
            fv = f.cpu().numpy()            # reviewer: one host copy instead of 2 x retain .item() GPU syncs per batch
            for i in pick:
                rows.append((float(vals[i]), float(fv[i]),
                             float((locs[i]+widths[i]/2)/nbin/fv[i]+t[0]),
                             float(widths[i]/nbin/fv[i])))
            if len(rows) > retain*4:
                rows = sorted(rows, reverse=True)[:retain]
    rows = sorted(rows, reverse=True)[:retain]
    mean = moment_sum/max(moment_n, 1)
    std = math.sqrt(max(0, moment_sq/max(moment_n, 1)-mean*mean))
    return rows, (mean, std), len(freq)


def _refit(t, y, w, row):
    _, freq, epoch, duration = row
    p = 1/freq
    inside = np.abs((t-epoch+p/2) % p-p/2) <= duration/2
    wi, wo = w[inside].sum(), w[~inside].sum()
    if wi <= 0 or wo <= 0:
        return 0., 0., int(inside.sum())
    dep = np.average(y[~inside], weights=w[~inside])-np.average(y[inside], weights=w[inside])
    return float(dep), float(dep*np.sqrt(wi*wo/(wi+wo))), int(inside.sum())


def search(t, f, e=None, cadence=120., device='cpu', min_period=1/24, max_period=10.,
           durations=None, mode='full', budget_mb=512, extend_half_baseline=False,
           screen_points=1024, screen_minutes=12., refine_peaks=24):
    """Short-duration BLS. Full mode scans the entire strict frequency grid.

    Screened mode ranks a 12-min-drift grid using the largest absolute residuals
    and approximate uniform occupancy, then fits all samples on strict local
    grids around independent peaks. It is intentionally approximate: empirical
    thresholds calibrate its FPR but cannot restore omitted periods/recall.
    Errors are rescaled to robust observed scatter before calculating SNR.
    Flux should be detrended before this call; no transit points are clipped.
    """
    started = time.perf_counter()
    t, f, e = clean_lightcurve(t, f, e)
    if mode not in ('full', 'screened'):
        raise ValueError('mode must be full or screened')
    durations = np.asarray(durations if durations is not None else
                           (DURATIONS_20 if cadence <= 30 else DURATIONS_120), float)
    if np.any(durations <= 0):
        raise ValueError('durations must be positive')
    sigma = robust_sigma(f)
    e = e/np.median(e)*sigma
    w = 1/e**2
    y = f-np.average(f, weights=w)
    baseline = np.ptp(t)
    grid = frequency_grid(baseline, durations.min(), min_period, max_period, extend_half_baseline)
    strict_step = grid[1]-grid[0]
    metadata = {'strict_grid_size': len(grid), 'strict_df_per_day': strict_step,
                'max_phase_drift_days': baseline*np.max(np.diff(grid)/grid[:-1]),
                'sigma': sigma, 'memory_budget_mb': budget_mb,
                'phase_bin_max_days': durations.min()/3}
    if mode == 'full':
        rows, moments, count = _fold_scan(t, y, w, grid, durations, device, budget_mb,
                                          durations.min()/3)
        metadata['global_sde'] = True
    else:
        coarse_d = screen_minutes/1440
        coarse = frequency_grid(baseline, coarse_d, min_period, max_period, extend_half_baseline)
        indices = np.sort(np.argsort(np.abs(y)/e)[-min(len(t), screen_points):])
        # Sparse points retain their real timestamps. Sum weights set occupancy
        # normalization only; screening scores are never detection statistics.
        screen_rows, _, n0 = _fold_scan(t[indices], y[indices], w[indices], coarse,
                                       np.maximum(durations, coarse_d), device, budget_mb,
                                       coarse_d/2, sparse=True, retain=refine_peaks*16)
        selected = []
        coarse_ratio = coarse[1]/coarse[0]
        fine_ratio = grid[1]/grid[0]
        for row in screen_rows:
            if all(abs(np.log(row[1]/other[1])) > np.log(coarse_ratio)*2 for other in selected):
                selected.append(row)
            if len(selected) >= refine_peaks:
                break
        local = [np.exp(np.arange(np.log(max(grid[0], r[1]/coarse_ratio**2)),
                                  np.log(min(grid[-1], r[1]*coarse_ratio**2)),
                                  np.log(fine_ratio))) for r in selected]
        fine = np.unique(np.concatenate(local))
        rows, moments, n1 = _fold_scan(t, y, w, fine, durations, device, budget_mb,
                                      durations.min()/3)
        count = n0+n1
        metadata.update(global_sde=False, screening_grid_size=n0,
                        refined_grid_size=n1, screen_points=len(indices), screen_minutes=screen_minutes)
    best = rows[0]
    depth, snr, nin = _refit(t, y, w, best)
    mean, std = moments
    peaks = [{'period': 1/r[1], 'snr': r[0], 'epoch': r[2], 'duration': r[3]} for r in rows[:32]]
    return SearchResult(1/best[1], best[2], best[3], depth, snr, snr*snr,
                        (snr*snr-mean)/max(std, 1e-12), nin, count,
                        time.perf_counter()-started, mode, peaks, metadata)


def empirical_null(t, f, e=None, n_null=19, alpha=.05, seed=0, device='cpu',
                   cadence=120., **search_kwargs):
    """Per-curve maximum distribution: inversion and shuffled 6h blocks.

    Block shuffles preserve short-time correlations within blocks, but assume
    blocks exchangeable. N>=19 permits a nominal 5% rank tail. Finite-sample
    rank p-values and achievable alpha are reported; no Gaussian SDE claim.
    """
    if n_null < 1 or not 0 < alpha < 1:
        raise ValueError('invalid null calibration')
    t, f, e = clean_lightcurve(t, f, e)
    rng = np.random.default_rng(seed)
    maxima = []
    blocks = [np.flatnonzero(np.floor((t-t[0])/.25) == b)
              for b in np.unique(np.floor((t-t[0])/.25))]
    for i in range(n_null):
        if i == 0:
            null_f, null_e = 2*np.median(f)-f, e
        else:
            order = np.concatenate([blocks[b] for b in rng.permutation(len(blocks))])
            null_f, null_e = f[order], e[order]
        maxima.append(search(t, null_f, null_e, cadence, device, **search_kwargs).snr)
    rank = math.ceil((n_null+1)*(1-alpha))
    threshold = float(np.sort(maxima)[rank-1]) if rank <= n_null else float('inf')
    return {'threshold_snr': threshold, 'alpha_requested': alpha,
            'rank_fpr_bound': (n_null+1-rank)/(n_null+1),
            'minimum_rank_p': 1/(n_null+1), 'maxima_snr': maxima,
            'method': 'first inversion; remaining permutations of contiguous 6h blocks',
            'assumption': 'exchangeable null surrogates; verify on held-out real curves'}


def empirical_p(snr, null):
    return (1+np.sum(np.asarray(null['maxima_snr']) >= snr))/(1+len(null['maxima_snr']))


def vet(t, f, result, mass=.6, e=None, device='cpu'):
    t, f, e = clean_lightcurve(t, f, e)
    p, epoch, duration = result.period, result.epoch, result.duration
    cycle = np.rint((t-epoch)/p).astype(int)
    phase = (t-epoch+p/2) % p-p/2
    inside = abs(phase) <= duration/2
    outside = abs(phase) > duration
    baseline = np.median(f[outside]) if outside.any() else np.median(f)
    def depth(mask):
        return float(baseline-np.average(f[mask], weights=1/e[mask]**2)) if mask.any() else None
    events = []
    for n in np.unique(cycle[inside]):
        mask = inside & (cycle == n)
        events.append({'cycle': int(n), 'epoch': float(epoch+n*p), 'depth': depth(mask),
                       'n_points': int(mask.sum()),
                       'error': float(robust_sigma(f)/np.sqrt(mask.sum()))})
    depths = np.array([r['depth'] for r in events])
    errors = np.array([r['error'] for r in events])
    expected = float(transit_duration(p, REARTH_RSUN/wd_radius(mass), 0, mass))
    return {'odd_depth': depth(inside & (cycle % 2 == 1)),
            'even_depth': depth(inside & (cycle % 2 == 0)),
            'secondary_depth': depth(abs(abs(phase)-p/2) <= duration/2),
            'duration_over_central_earth': duration/expected,
            'expected_central_earth_duration_min': expected*1440,
            'n_events': len(events), 'event_depth_std': float(np.std(depths)) if len(depths) else None,
            'depth_consistency_chi2_reduced': float(np.sum(((depths-np.mean(depths))/errors)**2)/max(1, len(depths)-1)) if len(depths) else None,
            'events': events}


def single_events(t, f, e=None, durations_min=(3, 6, 10, 20, 40, 60), threshold=6.,
                  device='cpu', asymmetries=(1., 3., 6.), maximum_only=False):
    """Gap-aware asymmetric exponential matched-filter bank, with NMS.

    Fits a local intercept along with each template. Returns every separated
    peak above threshold and rise/decay ratio. Threshold is not a global FAP;
    calibrate the maximum using the identical bank on null surrogates.
    """
    t, f, e = clean_lightcurve(t, f, e)
    sigma = robust_sigma(f)
    dt = np.median(np.diff(t))
    n = int(np.ceil((t[-1]-t[0])/dt))+1
    if n > 5000000:
        raise ValueError('too many grid samples; split into observing sectors')
    index = np.rint((t-t[0])/dt).astype(int)
    # Missing cadences have zero weight, so gaps never become zero-flux dips.
    w = np.zeros(n)
    y = np.zeros(n)
    np.add.at(w, index, 1/(e/np.median(e)*sigma)**2)
    np.add.at(y, index, (np.median(f)-f)/(e/np.median(e)*sigma)**2)
    wt = torch.as_tensor(w, dtype=torch.float64, device=device)[None, None]
    yt = torch.as_tensor(y, dtype=torch.float64, device=device)[None, None]
    max_half = max(2, int(math.ceil(3*max(durations_min)/1440/dt)))
    nfft = 1 << (n+2*max_half-1).bit_length()
    wf = torch.fft.rfft(wt[0, 0], n=nfft)
    yf = torch.fft.rfft(yt[0, 0], n=nfft)
    candidates = []
    for duration in durations_min:
        dur = duration/1440
        half = max(2, int(math.ceil(3*dur/dt)))
        x = np.arange(-half, half+1)*dt
        for asym in asymmetries:
            rise, decay = dur/(1+3*asym), dur*asym/(1+3*asym)
            h = np.where(x < 0, np.exp(np.minimum(x, 0)/rise), np.exp(-np.maximum(x, 0)/decay))
            # Integrate template over an exposure using 12 midpoint samples.
            h = np.mean([np.where(x+off < 0, np.exp(np.minimum(x+off, 0)/rise),
                         np.exp(-np.maximum(x+off, 0)/decay))
                         for off in ((np.arange(12)+.5)/12-.5)*dt], axis=0)
            kernels = torch.as_tensor(np.stack([np.ones_like(h), h, h*h]),
                                      device=device, dtype=torch.float64)[:, None, :]
            kf = torch.fft.rfft(kernels[:, 0].flip(-1), n=nfft)
            sw = torch.fft.irfft(wf[None, :]*kf, n=nfft)[:, half:half+n]
            sy = torch.fft.irfft(yf[None, :]*kf[:2], n=nfft)[:, half:half+n]
            norm = sw[2]-sw[1]**2/sw[0].clamp_min(1e-30)
            numerator = sy[1]-sw[1]*sy[0]/sw[0].clamp_min(1e-30)
            score = (numerator/norm.clamp_min(1e-30).sqrt()).cpu().numpy()
            amplitude = (numerator/norm.clamp_min(1e-30)).cpu().numpy()
            score[(w == 0) | (norm.cpu().numpy() <= 0)] = -np.inf
            if maximum_only:
                i = int(np.argmax(score))
                candidates.append({'time': float(t[0]+i*dt), 'snr': float(score[i]),
                                   'depth': float(amplitude[i]), 'duration_min': float(duration),
                                   'asymmetry': float(asym)})
                continue
            peak = (score > threshold)&(score >= np.r_[-np.inf, score[:-1]])&(score >= np.r_[score[1:], -np.inf])
            for i in np.flatnonzero(peak):
                candidates.append({'time': float(t[0]+i*dt), 'snr': float(score[i]),
                                   'depth': float(amplitude[i]), 'duration_min': float(duration),
                                   'asymmetry': float(asym)})
    if maximum_only:
        return [max(candidates, key=lambda row: row['snr'])] if candidates else []
    kept = []
    for event in sorted(candidates, key=lambda row: row['snr'], reverse=True):
        if all(abs(event['time']-old['time']) > max(event['duration_min'], old['duration_min'])/2880 for old in kept):
            kept.append(event)
    return sorted(kept, key=lambda row: row['time'])


def fit_trapezoid(t, f, result, cadence=120., e=None, device='cpu'):
    """Diagnostic exposure-integrated trapezoid fit around a blind BLS peak.

    Unconstrained-by-physics depth up to 5 is deliberate: poorly deblended
    PDCSAP can go negative. This diagnostic must not silently clip that issue.
    Total duration is first-to-fourth contact, unlike the BLS box width.
    """
    from scipy.optimize import least_squares
    t, f, e = clean_lightcurve(t, f, e)
    p0, ep0 = result.period, result.epoch
    phase0 = (t-ep0+p0/2) % p0-p0/2
    use = abs(phase0) < max(3*result.duration, 60/1440)
    tt, ff, ee = t[use], f[use], e[use]
    baseline = float(np.median(f[~use])) if (~use).any() else float(np.median(f))
    # Period parameter is fractional accumulated drift in minutes at end.
    scale_p = p0/np.ptp(t)/1440
    def model(x):
        p = p0+x[0]*scale_p
        dt = (tt-(ep0+x[1]/1440)+p/2) % p-p/2
        duration, ingress, dep, level = x[2]/1440, x[2]*x[3]/1440, x[4], x[5]
        # Antiderivative of a unit symmetric trapezoid using positive ramps.
        a, b, c, d = -duration/2, -duration/2+ingress, duration/2-ingress, duration/2
        def integ(z):
            return ((np.maximum(z-a, 0)**2-np.maximum(z-b, 0)**2)
                    -(np.maximum(z-c, 0)**2-np.maximum(z-d, 0)**2))/(2*ingress)
        half = cadence/(2*DAY)
        h = (integ(dt+half)-integ(dt-half))/(2*half)
        return level-dep*h
    x0 = [0, 0, result.duration*1440*1.3, .2, np.clip(result.depth, .001, 4.9), baseline]
    bounds = ([-20, -20, .1, .005, 0, baseline-1], [20, 20, 120, .5, 5, baseline+1])
    fitted = least_squares(lambda x: (model(x)-ff)/ee, x0, bounds=bounds,
                           x_scale='jac', max_nfev=150)
    x = fitted.x
    return {'period': float(p0+x[0]*scale_p), 'epoch': float(ep0+x[1]/1440),
            'contact_duration_min': float(x[2]), 'ingress_min': float(x[2]*x[3]),
            'depth': float(x[4]), 'baseline': float(x[5]), 'converged': bool(fitted.success),
            'warning': 'diagnostic trapezoid; depth > 1 indicates nonphysical normalized flux'}


def event_null(t, f, e=None, n_null=19, alpha=.05, seed=0, device='cpu', **kwargs):
    """Maximum matched-filter calibration on inversion/within-block permutations."""
    t, f, e = clean_lightcurve(t, f, e)
    rng = np.random.default_rng(seed)
    blocks = [np.flatnonzero(np.floor((t-t[0])/.25) == b)
              for b in np.unique(np.floor((t-t[0])/.25))]
    maxima = []
    for i in range(n_null):
        if i == 0:
            null_f, null_e = 2*np.median(f)-f, e
        else:
            order = np.concatenate([rng.permutation(block) for block in blocks])
            null_f, null_e = f[order], e[order]
        events = single_events(t, null_f, null_e, threshold=0, device=device, maximum_only=True, **kwargs)
        maxima.append(max((r['snr'] for r in events), default=0.))
    rank = math.ceil((n_null+1)*(1-alpha))
    return {'threshold_snr': float(np.sort(maxima)[rank-1]) if rank <= n_null else float('inf'),
            'maxima_snr': maxima, 'alpha_requested': alpha,
            'minimum_rank_p': 1/(n_null+1),
            'method': 'inversion and within-6h-block permutation maxima; white-noise null assumption'}
