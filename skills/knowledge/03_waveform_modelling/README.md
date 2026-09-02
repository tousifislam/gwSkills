# Layer 03: Waveform modelling

Thirty-five knowledge files, 144 checks, all passing. Anchored on the LISA Consortium
Waveform Working Group white paper, arXiv:2311.01300v3, with the modern
effective-one-body, phenomenological, surrogate and Backwards One Body literatures
carrying the rest.

**Four modelling approaches are now covered.** Six files on the effective-one-body side,
seven on the phenomenological side, six on surrogates, three on Backwards One Body, and
`modelling_approach_domains.md` above them. They fail differently, which is the practical
reason to run more than one:

| | inside the calibration set | outside it |
|---|---|---|
| **surrogate** | best available, at the simulation error floor | undefined, and the failure is not graceful |
| **EOB** | very good | degrades towards an exact limit |
| **Phenom** | very good | an ansatz with no physical content |
| **BOB** | comparable, with nothing fitted | **no calibration region to leave** |

This layer answers a different kind of question from layers 01 and 02. Those
derive physics. This one carries the **engineering judgement that connects a
waveform model to an analysis**: how accurate a model has to be, what an
inaccurate one costs, which formalism applies where, and why LISA cannot be
treated as a scaled-up ground-based problem.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `waveform_accuracy_requirements.md` | LWG 3.2 | Quoting one accuracy number for all LISA sources |
| `fitting_factor_and_detection_rate.md` | LWG 3.2.1, Eq. (6) | Reading a high fitting factor as evidence of an accurate model |
| `modelling_approach_domains.md` | LWG 4, Fig. 2 | Treating PN and PM as the same expansion |
| `lisa_analysis_regime.md` | LWG 3.1, Eq. (5) | Scaling ground-based analysis practice to LISA |
| `effective_one_body_foundations.md` | BD IV, V, (4.22)-(5.6) | Assuming EOB adds physics rather than resumming it |
| `eob_waveform_models.md` | RB, RIE | Trusting `GetApproximantFromString` without round-tripping |
| `post_minkowskian_eob_waveforms.md` | BMPP | Assuming scattering data cannot calibrate a bound-orbit model |
| `seobnrv5_construction.md` | PBEK, KBE | Quoting the `(2,2)` accuracy for a higher-mode analysis |
| `self_force_information_in_eob.md` | vdM, LBvdM, AGNB | Treating mass ratio as a partition between formalisms |
| `resummation_and_the_logarithm_trap.md` | NCG (6), (7) | Padeing a series with its logarithms frozen |
| `equatorial_asymmetry_and_the_recoil.md` | EBEFP, A25 | Quoting a recoil from a model that imposes the mode-symmetry relation |
| `eccentric_eob_and_generic_orbits.md` | AGB, FvdMB | Carrying a quasi-circular accuracy figure into an eccentric analysis |
| `eob_beyond_general_relativity.md` | JPB | Modifying the QNM spectrum while keeping the GR remnant fit |
| `reduced_basis_and_the_greedy_algorithm.md` | TV | Assuming a basis that fits also interpolates |
| `empirical_interpolation_and_reduced_order_quadrature.md` | TV, TV21 | Assuming the EIM nodes are well conditioned because they are invertible |
| `hp_greedy_and_local_reduced_bases.md` | C22, C23 | Reading a leaf's greedy residual as the model error at depth |
| `the_parametric_fit_is_the_remaining_free_choice.md` | B21, TV21b | Quoting a fit residual as the waveform error |
| `phenomenological_construction.md` | PHF, GCH, LKF | Treating a Phenom accuracy figure as a property of the model |
| `stationary_phase_and_the_time_domain_families.md` | EBH | Assuming the two Phenom families share a mode set |
| `multibanding_and_the_phase_curvature.md` | GHMB | Setting the interpolation budget from the model's accuracy |
| `ringdown_mode_mixing.md` | GCH, RHB | Fitting the spherical (3,2) ringdown with one frequency |
| `twisting_up_and_its_limits.md` | PGC, HCT, THL | Reading a large inertial (2,1) as intrinsic |
| `tidal_phase_and_the_love_number.md` | ADB, CRJ, ARC | Dismissing the tidal term because it is 5PN |
| `eccentric_phenom_models.md` | PRG, PRB | Quoting an eccentricity without its reference frequency |
| `surrogates_and_the_numerical_relativity_error_floor.md` | BFG, VFS | Validating a surrogate with a default `match` call |
| `the_dimensionality_wall_in_surrogate_training.md` | VFS, BFS | Assuming a bigger catalogue fixes the coverage |
| `hybridisation_and_the_length_of_a_simulation.md` | VFS, YMV | Reading a hybrid surrogate's mismatch as an NR comparison |
| `perturbation_theory_calibrated_to_numerical_relativity.md` | IFH, RFK | Mixing `m1` and `M` durations |
| `remnant_surrogates.md` | VGS, DMS | Using a remnant prediction without its uncertainty |
| `eccentric_surrogates_and_the_radial_phase.md` | NRF, IVL | Comparing eccentricities without their reference times |
| `eccentric_inspiral_matched_to_a_circular_merger.md` | H18, P25 | Using it where the binary has not circularised |
| `surrogates_for_exotic_compact_objects.md` | L24 | Reading a good exotic fit as evidence against a black hole |
| `backwards_one_body.md` | McW (4), (6), (7) | Using `sech^(1/2)` with BOB's `gamma` |
| `bob_validation_and_the_superkick_disagreement.md` | KBM, MZS, MME | Quoting a BOB result without its flavour |
| `the_direct_wave_and_what_bob_explains.md` | KBM 2026 | Treating the post-merger signal as a mode sum plus noise |

