# gw_eccentricity: code map

**Provenance.** Mapped against gw_eccentricity at commit `9cc4b8f`, dated 2026-09-01, read 2026-09-02. Paths are relative to the repository root. Where the installed code disagrees with this map, the code wins; see the `Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
gw_eccentricity/
├── __init__.py                            # exports measure_eccentricity, get_available_methods, load_waveform
├── gw_eccentricity.py                     # the public interface and the method registry
├── eccDefinition.py                       # base class: everything shared by the six methods
├── eccDefinitionUsingAmplitude.py         # extrema of the (2,2) amplitude
├── eccDefinitionUsingFrequency.py         # extrema of omega_gw
├── eccDefinitionUsingResidualAmplitude.py # extrema after subtracting a quasicircular baseline
├── eccDefinitionUsingResidualFrequency.py # the same, in frequency
├── eccDefinitionUsingAmplitudeFits.py     # fit rather than locate extrema
├── eccDefinitionUsingFrequencyFits.py     # the same, in frequency
├── rational_fit.py                        # the rational-function fitter the Fits methods use
├── compare_methods.py                     # disagreement between methods on one waveform
├── spin_filter.py                         # spin-related filtering
├── truncate_waveform_by_flow.py           # cut a waveform at a starting frequency
├── load_data.py                           # build the dataDict the interface expects
├── utils.py                               # peak finding, mode combinations
└── plot_settings.py
```

## Module guide

### `gw_eccentricity.py`: the interface
`measure_eccentricity(tref_in, fref_in, method, dataDict, ...)` and
`get_available_methods(return_dict=False)`. The method registry is a plain dictionary
mapping six names onto six classes: the methods are peers, not a default plus
alternatives.

Signature defaults: `method="Amplitude"`,
`num_orbits_to_exclude_before_merger=2`, `precessing=False`, `frame="inertial"`,
`debug_level=0`.

### `eccDefinition.py`: the base class
Everything the six methods share: locating extrema, interpolating the envelopes,
evaluating at a reference time or frequency, and the diagnostics. Read it before any
individual method: most of what determines an answer lives here rather than in the method
file.

### The six method files
`Amplitude` and `Frequency` locate extrema of the `(2,2)` amplitude and of `omega_gw`
directly. The `Residual` variants subtract a quasicircular baseline first, which makes
them usable at small eccentricity where the secular growth otherwise dominates. The
`Fits` variants fit rather than locate, using `rational_fit.py`.

### `rational_fit.py`
An Arnoldi-based rational fitter: `_arnoldi_basis`, `_eval_arnoldi_basis`,
`_solve_using_varpro`, `is_underdetermined`, `get_reduced_degrees`, and the `RationalFit`
class. The underdetermined check guards against a rational fit with too many degrees for
the data, the non-uniqueness trap that
`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`
describes.

### `compare_methods.py`
`compute_errors_between_methods` measures the spread between methods, the spread the
concept itself carries. Use it before quoting a number.

### `load_data.py` and `utils.py`
`load_waveform` builds the `dataDict`. `utils.py` has `amplitude_using_all_modes`,
`peak_time_via_quadratic_fit`, and `get_seob_datadict`.

## Dependencies

`numpy`, `scipy`, `h5py`, `matplotlib`. Waveform generation is not a dependency: the
package takes a `dataDict` you supply, so it works with any model.
