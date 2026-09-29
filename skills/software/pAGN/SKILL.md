---
name: pAGN
description: >
  Solutions to parametric AGN accretion disc models, Sirko-Goodman and Thompson, giving
  density, temperature, aspect ratio and opacity as functions of radius. Load this before
  modelling anything embedded in an AGN disc, and before interpreting an AGN-channel
  merger rate. Covers the two disc families that disagree, the opacity tables underneath
  them, and why the disc model is an assumption rather than a background.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [environmental_effects, populations]
package: pagn
mapped_against: "pAGN at commit 9bdd0c0, 2026-04-15, read 2026-09-02"
repository: https://gitlab.com/aatrani/pagn
repository_access: public
pypi: https://pypi.org/project/pagn/
documentation: https://aatrani.gitlab.io/pagn
related: [McFACTS, Rapster, cBHBd, gwGenealogy]
knowledge:
  - knowledge/05_environmental_effects/dynamical_friction_and_accretion.md
  - knowledge/08_black_hole_astrophysics/bondi_accretion_and_nuclear_length_scales.md
  - knowledge/08_black_hole_astrophysics/massive_black_hole_growth.md
  - knowledge/05_environmental_effects/environmental_dephasing.md
---

# pAGN

`pAGN` solves parametric AGN accretion disc models and returns the radial structure: surface
density, mid-plane density and temperature, aspect ratio, opacity and the associated
timescales. It implements two disc families, Sirko and Goodman and Thompson, each in its own
module.

[`../McFACTS/SKILL.md`](../McFACTS/SKILL.md) migrates black holes through this disc, so an
AGN-channel merger rate is downstream of a choice made here.

## Links

| | |
|---|---|
| Repository | https://gitlab.com/aatrani/pagn |
| PyPI | https://pypi.org/project/pagn/ |
| Documentation | https://aatrani.gitlab.io/pagn |

## Entry point

```python
from pagn import Sirko, Thompson

disc = Sirko.SirkoAGN(Mbh=..., le=..., Mdot=..., alpha=...)
disc.solve_disk(...)
```

`Thompson.ThompsonAGN` is the parallel interface for the other family.

## Conventions and traps

**Two disc families, different physics.** Sirko-Goodman regulates the outer disc by marginal
Toomre stability with an internal heat source; Thompson's is a star-forming disc with
radiation-pressure support. They give different aspect ratios and density profiles at the
radii where black holes are captured, so the choice propagates into a migration rate.

**The disc is an assumption with a citation.** In an AGN-channel population synthesis it is
easy to treat the disc as fixed scenery.
`skills/ideas/astrophysics/massive_black_hole_environments.md` derives the general case: the
environment enters the answer, and its uncertainty belongs in the error budget rather than in
the setup.

**Opacity tables.** Shipped and interpolated by `opacities.py` from the `opacity_tables`
directory. The opacity sets the temperature structure, so an interpolation that runs off the
edge of a table changes the disc rather than raising, the usual failure mode of tabulated
microphysics.

**Free parameters.** The black hole mass, the Eddington ratio or accretion rate, and the
viscosity `alpha` are the whole model. A published AGN-channel rate should state all of them,
and often does not.

**Radial units.** Usually gravitational radii. Check before combining with a dynamics code
that works in physical units;
`skills/knowledge/08_black_hole_astrophysics/bondi_accretion_and_nuclear_length_scales.md`
covers which length scales matter and why they differ by many orders of magnitude.

## Module guide

See [`CODEMAP.md`](CODEMAP.md): `Sirko.py` and `Thompson.py` are the two disc families,
`opacities.py` and `opacity_tables/` the microphysics, and `constants.py` the units.

## Falling back to exploration

This map describes commit `9bdd0c0`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `pagn/Sirko.py` for the solution structure,
then `pagn/opacities.py` for what underpins it.

A good probe: solve both disc families at the same black hole mass and accretion rate and
compare the aspect ratio at the radii where McFACTS captures black holes. That difference is
the disc-model systematic on an AGN-channel result, and it is rarely quoted.
