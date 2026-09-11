---
name: phenomxpy
description: >
  Pure-Python implementation of the IMRPhenomT time-domain family, including the
  precessing IMRPhenomTP and IMRPhenomTPHM, numba-accelerated on CPU and cupy on GPU.
  Load this before generating a time-domain Phenom waveform outside LALSuite, before
  reasoning about which modes the T family actually carries, or when a mode you
  requested is missing from the output. Covers the silent mode-array pruning, the
  absence of the (3,2) mode, the odd-mode removal at equal mass, and the swappable
  physical-constants backend.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: phenomxpy
mapped_against: "phenomxpy at commit 4121faf, 2026-06-23, read 2026-09-02"
repository: https://gitlab.com/imrphenom-dev/phenomxpy
repository_access: public
pypi: https://pypi.org/project/phenomxpy/
documentation: https://phenomxpy.readthedocs.io
related: [lalsuite, pyseobnr, teobresums, WF4Py, gwsurrogate]
knowledge:
  - knowledge/03_waveform_modelling/phenomenological_construction.md
  - knowledge/03_waveform_modelling/stationary_phase_and_the_time_domain_families.md
  - knowledge/03_waveform_modelling/ringdown_mode_mixing.md
  - knowledge/03_waveform_modelling/twisting_up_and_its_limits.md
---

# phenomxpy

García-Quirós's `phenomxpy` is a **standalone Python implementation of the
`IMRPhenomT` family**: `IMRPhenomT`, `IMRPhenomTHM`, `IMRPhenomTP` and
`IMRPhenomTPHM`. It is not a wrapper around LALSuite. The ansatz coefficients, the
precession machinery and the fits are reimplemented, with `numba` on CPU and `cupy` on
GPU, parallelised over the time array because each time point is independent.

**It is therefore a readable second lineage for the same models**, which is what makes
it useful beyond speed: a convention question that is buried in C in LALSuite is
answerable by reading Python here. It also registers itself with `gwsignal` through
entry points, so the same models appear as `PyIMRPhenomT` and friends.

## Links

| | |
|---|---|
| Repository | https://gitlab.com/imrphenom-dev/phenomxpy |
| PyPI | https://pypi.org/project/phenomxpy/ |
| Documentation | https://phenomxpy.readthedocs.io |

Install with `pip install phenomxpy`. GPU support needs `cupy` matched to the local
CUDA version, installed separately.

## Entry point

```python
from phenomxpy import IMRPhenomTHM

model = IMRPhenomTHM(params={...})
hlms = model.compute_hlms()            # modes on a time array
hp, hc = model.compute_polarizations()
```

`IMRPhenomT` is the single-mode class and takes `mode=[l, m]`. `IMRPhenomTHM` holds a
dictionary of `IMRPhenomT` objects, one per mode, in `phenT_classes`, keyed by strings
such as `"22"` with only the positive `m` present because the negative modes reuse the
same object.

## Conventions and traps

**The T family does not carry the `(3,2)` mode.** The default mode array is

```python
[[2, 2], [2, 1], [3, 3], [4, 4], [5, 5]]      # plus the negative m
```

**[verified]** by reading `phenomt/phenomt.py`. This confirms independently, in a
readable implementation, what
`skills/knowledge/03_waveform_modelling/ringdown_mode_mixing.md` establishes by running
LALSuite: the mode most affected by spherical-spheroidal mixing is the one the time
domain family does not model. **A ringdown mixing study cannot use this family.**

**An unsupported mode is dropped with a warning, not an error.** Requesting `[3, 2]`
in `mode_array` removes it and logs `Mode [3, 2] not supported`, then returns a
waveform. **If logging is not configured you get a silently incomplete waveform.**
Check the model's `mode_array` after construction, not the one you passed in.

**Odd `m` modes are removed at equal mass.** The constructor calls
`check_equal_blackholes` and drops every odd-`m` mode, logging `Equal black holes,
skipping odd modes`. This is correct physics,
`skills/knowledge/02_binary_dynamics/spherical_harmonic_modes.md` gives the parity
rule, and it means **the number of modes returned depends on the parameters**, so code
that indexes a fixed mode list breaks at `q = 1`. Requesting only odd modes at equal
mass raises `ValueError`.

**The `(2,0)` mode is opt-in.** It is not in the default array and is appended only
when `add_20_mode=True`.

**The default mode order is load bearing.** A comment in the source warns that
`numba_wigner_from_quaternions_default_modes_i` assumes it. Reordering
`default_mode_array` breaks the precession rotation rather than merely reordering the
output.

**Physical constants come from a swappable backend.** The environment variable
`PHENOMXPY_CONSTANTS` selects `lisaconstants`, `astropy` or `hardcoded`, defaulting to
`auto`. **Two runs on two machines can use different constants**, so pin the backend
with `reset_constants()` then `load_constants("astropy")` before comparing against
another code. This is the kind of difference that shows up as a small unexplained
phase offset.

**Time can be given in seconds or in `Msun`.** `compute_hlms(times=...)` accepts both
and raises on any other unit. Check which one a helper is handing you.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `phenomt/` holds the models, their
ansatz coefficients and the numba kernels, `precession/` holds four independent
approaches to the precession angles including MSA and a numerical solver, `fft.py`
does the time-to-frequency conversion with LAL-style conditioning, and
`gwsignal_wrapper.py` exposes the models to `gwsignal`.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map
describes commit `4121faf`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md):
read `phenomxpy/__init__.py` for the exported surface, then `phenomt/phenomt.py` for
mode handling, then verify with a call whose answer you know. Check the version with

```python
import phenomxpy
print(phenomxpy.__version__)
```

A good probe: construct `IMRPhenomTHM` at `q = 1` and inspect `model.mode_array`. If
the odd modes are still there, the equal-mass pruning described above has changed.
