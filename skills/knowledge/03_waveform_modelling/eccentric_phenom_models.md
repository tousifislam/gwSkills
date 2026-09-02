---
id: eccentric-phenom-models
title: An expansion in e squared buys a factor of six per order, which is why 0.4 is the working limit
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Ramos-Buades, Henry & Haney (2026), arXiv:2601.03340; Planas et al. (2025), arXiv:2503.13062
source_equations: []
requires:
  - phenomenological-construction
  - eccentric-eob-and-generic-orbits
used_by: []
checks:
  - scripts/check_phenom.py
---

## Purpose

[[eccentric-eob-and-generic-orbits]] records that the eccentric sector's radiation
reaction is good to `5 %` where the circular sector's waveforms are good to `1e-3`. **The
phenomenological family reaches the same wall from a different direction and hits it at
the same eccentricity**, which is evidence the limit is in the analytics rather than in
either construction.

## Two models, one wall

| | `IMRPhenomTEHM` | `IMRPhenomXE` |
|---|---|---|
| domain | time | frequency |
| baseline | `IMRPhenomTHM` | `IMRPhenomXAS` |
| modes | `(2,2)`, `(2,1)`, `(3,3)`, `(4,4)`, `(5,5)` | `(2,2)` only |
| eccentric analytics | 3PN multipoles with spin | 3PN quasi-Keplerian, `O(e^12)` |
| validation | `28` eccentric SXS simulations | `186` eccentric SXS simulations |
| accuracy | `< 2 %` unfaithfulness | `< 3 %` for `72 %` of cases with `e < 0.4` |
| beyond `e ~ 0.4` | working limit stated as `e = 0.4` at `10 Hz` | degrades to `>~ 10 %` |

**Both assume the binary has circularized by merger** and hand over to their
quasi-circular baseline there. That is a physical assumption with a real basis, since
radiation reaction circularizes efficiently
(`skills/knowledge/02_binary_dynamics/eccentricity_evolution.md`), and it is also what lets both
models inherit a calibrated merger without recalibrating it.

**Neither is calibrated to eccentric numerical relativity.** `PRG` state this explicitly
and treat it as a feature: the accuracy comes from the analytics plus the circular
baseline, so the eccentric simulations are a test set rather than a training set. That is
the opposite of the family's usual posture ([[phenomenological-construction]]) and is
worth noting as the exception.

## Why `0.4`

`IMRPhenomXE` expands in eccentricity to `O(e^12)`, which sounds generous. The
convergence rate is what matters, and successive terms fall by `e^2` **[verified]**:

| `e` | ratio of successive terms |
|---|---|
| `0.1` | `0.01` |
| `0.2` | `0.04` |
| **`0.4`** | **`0.16`** |
| `0.6` | `0.36` |
| `0.8` | `0.64` |

**At `e = 0.4` each additional order buys only a factor of six**, and at `e = 0.6` a
factor of under three. A twelfth-order truncation is then not obviously better than an
eighth-order one, and the error is controlled by coefficients rather than by the
expansion parameter. For a geometric series the truncation error at `e = 0.8` is `4.4 %`
**[verified]**; the real expansions do worse, because post-Newtonian eccentric
coefficients grow with order, which is why the measured degradation sets in near `0.4`
rather than near `0.8`.

**So the wall is not a modelling choice.** `PRG` name "the underlying small eccentricity
expansions and additional modelling approximations" as the cause, and the convergence rate
above is the first half of that. The same limit appears in the effective-one-body family
([[eccentric-eob-and-generic-orbits]]) built from different resummations, which is what
makes it look like a property of the analytic input.

## What the two domains buy

`IMRPhenomXE` "outperforms any of the existing inspiral-merger-ringdown eccentric
waveform models" in speed, which follows from being a frequency-domain closed-form model
with a quasi-circular baseline. `IMRPhenomTEHM` carries **four subdominant modes** that
`IMRPhenomXE` does not, and eccentricity populates higher modes strongly because the
radial motion is no longer uniform. **The fast model is quadrupole-only and the multipolar
model is slower**, which is the same trade the quasi-circular family made a generation
earlier.

## Inputs and output

Input: masses, aligned spins, an eccentricity and a mean anomaly at a reference
frequency. Output: modes. **Eccentricity is reference-frequency dependent**, and
`IMRPhenomTEHM`'s `e = 0.4` limit is quoted at `10 Hz`; the same system has a smaller
eccentricity later. Quoting an eccentricity without its reference frequency specifies
nothing, on top of the definition ambiguity of
`skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md`.

## Assumptions and domain of validity

Aligned spin, and circularization by merger. The convergence-rate argument is about the
expansion parameter and assumes coefficients of comparable size, which is optimistic. The
`72 %` figure is over `186` SXS simulations with initial eccentricities up to `0.8`,
restricted to those below `0.4`; the remaining `28 %` fail the `3 %` threshold even
there.

## Conventions

`e` at a stated reference frequency, in whichever quasi-Keplerian convention the model
uses. Unfaithfulness as elsewhere in this layer. `PRG` denotes Ramos-Buades, Henry &
Haney; `PRB` Planas, Ramos-Buades, García-Quirós et al.

## Failure modes

1. **Quoting an eccentricity without its reference frequency.** The value falls
   monotonically through the inspiral, so `e = 0.4` at `10 Hz` and at `20 Hz` are
   different systems.
2. **Assuming a higher-order expansion extends the range proportionally.** At `e = 0.4`
   each order buys a factor of six and the series is coefficient-limited, not
   parameter-limited.
3. **Using either model above `e ~ 0.4`.** `IMRPhenomXE` degrades to `>~ 10 %`
   unfaithfulness, which by `1 - M <~ 1/rho^2` is unusable above `rho = 3`.
4. **Expecting the circularization assumption to hold for a dynamically formed system
   captured at small separation.** These are the systems eccentricity searches target,
   and they are outside the assumption.
5. **Comparing the two models' accuracy figures directly.** `2 %` over `28` simulations
   and `3 %` over `186` are different measurements.
6. **Using the quadrupole-only frequency-domain model for an asymmetric eccentric
   system.** Eccentricity populates higher modes, and `IMRPhenomXE` has none.
7. **Reading the absence of eccentric numerical-relativity calibration as a weakness.**
   It means the simulations are a genuine test set, which is a stronger validation than
   the family usually has.

## Boundary of this source

`PRG` and `PRB` present the models and their validation. **Neither gives the convergence
rate of the eccentricity expansion, and neither connects its working limit to the
effective-one-body family's**; both are set out here. Neither treats eccentricity
measurement, the definition ambiguity, precession combined with eccentricity, or the
astrophysical channels that would produce eccentric systems in band, which is
`skills/knowledge/08_black_hole_astrophysics/`.

## Source

Ramos-Buades, A., Henry, Q. and Haney, M. (2026). "Fast frequency-domain phenomenological
modeling of eccentric aligned-spin binary black holes." arXiv:2601.03340v2.
**Open access.**

Planas, M. de L., Ramos-Buades, A., García-Quirós, C., Estellés, H., Husa, S. and
Haney, M. (2025). "Time-domain phenomenological multipolar waveforms for aligned-spin
binary black holes in elliptical orbits." arXiv:2503.13062v1. **Open access.**
See `references/sources.md`.
