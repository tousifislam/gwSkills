---
id: galactic-ultracompact-binaries
title: The loudest foreground is also the largest catalogue, and one calculation gives both
domain: astrophysics
version: 0.1.0
status: open
maturity: established-open-problem
origin_type: white-paper
statement_strength: community-consensus
question: What can be measured from the tens of thousands of resolvable Galactic ultracompact binaries, given that the same population is simultaneously the dominant noise source below a millihertz?
requires: [overlapping-lisa-sources, circular-orbital-decay, chirp-mass, roche-lobes-and-mass-transfer, chandrasekhar-limit-and-degenerate-stars, common-envelope-and-supernova-kicks, global-fit-problem]
possible_routes: [joint gravitational-wave and optical catalogues, verification binaries as instrument calibrators, mass transfer signatures in the frequency derivative, tidal and rotational effects on the phase]
software: [bilby, cogwheel, gwGenealogy]
sources: [arXiv:1903.05583, arXiv:1903.04417]
checks: scripts/check_ultracompact.py
---

## Question

Galactic binaries are usually treated as noise. What are they as sources?

## Why it matters

They are the only guaranteed gravitational-wave sources: some are already known from
optical surveys, with periods and sky positions measured, so their signals can be
predicted rather than searched for. They are also the largest catalogue any
gravitational-wave instrument will produce, by orders of magnitude over every other
source class combined.

## The size of the gap

The noise calculation and the catalogue calculation are the same calculation.
`../data_analysis/overlapping_lisa_sources.md` derives the confusion boundary by asking
where the number of sources per frequency resolution bin falls below one, and gets
`1.089` mHz from a bandwidth and a power law with no instrument noise curve involved.
Integrating the same population above that boundary gives the number that are
individually resolvable:

```
N(> 1.089 mHz)  =  5.15e4
```

Tens of thousands, as the white papers expect, obtained from the confusion argument
rather than from a population synthesis. A source is resolvable when it is not part of
the noise, so the threshold that defines the noise also defines the catalogue.

Two consequences follow.

The resolvable fraction is `1.7e-3`. Of the tens of millions of ultracompact binaries in
the Galaxy, about one in six hundred is a source and the rest are noise. The population
is overwhelmingly unresolved, which is why [[global-fit-problem]] cannot separate the
signal model from the noise model.

The boundary is also a period. With `f_gw = 2/P` for a circular binary, `1.089` mHz is an
orbital period of `30.6` minutes. The white paper defines an ultracompact binary as one
with period under one hour, so roughly the shorter-period half of the defined population
is resolvable and the longer-period half is foreground. The dividing line is a
mission-duration property, not a stellar one.

Checked in `scripts/check_ultracompact.py`: `check_the_resolvable_catalogue_is_fifty_thousand`,
`check_the_resolvable_fraction`, `check_the_boundary_is_a_half_hour_period`.

## What is established

- [[overlapping-lisa-sources]]: the confusion boundary, and that it moves as `T^(-3/11)`.
- [[circular-orbital-decay]]: where the `f^(-8/3)` population shape comes from.
- [[chirp-mass]]: what the frequency derivative measures, and what it does not.
- [[roche-lobes-and-mass-transfer]]: why many of these systems are not simply inspiralling.
- [[chandrasekhar-limit-and-degenerate-stars]]: the mass scale of the components.

## What is missing

1. **A joint gravitational-wave and optical catalogue.** The white papers argue that
   combining with Gaia and LSST gives masses, radii and orbital dynamics that neither
   messenger yields alone: the gravitational wave gives the chirp mass and the distance,
   the optical gives the individual masses and the radii. How the two are combined is not
   yet written down, and the machinery belongs closer to `skills/knowledge/11_multimessenger/`.
2. **The frequency derivative is not always gravitational.** [[chirp-mass]] establishes
   that `fdot` gives the chirp mass for a binary driven by gravitational radiation alone.
   Many of these systems are transferring mass, which drives the frequency the other way.
   A measured `fdot` is a chirp mass only after mass transfer is ruled out, and a system
   where it is not ruled out has a sign ambiguity rather than an error bar.
3. **Verification binaries as calibrators.** A handful are known optically with the
   parameters that fix their gravitational-wave signal. A predicted signal that does not
   appear is an instrument problem, not an astrophysics result, so these are the only
   sources that test the detector rather than the sky. Their use as a calibration set is
   not formalised.

## Possible routes

| Route | What it gives |
|---|---|
| Joint optical and gravitational catalogues | Masses and radii, from two messengers |
| Verification binaries | Instrument validation from guaranteed signals |
| The sign and size of `fdot` | Mass transfer separated from inspiral |
| Tidal and rotational phase terms | Interior structure of a white dwarf |

## How you would know you succeeded

A catalogue of resolvable binaries with individual component masses, in which the
gravitational-wave and optical determinations agree, and in which every system's `fdot`
is attributed to inspiral or to mass transfer rather than assumed.

## Epistemic status

That ultracompact binaries are a major LISA source class, that tens of millions exist and
tens of thousands are resolvable, and that the science comes from combining with optical
surveys are the white papers' [community-consensus]. Derived here, not in the sources: the
`5.15e4` resolvable systems from the confusion boundary, the identity of the noise
threshold and the catalogue threshold, the resolvable fraction of `1.7e-3`, and the `30.6`
minute period boundary. The population normalisation and the `f^(-8/3)` shape are the same
idealisations `../data_analysis/overlapping_lisa_sources.md` records, and the catalogue
size depends on both only weakly: solving the threshold gives
`N_resolvable ~ N_0^(3/11) T^(8/11)`, so ten times more binaries in the Galaxy gives `1.87`
times the catalogue, and doubling the mission gives `1.66`. The catalogue is more sensitive
to mission duration than to the number of binaries, because a longer mission both narrows
the bins and lowers the boundary.

Checked in `scripts/check_ultracompact.py`: `check_the_catalogue_size_inherits_the_weak_scalings`.

## Sources

Littenberg, T. B., Breivik, K., Brown, W. R., Eracleous, M., Hermes, J. J. *et al.*
(2019). *Gravitational Wave Survey of Galactic Ultra Compact Binaries*. arXiv:1903.05583.
Open access.

Baker, J., Haiman, Z., Rossi, E. M., Berger, E., Brandt, N. *et al.* (2019).
*Multimessenger science opportunities with mHz gravitational waves*. arXiv:1903.04417.
Open access.
