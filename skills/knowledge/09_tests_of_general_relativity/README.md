# Layer 09: Tests of general relativity

Four knowledge files, 19 checks, all passing. Anchored on Yunes, Siemens & Yagi
(2024), arXiv:2408.05240, an update to *Living Reviews in Relativity* **16**, 9, with
Dhanpal et al. (2019), arXiv:1804.03297, and Islam et al. (2020), arXiv:1910.14259,
for the multipolar no-hair test.

This layer exists because several other layers already point at it without having
anywhere to point. `skills/knowledge/04_black_holes/vanishing_tidal_love_numbers.md` gives a
null test; `skills/knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md`
names modified propagation; and
`skills/knowledge/05_environmental_effects/environmental_dephasing.md` warns against claiming
new physics without bounding the environment. **None of them could say what "new
physics" would look like.**

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `testing_strategy_and_theory_requirements.md` | YSY 1, 2.1, 4.1 | Reading a generic constraint as a bound on a named theory |
| `parametrized_post_einsteinian_framework.md` | YSY 4.3, (281), (282), Table 4 | Claiming `Gdot` or extra dimensions without bounding accretion |
| `multipolar_no_hair_test.md` | DGM (0.2); IMG (2.4), (2.5), V | Reading a non-zero deviation as new physics when spins were omitted |
| `binary_pulsar_tests.md` | FW 3.5.1, 4.1, 4.2, (44) | Expecting more timing to improve the Hulse-Taylor test |

## One exponent orders the whole subject

The ppE deformation `htilde = htilde_GR (1 + alpha u^a) exp(i beta u^b)` locates any
modification in the post-Newtonian series through

```
n_PN  =  ( b_ppE + 5 ) / 2
```

**[verified]** against every entry of `YSY` Table 4, each reproducing the known result
independently. Combined with the environmental map `-3 - gamma_env` from layer 05:

| | PN order |
|---|---|
| depleted accretion disk | `-7.5` |
| isotropic collisionless friction | `-5.5` |
| collisionless accretion | `-4.5` |
| **`G(t)` theory, extra dimensions** | **`-4`** |
| dipole radiation, four theories | `-1` |
| **general relativity** | **`0`** |
| massive graviton | `+1` |
| dynamical Chern-Simons, non-commutative | `+2` |
| non-dynamical Chern-Simons | `+4` |

**Two things fall out of putting both on one axis.**

**Dipole radiation is degenerate.** Four structurally different theories share
`b = -7`, so a `-1PN` detection says "an extra radiative degree of freedom" and
nothing more specific. **[verified]**

**The deepest modified-gravity signatures collide with astrophysics.** `Gdot` and
extra dimensions sit at `-4PN`, **half a post-Newtonian order** from collisionless
accretion at `-4.5PN` **[verified]**. Dipole radiation at `-1PN` is clear of the
environmental block; those two are not.

## Checks

```
python scripts/check_tests_of_gr.py
```
