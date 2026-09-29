---
id: vanishing-tidal-love-numbers
title: Black holes do not polarize, and the reason is that a polynomial has no tail
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["2.5.41", "2.5.42", "2.5.45", "2.5.46", "2.5.47", "2.5.51", "2.5.53"]
requires: []
used_by: []
checks:
  - scripts/check_response.py
---

## Purpose

The static tidal Love numbers of a Schwarzschild black hole vanish exactly: the
horizon-regular solution `Phi = C_1 P_l( r/M - 1 )` is a polynomial with no decaying
piece. A measured non-zero tidal deformability for a compact object therefore rules
out a black hole in four-dimensional asymptotically flat General Relativity. This is
an equality, not an approximation.

## The general structure: growing piece is the field, decaying piece is the response

In flat space the radial Laplace equation, `CG` Eq. (2.5.41),

```
U'' + (2/r) U' - l(l+1) U / r^2 = 0        =>       U = A_l r^l + B_l r^(-l-1)
```

`A_l` is the applied external field and `B_l` the object's induced response; the
Love number is the ratio. This split defines "polarizability".

For a conducting sphere of radius `R`, requiring `U` constant on the surface gives
`CG` Eq. (2.5.45),

```
U = -E r ( 1 - R^3/r^3 ) cos(theta)          p = 4 pi eps_0 R^3 E
```

which satisfies both the surface and the asymptotic conditions. The `R^3/r^3` term
is the induced dipole, and it is generic: `CG` argues that essentially any object
polarizes, because the growing solution comes with a decaying partner unless a
boundary condition forbids it.

Checked in `scripts/check_response.py`: `check_laplace_radial_solutions`, `check_conducting_sphere_polarizes`.

## The black hole case

The static scalar equation on Schwarzschild is exactly Legendre's equation. With
`x = r/M - 1`,

```
(x^2 - 1) Phi'' + 2 x Phi' - l(l+1) Phi = 0     =>    Phi = C_1 P_l(x) + C_2 Q_l(x)
```

`Q_l` diverges logarithmically at `x = 1`, which is `r = 2M`, the horizon, as
`Q_0 = (1/2) log((x+1)/(x-1))` shows. Regularity removes it, leaving

```
Phi = C_1 P_l( r/M - 1 )
```

and `P_l` is a polynomial. It has a growing piece and no decaying piece, because
polynomials do not have one, so `B_l = 0` identically. For `l = 0, 1, 2, 3`:

| `l` | regular solution | decaying part |
|---|---|---|
| 0 | `1` | none |
| 1 | `r/M - 1` | none |
| 2 | `1 - 3r/M + (3/2)(r/M)^2` | none |

matching `CG` Eqs. (2.5.48), (2.5.49), and `Psi = k_1 r^2` for `s = 1, l = 1`.

No cancellation or fine-tuning is involved: the horizon regularity condition selects
the one solution that has no response term.

Checked in `scripts/check_response.py`: `check_static_scalar_is_legendre`, `check_regular_solution_is_a_polynomial`, `check_irregular_branch_diverges_at_the_horizon`.

## A more general theorem, and its limits

`CG` gives a result it states has not been reported before: for a **monopolar
scalar**, `l = s = 0`, in any static spherically symmetric geometry
`ds^2 = -f dt^2 + dr^2/g + r^2 dOmega^2`, Eq. (2.5.52) gives

```
( r^2 sqrt(f g) (Psi/r)' )' = 0      =>      (Psi/r)' = k_1 / ( r^2 sqrt(f g) )
```

Regularity at the origin forces `f, g` to constants there, so the `k_1` branch
integrates to a singular field and only `Psi = k_2 r` survives. For this multipole
the vanishing holds for stars too.

Black holes in higher dimensions do polarize, and so do black holes with different
asymptotics, as `CG` states. The vanishing is a property of four-dimensional
asymptotically flat General Relativity, not of horizons in general, which is what
makes it a test.

Checked in `scripts/check_response.py`: `check_monopole_theorem_holds_for_any_static_geometry`.

## What this is good for

1. **A null test.** A non-zero tidal deformability for an object claimed to be a
   black hole means either it is not one or the theory is wrong.
2. **It enters the waveform at 5PN**, a late-inspiral effect, opposite in character
   to the environmental terms in
   `skills/knowledge/05_environmental_effects/environmental_dephasing.md` which sit at
   `-4.5PN` and below. The two classes of new physics sit at opposite ends of the
   band and are not degenerate with each other. Where a deviation would sit for
   each modified gravity theory is mapped in
   `skills/knowledge/09_tests_of_general_relativity/parametrized_post_einsteinian_framework.md`.
3. **It is exact.** There is no small parameter and no expansion, so a non-zero
   measurement is not a modelling error.

## Assumptions and domain of validity

1. **Static, four dimensional, asymptotically flat, General Relativity.** Dropping
   any of these can give a non-zero result.
2. **Non-rotating.** The Kerr case is subtler, and dissipative and dynamical
   responses do not vanish even when the static ones do.
3. **The coefficients are read from a large-`r` expansion.** `CG` flags that gauge
   invariance of that split needs care in General Relativity, and cites the
   literature for it.
4. **Static response only.** Tidal heating, the dissipative absorption of orbital
   energy by the horizon, is non-zero and is a different effect.

## Failure modes

1. **Concluding a horizon exists from a zero Love number.** The `l = s = 0` theorem
   above holds for stars too, and exotic objects can be engineered with small
   response.
2. **Assuming the vanishing survives in modified gravity or extra dimensions.** It
   does not, which is why it is a test.
3. **Confusing tidal deformability with tidal heating.** The conservative response
   vanishes; the dissipative one does not.
4. **Treating "Love number" as unambiguous.** It is defined by a split of a
   large-`r` expansion into growing and decaying pieces, and that split needs a
   gauge statement.
5. **Applying the Schwarzschild result to a rapidly spinning hole without checking
   the rotating case.** The Kerr response is subtler.
6. **Expecting a polynomial solution for `Q_l`.** `Q_l` is the branch that carries
   the response, and it is the one the horizon excludes.

## Boundary of this source

`CG` gives the exact static solutions and the counting argument. It does not treat
the Kerr Love numbers, the dynamical or dissipative response, tidal heating, the
gauge-invariance question it raises and defers, the hidden symmetries proposed to
explain the vanishing, or the measurement prospects. Its numerical evaluation lives
in an accompanying notebook that is not reproduced here.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. Open access. Secs. 2.4, 2.5, Eqs. (2.5.41)-(2.5.53).
Binnington, T. and Poisson, E. (2009), *Phys. Rev. D* **80**, 084018.
