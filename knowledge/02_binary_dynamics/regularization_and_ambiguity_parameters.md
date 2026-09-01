---
id: regularization-and-ambiguity-parameters
title: Self-field regularization and the ambiguity parameters
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: []
requires: [pn-order-counting]
used_by: []
checks: scripts/check_pn_structure.py
---

## Purpose

Explain why a point-mass post-Newtonian calculation is not well defined until a
regularization is chosen, and why that is not a technicality: twice in the history
of the field, at 3PN and again at 4PN, the standard method left a **numerical
coefficient undetermined**.

## The problem

A point mass has a divergent self-field at its own location. Every PN calculation
of the equations of motion or the multipole moments therefore encounters
divergent integrals, and needs a prescription to extract a finite answer. Two
distinct kinds occur:

| Divergence | Where | Cured by |
|---|---|---|
| **UV**, ultra-violet | at the particle worldlines | dimensional regularization |
| **IR**, infra-red | at large distances from the source | dimensional regularization, or the equivalent `B_eps` procedure |

[`B` Sec. 3.1]

## Why Hadamard is not enough

The **Hadamard partie finie** regularization is the classical prescription and is
described in `B` Sec. 3.1.1. It is not complete.

**At 3PN, the equations of motion contained an unspecified numerical coefficient,
called an "ambiguity", due to the incompleteness of the Hadamard UV
regularization.** [`B` Sec. 1.2.1] The coefficient was fixed only by redoing the
calculation with **dimensional regularization**, independently within the
ADM-Hamiltonian formalism and within the harmonic-coordinate equations of motion,
with agreeing results.

The same applied to the radiation field: the 3PN mass quadrupole moment of a
compact binary "crucially requires dimensional regularization for treating UV
divergences". [`B` Sec. 1.2.2]

There is an interesting exception. The **surface-integral method** of Itoh and
Futamase obtains the complete 3PN equations of motion **without needing a
self-field regularization at all**, by working with extended bodies and surface
integrals rather than point sources. [`B` Sec. 1.2.1]

## It happened again at 4PN

The first complete 4PN dynamics combined the local terms with the non-local tail
term of [[tails-and-hereditary-integrals]], and **still contained one ambiguity
parameter**, this time from the **IR** divergences rather than the UV. It was fixed
by matching to auxiliary results imported from **gravitational self-force**
theory. [`B` Sec. 1.2.1]

An independent derivation, using the Fokker Lagrangian in harmonic coordinates,
was **the first to obtain the 4PN result from scratch with no ambiguity parameter
and without importing a self-force calculation**, by using dimensional
regularization for **both** UV and IR divergences. The effective field theory
approach also reached ambiguity-free results at 4PN.

**So the pattern repeated one full PN order later, with the divergence type
changed from UV to IR.** That is the reason to treat "which regularization" as a
first-class question about any high-order PN coefficient, rather than as an
implementation detail.

## What this means in practice

1. **A PN coefficient is a claim about a regularization scheme**, at least until
   independent derivations by different methods agree. `B` is careful to record,
   for each order, which groups derived it and by which method, precisely because
   agreement across methods is the evidence.
2. **Cross-method agreement is the standard of proof** in this field: ADM
   Hamiltonian, harmonic-coordinate equations of motion, surface integrals, EFT,
   and self-force each provide an independent route.
3. **"Ambiguity parameter" is a term of art**, meaning a coefficient the method
   cannot determine, not a physical uncertainty. Once fixed, it is fixed.

## Failure modes

1. **Assuming a published high-order PN coefficient is method independent.** At
   3PN and 4PN it was not, until it was.
2. **Treating Hadamard partie finie as sufficient at high order.** It is
   incomplete from 3PN.
3. **Conflating UV and IR divergences.** They arise in different places and were
   the obstruction at different orders.
4. **Assuming an ambiguity parameter represents physical uncertainty.** It is a
   gap in the method.
5. **Assuming dimensional regularization is always required.** The surface-integral
   approach avoids UV regularization entirely, which is itself evidence that the
   ambiguity was a method artifact.
6. **Citing a 4PN result without noting whether it imported self-force input.**
   The first derivation did; a later one did not.

## Boundary of this source

`B` Secs. 3.1.1 through 3.1.4 give the technical treatment: Hadamard's
regularization, dimensional regularization of the equations of motion and of the
radiation field, and infra-red divergences and radiative modes. This file carries
only the conceptual point and the history. Nothing here lets a reader perform a
regularization.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Secs. 1.2.1, 1.2.2 and
3.1. Attributions for each derivation are given there.
