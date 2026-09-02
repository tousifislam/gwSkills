# Sources for layer 01

## `FH`

Flanagan, É. É. and Hughes, S. A. (2005). "The basics of gravitational wave
theory." *New Journal of Physics* **7**, 204. DOI 10.1088/1367-2630/7/1/204.
arXiv:gr-qc/0501041.

Open access. Written as a tutorial for the *Spacetime 100 Years Later* special
issue edited by Richard Price and Jorge Pullin.

### Use v3, not the published version

| Version | Date | Status |
|---|---|---|
| v1 | 12 Jan 2005 | Eq. (4.23) wrong |
| v2 | 30 Apr 2005 | Eq. (4.23) wrong |
| **v3** | **5 Oct 2005** | **corrected, use this** |
| New J. Phys. 7, 204 | 2005 | Eq. (4.23) wrong; erratum published separately |

The arXiv comment field for v3 reads: *"49 pages, 3 figures. For special issue of
New Journal of Physics, 'Spacetime 100 Years Later', edited by Richard Price and
Jorge Pullin. This version corrects an important error in Eq. (4.23); an erratum
is in press"*.

```
v1, v2, published:  h^TT_ij = (2/r) Ibar_kl'' P_ik P_jl
v3:                 h^TT_ij = (2/r) Ibar_kl'' [P_ik P_jl - (1/2) P_kl P_ij]
```

**The DOI resolves to the uncorrected version.** Anyone following the citation to
the journal, including any agent doing retrieval, gets a quadrupole formula that
is transverse but not traceless. This is documented in
`../tt_projection_operator.md` and reproduced by
`../scripts/check_quadrupole_erratum.py`.

### Two further typographical errors, still present in v3

Both are demonstrable from the paper's own definitions and are reproduced by
`../scripts/check_circular_binary.py`.

- **Eq. (4.41)**, the `(2,2)` entry, prints `cos^2(Omega t) - 1/3` where it must be
  `sin^2(Omega t) - 1/3`. As printed the tensor has non-zero trace, contradicting
  Eq. (4.19), which defines it to be trace free.
- **Eq. (4.42)**, the `(2,1)` entry, prints `-sin(2 Omega t)` where it must be
  `+sin(2 Omega t)`. As printed the matrix is asymmetric, which is impossible for
  a second moment built from Eq. (4.17).

Neither affects Eq. (4.43), which quotes only the magnitude of a typical non-zero
component.

### Sections used

| Section | Equations | Knowledge files |
|---|---|---|
| 1.1 | conventions, units | `conventions_and_units.md` |
| 2 | (2.1)-(2.28) | files 02 through 06 |
| 2.2 | (2.29)-(2.70) | `gauge_invariant_metric_decomposition.md`, `poisson_vs_wave_equations.md` |
| 2.3, App. A | (A.1)-(A.16) | `local_definition_of_gws.md` |
| 3 | (3.1)-(3.13) | files 10, 11 |
| 4 | (4.1)-(4.45) | files 12 through 17 |
| 5 | (5.1)-(5.41) | files 18 through 20 |
| 6 | (6.1)-(6.9) | `gw_frequency_bands.md` |

## Cross-checking references, not sources

These were consulted to confirm that a result is standard. No content in this
layer is constructed from them, and they are not redistributed.

- Misner, Thorne & Wheeler (1973), *Gravitation*, Ch. 35, for the second-order
  Einstein tensor and the Isaacson construction. `FH` cites Eq. (35.58b).
- Maggiore (2007), *Gravitational Waves Vol. 1*.
- Wald (1984), *General Relativity*, Sec. 7.5.

## Primary references for results `FH` cites but does not derive

- Isaacson, R. A. (1968). *Phys. Rev.* **166**, 1272. The effective stress-energy
  tensor, `FH` Ref. [54].
- Brill, D. R. and Hartle, J. B. (1964). The covariant averaging procedure used in
  `FH` Eq. (5.19), `FH` Ref. [53].
- Bardeen, J. M. (1980). The gauge-invariant perturbation formalism of which
  `FH` Sec. 2.2 is the flat-space limit, `FH` Ref. [41].
- Eddington, A. S. (1922). The first separation of physical from coordinate
  modes, quoted in `FH` Sec. 2.2, `FH` Ref. [40].

## Supplied elsewhere in this repository

`FH` stops where it stops. These were named as absences when this layer was
written and have since been covered; the pointers are here so a reader following a
boundary section is not sent looking for something that already exists.

| Named as missing | Now in |
|---|---|
| Quadrupole luminosity `dE/dt` and radiated angular momentum | `skills/knowledge/02_binary_dynamics/quadrupole_luminosity.md` |
| Orbital decay and the chirp | `skills/knowledge/02_binary_dynamics/circular_orbital_decay.md` |
| Inclination dependence of `h+` and `hx` | `skills/knowledge/02_binary_dynamics/inclination_and_polarization_amplitudes.md` |
| The chirp mass by name | `skills/knowledge/02_binary_dynamics/chirp_mass.md` |
| Post-Newtonian theory | `skills/knowledge/02_binary_dynamics/` (24 files) |
| Black hole perturbation theory and quasinormal modes | `skills/knowledge/04_black_holes/` (19 files) |
| Antenna pattern functions and the polarization angle | `antenna_patterns_and_network_geometry.md`, anchored on Anderson, Brady, Creighton & Flanagan (2001) |

`FH` Eq. (4.43) contains the combination `mu M^(2/3) = M_chirp^(5/3)` but never
names it; `chirp_mass.md` verifies the identity and names it.

## `ABCF`

Anderson, W. G., Brady, P. R., Creighton, J. D. E. and Flanagan, E. E. (2001).
*Phys. Rev. D* **63**, 042003. arXiv:gr-qc/0008066. **Open access.** Appendix B only;
the body of the paper is about burst detection statistics and is not used.

| Equation | Content | Knowledge file |
|---|---|---|
| (B1)-(B10) | polarization tensors, detector tensor, antenna patterns | `antenna_patterns_and_network_geometry.md` |
| (B11)-(B17) | WGS-84 vertex position, local basis, arm directions | `antenna_patterns_and_network_geometry.md` |

### Known error in `ABCF` Eq. (B13)

The local radius is printed as

```
R(phi) = a^2 ( a^2 cos(phi) + b^2 sin(phi) )^(-1/2)
```

and must carry squares:

```
R(phi) = a^2 / sqrt( a^2 cos^2(phi) + b^2 sin^2(phi) )
```

which is the standard WGS-84 normal radius of curvature. **The two agree exactly at
the equator and at the poles and differ by about 1000 km in between.** The squared
form reproduces `lal` `detector.location` to better than a centimetre for H1, L1 and
V1; the printed form does not. `scripts/check_antenna_patterns.py` asserts both halves
of that statement.

**No erratum is known to us.** This is recorded so that a reader following the
citation is not misled.

### Results stated without a citation

The sky-and-polarization average `<F+^2> = <Fx^2> = sin^2(zeta)/5` is standard but is
**not** in `ABCF`. Rather than cite a closed textbook it is established by direct
numerical averaging, including the `sin^2(zeta)` dependence that gives Einstein
Telescope `3/20` rather than `1/5`.

## Still needed

- **An explicit construction of the pseudotensor `t^ab`** of `FH` Eq. (4.26).
  Layer 02 records why it is needed, in
  `skills/knowledge/01_fundamentals/self_gravitating_sources.md`, but does not build
  it.
- **The Teukolsky equation itself**, `FH` Sec. 7 Eq. (7.2). Layer 04 uses its
  consequences without deriving it.
