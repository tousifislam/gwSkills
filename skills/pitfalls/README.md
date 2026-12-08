# pitfalls

> **A pitfall is a procedure, interpretation, assumption, convention or numerical choice
> that looks reasonable but can produce a scientifically wrong or misleading conclusion.**

`negative_results/` says *X has been shown not to occur.*
`pitfalls/` says *if you do X this way, you can fool yourself.*

Eleven pitfalls, four domains. Each check constructs the case where the tempting inference
gives the wrong answer and measures how wrong. [`SCHEMA.md`](SCHEMA.md) defines the
frontmatter and sections.

## The tempting inference

Every file carries a `tempting_inference`: the false step written as a syllogism, so the
break is visible rather than described.

```
premise      the mismatch between these two waveforms is 4e-4
conclusion   therefore they are interchangeable
             ^ does not follow
```

The knowledge tree carries 1304 `Failure modes` bullets, which are the raw material. A
bullet says *do not do this*; a pitfall says *here is the argument you were about to
make, and here is where it breaks*.

## Domains

| Domain | Pitfalls | The one that matters most |
|---|---|---|
| [`waveform_modeling/`](waveform_modeling) | 3 | A mismatch is not a property of a waveform pair |
| [`ringdown/`](ringdown) | 3 | An excellent fit is not a detection |
| [`surrogate_modeling/`](surrogate_modeling) | 3 | Beating your training data is not being better than it |
| [`parameter_estimation/`](parameter_estimation) | 2 | A narrow posterior can be a narrow prior |

## Mismatch across total mass

The same physical waveform error spans a factor of `18.6` in mismatch across total mass.
Take one error, `0.5` radians tapered over the last two gravitational-wave cycles before
peak, hold it fixed, and measure the mismatch against an aLIGO noise curve:

| total mass | mismatch |
|---|---|
| `10` solar masses | `6.7e-4` |
| `40` | `5.6e-3` |
| `160` | `1.25e-2` |

A mismatch is a property of two waveforms, a total mass and a noise curve, and a model
validated at one of them is not validated at another. At low mass the merger error is
nearly invisible because the signal-to-noise ratio lives in the long inspiral; at high
mass the merger *is* the signal.
