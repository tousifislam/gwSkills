---
id: the-noise-budget-and-where-sensitivity-comes-from
title: Ten in strain is a thousand in rate, and moving the wall from forty hertz to ten buys ten times the cycles
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:1411.4547
secondary_sources: ["arXiv:2008.01301"]
source_equations: []
requires:
  - duty-factor-and-coincident-observing-time
used_by: []
checks:
  - scripts/check_noise_budget.py
---

## Purpose

A noise budget says which physical process limits the detector at each frequency. A
factor of `10` in strain is `1000` in rate, and moving the low-frequency wall from `40 Hz`
to `10 Hz` buys `10.1x` the inspiral cycles and `40.3x` the time in band.

## What Advanced LIGO was designed to be

`ALIGO` states the design in one paragraph, and the two claims used downstream are:

- A factor of `10` better strain sensitivity than initial LIGO near `100 Hz`.
- The low-frequency wall moved from `40 Hz` down to `10 Hz`.

The topology: a Michelson with `4 km` arms, Fabry-Perot cavities in the arms to increase
interaction time, power recycling to increase effective laser power, and signal
recycling added in Advanced LIGO to shape the frequency response.

Seismic isolation and test-mass suspensions buy the low frequencies; higher laser power,
larger test masses and better mirror coatings buy the middle and high frequencies.

## What a factor of ten is worth

For a range that scales with strain sensitivity, and a Euclidean volume,

```
10  in strain  ->  10  in range  ->  10^3 = 1000  in volume and rate
```

This cube is why instrument improvements dominate the field's discovery curve, and it is
the same cube `skills/knowledge/03_waveform_modelling/fitting_factor_and_detection_rate.md`
applies to fitting factors.

## What the low-frequency wall is worth

Lowering `f_low` does not extend range much, because the signal-to-noise at those
frequencies is small. It buys cycles, and cycles measure parameters.

For an inspiral, the accumulated cycles and the time in band scale as

```
N_cycles   ~  f_low^(-5/3)
T_in_band  ~  f_low^(-8/3)
```

For `40 Hz -> 10 Hz`:

| quantity | gain |
|---|---|
| inspiral cycles | `10.1x` |
| time in band | `40.3x` |

Ten times more cycles is ten times more phase to fit, which is where mass and spin
measurements come from. Forty times the duration is a data-analysis cost: long-signal
analyses need the acceleration techniques in
`skills/knowledge/03_waveform_modelling/empirical_interpolation_and_reduced_order_quadrature.md`,
and the same scaling makes reduced-order quadrature most effective at low `f_low`.

Checked in `scripts/check_noise_budget.py`: `check_ten_in_strain_is_a_thousand_in_rate`,
`check_lowering_the_wall_buys_cycles_and_duration_not_range`,
`check_the_two_gains_are_independent_axes`.

## What actually limited it in O3

`O3P` is the counterpart to the design paper: it explains, in its own words, "to the
best of our knowledge the noise currently limiting the sensitivity of each detector".

The O3 upgrades it reports:

- Doubled intracavity power
- An in-vacuum optical parametric oscillator for squeezed-light injection
- Replaced core optics and end reaction masses
- Acoustic mode dampers

Squeezing is the only item on that list that attacks quantum noise rather than a
classical noise source; see `quantum_noise_and_the_standard_quantum_limit.md`.

The reached ranges, `111` and `134` Mpc, are well short of design. A noise budget is a
target, and the gap between budget and achieved is the commissioning programme.

Checked in `scripts/check_noise_budget.py`: `check_the_o3_ranges_fall_short_of_a_factor_of_ten_design`.

## Assumptions and domain of validity

1. The `1000x` figure assumes range scales with strain sensitivity and Euclidean
   volume. Both hold for nearby sources and break at cosmological distance; see
   `skills/knowledge/06_propagation_and_cosmology/`.
2. The cycle and duration scalings are leading-order Newtonian, valid while the
   inspiral dominates, and they are exact only in that limit.
3. `ALIGO` is a design paper. Its numbers are targets, and `O3P` reports what was
   achieved.
4. "Factor of 10 at 100 Hz" is a statement at one frequency, and the improvement is not
   uniform across the band.
5. The upgrade list is O3-specific, and O4 differs.
6. Nothing here derives any individual noise curve, only what the totals are worth.

## Failure modes

1. **Reading a factor of ten in strain as a factor of ten in anything observable.** It is a
   thousand in rate.
2. **Expecting a lower `f_low` to extend range.** It buys cycles and duration.
3. **Quoting design sensitivity as achieved sensitivity.**
4. **Ignoring that a factor of forty in duration is a cost**, in memory, in likelihood
   evaluations, and in the chance a glitch overlaps the signal.
5. **Treating the noise budget as fixed.** Squeezing changes quantum noise at run time
   through the squeezing angle.
6. **Assuming the two LIGO detectors have the same budget.** `O3P` explains each
   separately, and their ranges differ by `21%`.
7. **Comparing ranges without the fiducial masses and threshold** that define them.

## Boundary of this source

This file takes the design topology, the factor of ten and the frequency-band change from
`ALIGO`, and the O3 upgrade list and achieved sensitivities from `O3P`. Not used: the
detailed suspension and isolation design, the optical layout specifics, the individual
noise-curve contributions, and the per-detector commissioning history.

## Source

`ALIGO`: The LIGO Scientific Collaboration (2015). "Advanced LIGO." *Classical and Quantum
Gravity* **32**, 074001. arXiv:1411.4547v1. Open access preprint.

`O3P`: Buikema, A., Cahillane, C., Mansell, G. L. *et al.* (2020). "Sensitivity and
Performance of the Advanced LIGO Detectors in the Third Observing Run." *Physical Review D*
**102**, 062003. arXiv:2008.01301v2. Open access preprint.
