---
name: COSMIC
description: >
  Rapid binary population synthesis built on BSE with modern compact-object prescriptions,
  producing realistic compact binary populations from a Fortran core with a Python
  interface. Load this before generating a binary population, interpreting a rate, or
  reading a population-synthesis paper's settings. Covers the BSE flag dictionary that is
  the model, the sampling convergence criterion, and the fact that a population is a
  metallicity grid rather than a run.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: cosmic
mapped_against: "COSMIC at commit ebc3a70, 2026-08-04, read 2026-09-02"
repository: https://github.com/COSMIC-PopSynth/COSMIC
repository_access: public
pypi: https://pypi.org/project/cosmic-popsynth/
documentation: https://cosmic-popsynth.github.io
related: [COMPAS, CMC, Rapster, cBHBd, gwGenealogy, gwpopulation]
knowledge:
  - knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/08_black_hole_astrophysics/roche_lobes_and_mass_transfer.md
---

# COSMIC

Breivik and collaborators' `COSMIC` is a **rapid binary population synthesis suite**: it
evolves large numbers of binaries through a parameterised prescription rather than a
stellar structure calculation, which is what makes a population of `1e6` systems possible.

Its core is `BSE` (Hurley et al. 2002) with modifications for compact-binary formation:
metallicity-dependent winds, updated black hole natal kicks, and revised remnant mass
prescriptions. Reference: Breivik et al. (2020), *ApJ* **898**, 71.

**The physics is a dictionary of flags, and that dictionary is the model.**
`skills/knowledge/08_black_hole_astrophysics/formation_channels.md` describes what the
channels are; this package is where the choices between them are made numerically.

## Links

| | |
|---|---|
| Repository | https://github.com/COSMIC-PopSynth/COSMIC |
| PyPI | https://pypi.org/project/cosmic-popsynth/ |
| Documentation | https://cosmic-popsynth.github.io |

**The distribution is `cosmic-popsynth` and the import is `cosmic`.**

## Entry point

```python
from cosmic.sample.initialbinarytable import InitialBinaryTable
from cosmic.evolve import Evolve

initial, mass_singles, mass_binaries, n_singles, n_binaries = \
    InitialBinaryTable.sampler("independent", ...)
bpp, bcm, initC, kick_info = Evolve.evolve(initialbinarytable=initial, BSEDict=BSEDict)
```

`Evolve.evolve` returns **four** tables and they answer different questions.

## Conventions and traps

**`BSEDict` is the model.** Every prescription is a flag or a parameter in it: the
common-envelope efficiency `alpha1`, the binding energy `lambdaf`, the kick distribution
`sigma`, the wind factors, the remnant mass prescription `remnantflag`, and dozens more.
**A population-synthesis result is meaningless without its `BSEDict`**, and two papers
differing by a factor of ten in rate usually differ in this dictionary rather than in
anything else.
`skills/knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md`
covers why `alpha1` and `sigma` dominate.

**The four output tables are not interchangeable.** `bpp` records evolutionary
**stage changes**, `bcm` samples the state at **fixed times**, `initC` holds the initial
conditions needed to reproduce a system, and `kick_info` the supernova kicks. **Counting
mergers in `bcm` and in `bpp` gives different numbers**, because one is a time sampling and
the other an event log.

**A population is a metallicity grid, not a run.** Compact binary formation depends
strongly on metallicity, and a realistic population weights runs at several metallicities by
a star-formation history. **A single-metallicity run is not a population**, and the
weighting is a separate step outside the evolution.

**The sampler converges on a shape, not a count.** `InitialBinaryTable.sampler` supports a
convergence criterion so that sampling stops when the distribution of interest has
stabilised. **The number of binaries evolved is therefore not the number to normalise a
rate by**; the returned `mass_singles`, `mass_binaries`, `n_singles` and `n_binaries` are,
because a rate needs the total star-forming mass represented.

**Ignoring those four returned normalisation quantities is the standard way to get a rate
wrong by a large factor**, and the error is silent since the shape of the population is
unaffected.

**The core is compiled Fortran.** Installation builds it through `meson`, so an install
failure is usually a compiler problem rather than a Python one.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `src/cosmic/evolve.py` is the interface
to the Fortran core, `sample/` the initial conditions and samplers, `utils.py` the
conversions and rate helpers, `checkstate.py` the evolutionary state bookkeeping, and
`plotting.py` the standard diagnostics.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `ebc3a70`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`src/cosmic/evolve.py` for the interface, then the documentation's settings page, which is
generated by `docs/create_settings_html.py` from the flag definitions and is the
authoritative `BSEDict` reference.

A good probe: evolve one binary with a known outcome and inspect `bpp` row by row. **The
stage codes are the language of the whole subject**, and reading one system's history is
the fastest way to learn them.
