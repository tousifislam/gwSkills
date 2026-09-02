---
id: the-adm-hamiltonian-lineage
title: The post-Newtonian series could not fix one 4PN coefficient by itself, and three external results were needed
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: Schäfer & Jaranowski (2024), Living Rev. Relativ. 27, 2, arXiv:1805.07240
source_equations: []
requires:
  - first-law-and-self-force-comparison
used_by: []
checks:
  - scripts/check_adm.py
---

## Purpose

This layer is anchored on Blanchet's *Living Reviews*, which works in harmonic
coordinates. **There is a second lineage**, the Arnowitt-Deser-Misner Hamiltonian, which
computes the same dynamics by a different route, and this repository's discipline is to
cross-check against independent lineages rather than to trust one. This file is what the
comparison showed, and the answer is more interesting than agreement: **at fourth
post-Newtonian order the two lineages first disagreed, and the resolution required
information that neither could produce.**

## Two routes to the same dynamics

| | harmonic / Fokker-action | ADM Hamiltonian |
|---|---|---|
| variables | positions in harmonic coordinates | canonical positions and momenta |
| output | a Lagrangian, generally with higher derivatives | an autonomous Hamiltonian, via Routhians and order reduction |
| point particles | Dirac deltas, Hadamard or dimensional regularization | Dirac deltas and derivatives, dimensional regularization |

**Both must give the same gauge-invariant relations**, such as the binding energy as a
function of orbital frequency, and the agreement of everything below 4PN is what licenses
this layer to quote one lineage's coefficients.

## Where it broke

The near-zone post-Newtonian computation, formally extended to all space, develops
**infrared divergences** as `r -> infinity`. `SJ` record that regularizing them is
unambiguous **except for a single coefficient**, called `C`, tied to the arbitrariness of
the infrared regulator scale inside a logarithm.

**A single number the formalism could not determine.** And it was not a small effect: it
sits in the 4PN binding energy, which is the quantity every waveform model is calibrated
through.

Separately, `SJ` record that Bernard et al. (2016) computed the 4PN Fokker action in the
harmonic lineage and obtained a nonlocal-in-time Lagrangian **inequivalent** to the ADM
Hamiltonian, with the local parts differing in a few terms and the nonlocal parts
identical but treated differently. **Two independent calculations of the same physical
system disagreed**, which is exactly what independent lineages are for.

## What fixed it

`SJ` list the three ingredients that determined `C = -1681/1536`, and none of them is a
post-Newtonian calculation:

| | Ingredient |
|---|---|
| **1** | the nonlocal 4PN **tail** effect, known since Blanchet & Damour (1988), recovered in the ADM formalism |
| **2** | the **first law of binary black-hole mechanics**, linking `E(j, nu)` to the redshift along circular orbits |
| **3** | a **gravitational self-force** computation of the redshift at first order in `nu`, using an analytic hypergeometric representation of the metric perturbation |

`SJ` call the third "most importantly from the conceptual point of view", and give the
reason: that representation "incorporated a precise matching between the near-zone metric
and the far-zone one, thereby providing the beyond-PN information needed".

**That is the structural lesson and it is worth stating flatly.** The post-Newtonian
expansion is a near-zone expansion. At 4PN the far zone reaches back in through the tail,
and no amount of near-zone work determines the constant it leaves behind. **The
information had to come from a calculation that knew about both zones at once.**

`skills/knowledge/02_binary_dynamics/first_law_and_self_force_comparison.md` already carries
ingredients 2 and 3 as a validation of dimensional regularization. **This file is why they
were needed**: not as a check after the fact, but as an input without which the series was
incomplete.

**And `C = -1681/1536` is a rational number** **[verified]**, `-1.09440`, which is the
signature of an analytic determination rather than a fit. A numerically determined
coefficient would not be a ratio of small integers, and earlier numerical self-force work
had only given it approximately.

## Where the lineages stand now

`SJ` report that 5PN Hamiltonians have been derived by two groups and that "up to three
rational numbers, the results do agree", and that at 6PN an effective one-body Hamiltonian
is almost complete "with 4 coefficients still unknown".

**So the pattern persists.** Each order leaves a small number of coefficients that the
formalism cannot fix internally, and they are supplied by self-force, post-Minkowskian
scattering, or effective one body. `skills/knowledge/02_binary_dynamics/` carries the scattering
route in its post-Minkowskian files and
`skills/knowledge/03_waveform_modelling/self_force_information_in_eob.md` carries the self-force
one; **this file is the reason both exist as ingredients rather than as alternatives.**

## Inputs and output

Input: a matter model, a coordinate or canonical formulation, and a regularization scheme.
Output: a Hamiltonian or Lagrangian to some post-Newtonian order. **The output is not
unique until the gauge is fixed**, which is why only gauge-invariant relations can be
compared between lineages, and why the disagreement above was partly about how to treat a
nonlocal term rather than about the term itself.

## Assumptions and domain of validity

`SJ` cover non-spinning dynamics through 5PN, spin-orbit and spin-spin to
next-to-next-to-next-to-leading order, cubic and quartic spin to next-to-leading, tidal
interactions to next-to-next-to-leading, and radiation reaction to 3.5PN. This file uses
only the account of the 4PN infrared ambiguity and its resolution. The `C` value is for
the specific regularization scheme `SJ` describe; a different scheme moves the split
between local and nonlocal pieces.

## Conventions

`nu` is the symmetric mass ratio, `E(j, nu)` the binding energy as a function of reduced
angular momentum. "Nonlocal in time" means the Lagrangian involves an integral over the
whole past, which is what a tail is. `SJ` denotes Schäfer & Jaranowski.

## Failure modes

1. **Assuming a post-Newtonian coefficient is determined by post-Newtonian work.** At 4PN
   one was not, and at 5PN and 6PN several still are not.
2. **Treating agreement between lineages below 4PN as guaranteeing it above.** It did not.
3. **Comparing coordinate-dependent quantities between lineages.** Only gauge invariants
   are comparable, and the 4PN dispute was partly about the treatment of a term both
   agreed on.
4. **Reading `C = -1681/1536` as a fit.** It is analytic, and its being a small rational is
   the evidence.
5. **Assuming the nonlocal tail term can be expanded away.** It is an integral over the
   past, and truncating it is what created the ambiguity.
6. **Using self-force results only as a validation.** At 4PN they were an input the series
   could not do without.
7. **Assuming the higher orders are now closed.** `SJ` record three unresolved rationals
   at 5PN and four unknown coefficients at 6PN.

## Boundary of this source

`SJ` is a `63000`-word review of the ADM Hamiltonian formalism and its application, and
this file uses its introductory account of the 4PN infrared ambiguity and its resolution,
plus the status statements at 5PN and 6PN. **The Hamiltonians themselves, the tetrad
formulation for spin, the order-reduction procedure, the tidal Hamiltonians and the
radiation-reaction dynamics are all outside this file**, and any of them would be a
legitimate cross-check against the harmonic-coordinate results this layer already carries.
`SJ` do not adjudicate the Bernard et al. disagreement here beyond describing it.

## Source

Schäfer, G. and Jaranowski, P. (2024). "Hamiltonian formulation of general relativity and
post-Newtonian dynamics of compact binaries." *Living Rev. Relativ.* **27**, 2.
arXiv:1805.07240v5. Secs. 1, 6.2, 6.3.3, 6.3.5. **Open access.**
See `references/sources.md`.
