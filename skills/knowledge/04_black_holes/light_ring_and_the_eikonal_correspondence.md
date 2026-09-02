---
id: light-ring-and-the-eikonal-correspondence
title: The light ring, and why a ringdown frequency is an orbital frequency
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["1.4.24", "1.4.26", "1.4.27", "2.3.29", "2.3.30"]
requires:
  - quasinormal-mode-definition
  - schwarzschild-qnm-spectrum
used_by:
  - black-hole-spectroscopy
checks:
  - scripts/check_light_ring.py
---

## Purpose

`schwarzschild_qnm_spectrum.md` gives the quasinormal frequencies as the output of
an eigenvalue problem. This file explains **where those numbers come from**: they
are the orbital frequency and the instability timescale of the unstable circular
null orbit. That correspondence is what makes a ringdown frequency interpretable
rather than merely computed, and it is the reason a QNM measurement probes the
light ring rather than the horizon.

## Core equations

For Schwarzschild, null circular motion exists at a single radius, `CG` Eq. (1.4.24):

```
r_LR = 3M
```

**It is a maximum of the potential, so the orbit is unstable.** Perturbing
`r = 3M + delta` gives exponential divergence `delta ~ e^(lambda t)` with, `CG`
Eq. (1.4.26),

```
lambda = sqrt( V'' f^2 / (2 E^2) )  =  1 / (3 sqrt(3) M)
```

and the orbital frequency seen from infinity is

```
Omega_LR = phidot / tdot = 1 / (3 sqrt(3) M)
```

**`lambda = Omega_LR` exactly**, **[verified]** by deriving both from the geodesic
equations rather than transcribing. **For Schwarzschild the light ring decays in
exactly one radian of orbit.** This is special to Schwarzschild: the two quantities
are independent functions of spin in Kerr, and their equality here is what makes
the Schwarzschild quality factor an `O(1)` number.

## The correspondence

In the eikonal limit the wave potential of `CG` Eq. (2.3.29) peaks at the light ring,

```
r_peak = 3M + M (1 - s^2)/(3 l^2) + O(l^-3)
```

so a large-`l` perturbation is a wave packet trapped at the light ring, leaking on
the instability timescale. Hence

```
omega_(l n)  ~  ( l + 1/2 ) Omega_LR  -  i ( n + 1/2 ) lambda
```

**[verified]** against exact Schwarzschild quasinormal frequencies from the `qnm`
package. The convergence is the point:

| `l` | exact `M omega` | eikonal | error, real | error, imaginary |
|---|---|---|---|---|
| 2 | `0.3737 - 0.0890i` | `0.4811 - 0.0962i` | 28.8% | 8.2% |
| 3 | `0.5994 - 0.0927i` | `0.6736 - 0.0962i` | 12.4% | 3.8% |
| 5 | `1.0123 - 0.0949i` | `1.0585 - 0.0962i` | 4.6% | 1.4% |
| 10 | `1.9968 - 0.0959i` | `2.0207 - 0.0962i` | 1.2% | 0.4% |
| 20 | `3.9330 - 0.0961i` | `3.9452 - 0.0962i` | 0.3% | 0.1% |

**[verified]**, and the error falls as `l^-2`. **The damping rate converges much
faster than the frequency**, because `Im(omega)` is already `l`-independent at
leading order while `Re(omega)` carries the whole `l` dependence.

**Note what this means for the modes we actually observe.** At `l = 2`, the
astrophysically dominant mode, the eikonal formula is wrong by 29% in frequency.
The correspondence is an *interpretation*, correct in structure and asymptotically
correct in value, and **it must never be used as a numerical shortcut for `l = 2`.**

## What the correspondence buys

1. **The ringdown is a light-ring phenomenon, not a horizon phenomenon.** The wave
   is trapped at `3M`, not at `2M`. A measurement of the ringdown constrains the
   spacetime near the light ring, and only indirectly the horizon. **This is the
   single most important caveat in claiming that a ringdown detection tests the
   existence of a horizon.**
2. **Any compact object with a light ring rings down similarly at early times.**
   The prompt ringdown is set by the light ring, so a horizonless object with the
   same light ring produces the same initial signal, differing only later. That is
   the origin of echoes, and the reason the ringdown alone cannot establish a
   horizon.
3. **The ISCO at `6M` and the light ring at `3M` are separate radii.** Matter
   cannot orbit inside `6M`, so **the light ring sits in a region kept relatively
   free of matter**, which is why the ringdown is comparatively clean.
4. `1/lambda = 3 sqrt(3) M = 0.77 ms` at `30 M_sun`, so ringdown physics is a
   millisecond phenomenon for stellar-mass holes.

## Assumptions and domain of validity

1. **Schwarzschild.** In Kerr the light ring splits into prograde and retrograde
   branches, `Omega_LR` and `lambda` become independent, and the correspondence
   requires the full geodesic quantities. The equality `lambda = Omega_LR` does not
   survive.
2. **Eikonal, `l >> 1`.** See the table; `l = 2` is not in this regime.
3. **Fundamental overtones.** The `(n + 1/2)` structure is a WKB result and
   degrades for large `n`, where the highly damped limit takes over.
4. **Vacuum, spherical symmetry** for the statement that the light ring is unique.
5. The correspondence is **asymptotic, not exact**, and there is no `l` at which it
   becomes an identity.

## Failure modes

1. **Using the eikonal formula to compute an `l = 2` ringdown frequency.** It is
   29% high. Use `qnm` or a fit.
2. **Claiming a ringdown detection proves a horizon exists.** It probes `3M`. See
   point 2 above.
3. **Quoting `1/lambda` as the ringdown damping time.** The `n = 0` damping time is
   `2/lambda = 6 sqrt(3) M`, because `Im(omega) = (n + 1/2) lambda` carries the
   factor `1/2`. At `30 M_sun` that is `1.54 ms`, not `0.77 ms`. `CG` prints the
   formula `1/lambda` next to the number `1.5 ms`; the number is right and the
   formula is not. See `references/sources.md`.
4. **Carrying `lambda = Omega_LR` into Kerr.** It is a Schwarzschild accident.
5. **Reading `r_peak = 3M` as exact.** It is `3M` only in the eikonal limit, and
   the offset depends on the spin weight `s`.
6. **Assuming the light ring is where the wave is emitted.** It is where the wave
   is *trapped*; the excitation depends on the source, which is
   `excitation_factors.md`.

## Boundary of this source

`CG` derives the Schwarzschild light ring and states the eikonal correspondence.
The Kerr generalization in terms of the spherical photon orbits, the geodesic
expansion coefficients that give the subleading `1/l` corrections, the WKB
derivation that produces the `(n + 1/2)`, and the known counterexamples where the
correspondence fails despite a light ring being present, are all outside it.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. Lecture notes from *Beyond the Horizon: Testing the Black Hole
Paradigm*, ICTS-TIFR Bengaluru, March 2025. **Open access.** Secs. 1.4.1, 2.3. Eqs. (1.4.24)-(1.4.27), (2.3.29), (2.3.30).

Exact quasinormal frequencies from the `qnm` package (Stein 2019), not from `CG`.
