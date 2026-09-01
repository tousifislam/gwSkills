---
id: cmb-and-inflationary-background
title: The inflationary background and CMB polarization
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["6.9"]
requires: [gw-frequency-bands, geometric-optics-regime]
used_by: []
checks: scripts/check_frequency_bands.py
---

## Purpose

Explain how gravitational waves with wavelengths comparable to the observable
universe are generated, why they encode the energy scale of inflation, and how a
parity argument turns CMB polarization into a gravitational-wave detector.

## The amplitude carries the inflation energy scale

Quantum fluctuations in the spacetime metric are parametrically amplified during
inflation. The amplitude to which they are amplified depends on the energy scale
`E_infl` of inflation:

```
h_rms  ~  ( E_infl / m_P )^2                                  [FH Eq. (6.9)]
```

with `m_P` the Planck mass.

**This is why the ultra-low-frequency band matters.** The inflation energy scale is
currently unknown to within many orders of magnitude, and a measurement of `h_rms`
determines it directly. The quadratic dependence cuts both ways: a factor of 10 in
`E_infl` is a factor of 100 in amplitude, so the measurement is sensitive, but a
low-scale inflation model is correspondingly invisible.

These waves have been described as the smoking-gun signature of inflation.
[`FH` Sec. 6.4]

## How amplification works

During inflation both the inflaton `phi` and the metric fluctuate. There are
**scalar** perturbations, coupled fluctuations of the inflaton and of the metric,
and **tensor** perturbations, which are gravitational waves. The Fourier modes of
both behave as harmonic oscillators in an expanding universe, and each undergoes
zero-point oscillation. The potential itself evolves as the universe expands, and
that evolution parametrically amplifies the zero-point oscillations, creating
quanta. [`FH` Sec. 6.4]

The horizon-crossing history is the same one that
[[geometric-optics-regime]] uses to argue that a super-horizon mode is not a
gravitational wave:

```
lambda < H^-1   inside the horizon    locally measurable, a GW
lambda > H^-1   outside the horizon   not locally measurable, not a GW
re-entry        inside again          a GW once more
```

**For gravitational perturbations the number of quanta generated in a mode is
proportional to the factor by which the universe expands between the two horizon
crossings.** That is the amplification, stated without a calculation.

Scalar fluctuations seed density perturbations,
`delta_rho(r) = delta_phi(r) (dV/dphi)`. Tensor fluctuations are the gravitational
waves.

## Why temperature anisotropy is not enough

Both contributions imprint on the CMB temperature anisotropy, but **a perfectly
measured temperature map still cannot determine the gravitational-wave
contribution**, because of cosmic variance: there is only one universe, so the
number of statistically independent modes is finite. The limitation is worst at
large angular scales, and those are exactly the scales on which gravitational waves
most strongly affect the CMB. [`FH` Sec. 6.4]

**This is a fundamental limit, not a measurement limit.** More sensitive
thermometers do not help.

## The parity argument

The escape is polarization. The polarization tensor `P_ab(n)` on the celestial
sphere decomposes into tensor harmonics of two kinds, distinguished by their
behaviour under `n -> -n`:

| Harmonic | Name | Parity factor |
|---|---|---|
| `Y^E_(lm)ab` | E-modes, gradient type | `(-1)^l` |
| `Y^B_(lm)ab` | B-modes, curl type | `(-1)^(l+1)` |

**[verified]** the two parities are opposite for every `l`.

The argument is then one sentence:

> **Scalar perturbations have no handedness, so they induce only gradient-type
> polarization. Gravitational waves induce both. Therefore an unambiguous
> detection of curl-type polarization confirms the production of gravitational
> waves by inflation.** [`FH` Sec. 6.4]

The decomposition is **model independent**, which is what makes this a clean
separation rather than a fit.

## The caveat that limits it

**Gravitational lensing converts E-modes into B-modes.** This cosmic shear is a
genuine B-mode signal of non-primordial origin, and it ultimately limits the
sensitivity of CMB polarization to gravitational waves. [`FH` Sec. 6.4, Ref. 110]

A B-mode detection is therefore not automatically a detection of primordial
gravitational waves. It must first be separated from the lensing contribution, and
from any foreground that mimics it.

## Assumptions and domain of validity

- The amplification argument assumes a period of accelerated expansion in which
  the comoving Hubble radius shrinks, so that modes exit and later re-enter.
- The parity argument is exact and geometric. It does not depend on the
  inflationary model, only on scalars having no handedness.
- `FH` Eq. (6.9) is a scaling, with no coefficient given.
- The band is `1e-18 Hz` to `1e-13 Hz`, corresponding to
  `1e-5 H0^-1 <~ lambda <~ H0^-1`. See [[gw-frequency-bands]].

## Failure modes

1. **Reading a B-mode detection as a detection of primordial gravitational
   waves.** Lensing converts E to B, and that conversion is guaranteed to be
   present. Foregrounds can also mimic it.
2. **Expecting temperature anisotropy alone to measure the tensor contribution.**
   Cosmic variance forbids it at the relevant angular scales, irreducibly.
3. **Calling a super-horizon mode a gravitational wave.** See
   [[geometric-optics-regime]]; this band is precisely where the distinction
   bites.
4. **Treating Eq. (6.9) as linear in the energy scale.** It is quadratic.
5. **Assuming scalar perturbations contribute no polarization.** They contribute
   E-modes; what they cannot contribute is B-modes.
6. **Treating the E/B split as model dependent.** It is a parity decomposition on
   the sphere.

## Boundary of this source

`FH` gives the argument and no numbers. The tensor-to-scalar ratio `r`, its
relation to `E_infl`, current observational limits, delensing techniques, and
foreground separation are all outside this paper and are two decades out of date
within it. Layer 08 and the CMB literature.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 6.4 and Eq. (6.9). The
harmonic decomposition is attributed there to `FH` Ref. [109], the cosmic-variance
limitation to Ref. [108], and the lensing caveat to Ref. [110].
