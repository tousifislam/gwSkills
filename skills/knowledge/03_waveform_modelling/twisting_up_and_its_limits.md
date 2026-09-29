---
id: twisting-up-and-its-limits
title: A rotation cannot change ell, so a quadrupole-only co-precessing model can never produce an inertial ell of three
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Pratten et al. (2021), arXiv:2004.06503; Hamilton et al. (2025), arXiv:2507.02604
source_equations: []
requires:
  - phenomenological-construction
  - equatorial-asymmetry-and-the-recoil
used_by: []
checks:
  - scripts/check_twisting.py
---

## Purpose

Almost every production precessing model, Phenom and effective-one-body alike, is built
by twisting up: taking an aligned-spin waveform as the co-precessing-frame signal and
applying a time- or frequency-dependent rotation to reach the inertial frame. The
rotation is exact and block diagonal in `l`; the approximations are the Euler angles and
the absence of co-precessing-frame asymmetry, which recent numerical-relativity-tuned
models add.

## What the rotation does exactly

The map is a Wigner rotation by three Euler angles, block diagonal in `l`:

```
h^inertial_{l,m}  =  Sum_{m'}  exp(i m' alpha)  d^l_{m' m}(beta)  exp(i m gamma)  h^coprec_{l,m'}
```

The `l` index does not move. The Wigner `d` matrices are unitary to `5.6e-16` at
`l = 2, 3, 4`, and each row has unit norm, so power is conserved *within* each `l` and
none crosses between them. Two consequences follow.

A quadrupole-only co-precessing model can never produce inertial `l = 3`. This
separates `IMRPhenomXP` from `IMRPhenomXPHM`: the first twists up only the
co-precessing `(2,2)`, so its inertial waveform is `l = 2` and nothing else, at any
opening angle and any calibration quality. Higher inertial multipoles require higher
co-precessing multipoles.

Most of a precessing binary's inertial `(2,1)` is geometry, not dynamics. At an opening
angle of `beta = 0.7` rad, a co-precessing `(2,2)` distributes its power as:

| inertial mode | power fraction |
|---|---|
| `(2,2)` | `0.606` |
| `(2,1)` | `0.323` |
| `(2,0)` | `0.065` |
| `(2,-1)` | `0.006` |
| `(2,-2)` | `0.0002` |

A third of the power lands in `(2,1)` from the rotation alone. A strong inertial `(2,1)`
is the signature of precession, not evidence of intrinsic asymmetric emission.

Checked in `scripts/check_twisting.py`: `check_the_rotation_is_unitary_within_each_ell`, `check_a_quadrupole_model_cannot_produce_ell_three`, `check_most_of_the_inertial_two_one_is_geometry`.

## Inertial-frame versus co-precessing-frame asymmetry

Inertial-frame equatorial asymmetry is automatic. If the co-precessing modes obey
`h_{l,-m} = (-1)^l conj(h_lm)`, the rotated set does not: the violation after a general
rotation is order unity. Twisting up an aligned-spin waveform does produce asymmetric
inertial modes.

Co-precessing-frame asymmetry, the physical one, is not produced.
[[equatorial-asymmetry-and-the-recoil]] establishes that the symmetry relation forces the
out-of-plane recoil to vanish identically. The recoil is a frame-independent physical
quantity, so if it is non-zero the asymmetry must be present in the co-precessing frame,
where twisting up puts an aligned-spin waveform that has none by construction.

`PhenomXO4a` and `PhenomXPNR` add it. `THL` describe including, for the first time in a
frequency-domain model, spin-precession-induced multipolar asymmetry in the
co-precessing frame, alongside precession angles tuned to numerical relativity. `HCT`
extend it. The effective-one-body family reached the same conclusion by a different
route and at a different time, and [[equatorial-asymmetry-and-the-recoil]] carries the
recoil measurement that quantifies its effect.

Checked in `scripts/check_twisting.py`: `check_the_rotation_does_break_the_symmetry_relation`.

## The other approximation: the angles

The rotation is exact given the angles; the angles are not. The family's history is
largely a sequence of better angle prescriptions:

| Model | Precession angles from |
|---|---|
| `IMRPhenomPv2` | single-spin post-Newtonian |
| `IMRPhenomPv3` | double-spin, from the multiple-scale-analysis solution |
| `IMRPhenomXPHM` | either of the above, selectable |
| `IMRPhenomXODE` | numerical solution of the next-to-fourth-leading-order precession equations |
| `IMRPhenomXPHM-SpinTaylor` | orbit-averaged post-Newtonian spin dynamics, solved on the fly |
| `PhenomPNR`, `PhenomXPNR` | tuned to precessing numerical relativity through merger and ringdown |

