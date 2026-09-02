---
id: antenna-patterns-and-network-geometry
title: One fifth is not universal, and blind spots cannot be averaged away
layer: 01_fundamentals
version: 0.1.0
maturity: validated
primary_source: arXiv:gr-qc/0008066
source_equations: ["B1", "B6", "B9", "B10", "B13", "B17"]
requires:
  - geodesic-deviation-and-detector-response
used_by: []
checks:
  - scripts/check_antenna_patterns.py
---

## Purpose

`geodesic_deviation_and_detector_response.md` establishes *why* `R_itjt` is the
measured quantity. This file supplies the **geometry** that turns it into a number:
the detector tensor, the antenna patterns, their sky averages, and the network timing
that follows. It exists because two of these results are routinely quoted in a form
that is wrong for detectors now being built.

## Core equations

The detector tensor for arms along unit vectors `nx`, `ny`, `ABCF` Eq. (B6):

```
D_ij = (1/2) ( nx_i nx_j  -  ny_i ny_j )
```

and the antenna patterns are its contraction with the polarization tensors,
`ABCF` Eqs. (B7)-(B10):

```
F+ = D_ij e+_ij          Fx = D_ij ex_ij
```

`ABCF` Eqs. (B11)-(B17) build `nx`, `ny` from the site's geodetic position and arm
azimuths, and everything below is **[verified]** by reconstructing `lal`'s stored
`detector.response` from site geometry alone.

## Sky averaging: the `1/5` is conditional

Averaging over sky **and** polarization angle,

```
< F+^2 >  =  < Fx^2 >  =  (1/5) sin^2(zeta)
```

with `zeta` the **opening angle between the arms**. For a 90-degree interferometer
this is the familiar `1/5`.

This result is standard but is **not** in `ABCF`, so rather than cite a closed
textbook it is established here by direct numerical averaging over a `150 x 300` sky
grid with the `psi` average done analytically. **[verified]**:

| Detector | opening angle | `<F+^2>` |
|---|---|---|
| H1 | 90.0000 deg | 0.200000 |
| V1 | 90.0000 deg | 0.199999 |
| K1 | 90.0005 deg | 0.200001 |
| **E1 (Einstein Telescope)** | **60.0000 deg** | **0.150000** |

**Einstein Telescope's arms open at 60 degrees, so its sky average is `3/20`, not
`1/5`**, and `sin^2(60 deg)/5 = 0.150000` reproduces it exactly. **Using `1/5` for ET
overestimates the single-interferometer response by 33 percent**, and the same applies
to any triangular geometry.

**The `psi` average is not optional.** At fixed `psi` the sky averages of `F+^2` and
`Fx^2` genuinely differ; only after averaging over `psi` do they agree.

## Blind spots are real, and polarization-independent

Minimizing `F+^2 + Fx^2` over 50,000 random sky positions for H1 reaches below `1e-4`,
which is zero to sampling resolution. **[verified]**

Because **`F+^2 + Fx^2` is independent of `psi`**, a source at a null is invisible to
that detector **at every polarization angle**. **This cannot be averaged away.** It is
the concrete reason a single detector cannot localize, and why a two-detector network
has degenerate sky regions.

## Network timing

The delay from the Earth centre to a detector at position `d` for a source in
direction `s`:

```
dt  =  -( d . s ) / c
```

**[verified]** to `1e-15 s` against `lal.TimeDelayFromEarthCenter`. Maximum
inter-detector delays, **[verified]**:

| pair | baseline | max delay | baseline light time |
|---|---|---|---|
| H1-L1 | 3001.8 km | 10.012 ms | 10.013 ms |
| H1-V1 | 8180.7 km | 27.282 ms | 27.288 ms |
| L1-V1 | 7929.0 km | 26.445 ms | 26.448 ms |

The maximum tracks the baseline light-travel time to better than 0.03 percent, as it
must, the extremum occurring for a source along the baseline. **Use this as a sanity
check: a recovered delay exceeding the baseline light time is unphysical**, and is a
common symptom of a sign error in the Greenwich hour angle.

## Inputs and output

**Input**: a detector's geodetic position and arm azimuths, or its stored response
tensor; a sky direction `(ra, dec)`, a polarization angle `psi`, and a GPS time.
**Output**: `F+`, `Fx`, and the Earth-centre time delay.

`lal.CachedDetectors` holds 20 entries indexed by `lal.LALDetectorIndex*`, including
current instruments, historical ones, resonant bars and four Einstein Telescope
entries. **Select by `frDetector.prefix`, not by index**, for code that survives a
LALSuite update.

## Conventions

`ABCF` Eq. (B17) writes the arm direction with `cos(psi_x)` on the East basis vector,
so its azimuth is measured North of East, while `LAL` stores compass azimuths from
North towards East: `azimuth_LAL = pi/2 - psi_ABCF`. **[verified]** by reconstruction.
The polarization angle agrees exactly, `psi_LAL = +psi_ABCF`, **[verified]** to
`4.4e-16`.

## Failure modes

1. **Using `<F+^2> = 1/5` for a non-orthogonal detector.** It is `sin^2(zeta)/5`, and
   for Einstein Telescope that is `3/20`.
2. **Averaging over sky but not polarization.** The two patterns differ at fixed
   `psi`.
3. **Treating a blind spot as a polarization effect that averages out.** `F+^2 + Fx^2`
   is `psi`-independent, so a null is a null for every source orientation.
4. **Accepting an inter-detector delay larger than the baseline light time.** It is
   unphysical and usually a Greenwich-hour-angle sign error.
5. **Using `ABCF` Eq. (B13) as printed.** See `references/sources.md`: the local
   radius is missing its squares and is wrong by about 1000 km at mid-latitudes.
6. **Mixing `ABCF` and `LAL` arm azimuths.** They differ by `pi/2`.
7. **Indexing `lal.CachedDetectors` by position.** Use the prefix.

## Boundary of this source

Everything here is the **long-wavelength limit**, valid while the arm length is much
shorter than the gravitational wavelength; the transfer function that rolls off as
`L` approaches `lambda`, needed for LISA and for kHz analysis, is not covered.
`ABCF` treats interferometers only, so resonant-bar detector tensors are outside it,
as is time-delay interferometry for space-based detectors.

## Source

Anderson, W. G., Brady, P. R., Creighton, J. D. E. and Flanagan, E. E. (2001). "An
excess power statistic for detection of burst sources of gravitational radiation."
*Phys. Rev. D* **63**, 042003. arXiv:gr-qc/0008066. **Open access.** Appendix B.

This is the reference `lal/DetResponse.h` names for its detector response algorithm.
All `LAL` claims are established by numerical experiment in
`scripts/check_antenna_patterns.py`, against LALSuite 7.26.
