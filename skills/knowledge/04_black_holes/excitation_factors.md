---
id: excitation-factors
title: Excitation factors, and what actually sets the overtone content
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: berti-cardoso-2006
source_equations: ["3.7", "3.8", "3.9"]
requires: [quasinormal-mode-definition, kerr-qnm-spectrum]
used_by: [black-hole-spectroscopy, spherical-spheroidal-mode-mixing]
checks: scripts/check_excitation.py
---

## Purpose

The spectrum of [[kerr-qnm-spectrum]] gives the available frequencies, not their
amplitudes. The amplitude `C_n` factors into a universal excitation factor `B_n` set by
the black hole and a source integral set by the initial data
[`BC` Eqs. (3.7)-(3.9)].

## Excitation factor and excitation coefficient

Quasinormal frequencies are the zeros of `A_in`, the incoming-wave amplitude of
the homogeneous solution, so they are poles of the Green's function. Extracting the
pole contribution gives [`BC` Eqs. (3.7)-(3.9)]:

```
X(t, r) = -Re SUM_n  C_n  exp(-i omega_n (t - r_*))

B_n = A_out / (2 omega alpha_n)  =  A_out / (2 omega  dA_in/domega) |_(omega = omega_n)

C_n = B_n  INT  I(omega, r) Xhat_r+ / A_out  dr_*
```

- **`B_n`, the quasinormal excitation factor (QNEF), is universal.** It depends
  only on the black hole, through the residue at the pole. `BC` compute these for
  general-spin perturbations of Kerr.
- **`C_n`, the excitation coefficient, is the observed amplitude.** It is `B_n` times
  an integral over the source, so it depends on the initial data.

The excitation factor is not the amplitude, and quoting `B_n` as a mode amplitude is
an error. In `BC`'s words, detectability
"depends on their relative excitation, which in turn depends on the cause of the
perturbation (i.e. on the initial data)", and the QNEF is a *"universal",
initial-data-independent measure* of it.

Checked in `scripts/check_excitation.py`: `check_excitation_factor_is_not_the_amplitude`.

## Smoothness of the perturbation sets the overtone content

`BC` motivate the calculation with a vibrating string, and two worked cases carry the
physics.

**A plucked string**, triangular initial profile with a vertex at `x_S`:

```
Cbar_n = 2 h sin(n x_S) / ( n^2 x_S (pi - x_S) )
```

The coefficients fall as `1/n^2`. A kink is smooth enough that high overtones are
strongly suppressed.

**Delta-function initial data** at `x_S`:

```
Cbar_n = (2/pi) sin(n x_S)
```

All modes are excited to a comparable amplitude, with no falloff.

Contrast at `x_S = 1.0`:

| `n` | plucked | delta |
|---|---|---|
| 1 | 0.786 | 0.536 |
| 5 | 0.036 | 0.610 |
| 20 | 0.0021 | 0.581 |

How many overtones ring is a property of the perturbation, not of the black hole. A
violent, localised disturbance excites many; a gentle one excites few. The question
"how many overtones should I fit" therefore has no universal answer.

Modes with a node at the excitation point are not excited at all: plucking at
`x_S = pi/2` leaves every even `n` unexcited, at `x_S = pi/3` every multiple of three.

Checked in `scripts/check_excitation.py`: `check_plucked_string_coefficient`, `check_delta_function_coefficient`, `check_smoothness_sets_the_overtone_falloff`, `check_nodes_are_not_excited`.

## Kerr results

`BC` compute the QNEFs for Kerr and report two findings:

- For corotating modes with `l = m`, the excitation factors tend to zero in the
  extremal limit.
- The contribution of the overtones is more significant when the black hole is
  fast rotating.

The first contrasts with the spectrum. `spherical_spheroidal_mode_mixing.md` shows
that as `a -> 1` the corotating `l = m` modes have `Im(omega) -> 0`, becoming
arbitrarily long lived. For near-extremal black holes these modes are both long lived
and hard to excite, so a near-extremal remnant does not ring forever in the `(2,2,0)`
mode just because that mode is barely damped.

