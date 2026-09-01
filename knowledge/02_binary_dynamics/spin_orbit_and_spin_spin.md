---
id: spin-orbit-and-spin-spin
title: Spin-orbit and spin-spin contributions, and the phase they do not give you
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["584", "585", "586", "603", "614", "615"]
requires: [spin-supplementary-conditions, circular-orbit-energy-and-flux]
used_by: [taylor-approximants]
checks: scripts/check_spin_contributions.py
---

## Purpose

`spin_supplementary_conditions.md` settles what a spin vector means and at which
orders spin enters. This file carries what the spin sectors actually contribute,
and the distinction between the phase the series gives and the phase a detector
sees.

## The two spin combinations

With conserved-norm spins `S_a` obeying `dS_a/dt = Omega_a x S_a`
[`B` Eq. (585)]:

```
S     = S_1 + S_2                                             [B Eq. (586a)]
Sigma = S_2 / X_2  -  S_1 / X_1                               [B Eq. (586b)]
```

with `X_a = m_a/m`. Results are written in the components `S_l` and `Sigma_l`
along the orbital angular momentum, and in `Delta = (m_1 - m_2)/m`.

**These are the conserved-norm, canonical spin variables**, the ones with a
conserved **Euclidean** norm `S^2 = s^2` [`B` Eq. (584)], not the covariant spins.
`B` adopts a canonical tetrad choice to make them unique in a given gauge, and
uses them for all explicit results. See
[[spin-supplementary-conditions]].

## Spin-orbit, linear in spin, entering at 1.5PN

`B` Eq. (614) gives the spin-orbit contribution to the secular carrier phase,
following the **TaylorT2** construction of [[taylor-approximants]]:

```
phi_SO = -(x^-1 / (32 G m^2 nu)) [ (235/6) S_l + (125/8) Delta Sigma_l
         + x ln x ( ... ) + x^(3/2) ( (940 pi/3) S_l + (745 pi/6) Delta Sigma_l )
         + x^2 ( ... ) + x^(5/2) ( ... ) + O(1/c^6) ]
```

Two structural points worth more than the coefficients.

**The leading term carries `x^-1`**, the same power as the leading non-spin phase,
multiplied by spin. Relative to the Newtonian phase the spin-orbit terms are
1.5PN, consistent with [[pn-order-counting]].

**There is a `x ln x` term.** Logarithms appear in the spin sector as they do in
the non-spin one, from the mechanism of
[[multipolar-post-minkowskian-construction]].

## Spin-spin, quadratic in spin, entering at 2PN

`B` Sec. 3.6.5 makes a distinction that matters:

| Terms | Physical origin | Formalism needed |
|---|---|---|
| **`S_1 . S_2`**, interaction | coupling of two different spins | the **pole-dipole** formalism alone |
| **`S_1^2`, `S_2^2`**, spin-squared | the **spin-induced quadrupole moment** of each body | a **quadrupolar** extension |

**The spin-squared terms are a finite-size effect.** They arise "due to the effects
on the dynamics of the quadrupole moments of the compact bodies that are **induced
by their spins**", and computing them requires generalizing Mathisson-Papapetrou
to include the Dixon quadrupolar tensor `J^(alpha beta mu nu)`
[`B` Eqs. (615a), (615b)], with a further supplementary condition to remove its
unphysical degrees of freedom.

**This is why effacement does not cover spinning bodies.** Internal structure
enters at **2PN** through the spin-induced quadrupole, parametrised by the
polarisability `kappa_a` of [[spin-supplementary-conditions]], not at 5PN as the
tidal argument of [[effacement-and-tidal-effects]] would suggest. The two
finite-size channels enter three and a half PN orders apart.

Leading SS is 2PN, from Barker & O'Connell in the equations of motion and Kidder
et al. in the radiation field; next-to-leading SS is 3PN. [`B` Sec. 3.6.5]

## The phase in the series is not the phase you observe

This is the practical trap, and `B` states it plainly. Equation (614) gives the
**carrier** phase `phi`. For **precessing** binaries, where the spins are neither
aligned nor anti-aligned with the orbital angular momentum, the orbital plane
itself precesses, and

```
Phi = phi - alpha        at linear order in spins            [B Eq. (603)]
```

where `alpha` is the precessional correction arising from the precession of the
orbital plane. **The physical phase variable is `Phi`, not `phi`.**

**So Eq. (614) alone does not give a precessing waveform.** It gives the carrier,
and `alpha` must be computed separately and subtracted. For aligned or
anti-aligned spins there is no orbital precession and the distinction collapses,
which is exactly why aligned-spin results look deceptively complete.

`B` adds that Eq. (614), plus the non-spin terms and the SS terms, "constitutes the
main theoretical input needed for the construction of templates for spinning
compact binaries" — input, not the templates.

## Assumptions and domain of validity

1. **Quasi-circular orbits**, radiation damping neglected within an orbit.
2. The explicit results use the **canonical conserved-norm** spin variables. Other
   spin variables give different-looking series for the same physics.
3. Eq. (614) is a **TaylorT2** construction, so it inherits everything in
   [[taylor-approximants]], including that a different approximant built from the
   same information gives a different waveform.
4. `Phi = phi - alpha` holds **at linear order in spins**. Beyond that the
   relation is not simply subtractive.
5. Spin-squared results assume the spin-induced quadrupole model, with `kappa = 1`
   for black holes.

## Failure modes

1. **Using the carrier phase as the physical phase for a precessing binary.** They
   differ by `alpha`.
2. **Assuming aligned-spin completeness transfers to precessing systems.** The
   distinction above vanishes for aligned spins, which hides it.
3. **Treating `S_1^2` and `S_1 . S_2` as the same order of difficulty.** The
   interaction terms need only pole-dipole; the spin-squared terms need a
   quadrupolar formalism and a body model.
4. **Applying effacement to spinning bodies.** Structure enters at 2PN through the
   spin-induced quadrupole.
5. **Mixing spin variables.** These results are in conserved-Euclidean-norm
   canonical spins.
6. **Setting `kappa = 1` for a neutron star.** That is the black hole value.
7. **Quoting spin coefficients without the reference frequency** that defines the
   in-plane components. See `gw-conventions-crosswalk` axis 12.

## Boundary of this source

`B` Secs. 3.6.2 and 3.6.3 give the precession equations and the computation of
`alpha`, which this file names but does not carry. The full SO and SS coefficient
series are in `B` Eqs. (592), (612), (614), (617) and are not reproduced here;
this layer carries structure, not tables. Precessing waveform construction and
precession-averaged formalisms are layer 03.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 3.6.1 through
3.6.5, Eqs. (584)-(586), (603), (614), (615). Leading SS attributed there to
Barker & O'Connell (1975, 1979) and Kidder et al. (1993), the spin-induced
quadrupole to Poisson (1997), and the quadrupolar dynamics to Dixon.
