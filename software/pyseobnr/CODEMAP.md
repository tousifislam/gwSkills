# pyseobnr — Code Map

> **Provenance.** Mapped against pyseobnr 0.3.6.
> Every path below is relative to the repository root (or, for pip-only packages,
> to the installed package root). No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Overview

Python implementation of the SEOBNRv5 family of effective-one-body waveform models for compact binary coalescences. Supports aligned-spin (SEOBNRv5HM), precessing (SEOBNRv5PHM), and eccentric (SEOBNRv5EHM) configurations with higher-order modes.

## Directory structure

```
pyseobnr/
  generate_waveform.py       # Top-level user API (GenerateWaveform class)
  models/
    model.py                 # Abstract Model base class
    common.py                # VALID_MODES, VALID_MODES_ECC lists
    SEOBNRv5Base.py          # Shared model base with pSEOBNR support
    SEOBNRv5HM.py            # Aligned-spin + precessing model (SEOBNRv5HM_opt, SEOBNRv5PHM_opt)
    SEOBNRv5EHM.py           # Eccentric aligned-spin model (SEOBNRv5EHM_opt)
  eob/
    hamiltonian/
      hamiltonian.py         # Abstract Hamiltonian, Hamiltonian_v5PHM classes
      *.so                   # Cython: aligned (Ham_align_*), precessing (Ham_AvgS2precess_*)
    dynamics/
      integrate_ode.py       # Aligned-spin ODE integration (compute_dynamics_opt)
      integrate_ode_prec.py  # Precessing dynamics (compute_dynamics_quasiprecessing)
      integrate_ode_ecc.py   # Eccentric dynamics (compute_dynamics_ecc_opt)
      initial_conditions_*.py  # IC solvers for aligned, precessing, eccentric
      postadiabatic_C*.so    # Cython post-adiabatic dynamics
      rhs_aligned*.so        # Cython RHS evaluators
    waveform/
      compute_hlms.py        # IMR mode construction, NQC corrections
      compute_MR.py          # Merger-ringdown ansatze (amplitude + phase)
      compute_antisymmetric.py  # Antisymmetric mode corrections
      waveform*.so           # Cython: RR force, Newtonian prefixes, hlm computation
    fits/
      EOB_fits.py            # QNM frequencies (via qnm package), NQC coefficients
      IV_fits.py             # Input-value fits (amplitude/phase at attachment)
      MR_fits.py             # Merger-ringdown calibration fits
      fits_Hamiltonian.py    # Hamiltonian calibration: a6, dSO, NR_deltaT
      GSF_fits.py            # GSF amplitude corrections
      antisymmetric_modes.py # Antisymmetric mode fits
    utils/
      containers.so          # Cython EOBParams container
      utils.py               # Interpolation, time-of-peak utilities
      utils_precession_opt.py  # Frame rotations, quaternion angles, SWSH
      utils_eccentric.py     # Eccentric orbital element utilities
      math_ops_opt.py        # Optimized math (norms, etc.)
      nr_utils.py            # NR remnant formulas (UIB2016, HBR2016)
      waveform_ops.py        # Frame-invariant amplitude
  auxiliary/
    mode_mixing/             # (3,2)/(2,2) mode-mixing treatment
    interpolate/             # Vector spline interpolation
    external_models/         # Interface to external waveform models
  plugins/
    pycbc_plugin.py          # PyCBC waveform generator plugin
    bilby_plugin.py          # Bilby PE plugin
    gwsignal_plugin.py       # GWSignal interface
```

## Module guide

- **`generate_waveform`** — Main entry point. `GenerateWaveform` class accepts a parameter dict and produces TD/FD polarizations or modes. Dispatches to SEOBNRv5HM, SEOBNRv5PHM, or SEOBNRv5EHM.
- **`models`** — Concrete model implementations. Each model class orchestrates the full IMR pipeline: initial conditions, dynamics integration, inspiral waveform, NQC corrections, merger-ringdown attachment, and (for precessing) frame rotations.
- **`eob.hamiltonian`** — EOB Hamiltonian evaluation. Abstract base classes in Python; performance-critical implementations in Cython `.so` extensions.
- **`eob.dynamics`** — ODE integration of the EOB equations of motion using GSL integrators (pygsl_lite). Separate integrators for aligned-spin, precessing, and eccentric. Post-adiabatic approximation in Cython for speed.
- **`eob.waveform`** — Waveform mode construction: factorized inspiral modes, NQC corrections, merger-ringdown ansatz attachment. Cython extensions for radiation-reaction force and eccentric mode corrections.
- **`eob.fits`** — NR-calibrated fits: QNM frequencies, input-value fits at the attachment point, merger-ringdown amplitude/phase coefficients, Hamiltonian gauge parameters (a6, dSO), GSF corrections.
- **`eob.utils`** — Shared utilities: EOBParams container (Cython), dynamics interpolation, precession frame rotations via quaternions, eccentric orbital elements, NR remnant formulas.
- **`auxiliary`** — Mode mixing (for the (3,2) mode), vector spline interpolation, external model interfaces.
- **`plugins`** — Integration with PE frameworks: PyCBC, Bilby, GWSignal. Each wraps `GenerateWaveform` with framework-specific conventions.

## Dependencies

**Hard:** numpy, scipy, lal, lalsimulation, pygsl_lite, numba, qnm, quaternion, scri

**Optional:** pycbc (plugin), bilby (plugin)

## Entry points

```python
from pyseobnr.generate_waveform import GenerateWaveform

params = {
    "approximant": "SEOBNRv5HM",  # or "SEOBNRv5PHM", "SEOBNRv5EHM"
    "mass1": 50.0,
    "mass2": 30.0,
    "spin1z": 0.5,
    "spin2z": 0.3,
    "f22_start": 20.0,
    "deltaT": 1.0 / 4096,
}
wf = GenerateWaveform(params)
hp, hc = wf.generate_td_polarizations()
hlm = wf.generate_td_modes()
```
