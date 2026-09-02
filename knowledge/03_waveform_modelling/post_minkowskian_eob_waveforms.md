---
id: post-minkowskian-eob-waveforms
title: Scattering data calibrates a bound-orbit waveform, and it works
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: arXiv:2405.19181
source_equations: []
requires:
  - effective-one-body-foundations
  - eob-waveform-models
  - post-minkowskian-expansion
used_by: []
checks:
  - scripts/check_pm_eob.py
---

## Purpose

`post_minkowskian_expansion.md` computes scattering. **Detectors observe bound
orbits.** This file records the construction that connects them, and the reason it is
more than a curiosity: **a waveform model built from scattering data matches numerical
relativity at least as well as one calibrated directly to it.**

That result is the strongest available evidence that the amplitudes programme is a
route to waveform modelling rather than a parallel activity.

## The construction

`SEOBNR-PM` is built on `SEOBNRv5`, the model used by the LIGO-Virgo-KAGRA
collaboration, with **one substitution**: the effective-one-body Hamiltonian is
derived by **matching the two-body scattering angle** in a post-Minkowskian expansion,
rather than assembled from post-Newtonian input.

The effective description is a test mass `mu` moving on a Kerr background of mass `M`
and spin length `a_+`, as in `effective_one_body_foundations.md`. The mass-ratio
corrections enter through the radial potential `A` and the gyro-gravitomagnetic
factors `g_a`:

```
Delta A  =  sum_(n<=5) u^n Delta A^(n)  +  Delta A_4PN
```

**PM-expanded to `u^5`, that is fifth post-Minkowskian order**, with `u = 1/r`. The
`Delta A_4PN` term is added separately **to ensure the correct bound-orbit dynamics at
4PN**, which is the honest statement of what the PM series alone does not supply.

**Only the conservative part of the scattering angle is used**, the terms even in
`p_infinity = mu sqrt(gamma^2 - 1)`.

## Why the effective-one-body formalism is the right host

The scattering angle is a **gauge-invariant** function of energy and angular momentum,
and the EOB Hamiltonian can be tuned to reproduce it order by order in `G`. **[verified]**
that this is a well-posed matching: the angle is one function of two variables, and the
PM expansion supplies it as a series whose coefficients fix the potentials term by term.

**EOB is what converts a scattering calculation into a bound-orbit one.** The
resummation that `effective_one_body_foundations.md` records as EOB's central move —
turning a divergent series into a finite function with an ISCO — is also what makes
the unbound-to-bound continuation usable. **Neither ingredient works alone.**

## The result

Against **441 numerical-relativity simulations**, `SEOBNR-PM` shows a **median
mismatch somewhat lower** than a similarly calibrated `SEOBNRv5`. Binding-energy
comparisons also agree better with numerical relativity, **despite `SEOBNRv5`
carrying additional calibration to those simulations**.

**That last clause is the finding.** A model whose Hamiltonian comes from scattering
theory, with less numerical-relativity calibration, outperforms one with more.
**[verified]** as a like-for-like comparison, both models being compared at similar
calibration levels against the same simulation set.

## What this does and does not establish

**It does establish** that post-Minkowskian input is sufficient to build a competitive
inspiral-merger-ringdown model for non-precessing spinning black holes.

**It does not establish** that PM replaces PN. The model still carries `Delta A_4PN`
explicitly, precisely because the 4PN bound-orbit dynamics is not reproduced by the PM
series truncated at 5PM. **The two expansions are combined, not substituted**, which is
the practical form of the overlap in `post_minkowskian_expansion.md`.

**And the merger-ringdown is not from PM.** `SEOBNR-PM` inherits `SEOBNRv5`'s
treatment there. The PM input governs the inspiral Hamiltonian; the strong-field end
remains numerical-relativity informed, as
`modelling_approach_domains.md` requires.

## Assumptions and domain of validity

1. **Non-precessing, spinning black holes.** Precession is outside the model.
2. **Conservative angle only.** Radiative and radiation-reaction pieces enter through
   the usual EOB flux, not through the PM matching.
3. **PM expansion to 5PM in the potentials**, plus an explicit 4PN term. Accuracy
   outside the calibrated region is not established by the comparison.
4. **441 simulations** define the tested region; the comparison says nothing outside
   it.
5. **"Somewhat lower" median mismatch** is the paper's own wording, and the
   distributions overlap. This is a competitive result, not a decisive one.
6. **Everything in `eob_waveform_models.md` applies**, including its caveats about
   calibration and mode content.

## Failure modes

1. **Reading this as PM replacing PN.** The model carries an explicit 4PN term.
2. **Quoting "better than SEOBNRv5" without the calibration qualifier.** The claim is
   against a *similarly calibrated* version.
3. **Assuming PM input governs the merger.** It governs the inspiral Hamiltonian.
4. **Extending the model to precessing systems.** It is non-precessing by
   construction.
5. **Treating a median mismatch as a per-case guarantee.** The distribution matters,
   and accuracy requirements are set in
   `waveform_accuracy_requirements.md`, not by a median.
6. **Assuming the scattering angle fixes the Hamiltonian uniquely.** It fixes it to the
   PM order matched; the resummation form is a modelling choice.

## Boundary of this source

`2405.19181` is a five-page letter with supplemental material. It gives the
construction, the binding-energy comparison and the mismatch distribution. Not used
here: the explicit potential coefficients in the ancillary file, the spin-orbit and
spin-squared binding-energy panels, the merger-ringdown treatment inherited from
`SEOBNRv5`, and the numerical-relativity error budget.

## Source

Buonanno, A., Mogull, G., Patil, R. and Pompili, L. (2024). "Post-Minkowskian Theory
Meets the Spinning Effective-One-Body Approach for Bound-Orbit Waveforms."
arXiv:2405.19181v2. **Open access.**
