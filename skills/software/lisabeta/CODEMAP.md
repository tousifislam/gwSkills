# lisabeta: module guide

**Provenance.** Read at commit `a2d355a`, 2026-03-13, on 2026-09-02. A mixed C, Cython and
Python package built with CMake through `scikit-build-core`. **If the code in front of you
disagrees with this map, the code wins.**

## Top level

| Path | Role |
|---|---|
| `src/lisabeta/` | The package |
| `src/mcmc/` | Standalone analysis scripts, outside the package namespace |
| `examples/` | **The documentation**: eleven notebooks and run directories |
| `lalsuite_patches/` | The SEOB ROM interface patch, against a pinned LALSuite commit |
| `check/` | Checks |
| `cmake/`, `CMakeLists.txt` | Build |
| `lisabeta-py310.yml` | A conda environment |
| `uv.lock`, `pyproject.toml` | Dependency pinning |
| `NOTES`, `TODO` | Developer notes |

## `src/lisabeta/lisa/`, the LISA-specific core

| File | Role |
|---|---|
| `LISAresponse.c`, `.h` | **Frequency-domain instrument response** |
| `LISAgeometry.c`, `.h` | Constellation orbits and arm geometry |
| `LISAnoise.c`, `.h` | Instrumental noise model |
| `pyresponse.pyx`, `.pxd` | Cython bindings for the response |
| `pyLISAnoise.pyx`, `.pxd` | Cython bindings for the noise |
| `lisa.py`, `lisatools.py` | Python layer |
| `lisa_datalikelihood.py` | Data likelihood |
| `lisa_fisher.py` | **Fisher matrix** |
| `lisa_Fstat.py` | **F-statistic**, extrinsic parameters maximised analytically |
| `snrtools.py` | Signal-to-noise ratio utilities |
| `ldcnoise.py`, `ldctools.py` | LISA Data Challenge conventions |

## `src/lisabeta/likelihood/`

| File | Role |
|---|---|
| `data_likelihood.c`, `.h` | The likelihood, in C |
| `gridplan.c`, `.h` | **Adaptive time-frequency multi-resolution grid** |
| `gridplan_test.c` | Its test |
| `likelihood.pyx`, `pygridplan.pyx` | Cython bindings |

`gridplan.h` parameters: `base_f0`, `base_df`, `base_size`, `maxdepth`, with
`GP_NPLAN_MAX = 20`. The coarsest level has step `base_df * 2^(radix * maxdepth)`.
**This is the multibanding of
`skills/knowledge/03_waveform_modelling/multibanding_and_the_phase_curvature.md`**, and it
is unrelated to the `multiband/` directory.

## `src/lisabeta/waveforms/`

| Directory | Sources | Contents |
|---|---|---|
| `bbh/` | Black hole binaries, massive and stellar mass | `pyIMRPhenomD/HM/X/XHM.pyx`, `pyEOBNRv2HMROM.pyx`, `tf2.py`, `TF2Ecc.py`, `lalsim_wrap.py`, `bbh.py` |
| `gb/` | Galactic binaries | `LISAGBsignal.c`, `pygbsignal.pyx`, `gb.py` |
| `emri/` | none | **`__init__.py` only: a placeholder** |

**`pyEOBNRv2HMROM.pyx` is the reason the patched LALSuite exists.** The SEOB ROM
interface patch in `lalsuite_patches/` is what these bindings compile against.

## `src/lisabeta/inference/`

| Module | Sampler and target |
|---|---|
| `inference.py` | Shared machinery |
| `ptemcee_smbh.py` | Parallel-tempered `emcee`, massive black hole binaries |
| `ptemcee_sobh.py` | Stellar-origin black holes |
| `ptemcee_sobh_agn.py` | Stellar-origin black holes in an AGN environment |
| `multiemcee.py`, `multiemcee_smbh.py` | Multiple-chain `emcee` |
| `pymultinest_smbh.py`, `pymultinest_sobh.py` | Nested sampling |
| `pymultinest_multiband.py` | **Joint LISA and ground-based** |
| `pymultinest_lvk.py` | Ground-based only |
| `mbhb_ldc_gibbs.py` | **Gibbs sampling**, toward a global fit |
| `mbhb_ldc_segment.py` | Segment-wise analysis |

**There is no generic sampler entry point.** The module encodes the source class, its
priors and its parameterisation.

## Other package directories

| Path | Role |
|---|---|
| `lvk/` | `LVKresponse.c`, `LVKgeometry.h`, `pyLVKresponse.pyx`, `lvk.py` |
| `multiband/multiband.py` | **LISA and LVK observing one source**, TDI and strain |
| `ldc1/pyFDresponse.py` | LISA Data Challenge 1 response |
| `noisedata/` | Design PSDs, `aLIGO_DESIGN`, `AdV_DESIGN`, with and without lines |
| `tools/` | `pytools`, `pyspline`, `pyoverlap` and friends |
| `struct/` | Data structures |
| `utils/` | `cosmology.py`, `qnm.py`, `plotutils.py`, `corner_covar.py`, `lisabeta_make_skymap.py` |
| `core.py` | |

## `src/mcmc/`, outside the package

| Script | Role |
|---|---|
| `MBHBmcmc.py`, `MBHBmcmc_json.py` | Massive black hole binary runs |
| `SOBHmcmc.py` | Stellar-origin black hole runs |
| `justFisher.py` | Fisher only |
| `LISAframe.py`, `LISAsymmetries.py` | Frame conventions and parameter degeneracies |
| `getLDCdata.py` | Fetch LDC data |
| `residual.py` | |

**`LISAsymmetries.py` is worth reading before interpreting a posterior**: LISA parameter
spaces carry discrete degeneracies, and a multimodal posterior is often symmetry rather
than uncertainty.

## `examples/`

| Notebook | Shows |
|---|---|
| `example_mbhb.ipynb` | Massive black hole binary end to end |
| `example_mbhb_fisher_loc.ipynb` | Fisher localisation |
| `example_sbhb.ipynb` | Stellar-mass binary |
| `example_tdi.ipynb` | **TDI observables** |
| `example_h22td.ipynb` | Time-domain `(2,2)` mode |
| `example_parammap.ipynb` | Parameter mappings and conventions |
| `example_post.ipynb` | Posterior postprocessing |
| `gb_pe_demo.ipynb` | Galactic binary parameter estimation |
| `ldc1/`, `ptemcee_smbh/`, `multiemcee_smbh/`, `old/` | Run directories |

## Reading order

1. `examples/example_tdi.ipynb`
2. `examples/example_mbhb.ipynb`
3. `lisa/LISAresponse.h`, then `pyresponse.pyx`
4. `likelihood/gridplan.h`
5. `inference/ptemcee_smbh.py`
