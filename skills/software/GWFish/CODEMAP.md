# GWFish — Code Map

> **Provenance.** Mapped against GWFish at commit `5a19d3b`, dated 2026-04-20, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
GWFish/
├── __init__.py
├── detectors.yaml            # THE ASSUMPTIONS: geometry, PSDs, duty factors, bands
├── modules/
│   ├── detection.py          # Network, Detector, projection onto detectors
│   ├── fishermatrix.py       # Derivative, FisherMatrix, inversion, network errors
│   ├── waveforms.py          # the waveform models available
│   ├── horizon.py            # detection horizon and reach
│   ├── ephemeris.py          # detector motion during long signals
│   ├── priors.py
│   ├── fft.py
│   ├── constants.py
│   ├── auxiliary.py
│   ├── utilities.py
│   └── minimax_tilting_sampler.py   # truncated multivariate normal sampling
├── CBC_Background.py
└── tests/                    # localization, matrix inversion, horizon, ephemeris
```

## Module guide

### `detectors.yaml` — read this first
One block per detector. A representative entry, ET:

```yaml
lat:            (40 + 31./60) * np.pi/180
lon:            (9 + 25./60) * np.pi/180
opening_angle:  np.pi / 3.          # sixty degrees, not ninety
azimuth:        70.5674 * np.pi/180
psd_data:       ET_psd.txt
duty_factor:    0.85
detector_class: earthDelta
fmin:           2.
fmax:           2048.
spacing:        geometric
```

**Every one of those lines is an assumption a forecast depends on**, and the file is the
honest place to look for what a published number meant. Note that the values are Python
expressions evaluated at load, not plain numbers.

### `modules/fishermatrix.py` — the core
| name | does |
|---|---|
| `Derivative` | waveform derivatives with respect to parameters |
| `fft_derivs_at_detectors` | time-domain derivatives into the frequency domain |
| `FisherMatrix` | assembly |
| `invertSVD` | **inversion by singular value decomposition** |
| `sky_localization_area` | the area |
| `sky_localization_percentile_factor` | confidence-level conversion |
| `compute_detector_fisher`, `compute_network_errors` | per detector and combined |
| `analyze_and_save_to_txt`, `output_to_txt_file` | the batch driver |

`invertSVD` existing as a named function rather than a call to `numpy.linalg.inv` is the
package telling you that these matrices are ill-conditioned.

### `modules/detection.py`
`Network` and the projection of a signal onto each detector, including the antenna
patterns and the time delays. The `detection_SNR` threshold pair sets what counts as
detected, per detector and network.

### `modules/ephemeris.py`
Detector position and velocity over time. **This is what makes the code suitable for long
signals**, where the Earth's rotation and orbit modulate the signal, and it is the
distinguishing feature against a static-network Fisher code.

### `modules/minimax_tilting_sampler.py`
Sampling from a truncated multivariate normal. Present because a Fisher forecast with
bounded parameters, such as spin magnitudes, is a truncated Gaussian rather than a
Gaussian, and treating it as unbounded misstates the errors near a boundary.

### `modules/horizon.py`
Detection horizon calculations, turning a PSD and a threshold into a reach.

### `tests/`
`test_localization.py`, `test_matrix_inversion.py`, `test_horizon.py`,
`test_ephemeris.py`, `test_waveforms.py`, `test_quasi_monochromatic.py`. The
matrix-inversion test is the one to read before trusting a covariance.

## Dependencies

`numpy`, `scipy`, `astropy`, `pandas`, `pyyaml`, `tqdm`, and `lalsuite` for the waveform
models. No JAX, which is the main structural difference from `gwfast`.

## The three Fisher codes in this tree

| | distinguishing feature |
|---|---|
| [`gwfast`](../gwfast/SKILL.md) | JAX automatic differentiation, population layer |
| **`GWFish`** | **ephemeris and detector motion, localization as a primary output** |
| [`gwbench`](../gwbench/SKILL.md) | symbolic, numeric and analytic derivative routes; Cutler-Vallisneri bias |

**They disagree in detail and that is useful**: three independent implementations of the
same formalism make a cross-check possible that no single one supports.
