---
name: KerrGeoPy
description: >
  Bound and plunging timelike geodesics in Kerr spacetime from Python: constants of
  motion, radial and polar roots, Mino-time and fundamental frequencies, trajectories
  and four-velocities. Load this before computing a Kerr orbit, converting between
  (a, p, e, x) and (E, L, Q), needing the three fundamental frequencies, or checking
  whether an orbit is stable. Covers the parameter convention x = cos(inclination),
  the separatrix as the stability boundary, and the natural-units default.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [perturbation_theory]
package: kerrgeopy
mapped_against: "KerrGeoPy repository state of 2026-09-01, branch main"
repository: https://github.com/BlackHolePerturbationToolkit/KerrGeoPy
repository_access: public
pypi: https://pypi.org/project/kerrgeopy/
documentation: https://bhptoolkit.org/KerrGeoPy/
related: [bhptoolkit, qnm, BHPTNRSurrogate]
knowledge:
  - knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md
  - knowledge/04_black_holes/photon_orbits_and_the_black_hole_shadow.md
  - knowledge/02_binary_dynamics/innermost_circular_orbit.md
---

# KerrGeoPy

Timelike geodesics in Kerr, bound and plunging, in pure Python. **It is the
computational counterpart to
`skills/knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md`**: that file
establishes that Kerr geodesics separate because of a Killing tensor; this package
does the separated integrals.

A member of the [Black Hole Perturbation Toolkit](../bhptoolkit/SKILL.md), and one of
its five Python entries.

## Links

| | |
|---|---|
| Repository | https://github.com/BlackHolePerturbationToolkit/KerrGeoPy |
| PyPI | https://pypi.org/project/kerrgeopy/ |
| Documentation | https://bhptoolkit.org/KerrGeoPy/ |
| Toolkit | https://bhptoolkit.org/tools/ |

Install with `pip install kerrgeopy`.

## Entry points

```python
import kerrgeopy as kg

orbit = kg.StableOrbit(a, p, e, x)          # bound orbit
E, L, Q = orbit.constants_of_motion()
upsilon_r, upsilon_theta, upsilon_phi, Gamma = orbit.mino_frequencies()
Omega_r, Omega_theta, Omega_phi = orbit.fundamental_frequencies()
t, r, theta, phi = orbit.trajectory()

plunge = kg.PlungingOrbit(a, E, L, Q)       # plunging, specified by constants
sp = kg.KerrSpacetime(a)                    # metric, separatrix, stability
```

Module-level functions mirror the methods: `kg.constants_of_motion(a, p, e, x)`,
`kg.fundamental_frequencies(a, p, e, x)`, `kg.stable_radial_roots(...)`.

## Conventions and traps

**Orbits are parametrized by `(a, p, e, x)`**, with `p` the semi-latus rectum, `e` the
eccentricity, and **`x = cos(inclination)`**, not the inclination itself. `x = 1` is
prograde equatorial, `x = -1` retrograde equatorial, `x = 0` polar. **A function
expecting an angle and given `x` will run and be wrong.**

**`Q` is the Carter constant in the `Q = K - (L - aE)^2` convention.** As
`kerr_geodesics_and_the_carter_constant.md` records, **two different quantities are
both called "the Carter constant"**, differing by `(L - aE)^2`. Check before combining
this package's `Q` with a formula from elsewhere.

**Natural units by default.** `trajectory()` and `constants_of_motion()` take a
`units=` or `distance_units=`/`time_units=` argument defaulting to `"natural"`, that
is `G = c = M = 1`. The `units` module converts: `time_in_seconds(t, M)`,
`distance_in_km(d, M)`, and so on, all taking the black hole mass explicitly.

**Stability is the separatrix, not a fixed radius.** `KerrSpacetime.separatrix(e, x)`
gives the bounding `p`, and `is_stable(p, e, x)` tests against it. **The Schwarzschild
`6M` ISCO of `skills/knowledge/02_binary_dynamics/innermost_circular_orbit.md` is the
`a = 0, e = 0` corner of this surface**, not a general answer.

**Bound and plunging take different arguments.** `StableOrbit(a, p, e, x)` uses orbital
elements; `PlungingOrbit(a, E, L, Q)` uses constants of motion. There is also
`StableOrbit.from_constants(a, E, L, Q)` when you have the constants instead.

**Two frequency sets, and they are not interchangeable.** `mino_frequencies()` returns
the Mino-time frequencies `(Upsilon_r, Upsilon_theta, Upsilon_phi, Gamma)`;
`fundamental_frequencies()` returns the observer-time `(Omega_r, Omega_theta,
Omega_phi)`. **`Gamma` is the conversion factor between them**, and it is what makes
the radial and polar motions fully decouple, which is the point
`kerr_geodesics_and_the_carter_constant.md` records as outside its own source.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). Short version: `constants.py` for `(E, L, Q)` and the
roots, `frequencies.py` for both frequency sets, `stable.py` and `plunge.py` for the
two orbit classes, `spacetime.py` for the metric and separatrix, `units.py` for
conversions, `initial_conditions.py` to go from a position and velocity to constants.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map was
built by reading the repository at its `main` branch on 2026-09-01, **not by running
an installed copy**: no behaviour below is verified by execution. Follow the protocol
in [`../EXPLORATION.md`](../EXPLORATION.md). A good first probe: `constants_of_motion`
at `a = 0, e = 0` should reproduce the Schwarzschild circular-orbit energy
`E = (1 - 2M/r)/sqrt(1 - 3M/r)` of
`skills/knowledge/02_binary_dynamics/circular_orbit_energy_and_flux.md`.