## Four results from the modern EOB literature

**Freezing a logarithm before you Pade it costs a factor of three.** EOB potentials are
polynomials in `u = 1/r` whose coefficients are linear in `log u`. The standard
procedure treats `log u` as a constant, builds the Pade, and substitutes it back. The
result is **rational in `log u`**, so re-expanding it produces `log^2`, `log^3` and an
infinite tail. Both procedures reproduce the input series exactly through the order they
were built from, and differ at the **first order beyond it**, which is the only regime a
resummation exists to supply. Fixing it moved `TEOBResumS-Dali`'s median unfaithfulness
from `1.06e-3` to `3.09e-4` with no new physics, no new calibration parameters and no
new simulations.

**A model that imposes `h_{l,-m} = (-1)^l conj(h_lm)` predicts exactly zero out-of-plane
recoil.** Not approximately: `P_z / E = 7.6e-17` by direct summation of spin-weighted
harmonics, because the relation makes the flux symmetric about the equator and the
integrand odd. The response to breaking it is **linear**, so the recoil is the most
sensitive probe of the one thing such models cannot produce. Computing the asymmetric
modes honestly took `SEOBNRv5PHM`'s median recoil error from **`70 %` to `1 %`** while
the unfaithfulness improved by at most a factor of two.

**Higher modes, not the quadrupole, limit `SEOBNRv5HM`.** Below `1e-3` unfaithfulness:
`90 %` of cases for `(2,2)` alone, `49 %` with all modes to `l = 5`. As failure rates
that is `10 %` against `51 %`, a factor of `5.1`. And the generational gain from
`v4HM` at that threshold is `1.9` in failure rate, not the `9.8` the raw percentages
suggest.

**The remnant moves the ringdown ten to a hundred times more than a modified spectrum
does.** A Kerr quasi-normal frequency is `f(chi)/M_f`, so the remnant mass enters with
**unit gain** by dimensions, against `0.56` for the spin. A beyond-GR ringdown test that
modifies the spectrum but keeps general relativity's remnant fit misses the dominant
channel entirely.

