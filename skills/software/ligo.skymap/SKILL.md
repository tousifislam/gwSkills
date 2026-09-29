---
name: ligo.skymap
description: >
  Singer's BAYESTAR rapid localization and the sky-map format the whole alert system speaks:
  three-dimensional probability on the sky with distance, crossmatch against galaxy catalogues,
  and the plotting everyone's figures come from. Load this before reading or quoting a sky
  area, because a sky map is a three-dimensional posterior and a single number thrown away.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [multimessenger]
package: ligo.skymap
mapped_against: "ligo.skymap at commit 2fff02d, 2026-08-27, read 2026-09-02"
repository: https://git.ligo.org/lscsoft/ligo.skymap
repository_access: public
pypi: https://pypi.org/project/ligo.skymap/
documentation: https://lscsoft.docs.ligo.org/ligo.skymap
related: [gwcelery, ligo-gracedb, bilby, pycbc, gstlal, gwpy, RIFT]
knowledge:
  - knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md
  - knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md
  - knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md
  - knowledge/07_detection_and_inference/bayesian_parameter_estimation_and_the_fisher_matrix.md
---

# ligo.skymap

Tools for reading, writing, manipulating and making LIGO/Virgo/KAGRA sky maps, and the home
of BAYESTAR, the rapid localization algorithm that runs within seconds of a candidate.

`skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`
and `the_distance_inclination_degeneracy_and_alert_vetting.md` describe the object this code
produces.

## Links

| | |
|---|---|
| Repository | https://git.ligo.org/lscsoft/ligo.skymap |
| PyPI | https://pypi.org/project/ligo.skymap/ |
| Documentation | https://lscsoft.docs.ligo.org/ligo.skymap |

A GitHub mirror exists at `github.com/lpsinger/ligo.skymap`; the GitLab is the source of
truth and PyPI's metadata says so.

## A sky map is three-dimensional, and the headline number is not

A LVK sky map is a HEALPix map carrying, per pixel, the probability density and a distance
posterior: `DISTMU`, `DISTSIGMA`, `DISTNORM`. The "90% sky area" quoted in a circular is a
two-dimensional marginal of a three-dimensional object.

`skills/knowledge/11_multimessenger/counterpart_searches_and_the_galaxy_count.md` derives why
sky areas cannot be compared between events without their distances: the searchable volume,
and therefore the galaxy count, depends on both. `postprocess/crossmatch.py` uses the third
dimension.

`ligo_skymap_crossmatch` against a galaxy catalogue is the operation an observer wants; it
differs from intersecting sky areas.

## BAYESTAR: what it is and what it is not

`bayestar/` plus `tool/bayestar_localize_coincs.py` implement rapid localization from the
matched-filter pipeline's output alone: the times, phases and amplitudes at which each
detector's template matched. It does not touch the strain data.

It therefore takes seconds while full parameter estimation takes hours. BAYESTAR
marginalizes over the intrinsic parameters rather than measuring them, so it gives a
localization and no masses. A BAYESTAR sky map and a full-PE sky map can differ; in the alert
sequence the second supersedes the first.

`bayestar_mcmc.py` is the slow reference implementation, for validating the fast one.

## Conventions and traps

**Formats.** Flat, fixed-resolution HEALPix, and multi-order coverage (MOC), which is
adaptive. They are not interchangeable; `ligo_skymap_flatten` and `ligo_skymap_unflatten`
convert. MOC is the modern default, and flat maps become very large at the resolution a
well-localized event requires.

**Maps from samples.** `ligo_skymap_from_samples` builds a map from posterior samples, which
is how a full-PE sky map is made. It inherits every choice in the sampling, including the
waveform; it is a later object than BAYESTAR's, not a more truthful one.

**Combining.** `ligo_skymap_combine` merges maps, for example a gravitational-wave map with an
external trigger's. Combining is not intersecting.

**Distance.** Distance is a conditional posterior per pixel. `postprocess/cosmology.py`
handles the volume element. Reading the map's distance as the event distance ignores that the
distance posterior varies across the sky, because of the distance-inclination degeneracy that
`the_distance_inclination_degeneracy_and_alert_vetting.md` derives.

**Plotting.** `plot/` supplies the all-sky projections used in most published figures, and
`ligo_skymap_plot_volume` shows the three-dimensional structure that the sky-area number
hides. `ligo_skymap_plot_airmass` and `plot_observability` answer the observer's question,
"can I point at it tonight".

**Campaign statistics.** `ligo_skymap_stats` and `ligo_skymap_plot_stats` validate a whole
campaign (searched area and probability-probability plots across many simulated events), not
one event.

**Simulated campaigns.** `bayestar_realize_coincs` and `bayestar_inject` generate them; this
is how localization forecasts for future networks are made.

**C code.** `cextern/` and `src/` are C. The compiled likelihood integration makes
seconds-scale localization possible.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

This map describes commit `2fff02d`. Follow the protocol in
[`../EXPLORATION.md`](../EXPLORATION.md): read `postprocess/crossmatch.py` first, where the
third dimension of a sky map is used, then `bayestar/filter.py`.

A good probe: take one event's map and compute the searched volume against the searched area
for a fixed probability. Two events with the same sky area can differ by an order of
magnitude in volume, and the galaxy-count file shows that volume, not area, sets how many
targets an observer must visit.
