# McFACTS — Code Map

> **Provenance.** Mapped against McFACTS at commit `2d89bb6`, dated 2026-02-10, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
src/mcfacts/
├── __init__.py, __version__.py, constants.py
├── mcfacts_random_state.py     # explicit RNG state, for reproducible populations
├── objects/
│   └── agnobject.py            # the data model: what an object in the disc is
├── physics/                    # ONE MODULE PER PROCESS
│   ├── migration.py            # migration through the disc, and the traps
│   ├── accretion.py            # accretion, and therefore spin-up and alignment
│   ├── dynamics.py             # encounters and scatterings
│   ├── eccentricity.py         # eccentricity growth and damping
│   ├── feedback.py             # feedback on the disc
│   ├── disk_capture.py         # capture of field black holes into the disc
│   ├── disk_capture_stars.py   # the stellar counterpart
│   ├── star_interactions.py, stellar_interpolation.py
│   ├── gw.py                   # gravitational-wave inspiral and merger
│   ├── emri.py                 # extreme mass ratio inspirals into the central hole
│   ├── tde.py                  # tidal disruption events
│   ├── lum.py                  # luminosities, for electromagnetic counterparts
│   ├── point_masses.py, analytical_velocity.py
│   └── binary/                 # binary formation, hardening and merger
├── external/                   # interfaces to external models, including pAGN
├── setup/, inputs/, outputs/, vis/
recipes/                        # THE MODELS: model_choice.ini, pAGN_test.ini, paper_1..3
docs/, IOdocumentation.txt
```

## Module guide

### `recipes/` — read this first
The `ini` files are the models. `model_choice.ini` is the general template,
`pAGN_test.ini` exercises the disc-model dependency, and `paper_1/`, `paper_2/`, `paper_3/`
hold the configurations behind the published results. **This is the most direct record of
what a McFACTS paper did.**

### `physics/` — one module per process
The separability is the design. Each process is its own module with its own prescriptions,
so a run can turn one off and ask what changed. The ones that dominate a merger rate:

| module | why it matters |
|---|---|
| `migration.py` | migration traps are the pairing mechanism |
| `disk_capture.py` | sets how many black holes are in the disc at all |
| `accretion.py` | spin-up and alignment, the channel's distinctive prediction |
| `binary/` | formation, hardening, and the merger itself |
| `eccentricity.py` | whether the channel produces eccentric mergers |

`emri.py`, `tde.py` and `lum.py` produce the non-binary-black-hole outputs: extreme mass
ratio inspirals, tidal disruptions, and electromagnetic luminosities.

### `objects/agnobject.py`
The data model. A single file defining what an object in the disc is and what is tracked
about it, which bounds what can be output.

### `external/`
Interfaces to external models. **`pAGN` enters here**, and it is a hard dependency declared
in `pyproject.toml`.

### `mcfacts_random_state.py`
Explicit random-state handling. Present because a population synthesis result is a
distribution, and comparing two runs requires knowing whether the difference is the model
or the seed.

### `IOdocumentation.txt`
Documents the output files and columns. Read it before writing an analysis.

## Dependencies

`numpy`, `scipy`, `astropy`, `pandas`, `matplotlib`, and **`pagn`**. Pure Python, 85 files,
which is a notable contrast with [`../COMPAS/SKILL.md`](../COMPAS/SKILL.md) and
[`../CMC/SKILL.md`](../CMC/SKILL.md), where the physics is compiled.

## Relationship to pAGN

[`../pAGN/SKILL.md`](../pAGN/SKILL.md) supplies the disc structure. **McFACTS is dynamics
on top of a disc it does not compute**, so the disc model is an input with its own
uncertainty and its own citation.
