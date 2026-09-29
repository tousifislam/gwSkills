---
id: continuous-waves-and-the-spindown-limit
title: A continuous-wave null result says nothing until it beats the spindown limit, and then it says a great deal
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: riles-2206.06447
source_equations: []
requires:
  - quadrupole-formula
  - multipole-moments-and-radiation
  - gw-frequency-bands
  - tov-equation-and-maximum-masses
  - matched-filtering-optimality
used_by: []
checks: scripts/check_continuous_waves.py
---

## Purpose

A spinning neutron star with a non-axisymmetric deformation radiates a **continuous**,
nearly monochromatic gravitational wave; none has been detected. A non-detection
constrains the star only when its upper limit falls below the spindown limit
`h_0^sd`, and then `E_gw / E_rot  <  ( h_0^UL / h_0^sd )^2`.

## The source

An axisymmetric body does not radiate ([[quadrupole-formula]] needs a changing quadrupole
moment). Break the symmetry by a fractional equatorial deformation `epsilon`, and a star
spinning at `f_rot` radiates at

```
f_gw  =  2 f_rot
```

with amplitude

```
h_0  =  16 pi^2 G I_zz epsilon f_rot^2  /  ( c^4 d )
```

For a fiducial `I_zz = 1e38` kg m^2:

| `epsilon` | `f_rot` | `d` | `h_0` |
|---|---|---|---|
| `1e-6` | `100` Hz | `1` kpc | `4.23e-26` |
| `1e-6` | `300` Hz | `1` kpc | `3.81e-25` |
| `1e-6` | `100` Hz | `10` kpc | `4.23e-27` |
| `1e-8` | `100` Hz | `1` kpc | `4.23e-28` |

Head to head, distance wins: tripling the spin buys `9` and moving ten times
closer buys `10`. Continuous-wave searches nonetheless concentrate on fast pulsars
because of the population. Across the range of interest, spin frequencies span
roughly `10` to `716` Hz, so `f_rot^2` spans `5.1e3`, while distances span roughly
`0.1` to `20` kpc, so `1/d` spans `2.0e2`. The dynamic range in the squared term is
`26` times larger than the dynamic range in distance, so across real targets the
spin decides and the distance adjusts. For compact binaries the ordering is the
opposite: every source is at a different distance and they are much the same
otherwise.

Checked in `scripts/check_continuous_waves.py`: `check_the_strain_table`, `check_distance_wins_head_to_head_and_spin_wins_the_population`.

## The spindown limit

A pulsar is observed to slow down. Suppose, counterfactually, that all of its
rotational kinetic energy loss went into gravitational waves. That gives a
strict upper bound on `h_0` from timing alone, with no gravitational-wave data:

```
h_0^sd  =  ( 1 / d ) sqrt( 5 G I_zz |fdot_rot| / ( 2 c^3 f_rot ) )
```

For four representative pulsars:

| Pulsar | `f_rot` | `h_0^sd` | equivalent `epsilon` |
|---|---|---|---|
| Crab, J0534+2200 | `29.7` Hz | `1.42e-24` | `7.6e-4` |
| Vela, J0835-4510 | `11.2` Hz | `3.28e-24` | `1.8e-3` |
| J0537-6910 | `62.0` Hz | `2.91e-26` | `8.9e-5` |
| J0437-4715, millisecond | `173.7` Hz | `5.08e-27` | `6.3e-9` |

A search whose upper limit sits above `h_0^sd` adds no constraint: the bound was
already implied by the pulsar's measured slowdown. A search whose upper limit falls
below it establishes

```
E_gw / E_rot  <  ( h_0^UL / h_0^sd )^2
```

so beating the spindown limit by a factor of `2` in strain proves that
less than `25 %` of the observed slowdown is gravitational, and a factor of `10`
proves less than `1 %`. The rest must be magnetic dipole radiation, particle winds or
something else, a statement about neutron star physics obtained from a non-detection.

This is the same structure as
[[sky-localization-and-the-informative-non-detection]], where Virgo's null shrank a sky
map by `6.1`: a non-detection carries information when it excludes something
not already excluded, and for continuous waves that line is the spindown limit.

Checked in `scripts/check_continuous_waves.py`: `check_the_spindown_limits`, `check_the_equivalent_ellipticities`, `check_beating_the_limit_bounds_the_energy_fraction`.

## What the null results have reached

The bound is usually quoted as an ellipticity, by inverting the strain formula:

| `h_0` upper limit | `f_rot` | `d` | implied `epsilon <` |
|---|---|---|---|
| `1e-25` | `100` Hz | `1` kpc | `2.4e-6` |
| `1e-26` | `300` Hz | `0.2` kpc | `5.3e-9` |

