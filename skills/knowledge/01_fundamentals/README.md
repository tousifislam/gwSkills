# Layer 01: Fundamentals

Atomic, source-anchored gravitational-wave knowledge built from Flanagan & Hughes
(2005). Twenty-two files, 86 checks, all passing.

Every numbered equation in the paper, (2.1) through (6.9) plus Appendix A, is
assigned to exactly one file.

## The source

Flanagan, É. É. and Hughes, S. A. (2005). "The basics of gravitational wave
theory." *New J. Phys.* **7**, 204. arXiv:gr-qc/0501041.

**Use arXiv v3. The published version and arXiv v1 and v2 print Eq. (4.23)
incorrectly**, transverse but not traceless. The DOI resolves to the uncorrected
version. Full account in `references/sources.md` and
`tt_projection_operator.md`; reproduced by `scripts/check_quadrupole_erratum.py`.

## What a knowledge file is

One physical result, with everything needed to apply it without getting it wrong:

```
equation + meaning + inputs + assumptions + domain of validity
        + conventions + failure modes + source
```

The equation alone is what a language model already has, fuzzily. The rest is what
it lacks. Anything that reads as a compressed textbook section has failed.

Two sections are load-bearing and easy to skip when authoring:

- **`## Failure modes`** is the point of the file. If you cannot name three,
  reconsider whether the content is procedural knowledge or just a summary.
- **`## Boundary of this source`** names what this paper does not settle and points
  at the layer that does. It is what keeps the source hierarchy operational rather
  than aspirational; without it an agent will extrapolate past the paper's validity
  range using the paper's authority.

`## Conventions` cross-links to `gw-conventions-crosswalk` by axis number rather
than restating, so the two copies cannot drift.

## Files, in dependency order

### Linearized theory, Sec. 2

| File | Equations | Exists to prevent |
|---|---|---|
| `conventions_and_units.md` | Sec. 1.1, (2.1) | Raising spatial indices freely outside linearized Cartesian theory |
| `metric_perturbation_and_linearization.md` | (2.1)-(2.7) | Reading `\|\|h\|\| << 1` as a constraint on the field alone |
| `gauge_transformations_and_lorenz_gauge.md` | (2.8)-(2.13) | Believing Lorenz gauge is fully fixed |
| `linearized_einstein_equations.md` | (2.14)-(2.17) | Reading "every component obeys a wave equation" as "every component radiates" |
| `transverse_traceless_gauge.md` | (2.18)-(2.21), (2.24)-(2.28) | Imposing TT gauge where `T_ab != 0` |
| `gw_polarizations.md` | (2.22), (2.23) | Treating `h+` and `hx` as basis free |
| `gauge_invariant_metric_decomposition.md` | (2.29)-(2.47) | Mistaking a gauge mode for radiation |
| `poisson_vs_wave_equations.md` | (2.48)-(2.70) | Not knowing that only `h^TT_ij` obeys a wave equation in every gauge |
| `local_definition_of_gws.md` | Sec. 2.3, (A.1)-(A.16) | Concluding that a locally TT perturbation is radiation |

### Detector interaction, Sec. 3

| File | Equations | Exists to prevent |
|---|---|---|
| `test_mass_motion_and_proper_distance.md` | (3.1)-(3.6) | Concluding GWs do nothing because TT coordinates are static |
| `geodesic_deviation_and_detector_response.md` | (3.7)-(3.13) | Applying the small-antenna result when `L >~ lambda` |

### Generation, Sec. 4

| File | Equations | Exists to prevent |
|---|---|---|
| `retarded_solution_and_far_zone.md` | (4.1)-(4.9) | Conflating the far-zone and slow-motion approximations |
| `tt_projection_operator.md` | (4.20)-(4.22) | Using the published Eq. (4.23), which omits the trace removal |
| `quadrupole_formula.md` | (4.10)-(4.19), (4.23) | Applying it to strong-field or relativistic sources |
| `self_gravitating_sources.md` | (4.24)-(4.28) | Applying the linearized derivation to a binary, which it forbids |
| `multipole_moments_and_radiation.md` | (4.29)-(4.38) | Invoking gravitational dipole radiation |
| `circular_binary_strain.md` | (4.39)-(4.45) | Quoting (4.43) as a sky- or inclination-averaged amplitude |

### Curved backgrounds and energy, Sec. 5

| File | Equations | Exists to prevent |
|---|---|---|
| `curved_background_perturbations.md` | (5.1)-(5.18) | Imposing flat-space TT gauge on a curved background |
| `geometric_optics_regime.md` | (5.19)-(5.25) | Calling a super-horizon mode a gravitational wave |
| `effective_stress_energy_tensor.md` | (5.26)-(5.41) | Quoting a local GW energy density |

### Source landscape, Sec. 6

