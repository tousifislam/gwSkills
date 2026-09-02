# pitfalls

> **A pitfall is a procedure, interpretation, assumption, convention or numerical choice
> that looks reasonable but can produce a scientifically wrong or misleading conclusion.**

`negative_results/` says *X has been shown not to occur.*
**`pitfalls/` says *if you do X this way, you can fool yourself.***

Ten pitfalls, four domains, and every one of them **demonstrated rather than asserted**:
each check constructs the case where the tempting inference gives the wrong answer and
measures how wrong.

## The field that makes this tree distinct

Every file carries a **`tempting_inference`**: the false step written as a syllogism, so
the break is visible rather than described.

```
premise      the mismatch between these two waveforms is 4e-4
conclusion   therefore they are interchangeable
             ^ does not follow
```

**That framing exists nowhere else in the repository.** The knowledge tree carries 1138
`Failure modes` bullets, and they are the raw material, but a bullet says *do not do this*
while a pitfall says *here is the argument you were about to make, and here is where it
breaks*.

## Domains

| Domain | Pitfalls | The one that matters most |
|---|---|---|
| [`waveform_modeling/`](waveform_modeling) | 3 | A mismatch is not a property of a waveform pair |
| [`ringdown/`](ringdown) | 3 | An excellent fit is not a detection |
| [`surrogate_modeling/`](surrogate_modeling) | 2 | Beating your training data is not being better than it |
| [`parameter_estimation/`](parameter_estimation) | 2 | A narrow posterior can be a narrow prior |

## The result this tree opened with

**The same physical waveform error spans a factor of `18.6` in mismatch across total
mass.**
Take one error, `0.5` radians tapered over the last two gravitational-wave cycles before
peak, hold it fixed, and measure the mismatch against an aLIGO noise curve:

| total mass | mismatch |
|---|---|
| `10` solar masses | `6.7e-4` |
| `40` | `5.6e-3` |
| `160` | `1.25e-2` |

**So a mismatch is not a property of two waveforms.** It is a property of two waveforms, a
total mass and a noise curve, and a model validated at one of them is not validated at
another. At low mass the merger error is nearly invisible because the signal-to-noise
ratio lives in the long inspiral; at high mass the merger *is* the signal.

## Scope, honestly

This is a first increment, not the tree. Eight further domains are worth building:
`analytical/`, `numerical_relativity/`, `bhpt_self_force/`, `data_analysis/`,
`astrophysical_inference/`, `machine_learning/`, `conventions/` and
`numerical_computation/`. They are named here so the absence is deliberate.

**The target is not a large number of warnings.** Most of the substance already exists as
`Failure modes` bullets inside knowledge files; what is missing is the syllogism, the
demonstration and the cross-domain index. A pitfall that only restates a bullet has not
earned its file, and [`SCHEMA.md`](SCHEMA.md) says so.
