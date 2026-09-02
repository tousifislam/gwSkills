# Layer 06: Propagation, lensing and cosmology

Three knowledge files, 13 checks, all passing. Anchored on Ezquiaga & van de Meent
(2026), NBI lecture notes, Chapter 6.

This layer exists because two earlier layers hand off into it explicitly.
`skills/knowledge/01_fundamentals/geometric_optics_regime.md` names "the transport
equations that evolve amplitude and polarization along null geodesics",
"gravitational lensing of waves" and "wave-optics diffraction" as outside its
source. `skills/knowledge/02_binary_dynamics/chirp_mass.md` records that a measurement
gives a redshifted mass and points onward for the inference of `z`. **Both pointers
land here.**

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `short_wave_expansion.md` | EvdM 6.1, (6.1.6)-(6.1.11) | Assuming `A ~ 1/r` universally |
| `cosmological_propagation_and_standard_sirens.md` | EvdM 6.2.2, 6.4, (6.2.16)-(6.2.27) | Reporting a source-frame mass without a redshift |
| `wave_lensing_and_the_morse_phase.md` | EvdM 6.3, (6.3.7)-(6.3.33) | Using `|F|` and discarding the Morse phase |

## Two exponent identities organize the layer

A gravitational wave cannot measure its own redshift, and the reason is arithmetic:

| Quantity | exponents | sum |
|---|---|---|
| frequency evolution, `f ~ M^(-5/8) tau^(-3/8)` | `5/8 + 3/8` | **1** |
| amplitude, `A ~ M^(5/3) f^(2/3) / r` | `5/3 - 2/3` | **1** |

**[verified]**. Because each sums to exactly one, every factor of `(1+z)` is absorbed
into `M_z = (1+z) M_c` and `d_L = (1+z) a r`, and the observed waveform is formally
the flat-space one. **The degeneracy is exact, not approximate, and had the exponents
not summed to unity a gravitational wave would measure its own redshift.**

What survives is `d_L`, measured absolutely with no calibration ladder. That is the
standard siren, and it is also why a siren needs a redshift from somewhere else.

## The Morse phase, and what makes it observable

Lensing produces images with a phase `n pi/2`, `n = 0, 1, 2` for minimum, saddle and
maximum. Electromagnetic astronomy measures `|F|^2` and loses it; gravitational-wave
detectors measure `h(t)` and keep it. **A type II image is the Hilbert transform of
the type I waveform** and a type III image is a sign flip, both **[verified]**
numerically.

**But measurability needs higher modes.** A coalescence-phase shift enters mode `m`
as `m dphi` while the Morse phase shifts all modes equally, so with the quadrupole
alone the two are exactly degenerate, and with a second mode present no `n = 1, 2, 3`
is absorbable. **[verified]**, and derived here rather than taken from the source.

## Checks

```
python scripts/check_propagation.py
```
