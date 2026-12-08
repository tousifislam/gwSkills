# ideas

Open problems, missing calculations, unexplored regimes, accuracy bottlenecks and
observational opportunities, one research problem per file. `../knowledge/` holds the
source-anchored established results: what a quantity means, under which assumptions, with
which failure modes.

Thirty-three problems, five domains, 154 checks.

| Domain | Files | The gap that organises it |
|---|---|---|
| [`waveform_modelling/`](waveform_modelling) | 9 | A factor of `1000` in mismatch, none of which is physics |
| [`fundamental_physics/`](fundamental_physics) | 6 | Four of six are limited by general relativity's own waveform |
| [`astrophysics/`](astrophysics) | 7 | Three are blocked on one unmeasured delay distribution |
| [`data_analysis/`](data_analysis) | 6 | `2.4e5` parameters whose count is itself unknown |
| [`cosmology/`](cosmology) | 5 | Four of five are foreground-limited, not sensitivity-limited |

[`SCHEMA.md`](SCHEMA.md) defines the frontmatter and sections of every file.
`../../run_checks.py` validates the frontmatter.

## Every gap has a number

`knowledge/` derives rather than transcribes. Here the same rule applies to the stake:

> An open problem without a number attached is a topic, not a problem.

Every file derives the size of its own gap and checks it, so two research directions can
be compared. The cited white paper establishes that the community considers something
open; the number saying how far open is derived here.

## Provenance fields

Every file records `origin_type` and `statement_strength`, validated against a fixed
vocabulary so that a typo cannot promote a guess to a citation. Three kinds of sentence
must stay distinct:

| | |
|---|---|
| `knowledge/` | "Equation X holds under assumptions Y." |
| `community-consensus` | "The LISA Waveform Working Group states X is required." |
| `agent-generated-hypothesis` | "Combining A and B might solve X." |

Three of the thirty-three files are `agent-generated-hypothesis` outright, and nine carry
at least one claim labelled that way in their `Epistemic status` section. These claims
have no source to cite.

## Three cross-domain results

The LISA waveform accuracy gap comes entirely from the detection criterion. The
requirement is `1 - M < 1/(N_s rho^2)`, and the shortfall against numerical relativity
factorises *exactly* as `(1000/25)^2 x 10`: signal-to-noise ratio squared, times the
number of sources stacked. A route that attacks `rho` rather than the models therefore
addresses several problems at once, which reweights marginalisation against modelling.

Transient resonances are `316` times larger than the term the self-force programme is
computing. Adiabatic order goes as `eps^-1`, resonance crossings as `eps^-1/2`, and
post-adiabatic order as `eps^0`. Self-force effort is concentrated on the smallest of the
three.

The decihertz gap is four science cases. Superradiance reaches boson masses of `1.3e-15`
to `1.3e-12` eV only through `1e2` to `1e5` solar mass black holes; a primordial merger at
`z = 30` arrives at `3.2` Hz; formation-channel eccentricity survives only above the
ground-based band; and `1e3` to `1e4` solar mass binaries merge at `4.4` to `0.44` Hz
(`astrophysics/intermediate_mass_black_holes.md`). Each white paper is written for one
mission, so none of them makes the combined argument.

## Scope

The files record what the community has identified as open, what the gap measures, and
which routes exist, for an agent asking *what remains to be done, why is it hard, what do
I need to know, and how would I tell if I succeeded*. They are not a plan, a proposal, or
a ranking of what anyone should work on.
