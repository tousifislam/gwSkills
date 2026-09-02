# Layer 02: Binary dynamics

Twenty-seven knowledge files, 125 checks, all passing. This layer takes the waveform and
the wave energy from layer 01 and produces the inspiral: how fast a binary loses
energy, how its orbit shrinks, how eccentricity decays, and what an observer at an
arbitrary inclination sees.

## What this layer adds to layer 01

Layer 01 stops at the waveform. It contains no luminosity, no chirp mass, no
orbital decay and no inclination dependence, and says so explicitly in each file's
`Boundary of this source` section. This layer supplies exactly those, and closes
two items that `gw-conventions-crosswalk` had left open:

- **The chirp mass frame.** `M_c^detector = (1+z) M_c^source`, and the degeneracy
  is exact at leading order. See `chirp_mass.md`.
- **The inclination dependence of `h+` and `hx`**, which layer 01 could not give
  because Flanagan & Hughes evaluates the waveform only on the orbital axis.

## The join

The most important single result here is not a formula, it is a derivation. The
factor of `1/5` in the Einstein quadrupole luminosity is obtained by integrating
the Isaacson effective stress-energy tensor of layer 01 over a sphere, using the
quadrupole waveform of layer 01 and the idempotence of the TT projector:

```
F = INT r^2 T^GW,eff_tr dOmega = (1/5) < Q'''_ij Q'''_ij >     verified to 2e-13
```

No new physical input. That is what the layer structure is for.

## Files, in dependency order

| File | Source equations | Exists to prevent |
|---|---|---|
| `quadrupole_luminosity.md` | B (4), (5), (6) | Using the raw second moment `I_ij` where the trace-free `Q_ij` is required |
| `circular_binary_flux.md` | B (5), (11a), (11b), (31b) | Reading `Omega` as the GW frequency, a factor of 10 in the flux |
| `chirp_mass.md` | B (12) | Mixing detector-frame and source-frame masses |
| `inclination_and_polarization_amplitudes.md` | derived | Using the on-axis amplitude for a general source |
| `circular_orbital_decay.md` | B (11a), (12) | Trusting the Newtonian `df/dt` as a template |
| `peters_mathews_enhancement.md` | B (12), (548a) | Ignoring `f(e)`, which is 11.9 for Hulse-Taylor |
| `eccentricity_evolution.md` | B (6), (11b), (13), (14) | Assuming eccentricity is always negligible |

### Post-Newtonian structure

The files above are Newtonian order. These carry the structural facts about the PN
series itself: what the order counting means, and the effects whose formal order is
a poor guide to their size.

| File | Source | Exists to prevent |
|---|---|---|
| `pn_order_counting.md` | B 1.2 | Quoting one PN order for "the waveform" without saying which series |
| `effacement_and_tidal_effects.md` | B 1.1.3, (17)-(31) | Reading "effaced at 5PN" as "negligible" |
| `tails_and_hereditary_integrals.md` | B 2.4.2, (192)-(198) | Evaluating a waveform from instantaneous orbital elements |
| `nonlinear_memory.md` | B 2.4.4 | Ranking the memory by its 2.5PN label |
| `quasi_keplerian_eccentricities.md` | B 3.5.2, (532)-(548a) | Quoting an eccentricity without its definition and coordinates |
| `spin_supplementary_conditions.md` | B 3.6, (576)-(617) | Treating a spin vector as convention free |
| `regularization_and_ambiguity_parameters.md` | B 3.1 | Assuming a high-order PN coefficient is method independent |
| `taylor_approximants.md` | BIOPS III, B 3.4.4 | Assuming two 3.5PN waveforms agree because both are 3.5PN |
| `spherical_harmonic_modes.md` | B 3.4.5, (183)-(490) | Confusing `l+m` parity with `m` parity |
| `innermost_circular_orbit.md` | B 3.3.1, (394)-(397) | Using "ICO" and "ISCO" interchangeably |
| `circular_orbit_energy_and_flux.md` | B (377), (483) | Truncating E and F at different effective orders |
| `orbital_stability_criterion.md` | B 3.3.2, (402)-(423) | Quoting the 3PN stability criterion for comparable masses |
| `first_law_and_self_force_comparison.md` | B 3.3.3, 3.3.4 | Reading the PN/self-force agreement as a same-method check |
| `multipolar_post_minkowskian_construction.md` | B 2.1.3, 2.2.1 | Treating the PN logarithms as removable |
| `spin_orbit_and_spin_spin.md` | B 3.6.4, 3.6.5, (614) | Using the carrier phase as the physical phase when precessing |
| `post_adiabatic_hereditary_integrals.md` | B 3.4.2, (459)-(461) | Evaluating tails adiabatically in a 4PN calculation |
| `orbital_precession_and_the_carrier_phase.md` | B 3.6.3, (593)-(604) | Building an inertial frame on L instead of J |

