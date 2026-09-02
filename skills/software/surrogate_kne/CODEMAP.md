# surrogate_kne: module guide

**Provenance.** Read at commit `9935024`, 2023-06-01, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.** There is no package, no installer and no
tests; the notebooks are the specification.

## Layout

| Path | Role |
|---|---|
| `python/model.py` | `model_base`, the shared interface |
| `python/kn_interp.py` | `kn_interp`, interpolation at fixed angle |
| `python/kn_interp_angle.py` | `kn_interp_angle`, **adds the angle dimension** |
| `python/run.py` | A short driver |
| `save_sklearn_gp.py` | Export, load and predict for scikit-learn Gaussian processes |
| `surrogate_data/` | The four fitted surrogate models |
| `off_sample_data/` | **Validation simulations held out of training** |
| `*.ipynb` | Six tutorials, the real documentation |
| `luminosity_cfht.dat`, `luminosity_f182m.dat` | Direct `SuperNu` output for one system |

`python/kn_interp_angle.py` is `168` lines, `kn_interp.py` is `86`, `model.py` is `62`.
**The whole interpolation layer is under three hundred lines**, because the fitting was done
offline and the repository ships the fitted models.

## `save_sklearn_gp.py`

| Function | Role |
|---|---|
| `gp2json(gp)` | Serialise a fitted Gaussian process to JSON |
| `export_gp_compact(fname_base, gp)` | Write `model.json`, `model_X.dat`, `model_y.dat`, `model_alpha.dat` |
| `load_gp(fname_base)` | Reconstruct without unpickling |
| `predict(model, inputs, output='')` | Evaluate |
| `lums_to_mags(data, err)` | **Luminosity to magnitude, errors included** |

**Avoiding pickle is the point of this file.** A pickled scikit-learn estimator is tied to
the version that wrote it; the four `.dat` files plus `model.json` are not.

## `surrogate_data/`

```
<model>/theta{00,30,45,60,75,90}deg/t_<T>_days/{model.json,model_X.dat,model_y.dat,model_alpha.dat}
```

Four models:

| Directory | Morphology | Composition |
|---|---|---|
| `2021_Wollaeger_TorusPeanutWind1` | Torus + peanut wind | Wind 1 |
| `2021_Wollaeger_TorusPeanutWind2` | Torus + peanut wind | Wind 2 |
| `2021_Wollaeger_TorusSphericalWind1` | Torus + spherical wind | Wind 1 |
| `2021_Wollaeger_TorusSphericalWind2` | Torus + spherical wind | Wind 2 |

`6` angles times `264` times per model, so **`1584` Gaussian processes per model and `6336`
in total**.

Inspected at `TorusPeanutWind1 / theta00deg / t_0.125_days`:

| Quantity | Value |
|---|---|
| `model_X` shape | `(4050, 5)` |
| Columns | `m_d, v_d, m_w, v_w, wavelength` |
| Distinct ejecta points | `450` |
| Distinct wavelengths | `9`, from `476` nm upward |
| `m_d`, `m_w` range | `[0.001, 0.1]` |
| `v_d`, `v_w` range | `[0.05, 0.3]` |
| Distinct `m_d` values | `229`, so **space filling, not gridded** |

## Naming convention in the data files

```
Run_TP_dyn_all_lanth_wind1_all_md0.014248_vd0.183263_mw0.085009_vw0.052937_lums_<date>_<filter>.dat
```

`TP` for Torus-Peanut, `dyn_all_lanth` for lanthanide-rich dynamical ejecta, `wind1_all`
for the wind composition, then the four parameters, then `lums` or `mags`. **The
composition is in the filename, which is the only place some of it is recorded.**

## Reading order

1. `model_prediction_tutorial.ipynb`
2. `save_sklearn_gp.py`, `load_gp` and `predict`
3. `python/kn_interp.py`, then `kn_interp_angle.py`
4. `compare_training_data_tutorial.ipynb` against `off_sample_data/`
