---
id: mathematics-developed-elsewhere-fits
title: Structures invented for unrelated reasons describe nature better than the evidence that produced them warrants
practitioner: wigner
source_author: Eugene P. Wigner
source: The Unreasonable Effectiveness of Mathematics in the Natural Sciences
source_year: 1960
source_status: copyrighted-readable
type: theory_construction
version: 0.1.0
observed_in:
  - skills/knowledge/02_binary_dynamics/amplitudes_to_classical_observables.md
  - skills/knowledge/04_black_holes/light_ring_and_the_eikonal_correspondence.md
  - skills/knowledge/03_waveform_modelling/backwards_one_body.md
  - skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md
requires: [amplitudes-to-classical-observables, light-ring-and-the-eikonal-correspondence]
checks: scripts/check_practice.py
---

## The practice

Wigner's observation is that mathematical structures developed for internal reasons, with
no reference to the physical world, repeatedly turn out to describe it, and to describe it
far more accurately than the evidence used to select them could justify. He offers no
explanation and says so; the essay's force is that it states a puzzle and declines to
resolve it.

The operational content, such as it is: **when a physical problem maps onto a mathematical
structure developed elsewhere, that mapping is worth more than the analogy suggests**, and
is worth pursuing past the point where the analogy was expected to hold.

## Where this repository followed it, or did not

**The sharpest instance is a quantum field theory tool producing classical orbits.**
`skills/knowledge/02_binary_dynamics/amplitudes_to_classical_observables.md` records the
scattering-amplitudes programme: machinery built for particle collisions, with unitarity
methods and the double copy relating gravity to gauge theory, yields the classical
post-Minkowskian dynamics of two orbiting black holes. **Nothing about the construction of
those tools referred to binaries**, and the classical limit of a quantum calculation is not
obviously the right route to a classical problem. It works, and it is now a lineage that
`skills/knowledge/03_waveform_modelling/post_minkowskian_eob_waveforms.md` feeds from.

**A ringdown frequency is an orbital frequency.**
`skills/knowledge/04_black_holes/light_ring_and_the_eikonal_correspondence.md` establishes
that the quasinormal spectrum is governed by null geodesics at the light ring, with the
damping rate given by the Lyapunov exponent of that orbit. **A wave spectrum is predicted
by a geodesic**, which is geometry answering a question about perturbation theory, and the
correspondence converges to `0.999` by `l = 20`.

**And `sech` falls out of a congruence.**
`skills/knowledge/03_waveform_modelling/backwards_one_body.md`: following the null
congruence backwards gives `A = A_p sech[gamma(t - t_p)]` with no parameter fitted, against
`1528` simulations for the alternative construction.

**A case with no physics in it at all.**
`skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md`
derives that `N^(1/d)` sampling density explains the reach of every surrogate in the field:
why the seven-dimensional model stops at mass ratio four and the three-dimensional one
reaches eight on a quarter of the simulations. **That is combinatorics, not gravity**, and
it predicts which models exist.

## What ignoring it costs

**Declining a mapping because it came from the wrong field.** The amplitudes route was
available for years before it was taken seriously by the binary-dynamics community, and
`skills/knowledge/02_binary_dynamics/` now carries two lineages, the traditional
post-Newtonian one and the amplitudes one, precisely so that a result derived in one can be
checked against the other.

## Where this repository does not follow it

**Elegance is not evidence, and this repository treats it as a hypothesis rather than a
guide.** `skills/pitfalls/` exists because flexible and beautiful constructions fit
anything: a nested quasinormal fit cannot get worse, a surrogate reproduces its training
set below the training set's own error, a wavelet basis reconstructs noise. **Wigner's
observation licenses pursuing a mapping. It does not license believing one.**

## Boundary

**Wigner offers no mechanism**, and the essay is a statement of puzzlement rather than an
argument. Reading it as evidence that mathematics is a reliable guide inverts it: the point
is that the reliability is *unexplained*, which is a reason for curiosity and not for
confidence.

**Selection is the obvious counter and the essay does not address it.** Mathematics that
failed to describe nature is not remembered as an example. This repository has instances:
the resummation of a logarithmic series is described in
`skills/knowledge/03_waveform_modelling/resummation_and_the_logarithm_trap.md`, where the
mathematically natural procedure is wrong.

## Source

Wigner, E. P. (1960). *The Unreasonable Effectiveness of Mathematics in the Natural
Sciences*. *Communications on Pure and Applied Mathematics* **13**(1), 1.
DOI 10.1002/cpa.3160130102. **In copyright; cited, not transcribed.**
