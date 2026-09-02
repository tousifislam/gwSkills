# gwbench — Code Map

> **Provenance.** Mapped against gwbench at commit `4a591ba`, dated 2026-07-09, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied to
> any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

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

### `network.py` — `Network`
The workflow object. The method families and what they mean:

| family | does |
|---|---|
| `set_network_and_detectors_from_label` / `_from_key_list` | build the network |
| `set_wf_vars` | choose the waveform model |
| `set_net_vars` | injection parameters, derivative variables, coordinate conversions |
| `calc_wf_polarizations_derivs_*` | waveform derivatives |
| `calc_det_responses_derivs_*` | through the detector response |
| `calc_snrs`, `calc_errors` | the outputs |
| `reset_*` | **clear sticky state before reconfiguring** |
| `reset_cutler_vallisneri_bias` | the systematic-bias calculation |

The `reset_*` family is the tell that this object accumulates rather than recomputes.

### The three antenna-pattern modules
`antenna_pattern_np.py`, `_sp.py` and `_jx.py`, at 311, 285 and 321 lines. Same physics,
three array libraries. **The sympy version exists so the response can be differentiated
symbolically**, which is what `wf_derivatives_sym.py` consumes.

### The three derivative modules
`wf_derivatives_num.py` (248 lines) does finite differences;
`wf_derivatives_sym.py` (82 lines) drives the symbolic path;
`analytic_derivatives.py` (265 lines) carries closed forms.
`detector_response_derivatives.py` chains the waveform derivative through the response.

**Three routes to one quantity is a feature.** Their disagreement is the honest uncertainty
on a Fisher forecast, and no single route reports it.

### `fisher_analysis_tools.py`
Inversion, covariance, and the conditioning diagnostics. Read before believing any error
bar, for the reason the [`../gwfast/SKILL.md`](../gwfast/SKILL.md) map gives: a
near-degenerate Fisher matrix inverts to a meaningless matrix rather than to an error.

### `err_deriv_handling.py`
Propagating errors through the `conv_cos` and `conv_log` parameter conversions. **This is
where a forecast in one coordinate system becomes a statement in another**, and it is
easy to skip and get a plausible wrong number.

### `injections.py` and `simulator.py`
Draw a population and run the forecast over it. `example_scripts/use_simualtor.py`
(spelled as in the source) shows the intended sequence.

### `basic_relations.py`
Mass, spin and frequency conversions. Worth reading for the conventions before comparing
against another code.

## Dependencies

`numpy`, `scipy`, `sympy` for the symbolic path, `astropy`, `dill`, and `lalsuite` for
waveforms. `jax` is optional and only needed for the `_jx` response. **`sympy` being a hard
dependency is unusual among Fisher codes** and is the price of the analytic derivative
route.
