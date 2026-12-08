# Layer 06: Propagation, lensing and cosmology

Three knowledge files, 13 checks, all passing. Anchored on Ezquiaga & van de Meent
(2026), NBI lecture notes, Chapter 6.

Two earlier files hand off here.
`skills/knowledge/01_fundamentals/geometric_optics_regime.md` names "the transport
equations that evolve amplitude and polarization along null geodesics",
"gravitational lensing of waves" and "wave-optics diffraction" as outside its
source. `skills/knowledge/02_binary_dynamics/chirp_mass.md` records that a measurement
gives a redshifted mass and points onward for the inference of `z`.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `short_wave_expansion.md` | EvdM 6.1, (6.1.6)-(6.1.11) | Assuming `A ~ 1/r` universally |
| `cosmological_propagation_and_standard_sirens.md` | EvdM 6.2.2, 6.4, (6.2.16)-(6.2.27) | Reporting a source-frame mass without a redshift |
| `wave_lensing_and_the_morse_phase.md` | EvdM 6.3, (6.3.7)-(6.3.33) | Using `|F|` and discarding the Morse phase |

## Two exponent identities organize the layer

A gravitational wave cannot measure its own redshift, because two exponent sums
equal one:

| Quantity | exponents | sum |
|---|---|---|
| frequency evolution, `f ~ M^(-5/8) tau^(-3/8)` | `5/8 + 3/8` | 1 |
| amplitude, `A ~ M^(5/3) f^(2/3) / r` | `5/3 - 2/3` | 1 |

Because each sums to exactly one, every factor of `(1+z)` is absorbed into
`M_z = (1+z) M_c` and `d_L = (1+z) a r`, and the observed waveform is formally the
flat-space one. The degeneracy is exact.

What survives is `d_L`, measured absolutely with no calibration ladder. That is the
standard siren, and it is also why a siren needs a redshift from somewhere else.

Checked in `scripts/check_propagation.py`: `check_frequency_exponents_sum_to_one`,
`check_amplitude_exponents_sum_to_one`, `check_redshift_degeneracy_is_exact`.

## The Morse phase, and what makes it observable

Lensing produces images with a phase `n pi/2`, `n = 0, 1, 2` for minimum, saddle and
maximum. Electromagnetic astronomy measures `|F|^2` and loses it; gravitational-wave
detectors measure `h(t)` and keep it. A type II image is the Hilbert transform of the
type I waveform and a type III image is a sign flip, both confirmed numerically.

Measurability needs higher modes. A coalescence-phase shift enters mode `m` as
`m dphi` while the Morse phase shifts all modes equally, so with the quadrupole alone
the two are exactly degenerate, and with a second mode present no `n = 1, 2, 3` is
absorbable. Derived here, not in EvdM.

Checked in `scripts/check_propagation.py`: `check_type_two_image_is_a_hilbert_transform`,
`check_type_three_image_is_a_sign_flip`,
`check_morse_phase_is_absorbable_only_without_higher_modes`.

## Checks

```
python scripts/check_propagation.py
```
