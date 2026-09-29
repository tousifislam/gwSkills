---
name: jaxNR
description: >
  An experimental GPU-accelerated numerical relativity code in JAX, implementing the BSSN
  formulation. Load this only with the author's own label in mind: it is explicitly
  experimental and is not a production evolution code. Covers what exists so far, why the
  formulation choice is the whole difficulty, and what a working code would additionally
  need.
version: 0.1.0
maturity: contributed-unreviewed
kind: software-map
domain: [numerical_relativity]
package: jaxNR
mapped_against: "jaxNR at commit 6f7fd32, 2024-12-17, read 2026-09-02"
repository: https://github.com/kazewong/jaxNR
repository_access: public
pypi: none
documentation: repository README
related: [mayawaves, sxs, scri, JaxNRSur, ripple]
knowledge:
  - knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md
  - knowledge/10_numerical_relativity/the_2005_breakthrough.md
  - knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md
  - knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md
---

# jaxNR

`jaxNR` is an attempt at GPU-accelerated numerical relativity in JAX, with a BSSN
implementation. Its README describes it as experimental. Use it as a readable BSSN
implementation, not to run a production simulation.

`skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` records that Einstein's
equations were known for ninety years before two black holes could be evolved through a
merger, and that what was missing was a formulation. BSSN is one of the answers, and a
compact implementation is easier to read than a production code.

## Links

| | |
|---|---|
| Repository | https://github.com/kazewong/jaxNR |
| PyPI | not on PyPI |
| Documentation | repository README |

## Entry point

None yet. `src/jaxNR/BSSN.py` holds the evolution equations, `initial_condition.py` the
initial data, and `data_structure.py` the grid representation. The README lists features the
author would like to implement, the clearest statement of scope available.

## Conventions and traps

**Take the maturity label seriously.** `maturity: contributed-unreviewed` in the frontmatter
is the only such entry in this tree, and the author describes the package as experimental.
Do not present a result from it as a numerical-relativity simulation without extensive
independent validation.

**BSSN is a formulation, and the formulation decides whether the evolution is stable.**
`skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md`
establishes that Einstein's equations split into evolution and constraint parts and that
naive formulations are not stably hyperbolic. A BSSN implementation that evolves stably for
a short time is not yet a code that evolves a binary; closing that gap took the field two
decades.

**What a working evolution needs beyond the equations**, none of which is visible here:
constraint-satisfying initial data and the junk radiation that imperfect data produce
(`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md`), adaptive
mesh refinement, moving punctures or excision, gauge conditions that keep the coordinates
usable, and waveform extraction at finite radius with an error budget
(`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`).

**JAX would make the evolution differentiable.** That would give gradients of a waveform
with respect to initial data, which no production code offers. It is not yet available.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). In short: `BSSN.py` holds the evolution system,
`initial_condition.py` the initial data, `data_structure.py` the grid, and that is close to
all of it.

## Falling back to exploration

This map describes commit `6f7fd32`; an experimental package changes fast. Follow the
protocol in [`../EXPLORATION.md`](../EXPLORATION.md): read the README's feature list first,
since the distance between what is listed and what is implemented is the state of the
package, then `BSSN.py`.

For numerical-relativity data, use [`../sxs/SKILL.md`](../sxs/SKILL.md) or
[`../mayawaves/SKILL.md`](../mayawaves/SKILL.md); for surrogate waveforms built from it,
[`../JaxNRSur/SKILL.md`](../JaxNRSur/SKILL.md).
