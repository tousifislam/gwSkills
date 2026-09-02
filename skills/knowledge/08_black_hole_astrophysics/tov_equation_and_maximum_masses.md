---
id: tov-equation-and-maximum-masses
title: Pressure gravitates, and that is why there is a heaviest neutron star
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["4.1.20", "4.2.10", "4.2.11", "4.2.12"]
requires:
  - chandrasekhar-limit-and-degenerate-stars
used_by:
  - formation-channels
checks:
  - scripts/check_stellar_limits.py
---

## Purpose

`chandrasekhar_limit_and_degenerate_stars.md` gets a maximum mass from Newtonian
gravity. This file explains why the neutron star case cannot be done that way, and
the reason is a single structural feature of general relativity that has no
Newtonian analogue: **pressure is itself a source of gravity.**

## The TOV equation

Hydrostatic equilibrium in general relativity, `EvdM` Eq. (4.1.20):

```
dp/dr = - (G M(r) rho(r) / r^2)
        x [ 1 + p/(rho c^2) ]
        x [ 1 + 4 pi r^3 p / (M(r) c^2) ]
        x [ 1 - 2 G M(r) / (r c^2) ]^-1
```

The first factor alone is the Newtonian equation. **All three corrections make
`|dp/dr|` larger** **[verified]**: each bracket exceeds one for `p > 0` inside the
horizon condition. So

**adding pressure makes the star harder to support, not easier.**

That single sentence is the whole difference. In Newtonian gravity, stiffening the
equation of state always helps, so a sufficiently stiff fluid supports any mass.
**In general relativity the pressure you add appears on the right-hand side as a
source, and beyond some point it costs more than it buys.** A maximum mass then
exists for *every* equation of state, however stiff, and the Chandrasekhar mechanism
of drifting to `gamma = 4/3` is no longer required.

## Why neutron stars need this and white dwarfs do not

Compactness decides, **[verified]**:

| | `M` | `R` | `G M / (c^2 R)` |
|---|---|---|---|
| white dwarf | `1.4 M_sun` | 1000 km | `2.1e-3` |
| neutron star | `1.4 M_sun` | 10 km | **`0.21`** |

**A factor of 100.** At `2e-3` the relativistic brackets are corrections; at `0.21`
the last one alone is a factor of about `1.3` at the surface and grows inward.
`EvdM`'s image: a white dwarf is the Sun in the volume of the Earth, a neutron star
is the Sun in the area of a city.

## The route from one to the other

As density rises past the white dwarf regime the composition changes, and `EvdM`
tracks the thresholds:

| `rho` (g/cm^3) | event |
|---|---|
| `~1e4` | free electrons and nuclei: white dwarf matter |
| `~1e6` | electrons become relativistic, `m_e c^2 = 0.5 MeV` |
| above | **inverse beta decay** `e^- + p^+ -> n + nu_e` becomes favourable |
| `~4e11` | neutron drip: the most energetic neutrons leave nuclei |
| higher | free neutron fluid: neutron star matter |

The neutronization threshold is set by `m_n c^2 - m_p c^2 = 1.293 MeV`
**[verified]** from the particle masses. **The white dwarf branch does not end
because degeneracy fails; it ends because the electrons are converted away**, which
removes the very pressure holding the star up.

**And the gravitating mass changes character too.** In a white dwarf the electrons
supply pressure and the protons supply weight, which is why the Chandrasekhar limit
contains `m_p`. **In a neutron star the same particles do both.**

## The numbers, and their honesty

`EvdM` is careful here in a way worth preserving. Tolman and Oppenheimer-Volkoff set
the first limit; **much** later work including nuclear interactions gives

```
~2 M_sun   non-rotating          ~3 M_sun   rapidly rotating
```

**These are not derived, they are quoted**, and the reason is stated plainly: at
neutron star densities the nuclear equation of state is unknown, and determining it
is an active field. **The maximum neutron star mass is a measurement, not a
calculation** - which is exactly why a gravitational-wave measurement of tidal
deformability constrains it, and why the mass gap between neutron stars and black
holes is an observational question.

## How a maximum mass is actually found

Given an equation of state `p = p(rho)`, integrate the TOV equation from a chosen
central density `rho_c` outward to `p = 0`, which defines `R`, and read off `M`.
Sweeping `rho_c` over all values traces a curve `M(rho_c)`, and **the maximum of
that curve is the limit** **[verified]** on a polytrope. Configurations beyond the
maximum exist as solutions but are unstable.

## Assumptions and domain of validity

1. **Spherical symmetry, static, no rotation.** Rotation raises the limit by roughly
   50%, which is the `2` versus `3 M_sun` difference.
2. **A barotropic equation of state**, `p = p(rho)`, with no temperature or
   composition gradients.
3. **The equation of state above nuclear density is unknown.** This is the dominant
   uncertainty and it is physical, not numerical.
4. **No magnetic fields**, no exotic phases, no quark matter.
5. **The stability criterion `dM/drho_c > 0` is necessary, not sufficient**; a full
   analysis requires radial perturbation modes.
6. **`EvdM` writes the TOV factors with `c` restored**, so the correction terms are
   `p/(rho c^2)` and not `p/rho`; dropping the `c^2` misjudges their size enormously.

## Failure modes

1. **Assuming a stiffer equation of state can support any mass.** In general
   relativity it cannot: pressure gravitates.
2. **Applying the Newtonian hydrostatic equation to a neutron star.** The
   compactness is `0.21`, not `2e-3`.
3. **Quoting the TOV limit as a derived number.** It depends on unknown nuclear
   physics; `2 M_sun` is empirical.
4. **Comparing a rotating and a non-rotating limit.** They differ by about `1 M_sun`.
5. **Treating the end of the white dwarf branch as a degeneracy failure.** It is
   inverse beta decay removing the electrons.
6. **Reading every point on the `M(rho_c)` curve as a star.** Beyond the maximum the
   branch is unstable.
7. **Expecting a sharp neutron star / black hole boundary.** The maximum mass is
   uncertain, which is what makes the lower mass gap an open observational question
   feeding directly into `formation_channels.md`.

## Boundary of this source

`EvdM` derives the TOV equation, gives the white dwarf equations of state and quotes
the neutron star limits from the literature. It does not derive any nuclear equation
of state, treat rotation quantitatively, analyse radial stability, discuss tidal
deformability as a constraint, or address the maximum black hole mass beyond an
"Explore" box on pair instability.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Secs. 4.1, 4.2.2,
Eqs. (4.1.13)-(4.1.20), (4.2.10)-(4.2.12). Version dated 3 March 2026.
Tolman, R. C. (1939), *Phys. Rev.* **55**, 364. Oppenheimer, J. R. and Volkoff,
G. M. (1939), *Phys. Rev.* **55**, 374.
