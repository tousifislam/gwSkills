---
name: mobse
description: >
  Giacobbo, Iorio, Mapelli and Spera's MOBSE and MOSSE, a BSE and SSE derivative with
  metallicity-dependent winds tied to the Eddington factor, revised natal kicks, pair
  instability, and black hole spins. Load this when reading a Mapelli-group population
  result, since its flag block is the model. It is Fortran, it is configured by
  whitespace-ordered numbers, and it has not been touched since 2022.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: mobse
mapped_against: "mobse_open at commit 07f0d13, 2022-03-19, read 2026-09-02"
repository: https://gitlab.com/micmap/mobse_open
repository_access: public
pypi: none
documentation: none
related: [COMPAS, COSMIC, POSYDON, CMC, Rapster, cBHBd, gaiamock, precession]
knowledge:
  - knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/08_black_hole_astrophysics/roche_lobes_and_mass_transfer.md
---

# mobse

`MOBSE` (binary) and `MOSSE` (single) are **an upgraded custom version of BSE and SSE**
(Hurley *et al.* 2002), by Giacobbo, Iorio, Mapelli and Spera. This repository is the
version carrying **black hole spins**.

Anchoring papers:

- Giacobbo, Mapelli and Spera (2018), *MNRAS* **474**, 2959: metallicity, mass-loss rate
  and Eddington factor.
- Giacobbo and Mapelli (2018), *MNRAS* **480**, 2011: progenitors of compact-object
  binaries, and the impact of common envelope and natal kicks.
- Giacobbo and Mapelli (2020), *ApJ* **891**, 141: revising natal kick prescriptions.

**This is the engine behind a large body of Mapelli-group population work**, including the
young, globular and nuclear cluster comparisons and the cosmic merger rate density papers
listed in its README, and it is what
[`../CMC/SKILL.md`](../CMC/SKILL.md)-style cluster studies from that group feed on.

## Links

| | |
|---|---|
| Repository | https://gitlab.com/micmap/mobse_open |
| PyPI | not on PyPI |
| Documentation | none; the README's file-by-file list is the reference |

## State of the code

**Last commit 2022-03-19.** Four years stale at the time of mapping. There is no packaging,
no test suite, no versioning, and no API: it is Fortran compiled by a `Makefile` and driven
by input files.

**Read it as the specification of published results rather than as a tool to extend.** For
new work, [`../COMPAS/SKILL.md`](../COMPAS/SKILL.md) and
[`../POSYDON/SKILL.md`](../POSYDON/SKILL.md) are maintained; POSYDON in particular replaces
the fitting formulae at the heart of BSE with interpolated MESA grids.

## Entry point

```bash
cd src && make
./mobse    # one binary,  reads ../input/binary.in
./mosse    # one star,    reads ../input/single.in
./popsyn   # a population, reads ../input/popsyn.in and popsyn_const.in
```

`popsyn_runs.sh` and `wrapper_mosse.sh` drive batches.

## The input files are the model, and they are positional

**There are no keywords.** `binary.in` is whitespace-separated numbers whose meaning is
fixed by position, documented only by comment lines below them:

```
m_zams1  m_zams2  max_time  period  type1  type2  Z  ecc
neta  bwind  hewind  alpha1  lambda
ceflag  tflag  ifflag  wdflag  bhflag  nsflag  piflag  spinflag  baveraflag  mxns  idum
pts1  pts2  pts3
sigma1  sigma2  beta  xi  acc2  epsnov  eddfac  gamma
```

**Miscounting a column silently changes the physics.** This is the single largest practical
trap in the package.

`popsyn.in` is a count followed by one line per binary:
`index m1 m2 period ecc Z max_time`. The shipped example is `200000` systems at `Z = 0.002`.

## The flags that carry the science

