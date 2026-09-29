---
id: hellings-downs-correlation
title: The smoking gun is a factor of two at zero separation
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: nanograv/pulsar_timing_school
source_equations: []
requires:
  - stochastic-background-detection
  - matched-filtering-optimality
used_by: []
checks:
  - scripts/check_pulsar_timing.py
---

## Purpose

`stochastic_background_detection.md` records the cross-correlation method for
ground-based detectors. For pulsar timing arrays the pair correlation is the
Hellings-Downs curve `Gamma_ij`, fixed by general relativity with no free shape
parameters, and it is the only feature that turns a common red signal into a
detection.

## Core equations

For two pulsars separated by angle `theta_ij` on the sky,

```
x_ij  =  ( 1 - cos theta_ij ) / 2
y_ij  =  (3/2) x_ij log x_ij
Gamma_ij  =  y_ij  -  (1/4) x_ij  +  (1/2)( 1 + delta_ij )
```

The Kronecker delta makes the autocorrelation `Gamma_ii = 1` while the limit for two
*distinct* pulsars at zero separation is `1/2`: the curve jumps by exactly a factor
of two at zero separation.

The discontinuity is the pulsar term. Each pulsar's residual contains the wave
at the Earth and the wave at the pulsar; the Earth terms are common to all pulsars
and correlate, the pulsar terms are independent and only correlate with themselves.
A pulsar correlated against itself gets both; two pulsars share only one.

Checked in `scripts/check_pulsar_timing.py`: `check_autocorrelation_is_twice_the_zero_separation_limit`.

## The shape, and why it is a fingerprint

Evaluating the curve:

| `theta` | `Gamma` |
|---|---|
| `0` (distinct) | `+0.500` |
| `30 deg` | `+0.212` |
| `49.3 deg` | `0` (zero crossing) |
| `82.5 deg` | `-0.152` (minimum) |
| `120 deg` | `-0.011` |
| `180 deg` | `+0.250` |

The whole curve averages to exactly zero over an isotropic sky, shown
symbolically: substituting `x = (1 - cos theta)/2` turns the
solid-angle average into an integral on `[0,1]` whose three terms give `-3/8`,
`-1/8` and `+1/2`.

The discriminating feature is therefore not a non-zero mean correlation. A common red
process and a background both average to about zero across pairs. The background's
pair correlation is a deterministic function of separation: binning by angle reveals
reproducible structure for one and none for the other. The curve is also
non-monotonic, so a linear correlation of pair value against separation is near zero
for a real background too and is the wrong statistic.

The curve is a quadrupolar angular pattern with a specific zero crossing, a specific
minimum and no free parameters. Its shape is fixed entirely by general
relativity and the assumption of an isotropic, unpolarized background; only its
overall amplitude is unknown.

`SKAO` notes it "deviates from a pure quadrupole due to averaging over a large number
of GW sources uniformly distributed across the sky with random polarization angles."
The shape encodes the averaging, not a single source.

Checked in `scripts/check_pulsar_timing.py`: `check_curve_shape`, `check_hellings_downs_averages_to_zero_over_the_sky`, `check_the_discriminator_is_angular_structure_not_mean`, `check_curve_has_no_free_shape_parameters`.

## Why a common red process is not enough

`SKAO` describes the signal in two parts. First, a **common red noise**: time-correlated
processes, statistically independent between pulsars but drawn from the same
distribution. Second, the same time correlations but partially correlated
between pulsars, following Hellings-Downs.

The first part is not evidence. `SKAO` states that a common red noise is
expected to be detected first, and that it can be detected mistakenly, because
other noise sources, pulsar intrinsic red noise among them, produce the same thing.

Only the angular correlation distinguishes a gravitational-wave background from a
population of pulsars that happen to be noisy in the same way. This is why the
Hellings-Downs curve is called the smoking gun, and why a "common red process" is
reported as a separate and weaker claim.

## The optimal cross-correlation statistic

Amplitude estimation uses a pairwise statistic of the form

```
Ahat^2_gw  =  sum_(ab)  dtau_a C_a^-1 Stilde_(ab) C_b^-1 dtau_b  /  ( normalization )
```

with `C_a = N_a + T_a B_a T_a^T` the single-pulsar covariance, and
`phi_(ab) = Gamma_(ab) P_gw(f)` the cross-covariance carrying the Hellings-Downs
factor. The known angular pattern enters as a fixed template, as a
waveform does in `matched_filtering_optimality.md`: this is matched filtering in
the space of pulsar pairs rather than in time.

With `N` pulsars there are `N(N-1)/2` pairs, growing quadratically, which is why
adding pulsars is the most effective way to improve a background measurement.

Checked in `scripts/check_pulsar_timing.py`: `check_pair_count_grows_quadratically`.

## Assumptions and domain of validity

1. **Isotropic, unpolarized, Gaussian background.** Anisotropy modifies the angular
   pattern; the curve above is the isotropic average.
2. **General relativity.** Alternative polarization content gives different angular
   patterns, which is what makes this a test of gravity as well as a detection.
3. **Pulsar terms uncorrelated.** True when pulsar separations greatly exceed a
   gravitational wavelength.
4. **Many sources.** The deviation from a pure quadrupole comes from averaging; a
   background dominated by one binary does not follow this curve.
5. **The curve is a mean.** For any finite array there is irreducible scatter about
   it from the finite number of pairs, sometimes called cosmic variance.

## Failure modes

1. **Reporting a common red process as a background detection.** Other noise can imitate it; only the angular correlation cannot be imitated.
2. **Dropping the `delta_ij`.** The autocorrelation is `1`, not `1/2`, and the factor of two is the pulsar term.
3. **Fitting the amplitude of the Hellings-Downs curve as if its shape were free.** The shape has no parameters in general relativity.
4. **Expecting `Gamma` to be monotonic.** It crosses zero near `49 deg`, minimizes near `82 deg`, and rises again to `+1/4` at antipodal separation.
5. **Assuming more observing time substitutes for more pulsars.** Pairs grow as `N^2`; time does not.
6. **Applying the isotropic curve to an anisotropic background** or to a single resolved binary.
7. **Treating scatter about the curve as measurement error.** Part of it is intrinsic to a finite array.

## Boundary of this source

The teaching repository gives the curve and the optimal statistic as exercises, and
`SKAO` describes the signal structure and the detection strategy. Neither derives the
Hellings-Downs function from the antenna pattern of a pulsar-Earth baseline, treats
anisotropic backgrounds quantitatively, gives the alternative-polarization angular
patterns, or develops the cosmic-variance limit. Current amplitude measurements are
not quoted here, since they move with each data release.

## Source

NANOGrav, `pulsar_timing_school`, https://github.com/nanograv/pulsar_timing_school,
`materials/cit-busyweek/day4` and `materials/pulsar_data_analysis`. The curve as
stated there cites Lee, Jenet & Price (2008), *ApJ* **684**, 1304, Eq. (A30); the
result originates with Hellings, R. W. and Downs, G. S. (1983), *ApJ* **265**, L39.

Shannon, R. M. *et al.* (2026). "The SKAO Pulsar Timing Array." arXiv:2607.03059v1,
in *Advancing Astrophysics with the SKA II*. Open access.
