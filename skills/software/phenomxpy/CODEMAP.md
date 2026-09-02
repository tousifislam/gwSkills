# phenomxpy — Code Map

> **Provenance.** Mapped against phenomxpy at commit `4121faf`, dated 2026-06-23, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied
> to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
phenomxpy/
├── __init__.py               # exports the four models, loads the constants backend
├── constants.py              # load_constants, reset_constants; three backends
├── config.py                 # str_to_bool and configuration helpers
├── common.py                 # parameter objects, GeneratePolarizations, bilby adapters
├── utils.py                  # mass and spin conversions, harmonics, unit changes
├── fft.py                    # time to frequency, with LAL-style conditioning
├── gwsignal_wrapper.py       # PyIMRPhenomT* classes registered as gwsignal models
├── phenomt/
│   ├── phenomt.py            # IMRPhenomT (one mode) and IMRPhenomTHM (all modes)
│   ├── phenomtp.py           # IMRPhenomTP and IMRPhenomTPHM, the precessing models
│   ├── internals.py          # the piecewise ansatz machinery
│   ├── fits.py               # calibrated coefficient fits
│   └── numba_ansatze.py      # numba kernels for the ansatz evaluation
└── precession/
    ├── precession.py         # the dispatcher over precession approaches
    ├── msa.py                # multiple scale analysis angles
    ├── nnlo.py               # next-to-next-to-leading-order angles
    ├── numerical.py          # direct numerical integration of the spin equations
    └── quaternion.py         # rotations, and the Wigner machinery for twisting up
```

## Module guide

### `__init__.py` — the public surface
Exports `IMRPhenomT`, `IMRPhenomTHM`, `IMRPhenomTP`, `IMRPhenomTPHM`. **It also runs
`load_constants(backend)` at import time**, with the backend read from the
`PHENOMXPY_CONSTANTS` environment variable, so importing the package has a side effect
on which physical constants are in use.

### `phenomt/phenomt.py` — the aligned-spin models
`IMRPhenomT` models **one** `(l, m)` mode and is constructed with `mode=[l, m]`.
`IMRPhenomTHM` holds a dictionary `phenT_classes` of those objects and computes the
`(2,2)` first so that shared quantities can be recycled by the higher modes.

The mode array logic lives here and is the part most likely to surprise: the default
list is `[[2,2], [2,1], [3,3], [4,4], [5,5]]` plus negative `m`, a requested mode
outside that list is removed with a warning, and odd `m` is dropped entirely at equal
mass. `compute_hlms` returns the modes, `compute_polarizations` the strain, and
`compute_fd_polarizations` routes through `fft.py`.

Key names: `default_mode_array`, `mode_array`, `phenT_classes`, `lmax`,
`check_equal_blackholes`, `move_to_front`, `remove_duplicates`.

### `phenomt/phenomtp.py` — the precessing models
`IMRPhenomTP` and `IMRPhenomTPHM`. Takes the aligned-spin modes from `phenomt.py` and
rotates them into the inertial frame, which is the construction
`skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md` describes and
bounds.

### `phenomt/internals.py` and `phenomt/fits.py` — the ansatz
`internals.py` carries the piecewise inspiral, merger and ringdown pieces and the
conditions joining them. `fits.py` carries the coefficients calibrated to numerical
relativity. **This is the readable form of what
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md` describes**,
including where the collocation points sit.

### `phenomt/numba_ansatze.py` — the CPU kernels
`numba`-compiled evaluation of the ansatz over the time array. The GPU path swaps
`numpy` for `cupy` at the array level rather than using a separate kernel file.

### `precession/` — four routes to the angles
`precession.py` dispatches; `msa.py` implements multiple scale analysis; `nnlo.py` the
next-to-next-to-leading-order expressions; `numerical.py` integrates the spin
precession equations directly; `quaternion.py` holds the rotations and the Wigner
machinery. **The numerical route is the reference the analytic ones are checked
against**, and choosing between them changes the waveform, so record which one a
result used.

### `fft.py` — time to frequency
`FFT`, `FFT_polarizations`, `check_pow_of_2`, and a set of conditioning helpers named
after their LALSuite counterparts: `SimInspiralChirpTimeBound`,
`SimInspiralMergeTimeBound`, `SimInspiralRingdownTimeBound`,
`SimInspiralChirpStartFrequencyBound`, `ConditioningParams`,
`time_array_condition_stage1` and `stage2`, `resize_timeseries`,
`high_pass_time_series`. **Conditioning is not cosmetic**: it sets where the waveform
is tapered and padded, and it is why a frequency-domain comparison against LALSuite
needs the same conditioning on both sides.

### `utils.py` — conversions
Mass and spin conversions (`qofeta`, `etaofq`, `m1ofq`, `chi_eff`, `sTotR`), unit
changes (`SecondtoMass`, `MasstoSecond`, `MftoHz`, `HztoMf`, `AmpNRtoSI`,
`AmpSItoNR`, `DistanceToSeconds`), harmonics (`SpinWeightedSphericalHarmonic`,
`custom_swsh`), and parameter parsing (`convert_params`,
`parse_options_from_approximant_name`). `rotate_by_polarization_angle` is the one to
read before comparing a polarization convention against another package.

### `common.py` — parameters and adapters
Pydantic parameter models, `GeneratePolarizations`, `strip_units`,
`convert_params_from_gwsignal`, and the bilby adapters `bilby_frequency_phenomxpy`
and `bilby_time_phenomxpy`.

### `gwsignal_wrapper.py` — the gwsignal surface
`PyIMRPhenomT`, `PyIMRPhenomTHM`, `PyIMRPhenomTP`, `PyIMRPhenomTPHM` and
`PyIMRPhenomTFamily`, registered through `project.entry-points.gwsignal_models` in
`pyproject.toml`. This is how the models appear to code that asks `gwsignal` for an
approximant by name.

## Dependencies

`numpy`, `scipy`, `numba`, `pydantic>=2.8`, `astropy`, `gwtemplate>=1.0.4`. GPU use
adds `cupy`, installed separately against the local CUDA version. **`lalsuite` is not a
dependency**, which is the point of the package.

## Tests worth reading

`test/test_coefficients.py` and `test/generate_reference_coefficients.py` compare
against stored reference values, and `test/test_phenomT.py` exercises the models.
`test/print_reference_values.py` is the script that regenerates the references, so it
shows which quantities the authors treat as the contract.
