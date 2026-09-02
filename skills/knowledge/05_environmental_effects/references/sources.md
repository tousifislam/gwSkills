# Sources for layer 05

## `CG`

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. **Open access.** Lecture notes from *Beyond the Horizon: Testing
the Black Hole Paradigm*, ICTS-TIFR Bengaluru, March 2025. 110 pages, four parts.

**This layer takes Part IV only.** Part I's black hole mechanics and the light-ring
material of Parts I and II are used in `skills/knowledge/04_black_holes`. Part III, on the
response of black holes, spectral stability and echoes, is not yet used anywhere.

| Section | Content | Knowledge file |
|---|---|---|
| 4.3 | why back-reaction arguments from small numbers are insufficient | `dynamical_friction_and_accretion.md` |
| 4.4.1, Eq. (4.4.20) | collisionless and Bondi-Hoyle accretion | `dynamical_friction_and_accretion.md` |
| 4.4.2, Eqs. (4.4.21)-(4.4.30) | the impulse calculation, Chandrasekhar, Ostriker, the mirror argument | `dynamical_friction_and_accretion.md` |
| 4.5, Eqs. (4.5.31)-(4.5.39) | spherical environments, accretion and friction driven orbital decay | `environmental_dephasing.md` |
| 4.6, Eqs. (4.6.40)-(4.6.43) | disk torques, migration and gap opening | `environmental_dephasing.md` |
| 4.7, Eqs. (4.7.44)-(4.7.48) | the dephasing and its PN orders | `environmental_dephasing.md` |
| 4.8.1, Eqs. (4.8.49)-(4.8.58) | the metric of a tidally perturbed black hole | `tidally_perturbed_black_holes.md` |
| 4.8.2, Eqs. (4.8.59)-(4.8.71) | the Einstein cluster, exact solutions, the redshift | `exact_black_holes_in_matter.md` |

## Results derived here rather than taken from `CG`

`CG` lists the three PN orders in Eq. (4.7.48) without showing the intermediate
`gamma`. `scripts/check_environments.py` recovers `gamma = 3/2` and `gamma = 5/2`
by logarithmic differentiation of `CG`'s own Eqs. (4.5.36) and (4.5.39), with the
Keplerian velocity substituted, and confirms that `-3 - gamma` reproduces `-4.5`
and `-5.5`.

The mapping itself is validated against `CG`'s own remark that dipole radiation,
`gamma = -2`, enters at `-1PN`.

## The depleted-disk exponent

`CG` gives `-7.5` for a depleted accretion disk, hence `gamma = 9/2`, in a footnote
that states the assumptions: `Sigma` constant, and the perturber's evolution
dominated by disk material at `r < r_p`, then using Eq. (4.6.43).

**We assert the value but do not derive it.** Eq. (4.6.42) for the torque density
`Lambda` did not survive text extraction from the PDF in a form we could evaluate
with confidence: the two branches and the `Delta_p = max(h, |r - r_p|)` softening
are legible, but the powers of `r` and `r_p` in the numerator are not unambiguous.
Rather than reconstruct a derivation from a damaged equation and present it as
verified, the check asserts only that `-3 - 9/2 = -7.5`, consistent with the other
two cases.

This should be revisited against the published version.

### Sign inconsistency in `CG` Sec. 4.8.1

Equations (4.8.50), (4.8.53) and (4.8.55) cannot all hold as printed. Combining
(4.8.50), `H_2 = -E_2 r^2 (1 - 2M/r)`, with (4.8.53), `E_2 = -(8 pi M_c/5R^3) sum
Y*`, gives `H_2` with a **positive** prefactor; (4.8.55) states the same quantity
with a **negative** one. The two differ by exactly one sign.

Matching to the Newtonian limit does not settle it either, since it depends on
whether the ansatz is read as `g_tt = -f(1 - eps H_0 Y)` or `g_tt = -f(1 + eps H_0
Y)`, and the extracted text does not fix that convention.

**`tidally_perturbed_black_holes.md` therefore uses only `|E_2|` and the functional
form `r^2 - 2Mr`**, both of which are convention independent, and the checks assert
nothing about the sign. This is most likely a transcription artefact rather than an
error in the paper, and should be resolved against the published version.

### Prefactor in `CG` Eq. (4.8.68)

The light-ring shift is written as `r_LR = 3 M_BH (1 + M U'_LR)`. With the Hernquist
potential `U = -M/(r + a_0)`, so `U' -> M/a_0^2`, that gives `M^2/a_0^2`, whereas the
explicit expansion printed immediately above it reads `M M_BH/a_0^2`.

**The self-consistent reading is `r_LR = 3 M_BH (1 + M_BH U'_LR)`**, which reproduces
the printed expansion exactly. `scripts/check_strong_field_environments.py` asserts
that `M_BH U'` matches and `M U'` does not. As above, this is plausibly an extraction
artefact.

## Still needed

- **Quasinormal modes of the solutions in `CG` Sec. 4.8.** `CG` states plainly that
  those of a tidally deformed black hole are unknown, and does not compute them for
  the Einstein-cluster geometries either. Both files use the light ring as a proxy.
- **The gravitational-wave phase from the modified Kepler law**, `CG` Eq. (4.8.57).
  `CG` says it "will also affect the phase at some order" without saying which; the
  `-3 - gamma` machinery in `environmental_dephasing.md` should settle it.
- **Covariance with the vacuum parameters.** The dephasing is derived, but its
  degeneracy with chirp mass, spin and distance, which is what actually determines
  whether an environment biases a measurement, is not.
- **Eccentric and precessing systems.** Everything here assumes circular adiabatic
  inspiral, and eccentricity is expected to be a sensitive probe of environments.
- **Self-consistent environment evolution.** The perturber accretes, depletes its
  disk and heats the medium; none of that back-reacts here.
- **Ultralight and wave-like environments.** `CG` notes the particle description
  fails for large Compton wavelength and cites the literature; scalar clouds and
  superradiance are not covered.
- **The numbers behind `CG` Fig. 4.3.** The forecast constraint curves come from
  Ref. [234], not from `CG`'s own derivation, and are not reproduced here.
