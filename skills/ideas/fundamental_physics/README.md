# Fundamental physics: what is missing

Six open problems, anchored on the LISA Consortium Fundamental Physics Working Group's
white paper (arXiv:2205.01597), with the size of each gap derived here.

## Files

| File | The gap, in one number |
|---|---|
| `horizon_tests.md` | Thirty orders of magnitude in `epsilon` buys a factor of `4` |
| `exotic_compact_objects.md` | The one exact prediction, suppressed by the same logarithm |
| `black_hole_spectroscopy_programme.md` | The overtone is `26` times harder to resolve than the harmonic |
| `ultralight_fields.md` | A `1e3` gap in boson mass between the instruments, with nothing in it |
| `modified_gravity_waveforms.md` | Bounds saturate at the accuracy of general relativity's own waveform |
| `strong_field_consistency_tests.md` | A `0.1 sigma` inconsistency today is `4 sigma` at `rho = 1000` |

## Waveform-limited tests

Four of these six are limited by the general-relativistic waveform rather than by the
detector, by the same arithmetic in each case.

A test of general relativity looks for a residual, and model error is a residual.
[[waveform-systematics-at-high-snr]] establishes that model error, measured in units of
the statistical uncertainty, grows linearly with the signal-to-noise ratio. The smallest
deviation any of these tests can establish therefore stops improving at
`rho ~ (1 - M)^(-1/2)`, which is `100` for the current numerical-relativity error floor:
below current detections in the loud tail, and an order of magnitude below LISA's massive
black hole binaries.

A better waveform helps these tests and a quieter detector does not, so
`../waveform_modelling/lisa_waveform_accuracy_gap.md` is upstream of most of this
directory. A reading of the fundamental physics white paper alone suggests a different
conclusion.

The exceptions are the two that do not compare against a full model: black hole
spectroscopy, which compares two ringdown modes against each other, and the boson mass
reach, which is set by the astrophysical population rather than by any waveform.
