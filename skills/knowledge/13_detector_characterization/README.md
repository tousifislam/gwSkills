# Layer 13: Detector characterisation and data quality

Seven knowledge files, 29 checks, all passing. Anchored on eleven open-access papers
across five areas: detector characterisation and data quality, environmental noise,
detector performance and noise budgets, calibration, and detector physics. Sources and
their unused remainder are in [`references/sources.md`](references/sources.md).

Sensitivity numbers, false alarm rates and distance measurements in the other layers
rest on the instrument facts collected here.
`skills/knowledge/12_machine_learning/detector_characterization_and_noise_subtraction.md`
covers the machine-learning side of the same territory, with no overlap.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `data_quality_vetoes_and_the_marginal_event.md` | DQV | Reading "vetoes did not change GW150914" as "vetoes do not matter" |
| `duty_factor_and_coincident_observing_time.md` | O3P | Multiplying run length by one detector's duty factor to get exposure |
| `calibration_uncertainty_and_what_it_biases.md` | CALV, CAL15, CALLL | Treating calibration as negligible for loud events |
| `the_noise_budget_and_where_sensitivity_comes_from.md` | ALIGO, O3P | Reading a factor of ten in strain as a factor of ten in anything observable |
| `quantum_noise_and_the_standard_quantum_limit.md` | QMT, ITGW | Assuming more laser power always helps |
| `environmental_coupling_and_event_validation.md` | ENV, GW150914DQ | Reading environmental monitoring as noise reduction only |
| `what_detchar_does_and_at_what_latency.md` | DCT, DCR, DCO4, S6, GUIDE | Quoting an online data-quality tag as the final word |

## Six derived numbers

Vetoes moved GW151226 by `242`, and GW150914 by nothing. `186000 / 770 = 241.6`, which
is the paper's "more than two orders of magnitude". A veto removes background, so it can
only help a candidate the background was competing with.

Two detectors at three quarters uptime observe together `57.4%` of the time:
`0.746 x 0.770`, which is `17.2` percentage points below the worse of the two. At `75%`
each, a five-detector network is fully on `23.7%` of the time, so adding detectors
reduces full-coincidence time.

A `5%` amplitude calibration is a `5%` distance and a `15.8%` volume, because `h ~ 1/d`
with no dilution. It overtakes the statistical error at `SNR 20`, above which the
distance uncertainty is an instrument systematic that no better waveform or longer chain
improves.

A factor of ten in strain is a factor of a thousand in rate. Moving the low-frequency
wall from `40` to `10 Hz` instead buys `10.1x` the inspiral cycles and `40.3x` the time in
band. Sensitivity buys volume and bandwidth buys phase, independently.

`h_SQL = 1.83e-24 / sqrt(Hz)` for `40 kg` and `4 km` at `100 Hz`, about a factor of two
below Advanced LIGO's design curve there. It falls as `1/sqrt(m)` and as `1/L`, so arm
length is the strongest lever in a detector design, and quadrupling the mass buys what
doubling the length does.

Quartering and quadrupling the laser power are equally bad, by the same factor of
`1.46`. Shot noise falls as `1/sqrt(P)` and radiation pressure rises as `sqrt(P)`, so
their sum has a minimum, and that minimum is the standard quantum limit.

## Environmental validation and latency

Environmental monitoring is used for mitigation and for validation; validation is the
use that reaches a detection claim, and GW150914's data-quality paper states its
conclusion as an exclusion. An exclusion is bounded by which coupling paths are
instrumented, and coincidence protects against independent noise and not against
correlated fields, which is why globally correlated magnetic fields are the standing
concern.

"Was the data good at time T" has no single answer: detector characterisation runs at
three latencies with three different information sets, and a later verdict may override
an earlier one by design.

## Not covered

No individual noise curve is derived; that would need `O3P` and `ITGW` read together.
Nothing covers the calibration method itself, the suspension and isolation design, the
optical cavity theory, or a classical noise source and its instrumental cause (quantum
noise is in `quantum_noise_and_the_standard_quantum_limit.md`). Two of the fifteen
supplied papers are used only for framing, and `ITGW`'s two hundred pages are almost
entirely untouched; [`references/sources.md`](references/sources.md) records what each
still holds.

KAGRA is absent, and so is any third-generation instrument.

## Checks

Numbers in this file are reproduced by the scripts below.

```
python scripts/check_vetoes.py
python scripts/check_duty_factor.py
python scripts/check_calibration.py
python scripts/check_noise_budget.py
python scripts/check_quantum_noise.py
python scripts/check_environment.py
python scripts/check_detchar_workflow.py
```