**`alpha1` and `lambda` are the two parameters nobody knows.**
`skills/knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md` has a
section by that name: the common envelope efficiency and the envelope structure parameter
are the dominant uncertainty in isolated binary formation, and the same file records a rate
estimate that comes out **two orders of magnitude too high** when they are chosen badly. The
shipped `binary.in` sets `alpha1 = 0.1`, `lambda = 0.1`. **Any MOBSE result is conditional
on those two numbers, and they are on line two of an unlabelled file.**

**`sigma1` and `sigma2` are the natal kick dispersions**, both `265.0` km/s in the shipped
input, the standard Hobbs value. The same knowledge file derives that **the kick, not the
mass loss, is usually what destroys the binary**, so this is the second most consequential
number in the file. Giacobbo and Mapelli (2020) is specifically about revising these
prescriptions, so the default is not the paper's recommendation and you should check which
you want.

**`eddfac` is the Eddington factor**, the mechanism of Giacobbo, Mapelli and Spera (2018).
MOBSE's distinguishing physics is that **mass-loss rates depend on metallicity through the
Eddington ratio of the star**, which is what lets low-metallicity progenitors retain mass
and produce heavy black holes. `mlwind.f` and `eddington.f` are where it lives.

**`piflag` switches pair instability**, `pisn.f`. This sets the upper mass gap, and
`skills/knowledge/08_black_hole_astrophysics/tov_equation_and_maximum_masses.md` covers the
lower one.

**`bhflag`, `nsflag` and `fallback.f` set the remnant mass prescription**, which is what
turns a stellar core into a compact object mass. Different choices move the black hole mass
function bodily.

**`spinflag` and `baveraflag` are what this repository adds**, with `BHspin.f`, `NSspin.f`,
`NSspinup.f` and `WRspinup.f`. **Spins in a population synthesis code are a prescription,
not a calculation**, and this matters because spin is the observable most often used to
argue for a formation channel; see
`skills/knowledge/08_black_hole_astrophysics/formation_channels.md`.

**`mxns` is the maximum neutron star mass**, `3.0` in the shipped input, and it is the
number that decides whether a remnant is labelled a neutron star or a black hole.

**`idum` is the random seed**, and it appears twice, in `binary.in` and `popsyn_const.in`.
Reproducibility depends on it.

**`beta`, `xi`, `acc2` and `epsnov` govern mass transfer and accretion efficiency**; see
`skills/knowledge/08_black_hole_astrophysics/roche_lobes_and_mass_transfer.md`. The
Bouffanais *et al.* (2021) paper in the README constrains `acc2` against LIGO-Virgo black
holes, so it is a fitted quantity in that literature rather than a fixed one.

**`pts1`, `pts2`, `pts3` are timestep controls**, `0.05, 0.01, 0.02`. They are numerics, not
physics, but a population run that is too coarse loses short-lived phases.

## Conventions and traps

**Subroutine names match BSE but the contents do not.** The README flags upgraded routines
with `(*)` and new ones with `(+)`. **Reading BSE documentation for a MOBSE routine will
mislead you**, which is exactly why that annotation exists.

**Metallicity is per binary in `popsyn.in`, not global.** The shipped file repeats
`0.0020` on every line, which makes it look like a global setting.

**`Z` and `max_time` sit at the end of each population line**, so a truncated line silently
takes defaults from whatever the parser leaves.

**The output is data files, not a return value.** `mobse.f` and `mosse.f` write files in the
BSE style, and downstream analysis is yours to write.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `07f0d13`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read the
README's annotated file list first, since it marks which routines diverge from BSE, then
`input/binary.in` with its comment block beside you, then `mlwind.f` and `eddington.f`.

A good probe: evolve one massive binary twice, changing only `alpha1` from `0.1` to `1.0`,
and compare the outcome. **The common envelope parameter can decide between a merger and a
disruption for the same progenitor**, and seeing that on one system is the fastest way to
understand why the rate uncertainty in layer 08 is two orders of magnitude wide.
