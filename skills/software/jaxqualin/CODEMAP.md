# jaxqualin — Code Map

> **Provenance.** Mapped against jaxqualin at commit f30c5c9, dated 2026-02-19, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
jaxqualin/
├── __init__.py
├── qnmode.py        # modes and models: fixed, free, custom; the string grammar
├── fit.py           # JAX nonlinear least squares with variable projection
├── selection.py     # stability-based mode selection across start times
├── postprocess.py   # results handling
├── waveforms.py     # waveform construction from a mode set
├── data.py          # loading ringdown data
├── plot.py, utils.py
notebooks/, docs/, json/, test/
```

## Module guide

### `qnmode.py` — the model classes
| name | is |
|---|---|
| `mode` | a Kerr QNM at a **fixed** frequency |
| `mode_free` | a damped sinusoid with **free** frequency |
| `custom_mode`, `custom_mode_list` | user-defined frequencies, which is how **nonlinear modes** are fitted |
| `QNMModel`, `KerrModel` | assembled models |
| `model_mode`, `model_mode_free` | the fixed and free fitting models |

Plus a string grammar for naming modes: `str_to_mode`, `long_str_to_lmnxs`,
`lmnxs_to_qnms`, `lmnxs_to_qnms_free`. **Reading the grammar is how you read the package's
outputs.**

### `fit.py`
Nonlinear least squares in JAX with **variable projection**: the amplitudes enter linearly
and are eliminated analytically, leaving an optimisation over frequencies only. The same
technique appears in [`../gw_eccentricity/SKILL.md`](../gw_eccentricity/SKILL.md)'s rational
fitter.

### `selection.py` — the scientific content
Stability-based mode selection: a mode is accepted if it persists as the fit start time
varies. **This is the package's answer to a fit that cannot fail**, and it is necessary
rather than sufficient. `skills/pitfalls/ringdown/overtone_start_time_dependence.md` derives
that a badly conditioned fit can be **stably wrong**, and that conditioning degrades by `21`
between the peak and `t_0 = 20 M` for the overtone pair while a harmonic pair does not
degrade at all.

## Why the free fit is a different question

Fixing frequencies to Kerr values makes the amplitude problem **linear**, which is the case
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
analyses: adding a column cannot raise the residual, and a two-mode fit to single-mode data
returns `0.3` times the noise. Letting frequencies float asks the data what is present
instead, at the cost of a much harder optimisation.

## Dependencies

`jax`, `optimistix`, `numpy`, `scipy`, `pandas`, `matplotlib`, `h5py`. Enable
`jax_enable_x64`.
