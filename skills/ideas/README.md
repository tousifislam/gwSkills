# ideas

**What should be investigated, and how big is the gap.**

`../knowledge/` is source-anchored to established results: what a quantity means, under
which assumptions, with which failure modes. This tree is the other question. It holds
open problems, missing calculations, unexplored regimes, accuracy bottlenecks and
observational opportunities, **one research problem per file**, with the same discipline
applied to a different object.

Thirty-three problems, five domains, 154 checks.

| Domain | Files | The gap that organises it |
|---|---|---|
| [`waveform_modelling/`](waveform_modelling) | 9 | A factor of `1000` in mismatch, **none of which is physics** |
| [`fundamental_physics/`](fundamental_physics) | 6 | Four of six are limited by general relativity's own waveform |
| [`astrophysics/`](astrophysics) | 7 | Three are blocked on one unmeasured delay distribution |
| [`data_analysis/`](data_analysis) | 6 | `2.4e5` parameters whose count is itself unknown |
| [`cosmology/`](cosmology) | 5 | Four of five are foreground-limited, not sensitivity-limited |

[`SCHEMA.md`](SCHEMA.md) is the contract every file satisfies, and `../../run_checks.py`
enforces it.

## The rule this tree adds

`knowledge/` says **derive, don't transcribe**. Here the same rule applies to the stake:

> **An open problem without a number attached is a topic, not a problem.**

So every file derives the size of its own gap and checks it. That is what makes two
research directions comparable rather than merely both interesting, and it is why these
files are not summaries of the white papers they cite. The white paper establishes **that**
the community considers something open; the number saying **how far** open is built here.

## The field that keeps this from being a bibliography

Every file records `origin_type` and `statement_strength`, and they are validated against
a fixed vocabulary because a typo in them would silently promote a guess to a citation.
Three sentences that must never be collapsed:

| | |
|---|---|
| `knowledge/` | "Equation X holds under assumptions Y." |
| `community-consensus` | "The LISA Waveform Working Group states X is required." |
| `agent-generated-hypothesis` | **"Combining A and B might solve X."** |

**Three of the thirty-three files are `agent-generated-hypothesis` outright, and nine
carry at least one claim labelled that way in their `Epistemic status` section.** They are the ones
with no source to cite, and they are labelled so they cannot be mistaken for ones that
have.

## What happens when a file is wrong

`multiband_binary_evolution.md` v0.1.0 listed the archival triggered search as missing
and said the formalism "is not established". **It is established**, by Cutler *et al.*
(2019), who also quantify the gain at a factor of `4` to `7` in the multiband sample.
The file now leads with the correction and is at v0.2.0.

This is the failure mode the tree is built to have rather than to avoid: **an open
problem can be closed by a paper the file's author did not read.** The `Epistemic status`
section of every file exists so that "not established" is visibly this repository's
judgement and not a source's, and the version number exists so a correction is a bump and
a note rather than a silent edit.

## Three results that came out of writing it

**The LISA waveform accuracy gap contains no physics.** The requirement is
`1 - M < 1/(N_s rho^2)`, and the shortfall against numerical relativity factorises
*exactly* as `(1000/25)^2 x 10`: signal-to-noise ratio squared, times the number of
sources stacked. The models did not get worse. The error bar got smaller. A route that
attacks `rho` rather than the models therefore addresses several problems at once, which
reweights marginalisation against modelling.

**Transient resonances are `316` times larger than the term the self-force programme is
computing.** Adiabatic order goes as `eps^-1`, resonance crossings as `eps^-1/2`, and
post-adiabatic order as `eps^0`. The field's effort is concentrated on the smallest of the
three.

**The decihertz gap is three science cases, not one.** Superradiance reaches boson masses
of `1.3e-15` to `1.3e-12` eV only through `1e2` to `1e5` solar mass black holes; a
primordial merger at `z = 30` arrives at `3.2` Hz; and formation-channel eccentricity
survives only above the ground-based band. Each white paper is written for one mission, so
none of them makes the combined argument.

## What this tree is not

It is not a plan, a proposal, or a ranking of what anyone should work on. It records what
the community has identified as open, what the gap measures, and which routes exist, so
that an agent asking *what remains to be done, why is it hard, what do I need to know, and
how would I tell if I succeeded* has somewhere to look. Judgements about priority belong to
the person doing the work.

## Pillars that do not exist yet

A fuller separation would add `methods/` (how to attack a question), `conventions/` (are
two definitions compatible) and `verification/` (how do we know it is right). At present
those live inside `knowledge/`: conventions in each file's `Conventions` section, methods
in layer 03, verification in the check scripts. **They are named here so the absence is
deliberate rather than accidental.**
