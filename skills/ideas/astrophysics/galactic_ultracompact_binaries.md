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

**Every other file in this directory treats Galactic binaries as noise. What are they as
sources?**

## Why it matters

They are the **only guaranteed** gravitational-wave sources: some are already known from
optical surveys, with periods and sky positions measured, so their signals can be
predicted rather than searched for. And they are the largest catalogue any
gravitational-wave instrument will produce, by orders of magnitude over everything else
in this repository combined.

## The size of the gap

**The striking part is that the noise calculation and the catalogue calculation are the
same calculation.** `../data_analysis/overlapping_lisa_sources.md` derives the confusion
boundary by asking where the number of sources per frequency resolution bin falls below
one, and gets `1.089` mHz from a bandwidth and a power law with no instrument noise curve
involved. **Integrating the same population above that boundary gives the number that are
individually resolvable:** **[verified]**

```
N(> 1.089 mHz)  =  5.15e4
```

**Tens of thousands, which is what the white papers expect**, obtained here from the
confusion argument rather than from a population synthesis. **The foreground's edge and
the catalogue's size are one number seen from two sides**, and that is worth stating
plainly: a source is resolvable exactly when it is not part of the noise, so the same
threshold that defines the noise defines the catalogue.

Two consequences follow immediately.

**The resolvable fraction is `1.7e-3`** **[verified]**. Of the tens of millions of
ultracompact binaries in the Galaxy, **about one in six hundred is a source and the rest
are noise.** The population is overwhelmingly unresolved, which is why
[[global-fit-problem]] cannot separate the signal model from the noise model.

**The boundary is a period, not just a frequency.** With `f_gw = 2/P` for a circular
binary, `1.089` mHz is an orbital period of **`30.6` minutes** **[verified]**. The white
paper's definition of an ultracompact binary is a period under one hour. **So roughly the
shorter-period half of the defined population is resolvable and the longer-period half is
foreground**, and the dividing line is a mission-duration property, not a stellar one.

## What is established

- [[overlapping-lisa-sources]]: the confusion boundary, and that it moves as `T^(-3/11)`.
- [[circular-orbital-decay]]: where the `f^(-8/3)` population shape comes from.
- [[chirp-mass]]: what the frequency derivative measures, and what it does not.
- [[roche-lobes-and-mass-transfer]]: why many of these systems are not simply inspiralling.
- [[chandrasekhar-limit-and-degenerate-stars]]: the mass scale of the components.

## What is missing

1. **A joint gravitational-wave and optical catalogue.** The white papers' central
   argument is that combining with Gaia and LSST gives masses, radii and orbital dynamics
   that neither messenger yields alone. **The gravitational wave gives the chirp mass and
   the distance; the optical gives the individual masses and the radii.** Nothing in this
   repository currently describes how those are combined, and the machinery is closer to
   `skills/knowledge/11_multimessenger/` than to anything in this directory.
2. **The frequency derivative is not always gravitational.** [[chirp-mass]] establishes
   that `fdot` gives the chirp mass **for a binary driven by gravitational radiation
   alone**. Many of these systems are transferring mass, which drives the frequency the
   other way. **So a measured `fdot` is a chirp mass only after the mass transfer is ruled
   out, and a system where it is not ruled out has a sign ambiguity rather than an error
   bar.** This is the single most important trap in the subject and it has no file.
3. **Verification binaries as calibrators.** A handful are known optically with the
   parameters that fix their gravitational-wave signal. **A predicted signal that does not
   appear is an instrument problem, not an astrophysics result**, which makes them the
   only sources that test the detector rather than the sky. Their use as a calibration set
   is not formalised.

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
surveys are the white papers' [**community-consensus**]. **The derivation of `5.15e4`
resolvable systems from this repository's own confusion boundary, the observation that the
noise threshold and the catalogue size are one calculation, the resolvable fraction of
`1.7e-3`, and the `30.6` minute period boundary are derived here.** The population
normalisation and the `f^(-8/3)` shape are the same idealisations
`../data_analysis/overlapping_lisa_sources.md` records, The catalogue size inherits weak dependence on both:
solving the threshold gives `N_resolvable ~ N_0^(3/11) T^(8/11)` **[verified]**, so ten
times more binaries in the Galaxy gives `1.87` times the catalogue, and doubling the
mission gives `1.66`. **The catalogue is more sensitive to how long the mission runs than
to how many binaries exist**, which is the reverse of the usual expectation and follows
because a longer mission both narrows the bins and lowers the boundary.

## Sources

Littenberg, T. B., Breivik, K., Brown, W. R., Eracleous, M., Hermes, J. J. *et al.*
(2019). *Gravitational Wave Survey of Galactic Ultra Compact Binaries*. arXiv:1903.05583.
**Open access.**

Baker, J., Haiman, Z., Rossi, E. M., Berger, E., Brandt, N. *et al.* (2019).
*Multimessenger science opportunities with mHz gravitational waves*. arXiv:1903.04417.
**Open access.**
