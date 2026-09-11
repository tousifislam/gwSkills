---
name: kuibit
description: >
  Bozzola's Python library for reading and analysing Einstein Toolkit simulations: one object
  model over the Cactus output formats, with grid functions, horizons, multipoles and
  waveform extraction already implemented. Load this instead of parsing Cactus output by
  hand, which is the task it exists to stop you doing.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [numerical_relativity]
package: kuibit
mapped_against: "kuibit at commit 8bf134a, 2026-08-27, read 2026-09-02"
repository: https://github.com/Sbozzolo/kuibit
repository_access: public
pypi: https://pypi.org/project/kuibit/
documentation: none
related: [sxs, scri, mayawaves, spectre, nrpy, GRChombo, Dendro-GR, gwpy]
knowledge:
  - knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md
  - knowledge/10_numerical_relativity/catalogue_error_budgets.md
  - knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md
  - knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md
---

# kuibit

**Read and analyse Einstein Toolkit simulations.** GPLv3, JOSS `10.21105/joss.03099`.

**Its value is that Cactus output is many formats and this is one object model over them.**
ASCII scalars, HDF5 grid functions, horizon files, multipole files, timers, TwoPunctures
metadata: `kuibit` presents them as Python objects with a consistent interface.

**This is the Einstein Toolkit analogue of [`../sxs/SKILL.md`](../sxs/SKILL.md)**, which
serves the SXS catalogue, and of [`../mayawaves/SKILL.md`](../mayawaves/SKILL.md), which
serves MAYA.

## Links

| | |
|---|---|
| Repository | https://github.com/Sbozzolo/kuibit |
| PyPI | https://pypi.org/project/kuibit/ |
| Documentation | none in-repo; `docs/` builds it |

## The `cactus_*` modules are the reader, and the rest is the analysis

| Module | Reads |
|---|---|
| `cactus_grid_functions.py` | Grid data, 1D through 3D, ASCII and HDF5 |
| `cactus_scalars.py` | Reductions and scalar time series |
| `cactus_horizons.py` | Apparent and isolated horizon output |
| `cactus_multipoles.py` | Multipole decompositions |
| `cactus_waves.py` | **Waveforms** |
| `cactus_twopunctures.py` | Initial data metadata |
| `cactus_timers.py` | Performance |
| `cactus_ascii_utils.py` | Format plumbing |

**Everything else builds on those**: `series.py` and `frequencyseries.py` for time and
frequency domain, `grid_data.py` for the grid abstraction, `gw_utils.py`, `gw_mismatch.py`,
`hor_utils.py`, `sensitivity_curves.py`, `masks.py`, `numerical.py`.

## Conventions and traps

**`psi_4` is not strain, and the conversion is where the errors are.** `cactus_waves.py`
handles both. **Two time integrations separate them, and each introduces an integration
constant**; the standard remedies are fixed-frequency integration or polynomial
detrending, and **the choice changes the low-frequency content of the waveform**. See
`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`.

**Finite extraction radius is a systematic and this library makes it easy to see.**
Multipoles are read per radius. **Extract at several and compare after scaling by `r`**, which
is the probe the GRChombo and Dendro-GR maps also recommend.

**Junk radiation is at the start of every simulation.**
`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md` records why:
the initial data is not exactly a quasi-circular binary, and the difference radiates away in
the first orbits. **Any analysis must discard that stretch, and `cactus_twopunctures.py` is
where the initial data parameters that determine its size live.**

**`gw_mismatch.py` computes mismatches, and a mismatch needs a noise curve.**
`sensitivity_curves.py` supplies them. **A mismatch quoted without total mass and PSD is not
a number**, which
`skills/pitfalls/waveform_modeling/mismatch_depends_on_mass_and_psd.md` states as a trap.

**Grid functions can be enormous and the library is lazy where it can be.** Reading a 3D
HDF5 output eagerly will exhaust memory; check what a call actually loads.

**Refinement levels are explicit in the grid data model.** An Einstein Toolkit run is
mesh-refined, and a grid function is a hierarchy rather than an array. **Flattening it
without thinking about which level covers your region is a quiet error.**

**GPLv3**, which is more restrictive than most packages in this tree and matters if you
intend to redistribute.

**`argparse_helper.py` supports the shipped analysis scripts**, and `examples/` is the
practical documentation.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `8bf134a`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`cactus_waves.py` first, because waveform extraction is where the physics choices are, then
`grid_data.py` for the refinement hierarchy.

A good probe: load one simulation's `psi_4` at every available extraction radius, convert to
strain twice using two integration methods, and overlay. **The spread is your extraction and
integration systematic**, and it is the number that
`skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md`
says a surrogate cannot beat.
