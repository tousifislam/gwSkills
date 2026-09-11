---
name: teobresums
description: >
  TEOBResumS, the effective-one-body waveform model implemented in C with a Python
  extension: BBH, BNS and BHNS, quasi-circular or generic (eccentric and hyperbolic)
  orbits, precessing and non-precessing spins, higher multipoles, with a post-adiabatic
  fast mode. Load this before generating an EOB waveform with TEOBResumS, especially for
  eccentric or hyperbolic orbits.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling]
package: EOBRun_module
mapped_against: "TEOBResumS Dali branch, repository state of 2026-07-10"
repository: https://bitbucket.org/eob_ihes/teobresums/
repository_access: public
pypi: https://pypi.org/project/teobresums/
documentation: https://bitbucket.org/eob_ihes/teobresums/wiki/Home
related: [pyseobnr, gwModeller, gwMiner, pycbc]
---

# TEOBResumS

A C EOB code with a thin CPython wrapper. The Python module is named `EOBRun_module`,
which matches neither the repository name nor the PyPI name, and it takes a single
parameter dictionary rather than keyword arguments.

Two model lines are tagged separately: **GIOTTO** for quasi-circular precessing and
non-precessing systems with higher modes, and **Dali** for generic orbits, meaning
eccentric and hyperbolic. They are different branches, and which one is installed decides
what physics is available.

## Links

| | |
|---|---|
| Repository | https://bitbucket.org/eob_ihes/teobresums/ |
| PyPI | https://pypi.org/project/teobresums/ |
| Wiki | https://bitbucket.org/eob_ihes/teobresums/wiki/Home |
| Install | `pip install teobresums`, or build from `Python/` in a checkout |
| Import | `import EOBRun_module` |
| Versions | tagged on master; versions used in papers are tagged with the arXiv number |

## What it is for

| Task | Where to go |
|---|---|
| Generate a waveform | `EOBRun_module.EOBRunPy(pars)` |
| Worked examples | `Python/Examples/Example{GW150914,EccentricBBH,EccentricPrecessingBBH,HyperbolicBBH,Match}.py` |
| The dynamics | `C/src/TEOBResumSDynamics.c`, `TEOBResumSMetric.c`, `TEOBResumSFlux.c` |
| NR calibration coefficients | `C/src/TEOBResumSFits.c` |
| Post-adiabatic fast mode | `C/src/TEOBResumSPostAdiab.c` |
| PyCBC integration | `PyCBC/teobresums.py` |
| Parameter files, batch runs, NQC iteration | `Utils/` |

## Minimal use

```python
import EOBRun_module as EOB

pars = {"q": 3.0, "chi1": 0.5, "chi2": 0.0, ...}
t, hp, hc = EOB.EOBRunPy(pars)
```

## Conventions and traps

- **The parameter dictionary is the API.** Keys are strings, many are integer flags, and
  an unrecognised key is often ignored rather than rejected. A typo in a flag name gives
  you a valid waveform computed with the default. The `Python/Examples/` scripts are the
  authoritative list of working key combinations, more so than any documentation.
- Which branch is installed decides the physics: eccentric and hyperbolic orbits are
  Dali; quasi-circular precessing with higher modes is GIOTTO. Asking a GIOTTO build for
  an eccentric waveform does not produce an eccentric waveform.
- The eccentricity parameter is TEOBResumS's own definition, at its own reference point.
  Do not equate it with `e_t` from a PN paper or with the SEOBNRv5EHM Keplerian `e`
  without an explicit conversion.
- The post-adiabatic mode is an approximation applied to the early inspiral for speed. It
  is on by default in some configurations; know which you used before quoting accuracy.
- The C extension is compiled at install. A compiler and Python development headers are
  required, and an import failure is usually a build failure.

## Structure

`CODEMAP.md` in this directory maps the C core, the Python bindings, the PyCBC plugin,
and the utilities.

## Falling back to exploration

Mapped against the **Dali branch** (repository state of 2026-07-10). Being a branch, not
a release, this is among the less stable maps here.

```python
import EOBRun_module
print(EOBRun_module.__file__)
```

There is no reliable `__version__` on the extension module. Determine the version from
the checkout (`git describe`) or the installed distribution metadata, then go to
[`../EXPLORATION.md`](../EXPLORATION.md). For key names, read
`C/src/TEOBResumSPars.c` in the source: that file is the real specification of the
parameter dictionary.