The first row sits at the edge of what a neutron star crust can theoretically
sustain, of order `1e-5` to `1e-6` before the crust yields. Continuous-wave searches
have only recently become capable of excluding deformations that theory says could
exist, so a null result now constrains the equation of state rather than merely
the sky.

The millisecond pulsar row of the previous table is the extreme case. Its spindown
limit corresponds to `epsilon = 6.3e-9`, five orders of magnitude below the crustal
maximum, so beating it would require a deformation far smaller than anything a crust
needs to support. The spindown limit is easiest to beat where it is least
constraining and hardest where it would constrain most, because `h_0^sd` falls as
the spindown rate falls, and old recycled pulsars are the steadiest rotators known.

Checked in `scripts/check_continuous_waves.py`: `check_the_ellipticity_reach`.

## R-modes emit at a different frequency

A second mechanism produces continuous waves without any crustal deformation: a fluid
oscillation, the r-mode, radiating through the **current** quadrupole rather than the mass
quadrupole. Its frequency is not `2 f_rot` but approximately

```
f_gw  ~  (4/3) f_rot
```

A search tuned to `2 f_rot` does not cover it: at `f_rot = 300` Hz the
two predictions are `600` Hz and `400` Hz, and a targeted search with a band of a few
hertz around the first is nowhere near the second. A published null result for a
pulsar constrains the emission mechanism it searched for and not the other one, and
the two mechanisms differ by a factor of `1.5` in frequency, far outside any search
band.

Checked in `scripts/check_continuous_waves.py`: `check_r_modes_are_outside_a_two_f_search`.

## Inputs and output

Input: a spin frequency, a spindown rate, a distance and a moment of inertia. Output: a
strain to search for, and a limit above which searching is pointless. The moment of
inertia is assumed, not measured, at `1e38` kg m^2, and it enters `h_0` linearly and
`h_0^sd` as a square root, so a factor of two uncertainty in `I_zz` is a factor of two in
the inferred ellipticity and `1.41` in the spindown limit.

## Assumptions and domain of validity

The star is rigidly rotating, the deformation is stationary in the co-rotating frame, and
the emission is at exactly `2 f_rot`. Real signals are Doppler modulated by the Earth's
motion, which makes the search hard even though the source is simple, and glitches
break the phase coherence the search assumes. The spindown limit assumes the observed
`fdot` is entirely rotational energy loss, which is why it is a limit and not a
prediction.

## Conventions

`epsilon = (I_xx - I_yy)/I_zz` is the equatorial ellipticity. `h_0` is the amplitude of a
circularly polarised wave from a star viewed pole-on, and the observed amplitude is smaller
for other orientations. Published limits are quoted either on `h_0` or on an
orientation-averaged strain.

## Failure modes

1. **Quoting an upper limit that does not beat the spindown limit as a constraint.** It constrains nothing that pulsar timing had not already established.
2. **Comparing an `h_0` limit against an orientation-averaged one.** They differ by a factor that depends on inclination.
3. **Applying a `2 f_rot` search result to r-modes.** The frequencies differ by `1.5`.
4. **Treating the ellipticity bound as independent of `I_zz`.** It scales linearly with an assumed moment of inertia that has never been measured for any neutron star.
5. **Assuming distance dominates, as it does for mergers.** `h_0` goes as `f_rot^2/d`; a factor of ten in distance beats a factor of three in spin, but the observed population spans `26` times more dynamic range in `f_rot^2` than in `1/d`, so ranking targets by distance gets the ordering wrong.
6. **Reading a null result for known pulsars as a null result for the population.** A targeted search covers catalogued objects; most neutron stars in the Galaxy are not in any catalogue, which is why all-sky searches exist and why they are far less sensitive. See [[coherent-and-semicoherent-searches]].

## Boundary of this source

`Riles` reviews searches and results. It does not settle what ellipticity a neutron star
crust can actually sustain, an equation-of-state and crust-physics question not
covered here, against which the ellipticity bounds above are measured. It also does
not treat accreting systems, where the deformation
may be sustained by accretion rather than frozen in, and where the spindown-limit argument
does not apply in the same form.

## Source

Riles, K. (2023). *Searches for Continuous-Wave Gravitational Radiation*.
*Living Reviews in Relativity* **26**, 3. arXiv:2206.06447v2.
DOI 10.1007/s41114-023-00044-3. Open access.

Pulsar timing parameters are representative catalogue values used to evaluate the formulae
above.
