---
id: formation-channels
title: The two formation channels, and what distinguishes them
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: celoria-oliveri-sesana-mapelli-2018
source_equations: ["5.1"]
requires: [eccentricity-evolution, spin-supplementary-conditions]
used_by: [dynamical-hardening-and-gw-crossover]
checks: scripts/check_bh_astrophysics.py
---

## Purpose

Merging stellar-mass black hole binaries are brought to small separation either by common
evolution in the field or by dynamical capture in clusters. Spin alignment and eccentricity
distinguish the two.

## The dichotomy

`COSM` frames it as two channels "consistent with the first gravitational-wave
observations":

| | Common evolution | Dynamical capture |
|---|---|---|
| Where | isolated field binaries | dense environments, star clusters |
| Mechanism | the two stars form bound and evolve together | two black holes meet and are captured |
| Shrinking agent | common envelope | three-body encounters |

The common-evolution channel needs four ingredients [`COSM` Sec. 3]: the
gravitational potential of a binary, mass transfer between the stars,
supernova kicks, and the formation and evolution of a common envelope.

The dynamical channel needs cluster dynamics instead: relaxation, mass
segregation, and the three-body hardening of
[[dynamical-hardening-and-gw-crossover]].

## The observational discriminant

`COSM` states the expectation and immediately qualifies it:

> field binaries ... have spins aligned with the binary orbital angular momentum,
> although **this is an active area of research and several alternatives have been
> proposed to this naive picture**. Therefore, in principle, gravitational wave
> measurements of the binary spins (together with their eccentricity) may shed
> light on the formation of SBHBs.

The two handles are spin alignment and eccentricity:

- **Spin.** A binary that evolved together should inherit aligned angular momenta.
  A dynamically captured pair has no reason to be aligned, so isotropic spins point
  at the dynamical channel. `COSM` flags that the aligned-field-binary expectation
  is not settled.
- **Eccentricity.** A field binary circularises long before entering band, by the
  mechanism of `skills/knowledge/02_binary_dynamics/eccentricity_evolution.md`. A
  dynamically hardened binary can be delivered to a tight, eccentric orbit too
  fast to circularise.

Both are hard to measure. In-plane spin components precess, so a spin is defined only at a stated reference
frequency ([[spin-supplementary-conditions]], failure mode 5). Eccentricity is gauge dependent beyond
Newtonian order and comes in at least three varieties, per
`skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md`. A formation-channel
claim therefore rests on two poorly defined quantities.

## Where the black holes are, in frequency

`COSM` opens the massive-black-hole discussion with the characteristic frequency of
a black hole of mass `M` and Schwarzschild radius `r_s = 2GM/c^2`:

```
f_c = (1/2 pi) sqrt( G M / r_s^3 ) ~ 1 kHz ( 10 M_sun / M )    [COSM Eq. (5.1)]
```

This is algebraically the same formula as `FH` Eq. (6.1) in
`skills/knowledge/01_fundamentals/gw_frequency_bands.md`, which writes it as
`c^3/(4 sqrt(2) pi G M) ~ 1e4 Hz (M_sun/M)`.

`COSM` concludes that massive black holes, `10^6` to `10^10 M_sun`, radiate
far below the ground-based band and need a space-based detector, the mass-band
correspondence of `skills/knowledge/01_fundamentals/gw_frequency_bands.md`.

Checked in `scripts/check_bh_astrophysics.py`: `check_characteristic_frequency_matches_layer_one`,
`check_characteristic_frequency_normalisations_agree`.

## Assumptions and domain of validity

1. The two channels are the two currently favoured ones; `COSM` does not claim
   they are exhaustive.
2. The spin-alignment expectation for field binaries is explicitly flagged as
   unsettled.
3. `COSM` is 2018 lecture notes. Every rate, every population statement, and
   every claim about what has been observed is superseded; the channel physics
   and the discriminants are not.
4. Eq. (5.1) is a Newtonian order-of-magnitude estimate, as `COSM` says.

## Failure modes

1. **Treating aligned spins as proof of field formation.** `COSM` itself flags the
   expectation as contested.
2. **Treating a measured eccentricity as a clean channel discriminant** without
   saying which eccentricity, in which coordinates, at which frequency.
3. **Quoting 2018 merger rates.** They are superseded.
4. **Assuming the two channels are mutually exclusive.** Both operate; the question
   is their relative contribution.
5. **Forgetting that both discriminants are hardest to measure exactly where they
   matter**, at low SNR and for near-equal masses.
6. **Reading Eq. (5.1) as a prediction rather than an order-of-magnitude bound.**

## Boundary of this source

`COSM` Sec. 3 develops the common-evolution channel in detail: Roche lobes, mass
transfer, supernova kicks and common envelope. Those are carried in
`roche_lobes_and_mass_transfer.md` and `common_envelope_and_supernova_kicks.md`, not here. Population synthesis, merger-rate calculations and
the observed catalogue are entirely outside these lecture notes' 2018 vintage.

## Source

Celoria, M., Oliveri, R., Sesana, A. and Mapelli, M. (2018). "Lecture notes on
black hole binary astrophysics." arXiv:1807.11489. Open access. Secs. 3, 4.3.4,
5, Eq. (5.1).