## Four results from the phenomenological literature

**A rotation cannot change `ell`.** The Wigner matrices that twist a co-precessing
waveform into the inertial frame are block diagonal in `ell` and unitary within each
block, to `1e-14`. So `IMRPhenomXP`, which twists up only the co-precessing `(2,2)`,
**can never produce inertial `ell = 3`**, at any opening angle or calibration quality.
And a co-precessing `(2,2)` at an opening angle of `0.7 rad` puts **`32 %` of its power
into the inertial `(2,1)`**: most of a precessing binary's `(2,1)` is geometry, not
intrinsic emission. The rotation does break the equatorial-symmetry relation in the
inertial frame, but the recoil needs the co-precessing kind, which an aligned-spin input
does not have. That is exactly what `PhenomXO4a` and `PhenomXPNR` add.

**The spherical `(3,2)` ringdown channel is mostly leaked `(2,2)`.** Ringdown modes are
spheroidal and the data are spherical, so at a remnant spin of `0.69` the `(2,2)`
spheroidal carries `6.9 %` of its amplitude in the `l = 3` channel, and contamination
equals signal at `A22/A32 = 14.4`. Measured with `IMRPhenomXHM`, the ratio runs `22` to
`49`, so the channel is **`1.5` to `3.4` times more contamination than signal**. At zero
spin the mixing is exactly zero; only modes sharing `m` mix, which is why `(3,3)` and
`(4,4)` are clean and only `(3,2)` needs the treatment.

**The multibanding grid thins as `f^(11/6)`.** From an interpolation-error budget,
`h ~ sqrt(8 eps / |Psi''|)` with `Psi'' ~ f^(-11/3)`, the spacing at `1000 Hz` exceeds
that at `20 Hz` by `1302.5`, exactly `(1000/20)^(11/6)`. A `32`-second uniform grid needs
`31360` points and the adapted grid `650`, a **speedup of `48`** at a `1e-4` radian
budget, which is `1e-8` in mismatch and therefore never the limiting error. The point
count goes as `f_low^(-5/6)`, so **extending a search downward in frequency costs less
than proportionally**.

**A 5PN effect is measurable because its coefficient is `7800`.** At `1000 Hz` for a
binary neutron star `x^5 = 2.5e-5`, so a natural-size 5PN coefficient would be invisible.
`(39/2) Lambda_tilde` for `Lambda_tilde = 400` is `7800`, giving a `20 %` phase
correction at the band edge and **`0.92` radians accumulated** from `20` to `1000 Hz`.

## The stationary phase approximation, in hertz

`eps = fdot/f^2` reaches `0.1` at:

| `Mc` | `1.2` | `10` | `30` | `60` | `100 M_sun` |
|---|---|---|---|---|---|
| `eps = 0.1` at | `1156 Hz` | `139` | `46` | `23` | `14` |

**For a binary neutron star the approximation is excellent across the band; for a heavy
binary it has broken down before the signal enters it.** At `Mc = 60 M_sun` and `100 Hz`
there is half a cycle left to coalescence. That is the quantitative case for the
time-domain family, and it is derived rather than quoted.

## Two results from the Backwards One Body literature

**Run the light-ring congruence backwards and the merger falls out with nothing fitted.**
Layer 04 gives the quasinormal modes as the light ring; the effective-one-body picture
puts the amplitude peak at the perturber crossing it. BOB's answer to how both can be
true is that they are the same null congruence at different times, and following it back
to where it converges gives

```
A = A_p sech[gamma (t - t_p)]
```

with `gamma`, `Omega_QNM` from the remnant and everything else from continuity with the
inspiral. **No parameter is fitted to numerical relativity**, against `442` simulations
for `SEOBNRv5HM` and `1528` for `NRSur7dq4`. **Two factors of two hide in it.** The
standard empty-space transport law would give `sech^(1/2)`, which at the same `gamma` is
a ringdown of `20.8 M` instead of `10.4 M` **[verified]**. And `gamma` is the quasinormal
damping rate, which is **half** layer 04's Lyapunov exponent: `omega_I/(lambda/2)`
converges to `0.999` by `l = 20` **[verified]**. Getting one right and the other wrong is
a factor of two in the ringdown.

