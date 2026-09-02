---
id: more-is-different
title: Reductionism is true and does not imply that you can derive the next level up
practitioner: anderson
source_author: Philip W. Anderson
source: More Is Different
source_year: 1972
source_status: copyrighted-readable
type: theory_construction
version: 0.1.0
observed_in:
  - skills/knowledge/02_binary_dynamics/effacement_and_tidal_effects.md
  - skills/knowledge/03_waveform_modelling/modelling_approach_domains.md
  - skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md
  - skills/ideas/data_analysis/global_fit_problem.md
  - skills/knowledge/08_black_hole_astrophysics/formation_channels.md
requires: [effacement-and-tidal-effects, modelling-approach-domains, global-fit-problem]
checks: scripts/check_practice.py
---

## The practice

Anderson separates two claims that are routinely run together. **Reductionism** is the
claim that everything obeys the same fundamental laws, and he accepts it.
**Constructionism** is the claim that from those laws you can reconstruct the behaviour at
larger scale, and he rejects it. At each level of complexity new organising principles
appear, and they have to be discovered at that level rather than derived from below.

The instruction is a research one: **when a phenomenon has its own organising principle,
looking for it is more productive than waiting for a derivation from the fundamental
theory.**

## Where this repository followed it, or did not

**The purest instance is a decoupling rather than an emergence.**
`skills/knowledge/02_binary_dynamics/effacement_and_tidal_effects.md` establishes that the
internal structure of a compact body does not affect its orbital dynamics until the tidal
terms enter at **5PN**. The equation of state of a neutron star, its composition, its
crust, all of the microphysics, is **irrelevant** to the orbit until that order. That is
Anderson's point running downward instead of upward: **the level below is not merely hard
to use, it is genuinely absent from the description**, and a theory of the orbit that began
from nuclear physics would be wasting its effort.

**A hierarchy of approximations, none reducible to another.**
`skills/knowledge/03_waveform_modelling/modelling_approach_domains.md` records which
formalism holds where. **The post-Newtonian series does not reach the merger at any order**,
which is not a statement about how many terms have been computed; the expansion is in a
parameter that is no longer small. Effective one body, numerical relativity and
perturbation theory are separate constructions with separate domains, and
`skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md` derives a regime where
**none** of them reaches the required accuracy.

**Having the fundamental equations is not having a solution.**
`skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md`:
Einstein's equations were known for ninety years before two black holes could be evolved
through a merger. What was missing was a **formulation**, a choice of variables and gauge
that makes the system stably hyperbolic. **That is an organising principle at the
computational level with no counterpart in the underlying theory**, and
`skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` is the history of
finding it.

**And a many-body problem that is not a sum of one-body problems.**
`skills/ideas/data_analysis/global_fit_problem.md` derives `2.4e5` parameters whose count is
itself unknown, `1.6e4` times a ground-based posterior, and shows that the obstacle does
not respond to speed at all: three orders of magnitude of waveform acceleration leave the
dimension unchanged. **Analysing thirty thousand sources is not analysing one source thirty
thousand times.**

`skills/knowledge/08_black_hole_astrophysics/formation_channels.md` is the astrophysical
version: the population has structure that no single-binary calculation exhibits.

## What ignoring it costs

**Effort spent deriving what should be discovered.** The clearest cost in this repository
is the ninety years between Einstein's equations and a binary black hole merger: the
missing piece was not more fundamental physics.

**And a misallocated error budget.** Treating a higher-level effect as derivable makes its
uncertainty look like a calculation to be done rather than a measurement to be made.
`skills/ideas/astrophysics/massive_black_hole_environments.md` derives the consequence: the
delay between a galaxy merger and a black hole merger is an unmeasured distribution that
multiplies three separate predicted rates, and **no amount of fundamental physics supplies
it.**

## Boundary

**The essay is partly an argument about the standing of condensed matter physics in 1972**,
and its rhetorical target is a hierarchy of prestige as much as a claim about derivability.
Reading it purely as epistemology drops that context.

**And the emergence claim is contested in detail.** Anderson asserts that new principles
appear at each level; how strong that claim is, and whether it is in-principle or in-practice
irreducibility, is a live philosophical dispute the essay does not settle. **This
repository's instances are all in-practice**: effacement is a genuine decoupling, but the
`3+1` formulation and the global fit are statements about tractability, not about
principle, and conflating the two would overclaim.

## Source

Anderson, P. W. (1972). *More Is Different*. *Science* **177**(4047), 393.
DOI 10.1126/science.177.4047.393. **In copyright; cited, not transcribed.**
