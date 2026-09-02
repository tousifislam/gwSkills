# Sources for layer 09

## `YSY`

Yunes, N., Siemens, X. and Yagi, K. (2024). "Gravitational-Wave Tests of General
Relativity with Ground-Based Detectors and Pulsar-Timing Arrays." arXiv:2408.05240v1.
**Open access.**

An update to *Living Reviews in Relativity* **16**, 9 (2013), arXiv:1304.3473, with
"twice the content and three times the number of references". Roughly two hundred
pages.

| Section | Content | Knowledge file |
|---|---|---|
| 1, 2.1 | why test, the criteria a modified theory must satisfy | `testing_strategy_and_theory_requirements.md` |
| 4.1 | direct against generic, generation against propagation | `testing_strategy_and_theory_requirements.md` |
| 4.3, Eqs. (281), (282), Table 4 | the ppE framework and the theory-to-exponent map | `parametrized_post_einsteinian_framework.md` |

**Only a small fraction of the review is used.** Sections not used: 2.2
well-posedness and effective theories, 2.3 the catalogue of explored theories, 2.4
unexplored theories, 3 detectors and testing techniques, 4.2 direct tests
theory-by-theory, 4.4 tests of the no-hair theorems, 5 pulsar-timing results, 6 the
outlook.

## `DGM`, `IMG`

Dhanpal, S., Ghosh, A., Mehta, A. K., Ajith, P. and Sathyaprakash, B. S. (2019).
"A 'no-hair' test for binary black holes." *Phys. Rev. D* **99**, 104056.
arXiv:1804.03297v1. **Open access.**

Islam, T., Mehta, A. K., Ghosh, A., Varma, V., Ajith, P. and Sathyaprakash, B. S.
(2020). "Testing the 'no-hair' nature of binary black holes using the consistency of
multipolar gravitational radiation." *Phys. Rev. D* **101**, 024032.
arXiv:1910.14259v1. **Open access.**

| Source | Content | Knowledge file |
|---|---|---|
| DGM Eq. (0.2), Fig. 1 | the multipolar consistency test and its demonstration | `multipolar_no_hair_test.md` |
| IMG Eqs. (2.4), (2.5), Sec. V | both formulations, and the spin systematic | `multipolar_no_hair_test.md` |

These fill the no-hair-test gap that `YSY` Sec. 4.4 covers in review form. **Both are
version-stable**, with DOIs and published versions.

## Results derived here rather than taken from `YSY`

- **`n_PN = (b_ppE + 5)/2`.** `YSY` gives Table 4 as exponents and discusses PN orders
  in prose, but does not write the map. Stating it, and checking it reproduces every
  entry independently, is done here.
- **The `-1PN` degeneracy is fourfold.** That Jordan-Fierz-Brans-Dicke,
  Einstein-dilaton-Gauss-Bonnet, Einstein-Aether and Khronometric theory all share
  `b = -7` is read off the table; the consequence, that a `-1PN` measurement cannot
  select among them, is stated here.
- **Formulation B is blind to phase violations.** `IMG` presents the two
  formulations without contrasting what each can and cannot detect. That rescaling
  amplitudes leaves `|h_lm|` unchanged, so a pure phase deviation is invisible to
  `c_lm` while a parameter shift moves amplitude and phase together in a fixed ratio,
  is established here.
- **Modes separate in frequency, not in angle.** `IMG` footnote 3 makes the angular
  point; that the separation which does work is the distinct `m f_orb` frequency of
  each mode, and that this is the same fact underlying mode-by-mode filtering in
  `skills/knowledge/07_detection_and_inference/higher_mode_searches.md`, is joined here.
- **The collision with environmental effects.** Placing `YSY` Table 4 and the
  `-3 - gamma_env` map of
  `skills/knowledge/05_environmental_effects/environmental_dephasing.md` on one axis, and
  finding the smallest gap to be half a PN order, is not in either source.

## What this layer does not quote

**No current numerical bounds.** Constraints on `alpha_ppE`, `beta_ppE`, the graviton
Compton wavelength and the rest move with every observing run, and a bound recorded
here would be stale before it was useful. The layer records **structure**, which does
not move.

## `FW`

Freire, P. C. C. and Wex, N. (2024). "Gravity experiments with radio pulsars."
*Living Rev. Relativ.* **27**, 5. arXiv:2407.16540. **Open access.** A `41000`-word
review; Secs. 3.5.1, 4.1, 4.2 and Eqs. (35), (44) are used in `binary_pulsar_tests.md`,
which fills the "pulsar-timing tests" entry below. Its theory-by-theory constraints, the
strong-field equivalence-principle tests, the timing formalism and the pulsar-white dwarf
systems are not used.

| Result derived here | Where |
|---|---|
| **the 1PN periastron advance reproduces `4.2` and `16.9` to three figures** | `check_pulsars.py` |
| the Double Pulsar's factor of `4.0` decomposes into `6.80`, `0.94` and `1/1.60` | `check_pulsars.py` |
| **`0.3 %` to `0.0063 %` is a factor of `48`, and it is the distance** | `check_pulsars.py` |
| the extrinsic corrections are linear in distance, so the floor is astrometric | `check_pulsars.py` |

## Still needed

- **`YSY` Sec. 4.4's wider survey of no-hair tests.** `multipolar_no_hair_test.md`
  covers the inspiral multipolar test only; the ringdown spectroscopic test is in
  `skills/knowledge/04_black_holes/black_hole_spectroscopy.md`, and `YSY` reviews others.
- **The explored theories themselves**, `YSY` Sec. 2.3: what
  Einstein-dilaton-Gauss-Bonnet, dynamical Chern-Simons and scalar-tensor theories
  actually are, and where their couplings come from.
- **Well-posedness and effective field theory**, `YSY` Sec. 2.2, which decides which
  theories can be evolved numerically and therefore tested at merger.
- **Propagation tests in detail**: the graviton mass, Lorentz violation and the
  modified-propagation distance measure that
  `skills/knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md`
  records as still needed.
- ~~**Pulsar-timing tests**~~ **partly written**: `binary_pulsar_tests.md` covers the
  binary-pulsar gravitational-wave and periastron tests from `FW`. The NANOGrav
  15-year analyses and the polarization content of a stochastic background are not
  covered, and are pulsar-timing-array rather than binary-pulsar work.
- **IMR consistency tests**, which are the other main generic test and are not in the
  sections used here.
- **The derivations behind Table 4.** Each entry is the endpoint of a calculation in
  `YSY` Secs. 4.2 and 4.3 that this layer takes on trust.
