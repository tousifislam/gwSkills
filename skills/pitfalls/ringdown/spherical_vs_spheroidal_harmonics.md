---
id: spherical-vs-spheroidal-harmonics
title: The spherical (3,2) ringdown channel is mostly leaked (2,2)
domain: ringdown
version: 0.1.0
severity: high
tempting_inference: I extracted the (3,2) spherical harmonic and fitted its ringdown, therefore I measured the (3,2) quasinormal mode.
requires: [spherical-spheroidal-mode-mixing, ringdown-mode-mixing, kerr-qnm-spectrum, spherical-harmonic-modes]
software: [qnm, scri, sxs, qnmfits]
sources: [derived]
checks: scripts/check_ringdown_pitfalls.py
---

## Tempting inference

```
premise      numerical waveforms are decomposed in spin-weighted SPHERICAL harmonics
premise      quasinormal modes are SPHEROIDAL
premise      I fitted the (3,2) spherical channel
conclusion   therefore I measured the (3,2) quasinormal mode
                       ^ the two bases are not the same basis
```

## Why it is wrong

Ringdown modes are spheroidal and the data are spherical, and the two bases are related by
a spin-dependent mixing that is exactly zero only at zero spin. **A spheroidal `(2,2)`
mode leaks into the spherical `l = 3` channel**, and because the `(2,2)` is by far the
loudest mode, a small leakage fraction can exceed the entire genuine `(3,2)` signal.

## The demonstration

At a typical remnant spin `a = 0.69`, the `(2,2)` spheroidal mode carries about `6.9 %` of
its amplitude in the `l = 3` spherical channel, so contamination equals signal when

```
A_22 / A_32  =  14.4
```

Measured with `IMRPhenomXHM`, that ratio runs from `22` to `49` across the parameter
space, so **the spherical `(3,2)` channel is between `1.5` and `3.4` times more
contamination than signal** **[verified]**. It is not a correction to the measurement; it
is the majority of it.

Two further facts decide when this bites. **At zero spin the mixing is exactly zero**, so
a test at low spin will not reveal the problem. And **only modes sharing the same `m` mix**,
which is why `(3,2)` alone among the commonly modelled modes needs the treatment, and why
an analysis that handles `(3,3)` correctly can still be wrong about `(3,2)`.

## Symptoms

- A `(3,2)` ringdown frequency that comes out close to the `(2,2)` frequency rather than
  its own.
- Extracted `(3,2)` amplitude scaling with the `(2,2)` amplitude rather than with the
  source asymmetry.
- Agreement with theory at low remnant spin and disagreement at high spin.
- A `(3,2)` measurement that changes when the extraction radius or the frame changes,
  because the mixing is frame dependent.

## Correct practice

- **Fit in the spheroidal basis, or model the mixing explicitly.** The mixing coefficients
  are computable; `qnm` returns them alongside the frequencies.
- Check the mixing coefficient at the actual remnant spin before deciding whether the
  channel is usable.
- Remember that the array of mixing coefficients is indexed from `l_min`, not from `l`,
  which is a separate and silent indexing trap the `qnm` code map records.
- Validate at high spin, not low, since the effect vanishes at `a = 0`.

## Related

[[spherical-spheroidal-mode-mixing]] gives the formalism, [[ringdown-mode-mixing]] the
waveform-model consequence. Note also that the time-domain Phenom family does not carry
`(3,2)` at all, which the `phenomxpy` code map records: **the mode most affected by mixing
is the one a whole model family omits.**

## Sources

Derived here, mixing coefficients from `qnm` 0.4.4, amplitude ratios measured with
`IMRPhenomXHM` through `LALSuite`. Reproduced by `scripts/check_ringdown_pitfalls.py`.
