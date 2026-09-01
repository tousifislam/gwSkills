---
name: gwtools
description: >
  A low-level gravitational wave utility library: mass and spin parameter conversions,
  amplitude and phase extraction, multi-mode alignment and matching, inner products and
  mismatches, spin-weighted spherical harmonics, quaternion frame rotations, tapering and
  FFT routines, and geometric-to-SI unit conversion. Load this when you need a conversion,
  an alignment, or a mismatch and do not want to reimplement it.
version: 0.1.0
maturity: provisional
kind: software-map
package: gwtools
mapped_against: "gwtools 1.2.0"
repository: https://bitbucket.org/chadgalley/gwtools
repository_access: public
pypi: https://pypi.org/project/gwtools/
documentation: repository README
related: [gwsurrogate, gwModels, gwModeller, gw_remnant, BHPTutils, matched-filtering-and-mismatch]
---

# gwtools

The shared utility layer under `gwsurrogate`, `gwModels`, `gwModeller`, `gw_remnant` and
`BHPTutils`. Small, stable, and heavily depended upon, which makes its conventions the de
facto conventions of that whole family of packages.

Hosted on Bitbucket, not GitHub.

## Links

| | |
|---|---|
| Repository | https://bitbucket.org/chadgalley/gwtools |
| PyPI | https://pypi.org/project/gwtools/ |
| Install | `pip install gwtools` |
| Import | `import gwtools` |
| Documentation | repository README; the docstrings are the reference |

## What it is for

| Task | Where to go |
|---|---|
| Mass and spin conversions | `gwtools.{m1m2_to_Mc, q_to_nu, nu_to_q, Mq_to_m1m2, ...}` |
| Amplitude and phase | `gwtools.amp_phase`, `phase`, `modify_phase` |
| Orbital phase and frequency from modes | `orbital_phase_from_hlm`, `orbital_frequency_from_hlm` |
| Alignment over time and phase | `minimize_norm_error`, `minimize_norm_error_multi_mode` |
| Mismatch and inner products | `gwtools.mismatch` module |
| Multi-mode error `mathcal_E` | `mismatch.mathcal_E_error_from_mode_dict` |
| Spin-weighted spherical harmonics | `harmonics.sYlm(s, l, m, theta, phi)` |
| Frame rotations (needs GWFrames) | `rotations.py` |
| Tapering, FFT, frequency-domain modes | `gwutils.py` |
| Geometric to SI | `geo_to_SI`, `dimensionless_time`, `dimensionless_frequency` |
| Energy flux and Bondi mass | `energy_flux_from_modes`, `bondi_mass_binary` |
| Physical constants | `const.py` (cross-checked against `lal` at import) |

## Minimal use

```python
import gwtools
from gwtools.mismatch import mismatch, mathcal_E_error_from_mode_dict

Mc = gwtools.m1m2_to_Mc(30, 20)
A, phi = gwtools.amp_phase(h22)
mm, dt, psi = mismatch(h1_fd, h2_fd, psd=psd_array, df=0.1)
t_SI, h_SI = gwtools.geo_to_SI(t_geo, h_geo, M_tot=60, dist_mpc=400)
```

## Conventions and traps

- `gwtools.mismatch.mismatch` minimizes over time and polarization shifts. That is a
  different quantity from `pycbc.filter.match`, which maximizes overlap over time and
  phase on a discrete grid. The two do not have to agree, and comparing a `gwtools`
  mismatch against a PyCBC one without saying which is which is a common source of
  factor-level confusion. See
  [`mismatch_in_practice`](../../knowledge/07_detection_and_inference/mismatch_in_practice.md).
- `mathcal_E_error_from_mode_dict` implements the multi-mode error of arXiv:1701.00550
  Eq. (21). It is not a mismatch and should not be reported as one.
- `const.py` cross-checks its constants against `lal` at import time when `lal` is
  present, so a mismatch there is a real environment problem, not noise.
- `rotations.py` requires GWFrames, which is not pip-installable and is frequently
  absent. Import failures in that module are expected, not broken.
- Mode dictionaries use `(l, m)` tuple keys; `modes_dict_to_list` and `modes_list_to_dict`
  convert to the list form some older code expects.

## Structure

`CODEMAP.md` in this directory maps the seven modules and groups the functions of the
main `gwtools.py` module by purpose, which is the only practical way to navigate it.

## Falling back to exploration

Mapped against **gwtools 1.2.0**.

```python
import gwtools
print(getattr(gwtools, "__version__", "?"), gwtools.__file__)
```

This package is flat and small enough that
`grep -nE '^def ' "$(python -c 'import gwtools,pathlib;print(pathlib.Path(gwtools.__file__).parent)')"/*.py`
gives the complete surface in one command. Then go to
[`../EXPLORATION.md`](../EXPLORATION.md).
