---
id: amplitudes-to-classical-observables
title: An observable is an expectation value, and unitarity supplies the second term
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: arXiv:1811.10950
source_equations: ["3.13", "3.14", "3.16", "3.19"]
requires:
  - post-minkowskian-expansion
used_by: []
checks:
  - scripts/check_post_minkowskian.py
---

## Purpose

The PM coefficients `c_n(p^2)` of `post_minkowskian_expansion.md` are computed from
quantum scattering amplitudes, with the classical limit taken at the end. A classical
observable is the expectation value `I_(1) + I_(2)` (`KMOC` Eq. (3.19)), a term
linear in `T` plus a quadratic unitarity term, computed directly rather than from a
Hamiltonian.

## The KMOC construction

An observable is an expectation value in the in-state. For the impulse on particle
1, `KMOC` Eqs. (3.13), (3.14), (3.16):

```
< Delta p_1^mu >  =  < psi | S^dagger P_1^mu S | psi >  -  < psi | P_1^mu | psi >
```

the difference between the momentum measured after and before. It vanishes
identically when `S = 1`.

Writing `S = 1 + iT` splits it in two, `KMOC` Eq. (3.19):

```
< Delta p_1^mu >  =  I_(1)^mu  +  I_(2)^mu

I_(1) = < psi | i [ P_1^mu , T ] | psi >           linear in the amplitude
I_(2) = < psi | T^dagger [ P_1^mu , T ] | psi >    quadratic
```

Expanding `S^dagger P S - P` directly gives

```
i P T  -  i T^dagger P  +  T^dagger P T
```

which is not the commutator form. Unitarity, `S^dagger S = 1`, implies
`i T^dagger = i T + T^dagger T`, and substituting that turns the expansion into the
two commutators exactly, so the optical theorem is part of the construction.

A classical observable is a linear piece plus a quadratic piece. The quadratic term
is a unitarity cut, a sum over intermediate on-shell states, and carries radiation
into the answer. At order `G^n` it draws on amplitudes of order `G^(n-1)` and below,
so it is not higher order and cannot be dropped; the calculation is not simply a
Born approximation.

Checked in `scripts/check_post_minkowskian.py`:
`check_impulse_vanishes_without_scattering`, `check_s_matrix_split_needs_unitarity`,
`check_quadratic_term_is_not_higher_order`.

## What makes it classical

The observable is defined with wavepackets, not plane waves, so that a definite
impact parameter `b` exists. The classical limit is a scaling limit in `hbar` in
which the wavepacket spread sits between the Compton wavelength and the impact
parameter. Taking `hbar -> 0` naively on a plane-wave amplitude does not work.

## The calculational engine

`BCRSSZ` assembles the 3PM potential from three ingredients, none of them general
relativistic in origin:

| Tool | What it supplies |
|---|---|
| generalized unitarity | loop integrands from products of on-shell tree amplitudes |
| the double copy | gravity integrands as squares of gauge-theory ones |
| EFT matching | the potential, by matching full-theory amplitudes to an effective description |

The double copy obtains gravity amplitudes from Yang-Mills ones rather than from the
Einstein-Hilbert action; `SAGEX` traces it to a duality between colour and kinematics
that makes gravity behave like the square of a gauge theory. This made the 3PM
calculation tractable.

EFT matching removes the quantum content. The full amplitude and the effective theory
are computed for the same process; their difference determines the potential, and the
pieces that do not survive the matching were never classical.

## What it produces beyond potentials

`SAGEX` records that the same formalism yields the gravitational waveform during a
scattering encounter, not only the momentum transfer, and that the double copy gives
direct access to classical solutions, extending from linearized to exact. The impulse,
the radiated momentum and the waveform are all expectation values in the same
framework, so the programme extends beyond conservative dynamics.

## Assumptions and domain of validity

1. The classical limit is a scaling limit, with a hierarchy between Compton
   wavelength, wavepacket spread and impact parameter. It is not `hbar -> 0` applied
   to a plane wave.
2. Unbound kinematics. Everything is a scattering observable; bound orbits require
   the continuation of `post_minkowskian_expansion.md`.
3. Point particles. Finite-size effects enter as higher-dimension operators in the
   effective description.
4. The double copy is used as a computational tool with well-tested rules; the
   general proof is not part of this.
5. `KMOC`'s worked examples are electrodynamic, momentum transfer to
   next-to-leading order and radiated momentum at leading order. The gravitational
   application is the subsequent literature.

## Failure modes

1. **Dropping the quadratic term `I_(2)`.** It is the same order as the linear one and
   carries radiation.
2. **Taking `hbar -> 0` on a plane-wave amplitude.** The impact parameter requires
   the wavepacket construction.
3. **Treating the double copy as a statement about the field equations.** It is a
   relation between amplitudes, used here as a tool.
4. **Assuming a classical observable needs a classical derivation.** The KMOC
   expectation value of a quantum amplitude gives it.
5. **Confusing the impulse with a potential.** The impulse is an observable; a
   potential is a gauge-dependent intermediate.
6. **Expecting the EFT matching to be optional.** Without it the amplitude still
   contains quantum pieces.
7. **Reading `KMOC`'s electrodynamic results as gravitational.** The formalism is
   theory-independent; the examples are not.

## Boundary of this source

`KMOC` is a 76-page formalism paper, `SAGEX` a 52-page review and `BCRSSZ` a 134-page
calculation. Used: the observable construction, the `S = 1 + iT` split, and the
naming of the three tools. Not used: the explicit electrodynamic calculations, the
loop integration and integration-by-parts machinery, the classical double copy for
exact solutions, the Kerr-Schild construction, and the explicit 3PM Hamiltonian
coefficients.

## Source

Kosower, D. A., Maybee, B. and O'Connell, D. (2019). "Amplitudes, Observables, and
Classical Scattering." *JHEP* **02**, 137. arXiv:1811.10950v1. Open access.
Sec. 3.2, Eqs. (3.13)-(3.19).

Kosower, D. A., Monteiro, R. and O'Connell, D. (2022). "The SAGEX Review on Scattering
Amplitudes, Chapter 14: Classical Gravity from Scattering Amplitudes."
arXiv:2203.13025v2. Open access.

Bern, Z., Cheung, C., Roiban, R., Shen, C.-H., Solon, M. P. and Zeng, M. (2019).
*JHEP* **10**, 206. arXiv:1908.01493v2. Open access.
