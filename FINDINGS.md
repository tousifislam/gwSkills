# Findings

Selected results from the knowledge, ideas, pitfalls and software trees, each with the file that derives and checks it.

## Corrections on record

Four errors in these files were corrected in the open rather than edited away. A file
concluded, from setting a coefficient to `1`, that a non-spinning black hole can never
tidally disrupt a neutron star, and its Assumptions section stated that a calibrated value
would not change the sign. Both were false: the threshold is `3.58`, not `0.95`, and the
file opens with the correction at v0.2.0. A second file called a search formalism
"not established" when it had been established and quantified at `4` to `7`. A third claimed a
pulsar three times faster beats one ten times closer, which is `9` against `10`; the check
caught it and the prose was corrected, not the assertion. A fourth number was drafted at
`30` and committed at `18.6` because the committed check disagreed with a scratch run.
`REFERENCES.md` records twelve discrepancies found in published text.

Neutron-star black-hole disruption: light requires tidal disruption outside the innermost
stable circular orbit, `q < (C_t/(C r_ISCO))^(3/2)`. Version 0.1.0 set the tidal-radius
coefficient `C_t` to one, obtained `q_max(0) = 0.95`, and concluded that a non-spinning
black hole never disrupts a neutron star. The fluid Roche value `C_t = 2.42` gives
`q_max(0) = 3.58`, a factor of `3.77` and the opposite conclusion. The corrected numbers
sit `15` to `20 %` below an independent mass-shedding condition. The error was caught on
ingesting a review that states the qualitative answer.
[`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`]

Flanagan & Hughes Eq. (4.23) is printed wrong in the journal version and arXiv v1 and v2:
it has the transverse projection only and omits the `-(1/2) P_kl P_ij` trace removal, so
the result is not a TT metric perturbation. arXiv v3 corrects it. The paper's worked
example in Sec. 4.4 evaluates on the orbital axis, where the omitted term vanishes
identically; off axis the spurious trace reaches exactly the magnitude of the waveform.
The DOI resolves to the uncorrected version.
[`skills/knowledge/01_fundamentals/tt_projection_operator.md`]

Anderson, Brady, Creighton & Flanagan (2001) Eq. (B13), the reference LALSuite cites for
its detector response, prints the WGS-84 local radius with `cos(phi)` where it needs
`cos^2(phi)`, a 1000 km error. The two forms agree exactly at the equator and the poles
and diverge in between. The squared form reproduces `lal`'s stored detector locations to a
centimetre; the printed form does not.
[`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`]

Einstein Telescope's sky-averaged response is `3/20`, not `1/5`. Its arms open at 60
degrees and `<F+^2> = sin^2(zeta)/5`, so the familiar `1/5` overestimates by 33 percent.
[`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`]

## Mismatch and waveform accuracy

The same physical error gives mismatches a factor of `18.6` apart at different total
masses. A `0.5` radian phase error tapered over the last two gravitational-wave cycles
before peak, applied to `IMRPhenomD` against itself with an aLIGO noise curve, gives
`6.7e-4` at `10` solar masses and `1.25e-2` at `160`. Merger errors are hidden at low
mass, where the signal-to-noise ratio comes from the long inspiral, and exposed at high
mass. The `10` solar mass row is below the `1.7e-3` discrete-grid floor of a default
`match` call. A model validated at one total mass is not validated at another.
[`skills/pitfalls/waveform_modeling/mismatch_depends_on_mass_and_psd.md`]

A mismatch below about `1e-3` may be measuring the time grid. `pycbc.filter.match`
aligns waveforms only on the discrete sample grid by default, which leaves a floor of
`1.7e-3` at half-sample offset. Sub-sample interpolation
reduces it by a factor of 75. Accuracy claims at the `1e-4` level need that flag on.
[`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`]

