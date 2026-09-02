# Waveform modelling: what is missing

Nine open problems, anchored on the LISA Consortium Waveform Working Group's white paper
(arXiv:2311.01300), which exists to review the state of waveform models and name what has
yet to be overcome.

**These files do not summarise that paper.** `skills/knowledge/03_waveform_modelling/`
already carries what it establishes. These carry what it leaves open, with the size of
each gap derived here rather than quoted.

## Files

| File | The gap, in one number |
|---|---|
| `lisa_waveform_accuracy_gap.md` | `1000` in mismatch, `31.6` in phase, and **no factor of it is physics** |
| `waveform_systematics_at_high_snr.md` | A model unbiased at `rho = 25` is off by `40 sigma` at `rho = 1000` |
| `second_order_self_force_waveforms.md` | Post-adiabatic order passes the requirement with `141` to spare, and exists for one orbit |
| `beyond_adiabatic_emri_dynamics.md` | Resonances are `316` times the post-adiabatic term everyone is computing |
| `generic_emri_waveforms.md` | Generic, accurate and fast: each achieved, no two together |
| `intermediate_mass_ratio_gap.md` | At `q = 100`, NR costs `1288` times equal mass and self-force is `7.1` short |
| `eccentric_precessing_binaries.md` | Nine dimensions, needing `8.1` times the largest catalogue ever built |
| `environmental_effects_in_waveforms.md` | `1.25e4` times more sensitive than a ground-based signal, and degenerate |
| `faster_high_accuracy_waveforms.md` | The global fit as a sampling problem is `95` years |

## The result that ties them together

**Three of these problems are the same problem seen from different angles, and the
arithmetic says so.**

The comparable-mass accuracy gap decomposes exactly as `(1000/25)^2 x 10`, signal-to-noise
ratio squared times the number of stacked sources. The high-signal-to-noise systematics
problem is the statement that bias in units of the error bar grows as `rho`. The
intermediate mass ratio gap opens at `q = 100` **only** because the requirement is
`1.4e-3` rad; at the ground-based requirement it closes.

**None of the three is a statement about gravity.** They are all the same statement about
`rho`, and a route that attacks `rho` rather than the models, such as marginalising over
model error, addresses three problems at once. That argument is derived in these files and
is not in the source.
