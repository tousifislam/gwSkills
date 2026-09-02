# Sources for layer 04

## `BCS`

Berti, E., Cardoso, V. and Starinets, A. O. (2009). "Quasinormal modes of black
holes and black branes." *Classical and Quantum Gravity* **26**, 163001.
arXiv:0905.2975. **Open access.**

A 114-page topical review. Its scope is much wider than this layer: it covers
higher dimensions, anti-de Sitter and de Sitter backgrounds, black branes, the
gauge-gravity duality and the hydrodynamic limit. **This layer takes only the
asymptotically flat, four-dimensional, astrophysically relevant part.**

Sections used:

| Section | Content | Knowledge file |
|---|---|---|
| 1.2 | notation, `e^(-i omega t)`, `Im(omega) < 0`, overtone ordering | `quasinormal_mode_definition.md` |
| 2, 3.1, 3.2 | the eigenvalue problem, boundary conditions, incompleteness, Green's function poles | `quasinormal_mode_definition.md` |
| 5.1, Eqs. (83)-(85) | the Schwarzschild spectrum, `f` and `tau` scalings | `schwarzschild_qnm_spectrum.md` |
| 5.3, Eqs. (94), (95) | Kerr, Zeeman splitting, spheroidal symmetries, the mirror branch | `kerr_qnm_spectrum.md` |
| 9.7, 9.8 | spectroscopy, the three SNR criteria, inspiral-ringdown matching | `black_hole_spectroscopy.md` |
| 10.1, Eq. (167) | the highly damped limit and the `ln 3` coincidence | `schwarzschild_qnm_spectrum.md` |

## `CG`

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and Their
Environments: Consequences for Gravitational Wave Science." arXiv:2511.14841.
**Open access.** Lecture notes from *Beyond the Horizon: Testing the Black Hole
Paradigm*, ICTS-TIFR Bengaluru, March 2025. 110 pages, four parts.

**This layer takes Parts I, II and III.** Part IV, on environmental effects, is used
in `skills/knowledge/05_environmental_effects`.

| Section | Content | Knowledge file |
|---|---|---|
| 1.4.1, Eqs. (1.4.21)-(1.4.27) | the light ring, its instability and Lyapunov exponent | `light_ring_and_the_eikonal_correspondence.md` |
| 2.3, Eqs. (2.3.29), (2.3.30) | the potential peak and the eikonal correspondence | `light_ring_and_the_eikonal_correspondence.md` |
| 1.5, 1.5.1, Eqs. (1.5.52)-(1.5.65) | ergoregions, the Penrose process, irreducible mass | `irreducible_mass_and_energy_extraction.md` |
| 2.4, 2.5, Eqs. (2.5.41)-(2.5.53) | polarizability, and why black holes have none | `vanishing_tidal_love_numbers.md` |
| 2.6, 3.1.1 | the contour argument, prompt response, ringdown, tails | `black_hole_response_and_late_time_tails.md` |
| 3.3, Eqs. (3.3.25)-(3.3.28) | spectral instability, cavities, echoes | `spectral_instability_and_echoes.md` |
| 2.9, Eqs. (2.9.111)-(2.9.133) | superradiance, its thermodynamics, the exact model | `superradiance.md` |

### Factor of two at `CG` Eq. (1.4.27)

The light-ring instability timescale is printed as

```
1/lambda = 3 sqrt(3) M = 1.5 ms (M / 30 M_sun)
```

The expression and the number disagree: `3 sqrt(3) M` at `30 M_sun` is **0.77 ms**.
**The number is the physically relevant one and the formula is not.** Because the
eikonal damping rate is `(n + 1/2) lambda`, the `n = 0` ringdown decays as
`2/lambda = 6 sqrt(3) M = 1.54 ms`, which is what 1.5 ms refers to, and it agrees
with the exact `l = 2` Schwarzschild damping time of `11.24 M = 1.66 ms` to within
the accuracy of the eikonal approximation.

`scripts/check_light_ring.py` asserts both values and the factor relating them.

### Dimensional slip at `CG` Eq. (3.3.27)

The cavity quasinormal frequency is printed as

```
omega_QNM ~ 1/a - i 8 M / a^3
```

In geometric units, where `M` and `a` are both lengths, `M/a^3` has dimension
`1/length^2` and cannot be a frequency. **The correct power is `M^2`:**

```
omega_QNM ~ 1/a - i 8 M^2 / a^3
```

which is what `CG`'s own Eq. (3.3.27) gives when carried through:
`|A|^2 = |A_0|^2 (1 - 16 M^2 t/a^3)`, so `Im(omega) = -8 M^2/a^3`.
`scripts/check_response.py` derives it and asserts the dimensional argument.

