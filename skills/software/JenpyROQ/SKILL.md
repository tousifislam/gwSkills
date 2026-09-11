---
name: JenpyROQ
description: >
  Carullo, Bernuzzi, Breschi and Tissino's modularised PyROQ: builds linear and quadratic
  reduced-order-quadrature bases from a config file, for many waveform approximants
  including machine-learning ones. Load this when you need to construct an ROQ for a
  specific parameter box rather than reuse a released one, and for its staged training-set
  enrichment, which is the part that decides whether the basis covers your box.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [parameter_estimation, waveform_modelling]
package: JenpyROQ
mapped_against: "JenpyROQ at commit 77ecb8d, 2026-05-09, read 2026-09-02"
repository: https://github.com/GCArullo/JenpyROQ
repository_access: public
pypi: none
documentation: https://gcarullo.github.io/JenpyROQ/
related: [EigROQ, rompy, bilby, pycbc, lalsuite, teobresums, bayRing]
knowledge:
  - knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md
  - knowledge/03_waveform_modelling/reduced_basis_and_the_greedy_algorithm.md
  - knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md
  - knowledge/07_detection_and_inference/mismatch_in_practice.md
---

# JenpyROQ

`JenpyROQ` constructs **reduced-order quadratures**. It is an extended and modularised
version of `PyROQ`, forked in March 2022 and developed at the
Theoretisch-Physikalisches Institut in Jena, hence the name.

The accompanying paper is Tissino, Carullo, Breschi, Gamba, Schmidt and Bernuzzi,
*Phys. Rev. D* **107**, 084037 (2023): combining effective-one-body accuracy with
reduced-order-quadrature speed for binary neutron star parameter estimation.

`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`
derives the ROQ speedup as `L / n` and records the reported binary neutron star gains,
`~30x` at `f_low = 40 Hz` rising to `~150x` at `10 Hz`. **This is the code that builds the
basis that delivers them.**

## Links

| | |
|---|---|
| Repository | https://github.com/GCArullo/JenpyROQ |
| PyPI | not on PyPI |
| Documentation | https://gcarullo.github.io/JenpyROQ/ |

## Entry point

```bash
python -m JenpyROQ --config-file config_files/config_....ini
```

**The config file is the interface.** There is no useful Python-level API for a normal run;
`JenpyROQ/jenpyroq.py` holds the `JenpyROQ` class and `__main__.py` drives it.

## Conventions and traps

**Two bases, always.** `basis-lin` and `basis-qua` are separate switches with separate
tolerances, typically `tolerance-lin = 1e-4` and `tolerance-qua = 1e-6`. The linear basis
serves `(d|h)` and the quadratic serves `(h|h)`. **The quadratic tolerance is tighter by
two orders of magnitude and that is not an accident**: the quadratic term is a product of
waveforms, so representation error enters it twice.

**The pre-basis stage is not the basis stage.** `n-pre-basis-search-iter`,
`n-pre-basis-lin` and `tolerance-pre-basis-lin` build a cheap starting basis; the real
construction follows. Reading `tolerance-pre-basis-lin = 1e-5` as the accuracy of the
result is a misreading, and note it is *looser* than the final `tolerance-lin` in the
shipped configuration.

**Training-set enrichment is staged, and the schedule is the scientific choice.** The
released binary neutron star configuration runs `n-training-set-cycles = 3` with
`training-set-sizes = 10000,100000,100000` and `training-set-rel-tol = 0.1,1.0,1.0`.
**A basis that passes on a small training set has not been shown to cover the box**; that
is what the later cycles at ten times the size are for. See
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
for why coverage in several dimensions is the hard part.

**`training-set-n-outliers` is set to zero in the release config.** It is the number of
training points allowed to exceed the tolerance. Nonzero values buy a smaller basis at
the price of a known, unbounded tail, and the tail is where the model will be used: see
`skills/pitfalls/surrogate_modeling/mean_error_hides_worst_case.md`.

**The parameter box is the model.** `[Training_range]` in the config fixes `mc`, `q`,
`s1z`, `s2z`, `lambda1`, `lambda2`, `iota` and `phiref`. The release config pins
`mc-min = 1.1968` to `mc-max = 1.1988`, **a chirp-mass window two parts in a thousand
wide**, because that is what a detected binary neutron star's chirp mass is already known
to. Outside the box the ROQ is not approximate, it is undefined.

**Tidal parameters run to `lambda = 5000`.** See
`skills/knowledge/03_waveform_modelling/tidal_phase_and_the_love_number.md` for why the
tidal term is measurable despite entering at 5PN.

**Gram-Schmidt here is plain, not iterated.** `linear_algebra.py` is `32` lines and
`gram_schmidt` reorthogonalises once. [`../rompy/SKILL.md`](../rompy/SKILL.md) uses
*iterated* modified Gram-Schmidt for the same step. **For a converging basis the two are
not equivalent in floating point.** If a basis stops behaving orthonormally at large `n`,
this is the first place to look.

**The EIM node choice is the standard greedy.** As with every code in this tree except
[`../EigROQ/SKILL.md`](../EigROQ/SKILL.md), that means the conditioning gap recorded in
`skills/pitfalls/surrogate_modeling/eim_nodes_are_not_optimal_nodes.md` is present.

**`n-tests-post = 500000` is the validation, and it is the load-bearing step.**
`post_processing.py` plots the representation error, the maximum empirical interpolation
error and the number of outliers. **Look at the outlier plot, not the mean.**

**Approximant coverage extends past LAL.** The release config uses `mlgw-bns`, a machine
learning surrogate, and `waveform_wrappers.py` also carries TEOBResumS-style options; see
[`../teobresums/SKILL.md`](../teobresums/SKILL.md).

**`config_files/` carries an absolute path from the author's machine** in the `output`
field. Change it before running.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `77ecb8d`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`config_files/config_MLGW-BNS_LVK_GW170817_release.ini` first, since the config is the
interface, then `initialise.py:read_config`, then `jenpyroq.py`.

A good probe: run with `n-tests-post` large and **plot the empirical interpolation error
against the number of test points**, not against basis size. The maximum over tests should
keep creeping up as tests are added. If it plateaus early, the test draw is not sampling
the corners of the box.