| File | Equations | Exists to prevent |
|---|---|---|
| `gw_frequency_bands.md` | (6.1)-(6.8) | Treating a band edge as a technology limit when it is not |
| `cmb_and_inflationary_background.md` | (6.9) | Reading a B-mode detection as a detection of primordial waves |

`gw_frequency_bands.md` carries `superseded_numbers: true` in its frontmatter and
stays at maturity `provisional` permanently. Its **numbers** are obsolete; its
scalings and its band-edge reasoning are not. The edges are set by physics and by
observing strategy rather than by 2005 technology: the high edge of the
ground-based band is set by the absence of sources light enough and compact enough
to radiate there, and **both** pulsar-timing edges follow from the length of the
dataset.

## Checks

Layer 01 makes almost no claims about software behaviour, so the checks are
symbolic. Everything is derived from the definitions rather than transcribed, so a
transcription error in a knowledge file shows up as a failure.

| Script | Checks | Covers |
|---|---|---|
| `check_units.py` | 8 | conventions, both `M_sun` conversions, `lal.MTSUN_SI` |
| `check_linearized_theory.py` | 10 | trace reversal, gauge invariance of Riemann, Eq. (2.21), dispersion |
| `check_gauge_invariants.py` | 9 | `Phi`, `Theta`, `Xi_i` invariance; uniqueness of the decomposition |
| `check_detector_kinematics.py` | 11 | `Gamma^i_tt = 0`, the strain, the error budget, 45 degrees |
| `check_tt_projector.py` | 8 | `P_kk = 2`, idempotence, `Lambda delta = 0` |
| `check_quadrupole_erratum.py` | 7 | the v1 versus v3 Eq. (4.23) difference |
| `check_circular_binary.py` | 11 | two typos in v3, frequency doubling, the chirp mass identity |
| `check_isaacson.py` | 8 | Eq. (5.38) to (5.40) to (5.41) |
| `check_frequency_bands.py` | 14 | the scalings and band edges, no observational numbers |

Run them with `python run_checks.py` from the repository root.

Three checks assert a **difference** rather than an agreement, which is the
pattern CONTRIBUTING.md calls for:

- `check_quadrupole_erratum.py` asserts the published and corrected forms of
  Eq. (4.23) differ, that they **agree on the orbital axis**, which is why the
  error survived refereeing, and that the spurious trace off axis reaches exactly
  `h` of Eq. (4.43).
- `check_circular_binary.py` asserts the printed Eqs. (4.41) and (4.42) are wrong,
  by their own definitions.
- `check_tt_projector.py` asserts that the `(1/3) delta delta` reconstruction of
  the trace term fails for every propagation direction.

## Three findings from this layer

**The published quadrupole formula is wrong, and silently so.** The `-(1/2) P_kl
P_ij` term is missing from the journal version and from arXiv v1 and v2. It is
invisible in the paper's own worked example, because Sec. 4.4 evaluates only on
the orbital axis where the omitted term vanishes identically. Off axis the
spurious trace reaches the same magnitude as the waveform.

**Eq. (4.43) already contains the chirp mass.** `mu M^(2/3) = M_chirp^(5/3)`
exactly, so the leading amplitude depends on one mass parameter. The paper never
names it. Stating the identity is what lets layer 02 attach cleanly.

**The factor of `1/2` in the strain is per arm, not per detector.** Each arm moves
by `h+/2`, and the differential readout recovers all of `h+`.

## Source hierarchy

Flanagan & Hughes anchors layer 01 and nothing else. Layer 01 contains **no**
quadrupole luminosity formula, **no** chirp mass by name, **no** orbital decay,
**no** inclination dependence, **no** antenna patterns, and **no** polarization
angle. `references/sources.md` names where each of those comes from.

| Layer | Primary sources |
|---|---|
| 01 fundamentals | Flanagan & Hughes 2005 v3; Isaacson 1968; MTW Ch. 35 as private cross-check |
| 02 binary dynamics | Blanchet, *Living Reviews* (**written**, see `skills/knowledge/02_binary_dynamics`) |
| 03 waveforms | Blanchet; NR catalog papers; Sasaki & Tagoshi, Teukolsky for BHPT |
| 04 black holes | Berti, Cardoso & Starinets (**written**, see `skills/knowledge/04_black_holes`) |
| 05 data analysis | Allen et al. FINDCHIRP; Sathyaprakash & Schutz |
| 06 detectors | Anderson, Brady, Creighton & Flanagan 2001, arXiv:gr-qc/0008066 |
| 07 parameter estimation | Thrane & Talbot 2019; LALInference and bilby papers |
| 08 populations | Mandel, Farr & Gair; Vitale et al. |

Maggiore, Poisson & Will, and Creighton & Anderson are private cross-checking
references only. No content in this layer is constructed from them.