**The exponent on `Omega` records which quantity carries the `sech`.** Assigning it to
`psi_4` integrates to `Omega^4 = C + k tanh`, and assigning it to the news gives
`Omega^2` **[verified]** symbolically. Those are different models, not two descriptions of
one, which matters because the 2025 validation finds the news is where the ansatz works
best.

**And a sum of quasinormal modes is not the whole merger.** Layer 04 records that the
modes are not a complete set, so a residual must exist. Rational filtering shows BOB
captures exactly that residual, the **direct wave**, which is why it beats a mode sum near
the peak and agrees with it late. The direct wave's frequency is **uncorrelated with the
remnant's horizon frequency** and tracks the news frequency at peak news amplitude:
it remembers the source, not the remnant.

**One disagreement is recorded and not adjudicated.** Ma et al. (2021) find BOB fails for
the current quadrupole of superkick systems; Kankani et al. (2025) find it does not, and
say the earlier study "was not actually implementing BOB as it has been defined". This
repository has not checked either.

## Three results from the surrogate literature

**A surrogate at the simulation error floor cannot be improved by modelling.** Every
surrogate paper claims errors "comparable to the numerical error of the NR code", and
that is a saturation statement, not an accuracy one. Against layer 10's SXS truncation
mismatch of `1e-4`, the newest eccentric surrogate has a **median of `2e-5` and a maximum
of `5e-4`**: it straddles the floor. The consequence spans three layers: `2e-5` is
**`85` times below** the default `pycbc.filter.match` floor of `1.7e-3`, and below the
sub-sample floor of `2.3e-5` too, so **the best surrogates' quoted accuracy cannot be
reproduced with a default `match` call at all**.

**Fifteen hundred simulations in seven dimensions is `2.85` points per dimension.**

| | simulations | dimensions | points/dim |
|---|---|---|---|
| `NRHybSur3dq8` | `104` | `3` | **`4.70`** |
| `NRSur7dq4` | `1528` | `7` | **`2.85`** |

Reaching the 3-dimensional density in seven would take **`50864` simulations**, `33`
times the largest catalogue ever built. So the box was shrunk instead: the
3-dimensional aligned-spin model reaches `q <= 8` on a quarter of the simulations that
the 7-dimensional one spends to reach `q <= 4`. **The dimension, not the physics, sets
the reach**, and it is why no surrogate is both eccentric and precessing.

**Below `51 M_sun` most of an NR surrogate is not numerical relativity.** Twenty orbits
of simulation covers the `20 Hz` band only above `51 M_sun` **[verified]**. At
`NRHybSur3dq8`'s stated lower limit of `2.25 M_sun` the signal has `3637` orbits, so
numerical relativity supplies **`0.55 %` of the waveform** and the rest is hybridized
post-Newtonian and effective-one-body. The quoted mismatch is against the model's own
hybrids, so the hybridization error is not inside it.

## Two more worth the click

**The BHPT-to-NR calibration is a change of mass unit.** Point-particle perturbation
theory reproduces numerical relativity down to `q = 2.5` after one amplitude factor per
mode and one shared time rescaling `beta`. The sources plot `beta` against
`1/(1 + 1/q)`, which is `m1/M` and spans `0.750` to `0.909` over `q = 3` to `10`
**[verified]**, exactly the fitted range. Perturbation theory works in units of the
primary; the dynamics is governed by the total mass. **At `q = 2.5` the symmetric mass
ratio is `82 %` of its maximum**, so nothing is converging there and the unit change is
doing the work.

