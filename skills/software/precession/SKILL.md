---
name: precession
description: >
  Multi-timescale dynamics of precessing black hole binaries: closed-form solutions for
  spin precession on the precession timescale, orbit-averaged inspiral on the
  radiation-reaction timescale, spin-orbit resonances, effective potentials, morphological
  classification, and remnant estimates. Load this before evolving spins between two
  frequencies, classifying precession morphology, or working with spin-orbit resonances.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [waveform_modelling, populations]
package: precession
mapped_against: "precession 2.1.2, repository state of 2026-06-06"
repository: https://github.com/dgerosa/precession
repository_access: public
pypi: https://pypi.org/project/precession/
documentation: https://dgerosa.github.io/precession/
related: [lalsuite, gwGenealogy, gwModels]
---

# precession

The multi-timescale framework: spin precession is fast, radiation reaction is slow, and
separating the two gives closed-form solutions on the precession timescale that can then
be evolved secularly. That separation is what makes evolving spins from one frequency to
another cheap enough to do inside a population study.

The whole library is a single module, `precession.py`, with everything exported at top
level.

## Links

| | |
|---|---|
| Repository | https://github.com/dgerosa/precession |
| PyPI | https://pypi.org/project/precession/ |
| Install | `pip install precession` |
| Import | `import precession` |
| Documentation | https://dgerosa.github.io/precession/ |
| Key papers | [1605.01067](https://arxiv.org/abs/1605.01067), [2304.04801](https://arxiv.org/abs/2304.04801), [2310.16893](https://arxiv.org/abs/2310.16893) |

## What it is for

| Task | Where to go |
|---|---|
| Everything | the top-level `precession` namespace |
| Precession-timescale solutions | closed-form spin evolution routines |
| Inspiral between two frequencies | orbit-averaged inspiral integration |
| Morphological classification | the morphology routines (librating / circulating) |
| Spin-orbit resonances | effective-potential routines |
| Remnant mass, spin, kick | the remnant routines |
| Eccentricity extension | `precession/eccentricity.py` |

## Minimal use

```python
import precession

# Every public function is in the top-level namespace.
print([n for n in dir(precession) if not n.startswith("_")])
```

## Conventions and traps

- **Version 2 is not backward compatible with version 1.** The v1 API is a separate
  branch with separate documentation. Code found online that predates the rewrite will
  not run, and the failure is usually a missing name rather than a wrong answer.
- Spins evolved between two frequencies are frequency-referenced quantities. A spin
  reported without the frequency at which it was defined is not a spin.
- The morphological classification (librating about 0, librating about pi, circulating) is
  a discrete label on a continuous system, and near a boundary the label flips under tiny
  parameter changes. It is a description, not a conserved quantity.
- The multi-timescale approximation assumes a clean separation of timescales. It degrades
  near merger, where the two rates approach each other.

## Structure

`CODEMAP.md` in this directory maps the single-module layout and the eccentricity
extension. Because the library is one file, `grep -nE '^def ' precession/precession.py`
gives the complete public surface in one command and is the fastest reference.

## Falling back to exploration

Mapped against **precession 2.1.2** (repository state of 2026-06-06).

```python
import precession
print(precession.__version__, precession.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This package's documentation site is well maintained and is a
reasonable second stop after the source.
