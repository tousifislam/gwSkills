---
id: chirp-mass
title: The chirp mass, and which frame it is in
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["12"]
requires: [circular-binary-flux, circular-binary-strain]
used_by: [circular-orbital-decay, taylor-approximants]
checks: scripts/check_orbital_decay.py
---

## Purpose

Name the one mass combination that controls the leading-order inspiral, say why it
is that combination and not another, and settle the redshift factor that makes it
mean two different things in two different papers.

## Definition

```
M_c = ( m1 m2 )^(3/5) / ( m1 + m2 )^(1/5)
    = mu^(3/5) M^(2/5)
    = nu^(3/5) M                       with nu = mu/M
```

## Why this combination

Two independent leading-order results collapse onto the same product, and it is
the same product:

```
mu M^(2/3) = M_c^(5/3)                 exactly, for every mass pair   **[verified]**
```

- **Amplitude.** [[circular-binary-strain]] gives `h = 4 mu M^(2/3) Omega^(2/3) / r`,
  which is `4 M_c^(5/3) Omega^(2/3) / r`. Flanagan & Hughes Eq. (4.43) already
  contains the chirp mass; it simply never names it.
- **Flux.** [[circular-binary-flux]] gives `F = (32/5)(c^5/G)(G M_c Omega/c^3)^(10/3)`.
- **Phasing.** [[circular-orbital-decay]] gives
  `df/dt = (96/5) pi^(8/3) M_c^(5/3) f^(11/3)` in geometric units.

At leading order the two component masses enter **only** through `M_c`. That is
the reason a low-SNR inspiral measures `M_c` precisely and the mass ratio badly:
separating `m1` from `m2` requires the PN corrections, which enter at relative
order `x`.

The `-1/5` power of the total mass is what makes `M_c` weakly dependent on the
mass ratio. For fixed `M`, `M_c` varies only by a factor `4^(3/5) = 2.30` between
equal masses and the extreme limit.

## Which frame

**This is the axis the literature leaves ambiguous, and it is settled
here.** A source at redshift `z` has all its timescales dilated, so every frequency
in the observed waveform is redshifted. Because the leading-order waveform depends
on mass and frequency only through the dimensionless combination `G M_c f / c^3`,
a redshift is **exactly degenerate** with a rescaling of the mass:

```
M_c^detector = (1 + z) M_c^source                              **[verified]**
```

Consequences that follow, and that are the reason this matters:

1. **A gravitational-wave observation of an inspiral measures the detector-frame
   chirp mass and nothing else.** The source-frame mass requires an independent
   redshift, which for a dark source means a cosmology and a luminosity distance.
2. **The degeneracy is exact at leading order.** It is not a measurement
   limitation that better data removes. Breaking it needs a scale in the source,
   such as a tidal deformability or a matter counterpart.
3. Catalogue mass tables are source-frame; search template banks are
   detector-frame. Comparing them without the `(1+z)` is a systematic error that
   grows with distance and is zero for nearby events, which is what makes it easy
   to miss.
4. The same factor applies to `M`, `m1`, `m2` and every other mass. It is not
   special to `M_c`.

## Inputs and output

Input: `m1`, `m2` in any consistent mass unit, plus `z` if a frame conversion is
wanted. Output: `M_c` in the same unit.

## Assumptions and domain of validity

- The collapse onto `M_c` alone is **leading order only**. At 1PN and beyond, `nu`
  appears independently. A statement like "the inspiral depends only on the chirp
  mass" is true at Newtonian order and false for any real analysis.
- The redshift degeneracy assumes the waveform depends on `(M, f)` only through
  `M f`. That holds for the point-mass inspiral and fails once tides enter, which
  is what makes neutron stars usable as a distance ladder.

## Conventions

- Some literature writes `M_chirp`, `Mc`, or the script `M`. `nu = mu/M` is the
  symmetric mass ratio, `q = m2/m1 <= 1` is the mass ratio. **The `q` against `1/q`
  conflict and the component ordering are a live ambiguity**, and this file settles it
  for the repository.
- `M_c` in geometric units of seconds is `M_c/M_sun * 4.92549e-6 s`. See
  [[conventions-and-units]].

## Failure modes

1. **Mixing detector-frame and source-frame masses.** The commonest systematic in
   population work. Silent for nearby sources, order-unity at `z ~ 1`.
2. **Claiming the inspiral depends only on `M_c`.** True at leading order only.
3. **Using `M_c` where the expression actually needs `mu` and `M` separately**, for
   instance the flux at fixed separation rather than at fixed frequency. See
   [[circular-binary-flux]] failure mode 2.
4. **Computing `M_c` from a total mass and a mass ratio without checking the ratio
   convention.** `q` and `1/q` give different `m1`, `m2` but, as it happens, the
   same `M_c`; they give different everything else.
5. **Assuming a measured `M_c` plus a measured `M` determines the components.** It
   does, but `M` is measured far worse, so the uncertainty is dominated by the
   quantity you did not measure well.

## Boundary of this source

The mass-ratio and spin information that breaks the leading-order degeneracy lives
in the PN phasing series, which is [[taylor-approximants]] and layer 03. Cosmological
inference of `z` from a gravitational-wave luminosity distance is layer 08.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Eq. (12) and the
surrounding discussion, where the combination `m1 m2 / (m1+m2)^(1/3)` appears in
the orbital decay. The identity `mu M^(2/3) = M_c^(5/3)` and the redshift
degeneracy are derived and verified here.
