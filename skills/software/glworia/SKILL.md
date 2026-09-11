---
name: glworia
description: >
  Computes the wave-optics amplification factor for gravitational-wave lensing, including
  the diffraction regime where geometric optics fails, with interpolation tables and a
  bilby parameter-estimation layer. Load this before treating a low-mass lens, or when
  images stop being separable. Covers why the diffraction integral is hard, the
  interpolation that makes inference feasible, and the regime boundary against
  geometric optics.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lensing]
package: glworia
mapped_against: "glworia at commit dbedd36, 2024-03-22, read 2026-09-02"
repository: https://github.com/mhycheung/glworia
repository_access: public
pypi: https://pypi.org/project/glworia/
documentation: repository README
related: [lensinggw, modwaveforms, gw_lensing, bilby, jaxqualin]
knowledge:
  - knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md
  - knowledge/06_propagation_and_cosmology/short_wave_expansion.md
  - knowledge/01_fundamentals/geometric_optics_regime.md
  - knowledge/07_detection_and_inference/posterior_sampling_and_calibration.md
---

# glworia

Cheung's `glworia` computes the **wave-optics amplification factor** `F(f)` for
gravitational-wave lensing: the full diffraction integral rather than the sum over
stationary points that geometric optics gives.

**This is the regime that makes gravitational-wave lensing different from the
electromagnetic case.** `skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md`
establishes that geometric optics is contained in the stationary-phase approximation as a
limit; when the wavelength is comparable to the lens's Schwarzschild scale, that limit
fails and the amplification factor must be evaluated as the full integral.
`skills/knowledge/01_fundamentals/geometric_optics_regime.md` gives the condition.

## Links

| | |
|---|---|
| Repository | https://github.com/mhycheung/glworia |
| PyPI | https://pypi.org/project/glworia/ |
| Documentation | repository README |

## Entry point

Two stages, and the separation is the design:

```python
from glworia.amp import amplification_factor, lens_model
# 1. precompute interpolation tables over the lens parameter space
# 2. evaluate F(f) fast inside a likelihood
```

`scripts/do_interpolation.py` builds the tables; `scripts/PE_full.py` runs the inference;
`glworia/pe/` holds the bilby-facing waveform and prior.

## Conventions and traps

**The diffraction integral is oscillatory and that is the whole difficulty.** `F(f)` is an
integral of `exp(i f T(x))` over the lens plane, and at high frequency the integrand
oscillates arbitrarily fast. **A naive quadrature does not converge**, which is why the
package exists and why the answer is precomputed rather than evaluated inside a sampler.

**So the interpolation table is part of the analysis, not a cache.** Its parameter range and
resolution bound what the inference can recover. **Outside the tabulated range the result is
an extrapolation**, which is the trap that
`skills/pitfalls/surrogate_modeling/mean_error_hides_worst_case.md` states in general: a
smooth extrapolation looks like an answer.

**Wave optics and geometric optics are different regimes, not different accuracies.** In
the diffraction regime there are no separate images to count, so quantities that
[`../lensinggw/SKILL.md`](../lensinggw/SKILL.md) returns, image positions, individual time
delays, per-image Morse phases, **do not exist as such**. Asking this package for them is a
category error, and asking the geometric code for a low-mass lens gives images that are not
resolvable in principle.

**The frequency dependence is the signature.** Because `F` depends on `f`, wave-optics
lensing imprints a **frequency-dependent** amplitude and phase on the waveform, unlike the
achromatic magnification of geometric optics. That is what makes it separable from a
distance rescaling, and it is why the effect is detectable at all.

**Low lens mass is the regime, not low magnification.** The relevant comparison is the
wave period against the lens's light-crossing time, so it is set by `M_lens f` rather than
by how strong the lensing is.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `amp/amplification_factor.py` computes
`F`, `amp/lens_model.py` the lens potentials, `amp/frequency_domain.py` the frequency-domain
assembly, `amp/load_interp.py` the tables, and `pe/` the bilby waveform and prior.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `dbedd36`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`glworia/amp/amplification_factor.py` for the integral, then `scripts/do_interpolation.py`
to see what is tabulated, since that defines the usable parameter space.

A good probe: evaluate `F(f)` at high frequency for a point-mass lens and confirm it
approaches the geometric-optics result, two images with the analytic magnifications and a
relative Morse phase. **The high-frequency limit of the wave-optics answer must reproduce
the geometric one**, and that comparison is the cleanest available check on both packages
at once.