**Changing what you parameterise by bought a factor of `50`.** Eccentric waveforms do not
compress in time, because eccentric dephasing destroys the smoothness reduced-basis
methods need. Parameterising the inspiral in the **radial phase** instead took the median
mismatch from `1e-3` to `2e-5` with no new simulations. Reduced-basis compression is a
statement about smoothness in the chosen coordinates, and the choice is usually made
implicitly.

## The criteria, in one place

```
single source        1 - M  <~  1 / SNR^2
population of N_s    1 - M  <~  1 / ( N_s SNR^2 )
detection rate       scales as F^3
```

For MBHBs, `O(10)` sources at `O(1000)` SNR gives a mismatch target of `1e-7`.
**[verified]** But `LWG` says plainly that these thresholds "are likely to be much
too conservative for many applications", and that requirements must be established
per science goal. At the other end, **2PN waveforms already suffice for 90 percent
of LISA-relevant stellar-origin black hole binaries.** The spread is four orders of
magnitude, and a single number for "LISA waveform accuracy" does not exist.

## The bridge

`effective_one_body_foundations.md` is the join this repository was missing. Layer
02 ends with a PN series that visibly fails near merger, and layer 04 begins with a
settled Kerr remnant; EOB spans them. **[verified]**: solving the effective metric
`A(u) = 1 - 2u + 2 nu u^3` gives a finite ISCO at every mass ratio, including
`nu = 0.25` where `skills/knowledge/02_binary_dynamics/orbital_stability_criterion.md`
shows the 3PN criterion finds no ISCO at all.

And the reason is not what it looks like. At the equal-mass ISCO the EOB
deformation is **0.76 percent** of the leading term while the PN 3PN term is
**16 percent** and *growing* with order. **EOB wins by solving a finite function
exactly, not by having a bigger correction.**

## Three results worth the click

**The MBHB requirement is below what a standard match calculation can measure.**
Putting `LWG` Sec. 3.2.2 beside the discrete time-grid floor from
`skills/knowledge/07_detection_and_inference/mismatch_in_practice.md`, the time-grid floor: the `1e-7` target is **17,000
times below** the default `pycbc.filter.match` floor of `1.7e-3`, and still **227
times below** the `2.3e-5` floor that sub-sample interpolation reaches. **[verified]**
Neither source states this; it follows from putting them side by side. A claim to
have met the MBHB requirement using a default `match` call is measuring the time
grid, not the waveform.

**A phase error converts to a mismatch as `delta_phi^2 / 24`.** `LWG` draws its
applicability figure in cumulative phase error and states its requirements in
mismatch, without connecting the two. Derived and verified here. Applying it to the
figure's own contours: `pi/4` is a mismatch of `2.6e-2` and `pi/16` is `1.6e-3`,
which support SNRs of only about **6 and 25**. Those contours describe modest-SNR
accuracy, not the regime the MBHB requirement lives in.

**A high fitting factor is compatible with a large parameter bias, and often
causes it.** The fitting factor maximizes over the model's full parameter vector,
so a model can recover a signal well at *wrong* parameters. Use the match at fixed
parameters to judge accuracy and the fitting factor to judge detectability; they
are different questions with requirements orders of magnitude apart.

## A note on the source

This is a **review**, not a primary source, and it is used for what a review does
best: criteria, taxonomy, and the statement of what makes the problem structurally
different. It is roughly 140 pages with over 100 contributors, and this layer
deliberately covers only Secs. 3 and the introduction to 4. The state of each
modelling approach, waveform acceleration, beyond-GR modelling and the LISA source
classes are all named in `references/sources.md` as not yet covered.

`LWG` sets no final requirements, and says so repeatedly. **Nothing in this layer
should be read as a LISA requirement.**

## Boundary

No quasi-normal modes or post-merger physics (LWG 4.4, layer 04). No LISA response
or time-delay interferometry, which `LWG` does not cover and which layer 06 will
need. `skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md` in this repository is explicitly the long-wavelength
ground-based case and does not apply to LISA.
