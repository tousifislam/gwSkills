---
name: surfinBH
description: >
  Surrogate fits for the remnant mass, spin and kick of a binary black hole merger,
  evaluated in microseconds from the progenitor parameters. Load this before predicting a
  remnant, computing a recoil, or checking a numerical-relativity remnant against a fit.
  Covers the deprecated model still shipped under its old name, the first-use Zenodo
  download, and the reference-frequency spin convention that decides whether the answer
  means anything for a precessing binary.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants]
package: surfinBH
mapped_against: "surfinBH at commit 68d6fe6, 2025-07-21, read 2026-09-02"
repository: https://github.com/vijayvarma392/surfinBH
repository_access: public
pypi: https://pypi.org/project/surfinBH/
documentation: repository README and https://vijayvarma392.github.io/surfinBH/
related: [gw_remnant, BHPTNR_Remnant, gwsurrogate, gwGenealogy, precession, lalsuite]
knowledge:
  - knowledge/04_black_holes/final_mass_and_spin.md
  - knowledge/03_waveform_modelling/remnant_surrogates.md
  - knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
---

# surfinBH

Varma and collaborators' `surfinBH` evaluates **surrogate fits for the remnant** of a
binary black hole merger: final mass, final spin vector, and kick velocity vector, from
the progenitor masses and spins. It is the reference implementation of the remnant models
described in `skills/knowledge/03_waveform_modelling/remnant_surrogates.md`.

**The kick is the reason to be careful with it.**
`skills/knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md` establishes
that a model without equatorially asymmetric modes predicts exactly zero out-of-plane
recoil, and `skills/ideas/astrophysics/hierarchical_black_hole_growth.md` derives that a
globular cluster retains a remnant only above mass ratio `0.84`. **A kick from this package
is the input to both.**

## Links

| | |
|---|---|
| Repository | https://github.com/vijayvarma392/surfinBH |
| PyPI | https://pypi.org/project/surfinBH/ |
| Documentation | https://vijayvarma392.github.io/surfinBH/ |

## Entry point

```python
import surfinBH

fit = surfinBH.LoadFits("NRSur7dq4Remnant")
mf, chif, vf, mf_err, chif_err, vf_err = fit.all(q, chiA, chiB)
```

**Every evaluation returns an error estimate alongside the value.** Ignoring the second
half of the return is the most common misuse: the fits carry a stated uncertainty and it
varies strongly across the parameter space.

## The models

| Name | Covers |
|---|---|
| `NRSur3dq8Remnant` | Non-precessing, aligned spin, to mass ratio `8` |
| `NRSur7dq4Remnant` | **Generic precessing**, to mass ratio `4` |
| `NRSur7dq4EmriRemnant` | Extended toward extreme mass ratio |
| `NRSur3dq8_RD` | Ringdown-derived variant |
| `NRSur3dq8BMS` | BMS-frame variant |
| `surfinBH7dq2` | **Deprecated. Use `NRSur7dq4Remnant`.** |

## Conventions and traps

**`surfinBH7dq2` is deprecated and still ships.** The package's own description says so,
and nothing stops you loading it. **A result quoting `surfinBH7dq2` is using a superseded
model**, and the name is easy to reach for because it matches the package name.

**Two naming schemes coexist.** `LoadFits` accepts both `surfinBH7dq2` and
`NRSur7dq4Remnant` style names and strips the `surfinBH` prefix internally. The paper name
and the code name for the same model differ, which makes a literature comparison harder
than it looks.

**First use downloads from Zenodo.** `LoadFits` calls `DownloadData` if the `.h5` is not
already in `surfinBH.DataPath()`. **A first call in a fresh or offline environment blocks
on the network**, and in a sandboxed environment it fails. Call `DownloadData` once
beforehand.

**Spins must be given at the right reference point, and for a precessing binary that is
the whole problem.** The package ships `_lal_spin_evolution.py` with `evolve_pn_spins`
precisely because the fit is defined at a specific reference frequency and orbital phase.
**Passing spins defined at a different frequency silently evaluates the fit for a different
binary**, and the error grows with how much the spins have precessed, so it is smallest
where it is easiest to miss. This is the same trap the
[`../jax-nrsur7dq4-nn/SKILL.md`](../jax-nrsur7dq4-nn/SKILL.md) map records for the waveform
surrogate of the same family.

**The parameter box is `q <= 4` for the precessing model and `q <= 8` for the aligned one**,
with spin magnitudes bounded. Outside it the fit extrapolates smoothly and wrongly, which
is the trap in
`skills/pitfalls/surrogate_modeling/mean_error_hides_worst_case.md`.

**The kick is a vector and its sign convention is a frame convention.** Check the frame
before combining a kick from here with an escape velocity or with a numerical-relativity
recoil.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `surfinBH.py` holds the `SurFinBH` base
class, `_loadFits.py` the model registry and the download, `_fit_evaluators/` one file per
model, and `_utils.py` the quaternion machinery for moving vectors between frames.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `68d6fe6`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`surfinBH/_loadFits.py` for the model registry, which is the authoritative list of what
exists and what is deprecated, then `surfinBH/surfinBH.py` for the evaluation interface.

A good probe: evaluate `NRSur7dq4Remnant` at equal mass with zero spins. **The kick must
come out zero**, by the symmetry argument in layer 03, and the final spin near `0.69`,
which `skills/knowledge/04_black_holes/final_mass_and_spin.md` anchors.