The newest eccentric surrogate has a median mismatch of `2e-5` and a maximum of `5e-4`
against the layer 10 SXS truncation mismatch of `1e-4`, so it straddles the
numerical-relativity floor. Its median is `85` times below the default
`pycbc.filter.match` floor of `1.7e-3` from
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`, and below the
sub-sample floor of `2.3e-5`. Surrogate papers claim errors comparable to the
simulations', which is a saturation claim, not an accuracy claim.
[`skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md`]

The LISA massive-black-hole target of `1e-7` mismatch, from `1/(N_s SNR^2)`, is 17,000
times below the default `pycbc.filter.match` floor and 227 times below the sub-sample
floor, so a default `match` call cannot verify it. Neither the LISA waveform white paper
nor the matched-filtering literature states this.
[`skills/knowledge/03_waveform_modelling`]

The LISA accuracy requirement `1 - M < 1/(N_s rho^2)` gives `1.6e-3` for a loud event
today and `1e-7` for ten stacked massive black hole binaries. Numerical relativity at
`1e-4` is `16` times better than needed today and `1000` times worse than needed for
LISA. The ratio of the two requirements factorises exactly, to machine precision, into
signal-to-noise ratio squared times the number of stacked sources:

```
1.6e-3 / 1.0e-7  =  (1000/25)^2  x  10  =  16000
```

The gap therefore comes from the criterion scaling as `rho^-2`, not from the models. In
phase it is `31.6`, the square root of `1000`. Routes that act on `rho`, such as
marginalising over model error, address several problems at once.
[`skills/ideas/waveform_modelling/lisa_waveform_accuracy_gap.md`]

Systematic bias does not shrink with signal-to-noise ratio while the statistical width
goes as `1/rho`, so bias in standard deviations grows linearly: `1 sigma` at `25` is
`40 sigma` at `1000`. Stacking ten sources gives `126 sigma`, because noise averages as
`1/sqrt(N)` and a shared waveform error does not average. The crossover is
`rho ~ (1 - M)^(-1/2)`, which is `100` for the numerical-relativity floor, above today's
detections and an order of magnitude below LISA's.
[`skills/ideas/waveform_modelling/waveform_systematics_at_high_snr.md`]

Adding a model discrepancy in quadrature, `sigma_eff = sqrt(sigma^2 + b^2)`, tends to `b`
in the loud limit. A LISA source at `rho = 1000`, marginalised over an error that was
`1 sigma` at `rho = 25`, measures parameters as well as a source at `rho = 25` and stops
improving with loudness. Because `sigma_eff -> b`, each factor of improvement in the model
then gives the same factor on the error bar. Without marginalisation a better model only
shrinks an unseen bias.
[`skills/ideas/data_analysis/waveform_error_marginalization.md`]

Numerical relativity supplies `0.55 %` of an `NRHybSur3dq8` waveform at its stated lower
limit of `2.25 M_sun`, where the signal has `3637` orbits. Simulations are about twenty
orbits long, which covers the `20 Hz` band only above `51 M_sun`; the rest is hybridized
post-Newtonian and effective-one-body. The quoted mismatch is against the model's own
hybrids, so the hybridization error is outside it and largest where the NR fraction is
smallest.
[`skills/knowledge/03_waveform_modelling/hybridisation_and_the_length_of_a_simulation.md`]

Fixing the treatment of logarithms in EOB Pade resummation moved `TEOBResumS-Dali`'s
median unfaithfulness from `1.06e-3` to `3.09e-4`, with no new physics or calibration.
EOB potentials are polynomials in `u = 1/r` with coefficients linear in `log u`. The
standard procedure freezes `log u` as a constant, builds the Pade and substitutes back,
giving a result rational in `log u` whose re-expansion produces `log^2`, `log^3` and an
infinite tail. Both procedures reproduce the input series exactly through the order they
were built from and differ at the first order beyond it.
[`skills/knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md`]

At mass ratio one hundred neither numerical relativity nor self-force reaches the
accuracy target. Numerical-relativity cost scales as `(1+q)^3/q`, from the orbit count
going as `1/eta` and the Courant step as `1/(1+q)`: `q = 100` is `1288` times equal mass,
and `q = 10` to `q = 100` alone is `77`. Post-adiabatic self-force neglects `O(eps)`
radians, `1e-2` at `q = 100` against a requirement of `1.4e-3`, short by `7.1`. At the
ground-based requirement the self-force wall moves from `q ~ 707` to `q ~ 18` and the gap
closes, the wall moving by exactly the ratio of the two signal-to-noise ratios.
[`skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md`]

The EMRI phase is `eps^-1 [Phi_0 + eps Phi_1 + ...]`, so adiabatic order goes as
`eps^-1`, resonance crossings as `eps^-1/2` and post-adiabatic order as `eps^0`. At
`eps = 1e-5` that is `1e5`, `316` and `1` radian: transient resonances are three hundred
times larger than the post-adiabatic term that second-order self-force computes, yet are
handled by a cruder approximation. Post-adiabatic order clears the accuracy requirement by
`141`, so third order is unnecessary by two orders of magnitude.
[`skills/ideas/waveform_modelling/beyond_adiabatic_emri_dynamics.md`]

## Waveform structure and ringdown

The BOB light-ring congruence, followed back to where it converges, gives
`A = A_p sech[gamma(t - t_p)]`, with `gamma` and the asymptotic frequency from the
remnant and everything else from continuity. No parameter is fitted to numerical
relativity, against `442` simulations for `SEOBNRv5HM` and `1528` for `NRSur7dq4`. Two
factors of two enter: the empty-space transport law would give `sech^(1/2)`, a `20.8 M`
ringdown instead of `10.4 M`, and `gamma` is the damping rate, half the Lyapunov exponent
(`omega_I/(lambda/2)` converges to `0.999` by `l = 20`).
[`skills/knowledge/03_waveform_modelling/backwards_one_body.md`]

Quasinormal modes are not a complete set, so a residual beyond the mode sum must exist.
Rational filtering shows BOB captures that residual, the direct wave, which is why it beats
a mode sum near the peak and agrees with it late. The direct wave's frequency is
uncorrelated with the remnant's horizon frequency and tracks the news frequency at peak
amplitude. Part of what "adding overtones improves the fit" improves is therefore a component
that is not a mode.
[`skills/knowledge/03_waveform_modelling/the_direct_wave_and_what_bob_explains.md`]

QNMs are non-normalisable, since a mode decaying in time blows up in space: "it is in
general impossible to represent regular initial data on the spacetime as a sum of QNMs."
An N-overtone ringdown fit is therefore not a projection, and an improved fit from added
overtones is not a detection of them. [`skills/knowledge/04_black_holes`]

A single damped sinusoid fit to a two-mode ringdown (fundamental plus `0.7` of the first
overtone) recovers the frequency to `0.08 %` and the damping rate wrong by `34 %`, with a
residual of `5.8e-2` that is unremarkable at signal-to-noise ratio `17`. A remnant mass
from that fit would be right and a remnant spin badly wrong. The overtone damps in
`4.07 M` against the fundamental's `12.32 M`, so a two-mode fit starting at `t_0 = 20 M`
is conditioned `21` times worse than one at the peak, while a fit using the well-separated
`(3,3,0)` harmonic changes by `1.00` over the same range. A two-mode fit to data with no
overtone returns an overtone amplitude of `0.3` times the noise at every noise level, so
amplitudes below that are fitting artefacts. Adding a mode can never worsen a nested fit.
[`skills/knowledge/07_detection_and_inference/inverse_problems_and_non_uniqueness.md`]

At a remnant spin of `0.69`, `qnm` puts the `(2,2,1)` overtone `2.2 %` from the
fundamental in frequency and the `(3,3,0)` harmonic `58.5 %` away, a factor of `26` in
required signal-to-noise ratio. The `(3,3)` amplitude scales with mass asymmetry and
vanishes identically at equal mass, so the source's mass ratio decides which route fails.
The overtone frequencies are also the least robust, since the Kerr spectrum is unstable in
the overtones.
[`skills/ideas/fundamental_physics/black_hole_spectroscopy_programme.md`]

The spherical `(3,2)` ringdown channel is mostly leaked `(2,2)`. At a remnant spin of
`0.69` the `(2,2)` spheroidal mode carries `6.9 %` of its amplitude in the `l = 3`
channel, so contamination equals signal at `A22/A32 = 14.4`. `IMRPhenomXHM` gives ratios
of `22` to `49`, `1.5` to `3.4` times more contamination than signal. Mixing is exactly
zero at zero spin and occurs only between modes sharing `m`, which is why `(3,2)` alone
among the modelled modes needs the treatment.
[`skills/knowledge/03_waveform_modelling/ringdown_mode_mixing.md`]

Wigner rotations are block diagonal in `ell` and unitary within each block, to `1e-14`, so
a quadrupole-only precessing model can never produce an inertial `ell = 3`. At an opening
angle of `0.7 rad` a co-precessing `(2,2)` puts `32 %` of its power into the inertial
`(2,1)`, so most of a precessing binary's `(2,1)` is geometry. The rotation breaks the
equatorial-symmetry relation in the inertial frame, but the recoil needs a co-precessing
asymmetry, which an aligned-spin input lacks.
[`skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md`]

Filling negative-`m` modes by `h_{l,-m} = (-1)^l conj(h_lm)` gives zero out-of-plane
recoil, `P_z / E = 7.6e-17`, because the radiated flux is then symmetric about the equator
and the momentum integrand odd. This is why `SEOBNRv5PHM` had a `70 %` median recoil error
while accurate to a percent in mismatch; computing the asymmetric modes takes it to `1 %`.
[`skills/knowledge/03_waveform_modelling/equatorial_asymmetry_and_the_recoil.md`]

## Searches, detectors and localization

The spindown limit bounds continuous-wave strain from timing alone by assuming all of a
pulsar's slowdown is gravitational. From catalogue parameters it reproduces the published
`1.42e-24` for the Crab and `3.28e-24` for Vela. An upper limit above it carries no
information; one below it proves `E_gw/E_rot < (h_UL/h_sd)^2`, so beating it by a factor
of two shows less than `25 %` of the slowdown is gravitational. For the millisecond pulsar
J0437-4715 the limit corresponds to an ellipticity of `6.3e-9`, five orders of magnitude
below what a crust could sustain, because `h_sd` falls with the spindown rate.
[`skills/knowledge/07_detection_and_inference/continuous_waves_and_the_spindown_limit.md`]

Coherent integration gains as `T^(1/2)` and incoherent power summing as `T^(1/4)`, so
coherent four years equals semi-coherent sixteen. A coherent all-sky search needs `~T`
templates in frequency, `~T^2` in spindown and `~T^2` in sky position, giving `N ~ T^5`:
doubling the observation multiplies cost by `32` and sensitivity by `1.41`, and one day to
one year is a factor of `6.5e12` in templates. At fixed computing budget the sensitivity
falls as `T^(-19/4)`. The `T^(1/4)` exponent is shared with stochastic-background searches.
[`skills/knowledge/07_detection_and_inference/coherent_and_semicoherent_searches.md`]

Virgo's antenna response to GW170817, from `lal`'s stored geometry at the actual sky
position and time, was `|F| = 0.304` against `0.889` for Hanford; only `10 %` of the sky
is that bad for Virgo. Its non-detection shrank the map from `190` to `31 deg^2`, a factor
of `6.1`; that factor of `6` took the candidate host list from eight galaxies to one. Because
`F+^2 + Fx^2` is polarization independent, the inference needs no assumption about source
orientation.
[`skills/knowledge/11_multimessenger/sky_localization_and_the_informative_non_detection.md`]

The LISA galactic confusion foreground ends at `1.09` mHz, where sources per frequency bin
fall below one, independent of the noise curve. A four-year mission resolves `7.9` nHz,
and a gravitational-radiation-driven population thins as `f^(-8/3)`, so sources per bin go
as `f^(-11/3)`. Doubling the mission moves the boundary by `1.21`, from the `T^(-3/11)`
scaling, and a factor of `10` in the population normalisation moves it by only `1.87`.
[`skills/ideas/data_analysis/overlapping_lisa_sources.md`]

## Machine learning

A converged binary cross-entropy classifier has the same receiver operating
characteristic as a matched filter, because the class posterior is a strictly monotone
function of the likelihood ratio: `0.0` difference in false alarm rate and efficiency over
`4e5` realizations. A network can only beat matched filtering where the Gaussian-noise
assumption fails. The first mock data challenge found parity on Gaussian noise and a
factor of `1.4` in distance behind PyCBC on real O3 noise, `64 %` of the detectable volume.
[`skills/knowledge/12_machine_learning/learned_classifiers_and_the_likelihood_ratio.md`]

A one-second analysis window keeps 64 % of the signal-to-noise of a ten-second chirp, not
9 %, a sevenfold difference between duration and information fraction. Over half of the
concentration comes from the detector's rising low-frequency noise: with a flat spectrum
the same window keeps `30 %`. The window is therefore a secondary cause of the
machine-learning benchmark gap.
[`skills/knowledge/12_machine_learning/signal_duration_and_the_analysis_window.md`]

`DINGO-IS` reports a median sample efficiency of `10 %` over `42` events, two orders of
magnitude above standard samplers. Inverting `ESS/N = exp(-d^2)` gives a proposal offset
of `1.52 sigma` for the network and `2.63 sigma` for the samplers. The paper's `100x`
efficiency gain and `10x` reduction in log-evidence uncertainty are one statement, related
by `sigma_lnZ ~ 1/sqrt(ESS)`.
[`skills/knowledge/12_machine_learning/importance_sampling_and_the_sample_efficiency.md`]

A joint shift of the data and the coalescence time leaves the likelihood unchanged to
`1e-14`. A relative shift between detectors moves the source around a delay ring, and the
H1-L1 response ratio varies by a factor of `1.71` around one such ring, from `lal`'s
stored geometry. The timing half of the sky-shift symmetry is exact and the amplitude half
is approximate.
[`skills/knowledge/12_machine_learning/equivariance_and_the_pose_of_the_data.md`]

## Astrophysics and multimessenger

A hundred solar mass seed reaching a billion by redshift seven needs a ninety-five percent
Eddington duty cycle. Eddington growth e-folds in `45` Myr, so `16.1` e-foldings take
`725` Myr, against an age of `761` Myr at `z = 7` for Planck parameters, a margin of `36`
Myr. Lowering the seed by a factor of `10` costs only `2.3` more e-foldings, `104` Myr, a
seventh of the available time. Adjusting the seed cannot fix the tension; a modest
super-Eddington episode can.
[`skills/ideas/astrophysics/massive_black_hole_seeds.md`]

A globular cluster retains a non-spinning merger remnant only if the mass ratio exceeds
`0.84`, from solving `v(eta) = 50` km/s. The maximum non-spinning recoil is `175` km/s at
mass ratio `0.36`, which exceeds globular-cluster escape by `3.5`. Spin increases the
recoil, and the superkick exceeds every environment in the table including a massive
galaxy. Hierarchical growth needs a deeper potential, aligned spins or near-equal masses,
and the dynamical channel that supplies repeated mergers randomises spins.
[`skills/ideas/astrophysics/hierarchical_black_hole_growth.md`]

Blue and red kilonovae follow from one peak-time formula,
`sqrt(3 M kappa / 4 pi beta v c)`, at two opacities: a factor of `60` in opacity is `7.75`
in timescale, `0.77` days to `5.95`. Adiabatic expansion removes `2.5e-9` of the initial
thermal energy before transparency, so radioactive heating is required. GW170817's
ten-hour delay was `54 %` of the blue component's rise and `7 %` of the red's.
[`skills/knowledge/11_multimessenger/kilonova_timescales_and_the_opacity_split.md`]

Composing the luminosity and photosphere scalings gives
`T_eff ~ M^-0.163 v^-0.088 kappa^-0.413`: a factor of `30` in opacity moves the
temperature by `4.07` and two orders of magnitude in ejecta mass by only `2.11`. Colour
therefore measures composition. Metzger's Table 4 puts the disk wind in both the red and
blue rows, depending on whether the remnant collapsed promptly: a surviving neutron star
irradiates the outflow with neutrinos, raises the electron fraction and lowers the
opacity. A kilonova colour is thus an equation-of-state measurement with no waveform or
tidal deformability.
[`skills/knowledge/11_multimessenger/opacity_composition_and_the_kilonova_colour.md`]

Arnett's law with the `t^-1.3` r-process decay gives
`L_peak ~ M^0.35 v^0.65 kappa^-0.65`, all three exponents from composing the peak timescale
with the decay index. The mass dependence is weak because more ejecta also peaks later,
when heating has faded. Inverting, `M ~ L^2.86`: a factor of two in peak luminosity is a
factor of seven in inferred ejecta mass, and a factor of three is twenty-three.
[`skills/knowledge/11_multimessenger/r_process_heating_and_the_kilonova_luminosity.md`]

Foucart reports that leakage and two-moment neutrino schemes disagree by
`Delta Y_e ~ 0.1`, the full width of the blue/purple band (`0.25` to `0.35`, a width of
`0.10`) above the lanthanide threshold at `Y_e ~ 0.25`. Through the layer 11 opacity
ladder, `Y_e = 0.20` gives `kappa = 30` (red) and `Y_e = 0.30` gives `kappa = 3` (blue), a
factor of ten in opacity and `2.59` in colour temperature from the numerical method. The
closure choice changes the result by a few percent; omitting absorption dominates. The
spread is a lower bound, since oscillations are outside the compared equations.
[`skills/knowledge/10_numerical_relativity/neutrino_transport_and_the_electron_fraction.md`]

## Tests of gravity and cosmology

Feeding the measured masses, period and eccentricity of PSR B1913+16 into the
leading-order quadrupole result gives `<dP/dt> = -2.40e-12`, the observed value, with no
free parameters. The chain runs from the Isaacson stress tensor through the quadrupole
formula to an orbit average, with every link checked. Without the eccentricity enhancement
factor `f(0.6171) = 11.9` the prediction is an order of magnitude off.
[`skills/knowledge/02_binary_dynamics/peters_mathews_enhancement.md`]

The Hulse-Taylor orbital-decay test has sat at `0.3 %` since the 1990s because the
Galactic-acceleration and Shklovskii terms are both proportional to distance, so more
timing does not improve the subtraction. The Double Pulsar is ten times closer, with a
parallax of `735 +/- 60 pc`, and reaches `Pbdot_int/Pbdot_GR = 0.999963(63)`, `0.0063 %`,
a factor of `48` set by the distance. Both systems' periastron advances match the 1PN
formula to three figures, `4.227` against `4.2` and `16.903` against `16.9`.
[`skills/knowledge/09_tests_of_general_relativity/binary_pulsar_tests.md`]

The echo delay goes as `4M |ln epsilon|` and the tidal Love number as `1/|ln epsilon|`, so
going from `epsilon = 1e-10` to `1e-40` changes either observable by
`|ln 1e-40|/|ln 1e-10| = 4.00` exactly. The factor is the same logarithm in both, so the
two channels are not independent. A bound of `epsilon < 1e-20` is an `O(1)` quantity
measured to tens of percent. Tidal heating, where a horizon absorbs and a surface reflects,
is a candidate observable that depends on `epsilon` as a power.
[`skills/ideas/fundamental_physics/horizon_tests.md`]

A first-order phase transition at `T_*` gives
`f_0 = 1.65e-5 Hz x (f_*/H_*) x (T_*/100 GeV) x (g_*/100)^(1/6)`, so LISA's `1e-4` to
`1e-1` Hz maps to `60` GeV to `6e4` GeV, centred just above the electroweak scale, while
the QCD scale lands in the pulsar timing band. The degree-of-freedom count enters as
`g_*^(1/6)`, so a factor of `10` in it moves the frequency by `1.47`, less than a bin. The electroweak prediction at `1.65e-4` Hz sits `6.6` times inside
the galactic confusion boundary given above, so it is a foreground-separation problem.
[`skills/ideas/cosmology/phase_transitions.md`]

The decihertz band holds three science cases. Superradiance probes boson masses
`mu ~ 1/M`, so the unreached `1.3e-15` to `1.3e-12` eV range corresponds to the `1e2` to
`1e5` solar mass black holes no detector covers. A primordial `30 + 30` merger at `z = 30`
is redshifted to `3.2` Hz, below the ground-based band. Formation-channel eccentricity of
`0.60` at `10` mHz decays to `9e-4` by `10` Hz, `675` times smaller.
[`skills/ideas/fundamental_physics/ultralight_fields.md`,
`skills/ideas/cosmology/primordial_black_holes.md`,
`skills/ideas/astrophysics/dense_cluster_dynamics.md`]
