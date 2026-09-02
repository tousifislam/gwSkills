# KerrGeoPy — Code Map

> **Provenance.** Mapped against the KerrGeoPy repository, branch `main`, state of
> 2026-09-01. Built by reading the repository, not by running an installed copy.
> Every path below is relative to the repository root. No path here is tied to any
> one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
KerrGeoPy/
├── setup.py
├── kerrgeopy/
│   ├── __init__.py              # re-exports the modules below plus the three classes
│   ├── constants.py             # (E, L, Q), radial and polar roots
│   ├── frequencies.py           # Mino and fundamental frequencies
│   ├── stable.py                # StableOrbit, bound geodesics
│   ├── plunge.py                # PlungingOrbit, plunging geodesics
│   ├── orbit.py                 # Orbit base class: trajectory, four-velocity, plotting
│   ├── spacetime.py             # KerrSpacetime: metric, separatrix, stability
│   ├── units.py                 # natural-units conversions, all taking M
│   └── initial_conditions.py    # position and velocity -> constants of motion
├── docs/
└── tests/
```

## Module guide

### `__init__.py` — the public surface
Exports `units`, `constants`, `frequencies`, `initial_conditions` as modules, and
`StableOrbit`, `PlungingOrbit`, `Orbit`, `KerrSpacetime` as classes. Module-level
functions are re-exported, so `kg.constants_of_motion(...)` works without reaching
into `kg.constants`.

### `constants.py` — constants of motion and turning points
`energy`, `angular_momentum`, `carter_constant`, and `constants_of_motion(a, p, e, x)`
returning all three. Also `stable_radial_roots`, `stable_polar_roots` and
`plunging_radial_roots`, the turning points of the separated equations in
`skills/knowledge/04_black_holes/kerr_geodesics_and_the_carter_constant.md`.

`_standardize_params` flips signs so `a` is positive, which is why a negative `a` and
a negative `x` give the same orbit.

### `frequencies.py` — two frequency sets
`r_frequency`, `theta_frequency`, `phi_frequency` and `gamma` build up to
`mino_frequencies(a, p, e, x)` and `fundamental_frequencies(a, p, e, x)`.
`plunging_mino_frequencies` handles the plunging case. Private `_ellipeinc`,
`_ellippi`, `_ellippiinc` are the incomplete elliptic integrals the closed forms need.

**`gamma` is the Mino-to-observer-time conversion.**

### `stable.py` — `StableOrbit`
Bound geodesics from `(a, p, e, x)`, with `from_constants(a, E, L, Q)` as the
alternative constructor. Methods: `mino_frequencies`, `fundamental_frequencies`,
`trajectory`, `trajectory_deltas`. Module function `radial_solutions` returns the
closures `r(q_r)`, `t_r(q_r)`, `phi_r(q_r)` parametrized by Mino phase.

### `plunge.py` — `PlungingOrbit`
Plunging geodesics from `(a, E, L, Q)` directly, since a plunging orbit has no
`(p, e, x)`. `plunging_radial_integrals` and `plunging_radial_solutions_complex`
handle the case where the radial roots go complex.

### `orbit.py` — the `Orbit` base class
Shared by both orbit types: `trajectory`, `trajectory_deltas`,
`constants_of_motion`, `four_velocity`, `numerical_four_velocity`, plus `plot`,
`animate` and `is_visible` for visualization. **`numerical_four_velocity` exists as a
finite-difference cross-check on the analytic `four_velocity`**, which is a useful
self-test.

### `spacetime.py` — `KerrSpacetime`
`metric(t, r, theta, phi)`, `norm(...)` for checking a four-vector, `separatrix(e, x)`
for the stability boundary, `is_stable(p, e, x)`, and `four_velocity(...)` from
constants and phases.

### `units.py` — conversions
`mass_in_kg`, `distance_in_meters` / `_cm` / `_km` / `_lightyears` / `_au`,
`time_in_seconds` / `_days`, `time2_in_seconds2`, `energy_in_joules`. **Every one
takes the black hole mass `M` explicitly**, because the natural units hide it.

### `initial_conditions.py` — from a state to an orbit
`constants_from_initial_conditions(a, initial_position, initial_velocity)`,
`is_stable(...)` with a tolerance, and `stable_orbit_initial_phases` /
`plunging_orbit_initial_phases` to recover the Mino phases.

## Verified behaviour

**None.** This map was built by reading the repository, not by executing it, and the
package is not installed in this repository's environments. Every statement above is
a reading of source, and the `SKILL.md` names a first probe to run before relying on
it.
