---
id: circular-binary-strain
title: Strain from a circular binary
layer: 01_fundamentals
version: 0.1.0
maturity: provisional
primary_source: flanagan-hughes-2005-v3
source_equations: ["4.39-4.45"]
requires: [quadrupole-formula, multipole-moments-and-radiation]
used_by: [pn-inspiral-phasing, matched-filtering-and-mismatch]
checks: scripts/check_circular_binary.py
---

## Purpose

Evaluate the quadrupole formula for the canonical source: two point masses on a
circular Newtonian orbit. This is the first quantitative waveform in the theory
and the bridge to layer 02.

## Core equations

Relative orbit in the `xy` plane, `x = R cos(Omega t)`, `y = R sin(Omega t)`,
`z = 0`, reduced mass `mu = m1 m2 / (m1 + m2)`, total mass `M = m1 + m2`:

```
Ibar_ij = mu ( x_i x_j - (1/3) R^2 delta_ij )                [FH Eq. (4.39)]

Ibar_ij = mu R^2  [ cos^2(Omega t) - 1/3    cos sin              0    ]
                  [ cos sin                 sin^2(Omega t) - 1/3 0    ]
                  [ 0                       0                   -1/3  ]
                                                             [FH Eq. (4.41)]

d^2 Ibar_ij/dt^2 = -2 Omega^2 mu R^2  [  cos(2 Omega t)   sin(2 Omega t)  0 ]
                                      [  sin(2 Omega t)  -cos(2 Omega t)  0 ]
                                      [  0                0               0 ]
                                                             [FH Eq. (4.42)]
```

Evaluated **on the `z` axis**, where the projection operators only remove the `zj`
components:

```
h^TT_ij = 2 d^2 Ibar_ij/dt^2 / r                             [FH Eq. (4.40)]

h = 4 mu Omega^2 R^2 / r = 4 mu M^(2/3) Omega^(2/3) / r      [FH Eq. (4.43)]
h = M^(5/3) Omega^(2/3) / r        for mu = M/4              [FH Eq. (4.44)]
```

using Kepler's third law `R^3 Omega^2 = M` in units `G = 1`. [`FH` footnote to
Sec. 4.4]

Numerical scalings [`FH` Eq. (4.45)]:

```
h ~ 1e-21 (M / 2 M_sun)^(5/3)   (1 hour / P)^(2/3)  (1 kpc / r)
h ~ 1e-22 (M / 2.8 M_sun)^(5/3) (0.01 s / P)^(2/3)  (100 Mpc / r)
```

with `P = 2 pi / Omega` the **orbital** period.

## Two facts the paper leaves implicit

**1. The GW frequency is twice the orbital frequency.** `Ibar_ij` is quadratic in
the coordinates, so its second derivative oscillates at `2 Omega`, visible
directly in Eq. (4.42). Therefore `f_GW = 2 f_orb`. **[verified]** This is the
factor of 2 that `gw-conventions-crosswalk` axis 8 exists to guard, and it is the
single most common source of a factor of 4 in a PN expansion parameter.

**2. Equation (4.43) already contains the chirp mass.** With
`M_chirp = (m1 m2)^(3/5) / M^(1/5) = mu^(3/5) M^(2/5)`,

```
mu M^(2/3) = M_chirp^(5/3)      exactly                      **[verified]**
```

so Eq. (4.43) is `h = 4 M_chirp^(5/3) Omega^(2/3) / r`. The paper never names the
chirp mass, but this is the combination, and it is why the amplitude depends on
only one mass parameter at leading order. Layer 02 attaches here.

## Two typographical errors in v3

Both are demonstrable from the paper's own definitions, and both survive into the
corrected v3.

**Eq. (4.41), the `(2,2)` entry** is printed as `cos^2(Omega t) - 1/3`. It must be
`sin^2(Omega t) - 1/3`. As printed the tensor has trace
`mu R^2 (2 cos^2(Omega t) - 1)`, which is non-zero, contradicting Eq. (4.19) which
defines this object to be trace free. **[verified]** The printed Eq. (4.42) is the
second derivative of the **corrected** Eq. (4.41), which confirms the error is in
typesetting rather than in the physics.

**Eq. (4.42), the `(2,1)` entry** is printed as `-sin(2 Omega t)`. It must be
`+sin(2 Omega t)`. As printed the matrix is not symmetric, which is impossible for
a second moment of a mass distribution built from Eq. (4.17). **[verified]**

Neither error propagates into Eq. (4.43), because that quotes the magnitude of a
typical non-zero component and the diagonal entries are correct.

## Inputs

| Symbol | Meaning |
|---|---|
| `m1`, `m2` | component masses, giving `M = m1 + m2` and `mu = m1 m2 / M` |
| `R` | orbital separation, or equivalently `Omega` via Kepler |
| `Omega` | orbital angular frequency, **not** the GW angular frequency |
| `r` | distance to the observer |

## Output

`h`, the magnitude of a typical non-zero component of `h^TT_ij`, dimensionless,
for an observer **on the orbital angular momentum axis**.

## Assumptions and domain of validity

1. Everything inherited from [[quadrupole-formula]]: weak field, slow motion,
   radiation zone, leading multipole.
2. **Circular orbit.** No eccentricity.
3. **Newtonian orbital dynamics**, via Kepler's third law. The orbit is treated as
   fixed; there is no radiation reaction here, so no inspiral and no chirp.
4. **Point masses.** No tides, no spins, no finite-size effects.
5. **Observer on the `z` axis.** This is the critical one. See below.

## Failure modes

1. **Quoting Eq. (4.43) as a sky-averaged or inclination-averaged amplitude.** It
   is evaluated on the orbital angular momentum axis, that is face-on, which is
   the **optimal** orientation. An edge-on binary at the same distance is weaker,
   and the sky-and-inclination average is smaller still. Using Eq. (4.43) for a
   population estimate overestimates it.
2. **Reading `P` in Eq. (4.45) as the GW period.** It is the orbital period,
   `P = 2 pi / Omega`. The GW period is `P/2`.
3. **Reading `M^(5/3)` in Eq. (4.44) as the chirp mass scaling in general.** That
   form assumes `mu = M/4`, equal masses, where `M_chirp = M / 4^(3/5)`. The
   general statement is `mu M^(2/3) = M_chirp^(5/3)`, above.
4. **Using the printed Eq. (4.41) or Eq. (4.42).** See the typographical errors
   above.
5. **Expecting a chirp.** There is none in this calculation. `Omega` is constant.
6. **Treating `h` as a single number rather than a polarization pair.** On axis
   the wave is circularly polarized and both `h+` and `hx` are non-zero.

## Boundary of this source

`FH` gives the amplitude only. There is **no** inclination dependence, **no**
`(1 + cos^2 iota)/2` and `cos iota` polarization factors, **no** energy loss,
**no** `dOmega/dt`, and **no** chirp. Those are Peters & Mathews (1963) and
Peters (1964) for the leading order, and Blanchet's *Living Reviews* for the
series. Layer 02.

## Source

Flanagan & Hughes (2005), arXiv:gr-qc/0501041**v3**, Sec. 4.4, Eqs. (4.39)-(4.45).