## Checks

| Script | Checks | Covers |
|---|---|---|
| `check_quadrupole_luminosity.py` | 7 | the sphere integral giving `1/5`, the three forms of the circular flux |
| `check_orbital_decay.py` | 11 | `da/dt`, `df/dt`, the `f^(-8/3)` law, `t_c`, the redshift degeneracy |
| `check_eccentric_orbits.py` | 11 | `f(e)`, `<dJ/dt>`, Peters' rates and `a(e)`, Hulse-Taylor |
| `check_inclination.py` | 11 | the two angular factors, the limits, the phase relation |
| `check_pn_structure.py` | 17 | tidal magnitudes, tail convergence, memory, eccentricity and spin conventions |
| `check_taylor_approximants.py` | 12 | the SPA transfer rule, T1/T4 equivalence and pole structure, measured dephasing |
| `check_spherical_modes.py` | 11 | the weight -2 harmonics, mode normalization and symmetries, the test-mass ISCO |
| `check_spin_contributions.py` | 9 | the adiabatic parameter, spin combinations, the carrier-phase trap |
| `check_precession.py` | 9 | the Euler-angle system, the O(S^2) residual, frame conventions |
| `check_energy_and_flux.py` | 13 | the exact test-mass energy limit, the tail structure of the flux, the 3PN stability failure |

Run them with `python run_checks.py` from the repository root.

**Nothing in this layer is transcribed.** Every equation is derived from layer 01
and verified, then cross-checked against Blanchet's open statement of the same
result. The agreements are recorded in `references/sources.md`, and they run from
`2e-16` to `3e-10`.

The eccentric checks average over an exact Keplerian ellipse using closed-form
third derivatives of the quadrupole. The integrands are smooth and periodic in
eccentric anomaly, so the uniform trapezoid rule converges spectrally: 256 nodes
reaches machine precision, where a 4000-node Gauss-Legendre rule does not.

## Three results worth the click

**The Hulse-Taylor orbital decay comes out with no free parameters.** Feeding
`m1 = 1.4414`, `m2 = 1.3867` solar masses, `P = 27906.98 s` and `e = 0.6171` into
the leading-order formula gives `<dP/dt> = -2.40e-12`, the measured value. Without
the eccentricity enhancement factor `f(0.6171) = 11.9` it would be wrong by an
order of magnitude, so the factor is not a refinement.

**Flanagan & Hughes Eq. (4.43) already contains the chirp mass.** `mu M^(2/3) =
M_c^(5/3)` exactly, so the layer 01 amplitude is `4 M_c^(5/3) Omega^(2/3)/r`. The
paper never names it. This is the hinge on which layer 02 attaches.

**`Phi = phi - alpha` is not a definition, it is an `O(S^2)` result.** Adding the
Euler-angle equations for `alpha` and `Phi` leaves
`varpi sin(Phi) tan(iota/2)`, **[verified]**, and both `varpi` and `sin(iota)` are
first order in spin, so the leftover is second order. That is why the carrier phase
works at all, and why it stops working for strongly precessing systems.

