---
name: fastcluster_open
description: >
  Script-based simulation of black hole binary formation and hierarchical mergers in star
  clusters: original and dynamically formed binaries, Peters orbital decay with and
  without exchange interactions, and generation tracking for repeated mergers. Load this
  for cluster hierarchical merger simulations run from the command line.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: not a Python package
mapped_against: "unversioned, repository state of 2024-12-16"
repository: https://gitlab.com/micmap/fastcluster_open
repository_access: public
pypi: none
documentation: repository input/ and analysis/
related: [Rapster, cBHBd, gwGenealogy]
---

# fastcluster_open

The lightest of the three cluster codes in this tree, and the only one that is a set of
scripts rather than a library. Run `fastcluster.py` against an input file; post-process
with the scripts in `analysis/`. Its structure makes the three binary-formation pathways
explicit, one initialization module each.

Hosted on GitLab, not GitHub.

## Links

| | |
|---|---|
| Repository | https://gitlab.com/micmap/fastcluster_open |
| PyPI | not on PyPI |
| Install | not a package; clone and run |
| Documentation | `input/` parameter files and `analysis/` scripts |
| Key paper | [1611.00332](https://arxiv.org/abs/1611.00332) |

## What it is for

| Task | Where to go |
|---|---|
| Run a simulation | `python fastcluster.py input/params.ini` |
| Primordial binaries | `initialize_origbin.py` |
| Dynamically formed binaries | `initialize_dynbin.py` |
| Hierarchical (nth generation) binaries | `initialize_nthgen.py`, `make_generation.py` |
| GW-driven orbital decay | `peters.py`, `peters_exchanges.py` |
| Cluster prescriptions | `jimenez.py` |
| Data structures | `classes.py` |
| Post-processing | `analysis/` |

## Minimal use

```bash
python fastcluster.py input/params.ini
```

## Conventions and traps

- **There is no importable API.** Anything you want to reuse has to be lifted out of a
  script, and the scripts share global state through `params.py` and `constants.py`.
- `peters.py` implements Peters (1964) orbital decay; `peters_exchanges.py` adds exchange
  interactions. They are separate physics, and which one a run used is a property of the
  run, not of the code.
- The three initialization pathways can be enabled independently. A merger rate is only
  interpretable alongside which pathways were on.
- Only dependencies are numpy and scipy, which makes this the easiest of the three
  cluster codes to run and the least featured.

## Structure

`CODEMAP.md` in this directory maps the driver, the three initialization pathways, and
the orbital evolution modules.

## Falling back to exploration

Mapped against an **unversioned** checkout (repository state of 2024-12-16). This is a
script repository with no version and no packaging; assume drift.

Read `params.py` and the files in `input/` first: for a script-based code the parameter
file is the interface, and it changes more often than the module names.

Then go to [`../EXPLORATION.md`](../EXPLORATION.md). This map lists what was found; it
never proves what is absent.
