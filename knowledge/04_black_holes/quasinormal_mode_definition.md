---
id: quasinormal-mode-definition
title: What a quasinormal mode is, and what it is not
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: berti-cardoso-starinets-2009
source_equations: ["27", "30", "32"]
requires: []
used_by: [schwarzschild-qnm-spectrum, kerr-qnm-spectrum, black-hole-spectroscopy]
checks: scripts/check_quasinormal_modes.py
---

## Purpose

Define the objects a ringdown is fitted with, and state clearly the property that
makes fitting them delicate: **they are not a basis.**

## The eigenvalue problem

Linear perturbations of a fixed black hole background obey second-order ODEs, and
QNMs are the eigenmodes under two boundary conditions:

```
Psi ~ e^(-i omega (t + r_*))     r_* -> -infinity   (at the horizon)   [BCS Eq. (27)]
Psi ~ e^(-i omega (t - r_*))     r -> +infinity     (at infinity)      [BCS Eq. (30)]
```

Nothing comes **out** of the horizon and nothing comes **in** from infinity.
[`BCS` Sec. 3.1] The horizon condition also follows from regularity: outgoing modes
near the horizon go as `(r - r_+)^(2 i omega / f'(r_+))`, which is not smooth unless
the exponent is a positive integer, so those solutions are discarded.
[`BCS` Eq. (29)]

**The horizon acts as a one-sided membrane, so the problem is dissipative and the
boundary-value problem is non-Hermitian.** That is why the eigenvalues are complex.
[`BCS` Sec. 2]

## Conventions

| Symbol | `BCS` convention |
|---|---|
| Time dependence | `e^(-i omega t)` |
| Stability | `Im(omega) < 0` for stable spacetimes |
| `n` | overtone number, ordered by **increasing `\|Im(omega)\|`** |
| `n = 0` | the **fundamental** mode, least damped, dominates the ringdown |
| `a` | Kerr rotation parameter `a = J/M` in `[0, M]`, so it has units of mass |

[`BCS` Sec. 1.2] With `e^(-i omega t)`, damping requires `Im(omega) < 0`. A code
using `e^(+i omega t)` reports the complex conjugate, and a sign convention taken
from one paper into another is the commonest way to get a growing mode out of a
stable black hole.

## The property that matters most

**QNMs do not form a complete set.** [`BCS` Sec. 3.1, and Ref. 5 there]

The reason is worth understanding rather than memorising. A mode that decays in
time has `Im(omega) < 0`. Put that into the outgoing condition at infinity,
`e^(-i omega (t - r_*))`, and the spatial dependence `e^(+i omega r_*)` **blows up**
as `r_* -> +infinity`. So a QNM is not normalisable, and

> it is in general impossible to represent regular initial data on the spacetime as
> a sum of QNMs.

`BCS` calls them **quasistationary states which cannot have existed for all times**.
They decay exponentially and are excited at a particular instant.

**This is the fact behind every difficulty in overtone fitting.** A ringdown is not
literally a sum of QNMs, an "N-overtone fit" is not a projection onto an orthogonal
basis, and improving a fit by adding overtones is not the same as measuring more
modes. The amplitudes are not determined by an inner product, because there is no
inner product.

## The Green's function picture

The cleaner statement is that QNMs are **poles of the Green's function** for the
sourced wave equation

```
d^2 Psi / dr_*^2 + [ omega^2 - V ] Psi = I(omega, r)          [BCS Eq. (32)]
```

[`BCS` Sec. 3.2] The full response to a perturbation splits into a prompt part, a
QNM sum from the poles, and a late-time tail from a branch cut. **The QNM sum is
one of three contributions, not the whole answer**, and it is the intermediate-time
piece.

## Assumptions and domain of validity

1. **Linear** perturbation theory on a **fixed** background. A merger remnant is
   neither at early times.
2. The background must be **stationary** for the eigenvalue problem to be posed at
   all. There is no QNM of a spacetime that is still settling.
3. QNMs describe the **intermediate-time** response, after the prompt signal and
   before the power-law tail.
4. Asymptotically flat boundary conditions. The asymptotically anti-de Sitter case
   uses different conditions and, `BCS` notes, for electromagnetic and
   gravitational perturbations there is "no a priori compelling reason for a
   specific boundary condition".

## Failure modes

1. **Treating a QNM expansion as a complete basis.** It is not, and the amplitudes
   are not projections.
2. **Reading a better N-overtone fit as evidence that N modes are physically
   present.** Adding non-orthogonal, exponentially growing-in-space functions
   improves fits generically.
3. **Mixing the `e^(-i omega t)` and `e^(+i omega t)` conventions**, which
   conjugates every frequency and can flip a decaying mode into a growing one.
4. **Starting a ringdown fit too early**, where the background is not yet
   stationary and linear theory does not apply.
5. **Forgetting the prompt response and the late-time tail.** The QNM sum is the
   middle of three regimes.
6. **Assuming a QNM is normalisable.** It diverges spatially at infinity, by
   construction.
7. **Ordering overtones by real frequency.** `n` is ordered by `|Im(omega)|`.

## Boundary of this source

`BCS` Sec. 4 covers the computational methods, Leaver's continued fraction, WKB,
and monodromy for the highly damped regime. None of that is carried here. Excitation
factors, which decide how strongly each mode is actually rung up by a given
perturbation, are a separate problem `BCS` treats only briefly.

## Source

Berti, E., Cardoso, V. and Starinets, A. O. (2009). "Quasinormal modes of black
holes and black branes." *Class. Quantum Grav.* **26**, 163001. arXiv:0905.2975.
Open access. Secs. 1.2, 2, 3.1, 3.2, Eqs. (27)-(32).
