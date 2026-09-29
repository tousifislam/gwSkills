---
name: POSYDON
description: >
  Fragos and Kalogera's population synthesis built on precomputed MESA grids with machine
  learning interpolation, replacing the fitting formulae at the heart of BSE-derived codes.
  Load this when the question turns on mass-transfer stability, core sizes or tides, which
  is where fitting formulae are weakest. Its physics ships as downloadable Zenodo grids, so
  changing an accretion assumption means changing dataset, not a flag.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations, machine_learning]
package: POSYDON
mapped_against: "POSYDON at commit 0ec3897, 2026-08-24, read 2026-09-02"
repository: https://github.com/POSYDON-code/POSYDON
repository_access: public
pypi: https://pypi.org/project/posydon/
documentation: https://posydon.org/POSYDON/latest/index.html
related: [COMPAS, COSMIC, mobse, CMC, gaiamock, gwpopulation, Rapster]
knowledge:
  - knowledge/08_black_hole_astrophysics/roche_lobes_and_mass_transfer.md
  - knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/08_black_hole_astrophysics/merger_rate_densities.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
  - knowledge/12_machine_learning/end_to_end_population_inference.md
---

# POSYDON

`POSYDON` is a single- and binary-star population synthesis framework that evolves
binaries using precomputed grids of detailed MESA models rather than analytic fitting
formulae, with machine learning used to classify and interpolate within those grids. Led
by Tassos Fragos and Vicky Kalogera.

Anchoring papers: Fragos *et al.* (2023), *ApJS* **264**, 45, arXiv:2202.05892; and
Andrews *et al.* (2024), arXiv:2411.02376.

## Grids in place of BSE fitting formulae

The other population synthesis maps, [`../COMPAS/SKILL.md`](../COMPAS/SKILL.md),
[`../COSMIC/SKILL.md`](../COSMIC/SKILL.md) and [`../mobse/SKILL.md`](../mobse/SKILL.md),
descend from BSE, whose stellar evolution is fitting formulae to a grid of models computed
in the 1990s. POSYDON replaces that layer.

It changes answers where fitting formulae are worst: mass-transfer rates and the stability
assessment, internal angular momentum transport and tides, core sizes, and orbital periods.
`skills/knowledge/08_black_hole_astrophysics/roche_lobes_and_mass_transfer.md` bears on
this most directly, since whether mass transfer is stable decides whether a system enters
a common envelope at all, and
`skills/knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md`
records that the common envelope carries two poorly constrained parameters. Getting more
binaries to the right side of the stability boundary reduces how often those two
parameters are reached for.

It does not eliminate them: common envelope evolution is one of the phases POSYDON treats
outside the precomputed grids, in `binary_evol/CE/step_CEE.py`.

## Links

| | |
|---|---|
| Repository | https://github.com/POSYDON-code/POSYDON |
| PyPI | https://pypi.org/project/posydon/ |
| Documentation | https://posydon.org/POSYDON/latest/index.html |

**Do not `pip install posydon`.** PyPI carries `0.0.1b0`, uploaded 2020-10-07, a beta six
years older than this commit and predating the released grids. Install from source,
following `install.sh` and the hosted documentation.

## The data is the physics, and it is not in the repository

```bash
get-posydon-data DR1          # or DR1.1, or the default DR2
get-posydon-data -l           # list available datasets
```

Grids come from Zenodo, MD5-checksummed, through `posydon/utils/data_download.py` and
`posydon/utils/datasets.py`. `COMPLETE_SETS` names the combinations that can run,
`ZENODO_COLLECTION` the individual pieces.

**`DR1-super_Eddington` is a dataset, not a flag.** It is an alternative
re-postprocessing of the same grids under a different accretion assumption, replacing the
`CO-HMS_RLO` and `CO-HeMS` grids in `DR1_for_v2.0.0-pre1`. Changing that physics means
downloading different data and reinstalling it, so the assumption is easy to leave at
whatever was downloaded first and hard to see in a script.

**A dataset is tied to a code version.** The set is named `DR1_for_v2.0.0-pre1`. Grid and
code move together, and a mismatch is not guaranteed to fail loudly.

## Conventions and traps

**The evolution is a flow chart over discrete steps.** `binary_evol/flow_chart.py`
dispatches a binary to a step based on its state; each step returns control to the chart.

| Step | Module | Handles |
|---|---|---|
| MESA | `MESA/step_mesa.py` | Interpolation within a precomputed grid |
| Detached | `DT/step_detached.py` | Detached evolution, with tides, winds, magnetic braking |
| Isolated, single, disrupted, merged | `DT/step_*.py` | The other endpoints |
| Common envelope | `CE/step_CEE.py` | Not grid-based |
| Supernova | `SN/step_SN.py`, `profile_collapse.py` | Collapse, using the star's profile |
| Double compact object | `DT/double_CO.py` | Gravitational radiation to merger |
| End | `step_end.py` | |

**`SN/profile_collapse.py` differs from BSE-derived codes.** The remnant is computed by
collapsing the stellar profile from the MESA model rather than from a remnant-mass fitting
formula. `grids/SN_MODELS.py` holds the alternative prescriptions.

**Interpolation is machine learning with uncertainty estimates.**
`interpolation/IF_interpolation.py` is initial-final interpolation,
`profile_interpolation.py` interpolates whole profiles, `eep.py` handles equivalent
evolutionary points, `constraints.py` enforces physical constraints on the output.
`active_learning/` refines the grids where the interpolation is uncertain, so the grids
are irregular by design.

**Read `grids/termination_flags.py` before trusting a track.** A MESA model that
terminated for a numerical reason differs from one that reached a physical endpoint, and a
population depends on how the unfinished ones are handled.

**`scikit-learn` is pinned to exactly `1.2.2`, and `numpy` to `< 2.0.0`.** Trained
interpolators are version-sensitive to unpickle, so POSYDON needs its own environment.

**Version is derived from git tags by `setuptools-scm`.** A shallow clone reports
`unknown`. Install from a release or a full clone if the version matters.

**`popsyn/selection_effects.py` and `rate_calculation.py` connect to gravitational-wave
observation.**
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` derives
why a rate without a selection function is not a measurement, and
`skills/knowledge/08_black_hole_astrophysics/merger_rate_densities.md` covers merger rate
densities. The `star_formation_history.py` and `IMFs.py` choices sit upstream of every
rate, so a POSYDON merger rate density is conditional on a star formation history that is
a module argument.

**`Moes_distributions.py` and `independent_sample.py` give different populations from the
same IMF.** Sampling initial masses, periods and eccentricities independently is the
traditional shortcut; Moe and Di Stefano distributions are correlated.

**`popsyn/GRB.py` and `transient_select_funcs.py`** carry transient selection beyond
compact-object mergers.

**`utils/` includes `user_modules`**, so custom steps can be injected without forking.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `0ec3897`, and the hosted documentation is more current. Follow
the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`posydon/binary_evol/flow_chart.py` first, because the flow chart is the model, then
`popsyn/population_params_default.ini`, then `binary_evol/MESA/step_mesa.py`.

Probe: take one binary near the mass-transfer stability boundary and evolve it, then check
`grids/termination_flags.py` for how its underlying MESA track ended.
