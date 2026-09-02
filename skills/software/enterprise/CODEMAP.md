# enterprise: module guide

**Provenance.** Read at commit `b58b0c1`, 2026-07-15, on 2026-09-02. **If the code in front
of you disagrees with this map, the code wins.**

## Layout

| Path | Role |
|---|---|
| `enterprise/signals/` | **The model library** |
| `enterprise/pulsar.py` | Pulsar objects and the three backends |
| `enterprise/pulsar_inflate.py` | Memory-efficient pulsar storage |
| `enterprise/constants.py` | Physical and timing constants |
| `enterprise/datafiles/` | Packaged data |
| `docs/` | readthedocs sources |

## `enterprise/pulsar.py`

| Object | Role |
|---|---|
| `BasePulsar` | Shared interface |
| `PintPulsar` | PINT backend |
| `Tempo2Pulsar` | TEMPO2 backend, needs `libstempo` |
| `FeatherPulsar` | Serialised fast-load format |
| `Pulsar(*args, **kwargs)` | **The factory**, dispatches by what is installed and passed |
| `get_maxobs(timfile)` | Reads observation count from a `.tim` file |

The `_has_pint_toas_interface`, `_has_pint_model_interface` and `_has_tempo2_interface`
helpers are how dispatch decides.

## `enterprise/signals/`

| Module | Contents |
|---|---|
| `signal_base.py` | Signal composition, `PTA` objects, the likelihood |
| `parameter.py` | Parameter and prior declarations |
| `white_signals.py` | EFAC, EQUAD, ECORR |
| `gp_signals.py` | Timing model, red noise, common signals as Gaussian processes |
| `gp_priors.py` | Power law, free spectrum, broken power law |
| `gp_bases.py` | Fourier design matrices |
| `deterministic_signals.py` | Individual deterministic sources |
| `selections.py` | Splitting parameters by backend, band or epoch |
| `anis_coefficients.py` | Anisotropic background spherical-harmonic coefficients |
| `utils.py` | Including overlap reduction functions |

## Reading order

1. `signals/signal_base.py`
2. `signals/gp_signals.py`, especially the timing-model term
3. `signals/gp_priors.py` and `gp_bases.py`
4. `signals/selections.py`
5. `pulsar.py`, whichever backend you use
