---
id: innermost-circular-orbit
title: The ICO, the ISCO, and where the PN series stops being trusted
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["394", "395", "396", "397"]
requires: [pn-order-counting, circular-orbital-decay]
used_by: []
checks: scripts/check_spherical_modes.py
---

## Purpose

Name the end of the inspiral precisely. Two different things are called the
"innermost circular orbit", they coincide only in the test-mass limit, and the
comparison that validates the post-Newtonian value has a caveat that undercuts
part of it.

## ICO is not ISCO

`B` defines the **innermost circular orbit (ICO)** as the **minimum of the total
relativistic energy** `M = m + E(x)` for circular orbits, when such a minimum
exists.

It then says, explicitly:

> Notice that the ICO is **not** defined as a point of dynamical
> general-relativistic instability. Hence, we prefer to call this point the ICO
> rather than, strictly speaking, an innermost stable circular orbit or ISCO.

[`B` Sec. 3.3.1] Dynamical stability is a separate question, treated in `B`
Sec. 3.3.2 with a gauge-invariant criterion derived two independent ways, by
perturbing the harmonic-coordinate equations of motion and by perturbing the ADM
Hamiltonian.

**The two definitions coincide for a test particle in Schwarzschild and need not
coincide at finite mass ratio.** For a test particle,

```
E(u)/mu = (1 - 2u) / sqrt(1 - 3u)        with  u = M/r
dE/du = 0   =>   u = 1/6   =>   r = 6M
```

**[verified]** symbolically, and the same `r = 6M` follows from the stability
condition. In the orbital-frequency variable,

```
x_ISCO = 1/6 = 0.1667        M Omega_ISCO = 6^(-3/2) = 0.06804
```

**[verified]** So quoting "the ISCO" for a comparable-mass binary is already a
choice: which of two definitions, extrapolated from a limit where they agree.

## What the PN series says

`B` compares the PN ICO against numerical relativity for **corotating** black
holes, which requires including the spin of two corotating Kerr holes. The
relevant relations use the Christodoulou mass formula,

```
m_a^2 = mu_a^2 + S_a^2 / (4 mu_a^2)                           [B Eq. (394)]
omega_a = S_a / (4 m_a mu_a^2)                                [B Eq. (395)]
S_a = I_a omega_a + O(omega_a^3),  m_a = mu_a + (1/2) I_a omega_a^2 + ...
                                                              [B Eqs. (397)]
```

with `I_a = 4 mu_a^3` the moment of inertia.

**`mu_a` here is the irreducible mass, not the reduced mass.** `B` flags the clash
itself. Everywhere else in layer 02, `mu` is `m1 m2 / m`. See
[[chirp-mass]].

The comparison result: **the 2PN, 3PN and 4PN ICO values are close to one another
and in good agreement with numerical relativity.** `B` reads the closeness of
successive orders as "a good sign of the convergence of the (Taylor-expanded)
series". [`B` Sec. 3.3.1]

That is genuinely reassuring, and it is a change of situation: the **first**
post-Newtonian and numerical estimates of the ICO disagreed with each other and
match neither the modern 3PN nor 4PN result.

## The caveat on that agreement

`B` attaches a footnote that matters more than the agreement does:

> As a caveat recall that the numerical works assume that the spatial metric is
> **conformally flat, which is incompatible with the post-Newtonian approximation
> starting from the 2PN order**.

[`B` Sec. 3.3.1, footnote 79]

The numerical calculations also impose a **helical Killing vector**, so there are
no gravitational waves at all: the field is periodic in time, and the scheme solves
**five of the ten** Einstein field equations, the Isenberg-Nester-Wilson-Mathews
approximation.

**So the PN and numerical results being compared are not calculations of the same
thing beyond 2PN.** The agreement is evidence, but not the clean cross-validation
it first looks like, and the disagreement that would show up at 2PN and beyond is
precisely where the interesting physics is.

## Practical consequence

`x_ISCO = 1/6` is the conventional stopping point for an inspiral waveform, and
[[circular-orbital-decay]] notes that the adiabatic approximation and the PN
expansion fail together around there. Nothing in layer 02 applies past it. The
regimes beyond are numerical relativity and calibrated effective models; see
[[modelling-approach-domains]].

## Failure modes

1. **Using "ISCO" and "ICO" interchangeably.** One is an energy minimum, the other
   a dynamical stability boundary. `B` uses the distinct term deliberately.
2. **Quoting `x = 1/6` as the ISCO for a comparable-mass binary.** It is the
   test-mass value; finite mass ratio moves it, and by an amount that depends on
   which definition is used.
3. **Reading the PN-versus-NR ICO agreement as validation of the PN series beyond
   2PN.** Conformal flatness is inconsistent with PN from 2PN onward.
4. **Confusing the irreducible mass `mu_a` of `B` Eq. (394) with the reduced
   mass.**
5. **Treating the numerical comparison sequences as full solutions of general
   relativity.** They solve five of the ten field equations and contain no
   radiation.
6. **Extending an inspiral waveform past the ICO** and treating the result as
   physical.
7. **Assuming close successive PN orders proves convergence.** It is evidence for
   it; `B` says "a good sign", not a proof.

## Boundary of this source

`B` Sec. 3.3.2 gives the gauge-invariant dynamical stability criterion, and
Secs. 3.3.3 and 3.3.4 the first law of binary mechanics and the comparison with
gravitational self-force. None of that is carried here. The plunge, merger and
ringdown are layers 03 and 04.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 3.3.1 and 3.3.2,
Eqs. (394)-(397), and footnote 79. The ICO definition is attributed there to
Blanchet (2002), the stability criterion to Blanchet and Iyer (2003).
