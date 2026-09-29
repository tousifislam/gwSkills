---
id: tt-projection-operator
title: The transverse-traceless projection operator
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["4.20-4.22"]
requires: [transverse-traceless-gauge]
used_by: [quadrupole-formula, spherical-harmonic-modes]
checks: scripts/check_tt_projector.py
---

## Purpose

`Lambda_ij,kl(n) = P_ik P_jl - (1/2) P_ij P_kl` projects the retarded solution onto
the transverse-traceless waveform. The published Eq. (4.23) omits the trace term,
an error fixed in arXiv v3.

## Core equations

```
P_ij(n) = delta_ij - n_i n_j                                 [FH Eq. (4.20)]

hbar^T_ij = hbar_kl P_ik P_jl                                [FH Eq. (4.21)]

h^TT_ij = hbar_kl P_ik P_jl - (1/2) P_ij P_kl hbar_kl        [FH Eq. (4.22)]
```

It is convenient to name the operator that Eq. (4.22) defines:

```
Lambda_ij,kl(n) = P_ik P_jl - (1/2) P_ij P_kl
h^TT_ij = Lambda_ij,kl hbar_kl
```

## Algebraic properties

All of these are reproduced by `scripts/check_tt_projector.py`.

```
P_ij n_j = 0                    P is transverse
P_ik P_kj = P_ij                P is idempotent
P_kk = 2                        NOT 3
Lambda_ij,kl delta_kl = 0       Lambda annihilates any pure-trace part
Lambda_ii,kl = 0                the output is traceless
n_i Lambda_ij,kl = 0            the output is transverse
Lambda_ij,mn Lambda_mn,kl = Lambda_ij,kl    Lambda is idempotent
```

`P_kk = 2` makes `1/2` the right coefficient in Eq. (4.22), and is commonly missed
when the operator is reconstructed from memory. The trace subtraction must be `(1/2) P_ij P_kl`, not `(1/3) delta_ij
delta_kl`, because the projection lives in the two-dimensional transverse plane,
not in three-space.

Because `Lambda` annihilates
`delta_kl`, substituting the raw second moment `I_ij` [`FH` Eq. (4.17)] or the
trace-free quadrupole `Ibar_ij` [`FH` Eq. (4.19)] into the quadrupole formula
gives identical `h^TT_ij`. The trace removal in Eq. (4.19) is bookkeeping; the
projection makes the waveform traceless.

Checked in `scripts/check_tt_projector.py`: `check_projector_is_transverse`,
`check_projector_is_idempotent`, `check_projector_trace_is_two`,
`check_lambda_annihilates_pure_trace`, `check_lambda_output_is_traceless`,
`check_lambda_output_is_transverse`, `check_lambda_is_idempotent`,
`check_wrong_trace_coefficient_fails`.

## The published Eq. (4.23) is wrong

arXiv v1 (12 Jan 2005), v2 (30 Apr 2005), and the published *New J. Phys.* **7**,
204 all print the quadrupole formula as

```
h^TT_ij = (2/r) d^2 Ibar_kl(t-r)/dt^2  P_ik P_jl             WRONG
```

which is Eq. (4.21), the transverse projection alone. arXiv v3 (5 Oct 2005)
corrects it to the full `Lambda`. The arXiv comment field for v3 reads: *"This
version corrects an important error in Eq. (4.23); an erratum is in press"*.

The wrong form produces an `h^TT_ij` whose trace
is `P_kl Ibar_kl`, which is generally non-zero, so the result is not a TT metric
perturbation and does not correspond to two polarization states.

The error does not show in the paper's own worked example. For a circular
binary viewed along the orbital angular momentum axis, `n = z`, the source
`Ibar_kl` is already traceless and has no `z` components, so

```
P_kl Ibar_kl = delta_kl Ibar_kl - n_k n_l Ibar_kl = 0 - Ibar_zz = 0
```

and the two forms agree exactly. Off axis they do not. For `n = x` the wrong form
leaves a spurious trace

```
tr h^TT(v1) = (2/r) P_kl Ibar_kl'' = 4 mu Omega^2 R^2 cos(2 Omega t) / r
```

whose amplitude is `4 mu Omega^2 R^2 / r`, exactly `h` of [`FH` Eq. (4.43)]: the
unphysical part is the same size as the waveform. It survived two arXiv versions
and refereeing because Sec. 4.4 evaluates only on the `z` axis. The DOI resolves
to the wrong equation.

Checked in `scripts/check_quadrupole_erratum.py`: `check_v3_is_traceless`,
`check_v3_is_transverse`, `check_v1_is_not_traceless`,
`check_forms_agree_on_the_orbital_axis`, `check_forms_differ_off_axis`,
`check_spurious_trace_is_the_size_of_the_signal`,
`check_trace_free_input_does_not_rescue_the_v1_form`.

## Inputs

- symmetric spatial tensor `hbar_kl`
- unit propagation direction `n`

## Output

`h^TT_ij`, transverse to `n` and traceless. Two independent components. See
[[gw-polarizations]].

## Assumptions and domain of validity

- Leading order in `1/r`. The reduction of the TT projection to an algebraic
  operation at each field point holds only at leading order in `1/r`, where the
  wave is locally plane and `n = x/r` is the local propagation direction.
  [`FH` text preceding Eq. (4.20)]
- Flat background, Cartesian spatial indices.
- `n` must be a unit vector. `P` is not a projector otherwise, and none of the
  properties above hold.

## Conventions

`n` is the direction of propagation, from source to observer, not the sky
direction of the source. These differ by a sign and the confusion is a documented
failure mode.

## Failure modes

1. **Using the published or v1/v2 Eq. (4.23).** Transverse but not traceless;
   correct on axis, wrong off axis.
2. **Reconstructing the trace term as `(1/3) delta_ij delta_kl`.** The correct
   coefficient is `1/2` and the correct tensor is `P_ij P_kl`, because `P_kk = 2`.
3. **Removing the trace of `I_ij` and assuming that is the TT projection.**
   Trace removal in three-space is neither necessary nor sufficient.
4. **Applying `Lambda` with a non-unit `n`**, for example an unnormalized position
   vector.
5. **Applying the algebraic projection away from the far zone**, where the
   operation is not algebraic.

## Boundary of this source

`FH` uses `Lambda` only in flat space at leading order in `1/r`. The projection
onto spin-weighted spherical harmonic modes, which is how waveform models
represent the same information, is not in this paper. See
[[spherical-harmonic-modes]].

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 4.1, Eqs. (4.20)-(4.22),
and the version history recorded in `references/sources.md`.
