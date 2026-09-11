---
name: qnm
description: >
  Kerr quasinormal mode frequencies, separation constants and spherical-spheroidal
  mixing coefficients, by Leaver's continued fraction with caching. Load this before
  computing a ringdown frequency, checking an eikonal approximation, or using mixing
  coefficients. Covers the caching and download behaviour that surprises first-time
  users, the sign convention on `Im(omega)`, and why the returned mixing array is
  indexed from `l_min` rather than from `l`.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants, perturbation_theory]
package: qnm
mapped_against: "qnm 0.4.4, installed package state of 2026-09-01"
repository: https://github.com/BlackHolePerturbationToolkit/qnm
repository_access: public
pypi: https://pypi.org/project/qnm/
documentation: repository README and https://qnm.readthedocs.io
related: [qnmfits, bhptoolkit, scri, sxs]
knowledge:
  - knowledge/04_black_holes/kerr_qnm_spectrum.md
  - knowledge/04_black_holes/spherical_spheroidal_mode_mixing.md
  - knowledge/04_black_holes/light_ring_and_the_eikonal_correspondence.md
---

# qnm

Stein's `qnm` computes Kerr quasinormal mode frequencies by Leaver's continued
fraction, following spin sequences from the Schwarzschild limit. **It is the package
this repository's own checks use**: `skills/knowledge/04_black_holes/scripts/check_light_ring.py`
calls it to test the eikonal correspondence against exact frequencies.

A member of the [Black Hole Perturbation Toolkit](../bhptoolkit/SKILL.md).

## Links

| | |
|---|---|
| Repository | https://github.com/BlackHolePerturbationToolkit/qnm |
| PyPI | https://pypi.org/project/qnm/ |
| Documentation | https://qnm.readthedocs.io |
| Toolkit | https://bhptoolkit.org/tools/ |

Install with `pip install qnm`.

## Entry point

```python
import qnm

seq = qnm.modes_cache(s=-2, l=2, m=2, n=0)     # a KerrSpinSeq, not a number
omega, A, C = seq(a=0.7)                        # evaluate at dimensionless spin
```

`modes_cache(s, l, m, n)` returns a **spin sequence object**, not a frequency.
Calling it at a spin returns three things:

| | |
|---|---|
| `omega` | complex `M omega`, dimensionless |
| `A` | complex angular separation constant |
| `C` | array of spherical-spheroidal mixing coefficients |

## Conventions and traps

**`Im(omega) < 0` for a decaying mode.** The convention is `e^(-i omega t)`, matching
`skills/knowledge/04_black_holes/quasinormal_mode_definition.md`. A package returning the
conjugate is using the other convention; check the sign before combining sources.

**`omega` is dimensionless `M omega`.** Multiply by `c^3/(G M)` for radians per second,
or divide by `G M/c^3` in seconds. For `30 M_sun`, `G M/c^3 = 1.48e-4 s`.

**The mixing array `C` is indexed from `l_min`, not from `l`.** For `s = -2, m = 2`,
`l_min = 2`, so `C[0]` is the `l = 2` coefficient; for other `(s, m)` the offset
changes. `qnm.angular.l_min(s, m)` gives it. Indexing `C` by `l` directly is wrong
whenever `l_min != 0`, and it fails silently.

**First use downloads and caches data.** `qnm.download_data()` fetches precomputed
spin sequences; `modes_cache` then loads from `qnm.cached.get_cachedir()`. A first
call in a fresh environment may block on network. In an offline or sandboxed
environment, download once beforehand.

**The cache is keyed on `(s, l, m, n)`.** Repeated calls at different spins reuse one
sequence, which is why looping over spin is cheap and looping over `(l, m, n)` is not.

**`n` is the overtone index**, `n = 0` the fundamental. Overtone ordering follows
`skills/knowledge/04_black_holes/quasinormal_mode_definition.md`; do not assume a package's
`n` matches a paper's without checking.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `radial.py` and `angular.py` hold
the Leaver machinery, `contfrac.py` the Lentz continued-fraction evaluator,
`spinsequence.py` follows a mode from `a = 0` upward, `cached.py` manages the on-disk
cache, and `schwarzschild/` holds the `a = 0` starting points.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map
describes `qnm 0.4.4`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `__init__.py` for the exported surface,
then the module named above for the behaviour you need, then verify with a call whose
answer you already know. For this package the Schwarzschild `l = 2, n = 0` frequency
`M omega = 0.3737 - 0.0890i` is a good probe.
