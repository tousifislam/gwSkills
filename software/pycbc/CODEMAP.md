# PyCBC — Code Map (abbreviated)

> **Provenance.** Mapped against PyCBC 2.11.0.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

This is an abbreviated map covering the modules most relevant to waveform generation, matched filtering, and data analysis. PyCBC is a large package (~40 submodules); only key interfaces are documented here.

## Package structure

| Module | Description |
|---|---|
| `pycbc.types` | Core data containers: `TimeSeries`, `FrequencySeries`, `Array` with GPU-transparent backends |
| `pycbc.waveform` | GW template generation (TD and FD), wraps LALSimulation approximants and native models |
| `pycbc.filter` | Matched filtering, overlap, match, Q-transform, resampling |
| `pycbc.psd` | Analytical and estimated power spectral densities (aLIGO, Virgo, CE, ET, LISA) |
| `pycbc.noise` | Gaussian noise generation from a PSD (`pycbc.noise.gaussian`) |
| `pycbc.detector` | Detector geometry, antenna patterns, time delays (`ground.py`, `space.py`) |
| `pycbc.tmpltbank` | Template bank construction: stochastic, lattice, and brute-force placement |
| `pycbc.inject` | Signal injection into strain data |
| `pycbc.strain` | Strain data I/O, conditioning, gating |
| `pycbc.fft` | FFT backends (FFTW, MKL, numpy, CUDA) |
| `pycbc.inference` | Bayesian PE framework (samplers: emcee, dynesty, etc.) |
| `pycbc.catalog` | GWTC catalog access |
| `pycbc.conversions` | Mass, spin, and remnant parameter conversions |
| `pycbc.pnutils` | Post-Newtonian utility functions |
| `pycbc.events` | Trigger ranking, coincidence, significance estimation |
| `pycbc.distributions` | Prior distributions for PE |
| `pycbc.population` | Population models and selection effects |
| `pycbc.frame` | GWF frame file I/O |

## Key interfaces

### Waveform generation (`pycbc.waveform.waveform`)

- `get_td_waveform(**kwargs)` — generate time-domain waveform; returns `(hp, hc)` as `TimeSeries`
- `get_fd_waveform(**kwargs)` — generate frequency-domain waveform; returns `(hp, hc)` as `FrequencySeries`
- `get_fd_waveform_sequence(**kwargs)` — evaluate FD waveform at arbitrary frequency points
- `td_approximants()` / `fd_approximants()` — list available approximant names
- Key kwargs: `approximant`, `mass1`, `mass2`, `spin1z`, `spin2z`, `delta_t`/`delta_f`, `f_lower`, `distance`

### Matched filtering (`pycbc.filter.matchedfilter`)

- `match(vec1, vec2, psd=, low_frequency_cutoff=)` — overlap maximized over time and phase; returns `(match, index, [phase])`
- `overlap(vec1, vec2, psd=)` — inner product normalized by sigmas (no time maximization)
- `overlap_cplx(vec1, vec2, psd=)` — complex-valued overlap
- `matched_filter(template, data, psd=)` — full SNR time series
- `sigma(htilde, psd=)` — optimal SNR normalization
- `sigmasq(htilde, psd=)` — squared norm of waveform weighted by PSD

### Data types (`pycbc.types`)

- `TimeSeries(data, delta_t=, epoch=)` — uniformly sampled time series
- `FrequencySeries(data, delta_f=, epoch=)` — uniformly sampled frequency series
- Both inherit from `Array` (numpy-backed, GPU-transparent via scheme system)

## Common usage patterns

```python
from pycbc.waveform import get_td_waveform
from pycbc.filter import match
from pycbc.psd import aLIGOZeroDetHighPower

hp, hc = get_td_waveform(approximant='IMRPhenomD',
                         mass1=30, mass2=30,
                         delta_t=1.0/4096, f_lower=20,
                         distance=1)

m, idx = match(hp, hp, psd=psd, low_frequency_cutoff=20.)
```
