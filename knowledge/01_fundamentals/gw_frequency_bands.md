---
id: gw-frequency-bands
title: Frequency bands, and why each edge is where it is
layer: 01_fundamentals
version: 0.2.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["6.1-6.8"]
requires: [circular-binary-strain]
used_by: [cmb-and-inflationary-background]
checks: scripts/check_frequency_bands.py
superseded_numbers: true
---

## Purpose

Record the permanent scaling relations and the **reasoning that sets each band
edge**, and quarantine the 2005 observational numbers.

> **Every numerical estimate of a rate, a sensitivity, or a detection status in
> `FH` Sec. 6 is obsolete and must not be quoted.** `FH` was written before the
> first direct detection. The scalings below are not obsolete, and neither is the
> band-edge reasoning, which is the most reusable content in the section: **the
> edges are set by physics and by observing strategy, not by 2005 technology.**

## The maximum frequency of a compact source

For a source of mass `M` and size `R` the natural frequency is
`f_GW ~ (1/2pi) sqrt(G M / R^3)`. Since `R >= 2 G M / c^2`,

```
f_GW(M) < (1 / (4 sqrt(2) pi)) c^3 / (G M)
        ~ 1e4 Hz ( M_sun / M )                                [FH Eq. (6.1)]
```

**[verified]** This is a hard upper bound, and most sources sit well below it,
being larger than `2GM/c^2` for most of their evolution. It is why the bands below
are mass bands as much as frequency bands.

## The four bands, and their edges

| Band | Range | Instrument |
|---|---|---|
| High frequency | `1 Hz` to `1e4 Hz` | ground-based interferometers |
| Low frequency | `1e-5 Hz` to `1 Hz` | space-based interferometers |
| Very low frequency | `1e-9 Hz` to `1e-7 Hz` | pulsar timing |
| Ultra low frequency | `1e-18 Hz` to `1e-13 Hz` | CMB polarization |

[`FH` Sec. 6]

### High frequency, `1 Hz` to `1e4 Hz`

- **Low edge.** Mechanical coupling to ground vibration is extremely difficult to
  suppress, and gravitational coupling to ground motion, human activity and
  atmospheric density is **probably impossible** to suppress. [`FH` Sec. 6.1, Refs.
  46-48] That is Newtonian noise, and
  [[geodesic-deviation-and-detector-response]] explains why it is not shieldable:
  it enters `R_itjt` on the same footing as the wave.
- **High edge.** Not an instrumental limit. **No plausible source radiates above a
  few kHz**, because Eq. (6.1) requires such a source to be under about a solar
  mass and yet extremely compact, and no gravitationally collapsed objects are
  known in that mass range, observationally or theoretically. [`FH` Sec. 6.1]
  **[verified]**: `f_GW = 1e4 Hz` requires `M <= 1.14 M_sun`.

This band corresponds roughly to the audio band of the human ear, which is why
these sources are audible when converted to sound.

### Low frequency, `1e-5 Hz` to `1 Hz`

- **This band is unreachable from the ground at any cost.** Even with perfect
  isolation from local ground motion, gravity-gradient coupling to fluctuations in
  the local mass distribution limits a ground-based instrument to `f >~ 1 Hz`.
  [`FH` Sec. 6.2] The only option is space.

Three structural consequences of a space-based arm length of order `1e6` km, all
permanent and all still true of any such mission:

1. **No Fabry-Perot cavities.** Diffraction spreads the beam over roughly 20 km by
   the time it reaches the far spacecraft, so only a portion of the wavefront is
   collected and interfered with a local laser. Each spacecraft produces two data
   streams.
2. **The arms are not constant.** Orbital dynamics change the separations by about
   1 percent, which is enormously larger than the picometre-scale displacements a
   wave produces. The variation is slow and smooth and well modelled, which is what
   makes the measurement possible at all, and it is the reason time-delay
   interferometry exists.
3. **The constellation rolls as it orbits.** That annual motion modulates the
   measured waveform, and the modulation encodes the source's sky position. **Sky
   localization for a single space-based detector comes from this modulation, not
   from triangulation across a network**, which is the opposite of the ground-based
   case.

### Very low frequency, `1e-9 Hz` to `1e-7 Hz`

Millisecond pulsars are exquisitely precise clocks, and a gravitational wave drives
oscillations in pulse arrival times. [`FH` Sec. 6.3, after Sazhin and Detweiler]

**Both edges are set by the dataset, not by the instrument.**

- **High edge** `~1e-7 Hz`: the radio data must be integrated for at least several
  months. **[verified]** A three-month integration corresponds to `1.3e-7 Hz`.
- **Low edge** `~1e-9 Hz`: millisecond pulsars have only been observed for a few
  decades, and **one cannot observe a periodicity longer than the span of one's
  dataset**. **[verified]** A thirty-year span corresponds to `1.1e-9 Hz`.