**The adiabatic approximation is exactly good enough for 3.5PN and not for 4PN.**
The tail enters the moments at 1.5PN and the first post-adiabatic correction is
2.5PN relative, so it lands at **4PN**. The controlling parameter is
`xi = Omegadot/Omega^2 = (96/5) nu x^(5/2)`, **[verified]**, which is the *same*
ratio `circular_orbital_decay.md` uses to say the inspiral is adiabatic, up to a
factor of `3/2`. One number, two uses, and it reaches `5e-2` near the ISCO.

**At 3PN the stability criterion says an equal-mass binary has no last stable
orbit.** `C_0 > 0` for all `x` once `nu > nu_c`, and **[verified]**
`nu_c = 0.1834` against Blanchet's quoted `0.183`. Equal-mass binaries
demonstrably do plunge, so this is the truncated series failing, not physics, and
it fails at 3PN where 2PN was fine. Meanwhile the 4PN **energy** series reduces
**exactly**, term by term, to the Schwarzschild test-mass result. Same review,
same order, opposite verdicts: which quantity you ask for decides whether the
series is trustworthy.

**Blanchet's mode normalization closes the loop back to layer 01.** Setting
`H^22 = 1` in `B` Eq. (490) and summing the `(2, +-2)` modes reproduces the
inclination amplitudes derived in `inclination_and_polarization_amplitudes.md`
exactly, at every inclination. Two independent routes from the quadrupole formula
to the same numbers.

**Six waveform families carry identical PN information and disagree by two
gravitational-wave cycles.** At 3.5PN a binary neutron star accumulates ~10,100 rad
from 40 Hz, and TaylorT1 and TaylorT4 differ by **11.9 rad**. They differ in one
thing only: whether the ratio `F/E'` is re-expanded. Measured mismatches reach
`3.7e-2`, so **the approximant choice alone exceeds the `1/SNR^2` systematic
threshold above about SNR 20**.

**The time-domain and frequency-domain phase coefficients are different numbers,
related by `C_k = 8 a_k / (8 - k)`.** Derived here and verified against all nine
printed TaylorF2 coefficients. The 1PN coefficient is `3715/1008` in the time
domain and `3715/756` in the frequency domain. There is no single rescaling: the
factor is `4/3` at 1PN and `8/5` at 1.5PN, and the rule is singular at 4PN where
logarithms appear.

**Formal PN order is a bad guide to magnitude, in both directions.** Tidal effects
enter at 5PN yet are an **11 percent correction to the flux** at neutron-star
merger, because `Lambda ~ 1000` beats the `x^5 ~ 7.6e-5` suppression. The
non-linear memory originates at 2.5PN yet **contributes at Newtonian order** in the
waveform. Both are verified here. "Effaced" means "high order", not "negligible".

**Peters' exponents are not round numbers.** `a(e) ~ e^(12/19) (1 + 121e^2/304)^(870/2299)
/ (1-e^2)`. A derivation that produces `2/3` and `3/8` has gone wrong, and
`check_eccentric_orbits.py` asserts the difference.

## Boundary of this layer

Everything here is **Newtonian order, non-spinning, point-mass, secular**. In
particular there is no post-Newtonian correction, no spin-orbit or spin-spin term,
no tidal contribution, no harmonic decomposition of eccentric emission, and no
effective-one-body resummation. `references/sources.md` names where each of those
comes from.

For the PN phasing that a real template uses, see `skills/knowledge/02_binary_dynamics/taylor_approximants.md` in
this repository.

## Sources

Anchored on **Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528**, which is
open access. Peters & Mathews (1963) and Peters (1964) are cited for priority
only; both are behind a paywall and **no content is constructed from them**. See
`references/sources.md` for the full accounting.