Checked in `scripts/check_excitation.py`: `check_long_lived_is_not_easily_excited`.

## The integral does not always converge

Here the incompleteness of [[quasinormal-mode-definition]] becomes concrete. `BC`:

> For source terms that are zero outside some finite range of `r`, or have
> sufficiently fast exponential decay, the integral is also convergent. For other
> classes of initial data [it] is, in general, **divergent**. This is a major
> difference with respect to o[rdinary mode] expansions.

The reason is the one from [[quasinormal-mode-definition]]. Normal modes of a closed
system are Sturm-Liouville eigenfunctions, always bounded, so the weighted integrals
of the source always converge. QNM eigenfunctions are unbounded, so the corresponding
integrals need not.

`BC` present their large-damping asymptotics of the QNEFs for static black holes as
"an important step to determine the **convergence properties of the quasinormal
mode expansion**", so the convergence was still being established.

Checked in `scripts/check_excitation.py`: `check_convergence_requires_bounded_eigenfunctions`.

## What this does and does not settle

Two files take a mode-amplitude ratio as a free parameter:
`spherical_spheroidal_mode_mixing.md` uses `A_32/A_22`, and
`black_hole_spectroscopy.md` uses the mass-ratio-dependent `A(q)` that fixes the
spectroscopy thresholds.

`B_n` supplies the universal half of those ratios, not the source half. For a binary
merger the "initial data" is the late plunge, which is neither compact
nor analytically known, so the source integral in `C_n` is not evaluated from `BC`.
In practice the merger amplitudes come from fits to numerical relativity, the
same way `(M_f, a_f)` does in [[final-mass-and-spin]].

## Assumptions and domain of validity

1. Linear perturbation theory on a stationary background, as throughout this layer.
2. Observer far from the hole, and no incoming radiation from infinity: `BC`
   assume the initial data have compact support located closer to the hole than
   the observer.
3. The QNM sum is the pole contribution only. The full response also contains a
   prompt part from the high-frequency arcs and a late-time tail from the
   branch cut, which exists because the Green's function has an essential
   singularity at `omega = 0`.
4. `BC` use Leaver's units, `G = c = 2M = 1`, so `0 <= a <= 1/2` and the
   dimensionless spin is `j = 2a`. Compare `BCS`, where `a = J/M` in `[0, M]`.

Checked in `scripts/check_excitation.py`: `check_three_contributions_to_the_response`, `check_leaver_units_differ_from_bcs`.

## Failure modes

1. **Quoting an excitation factor as a mode amplitude.** `C_n = B_n` times a
   source integral.
2. **Treating overtone content as a property of the black hole.** It is set by the
   smoothness of the perturbation: `1/n^2` for a kink, flat for a delta function.
3. **Assuming the QNM expansion converges for arbitrary initial data.** The
   coefficient integral can diverge.
4. **Expecting near-extremal `l = m` modes to dominate because they are long
   lived.** Their excitation factors vanish in that limit.
5. **Forgetting that a mode can have a node at the excitation point** and be
   entirely absent.
6. **Reading the QNM sum as the whole signal.** Prompt response and tail are
   separate contributions.
7. **Mixing `BC`'s Leaver units with `BCS`'s.** `j = 2a` in `BC`.

## Boundary of this source

`BC` give the QNEFs, not the excitation coefficients for any astrophysical
scenario. The amplitudes of a merger ringdown are an NR fitting problem and are
outside it. The large-damping asymptotics `BC` derive are for static black
holes, Schwarzschild and Reissner-Nordström; the Kerr asymptotics are not settled
there.

## Source

Berti, E. and Cardoso, V. (2006). "Quasinormal ringing of Kerr black holes: The
excitation factors." *Phys. Rev. D* **74**, 104020. arXiv:gr-qc/0605118. Open
access. Secs. II, III, Eqs. (3.7)-(3.9), and the abstract for the Kerr results.
