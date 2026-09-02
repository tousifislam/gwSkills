# qnm — Code Map

> **Provenance.** Mapped against qnm 0.4.4, installed package state of 2026-09-01.
> Every path below is relative to the installed package root. No path here is tied
> to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
qnm/
├── __init__.py               # exports modes_cache, download_data, and the submodules
├── _version.py               # version string
├── angular.py                # spin-weighted spheroidal harmonics, separation constant
├── radial.py                 # Leaver radial continued fraction
├── contfrac.py               # Lentz algorithm for continued fractions
├── nearby.py                 # root finder seeded near a known solution
├── spinsequence.py           # KerrSpinSeq: follow a mode from a = 0 upward
├── cached.py                 # on-disk cache, QNMDict, cache paths
└── schwarzschild/
    ├── __init__.py
    ├── approx.py             # analytic Schwarzschild estimates, used as seeds
    ├── overtonesequence.py   # follow overtones at a = 0
    └── tabulated.py          # tabulated Schwarzschild values
```

## Module guide

### `__init__.py` — the public surface
Exports `modes_cache`, `download_data`, and the submodules `angular`, `radial`,
`contfrac`, `nearby`, `cached`, `spinsequence`, `schwarzschild`. **`modes_cache` is
the only entry point most callers need.**

### `spinsequence.py` — `KerrSpinSeq`
The object `modes_cache` returns. Follows a single `(s, l, m, n)` mode as a function
of spin, starting from the Schwarzschild value and stepping upward, using the previous
solution to seed the next. Calling the object at a spin interpolates the sequence and
returns `(omega, A, C)`.

Key names: `Schw_QNM_estimate`, `NearbyRootFinder`, `swsphericalh_A`,
`C_and_sep_const_closest`, `l_min`.

### `radial.py` — the Leaver radial problem
The radial continued fraction whose roots are the quasinormal frequencies. Holds the
recursion coefficients and the singular-point exponents that set the boundary
conditions of
`skills/knowledge/04_black_holes/teukolsky_asymptotics_and_boundary_conditions.md`.

Key names: `lentz`, `sing_pt_char_exps`, `D_coeffs`, `leaver_cf_trunc_inversion`,
`rad_a`, `rad_b`.

### `angular.py` — the spheroidal problem
The angular separation constant and the spherical-spheroidal mixing coefficients, by
matrix diagonalization in the spherical basis. **This is where the `C` array comes
from**, and `l_min(s, m)` here is what indexes it.

Key names: `swsphericalh_A`, `M_matrix_elem`, `give_M_matrix_elem_ufunc`, `l_min`,
`ells`.

### `contfrac.py` — continued fractions
Lentz's algorithm, used by both the radial and angular solvers.

Key names: `lentz`, `lentz_gen`.

### `nearby.py` — root finding
`NearbyRootFinder`, which locates a root given a nearby starting guess. This is what
makes sequence following work: each spin step reuses the previous root.

Key names: `sep_const_closest`, `C_and_sep_const_closest`, `NearbyRootFinder`.

### `cached.py` — the on-disk cache
`QNMDict` and the cache-path helpers. `get_cachedir()` names the directory,
`mode_pickle_path` the per-mode file. **`qnm.download_data()` populates it**, and a
first call without it may block on network.

Key names: `KerrSpinSeq`, `QNMDict`, `get_home`, `get_cachedir`, `mode_pickle_path`,
`l_min`.

### `schwarzschild/` — the `a = 0` starting points
`approx.py` holds analytic estimates used as seeds, `tabulated.py` stored values, and
`overtonesequence.py` follows overtones at zero spin. Sequence following in
`spinsequence.py` starts here.

## Verified behaviour

Established by direct call against `qnm 0.4.4`:

| Call | Result |
|---|---|
| `modes_cache(s=-2, l=2, m=2, n=0)(a=0.0)` | `M omega = 0.37367 - 0.08896i` |
| same, `a=0.7` | `M omega = 0.53260 - 0.08079i`, `A = 2.9032 + 0.1832i` |
| length of `C` at `a=0.7` | 19 mixing coefficients |
| `modes_cache` return type | `KerrSpinSeq`, not a scalar |

`skills/knowledge/04_black_holes/scripts/check_light_ring.py` uses the first of these as
part of the eikonal-correspondence test, so a change in `qnm`'s convention would fail
that check rather than propagate silently.
