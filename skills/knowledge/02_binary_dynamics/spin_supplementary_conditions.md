---
id: spin-supplementary-conditions
title: Spin supplementary conditions, and what a spin vector means
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["576", "577", "579", "580", "617"]
requires: [pn-order-counting]
used_by: []
checks: scripts/check_pn_structure.py
---

## Purpose

A relativistic spin tensor has six components and a spin three, so three
supplementary conditions (SSCs) fix the spin; `B` uses the Tulczyjew SSC, Eq. (576).
Spin-orbit enters at 1.5PN and spin-spin at 2PN.

## Why a condition is needed

The spin of an extended body is described by an antisymmetric tensor `S^{alpha
beta}`, which has six independent components. A spin has three. Three
supplementary conditions must be imposed, and they are not determined by the
equations of motion. [`B` Sec. 3.6.1]

The physical content of the choice, from `B`:

> in the case of extended bodies the choice of a SSC corresponds to the choice of a
> **central worldline inside the body** with respect to which the spin angular
> momentum is defined.

A spin vector is defined relative to a reference worldline, and there is no
canonical one. Different SSCs give different spin variables describing the same
physical body.

## The choice B makes

The Tulczyjew covariant SSC:

```
S^{alpha beta} p_beta = 0                                     [B Eq. (576)]
```

With it, the spin tensor maps to a covariant spin vector

```
S^{alpha beta} = (1/m) eps^{alpha beta mu nu} p_mu S_nu       [B Eq. (577)]
```

and two quantities are conserved along the worldline: the mass
`m^2 = -g^{mu nu} p_mu p_nu`, and the four-dimensional spin magnitude
`s^2 = g^{mu nu} S_mu S_nu`. `S^{ab} p_b = 0` and Eq. (577) are mutually
consistent, and `S_alpha u^alpha = 0` follows for a spin vector purely spatial in
the rest frame [`B` Eq. (580)].

At linear order in spin the spin covector is parallel transported:

```
D S_alpha / d tau = O(S^2)                                    [B Eq. (579)]
```

Checked in `scripts/check_pn_structure.py`: `check_spin_tensor_needs_three_conditions`,
`check_tulczyjew_condition_is_three_constraints`.

## Covariant spin versus conserved-Euclidean-norm spin

`B` notes that for building templates it is "very useful to introduce new spin
variables that are designed to have a **conserved three-dimensional Euclidean
norm**". [`B` Sec. 3.6.1]

This is a different variable from the covariant spin. The covariant spin
conserves its four-dimensional magnitude `s`; the template variable conserves a
Euclidean norm. Mixing the two produces a spin whose magnitude drifts, or an
evolution equation with the wrong precession rate. A spin value therefore needs
the frame and reference frequency that define it.

## Where spin enters

| Order | Effect |
|---|---|
| 1.5PN | spin-orbit (SO), linear in the spins |
| 2PN | spin-spin (SS), quadratic in the spins |

`B` gives the aligned-spin, circular-orbit SS contributions to the conservative
energy [`B` Eq. (617)] and to the flux, in terms of the polarisability
parameters `kappa_a` of the two bodies, combined as `kappa_+ = kappa_1 +
kappa_2` and `kappa_- = kappa_1 - kappa_2`.

`kappa_a` measures the spin-induced quadrupole. For a black hole `kappa = 1`;
for a neutron star it is larger and equation-of-state dependent. The SS sector,
unlike the tidal sector of [[effacement-and-tidal-effects]], is not effaced: body
structure enters at 2PN through the spin, not at 5PN.

Checked in `scripts/check_pn_structure.py`: `check_black_hole_polarisability`,
`check_effacement_ordering`.

`B` records that Eq. (617) agrees, in the test-mass limit, with a test particle on
circular equatorial orbits around a Kerr black hole.

## Failure modes

1. **Treating a spin vector as convention free.** It is defined relative to a
   worldline fixed by the SSC.
2. **Mixing spin variables between SSCs**, or between the covariant spin and the
   constant-Euclidean-norm template variable.
3. **Assuming effacement covers spinning bodies.** Structure enters at 2PN through
   `kappa_a`, not 5PN.
4. **Setting `kappa = 1` for a neutron star.** That is the black hole value.
5. **Quoting a spin without a reference frequency.** In-plane components precess;
   the convention must be stated.
6. **Assuming the spin magnitude is automatically conserved** in whatever variables
   a code uses. Which magnitude is conserved depends on the variable.
7. **Using the linear-order parallel transport of Eq. (579) at quadratic order in
   spin.** It is explicitly `O(S^2)` accurate.

## Boundary of this source

`B` Secs. 3.6.1 to 3.6.5 cover the Lagrangian formalism, precession equations,
orbital precession at SO level, and SO and SS contributions to flux and phase.
Only the definitional issue and the orders of entry are covered here. Precessing
waveform construction and the various precession-averaged formalisms are layer 03.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 3.6.1, 3.6.4,
3.6.5, Eqs. (576), (577), (579), (580), (617). The SSC is attributed there to
Tulczyjew (1957, 1959), with the central-worldline interpretation to Kidder (1995).
