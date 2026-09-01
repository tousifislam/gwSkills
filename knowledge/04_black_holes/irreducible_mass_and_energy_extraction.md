---
id: irreducible-mass-and-energy-extraction
title: Irreducible mass, and the 29 percent that bounds everything
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["1.5.57", "1.5.58", "1.5.63", "1.5.64", "1.5.65"]
requires: []
used_by:
  - final-mass-and-spin
checks:
  - scripts/check_light_ring.py
---

## Purpose

`final_mass_and_spin.md` computes the remnant of a merger from numerical-relativity
fits. This file supplies the **inequality those fits must obey**, which comes from
the horizon area and holds for any process whatsoever. It is the one bound in the
subject that requires no waveform model, and it is what tells you a claimed
radiated energy is impossible.

## Core equations

A Kerr hole of mass `M` and spin `j = J/M^2` has horizon area, `CG` Eq. (1.5.64),

```
A = 4 pi ( r_+^2 + a^2 ) = 8 pi M^2 ( 1 + sqrt(1 - j^2) )
```

**[verified]** by simplifying `r_+^2 + a^2` symbolically, where the `j^2` terms
cancel exactly. Defining the irreducible mass by `A = 16 pi M_irr^2` gives
Christodoulou's relation, `CG` Eq. (1.5.63):

```
M^2 = M_irr^2 + J^2 / (4 M_irr^2)          M_irr / M = sqrt( (1 + sqrt(1-j^2)) / 2 )
```

**[verified]** as an identity, both directions. **`M_irr` is the horizon area in
disguise**, so the area theorem says `M_irr` never decreases, and *that* is what
makes the rest irreducible.

## The bound

Splitting `M` into the part tied up in area and the part that is not:

| `j` | `M_irr / M` | **extractable fraction** |
|---|---|---|
| 0 | 1 | 0 |
| 0.5 | 0.9659 | 3.4% |
| 0.998 | 0.7291 | 27.1% |
| 1 | `1/sqrt(2)` | **29.29%** |

**[verified]**. A non-spinning black hole has nothing to give: all of its mass is
irreducible. **At most `1 - 1/sqrt(2) = 29.3%` of an extremal Kerr hole's mass can
ever be extracted**, by any mechanism, and the astrophysically plausible `j = 0.998`
already reaches 27%.

## The Penrose process

The mechanism `CG` uses to reach this: a particle at rest at infinity falls into the
**ergoregion**, the region where `g_tt > 0` and no observer can remain static, and
fragments into two. The fragment that falls in carries **negative energy as measured
at infinity**, which is possible only inside the ergoregion, so the escaping fragment
carries more than the original. For fragmentation into photons at the horizon of an
extremal hole, `CG` Eq. (1.5.58) gives a gain of

```
( 1 + sqrt(2) ) / 2  =  1.207
```

**[verified]** by evaluating Eq. (1.5.58) at `r_0 = r_+ = M`.

**And the ideal process is reversible.** `CG` Eq. (1.5.65) shows `dA = 0` along it:
the area is stationary, so entropy does not increase and the extraction is exactly
saturating. **[verified]** by differentiating the area at fixed `M_irr`. **Any real
process increases the area and extracts less.** So the 29.3% is not an estimate; it
is a supremum attained only by a reversible process.

## The same number bounds a merger

The area theorem applies to coalescence too. Two non-spinning holes of mass `M/2`
each have total area `8 pi M^2`; a non-spinning remnant of mass `M_f` has area
`16 pi M_f^2`. Non-decrease gives

```
M_f >= M / sqrt(2)      =>      E_rad / M  <=  1 - 1/sqrt(2)  =  29.3%
```

**[verified]**. **The same 29.3% bounds both.** It is worth being precise about why:
the two statements are *not* the same theorem. In the Penrose case the `sqrt(2)`
comes from extremality, in the merger case from having two equal bodies. **They
coincide numerically, and both descend from the area theorem, but neither implies
the other.**

For comparison, GW150914 radiated about **4.6%** of its total mass, well inside the
bound, and `final_mass_and_spin.md` fits land near 5% for comparable-mass
non-spinning mergers. **The area bound is far from tight**, which is exactly why an
independent numerical-relativity fit is needed and why a fit violating the bound is
diagnostic of an error rather than of new physics.

## Assumptions and domain of validity

1. **Kerr, vacuum, in General Relativity.** The area theorem needs the null energy
   condition and cosmic censorship.
2. **Classical.** Hawking evaporation decreases the area, over timescales
   irrelevant here.
3. **The merger bound assumes the initial holes are widely separated**, so their
   areas add, and it ignores the horizon of any common apparent horizon before
   merger.
4. **The 29.3% is a supremum, not a prediction.** Realistic processes are far from
   reversible.
5. The extremal case `j = 1` is a limit, not a state: it cannot be reached by any
   finite sequence of accretion steps.

## Failure modes

1. **Quoting 29% as an expected radiated fraction.** Real comparable-mass mergers
   give about 5%. The bound is loose by a factor of six.
2. **Treating `M_irr` as a rest mass.** It is `sqrt(A/16 pi)`, an area, and it is
   additive in neither mass nor area.
3. **Assuming energy extraction needs a horizon.** It needs an **ergoregion**.
   Horizonless objects with ergoregions can also give up energy, and are then
   generically unstable for exactly that reason.
4. **Using `M^2 = M_irr^2 + J^2/(4 M_irr^2)` with `J` in the wrong units.** `J` is
   `j M^2` in geometric units; a factor of `G/c` here is a common slip.
5. **Adding irreducible masses across a merger.** Areas add as an inequality, and
   `M_irr` adds in quadrature at best: `M_irr,f^2 >= M_irr,1^2 + M_irr,2^2`.
6. **Reading `dA = 0` as typical.** It characterizes the idealized reversible
   process only, and every real process has `dA > 0`.
7. **Applying the bound to the total energy in a hyperbolic encounter**, where the
   holes are unbound and the initial data are not two isolated horizons.

## Boundary of this source

`CG` derives the irreducible mass from the Penrose process and stops. The four laws
of black hole mechanics, the Hawking area theorem's proof, the Bekenstein-Hawking
entropy that makes the area a thermodynamic quantity, the Blandford-Znajek process
that is the astrophysically relevant extraction mechanism, and superradiance as the
wave analogue of the Penrose process, are all outside what is used here.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. Lecture notes from *Beyond the Horizon: Testing the Black Hole
Paradigm*, ICTS-TIFR Bengaluru, March 2025. **Open access.** Sec. 1.5.1, Eqs. (1.5.52)-(1.5.65). Christodoulou, D. (1970),
*Phys. Rev. Lett.* **25**, 1596.
