---
id: inclination-and-polarization-amplitudes
title: Inclination dependence of h-plus and h-cross
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: derived
source_equations: []
requires: [circular-binary-strain, tt-projection-operator, chirp-mass]
used_by: [antenna-patterns-and-network-geometry, mismatch-in-practice]
checks: scripts/check_inclination.py
---

## Purpose

A circular binary viewed at inclination `iota` has `h+ ∝ (1 + cos^2 iota)/2` and
`hx ∝ cos iota`, 90 degrees out of phase.

## Core equations

For a circular binary with orbital angular frequency `Omega`, at luminosity
distance `r`, viewed at inclination `iota` between the orbital angular momentum and
the line of sight:

```
A  = 4 (G^(5/3)/c^4) M_c^(5/3) Omega^(2/3) / r
   = 4 (G^(5/3)/c^4) M_c^(5/3) (pi f_GW)^(2/3) / r

h+ = A ( 1 + cos^2(iota) ) / 2  cos( 2 Omega t + phi )
hx = A cos(iota)                sin( 2 Omega t + phi )
```

These follow from projecting the binary quadrupole of
[[circular-binary-strain]] with the operator of [[tt-projection-operator]]
along a general direction and extracting the two polarizations in the
`(e_theta, e_phi)` transverse basis.

`f_GW = 2 f_orbital = Omega / pi`, so `(pi f_GW)^(2/3) = Omega^(2/3)`. See
[[circular-binary-strain]].

Checked in `scripts/check_inclination.py`: `check_plus_angular_factor`,
`check_cross_angular_factor`, `check_on_axis_amplitude_matches_layer_one`,
`check_chirp_mass_form_of_the_amplitude`.

## The two limits

| Orientation | `iota` | `h+` amplitude | `hx` amplitude | Character |
|---|---|---|---|---|
| Face on | `0` or `180` deg | `A` | `A` | circularly polarized |
| Edge on | `90` deg | `A/2` | `0` | linearly polarized, `+` only |

Edge on, `hx` vanishes identically, to `6e-17`.

- The amplitude ratio `A_x / A_+ = 2 cos(iota) / (1 + cos^2 iota)` measures
  inclination directly. It is the only leading-order handle on `iota` in the
  waveform itself.
- Face-on sources are louder by a factor of 2 in `h+` than edge-on ones, and are
  the only ones radiating circular polarization. Detected populations are therefore
  biased towards face-on, a selection effect.

The two polarizations are 90 degrees out of phase, `cos` against `sin`.
Their relative phase is fixed by the sense of the orbit. Reversing the orbital sense flips the sign of `hx` and not of `h+`, which is
how a waveform encodes whether the binary rotates clockwise or anticlockwise on the
sky.

Checked in `scripts/check_inclination.py`: `check_face_on_is_circularly_polarized`,
`check_edge_on_kills_the_cross_polarization`, `check_edge_on_is_not_silent`,
`check_polarizations_are_ninety_degrees_out_of_phase`,
`check_amplitude_ratio_measures_inclination`.

## Inputs and output

| Symbol | Meaning |
|---|---|
| `M_c` | chirp mass, detector frame if `f` is the observed frequency |
| `Omega` | orbital angular frequency |
| `r` | luminosity distance |
| `iota` | inclination, angle between orbital angular momentum and the line of sight |
| `phi` | a reference phase |

## Assumptions and domain of validity

1. Everything inherited from [[circular-binary-strain]]: circular, Newtonian,
   point masses, leading multipole, no radiation reaction within a cycle.
2. Quadrupole order only. At this order the radiation is entirely in the
   `(l, m) = (2, +-2)` modes and the inclination dependence is exactly the two
   factors above. Higher modes, which enter at relative order `v/c` and are
   strongest for unequal masses and edge-on viewing, break this. See
   [[spherical-harmonic-modes]].
3. The transverse basis is `(e_theta, e_phi)` for the propagation direction. Any
   other choice rotates `h+` and `hx` into one another through `2 psi`.

## Conventions

The expressions above hold in the stated basis, with no polarization angle.
Rotating the transverse axes by `psi` mixes them:

```
h+' =  h+ cos(2 psi) + hx sin(2 psi)
hx' = -h+ sin(2 psi) + hx cos(2 psi)
```

Before combining these with an antenna pattern, settle the `psi` convention.
`skills/knowledge/01_fundamentals/antenna_patterns_and_network_geometry.md`
verifies that `psi_ABCF = psi_LAL`; treatments using the opposite sign exist, and the
error shows only when two of them are mixed (`check_rotating_the_basis_mixes_the_polarizations`).

`iota` is measured from the orbital angular momentum, so `iota` and `180 - iota`
give the same `h+` but opposite-sign `hx`, so a waveform model that
reports `iota` in `[0, pi]` is not redundant
(`check_inclination_and_its_supplement_differ_in_the_cross_sign`).

## Failure modes

1. **Using the on-axis amplitude `A` for a general source.** It is the maximum, attained only face on; a population estimate that uses it overestimates.
2. **Dropping the `(1 + cos^2 iota)/2` and `cos iota` factors and sky-averaging instead.** Legitimate for a rate calculation, wrong for a single event.
3. **Assuming `iota = 90` degrees gives zero signal.** `h+` is still `A/2`.
4. **Assuming inclination is degenerate with distance.** Both scale the amplitude, so they are strongly correlated, but the polarization ratio breaks the degeneracy given two detectors with different orientations.
5. **Using these expressions with a `psi` from a different convention.** See Conventions.
6. **Applying them to an unequal-mass or edge-on system where higher modes matter.** The `(2, 2)`-only inclination dependence is a leading-order statement.

## Boundary of this source

Derived here from layer 01 rather than taken from a source. The PN
amplitude corrections, which introduce `cos iota` dependence at every half-order
and are the origin of higher modes, are in `B` Sec. 9 and belong to layer 03.

## Source

Derived from `skills/knowledge/01_fundamentals/circular_binary_strain.md` and
`tt_projection_operator.md`, verified in `scripts/check_inclination.py`. The result
is standard and appears in every waveform reference; it is not in Flanagan &
Hughes, which evaluates only on the orbital axis.
