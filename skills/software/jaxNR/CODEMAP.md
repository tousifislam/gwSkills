# jaxNR — Code Map

> **Provenance.** Mapped against jaxNR at commit 6f7fd32, dated 2024-12-17, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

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
constraint parts, and naive formulations are not stably hyperbolic. **BSSN is one answer to
that**, and a compact implementation of it is readable in a way a production code is not.

### `initial_condition.py` and `data_structure.py`
Initial data and the grid. Small.

## What is not here

A working binary evolution additionally needs constraint-satisfying initial data and a
treatment of the junk radiation imperfect data produce
(`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md`), adaptive
mesh refinement, moving punctures or excision, gauge conditions, and waveform extraction
with an error budget
(`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`).

**The gap between a stable BSSN implementation and a code that evolves a binary is where two
decades of the field went**, which
`skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` records.

## Status

The README describes the package as experimental and lists features the author would like to
implement. **This map's frontmatter carries `maturity: contributed-unreviewed`, the only
such entry in this tree**, and that is the honest label.

## Dependencies

`jax`, `numpy`. For actual numerical-relativity data use
[`../sxs/SKILL.md`](../sxs/SKILL.md) or [`../mayawaves/SKILL.md`](../mayawaves/SKILL.md).