The band therefore **widens on its own as the datasets lengthen**, which is a
property no other band has.

### Ultra low frequency, `1e-18 Hz` to `1e-13 Hz`

Better described by wavelength: `1e-5 H0^-1 <~ lambda <~ H0^-1`, so these waves
oscillate on scales comparable to the size of the observable universe.
**[verified]** against `H0^-1 = 1.32e26 m`. See
[[cmb-and-inflationary-background]] for the physics and for how they are measured.

## Scalings worth keeping

**Continuous waves from a deformed neutron star:**

```
h ~ (G / c^4) I f^2 epsilon / r                               [FH Eq. (6.2)]
```

with `I` the moment of inertia, `f` the wave frequency, and
`epsilon = (I_xx - I_yy)/I` the fractional distortion. Coherently tracking `N`
cycles boosts the signal-to-noise ratio by `~ sqrt(N)`.

**Spin-up versus gravitational spin-down for an accreting neutron star:**

```
(dJ/dt)_spin-up   ~ R^2 Omega_* Mdot                          [FH Eq. (6.3)]
(dJ/dt)_spin-down ~ Omega^5      (quadrupole emission)        [FH Eq. (6.4)]
```

Because the spin-down torque grows as `Omega^5`, the equilibrium spin is
**insensitive to the accretion rate**: balancing the two gives
`Omega ~ Mdot^(1/5)`, so a factor of 100 in accretion rate moves the equilibrium
spin by only 2.5. **[verified]** This is the mechanism proposed by Wagoner and
revived by Bildsten to explain the observed clustering of accreting neutron-star
spins.

**Stochastic backgrounds:**

```
Omega_gw(f) = (1 / rho_crit) d rho_gw / d ln f                [FH Eq. (6.5)]
f_peak ~ 100 Hz ( T / 1e5 TeV )                               [FH Eq. (6.6)]
h ~ f^(-3/2) sqrt( Omega_gw(f) delta_f )                      [FH Eq. (6.7)]
```

with `rho_crit = 3 H_0^2 / (8 pi G)`. Equation (6.7) grows sharply with decreasing
frequency at fixed `Omega_gw`, which is why the strongest limits come from the
low-frequency end. **A stochastic background looks exactly like noise**, so it is
measured by cross-correlating separated sites, never in a single detector.

`FH` Eq. (6.8) is a 2005 pulsar-timing upper limit on `Omega_gw h_100^2`. **The
number is superseded and is deliberately not reproduced here.** The method it
represents, and the fact that pulsar timing sets better limits on `Omega_gw` in its
band than any interferometer can, are permanent.

## Why gravitational-wave astronomy differs from electromagnetic

`FH` Sec. 6 opens with five structural contrasts. They are technological in none
of their parts and are the most reusable content in the section.

- **Weak interaction with matter.** Propagation is essentially unabsorbed, so
  optically hidden processes are visible. The same weakness makes detection hard,
  and means the best sources are the least understood.
- **Wavelength comparable to or larger than the source.** The radiation does not
  resolve the system, so **gravitational waves cannot form an image**. The two
  polarizations are better thought of as a stereophonic description of the
  source's bulk dynamics.
- **Phase coherence.** Gravitons in a burst are generated by the same bulk motion,
  where photons are usually generated by many independent atomic events. Matched
  filtering therefore extends the reach by roughly the square root of the number of
  cycles.
- **The observable falls as `1/r`, not `1/r^2`**, because the measured quantity is
  strain, not energy flux. Doubling the sensitivity doubles the range and increases
  the accessible volume by 8, so **each factor of two in sensitivity is worth
  roughly an order of magnitude in event rate**. **[verified]**
- **Nearly all-sky sensitivity, poor angular resolution.** The opposite of a
  pointed telescope, and again analogous to hearing rather than sight.

## Failure modes

1. **Quoting any rate, sensitivity or detection status from this file or from
   `FH` Sec. 6.** They are from 2005.
2. **Treating a band edge as a technology limit when it is not.** The high edge of
   the ground-based band is set by the absence of sources, and both pulsar-timing
   edges are set by the observing span.
3. **Using Eq. (6.1) as a prediction rather than a bound.**
4. **Expecting a space-based detector to localize by triangulation.** A single
   constellation localizes by the annual modulation of its own orbit.
5. **Assuming a stochastic background is detectable in one instrument.** It is
   indistinguishable from noise there.
6. **Applying Eq. (6.7) without the proportionality constants**, which `FH` omits.
7. **Carrying the imaging intuition over from electromagnetic astronomy.**

## Boundary of this source

Everything observational. Current sensitivities and rates, the detected
population, modern pulsar-timing evidence for a background, and time-delay
interferometry are all outside this paper by two decades. Layers 06 and 08.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 6, Eqs. (6.1)-(6.8), and
the band-edge discussions in Secs. 6.1 through 6.4.
