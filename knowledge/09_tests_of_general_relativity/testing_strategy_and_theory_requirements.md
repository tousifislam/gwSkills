---
id: testing-strategy-and-theory-requirements
title: Top-down needs a theory nobody has; bottom-up needs a parametrization
layer: 09_tests_of_general_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:2408.05240
source_equations: []
requires: []
used_by:
  - parametrized-post-einsteinian-framework
checks:
  - scripts/check_tests_of_gr.py
---

## Purpose

"Testing general relativity with gravitational waves" names two research programmes
that share almost nothing methodologically. **Confusing them is the commonest error
in reading the literature**, because a constraint from one does not mean what a
constraint from the other means. This file separates them, and records the criteria
that decide which theories are worth testing at all.

## Two programmes

| | **Direct tests** | **Generic tests** |
|---|---|---|
| direction | top-down | bottom-up |
| start from | a specific action | a feature of GR |
| method | derive field equations, solve for a binary | ask what its absence would look like |
| output | a bound on that theory's coupling | a bound on a meta-parameter |
| weakness | **you must pick a theory** | **a deviation maps to no theory** |

**Direct tests were the traditional approach**, the prototype being Jordan-Fierz-
Brans-Dicke theory: solve the modified field equations in the post-Newtonian
approximation, predict the waveform, compare.

**Their advantage is their disadvantage.** You get well-defined field equations, and
you learn about exactly one theory. `YSY` is blunt about the consequence: going from
an action to a gravitational-wave observable is "incredibly difficult, time and
computationally consuming", so **doing this for every candidate theory is
unfeasible**, and there is no compelling theory to single out.

**Generic tests** ask instead how the *absence* of a feature of GR would show up: a
massive graviton, Lorentz or parity violation, extra dimensions. One builds a
**meta-observable** that interpolates over the known possibilities, which is the
parametrized post-Einsteinian framework of
`parametrized_post_einsteinian_framework.md`, built in analogy with the parametrized
post-Newtonian scheme used in the solar system.

**The cost is interpretive.** `YSY`: if a deviation is found, **there is no
one-to-one mapping between it and a particular theory.** A generic test can say
"not GR"; it cannot say what instead.

## The second axis: generation against propagation

Independently of direct versus generic, a modification acts either on **how the waves
are made** or on **how they travel**. The distinction matters observationally because
**propagation effects accumulate with distance while generation effects do not**, so
the two scale differently across a catalogue and are separable in principle even when
degenerate in a single event.

## What makes a theory worth testing

`YSY` Sec. 2.1 sets out the criteria, and they are a usable filter:

**1. Precision tests.** The theory must pass all existing solar-system, binary-pulsar,
cosmological and laboratory tests. This subdivides:

- **1a. A general relativity limit** exists, continuous or not, in which predictions
  agree with GR to experimental precision.
- **1b. Known solutions exist**: nearly flat spacetime, nearly Newtonian stars,
  cosmological solutions.
- **1c. Those solutions are stable** to small perturbations on timescales shorter
  than the age of the Universe.

**These are not independent, and the implications run one way only.** A weak-field
limit usually implies known solutions; **the existence of solutions does not imply
they are stable.** `YSY` makes that point explicitly, and it is where several
otherwise viable theories fail.

**2. Well motivated from fundamental physics** - derived from some deeper theory
addressing a real problem, such as late-time acceleration or the incompatibility of
quantum mechanics with GR.

**3. A well-posed initial-value formulation** - a wide class of freely specifiable
initial data yielding a unique solution depending **continuously** on that data.
**Continuity is the operative word**: without it the theory loses predictive power,
since initial conditions are only ever known to finite accuracy, and causality
requires solutions to stay inside the causal future of the data.

**`YSY`'s verdict: no known theory possesses all of these**, with the possible
exception of scalar-tensor theories with spontaneous scalarization. **That absence is
precisely why generic tests dominate the field.**

## Assumptions and domain of validity

1. **The criteria are a community consensus, not a theorem.** `YSY` says the number
   and details "depend on the theorist's taste"; only criterion 1 is universally
   agreed.
2. **Criterion 2 is a judgement**, not a test, and `YSY` addresses the objection that
   it implies undetectably small deviations.
3. **The taxonomy is about method, not about strength.** A direct bound and a generic
   bound are not comparable numbers.
4. **Effective field theories** may satisfy well-posedness only within a regime of
   validity; `YSY` Sec. 2.2 develops this and it is not reproduced here.

## Failure modes

1. **Reading a generic constraint as a constraint on a named theory.** There is no
   one-to-one map from a ppE deviation back to an action.
2. **Reading a direct constraint as a general statement about GR.** It bounds one
   theory's coupling and says nothing about the rest of theory space.
3. **Comparing a direct and a generic bound as if commensurate.**
4. **Assuming a theory with a GR limit is viable.** It must also have stable
   solutions, which is a separate and stronger requirement.
5. **Ignoring well-posedness.** A theory without it cannot be evolved numerically,
   so it cannot be tested with merger waveforms at all.
6. **Conflating generation and propagation modifications.** They scale differently
   with distance, which is what makes them separable.
7. **Treating "no compelling alternative theory" as a reason not to test.** It is
   `YSY`'s reason to prefer generic tests, not to stop.

## Boundary of this source

`YSY` is a Living Review of roughly two hundred pages; this file takes only the
methodological framing of Secs. 1 and 2.1 and the taxonomy of Sec. 4.1. The catalogue
of explored theories in Sec. 2.3, the well-posedness discussion in Sec. 2.2, the
detector descriptions in Sec. 3, and the pulsar-timing results in Sec. 5 are not used
here.

## Source

Yunes, N., Siemens, X. and Yagi, K. (2024). "Gravitational-Wave Tests of General
Relativity with Ground-Based Detectors and Pulsar-Timing Arrays." arXiv:2408.05240v1.
**Open access.** An update to *Living Reviews in Relativity* **16**, 9 (2013),
arXiv:1304.3473. Secs. 1, 2.1, 4.1.
