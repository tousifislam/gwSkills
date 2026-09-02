---
id: some-structures-are-conventions
title: Before asking whether a statement is true, ask whether it is a convention
practitioner: poincare
source_author: Henri Poincaré
source: La Science et l'Hypothèse (Science and Hypothesis)
source_year: 1902
source_status: public-domain
type: conventions
version: 0.1.0
observed_in:
  - skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md
  - skills/software/gw_eccentricity/SKILL.md
  - skills/knowledge/01_fundamentals/gw_polarizations.md
  - skills/knowledge/04_black_holes/spherical_spheroidal_mode_mixing.md
requires: [quasi-keplerian-eccentricities, spherical-spheroidal-mode-mixing]
checks: scripts/check_practice.py
---

## The practice

Poincaré's distinction in *Science and Hypothesis* is between statements that experience
can settle, statements that are definitions in disguise, and statements that are
**conventions**: adopted because they are convenient, not because they are true, and not
refutable by any measurement.

His example is geometry. The claim that space is Euclidean is not, on his account, an
empirical claim about space; it is a choice of description, and a different geometry with
different physics can describe the same experiments. **A convention is not arbitrary,
because some conventions are far more convenient than others. It is simply not the kind of
thing an experiment can be wrong about.**

The practical instruction: **when two people disagree, first establish whether they
disagree about the world or about a convention**, because those disagreements have
different resolutions and only one of them is settled by data.

## Where this repository followed it, or did not

**Eccentricity is the clearest case in the field, and this repository treats it as
Poincaré would.**
`skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md` establishes that
there is no single gauge-independent scalar eccentricity extending the Newtonian
definition into the relativistic regime. **That is not a gap in knowledge. It is the
absence of a preferred convention**, and `skills/negative_results/REGISTRY.md` records it
as a `no_go` of strength `exact` rather than as an open problem.

The software confirms it operationally. `skills/software/gw_eccentricity/SKILL.md` maps a
package whose design **is** the result: six eccentricity definitions ship, `method` is a
required scientific choice rather than a default, and the package's own
`compare_methods` module measures the spread between them. **That spread is the
uncertainty on the concept, not on the measurement**, which is exactly Poincaré's
distinction made numerical.

**The polarization angle is a case where a convention was mistaken for a fact.**
`skills/knowledge/01_fundamentals/gw_polarizations.md` records that treatments differ by a
sign in `psi`, that the observed strain is correct in either convention as long as they are
not mixed, and that the error is therefore **silent**, surfacing only as a polarization
posterior mirrored about zero. The file settles it by verification rather than by
assertion: `psi_LAL = +psi_ABCF`, confirmed over 500 random sky positions, with the
sign-flipped alternative failing by more than `0.1`.

**And a case where a basis choice is neither convention nor fact but a mismatch between
two.** `skills/knowledge/04_black_holes/spherical_spheroidal_mode_mixing.md`: waveform data
are decomposed in spherical harmonics and ringdown modes are spheroidal. Neither basis is
wrong. **The spherical `(3,2)` channel is between `1.5` and `3.4` times more contamination
than signal** because the two conventions are being silently identified.

## What ignoring it costs

**An argument that cannot end**, because no measurement can settle it. Two groups quoting
different eccentricities for the same binary may agree perfectly about the binary. Time
spent adjudicating that empirically is time spent on a question with no empirical content.

**And a class of error that is invisible by construction.** A convention mismatch does not
produce a wrong-looking number. The `psi` sign gives a correct strain; the spherical
`(3,2)` gives a clean ringdown fit. **Both are wrong in a way the result does not show.**

## Boundary

**Poincaré is not saying that physics is conventional.** He is drawing a line, and the
interesting cases are the ones near it. Whether the field's eccentricity definitions are
genuinely conventions or merely an unresolved technical question is arguable, and
`skills/ideas/waveform_modelling/eccentric_precessing_binaries.md` records that under
precession there is no agreed extension at all, which is a gap rather than a choice.

**The book predates general relativity**, so its geometry discussion is not about the
metric theory this repository is built on, and reading it as anticipating that is a
common overreach.

## Source

Poincaré, H. (1902). *La Science et l'Hypothèse*. Flammarion, Paris. English translation
*Science and Hypothesis* (1905). **Public domain.** Available at Project Gutenberg and the
Internet Archive.
