---
id: first-law-and-self-force-comparison
title: The first law of binary mechanics, and the PN versus self-force cross-check
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["434", "435", "444"]
requires: [regularization-and-ambiguity-parameters, spin-supplementary-conditions]
used_by: []
checks: scripts/check_energy_and_flux.py
---

## Purpose

Record the thermodynamic-style relation that ties the binary's global quantities to
its constituents, and the comparison that independently validated the
regularization procedure post-Newtonian theory depends on.

## The first law

For circular orbits, with spins aligned or anti-aligned with the orbital angular
momentum,

```
delta M - Omega delta J = SUM_a [ z_a delta m_a + (Omega_a - Omega) delta S_a ]
                                                              [B Eq. (434)]

M - 2 Omega J = SUM_a [ z_a m_a + 2 (Omega_a - Omega) S_a ]   [B Eq. (435)]
```

with `M` and `J` the total ADM-like mass and angular momentum, `Omega_a` the spin
precession frequency, and `z_a` the **redshift observable** of body `a`. Equation
(435) is a first integral of the variational law (434).

Two things to notice.

**The spins are the canonical, constant-in-magnitude spins.** `B` says so
explicitly, and identifies them with the variables of its Sec. 3.6. This is the
same distinction flagged in [[spin-supplementary-conditions]]: the first law is
stated in the template variable, not in the covariant spin.

**For black holes the helical Killing vector forces corotation.** For point
particles the spins may take any magnitude compatible with the Killing symmetry,
which means Eq. (434) as written would also describe super-extremal naked
singularities. Black holes are extended objects, and the symmetry constrains their
rotational state. `B` handles the general case by introducing constitutive
relations `m_a(mu_a, S_a, ...)` with a response coefficient, where `mu_a` is again
the **irreducible** mass; see [[innermost-circular-orbit]].

## The cross-check that matters

The redshift observable `z_a`, or equivalently `u^T`, can be computed **two
completely different ways**: as a post-Newtonian series, and by black-hole
perturbation theory with gravitational self-force. `B` Eq. (444) gives the
self-force part of `u^T` as a PN series in `y`:

```
u^T_SF(y) = -y - 2y^2 - 5y^3 + (-121/3 + 41 pi^2/32) y^4
            + (-1157/15 + 677 pi^2/512 - 128 gamma_E/5 - 64/5 ln(16y)) y^5 + o(y^5)
```

The history `B` records is the payoff:

1. The coefficients to 2PN came from the regularized PN metric.
2. **The 3PN coefficient was computed making full use of dimensional
   regularization**, and comparison with numerical self-force data **confirmed it
   with high precision**.
3. `B` draws the conclusion explicitly: **"such agreement provides an independent
   check of the dimensional regularization procedure at the basis of the PN
   expansion"**, and it is "remarkable that such procedure gives results equivalent
   to those obtained with the subtraction of the singular field in the SF
   approach".
4. The comparison then **revealed logarithmic contributions at 4PN and 5PN**,
   which were subsequently computed analytically.
5. It also **measured** the 4PN and 5PN coefficients to many significant digits
   before they were derived.

## Why this closes a loop

[[regularization-and-ambiguity-parameters]] records that post-Newtonian theory
needs a self-field regularization, that Hadamard's prescription was incomplete at
3PN and again at 4PN, and that dimensional regularization supplied the missing
coefficients. The obvious worry is circularity: a method validated only against
calculations that use the same method.

**The self-force comparison is not circular.** Perturbation theory in the mass
ratio uses the Detweiler-Whiting singular-field subtraction, a completely different
way of handling the divergence at the particle, and it agrees. Two formalisms with
different divergence structures, different expansion parameters and different
regularizations produce the same 3PN coefficient.

That is what makes dimensional regularization in PN theory an established result
rather than a convention, and it is the strongest single piece of evidence in `B`
for the reliability of the high-order coefficients.

## Assumptions and domain of validity

1. **Circular orbits** and a helical Killing vector, so no radiation. The first law
   is a statement about a sequence of equilibrium configurations.
2. **Aligned or anti-aligned spins**, required for consistency with the Killing
   symmetry.
3. The law is derived **to linear order in each spin**, but also holds for the
   `S_1 x S_2` interaction terms.
4. `u^T_SF` is the **linear-in-mass-ratio** piece. `B` also gives the 2SF and 3SF
   corrections at 4PN, which are not linear.
5. The comparison is at the level of a **gauge-invariant** observable. That is what
   makes it meaningful across two formalisms with different coordinates.

## Failure modes

1. **Treating the PN-self-force agreement as a consistency check within one
   method.** The point is that the two regularizations are unrelated.
2. **Using the covariant spin in the first law.** It is stated in canonical,
   constant-magnitude spins.
3. **Applying Eq. (434) to arbitrary spin magnitudes for black holes.** The
   Killing symmetry constrains them; unconstrained, the relation describes naked
   singularities.
4. **Confusing `mu_a`, the irreducible mass, with the reduced mass.**
5. **Assuming the first law includes radiation.** It does not; there is no flux in
   a helically symmetric configuration.
6. **Reading `u^T_SF` as the full redshift.** It is the self-force piece, linear in
   the mass ratio.

## Boundary of this source

`B` Secs. 3.3.3 and 3.3.4 give the derivations and the full comparison, including
the renormalization-group treatment of the leading logarithms at generic order.
The self-force formalism itself is not in `B`; see
[[modelling-approach-domains]] for where it sits, and layer 04 for black-hole
perturbation theory.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 3.3.3 and 3.3.4,
Eqs. (434), (435), (444), (445). The first law with spins is attributed there to
Blanchet et al. (2013), the self-force comparison to Detweiler (2008), Blanchet
et al. (2010), Le Tiec et al. (2012) and Bini and Damour (2013).
