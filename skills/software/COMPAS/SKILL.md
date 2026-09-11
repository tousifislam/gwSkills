---
name: COMPAS
description: >
  Rapid binary population synthesis in C++ with a Python analysis layer, designed so that
  evolution prescriptions and model parameters can be varied systematically. Load this
  before running a population, comparing prescriptions, or reading a COMPAS-based rate.
  Covers the compiled binary that is the actual program, the HDF5 output whose structure
  is the analysis, and the cosmic-integration step that turns a population into a rate.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: compas_python_utils
mapped_against: "COMPAS at commit e728869, 2026-08-26, read 2026-09-02"
repository: https://github.com/TeamCOMPAS/COMPAS
repository_access: public
pypi: none
documentation: https://compas.science/ and https://compas.readthedocs.io
related: [COSMIC, CMC, Rapster, cBHBd, gwGenealogy, gwpopulation]
knowledge:
  - knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/08_black_hole_astrophysics/chandrasekhar_limit_and_degenerate_stars.md
---

# COMPAS

**C**ompact **O**bject **M**ergers: **P**opulation **A**strophysics and **S**tatistics. A
rapid binary population synthesis code whose stated design goal is that **evolution
prescriptions and model parameters are easy to vary**, which makes it the natural tool for
asking how much a conclusion depends on a prescription rather than on the data.

It is an independent implementation of physics that overlaps [`COSMIC`](../COSMIC/SKILL.md).
**Disagreement between the two is informative rather than a bug**, and comparing them is
one of the few available handles on prescription uncertainty.

## Links

| | |
|---|---|
| Repository | https://github.com/TeamCOMPAS/COMPAS |
| PyPI | not on PyPI, build from the repository |
| Documentation | https://compas.science/ |

## Entry point

**The program is a compiled C++ executable, not a Python function.** A run is

```
./COMPAS --number-of-systems 1000000 --metallicity 0.0142 [many flags]
```

writing HDF5. The Python layer, `compas_python_utils`, then reads and post-processes it.

```python
from compas_python_utils import h5view, h5sample
```

## Conventions and traps

**The command-line flags are the model.** Everything, the common-envelope prescription, the
kick distribution, the mass-transfer stability criterion, the remnant mass prescription, is
a flag. **A COMPAS result is defined by its command line**, and reproducing one means
reproducing that, not the version alone.

**The C++ is the physics; the Python is analysis.** `src/` holds `BaseStar`,
`BaseBinaryStar`, `BinaryConstituentStar`, `BH`, `HeGB` and the rest. **Looking for the
evolution prescriptions in the Python tree is looking in the wrong language**, and it is
the most common way to misread this repository.

**Output is HDF5 and its structure is the analysis.** `h5view.py`, `h5copy.py` and
`h5sample.py` exist because the files are large and the structure is not obvious.
**Read `h5view` output before writing any analysis**, since which group a quantity lives in
determines what it means.

**`cosmic_integration` is where a population becomes a rate.** Convolving a
metallicity-dependent population with a star-formation history is a separate step with its
own assumptions, and it usually dominates the uncertainty on a quoted rate.
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md` covers the
formalism, and `skills/ideas/astrophysics/massive_black_hole_seeds.md` derives the general
point that **a rate is a product, so measuring it constrains neither factor.**

**Detailed evolution output is a separate, expensive mode.**
`detailed_evolution_plotter` consumes it. A population run does not produce it, and turning
it on for `1e6` systems is not viable.

**A run is single-metallicity unless you grid it.** Same caution as `COSMIC`: a realistic
population is a weighted grid.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `src/` is the C++ evolution code,
`compas_python_utils/` the Python analysis layer including `cosmic_integration` and the
HDF5 tools, `py_tests/` the tests, and `online-docs/` the documentation source.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `e728869`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/BaseBinaryStar.h` for the binary evolution interface and `src/BaseStar.h` for the
single-star one, then the online documentation's options page for the flags.

A good probe: run a small population, then run `h5view` on the output and read the group
structure before analysing anything. **The structure is the data model**, and assuming it
is the fastest way to compute the wrong quantity.
