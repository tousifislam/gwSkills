---
name: gaiamock
description: >
  El-Badry's forward model of Gaia epoch astrometry: simulates the scan law, fits the same
  5, 7, 9 and 12-parameter cascade Gaia itself runs, and so produces the astrometric orbit
  catalogue selection function. Load this before quoting a Gaia binary or dormant black
  hole occurrence rate, because the cascade, not the orbit, decides what is in the
  catalogue. Read the RUWE caveat: the default version under-predicts its own scatter.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [populations]
package: gaiamock
mapped_against: "gaiamock at commit dd30fdb, 2026-05-09, read 2026-09-02"
repository: https://github.com/kareemelbadry/gaiamock
repository_access: public
pypi: none
documentation: none
related: [COMPAS, COSMIC, POSYDON, mobse, gwpopulation, Rapster, McFACTS]
knowledge:
  - knowledge/08_black_hole_astrophysics/formation_channels.md
  - knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md
  - knowledge/07_detection_and_inference/hierarchical_population_inference.md
---

# gaiamock

`gaiamock` simulates Gaia astrometry at the epoch level. It takes a binary's orbital and
sky parameters, generates the along-scan measurements Gaia would have made given the real
scan law, and then runs the same cascade of astrometric solutions Gaia runs, from a
5-parameter single-star fit up through acceleration solutions to a 12-parameter Keplerian
orbit.

Its paper is El-Badry, Lam, Holl, Halbwachs, Rix *et al.* (2024), "A generative model for
Gaia astrometric orbit catalogs: selection functions for binary stars, giant planets, and
compact object companions", *Open Journal of Astrophysics*, arXiv:2411.00088.

The output is a selection function.
`skills/knowledge/07_detection_and_inference/hierarchical_population_inference.md` derives
why a population constraint is only as good as its selection function. Gaia's astrometric
orbit catalogue is a compact-object sample assembled by a pipeline with a complicated,
non-analytic acceptance boundary, and this code computes that boundary rather than
assuming it.

## Links

| | |
|---|---|
| Repository | https://github.com/kareemelbadry/gaiamock |
| PyPI | not on PyPI |
| Documentation | none; `demo.ipynb` and `orbit_fitting_tutorial.ipynb` are it |

## Installation is not `pip install`

Four steps, two of them easy to skip:

1. `numpy matplotlib healpy joblib`, plus `mwdust` for sources distributed through the
   Galaxy with extinction.
2. Download `healpix_scans.zip` separately, from a Caltech Box link in the README. `49152`
   FITS files, `984 MB` unzipped, into `gaiamock/healpix_scans/`. The repository does not
   contain the scan law, and nothing works without it.
3. Install GSL.
4. Compile `kepler_solve_astrometry.c` yourself into a shared library, linking GSL. The
   README gives two example commands and says the exact one depends on your system.

The Kepler solver is `2364` lines of C called through `ctypes` because the cascade refits
many orbits many times.

## The RUWE caveat

The default version does not reproduce the observed RUWE distribution for single stars or
for binaries with barely-detectable orbits; it predicts a distribution narrower than
observed. The README gives two reasons: the default bins the 8 to 9 individual CCD
measurements within a field-of-view transit, which suppresses shot-noise variance, and the
real DR3 data shows position-dependent systematic trends in median RUWE whose origin is not
well understood.

A modified version, `gaiamock_mod.py`, fixes this and is not in the repository. It must be
downloaded separately along with `individual_ccds.zip` and `healpix_16_med_ruwe.npz`. It
drops the binning and applies an empirical position-dependent rescaling of the epoch
uncertainties, at a few times the cost.

If a result depends on the RUWE distribution near the detection threshold, use the modified
version; the default raises no warning. For large photocentre orbits well above threshold
the default is fine.

## Conventions and traps

