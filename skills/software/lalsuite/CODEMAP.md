# LALSuite — Code Map (abbreviated)

> **Provenance.** Mapped against lalsuite 7.26.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Overview

LALSuite (LSC Algorithm Library) is the core GW data analysis library from the LIGO/Virgo/KAGRA collaboration.
This is an abbreviated map covering waveform generation and related interfaces only.
Mapped against lalsuite 7.26.

## Package structure

```
lal/                        # Core library: constants, data types, time series, GPS time
  lal.py                    # SWIG-generated bindings to C liblal (constants, types, FFT)
  antenna.py                # Detector antenna pattern functions
  gpstime.py                # GPS <-> UTC time conversion
  series.py                 # Time/frequency series helper utilities
  utils/                    # Cache file handling, series I/O

lalsimulation/              # Waveform generation and related physics
  lalsimulation.py          # SWIG bindings to C liblalsimulation (all waveform routines)
  gwsignal/                 # Modern Python waveform interface
    core/
      waveform.py           # GravitationalWaveGenerator base class
      waveform_conditioning.py  # Tapering, padding, high-pass filtering
      parameter_conventions.py  # Standard parameter names and units
      gw.py                 # GravitationalWaveDict container for modes
    models/
      pyseobnr_model.py     # pySEOBNR model plugin
  nrfits/                   # NR-calibrated remnant fits
    eval_fits.py            # eval_nrfit() dispatcher
    NRSur7dq4Remnant.py     # NRSur7dq4 remnant model (mass, spin, kick)
    NRSur3dq8Remnant.py     # NRSur3dq8 remnant model
    pn_spin_evolution_wrapper.py  # PN spin evolution to ISCO
  tilts_at_infinity/        # Spin tilt evolution from infinite separation
```

## Key waveform generation interfaces

| Function | Domain | Returns |
|---|---|---|
| `SimInspiralChooseTDWaveform(...)` | Time | `(hplus, hcross)` as `REAL8TimeSeries` |
| `SimInspiralChooseFDWaveform(...)` | Frequency | `(hplus, hcross)` as `COMPLEX16FrequencySeries` |
| `SimInspiralChooseTDModes(...)` | Time | `SphHarmTimeSeries` (all modes) |
| `SimInspiralChooseFDModes(...)` | Frequency | `SphHarmFrequencySeries` (all modes) |
| `SimInspiralFD(...)` / `SimInspiralModesTD(...)` | Either | Dict-based interface with `LALDict` params |

Newer interface via `gwsignal`: `GravitationalWaveGenerator` subclasses with `generate_td_modes()` / `generate_fd_polarizations()`.

## Approximant system

Waveform models are identified by integer enum values. Key functions:
- `GetApproximantFromString("IMRPhenomXHM")` — string to enum
- `GetStringFromApproximant(97)` — enum to string
- `SimInspiralImplementedTDApproximants()` / `SimInspiralImplementedFDApproximants()` — list available

Common approximants (enum values may vary by version):
- `IMRPhenomD` (73), `IMRPhenomXHM` (97), `IMRPhenomTPHM` (106) — Phenom family
- `SEOBNRv5_ROM` (107), `SEOBNRv5EHM` (36) — SEOBNR family
- `NRSur7dq4` (93), `NRHybSur3dq8` (95) — NR surrogates
- `TEOBResumS` (102) — EOB model

## Constants and units

All quantities in SI. Key constants in `lal`:
- `MSUN_SI = 1.988e30` kg — solar mass
- `MTSUN_SI = 4.925e-6` s — solar mass in seconds (GM/c^3)
- `MRSUN_SI = 1476.6` m — solar mass in meters (GM/c^2)
- `PC_SI = 3.086e16` m — parsec
- `C_SI = 2.998e8` m/s, `G_SI = 6.674e-11` m^3/(kg s^2)

Waveform functions expect: masses in kg, distance in m, spins dimensionless, frequencies in Hz.

## NR remnant fits

`lalsimulation.nrfits.eval_fits.eval_nrfit(model_name, fit_type, ...)`:
- `model_name`: `"NRSur7dq4Remnant"`, `"NRSur3dq8Remnant"`
- `fit_type`: `"FinalMass"`, `"FinalSpin"`, `"RecoilKick"`, `"PeakLuminosity"`

## Common usage pattern

```python
import lal
import lalsimulation as ls

approx = ls.GetApproximantFromString("IMRPhenomXHM")
hp, hc = ls.SimInspiralChooseTDWaveform(
    m1=30*lal.MSUN_SI, m2=20*lal.MSUN_SI,
    s1x=0, s1y=0, s1z=0.3, s2x=0, s2y=0, s2z=-0.1,
    distance=400*1e6*lal.PC_SI,  # 400 Mpc
    inclination=0.0, phiRef=0.0,
    longAscNodes=0, eccentricity=0, meanPerAno=0,
    deltaT=1.0/4096, f_min=20.0, f_ref=20.0,
    params=None, approximant=approx)
t = hp.epoch.gpsSeconds + hp.deltaT * np.arange(hp.data.length)
```
