---
id: parametrized-post-einsteinian-framework
title: One exponent says where new physics enters, and environments are already there
layer: 09_tests_of_general_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:2408.05240
source_equations: ["281", "282"]
requires:
  - testing-strategy-and-theory-requirements
  - pn-order-counting
  - environmental-dephasing
used_by: []
checks:
  - scripts/check_tests_of_gr.py
---

## Purpose

The parametrized post-Einsteinian framework is how essentially every generic test of
general relativity is now stated. This file records what it is, and then the thing
that makes it usable: **a single exponent locates any modification in the
post-Newtonian series**, which turns a zoo of theories into one ordered map, and puts
modified gravity and astrophysical environments on the same axis, where some of them
overlap.

## Core equations

Deforming the `l = 2` harmonic of the frequency-domain response, `YSY` Eq. (281):

```
htilde_ppE  =  htilde_GR ( 1 + alpha_ppE u^a_ppE ) exp( i beta_ppE u^b_ppE )
```

with `u = (pi M f)^(1/3)`. **`(alpha, a)` deform the amplitude, `(beta, b)` the
phase**, and `(alpha, beta) = (0, 0)` recovers general relativity exactly.

The framework is not merely a fit. `YSY` Eq. (282) derives it from generic
modifications of the two things that drive an inspiral:

```
V_eff  =  -m/r + L_z^2/(2 r^2) [ 1 + A_ppE (m/r)^p ]
Edot   =  Edot_GR [ 1 + B_ppE (m/r)^q ]
```

**a conservative deformation and a dissipative one**, with `(p, q)` integers.
**[verified]**: a flux deformation at order `q` produces a Fourier-domain correction
scaling as `u^(2q)`, so the ppE exponents are not free labels but images of
modifications to the potential and the flux.

## The exponent is a post-Newtonian order

The leading general-relativistic phase goes as `u^-5`, so a term `u^b` sits at

```
n_PN  =  ( b_ppE + 5 ) / 2
```

**[verified]** against every entry of `YSY` Table 4, each reproducing the known
result independently:

| Theory | `b_ppE` | PN order |
|---|---|---|
| `G(t)` theory | `-13` | **`-4`** |
| Extra dimensions | `-13` | **`-4`** |
| Jordan-Fierz-Brans-Dicke | `-7` | **`-1`** |
| Einstein-dilaton-Gauss-Bonnet, dissipative | `-7` | **`-1`** |
| Einstein-Aether, Khronometric | `-7` | **`-1`** |
| Massive graviton | `-3` | **`+1`** |
| Dynamical Chern-Simons | `-1` | **`+2`** |
| Non-commutative gravity | `-1` | **`+2`** |
| Non-dynamical Chern-Simons | `+3` | **`+4`** |
| Lorentz violation | `-3 gamma_LV - 3` | `(2 - 3 gamma_LV)/2` |

**Four theories land on `-1PN` because they all predict dipole radiation.** That is
the single most important entry: **a `-1PN` term is the generic signature of an extra
radiative degree of freedom**, and four structurally different theories are
indistinguishable there at leading order. **[verified]** that Lorentz violation with
`gamma_LV = 0` collapses onto the massive-graviton value, as it must.

## Where this collides with astrophysics

`skills/knowledge/05_environmental_effects/environmental_dephasing.md` derives the same kind
of map for matter, with PN order `-3 - gamma_env`. Putting both on one axis
**[verified]**:

| | PN order |
|---|---|
| depleted accretion disk | `-7.5` |
| isotropic collisionless friction | `-5.5` |
| collisionless accretion | `-4.5` |
| **`G(t)` theory, extra dimensions** | **`-4`** |
| dipole radiation | `-1` |
| **general relativity** | **`0`** |
| massive graviton | `+1` |

**Environmental effects and the deepest modified-gravity signatures are adjacent, not
separated.** Accretion sits at `-4.5PN` and `Gdot` at `-4PN`, half an order apart.
**[verified]** as the smallest gap in the table.

**So a claimed measurement of `Gdot` or of extra dimensions is competing directly with
an unmodelled accretion term**, and the generic warning in `environmental_dephasing.md`
becomes a specific one. Dipole radiation at `-1PN` is comfortably clear of the
environmental block; **`-4PN` modifications are not.**

## What ppE cannot do

`YSY` is explicit about three limits, and they are not minor:

1. **It is a one-parameter deformation.** If nature deviates in several parameters at
   once, Eq. (281) captures only the one producing the most useful cycles, and
   **biases the rest**.
2. **It assumes a power series in velocity.** That excludes **logarithmic terms**,
   which are known to arise from non-linear hereditary interactions at high
   post-Newtonian order - the tails of
   `skills/knowledge/02_binary_dynamics/tails_and_hereditary_integrals.md` - and excludes
   **screened** interactions from massive degrees of freedom.
3. **Not every theory maps onto the simpler post-Newtonian template family.** Only
   massive-graviton theories, some Lorentz-violating ones and dynamical
   Chern-Simons do; **the absence of amplitude corrections there rules out testing
   gravitational parity violation at all**, which is why the `alpha_ppE u^a` term
   exists.

**Even where it fails, `YSY` notes it will still signal that an event is not pure
Einstein - at the cost of biasing the recovered parameters.** That is the honest
statement of what a ppE bound means.

## Assumptions and domain of validity

1. **Inspiral only**, `l = 2` harmonic, quasi-circular, leading order in the
   deformation.
2. **Leading order in post-Newtonian theory** for the mapping in Eq. (282).
3. **`(p, q)` integer**, else the corrections are non-analytic at zero velocity.
4. **The PN-order map assumes `u = (pi M f)^(1/3)`.** Other conventions shift `b`.
5. **Table 4 gives leading-order coefficients**; several entries are marked as not
   yet calculated.
6. **A ppE constraint is a constraint on a meta-parameter**, with no unique
   theoretical interpretation, per
   `testing_strategy_and_theory_requirements.md`.

## Failure modes

1. **Quoting a ppE bound as a bound on a named theory.** The map runs one way only.
2. **Assuming a `-1PN` detection identifies the theory.** Four theories share it.
3. **Claiming `Gdot` or extra dimensions without bounding accretion.** They are half
   a PN order apart.
4. **Using ppE where logarithmic or screened terms are expected.** The power-series
   ansatz excludes both.
5. **Fitting several ppE parameters and reading each as independent.** It is designed
   as a one-parameter deformation.
6. **Testing parity violation with a phase-only template.** It needs the amplitude
   deformation.
7. **Comparing `b_ppE` across papers without checking the definition of `u`.**
8. **Treating a non-detection as confirmation of GR.** It bounds one direction in a
   space whose dimension is unknown.

## Boundary of this source

Only `YSY` Sec. 4.3 and Table 4 are used. The derivations behind individual table
entries live in Secs. 4.2 and 4.3 and are not reproduced; the no-hair tests of
Sec. 4.4, the burst and stochastic analyses of Secs. 3.4 and 3.5, and the pulsar
timing results of Sec. 5 are outside this file. Current numerical bounds are
deliberately not quoted, since they move with each observing run.

## Source

Yunes, N., Siemens, X. and Yagi, K. (2024). "Gravitational-Wave Tests of General
Relativity with Ground-Based Detectors and Pulsar-Timing Arrays." arXiv:2408.05240v1.
**Open access.** Sec. 4.3, Eqs. (281), (282), Table 4. The framework originates with
Yunes, N. and Pretorius, F. (2009), *Phys. Rev. D* **80**, 122003.