**The cascade.** `fit_full_astrometric_cascade` walks the same decision tree Gaia does:
check RUWE against `ruwe_min`, try 7-parameter acceleration, try 9-parameter, then the
12-parameter Keplerian, accepting the first that passes. A binary is in the orbit catalogue
only if the cascade lands on the orbital solution, and a system can be missed by being
*too* detectable at an earlier rung as easily as by being too faint.

**`ruwe_min` defaults differ between entry points.** `fit_full_astrometric_cascade` uses
`1.4`, the two prior-constrained variants use `1.25`. The threshold is the first gate in the
cascade, so the difference changes the selection.

**`P_min` also differs**, `10` days in the general cascade and `100` in the parallax-prior
version. Periods below the cut are not searched.

**Thiele-Innes and Campbell elements.** Two parametrisations of the same orbit, with a
fitter for each. The Thiele-Innes form is linear in four of the parameters, which is why
the periodogram multistart optimizer works in it. Posteriors that look well behaved in one
can be badly degenerate in the other, and Gaia publishes Thiele-Innes.

**`f`, the flux ratio.** `get_a0_mas` converts the true semi-major axis to the photocentre
semi-major axis using `f`. A luminous companion drags the photocentre toward the centre of
mass and shrinks the astrometric signal. The `a0` an astrometric solution measures is not
`a`, and inferring a companion mass requires `f`, so
`predict_astrometry_luminous_binary` and `predict_astrometry_binary_in_terms_of_a0` are
separate entry points.

**`al_bias_binary`.** The unresolved-binary bias: the shift in the along-scan measurement
when the two components are neither resolved nor perfectly blended.

**`data_release`.** Changes the time baseline through `rescale_times_astrometry`. A DR3
selection function is not a DR4 selection function, and the catalogue grows.

**`predict_reduced_chi2_unbinned_data` and `predict_F2_unbinned_data`.** They convert
between the binned statistic the code computes and the unbinned one Gaia reports, with
`Nbin=8` by default.

**`reject_10_percent=True`.** A default in the astrometry predictor. Gaia discards a
fraction of transits; the simulation mimics that unless the flag is turned off.

**`draw_from_exponential_disk`.** Defaults to `hz_pc=300, hR_pc=2500`, a Galactic model
that occurrence rates inherit.

## Relevance to gravitational-wave populations

`skills/knowledge/08_black_hole_astrophysics/formation_channels.md` records the isolated
against dynamical dichotomy and asks what observation discriminates. Gaia BH1, BH2 and BH3
are dormant black holes in au-scale orbits, a regime no gravitational-wave detector can
reach, and they constrain the same progenitor physics that
`skills/knowledge/08_black_hole_astrophysics/common_envelope_and_supernova_kicks.md`
records as carrying two poorly constrained parameters.

A companion paper by Nagarajan, El-Badry *et al.* (arXiv:2502.03527) applies this forward
model to black hole binary populations from isolated-binary and dynamical formation models,
and states that previous work used simplified detectability metrics that do not capture the
real selection function. The population codes
[`../COMPAS/SKILL.md`](../COMPAS/SKILL.md), [`../COSMIC/SKILL.md`](../COSMIC/SKILL.md),
[`../POSYDON/SKILL.md`](../POSYDON/SKILL.md) and [`../mobse/SKILL.md`](../mobse/SKILL.md)
predict populations; this code turns a predicted population into a predicted catalogue.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `gaiamock.py` is the whole package,
`kepler_solve_astrometry.c` is the inner loop.

## Falling back to exploration

This map describes commit `dd30fdb`, and the README says the code is regularly updated with
functionality beyond the demo; where the code disagrees, the code wins. Follow the protocol
in [`../EXPLORATION.md`](../EXPLORATION.md): run `demo.ipynb` first, then read
`fit_full_astrometric_cascade`, since the cascade is the selection function.

Probe: run one binary through the cascade at a grid of distances, recording which rung it
lands on. The result is not simply monotonic: a system drops out of the orbit catalogue
either by falling below RUWE or by being absorbed into an acceleration solution, which is
why a simplified detectability cut gives the wrong answer.
