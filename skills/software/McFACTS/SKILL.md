---
name: McFACTS
description: >
  Population synthesis for the full AGN disc channel: black holes captured into a disc,
  migrating, accreting, pairing and merging, with the disc model supplied by pAGN. Load
  this before modelling the AGN channel or interpreting an AGN-channel rate. Covers the
  disc model that is an external dependency and dominates the answer, the migration traps
  that do the pairing, and why this channel predicts spins and eccentricities the others
  do not.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations, environmental_effects]
package: mcfacts
mapped_against: "McFACTS at commit 2d89bb6, 2026-02-10, read 2026-09-02"
repository: https://github.com/McFACTS/McFACTS
repository_access: public
pypi: https://pypi.org/project/mcfacts/
documentation: repository README and IOdocumentation.txt
related: [pAGN, Rapster, cBHBd, COSMIC, gwGenealogy, precession]
knowledge:
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/05_environmental_effects/dynamical_friction_and_accretion.md
  - knowledge/08_black_hole_astrophysics/massive_black_hole_growth.md
  - knowledge/08_black_hole_astrophysics/bondi_accretion_and_nuclear_length_scales.md
---

# McFACTS

**M**onte **C**arlo **F**or **A**GN **C**hannel **T**esting and **S**imulation. Its README
calls it the first public open-source population synthesis code modelling the **full** AGN
channel for detectable binary black hole mergers, and the emphasis on *full* is the point:
capture into the disc, migration, accretion, binary formation, hardening and merger are all
modelled rather than parameterised away.

`skills/knowledge/08_black_hole_astrophysics/formation_channels.md` covers the channels;
this is the code for the one that is hardest to reduce to a rate.

## Links

| | |
|---|---|
| Repository | https://github.com/McFACTS/McFACTS |
| PyPI | https://pypi.org/project/mcfacts/ |
| Documentation | repository README and `IOdocumentation.txt` |

## Entry point

Driven by an `ini` file. `recipes/` holds working configurations, including
`model_choice.ini` and `pAGN_test.ini`, plus the settings used for each of the papers in
`paper_1/`, `paper_2/` and `paper_3/`.

## Conventions and traps

**The disc model is an external package and it dominates the result.** McFACTS depends on
[`pAGN`](../pAGN/SKILL.md), which supplies the Sirko-Goodman and Thompson parametric AGN
disc solutions. **The disc's density, temperature and aspect ratio set the migration rate,
the capture rate and where binaries form**, so an AGN-channel prediction is a statement
about a disc model at least as much as about dynamics. `recipes/pAGN_test.ini` exists
because that dependency needs testing separately.

**Migration traps are what make the channel work.** Black holes migrate through the disc
and pile up where the migration torque changes sign. **That pile-up is the pairing
mechanism**, so the trap's location, which comes from the disc model, largely sets the
merger rate. A result that is insensitive to the disc model is more suspicious than one
that is not.

**This channel predicts things the others do not**, which is why it is testable:
accretion in the disc spins black holes up and aligns them, so the channel predicts
**high, aligned spins**; and binaries formed and hardened in a gas disc can retain
eccentricity. Compare `skills/ideas/astrophysics/dense_cluster_dynamics.md`, which records
that the dynamical channel predicts isotropic spins, and note that **the two channels
differ in the sign of the spin prediction**, not merely in magnitude.

**Hierarchical mergers are natural here and the recoil still applies.** A disc can retain
remnants that a cluster cannot, but the recoil is unchanged;
`skills/ideas/astrophysics/hierarchical_black_hole_growth.md` derives that even the
non-spinning maximum of `175` km/s escapes a globular cluster, and the AGN disc's advantage
is a deeper potential rather than a smaller kick.

**The physics is one module per process and they are separable.** `physics/` holds
`migration.py`, `accretion.py`, `dynamics.py`, `eccentricity.py`, `feedback.py`, `gw.py`,
`tde.py`, `emri.py` and more. **Turning one off is a supported experiment**, which is the
right way to ask what a conclusion depends on.

**Random state is explicit.** `mcfacts_random_state.py` exists so that runs are
reproducible; a population comparison that does not fix it is comparing noise.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `src/mcfacts/physics/` is one module per
process, `objects/agnobject.py` the data model, `setup/` and `inputs/` the configuration,
`external/` the interfaces including pAGN, and `recipes/` the worked configurations.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `2d89bb6`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`recipes/model_choice.ini` first, because the ini is the model, then
`src/mcfacts/physics/migration.py`, which is the process the channel turns on.
`IOdocumentation.txt` documents the outputs.

A good probe: run the same configuration with two different pAGN disc models and compare
the merger rate. **The spread is the disc-model uncertainty**, and it is the number an
AGN-channel rate most needs attached to it.
