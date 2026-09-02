# pAGN — Code Map

> **Provenance.** Mapped against pAGN at commit `9bdd0c0`, dated 2026-04-15, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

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

### `Sirko.py` — the Sirko-Goodman disc
Solves the disc structure with the outer region regulated toward marginal Toomre
stability, sustained by an internal heat source. Returns the radial profiles: surface
density, mid-plane density and temperature, aspect ratio, sound speed and the viscous
timescale.

This is the family most AGN-channel population synthesis has used.

### `Thompson.py` — the Thompson disc
A star-forming disc supported by radiation pressure from star formation in the outer
region. **Different physics, different profiles**, and the parallel interface makes
swapping them a one-line change, which is exactly what a systematic study should do.

### `opacities.py` and `opacity_tables/`
Opacity as a function of density and temperature, by interpolation over shipped tables.
**The opacity closes the temperature structure**, so the tables' coverage bounds where the
disc solution is trustworthy. Check for extrapolation at the inner and outer edges.

### `constants.py`
Units and constants. Read it before combining a `pAGN` profile with any other code, since
the radial coordinate convention is the usual place a factor of `GM/c^2` goes missing.

## Dependencies

`numpy`, `scipy`, `matplotlib`, `astropy`. Small and self-contained, which is appropriate
for a package whose job is to be a dependency.

## Why it is in this tree

Because [`../McFACTS/SKILL.md`](../McFACTS/SKILL.md) depends on it, and because an
AGN-channel merger rate is a statement about a disc model at least as much as about
dynamics. **A code map for the dynamics without one for the disc would misrepresent where
the uncertainty lives.**
