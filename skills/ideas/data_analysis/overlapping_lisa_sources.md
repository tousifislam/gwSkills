---
id: overlapping-lisa-sources
title: The confusion foreground ends where the source count per frequency bin falls below one, and that is about one millihertz
domain: data_analysis
version: 0.1.0
status: partially-addressed
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: Which galactic binaries are separable and which form an irreducible foreground, and is the boundary set by the instrument or by the population?
requires: [lisa-analysis-regime, stochastic-background-detection, global-fit-problem, gw-frequency-bands, circular-orbital-decay]
possible_routes: [iterative resolution with a moving threshold, joint foreground and source modelling, exploiting the annual modulation, spatial clustering of the disc population]
software: [bilby, cogwheel]
sources: [arXiv:2311.01300]
checks: scripts/check_confusion.py
---

## Question

Where is the line between a resolvable source and the foreground, and what sets it?

## Why it matters

Everything below that line is noise that must be modelled, and everything above it is a
measurement. The line is not drawn by the instrument, and it moves as the analysis
improves, which is why [[global-fit-problem]] cannot separate the signal model from the
noise model.

## The size of the gap

Two numbers meet. The frequency resolution of an observation of duration `T` is `1/T`, so
for a four-year mission

```
df  =  1 / (4 yr)  =  7.9e-9 Hz
```

The galactic population thins with frequency. For a population whose evolution is driven
by gravitational radiation ([[circular-orbital-decay]]), the number above a given
frequency falls as `f^(-8/3)`, so the number per resolution bin is

```
n(f)  =  |dN/df| df  ~  f^(-11/3)
```

Sources are confused where `n > 1` and resolvable where `n < 1`. With `3e7` binaries
above `0.1` mHz,

| `f` | sources per bin |
|---|---|
| `0.3` mHz | `113` |
| `0.5` mHz | `17.3` |
| `1.0` mHz | `1.37` |
| `1.09` mHz | `1.0` |
| `3` mHz | `0.024` |

The crossing is at `1.09` mHz, in the band where the confusion foreground is observed to
give way, obtained from a resolution bandwidth and a power law with no instrument noise
curve involved.

The edge of the confusion foreground is therefore a property of the population and the
mission duration, not of the detector's sensitivity. A quieter instrument does not move
it. Observing for longer does, because `df` falls as `1/T` and `n` falls with it:
doubling the mission duration halves the number of sources per bin and moves the boundary
down by a factor of `2^(3/11) = 1.22`. The return on a doubled mission is slow, and it is
the only lever available.

Checked in `scripts/check_confusion.py`: `check_the_resolution_bandwidth`,
`check_the_tabulated_counts`, `check_the_crossing_is_near_one_millihertz`,
`check_the_boundary_does_not_depend_on_the_detector`, `check_the_duration_scaling`.

## What is established

- [[lisa-analysis-regime]]: the galaxy overpowers instrument noise below a few mHz, which
  the argument above explains rather than assumes.
- [[circular-orbital-decay]]: where `f^(-8/3)` comes from.
- [[stochastic-background-detection]]: what to do with what cannot be resolved.

## What is missing

1. **The population normalisation.** The `3e7` above is an assumption; the shape is
   theory. The crossing frequency depends on the normalisation only as the `3/11` power,
   so a factor of `10` in the number of binaries moves the boundary by `1.9`, and the
   normalisation is uncertain by about that much.
2. **What happens at `n ~ 1`.** Neither limit applies. Sources are neither cleanly
   separable nor safely averaged, and this is the regime containing the most sources.
3. **Whether the sky helps.** Two binaries in one frequency bin from different directions
   have different annual modulations. The modulation is a second dimension of separation
   and the count above uses only the first, so the effective threshold may be lower than
   `1.2` mHz by an uncomputed factor.

Checked in `scripts/check_confusion.py`: `check_the_population_scaling_is_weak`.

## Possible routes

- **Iterative resolution**, subtracting what is resolvable and re-estimating the
  foreground, accepting that the threshold moves.
- **Model both at once**, with a foreground amplitude fitted jointly.
- **Use the annual modulation** as a second separating dimension: item 3 above, and the
  cheapest route here to test.
- **Use spatial structure**, since the disc population is concentrated toward the galactic
  centre and an isotropic background is not.

## How you would know you succeeded

Given simulated data with a known source list, a recovered catalogue whose completeness
and purity are both quantified as a function of frequency, and a foreground estimate
consistent with the sources that were not recovered. The last clause closes the loop and
is usually omitted.

## Epistemic status

That the galactic foreground dominates at low frequency, and that methods to remove it are
needed, is the white paper's [community-identified-opportunity]. Derived here, not in the
source: the `n(f) ~
f^(-11/3)` count, the `1.09` mHz crossing, the conclusion that the
boundary is set by the population and the mission duration rather than the detector, the
`2^(3/11)` scaling with duration and the `3/11` insensitivity to the population
normalisation. The `f^(-8/3)` cumulative distribution assumes a population in a steady
state driven by gravitational radiation, a standard idealisation and not a fit to a
catalogue.

## Sources

LISA Consortium Waveform Working Group (2023). arXiv:2311.01300. Open access.
Sec. 2.4, Sec. 2.4.3, Sec. 3.1.
