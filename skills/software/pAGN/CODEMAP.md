# pAGN: code map

**Provenance.** Mapped against pAGN at commit `9bdd0c0`, dated 2026-04-15, read 2026-09-02, paths relative to the repository root. Where the installed code disagrees with this map, the code wins. Read `Falling back to exploration` in `SKILL.md` first.

## Directory structure

```
pagn/
├── __init__.py
├── __version__.py
├── Sirko.py            # the Sirko-Goodman disc family
├── Thompson.py         # the Thompson star-forming disc family
├── opacities.py        # opacity evaluation and interpolation
├── opacity_tables/     # the tabulated opacities
└── constants.py        # units and physical constants
```

## Module guide

### `Sirko.py`: the Sirko-Goodman disc
Solves the disc structure with the outer region regulated toward marginal Toomre
stability, sustained by an internal heat source. Returns the radial profiles: surface
density, mid-plane density and temperature, aspect ratio, sound speed and the viscous
timescale.

Most AGN-channel population synthesis has used this family.

### `Thompson.py`: the Thompson disc
A star-forming disc supported by radiation pressure from star formation in the outer
region. The physics and profiles differ from Sirko-Goodman, and the parallel interface makes
swapping them a one-line change, as a systematic study requires.

### `opacities.py` and `opacity_tables/`
Opacity as a function of density and temperature, by interpolation over shipped tables.
The opacity closes the temperature structure, so the tables' coverage bounds where the
disc solution is trustworthy. Check for extrapolation at the inner and outer edges.

### `constants.py`
Units and constants. Read it before combining a `pAGN` profile with any other code, since
the radial coordinate convention is the usual place a factor of `GM/c^2` goes missing.

## Dependencies

`numpy`, `scipy`, `matplotlib`, `astropy`. Small and self-contained.

## Downstream use

[`../McFACTS/SKILL.md`](../McFACTS/SKILL.md) depends on it. An AGN-channel merger rate
depends on the disc model at least as much as on the dynamics.
