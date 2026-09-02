# Sources for layer 06

## `EvdM`

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen.
https://the-center-of-gravity.com/documents/522/

**This layer takes Chapter 6 only.** Chapter 3 is used in
`skills/knowledge/04_black_holes`; Chapters 1, 2, 4 and 7 are not yet used anywhere.

| Section | Content | Knowledge file |
|---|---|---|
| 6.1, 6.1.1, Eqs. (6.1.5)-(6.1.11) | short-wave expansion, the three transport laws | `short_wave_expansion.md` |
| 6.2.1, 6.2.2, Eqs. (6.2.16)-(6.2.27) | cosmological redshift, damping, luminosity distance | `cosmological_propagation_and_standard_sirens.md` |
| 6.4 | standard sirens, conceptual only, no equations | `cosmological_propagation_and_standard_sirens.md` |
| 6.3, 6.3.1, 6.3.2, Eqs. (6.3.7)-(6.3.33) | lensing, amplification factor, Morse phase, diffraction | `wave_lensing_and_the_morse_phase.md` |

### Citing a document under active revision

**This source is not version-stable.** It carries no arXiv identifier and no DOI, and
its Prelude states it is "very much under construction" and "will be updated
regularly". Every arXiv-anchored layer in this repository is pinned to a fixed
version; this one cannot be.

The copy used here is dated **3 March 2026**, retrieved 2026-09-01, with

```
sha256 = 01e36a5dbdf70479a93f6c14ed674a2b75b9316f7a763a7eeace8ec8fa7ca5a9
```

**Equation numbers will drift.** They are recorded for traceability, not as the basis
of any claim: `scripts/check_propagation.py` derives every result from the FRW metric,
the wave equation and the definitions, so the checks survive renumbering.

## Results derived here rather than taken from `EvdM`

- **The two exponent identities.** `EvdM` observes that the frequency evolution and
  amplitude are "formally the same" in detector-frame variables. That the reason is
  `5/8 + 3/8 = 1` and `5/3 - 2/3 = 1`, and that the degeneracy is therefore exact
  rather than approximate, is stated and checked here.
- **The Morse phase is absorbable only without higher modes.** `EvdM` gives the phase
  and stops. That a coalescence-phase shift enters mode `m` as `m dphi` while the
  Morse phase shifts all modes equally, so the two are exactly degenerate for a
  quadrupole-only signal and never degenerate once a second mode is present, is
  derived here.

## Still needed

- **The diffraction integral evaluated for a real lens.** `EvdM` sets up the
  amplification factor and gives only its stationary-phase limit.
- **Modified-gravity propagation.** A friction term makes the gravitational-wave
  luminosity distance differ from the electromagnetic one. `EvdM` does not
  parametrize it, and it is the main use of sirens as a test of gravity. The *speed*
  half of this is now settled observationally:
  `skills/knowledge/11_multimessenger/gw170817_and_the_speed_of_gravity.md` derives the
  `4e-16` bound from the GW170817 arrival-time difference.
- **`H_0` estimators.** Bright versus dark sirens, host galaxy catalogues and
  selection effects. `EvdM` Sec. 6.4 is conceptual and carries no equations. **The
  distance-inclination degeneracy that dominates real error budgets is now written**:
  `skills/knowledge/11_multimessenger/the_distance_inclination_degeneracy_and_alert_vetting.md`
  shows `sigma_D/D` saturates at `0.41` independently of signal-to-noise.
- **Times and distances in cosmology**, `EvdM` Sec. 6.2.1, which this layer uses only
  through `d_L = (1+z) a(t_0) r`.
- **Microlensing and the lens mass function**, and detectability forecasts for lensed
  gravitational waves.
