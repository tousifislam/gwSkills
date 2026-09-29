# gwbench: code map

**Provenance.** Mapped against gwbench at commit `4a591ba`, dated 2026-07-09, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins; see the `Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
gwbench/
├── network.py                      # Network: the workflow object
├── multi_network.py                # several networks at once
├── detector.py                     # a single detector
├── psd.py                          # noise curves
├── antenna_pattern_np.py           # numpy response
├── antenna_pattern_sp.py           # sympy response, enables symbolic derivatives
├── antenna_pattern_jx.py           # jax response
├── waveform.py                     # waveform interface
├── wf_derivatives_num.py           # numerical derivatives
├── wf_derivatives_sym.py           # symbolic derivatives
├── analytic_derivatives.py         # closed-form derivatives where available
├── detector_response_derivatives.py
├── fisher_analysis_tools.py        # inversion, errors, conditioning
├── err_deriv_handling.py           # error propagation through parameter conversions
├── snr.py
├── injections.py                   # draw a population
├── simulator.py                    # drive a forecast over it
├── basic_relations.py              # mass, spin and frequency conversions
├── legacy.py
└── utils.py
example_scripts/                    # the authors' own runs
```

## Module guide

### `network.py`: `Network`
The workflow object. Method families:

| family | does |
|---|---|
| `set_network_and_detectors_from_label` / `_from_key_list` | build the network |
| `set_wf_vars` | choose the waveform model |
| `set_net_vars` | injection parameters, derivative variables, coordinate conversions |
| `calc_wf_polarizations_derivs_*` | waveform derivatives |
| `calc_det_responses_derivs_*` | through the detector response |
| `calc_snrs`, `calc_errors` | the outputs |
| `reset_*` | clear sticky state before reconfiguring |
| `reset_cutler_vallisneri_bias` | the systematic-bias calculation |

The `reset_*` family shows that this object accumulates state rather than recomputing.

### The three antenna-pattern modules
`antenna_pattern_np.py`, `_sp.py` and `_jx.py`, at 311, 285 and 321 lines. Same physics,
three array libraries. The sympy version lets the response be differentiated
symbolically, which `wf_derivatives_sym.py` consumes.

### The three derivative modules
`wf_derivatives_num.py` (248 lines) does finite differences;
`wf_derivatives_sym.py` (82 lines) drives the symbolic path;
`analytic_derivatives.py` (265 lines) carries closed forms.
`detector_response_derivatives.py` chains the waveform derivative through the response.

Their disagreement measures the derivative uncertainty on a Fisher forecast, which no
single route reports.

### `fisher_analysis_tools.py`
Inversion, covariance, and the conditioning diagnostics. Read before trusting any error
bar, for the reason the [`../gwfast/SKILL.md`](../gwfast/SKILL.md) map gives: a
near-degenerate Fisher matrix inverts to a meaningless matrix rather than to an error.

### `err_deriv_handling.py`
Propagating errors through the `conv_cos` and `conv_log` parameter conversions, where a
forecast in one coordinate system becomes a statement in another. Skipping it gives a
plausible wrong number.

### `injections.py` and `simulator.py`
Draw a population and run the forecast over it. `example_scripts/use_simualtor.py`
(spelled as in the source) shows the intended sequence.

### `basic_relations.py`
Mass, spin and frequency conversions. Read for the conventions before comparing against
another code.

## Dependencies

`numpy`, `scipy`, `sympy` for the symbolic path, `astropy`, `dill`, and `lalsuite` for
waveforms. `jax` is optional and only needed for the `_jx` response. `sympy` as a hard
dependency is unusual among Fisher codes and comes with the analytic derivative route.