The conclusion is unaffected: damping falls as `a^-3`, the quality factor grows as
`a^2`, and a larger cavity traps longer.

### Sign slip in the caption of `CG` Fig. 3.11

The caption writes the late-time decay as `t^(-2l+3)`. The body text in Sec. 3.1.1
has `t^(-2l-3)`, which is Price's law and is correct. Recorded so a reader working
from the figure is not misled.

## `EvdM`

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen.
https://the-center-of-gravity.com/documents/522/

| Section | Content | Knowledge file |
|---|---|---|
| 3.5, 3.5.1, Eqs. (3.5.1)-(3.5.11) | the Teukolsky master equation, Wald's theorem, separation | `teukolsky_equation.md` |
| 3.5.2, Eqs. (3.5.13)-(3.5.29) | tortoise coordinate, asymptotics, boundary conditions | `teukolsky_asymptotics_and_boundary_conditions.md` |
| 2.3, 2.4, Eqs. (2.3.5)-(2.4.6) | Killing tensor, Carter constant, separated geodesics | `kerr_geodesics_and_the_carter_constant.md` |
| 2.8, Eqs. (2.8.1)-(2.8.3) | equatorial null geodesics, impact parameter, shadow | `photon_orbits_and_the_black_hole_shadow.md` |
| 1.1, 1.2, Eqs. (1.2.1)-(1.2.8) | conformal transformations, Penrose diagrams, conformal infinity | `causal_structure_and_penrose_diagrams.md` |
| 1.3.1, 1.3.2, 1.4.1, Definition 1 | the definition of a black hole, collapse | `definition_of_a_black_hole.md` |

### Citing a document under active revision

**This source is not version-stable.** It carries no arXiv identifier and no DOI,
and its own Prelude states it is "very much under construction" and "will be updated
regularly". Every other source in this repository is pinned to a fixed arXiv
version.

The copy used here is dated **3 March 2026**, retrieved 2026-09-01, with

```
sha256 = 01e36a5dbdf70479a93f6c14ed674a2b75b9316f7a763a7eeace8ec8fa7ca5a9
```

**Equation numbers will drift.** They are recorded in the two files' frontmatter for
traceability, not as the basis of any claim: every result is derived in
`scripts/check_teukolsky.py` from the Kerr metric functions and the definitions,
so the checks survive renumbering. If a citation fails to resolve, the derivation
still stands and only the pointer needs updating.

### A numerical caution, not an error in the source

The impact parameter of an equatorial photon orbit is often written

```
b = -( r^3 - 3 M r^2 + a^2 r + a^2 M ) / ( a (r - M) )
```

**Numerator and denominator both vanish as `a -> 0`**, so evaluating it at small
spin loses precision catastrophically: at `a = 1e-12` it returns `5.19584` for a
quantity whose exact value is `3 sqrt(3) = 5.196152`.

`scripts/check_kerr_geodesics.py` uses the equivalent stable form obtained by
solving `Ptilde = 0` directly,

```
b = ( r^2 + a^2 + eps a sqrt(Delta) ) / ( a + eps sqrt(Delta) )
```

which is well conditioned at `a = 0` and reproduces `3 sqrt(3)` exactly.

## `BK`

Berti, E. and Klein, A. (2014). "Mixing of spherical and spheroidal modes in
perturbed Kerr black holes." *Phys. Rev. D* **90**, 064012. arXiv:1408.1860.
**Open access.**

Used for `spherical_spheroidal_mode_mixing.md`: Sec. II and Eq. (4), the
Press-Teukolsky leading-order expansion; Sec. III A, the numerical
spherical-spheroidal coefficients `mu^m_{l l' n'}`; and footnote 1, which measures
the inadequacy of the leading-order formula at 27 to 29 percent for
`mu^2_{2 3 n'}`.

`BK` tabulates both spherical-spheroidal and spheroidal-spheroidal coefficients
for `l <= 7`, `0 <= n' <= 7`, and `j` up to `0.999`. This layer carries the
structure and the dominant `(2,3)` and `(3,2)` cases, not the tables.

## `JF`

Jiménez-Forteza, X., Keitel, D., Husa, S., Hannam, M., Khan, S. and Pürrer, M.
(2017). "Hierarchical data-driven approach to fitting numerical relativity data for
nonprecessing binary black holes with an application to final spin and radiated
energy." *Phys. Rev. D* **95**, 064024. arXiv:1611.00332. **Open access.**

