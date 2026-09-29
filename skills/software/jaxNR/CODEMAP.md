# jaxNR: code map

**Provenance.** Mapped against jaxNR at commit 6f7fd32, dated 2024-12-17, read 2026-09-02;
paths are relative to the repository root. Where the installed code disagrees with this map,
the code wins; see the `Falling back to exploration` section of `SKILL.md`.

## Directory structure

```
src/jaxNR/
├── __init__.py
├── BSSN.py                 # the evolution system
├── initial_condition.py    # initial data
└── data_structure.py       # the grid representation
```

That is close to the whole package.

## Module guide

### `BSSN.py`
The BSSN evolution equations. `skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md`
establishes why a formulation is needed at all: the equations split into evolution and
constraint parts, and naive formulations are not stably hyperbolic. BSSN is one answer, and
a compact implementation is easier to read than a production code.

### `initial_condition.py` and `data_structure.py`
Initial data and the grid. Small.

## What is not here

A working binary evolution additionally needs constraint-satisfying initial data and a
treatment of the junk radiation imperfect data produce
(`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md`), adaptive
mesh refinement, moving punctures or excision, gauge conditions, and waveform extraction
with an error budget
(`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`).

Closing the gap between a stable BSSN implementation and a code that evolves a binary took
two decades, as `skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` records.

## Status

The README describes the package as experimental and lists features the author would like to
implement. Frontmatter label: `maturity: contributed-unreviewed`, the only such entry in
this tree.

## Dependencies

`jax`, `numpy`. For actual numerical-relativity data use
[`../sxs/SKILL.md`](../sxs/SKILL.md) or [`../mayawaves/SKILL.md`](../mayawaves/SKILL.md).
