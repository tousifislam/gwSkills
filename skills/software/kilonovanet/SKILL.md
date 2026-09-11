---
name: kilonovanet
description: >
  Lukosiute's conditional variational autoencoder surrogates for kilonova spectra, trained
  directly on Bulla and Kasen radiative transfer grids and producing continuous spectra
  rather than fixed bands. Load this when you need spectra from more than one simulation
  lineage under one interface, and read the caveat that a monolithic network gives no
  uncertainty and no decomposition into representation plus fit.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [multimessenger, machine_learning]
package: kilonovanet
mapped_against: "kilonovanet at commit c1632fc, 2021-12-11, read 2026-09-02"
repository: https://github.com/klukosiute/kilonovanet
repository_access: public
pypi: https://pypi.org/project/kilonovanet/
documentation: none
related: [surrogate_kne, gwsurrogate, bilby, gwpy]
knowledge:
  - knowledge/11_multimessenger/kilonova_surrogates_and_the_ejecta_tension.md
  - knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md
  - knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md
---

# kilonovanet

`KilonovaNet` builds surrogates of kilonova spectra with **conditional variational
autoencoders**, trained on spectra directly. Lukosiute, Raaijmakers, Doctor, Soares-Santos
and Nord (2022), *MNRAS* **516**, 1137, arXiv:2204.00285.

**Its distinguishing feature is that it produces continuous spectra**, so photometry in an
arbitrary filter follows by integrating against a transmission curve rather than by
interpolating between precomputed bands.

## Links

| | |
|---|---|
| Repository | https://github.com/klukosiute/kilonovanet |
| PyPI | https://pypi.org/project/kilonovanet/ |
| Documentation | none; the README and `notebooks/` |

## The package is not the model

**`pip install kilonovanet` gets you the interface and none of the trained networks.** The
README is explicit: the metadata JSON files and the `.pt` torch files must be downloaded
separately from the `data/` and `models/` folders of the GitHub repository.

**And it is prediction only.** The README states the package does not provide an interface
for data preparation or for training. **You can evaluate the three shipped models and you
cannot straightforwardly train a fourth.**

## Three models, three lineages, three latent sizes

| Torch file | Trained on | Latent | Hidden |
|---|---|---|---|
| `bulla-bns-latent-20-hidden-1000-...` | Bulla BNS, `bns_m3_3comp` | `20` | `1000` |
| `bulla-bhns-latent-2-hidden-500-...` | Bulla BHNS, `bhns_m1_2comp` | `2` | `500` |
| `kasen-bns-latent-10-hidden-500-...` | Kasen BNS 2017 | `10` | `500` |

**The latent dimension varies by a factor of ten across the three**, which is a statement
about how compressible each simulation grid is, not a hyperparameter chosen for convenience.
A two-dimensional latent space reproducing the Bulla BHNS grid says that grid has very
little independent structure.

**Each is a different simulation lineage.**
`skills/knowledge/11_multimessenger/kilonova_surrogates_and_the_ejecta_tension.md` records
that a surrogate cannot be more right than the radiative transfer it was trained on, and
these grids disagree with each other. **Comparing ejecta masses inferred with the Bulla
model against the Kasen model is comparing two simulation codes, not two measurements.**

## Entry point

```python
import kilonovanet
import numpy as np

model = kilonovanet.Model("data/metadata_bulla_bns.json",
                          "models/bulla-bns-latent-20-hidden-1000-CV-4-2021-04-21-epoch-200.pt")
spectra = model.predict_spectra(np.array([1.0e-2, 9.0e-2, 3.0e1, 3.0e-1]),
                                np.array([1.2, 2.2]))
```

**The four physical parameters are positional and model-specific.** Their meaning comes from
the paper of the simulation set, not from this package, and the metadata JSON is what maps
them onto the network's inputs. **Passing Kasen parameters to the Bulla model will run and
return a spectrum.**

`predict_magnitudes` additionally needs filter transmission curves; some are shipped in
`data/filter_data`, and any transmission curve should work.

## Conventions and traps

**`pyphot` is required, and `pyphot` requires HDF5.** The README says to install HDF5 first
by whatever route suits your system, and only then `pip install kilonovanet`. This is the
usual failure point.

**A conditional variational autoencoder is a monolithic surrogate**, in the sense
`skills/knowledge/03_waveform_modelling/the_parametric_fit_is_the_remaining_free_choice.md`
uses: it does not decompose into a controlled representation plus an uncontrolled fit.
**There is no reduced basis whose truncation error you can bound, and no interpolation
uncertainty to report.** Contrast [`../surrogate_kne/SKILL.md`](../surrogate_kne/SKILL.md),
whose Gaussian processes do return a band, albeit one that omits the angle and time
interpolation.

**The decoder is generative, and generative is not the same as deterministic.** `CVAE`,
`Encoder` and `Decoder` in `cvae.py` are a variational model; check how the code samples the
latent at prediction time before assuming two calls with identical inputs agree bitwise.

**`image_size=1629` is the number of spectral bins**, and it is the network's output
dimension. The spectral resolution of the surrogate is fixed by training and is not a
runtime choice.

**`spectra_to_real_units` exists because the network works in scaled units.** Forgetting it
gives a spectrum with the right shape and meaningless normalisation.

**Last commit 2021-12-11**, so roughly five years stale at the time of mapping, with
PyTorch, scikit-learn and `pyphot` all having moved. The shipped `environment.yml` is the
best starting point. **PyPI is in step with the repository**, `0.1.1` uploaded 2021-12-10,
so unlike [`../POSYDON/SKILL.md`](../POSYDON/SKILL.md) the pip route is not a trap here;
both are simply the same age.

**`tests/` is small but useful**, with `test_gw170817.py` reproducing the observed event and
`test_magnitudes.py` checking the photometry path. `data/GW170817.dat` ships the
observations, and `notebooks/gw170817_fitting/` has fitting scripts for both the Kasen and
Dietrich model sets.

## Module guide

See [`CODEMAP.md`](CODEMAP.md).

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
commit `c1632fc`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read
`kilonovanet/kilonovanet.py`, all six methods, then `data/metadata_bulla_bns.json`, since
the metadata is what defines the parameters.

A good probe: predict a spectrum with the Bulla BNS model and with the Kasen BNS model at
parameters each set calls equivalent, and integrate both through the same filter. **The
difference is the systematic that no error bar in either model reports**, and it is the
quantity that limits ejecta property inference more than statistical uncertainty does.
