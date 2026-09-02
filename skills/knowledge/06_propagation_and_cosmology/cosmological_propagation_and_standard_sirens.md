---
id: cosmological-propagation-and-standard-sirens
title: Two exponent identities that hide the redshift, and the siren that survives them
layer: 06_propagation_and_cosmology
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["6.2.16", "6.2.17", "6.2.20", "6.2.21", "6.2.22", "6.2.24", "6.2.26", "6.2.27"]
requires:
  - short-wave-expansion
  - chirp-mass
used_by: []
checks:
  - scripts/check_propagation.py
---

## Purpose

`skills/knowledge/02_binary_dynamics/chirp_mass.md` records that a gravitational-wave
measurement gives a redshifted mass and points onward for the inference of `z`. This
file is where that pointer lands. It explains **why** the redshift is invisible, and
the answer is not vague: it is two exact identities among the exponents of the
inspiral, and they are the reason standard sirens measure distance but not redshift.

## The tensor modes obey a scalar wave equation

From `short_wave_expansion.md` the polarization is parallel transported, so
decomposing `hbar_mu_nu = h_+ eps^+_mu_nu + h_x eps^x_mu_nu` leaves each amplitude
obeying, `EvdM` Eqs. (6.2.19), (6.2.20),

```
box h_(+,x) = (1/sqrt(-g)) grad_mu ( sqrt(-g) g^(mu nu) grad_nu h_(+,x) ) = 0
```

**A tensor propagation problem has become a scalar one**, with no Levi-Civita
connection to carry, and that is what makes the rest tractable.

## Amplitude damping is the conservation law again

In conformal time the flat FRW metric is `a^2(eta) eta_mu_nu`, conformally flat.
With the ansatz `h_A = f_A(eta, r) / (a(eta) r)`, the wave equation reduces exactly
to `EvdM` Eq. (6.2.22),

```
- f'' + (a''/a) f + d^2f/dr^2 = 0
```

**[verified]** by carrying out the reduction symbolically rather than transcribing.
The `a''/a` term is negligible when `a''/a << omega^2`, **which is the short-wave
condition again**, applied to the cosmological background rather than a local one. So
`f_A` is an ordinary outgoing wave and

```
h_A ~ f_A(eta - r/c) / (a r)          =>       amplitude ~ 1 / r_physical
```

**The `1/r` of `short_wave_expansion.md` becomes `1/(a r)`.** Nothing new is
assumed; the same conserved current gives a different fall-off on a different
background.

## The two identities

Define the **redshifted** or **detector-frame** mass, `EvdM` Eq. (6.2.17),

```
M_z = (1 + z) M_c
```

Now take the two things a detector measures. The inspiral frequency evolution and
the amplitude are

```
f  ~  M_c^(-5/8)  tau^(-3/8)                A  ~  M_c^(5/3) f^(2/3) / r
```

Substituting `tau_det = (1+z) tau_src`, `f_det = f_src/(1+z)` and `M_z = (1+z)M_c`:

| Quantity | exponents | sum | result |
|---|---|---|---|
| frequency | `5/8 + 3/8` | **`1`** | `f_det = f_src/(1+z)` exactly |
| amplitude | `5/3 - 2/3` | **`1`** | one factor `(1+z)`, absorbed by `d_L` |

**[verified]** both, by explicit substitution. **Because each sum is exactly one,
every factor of `(1+z)` can be absorbed into `M_z` and `d_L = (1 + z) a(t_0) r`, and
the observed waveform is formally identical to the flat-space one.**

This is the whole degeneracy, and it is worth being precise about what it is not. It
is not that the redshift is small, or hard to measure, or degenerate at some order.
**It is exact, and it is exact for an arithmetic reason:** the mass and time
exponents of a Newtonian chirp happen to sum to unity. **Had they not, a
gravitational wave would measure its own redshift.**

## What survives: the siren

What is left is `d_L`, and it survives because the amplitude carries it *alone*,
with no calibration:

```
Abar = (4 / d_L) (G M_z / c^2)^(5/3) (pi f_det / c)^(2/3)
```

`M_z` and `f_det` are both measured from the phase, so `d_L` follows from the
amplitude. **This is an absolute distance, which is rare in astronomy.** `EvdM`
contrasts it with the alternatives: type Ia supernovae are *standardizable* candles
needing calibration down the cosmic distance ladder through Cepheids and parallax;
baryon acoustic oscillations are a standard *ruler* needing the sound horizon.
**A compact binary needs neither**, because the waveform is known from theory.

`EvdM` lists four properties that make this work: binaries merge at cosmological
distances; the signals are understood from first principles; **gravitational waves
travel unaltered except for lensing**; and their wavelengths are astrophysical.

**But a siren gives `d_L` and not `z`.** Getting a cosmology therefore requires the
redshift from somewhere else, an electromagnetic counterpart, a host galaxy catalogue,
or a feature in the source population. **That requirement is not a practical
inconvenience; it is forced by the two identities above.**

## Assumptions and domain of validity

1. **Flat FRW**, spatially flat, and `a` approximately constant over the signal
   duration.
2. **`a''/a << omega^2`.** Fails only for wavelengths comparable to the horizon.
3. **Geometric optics**, inheriting everything in `short_wave_expansion.md`.
4. **The identities use the leading Newtonian chirp.** Post-Newtonian terms
   introduce mass scales that in principle break the exact degeneracy; for
   comparable-mass binaries the breaking is far too weak to use.
5. **No lensing magnification**, which would bias `d_L`. See
   `wave_lensing_and_the_morse_phase.md`.
6. **General Relativity.** Modified propagation can add a friction term that makes
   the gravitational-wave `d_L` differ from the electromagnetic one, which is a
   separate observable this file does not develop.

## Failure modes

1. **Reporting a source-frame mass without a redshift.** A detector measures `M_z`.
   Every "black hole mass" from a gravitational wave is `(1+z)` times the physical
   one until a redshift is supplied.
2. **Assuming high-`z` sources are heavier.** A population that looks heavier at
   large distance may just be redshifted. This is the leading systematic in mass
   function measurements.
3. **Claiming a siren measures `H_0` alone.** It measures `d_L`; `H_0` needs `z`.
4. **Treating the degeneracy as approximate.** It is exact at Newtonian order.
5. **Using `A ~ 1/r` with comoving `r`.** It is `1/(a r)`, and the observable is
   `d_L = (1+z) a(t_0) r`, which is neither comoving nor physical distance.
6. **Forgetting `tau` redshifts too.** Both the mass and the time to coalescence
   scale, and the cancellation needs both.
7. **Comparing a gravitational-wave `d_L` to an electromagnetic one and calling
   agreement a null result** without stating the modified-propagation model being
   tested.

## Boundary of this source

`EvdM` derives the propagation and the redshifted-mass structure, and presents
standard sirens conceptually with no equations: no `H_0` estimator, no bright versus
dark siren methodology, no treatment of selection effects, and no modified-gravity
propagation parametrization. The distance-inclination degeneracy that dominates real
siren error budgets is not mentioned.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Secs. 6.2.2, 6.4,
Eqs. (6.2.16)-(6.2.27). Version dated 3 March 2026.
