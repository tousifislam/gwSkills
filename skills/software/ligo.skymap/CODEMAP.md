# ligo.skymap: module guide

**Provenance.** Read at commit `2fff02d`, 2026-08-27, on 2026-09-02. Python over compiled C.
**If the code in front of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `ligo/skymap/bayestar/` | **The rapid localization algorithm** |
| `ligo/skymap/postprocess/` | Crossmatch, contours, cosmology, ellipses |
| `ligo/skymap/io/` | Sky map and event reading and writing |
| `ligo/skymap/plot/` | All-sky projections, volume rendering, observability |
| `ligo/skymap/coordinates/` | Frames and transformations |
| `ligo/skymap/tool/` | **The command-line programs** |
| `ligo/skymap/util/`, `extern/` | |
| `src/`, `cextern/` | **C: the likelihood integration** |

## `bayestar/`

| File | Role |
|---|---|
| `filter.py` | Matched-filter quantities the algorithm consumes |
| `interpolation.py` | Interpolation of the likelihood |
| `ez_emcee.py` | A small sampler, for the MCMC reference path |

## `postprocess/`

| File | Role |
|---|---|
| `crossmatch.py` | **Sky map against a galaxy catalogue or a point, in 3D** |
| `contour.py` | Credible-region contours |
| `cosmology.py` | Volume element and distance handling |
| `ellipse.py` | Ellipse approximations to a region |
| `util.py` | |

## `tool/`, the command-line surface

### Localization

| Program | Role |
|---|---|
| `bayestar_localize_coincs` | **Localize from pipeline coincidences** |
| `bayestar_localize_lvalert` | Localize in response to an alert |
| `bayestar_mcmc` | **Slow reference implementation** |

### Simulation and forecasting

| Program | Role |
|---|---|
| `bayestar_inject` | Inject a simulated population |
| `bayestar_realize_coincs` | Realize pipeline coincidences from injections |
| `bayestar_sample_model_psd` | Model PSDs |

### Sky map manipulation

| Program | Role |
|---|---|
| `ligo_skymap_from_samples` | **Build a map from posterior samples** |
| `ligo_skymap_combine` | Merge maps |
| `ligo_skymap_flatten`, `ligo_skymap_unflatten` | **Flat HEALPix against multi-order coverage** |
| `ligo_skymap_contour`, `ligo_skymap_contour_moc` | Contours, in both formats |

### Plotting and statistics

| Program | Role |
|---|---|
| `ligo_skymap_plot` | The standard all-sky figure |
| `ligo_skymap_plot_volume` | **The three-dimensional view** |
| `ligo_skymap_plot_airmass`, `ligo_skymap_plot_observability` | Observer-facing |
| `ligo_skymap_plot_coherence` | Inter-detector coherence |
| `ligo_skymap_stats`, `ligo_skymap_plot_stats` | **Campaign-level validation, not per event** |
| `ligo_skymap_plot_pp_samples` | Probability-probability plots |
| `ligo_skymap_constellations` | Which constellation, for public communication |

## Reading order

1. `postprocess/crossmatch.py`
2. `bayestar/filter.py`
3. `tool/bayestar_localize_coincs.py`
4. `tool/ligo_skymap_from_samples.py`, for the other route to a map
5. `plot/`, when a figure is needed
