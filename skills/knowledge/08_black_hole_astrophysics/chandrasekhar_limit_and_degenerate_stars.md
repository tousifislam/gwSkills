---
id: chandrasekhar-limit-and-degenerate-stars
title: A maximum mass built from three constants, and the exponent that makes it sharp
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["4.2.1", "4.2.2", "4.2.3", "4.2.4", "4.2.5", "4.2.6", "4.2.7", "4.2.9"]
requires:
  - cluster-formation-and-fragmentation
used_by:
  - tov-equation-and-maximum-masses
checks:
  - scripts/check_stellar_limits.py
---

## Purpose

The white-dwarf maximum mass, the first of the compact-object mass boundaries assumed in
`formation_channels.md`, is `M_crit = M_Planck^3 / m_p^2 = 1.85 M_sun` by scaling and
`1.4 M_sun` from the equation of state. It is fixed by fundamental constants alone, and it
is sharp because relativistic electrons have `gamma = 4/3`.

## The scaling argument

Take a star of radius `R` with `A` electrons and `A` protons. Degeneracy sets the
electron wavelength by the number density, `lambda ~ R / A^(1/3)`, so

```
p    ~  hbar / lambda  ~  A^(1/3) hbar / R
E_F  ~  A (p c)        ~  A^(4/3) hbar c / R          [relativistic electrons]
E_G  ~  - G (m_p A)^2 / R
```

Both energies scale as `1/R`, so there is no equilibrium radius. The total
energy is a single power of `1/R`, its sign is fixed by `A`, and
compression either always helps or always hurts. A star just below the limit is
stable at any radius; a star just above it collapses from any radius. The
transition is a step, which makes the limit sharp.

Setting `E_F + E_G = 0`, `EvdM` Eqs. (4.2.4), (4.2.5):

```
A_crit ~ ( hbar c / (G m_p^2) )^(3/2) = 2.2e57         M_crit ~ m_p A_crit = 1.85 M_sun
```

## The limit is three constants and nothing else

Since `hbar c / G = M_Planck^2`, the critical number is `(M_Planck/m_p)^3` and

```
M_crit  =  M_Planck^3 / m_p^2
```

an exact identity, `1.85 M_sun` either way. The maximum mass contains no temperature,
composition, radius or opacity: only `hbar`, `c`, `G` and the proton mass. The same
combination recurs, with different numerical factors, for every degeneracy-supported object.

The refined value from an actual equation of state is `1.4 M_sun`, so the scaling
argument, which uses no equation of state, is high by about 30%.

## The equation of state, and the exponent

For a completely degenerate electron gas, `EvdM` Eqs. (4.2.6), (4.2.7):

```
non-relativistic:   p = (1/5) (3 pi^2)^(2/3) (hbar^2/m_e) n_e^(5/3)
relativistic:       p = (1/4) (3 pi^2)^(1/3) (hbar c)     n_e^(4/3)
```

with stiffness `gamma = ((rho + p)/p)(dp/drho)`, `EvdM` Eq. (4.2.9), equal to `5/3`
non-relativistically and `4/3` relativistically in the `p << rho`
limit.

`gamma = 4/3` is the marginal index:
`cluster_formation_and_fragmentation.md` finds the Jeans mass exponent
`(3 gamma - 4)/2` changing sign at exactly `4/3`. The same critical index governs
whether a collapsing cloud fragments and whether a degenerate star can hold itself
up, because both ask whether pressure support scales with density faster or slower
than gravity does.

The Chandrasekhar limit is reached when a star's electrons become
relativistic and its equation of state drifts onto the marginal index: the instability
follows from `gamma -> 4/3`, not from mass alone.

## Where white dwarfs sit

`M_max ~ 1.4 M_sun` at `R ~ 1000 km` and `rho ~ 1e11 g/cm^3`, the mass of the Sun
in the volume of the Earth. The compactness is

```
G M / (c^2 R)  =  2.1e-3
```

so a white dwarf is a Newtonian object. General relativity is a
correction here; `tov_equation_and_maximum_masses.md` treats the regime where it is not.

Checked in `scripts/check_stellar_limits.py`: `check_both_energies_scale_as_inverse_radius`,
`check_critical_number_and_mass`, `check_limit_is_the_planck_mass_cubed`,
`check_stiffness_exponents`, `check_compactness_separates_the_two_regimes`.

## Assumptions and domain of validity

1. **Complete degeneracy**, zero temperature. Thermal pressure is neglected.
2. **The scaling argument assumes fully relativistic electrons.** Near the limit
   they are; well below it they are not, and `gamma = 5/3` gives a stable star at a
   definite radius.
3. **Charge neutrality with `A` protons per `A` electrons.** For a realistic
   composition the limit carries a factor `(Z/A)^2`, which is where the `1.4` versus
   `1.85` discrepancy mostly lives.
4. **Newtonian gravity.** The scaling argument has no general relativity in it,
   which is legitimate at `2e-3` compactness.
5. **No rotation, no magnetic field**, both of which raise the limit.
6. **Ideal Fermi gas**: no electrostatic corrections, no inverse beta decay, which
   is what ends the white dwarf branch physically.

## Failure modes

1. **Quoting `1.85 M_sun` as the Chandrasekhar mass.** That is the scaling estimate;
   the equation-of-state answer is `1.4 M_sun`.
2. **Expecting the limit to depend on the star.** It depends on `hbar`, `c`, `G`,
   `m_p` and composition, and on nothing else.
3. **Using `gamma = 5/3` near the limit.** The instability is precisely the drift to
   `4/3`.
4. **Treating `m_e` as setting the mass scale.** The electrons supply the pressure,
   the protons supply the weight, and the limit contains `m_p`, not `m_e`.
5. **Applying general relativity corrections to a white dwarf as if they mattered.**
   At `2e-3` compactness they do not; at neutron star compactness they decide the
   answer.
6. **Assuming a star above the limit becomes a neutron star.** It becomes unstable;
   what it becomes then depends on the physics of
   `tov_equation_and_maximum_masses.md`.

## Boundary of this source

`EvdM` gives the scaling argument, the equations of state and the numerical answer,
citing Hartle for the details. It does not derive the degenerate pressure, solve the
Lane-Emden problem, treat the composition factor `(Z/A)^2`, discuss the physical
instabilities that terminate the white dwarf branch, or address rotation. The
relation between `gamma = 4/3` and marginal stability is not made explicit.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 4.2.1,
Eqs. (4.2.1)-(4.2.10). Version dated 3 March 2026.
Chandrasekhar, S. (1931), *ApJ* **74**, 81.