The trend is from closed-form approximations towards numerical integration and
numerical-relativity calibration, reversing the family's founding speed advantage.
`CRG` report their on-the-fly integration costs "only a modest computational overhead":
the closed-form angle prescriptions existed because they cost nothing to evaluate, and
their accuracy loss was eventually judged too large.

`YRV` note that accurate `L_hat` evolution matters most "in cases with complicated
precession dynamics", which is where closed-form solutions break down and also where
precession is most measurable. The approximation is worst where the effect is strongest.

Checked in `scripts/check_twisting.py`: `check_the_angle_prescriptions_are_the_substantive_approximation`.

## Inputs and output

Input: an aligned-spin co-precessing waveform and three Euler angles as functions of
frequency or time. Output: inertial-frame modes. The co-precessing waveform must
contain every `l` wanted in the inertial frame, and its aligned-spin origin imposes the
symmetry the rotation cannot break usefully.

## Assumptions and domain of validity

Twisting up assumes the co-precessing-frame waveform resembles an aligned-spin one with
the instantaneous effective spin, an approximation with no small parameter attached.
The `l`-preservation result is exact and is a property of rotations, not of any model.
The power table is at one opening angle; the qualitative statement that `(2,1)`
receives a large share holds across moderate `beta`.

## Conventions

`alpha`, `beta`, `gamma` are the Euler angles of the rotation from the co-precessing to
the inertial frame; `beta` is the opening angle between the orbital angular momentum and
the total. `L_hat` is the Newtonian orbital angular momentum direction. `PGC` denotes
Pratten, García-Quirós, Colleoni et al.; `KCH` Khan, Chatziioannou, Hannam & Ohme; `THL`
Thompson, Hamilton, London et al.; `HCT` Hamilton, Colleoni, Thompson et al.; `CRG`
Colleoni, Ramis Vidal, García-Quirós et al.; `YRV` Yu, Roulet, Venumadhav et al.

## Failure modes

1. **Expecting `IMRPhenomXP` to carry higher inertial multipoles.** A rotation preserves
   `l`; there is nothing above `l = 2` in the co-precessing input.
2. **Reading a large inertial `(2,1)` as intrinsic.** A third of the `(2,2)` power lands
   there at a moderate opening angle, from geometry alone.
3. **Assuming twisting up produces the recoil.** It produces inertial-frame asymmetry and
   not co-precessing-frame asymmetry, and the recoil needs the second.
4. **Treating the angle prescription as a minor implementation detail.** It is the
   substantive approximation, and successive models differ mainly in it.
5. **Using a single-spin angle prescription for a two-spin system.** `IMRPhenomPv3`
   fixes this, and `KCH` show it matters through the inspiral.
6. **Assuming closed-form angles are safe because they are fast.** They fail where the
   precession dynamics is complicated, which is where the measurement is.
7. **Comparing a tuned-angle model to an untuned one and attributing the difference to
   the co-precessing waveform.** Both changed.

## Boundary of this source

These papers construct the models and measure their agreement with numerical relativity.
None states that the rotation is block diagonal in `l`, quantifies the geometric `(2,1)`
contribution, or separates inertial-frame from co-precessing-frame asymmetry as the
recoil argument requires; all three are derived here. The papers do not treat the
accuracy of the co-precessing-frame approximation itself, which has no small parameter,
nor the transition of the angles through ringdown beyond describing each model's
prescription.

## Source

Pratten, G., García-Quirós, C., Colleoni, M., Ramos-Buades, A., Estellés, H.,
Mateu-Lucena, M., Jaume, R., Haney, M., Keitel, D., Thompson, J. E. and Husa, S. (2021).
"Computationally efficient models for the dominant and sub-dominant harmonic modes of
precessing binary black holes." arXiv:2004.06503v2. Open access.

Hamilton, E., Colleoni, M., Thompson, J. E. *et al.* (2025). "PhenomXPNR."
arXiv:2507.02604v1. Open access.

Khan, S., Chatziioannou, K., Hannam, M. and Ohme, F. (2018). arXiv:1809.10113v1.
Hamilton, E. *et al.* (2021). arXiv:2107.08876v1. Thompson, J. E. *et al.* (2023).
arXiv:2312.10025v1. Colleoni, M. *et al.* (2024). arXiv:2412.16721v1. Yu, H., Roulet, J.,
Venumadhav, T., Zackay, B. and Zaldarriaga, M. (2023). arXiv:2306.08774v2.
All open access. See `references/sources.md`.
