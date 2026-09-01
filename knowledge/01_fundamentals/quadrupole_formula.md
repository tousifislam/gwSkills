---
id: quadrupole-formula
title: Quadrupole radiation formula
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["4.10-4.19", "4.23"]
requires: [retarded-solution-and-far-zone, tt-projection-operator]
used_by: [circular-binary-strain, pn-inspiral-phasing]
checks: scripts/check_quadrupole_erratum.py
---

## Purpose

Compute the leading-order gravitational radiation emitted by a slowly moving,
weakly self-gravitating source, as seen by a distant observer.

## Core equations

The derivation turns the volume integral of `T^ij`, which is not obviously
related to anything observable, into a second time derivative of the mass
distribution. The engine is stress-energy conservation:

```
d_t T^tt + d_i T^ti = 0                                      [FH Eq. (4.10)]
d_t T^ti + d_j T^ij = 0                                      [FH Eq. (4.11)]
=>  d_t^2 T^tt = d_k d_l T^kl                                [FH Eq. (4.12)]
```

Contracting Eq. (4.12) with `x^i x^j` and discarding total divergences as surface
integrals outside the source gives

```
(4/r) INT d^3x' T_ij = (2/r) d^2/dt^2 INT d^3x' rho x'^i x'^j  [FH Eq. (4.16)]
```

Hence the second moment, the metric perturbation, and the trace-free quadrupole:

```
I_ij(t) = INT d^3x' rho(t, x') x'^i x'^j                     [FH Eq. (4.17)]

hbar_ij(t, x) = (2/r) d^2 I_ij(t - r) / dt^2                 [FH Eq. (4.18)]

Ibar_ij = I_ij - (1/3) delta_ij I,   I = I_ii                [FH Eq. (4.19)]
```

Projecting with `Lambda` from [[tt-projection-operator]] gives the result:

```
h^TT_ij(t,x) = (2/r) d^2 Ibar_kl(t-r)/dt^2
                     [ P_ik(n) P_jl(n) - (1/2) P_kl(n) P_ij(n) ]   [FH Eq. (4.23)]
```

In normal units the prefactor is `2G/(c^4 r)`.

**Use arXiv v3.** The published and v1/v2 forms of Eq. (4.23) omit the
`-(1/2) P_kl P_ij` term. See [[tt-projection-operator]] for the full account and
for why the error is invisible in this paper's own worked example.

## Inputs

| Symbol | Meaning | Units |
|---|---|---|
| `rho(t, x)` | mass density, that is `T^tt` | mass / volume |
| `r` | source to observer distance | length |
| `n = x/r` | propagation direction, source to observer | dimensionless |

## Output

`h^TT_ij(t, x)`, dimensionless, evaluated at retarded time `t - r`. Two
independent components once decomposed in a transverse basis. See
[[gw-polarizations]].

## Assumptions and domain of validity

1. **Weak field.** `||h_ab|| << 1`. See [[metric-perturbation-and-linearization]].
2. **Slow motion.** `v << c`, from the retarded-time approximation in
   [[retarded-solution-and-far-zone]].
3. **Radiation zone.** `r >> L`, source size.
4. **Leading multipole order.** Higher multipoles are neglected, not shown to be
   small.
5. **Negligible self-gravity**, or the extension of
   [[self-gravitating-sources]]. The bare linearized derivation given here does
   not apply to a binary star system. This is not a technicality; it is a hole
   that Eq. (4.28) exists to close.

## Conventions

- `I_ij` here is the **second moment of the mass distribution**, Eq. (4.17), not
  the moment of inertia tensor. They differ: the moment of inertia is
  `INT rho (r^2 delta_ij - x_i x_j)`. Sign and trace both differ.
- `FH` writes the trace-free quadrupole in a script font. This file writes
  `Ibar_ij`.
- `G = c = 1` unless restored explicitly.

## Failure modes

1. **Applying it to a merger.** Strong field and `v ~ c` both fail. The formula
   returns a number, and the number is wrong by order unity.
2. **Using the published Eq. (4.23).** Transverse but not traceless. See
   [[tt-projection-operator]].
3. **Confusing `I_ij` with the moment of inertia tensor.** Different object, and
   the substitution changes both sign and trace.
4. **Forgetting the retarded time.** The argument is `t - r`, not `t`. For a
   source whose dynamics change on a timescale comparable to `r`, using `t` is a
   large error, and for a periodic source it is a phase offset that is silent
   until two detectors are combined.
5. **Evaluating in the near zone**, where the `1/r` reduction of the projection
   is invalid.
6. **Reporting `hbar_ij` from Eq. (4.18) as the waveform.** It is not transverse,
   not traceless, and not gauge-fixed. Only the projected Eq. (4.23) is.
7. **Assuming trace removal via Eq. (4.19) is what makes the answer TT.** It is
   not, and `I_ij` gives the same answer.

## Boundary of this source

`FH` gives the waveform and stops. This paper contains **no** quadrupole
luminosity formula `dE/dt`, **no** radiated angular momentum, **no** orbital
decay, and **no** chirp mass. Those follow from Peters & Mathews (1963) and
Peters (1964), and their systematic extension is Blanchet's *Living Reviews*.
They belong to layer 02 and must not be attributed to this source.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 4.1,
Eqs. (4.10)-(4.19) and (4.23).
