# Numerical relativity

**Solving the Einstein equations on a computer**, which is the only way to get a waveform
through merger. Every surrogate, every phenomenological model and every effective-one-body
calibration in this repository ultimately rests on the codes below.

Layer 10 is the knowledge, and
`skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md`
is the number that connects the two trees: **a model cannot be more accurate than the
simulations it was built from.**

## Doing it, against using it

```
   DOING NUMERICAL RELATIVITY              USING ITS OUTPUT
   ---------------------------            -------------------
   nrpy      generate the code             sxs      SXS catalogue
     |       symbolic -> C/CUDA            scri     BMS frames, memory
     v                                     mayawaves  MAYA catalogue
   spectre   spectral, task-based          kuibit   Einstein Toolkit output
   GRChombo  finite difference, AMR
   Dendro-GR wavelet-adaptive octree
     |
     v
   waveform at finite radius, or at future null infinity
```

| Package | Role |
|---|---|
| [`../spectre/SKILL.md`](../spectre/SKILL.md) | Discontinuous Galerkin, task-based; SpEC's successor |
| [`../GRChombo/SKILL.md`](../GRChombo/SKILL.md) | Finite difference on block-structured AMR; matter and fundamental physics |
| [`../Dendro-GR/SKILL.md`](../Dendro-GR/SKILL.md) | Wavelet-adaptive octree, multi-GPU; high mass ratio |
| [`../nrpy/SKILL.md`](../nrpy/SKILL.md) | **Generates** the right-hand sides the others hand-write |
| [`../kuibit/SKILL.md`](../kuibit/SKILL.md) | Reads Einstein Toolkit output |
| [`../sxs/SKILL.md`](../sxs/SKILL.md), [`../scri/SKILL.md`](../scri/SKILL.md) | The SXS catalogue, and frame fixing |
| [`../mayawaves/SKILL.md`](../mayawaves/SKILL.md) | The MAYA catalogue |

## Three discretisations, three different answers to the same problem

**The grid is the design decision.** Spectral elements converge faster than any power of the
element size where the solution is smooth, and communicate only through faces.
Block-structured AMR refines by an explicit tagging criterion you write. Wavelet adaptivity
refines wherever the solution's wavelet coefficients exceed a tolerance, so the grid is a
function of the solution rather than of a rule.

**The consequence for convergence testing differs in each case**, and it is the thing to get
right before quoting an error: for wavelet adaptivity, halving the grid spacing while holding
the wavelet tolerance fixed has not halved the error everywhere.

## Where the waveform comes from, and what it costs

**Finite-radius extraction is a systematic.** `psi_4` read on a coordinate sphere at radius
`r` is not the waveform at infinity, and
`skills/knowledge/10_numerical_relativity/waveform_extraction_and_the_error_budget.md`
records that only multiple radii expose it. Every map here recommends the same probe: extract
at several radii, rescale by `r`, and compare.

**Cauchy characteristic extraction removes the systematic instead of estimating it**, by
evolving to future null infinity. `spectre`'s `Cce` system does this. It introduces its own
choices, in particular the BMS frame, which is what [`../scri/SKILL.md`](../scri/SKILL.md)
exists to fix.

**And `psi_4` is not strain.** Two time integrations separate them and each introduces an
integration constant, which is why the choice of integration method changes the low-frequency
content.

## Two things every simulation has that an analyst must handle

**Junk radiation.** The initial data is not exactly a quasi-circular binary, and the
difference radiates away over the first orbits. That stretch must be discarded. See
`skills/knowledge/10_numerical_relativity/initial_data_and_junk_radiation.md`.

**A finite error budget.**
`skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md` covers what one
contains, and it is the floor beneath every waveform model downstream.

## Where this connects to the rest of the tree

| Direction | Goes to |
|---|---|
| What the simulations are for | `skills/knowledge/03_waveform_modelling/surrogates_and_the_numerical_relativity_error_floor.md` |
| Why there are so few of them | `skills/knowledge/03_waveform_modelling/the_dimensionality_wall_in_surrogate_training.md` |
| The formulation question | `skills/knowledge/10_numerical_relativity/the_3plus1_decomposition_and_hyperbolicity.md` |
| Why 2005 was the breakthrough | `skills/knowledge/10_numerical_relativity/the_2005_breakthrough.md` |
| Reaching high mass ratio | `skills/ideas/waveform_modelling/intermediate_mass_ratio_gap.md` |
| Perturbation theory instead | [`../bhptoolkit/SKILL.md`](../bhptoolkit/SKILL.md) |

## What is not mapped here

**The Einstein Toolkit itself is not mapped.** It is a meta-distribution assembled from many
independently maintained thorns by a bootstrap script rather than a single repository, and
mapping it as one package would misrepresent it; `kuibit` and `nrpy`'s `ETLegacy` and
`CarpetX` backends are the parts of that world reached here. `SpEC`, the closed predecessor
to `spectre`, is not public. `Carpet`, `CarpetX`, `Kranc`, `TwoPunctures` and
`SimulationTools` have no maps. `bam` and `THC` are not public.