Used for `final_mass_and_spin.md`: Sec. II A, the 427-simulation data set from
SXS, RIT, GaTech and BAM; Eq. (2), the test-particle ISCO energy; Eq. (12), the
extreme-mass-ratio limit of the orbital angular momentum; and the accuracy
statement that 90 percent of relative errors on the final spin fall below 3
percent with absolute residuals below 0.025.

These are **fits to numerical relativity, not derivations**, and they inherit the
calibration range and error budget of the simulations behind them.

## `BC`

Berti, E. and Cardoso, V. (2006). "Quasinormal ringing of Kerr black holes: The
excitation factors." *Phys. Rev. D* **74**, 104020. arXiv:gr-qc/0605118.
**Open access.**

Used for `excitation_factors.md`: Sec. II, the vibrating-string analogy and its two
worked initial-data cases; Sec. III and Eqs. (3.7)-(3.9), the Green's-function
decomposition and the definition of the quasinormal excitation factors; and the
abstract for the Kerr results, that corotating `l = m` excitation factors vanish in
the extremal limit and that overtones matter more for fast-rotating holes.

`BC` uses **Leaver's units**, `G = c = 2M = 1`, so `0 <= a <= 1/2` and the
dimensionless spin is `j = 2a`. `BCS` uses `a = J/M` in `[0, M]`. Do not mix them.

## Numerical cross-checks

Every quoted frequency in this layer was reproduced by running code, not
transcribed. Two independent implementations were used:

- **`qnm`** (Stein), which solves Leaver's continued fraction.
- **LALSimulation** `SimIMREOBGenerateQNMFreqV2fromFinal`, which uses a fitting
  formula.

They agree with each other to better than `1e-5` relative on the `(2,2,0)`
frequency and damping time across `a/M = 0` to `0.9`, and both reproduce `BCS`'s
quoted Schwarzschild values to the digits `BCS` prints. **[verified]**

Agreement between a continued-fraction solver and an independent fit is the
standard of evidence this repository asks for, and it means either can be trusted
for the fundamental mode.

## Age of the source

`BCS` is from 2009 and **predates every observed ringdown**. Its detectability
estimates, event rates, detector sensitivity curves and statements about what is
achievable are all superseded. The **spectrum**, the **conventions**, the
**definitions** and the **structure of the criteria** are not.

Each knowledge file marks which of its content is which.

### The conjectured 100 percent bound

`CG` Sec. 2.9.4 derives `A = 100%` in the large-coupling WKB limit and offers it as
support for a conjecture that amplification factors are bounded by 100 percent.

**The closed-form model in the same section exceeds that bound.** `CG` Eq. (2.9.130)
at `omega = V_0/2` gives `A -> 1/V_0^2`, verified as an exact limit and evaluated at
`A = 401` for `V_0 = 0.05`. Whether this bears on the conjecture depends on whether
the conjecture is intended only for the large-coupling regime where the WKB analysis
holds; `CG` does not say. **We record both results and assert neither bound.**

We also derive the large-coupling limit of Eq. (2.9.130) itself, `A -> tanh(2 pi
omega)`, which is not in `CG` and which makes its "unless `omega = 0`" caveat
quantitative.

## Still needed

- **Spheroidal-spheroidal mixing coefficients** `alpha^m_{l l' n n'}`, and `BK`'s
  power-law fits in the spin for both sets of coefficients.
- **Merger ringdown amplitudes.** `excitation_factors.md` supplies the universal
  half, the excitation factor `B_n`. The source integral that turns it into the
  observed `C_n` is not evaluated anywhere for a binary merger, because the "initial
  data" is the late plunge. In practice the amplitudes come from fits to numerical
  relativity, and those fits are not covered here.
- **Kerr large-damping asymptotics of the excitation factors.** `BC` derives them
  only for static holes, Schwarzschild and Reissner-Nordström.
- **Precessing remnants and the merger recoil**, both outside `JF`.
- ~~The Teukolsky equation itself~~ **Done**: `teukolsky_equation.md` and
  `teukolsky_asymptotics_and_boundary_conditions.md`, from `EvdM` Sec. 3.5.
  What remains from `BCS` Sec. 2.3 is black hole perturbation
  theory as a waveform-generation method. `LWG` Sec. 4.3 treats the latter.
- **Ringdown start time**, and the modern overtone-versus-nonlinearity debate.
  Entirely post-dates `BCS`.
- **Computational methods**, `BCS` Sec. 4: Leaver's continued fraction, WKB, and
  the monodromy technique.
- **Charged and higher-dimensional black holes**, and everything in `BCS` Secs. 6
  through 8.
