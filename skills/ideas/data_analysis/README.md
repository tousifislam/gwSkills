# Data analysis: what is missing

Six open problems in how the data becomes an answer, anchored on the LISA waveform white
paper's data-analysis requirements (arXiv:2311.01300, Sec. 3), the machine-learning
review (arXiv:2412.15046), and the Astro2020 discovery-potential white paper.

## Files

| File | The gap, in one number |
|---|---|
| `global_fit_problem.md` | `2.4e5` parameters, `1.6e4` times current practice, and the dimension is unknown |
| `overlapping_lisa_sources.md` | The foreground ends at `1.09` mHz, set by the population and not the detector |
| `high_snr_parameter_estimation.md` | The waveform must be numerically reproducible to `5e-7` |
| `waveform_error_marginalization.md` | Marginalising a `40 sigma` bias returns you to `rho = 25` |
| `rapid_inference.md` | Amortisation pays from the second event, and moves the risk into the prior |
| `unmodelled_discovery_space.md` | No template costs `33` in SNR and `3.8e4` in volume |

## The assumption the other five share

**Every other file here, and every file in the other four domains, assumes a waveform
model exists.** `unmodelled_discovery_space.md` is the one that does not, and it puts a
number on what that assumption is worth: without a template the threshold rises as the
fourth root of the number of time-frequency cells searched, which for a four-year
millihertz observation is `33` in signal-to-noise ratio and `3.8e4` in volume.

It also inverts the usual order of work. In a noise-dominated instrument an unmodelled
search is the simplest analysis. Here it is **downstream of the hardest one**, because a
discovery is a feature in the global fit's residual.

## Two results worth carrying out of this directory

**Marginalisation is not an alternative to accurate waveforms, it is what makes them
worth improving.** Marginalising over a model error `b` gives
`sigma_eff = sqrt(sigma^2 + b^2)`, which tends to `b` in the loud limit. So the effective
signal-to-noise ratio saturates at the value where the model was adequate, and a LISA
source at `rho = 1000` measures as well as one at `rho = 25`. **But every factor of
improvement in the model then buys a factor on the error bar, one for one**, which is not
true without marginalisation, where a better model merely produces a smaller invisible
bias.

**The confusion foreground's edge is not an instrument property.** Sources per frequency
bin goes as `f^(-11/3)` with a bin width of `1/T`, and the crossing at one source per bin
is `1.09` mHz. A quieter detector does not move it. A longer mission moves it as
`T^(-3/11)`, which is `1.21` for a doubling.
