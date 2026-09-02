# gwtools — Code Map

> **Provenance.** Mapped against gwtools 1.2.0.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Overview

Low-level gravitational wave utility library by Scott Field, Chad Galley, and Jonathan Blackman. Provides mass/spin parameter conversions, waveform amplitude/phase extraction, multi-mode alignment and matching, inner products and mismatches, spin-weighted spherical harmonics, quaternion-based frame rotations, and LAL waveform interfaces.

## Directory structure

```
gwtools/
  __init__.py          # Re-exports from gwtools, const, harmonics
  const.py             # Physical constants (G, Msun, c, Msuninsec, PC_SI)
  gwtools.py           # Core utilities: parameter conversions, waveform manipulation, matching, LAL interfaces
  gwutils.py           # Tapering windows (Planck/cosine), FFT routines, frequency-domain mode evaluation
  harmonics.py         # Spin-weighted spherical harmonics sYlm (Reisswig implementation)
  mismatch.py          # Inner products, overlap errors, mismatches optimized over time/polarization shifts, CalE error
  rotations.py         # Quaternion algebra, coprecessing/corotating frame transformations via GWFrames
```

## Module guide

### const.py
Physical constants (CODATA 2018 via LAL 6.21): `G`, `Msun`, `c`, `Msuninsec`, `PCinm`, `gamma_E`. Cross-checks values against `lal` at import time.

### gwtools.py
The main module. Key function groups:
- **Parameter conversions**: `m1m2_to_Mc`, `q_to_nu`, `nu_to_q`, `Mq_to_m1m2`, `Chi1M1Chi2M2_to_chiE`, `q_to_delta`, etc.
- **Waveform manipulation**: `amp_phase`, `phase`, `modify_phase`, `coordinate_time_shift`, `remove_amplitude_zero`, `interpolate_h`, `spline_f`
- **Orbital quantities**: `orbital_phase_from_hlm`, `orbital_frequency_from_hlm`, `fgwisco`
- **Alignment and matching**: `minimize_norm_error` (single-mode), `minimize_norm_error_multi_mode` (multi-mode with z-rotation), `h_sphere_builder`
- **Energy/flux**: `energy_flux_from_modes`, `bondi_mass_binary` (Eq. 2-5 of arXiv:1802.04276)
- **Unit conversion**: `geo_to_SI`, `dimensionless_time`, `dimensionless_frequency`
- **LAL wrappers**: `EOBNRv2_LAL`, `generate_LAL_modes`, `fft_timeseries`, `aLIGOZeroDetHighPower`
- **Mode format**: `modes_dict_to_list`, `modes_list_to_dict`
- **sxs memory**: `sxs_memory` wrapper around `sxs.waveforms.memory.add_memory`

### gwutils.py
- **Windows**: `window` (Planck or cosine taper), `windowWaveform`, `windowWaveformV2`
- **FFT**: `freqDomainWaveform` (zero-padded FFT), `freqDomainModes`, `freqDomainWaveformFromModes` (evaluates on sphere with polarization angle)
- **Polarizations**: `hp_hc_from_freqDomain_modes`

### harmonics.py
Spin-weighted spherical harmonics via recursion. Key function: `sYlm(s, ll, mm, theta, phi)` returns a complex number.

### mismatch.py
- **Inner products**: `inner_complex`, `inner` (real part), `inner_complex_timeshift_series` (via inverse FFT)
- **Mismatch**: `mismatch(h1, h2, psd, df)` minimizes overlap error over time and polarization shifts
- **Multi-mode errors**: `mathcal_E_error_from_mode_dict` (Eq. 21 of arXiv:1701.00550), `mathcal_E_mode_contributions_from_mode_dict`
- **Helpers**: `modes_to_hf` (sum modes on sphere), `overlap_err`

### rotations.py
Quaternion-based frame transformations (requires GWFrames). Key functions:
- `multiplyQuats`, `quatInv`, `zRotationQuat` — quaternion algebra
- `coprecessingQuat`, `corotatingQuat` — frame finding via GWFrames
- `rotateWaveform`, `transformWaveform` — apply frame rotations to mode data
- `minRotQuat_to_phases`, `phases_to_minRotQuat` — decompose minimal-rotation quaternions
- `precession_alignment` — align waveform at a reference time (z-direction + phase)
- `filteredCoprQuat` — coprecessing frame with orbital-timescale oscillations filtered out

## Dependencies

- **Hard**: numpy, scipy
- **Optional**: lal, lalsimulation (for LAL wrappers, PSD, constants), GWFrames (for rotations module), sxs (for memory wrapper), rompy (for `fit_peak`)

## Entry points

```python
import gwtools

# Parameter conversion
Mc = gwtools.m1m2_to_Mc(30, 20)
nu = gwtools.q_to_nu(1.5)

# Waveform decomposition
A, phi = gwtools.amp_phase(h22)

# Mismatch
from gwtools.mismatch import mismatch
mm, dt, psi = mismatch(h1_fd, h2_fd, psd=psd_array, df=0.1)

# Multi-mode error
from gwtools.mismatch import mathcal_E_error_from_mode_dict
err = mathcal_E_error_from_mode_dict(ref_modes, model_modes)

# Unit conversion
t_SI, h_SI = gwtools.geo_to_SI(t_geo, h_geo, M_tot=60, dist_mpc=400)
```
