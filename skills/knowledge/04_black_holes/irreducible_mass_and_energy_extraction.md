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

The horizon area bounds the energy any process can extract from a Kerr hole, with no
waveform model: at most `1 - 1/sqrt(2) = 29.3%` of the mass. `final_mass_and_spin.md`
computes the remnant of a merger from numerical-relativity fits, and those fits must
obey this inequality.

## Core equations

A Kerr hole of mass `M` and spin `j = J/M^2` has horizon area, `CG` Eq. (1.5.64),

```
A = 4 pi ( r_+^2 + a^2 ) = 8 pi M^2 ( 1 + sqrt(1 - j^2) )
```

Simplifying `r_+^2 + a^2` symbolically, the `j^2` terms cancel. Defining the
irreducible mass by `A = 16 pi M_irr^2` gives Christodoulou's relation, `CG`
Eq. (1.5.63):

```
M^2 = M_irr^2 + J^2 / (4 M_irr^2)          M_irr / M = sqrt( (1 + sqrt(1-j^2)) / 2 )
```

The two forms are equivalent as an identity. Since `M_irr` is the horizon area
rescaled, the area theorem says `M_irr` never decreases.

Checked in `scripts/check_light_ring.py`: `check_horizon_area_simplifies`, `check_irreducible_mass_identity`.

## The bound

Splitting `M` into the part tied up in area and the part that is not:

| `j` | `M_irr / M` | extractable fraction |
|---|---|---|
| 0 | 1 | 0 |
| 0.5 | 0.9659 | 3.4% |
| 0.998 | 0.7291 | 27.1% |
| 1 | `1/sqrt(2)` | 29.29% |

A non-spinning black hole has nothing to give: all of its mass is irreducible. At
most `1 - 1/sqrt(2) = 29.3%` of an extremal Kerr hole's mass can be extracted, by
any mechanism, and the astrophysically plausible `j = 0.998` already reaches 27%.

Checked in `scripts/check_light_ring.py`: `check_extractable_fraction`.

## The Penrose process

The mechanism `CG` uses to reach this: a particle at rest at infinity falls into the
**ergoregion**, the region where `g_tt > 0` and no observer can remain static, and
fragments into two. The fragment that falls in carries negative energy as measured
at infinity, which is possible only inside the ergoregion, so the escaping fragment
carries more than the original. For fragmentation into photons at the horizon of an
extremal hole, `CG` Eq. (1.5.58) gives a gain of

```
( 1 + sqrt(2) ) / 2  =  1.207
```

evaluating Eq. (1.5.58) at `r_0 = r_+ = M`.

The ideal process is reversible. `CG` Eq. (1.5.65) shows `dA = 0` along it: the area
is stationary, entropy does not increase, and the extraction saturates the bound.
Any real process increases the area and extracts less, so the 29.3% is a supremum
attained only by a reversible process.

Checked in `scripts/check_light_ring.py`: `check_penrose_photon_gain`, `check_ideal_penrose_process_is_reversible`.

## The same number bounds a merger

The area theorem applies to coalescence too. Two non-spinning holes of mass `M/2`
each have total area `8 pi M^2`; a non-spinning remnant of mass `M_f` has area
`16 pi M_f^2`. Non-decrease gives

```
M_f >= M / sqrt(2)      =>      E_rad / M  <=  1 - 1/sqrt(2)  =  29.3%
```

The two 29.3% bounds are different theorems. In the Penrose case the `sqrt(2)` comes
from extremality, in the merger case from having two equal bodies. They coincide
numerically and both descend from the area theorem, but neither implies the other.

For comparison, GW150914 radiated about 4.6% of its total mass, and
`final_mass_and_spin.md` fits land near 5% for comparable-mass non-spinning mergers.
The area bound is far from tight, so an independent numerical-relativity fit is
needed, and a fit violating the bound indicates an error rather than new physics.

Checked in `scripts/check_light_ring.py`: `check_merger_bound_from_the_area_theorem`, `check_area_never_decreases_across_a_merger`.

## Assumptions and domain of validity

1. **Kerr, vacuum, in General Relativity.** The area theorem needs the null energy
   condition and cosmic censorship.
2. **Classical.** Hawking evaporation decreases the area, over timescales
   irrelevant here.
3. **Widely separated initial holes.** The merger bound assumes their areas add,
   and it ignores the horizon of any common apparent horizon before merger.
4. **The 29.3% is a supremum.** Realistic processes are far from reversible.
5. The extremal case `j = 1` is a limit: it cannot be reached by any finite
   sequence of accretion steps.

## Failure modes

1. **Quoting 29% as an expected radiated fraction.** Real comparable-mass mergers
   give about 5%; the bound is loose by a factor of six.
2. **Treating `M_irr` as a rest mass.** It is `sqrt(A/16 pi)`, an area, and it is
   additive in neither mass nor area.
3. **Assuming energy extraction needs a horizon.** It needs an ergoregion;
   horizonless objects with ergoregions can also give up energy, and are then
   generically unstable for that reason.
4. **Using `M^2 = M_irr^2 + J^2/(4 M_irr^2)` with `J` in the wrong units.** `J` is
   `j M^2` in geometric units; a stray factor of `G/c` is a common slip.
5. **Adding irreducible masses across a merger.** Areas add as an inequality, and
   `M_irr` adds in quadrature at best: `M_irr,f^2 >= M_irr,1^2 + M_irr,2^2`.
6. **Reading `dA = 0` as typical.** It holds for the idealized reversible process
   only; every real process has `dA > 0`.
7. **Applying the bound to the total energy in a hyperbolic encounter.** The holes
   are unbound and the initial data are not two isolated horizons.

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
Paradigm*, ICTS-TIFR Bengaluru, March 2025. Open access. Sec. 1.5.1, Eqs. (1.5.52)-(1.5.65). Christodoulou, D. (1970),
*Phys. Rev. Lett.* **25**, 1596.
