---
id: wave-lensing-and-the-morse-phase
title: Lensing a wave you can hear, and the phase electromagnetic astronomy cannot see
layer: 06_propagation_and_cosmology
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["6.3.7", "6.3.8", "6.3.9", "6.3.30", "6.3.31", "6.3.32", "6.3.33"]
requires:
  - short-wave-expansion
  - cosmological-propagation-and-standard-sirens
used_by: []
checks:
  - scripts/check_propagation.py
---

## Purpose

`skills/knowledge/01_fundamentals/geometric_optics_regime.md` names "gravitational lensing
of waves" and "wave-optics diffraction" as outside its source. This file covers
both, and records the one thing that makes lensing of gravitational waves a
different subject from lensing of light: **detectors measure the phase, so a lensed
gravitational wave is not merely delayed and magnified, it is reshaped.**

## The polarization is not lensed

For a weak-field static mass density the only non-zero Riemann components are

```
Rbar_(j0k0) = -Rbar_(j00k) = grad_j grad_k Phi
```

and **these do not couple to a transverse-traceless `h_ij`.** So the Riemann term
that acts as a mass in `short_wave_expansion.md` drops out, and what remains is the
d'Alembertian alone.

Estimating the rest, with `Phi ~ r_Sch/r` so `Gamma ~ dPhi ~ r_Sch/r^2` and `Gamma^2`
negligible far from the lens, `EvdM` Eq. (6.3.9) leaves corrections of order
`Phi / L_B`. **The trajectory is slightly deflected and the polarization slightly
rotated, and nothing else happens to the tensor structure.**

**So gravitational-wave lensing reduces to a scalar wave problem.** There is no
birefringence and no polarization conversion in General Relativity. **Any observed
polarization mixing would be new physics, not lensing** - which makes this a null
prediction worth stating rather than an approximation to be improved.

Note that `EvdM` deliberately does **not** assume `lambdabar << L_B` here. That is
the point of the chapter: the wavelength can be comparable to the lens scale.

## Geometric optics: images, magnifications, Morse phases

When the amplification factor's integral has a rapidly oscillating exponent it is
dominated by stationary points of the time delay, `EvdM` Eq. (6.3.30), and the
stationary phase approximation gives Eq. (6.3.31):

```
F(omega) ~ sum_j sqrt(|mu_j|) exp( i omega t_j - i sign(omega) n_j pi/2 )
```

with magnification `mu_j = 1/det(T_ab)` from the Hessian of the time delay, and the
**Morse phase** `n_j`:

| `n_j` | image type | stationary point |
|---|---|---|
| 0 | I | minimum |
| 1 | II | saddle |
| 2 | III | maximum |

The Morse phase exists because the stationary phase approximation keeps the
**quadratic** term, so the *signature* of the Hessian, not just its determinant,
enters the Gaussian integral.

## Why this matters, and only for waves you can hear

An electromagnetic telescope measures intensity, `|F|^2`, in which the Morse phase
cancels identically. **A gravitational-wave detector measures `h(t)` coherently, so
the Morse phase is an observable.** And it is not a time shift:

- **Type III, `n = 2`:** the image is `-1` times the original. **[verified]**
  A sign flip, degenerate with a polarization or phase convention.
- **Type II, `n = 1`:** multiplying positive frequencies by `-i` and negative by
  `+i` **is the Hilbert transform.** The type II image is the **Hilbert transform**
  of the type I waveform, **[verified]** numerically against `scipy.signal.hilbert`.

### But whether it is *measurable* depends on the modes present

A shift of the coalescence phase by `dphi` enters mode `m` as `m dphi`, whereas a
Morse phase shifts **every** mode by the same `n pi/2`. So:

- **Quadrupole only.** `2 dphi = n pi/2` always has a solution, `dphi = n pi/4`.
  **The Morse phase is exactly degenerate with the coalescence phase and cannot be
  measured** **[verified]**.
- **With a second mode present**, `2 dphi` and `3 dphi` must both equal `n pi/2`,
  which forces `dphi = 0` and `n = 0` or `4`. **No Morse phase with `n = 1, 2, 3` is
  absorbable** **[verified]**.

**So higher-order modes are what make the Morse phase observable.** For a
narrowband or quadrupole-only signal the Hilbert transform is close to a time and
phase shift, and the statement that a type II image is "a different waveform" is
true of the mathematics but not yet of the measurement. **The observable is the
inconsistency between modes**, not the shape of any one of them. This is a sharper
claim than `EvdM` makes, and it is derived here.

## Beyond geometric optics

The stationary phase approximation requires the phase to oscillate rapidly, that is
`lambdabar` small against the lens scale. **Gravitational wavelengths are
astrophysical**, so this fails far more readily than for light, and the amplification
factor must be evaluated as the full diffraction integral. `EvdM` notes that
geometric optics is contained in the stationary phase approximation as a limit, and
that there are configurations where the two differ.

**In the geometric-optics limit the magnification diverges as the impact parameter
goes to zero.** `EvdM` is explicit that this divergence is an artefact: it is cut
off by the wavelength or by the source size, whichever is larger. **A finite
wavelength regulates the caustic**, which is a wave-optics statement with no
geometric-optics analogue.

`EvdM` also observes that total magnification is not a very informative observable,
since it is degenerate with distance, whereas **the time variability of the
magnification depends more directly on the source-lens configuration.**

## Assumptions and domain of validity

1. **Weak-field, static lens**, `Phi << 1`, with `Gamma^2` and `dGamma` dropped.
2. **Thin lens**, implicit in writing a two-dimensional time-delay surface.
3. **The stationary phase results require `lambdabar` small against the lens scale.**
   This is exactly what gravitational waves often violate.
4. **The magnification `mu = 1/det(T)` is a geometric-optics quantity** and diverges
   at caustics, where it must be replaced by a wave calculation.
5. **General Relativity**, for the statement that polarization is not mixed.

## Failure modes

1. **Using `|F|` alone.** The Morse phase is the part electromagnetic lensing throws
   away and gravitational-wave astronomy can keep.
2. **Treating a type II image as a delayed copy.** It is the Hilbert transform, and
   a matched filter built from unlensed templates will lose signal-to-noise on it.
3. **Trusting a diverging magnification near a caustic.** It is regulated by the
   wavelength or the source size.
4. **Applying the stationary phase approximation at low frequency**, where the
   diffraction integral is required.
5. **Inferring a biased `d_L` without allowing for magnification.** A magnified
   source looks closer, which propagates directly into
   `cosmological_propagation_and_standard_sirens.md`.
6. **Expecting lensing to mix `+` and `x`.** It does not.
7. **Reading the Morse phase as a constant time delay.** A frequency-independent
   phase shift is not a time shift; only a phase linear in frequency is.

## Boundary of this source

`EvdM` sets up the amplification factor and gives the stationary-phase result. It
does not evaluate the diffraction integral for any specific lens model, treat
microlensing, give detectability forecasts, or develop lensing as a probe of
cosmology or of the lens mass function. The derivation of Eq. (6.3.31) is left as an
exercise.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Secs. 6.3, 6.3.1,
6.3.2, Eqs. (6.3.7)-(6.3.33). Version dated 3 March 2026.
