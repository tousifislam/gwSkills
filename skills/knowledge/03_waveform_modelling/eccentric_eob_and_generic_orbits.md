---
id: eccentric-eob-and-generic-orbits
title: Eccentric radiation reaction is good to five percent where circular is good to a thousandth
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Albanesi et al. (2025), arXiv:2503.14580; Faggioli et al. (2025), arXiv:2405.19006
source_equations: []
requires:
  - effective-one-body-foundations
  - resummation-and-the-logarithm-trap
used_by: []
checks:
  - scripts/check_eccentric.py
---

## Purpose

`skills/knowledge/02_binary_dynamics/eccentricity_evolution.md` gives the dynamics of an
eccentric orbit and `skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md` records
that there are three definitions and none is gauge invariant. **This file is what
happens when a waveform model has to actually emit from one**, and the headline is a
gap in accuracy between the circular and eccentric sectors that is three orders of
magnitude wide.

## The radiation reaction is the weak link

`FvdMB` test an EOB radiation-reaction force for eccentric planar orbits of a test mass
on Kerr, containing 3PN non-spinning and 2PN spin contributions, against numerical
fluxes from frequency- and time-domain Teukolsky codes. Over

```
0 <= e <= 0.7        -0.99 <= a/M <= 0.99        x = <M Omega>^(2/3) = 0.06
```

corresponding to semi-latus rectum `9M < p < 17M`, they find fractional flux differences
**below `5 %`**.

**Put that next to the circular numbers and the gap is the story.** `SEOBNRv5HM` reaches
`1e-3` unfaithfulness in `90 %` of quasi-circular cases
([[seobnrv5-construction]]) and the improved `TEOBResumS-Dali` a median of `3.09e-4`
([[resummation-and-the-logarithm-trap]]). A `5 %` flux error is **fifty to a hundred and
sixty times** larger than those mismatches **[verified]**, and it is in the flux rather
than the waveform, so it accumulates over the inspiral rather than appearing once.

This is not a criticism of `FvdMB`, whose point is that the different post-Newtonian
truncations show the *expected* scaling in the weak field, which is the check that the
analytic structure is right. **It is a statement about where eccentric modelling
currently is**: the analytic ingredient is verified to be correctly structured and is
`5 %` accurate in the mildly strong field, and the circular sector it must reduce to is
three orders of magnitude better.

**Why eccentricity is harder is not mysterious.** A circular orbit has one frequency and
its radiation reaction is a function of one variable. An eccentric orbit has two, and
the flux must be resummed in both, with the eccentric direction having far less analytic
information behind it. The resummation problem of
[[resummation-and-the-logarithm-trap]] is correspondingly worse.

## The unified model, and what it is unified over

`AGB` present `TEOBResumS-Dali` as the first model covering generic compact binaries on
arbitrary orbits: black holes, neutron stars and mixed systems, on quasi-circular,
eccentric and non-planar orbits, through merger, **and including scattering**. It is
validated against `1395` numerical-relativity simulations.

**Scattering is the entry worth pausing on.** A bound-orbit waveform model that also
reproduces unbound encounters is being tested against data from a regime with no overlap
in phenomenology, which is the same kind of cross-validation that
[[post-minkowskian-eob-waveforms]] describes from the other direction: scattering data
calibrating a bound-orbit model. `NCG` quantify the agreement as **within about `1 %`
for small scattering angles**, degrading as the immediate-capture threshold is
approached, which is exactly where the perturbative organization should fail.

For eccentric coalescences `NCG` report unfaithfulness **well below `1e-2` and mostly
around `1e-3`**. So the *waveform* in the eccentric sector reaches roughly where the
circular sector was a generation ago, while the underlying flux ingredient is at `5 %`.
**Those two facts coexist because the model is calibrated**, and calibration absorbs
flux error into fitted parameters over the range where simulations exist.

## Inputs and output

Input: masses, spins, an eccentricity and an anomaly at a reference frequency, or for
scattering an impact parameter and energy. Output: modes through merger, or a scattering
angle. **The eccentricity input is definition-dependent**, and
`skills/knowledge/02_binary_dynamics/quasi_keplerian_eccentricities.md` is the file that says which
one, without which a quoted `e = 0.2` is not a specification.

## Assumptions and domain of validity

The `5 %` flux statement is a **test-mass** result on Kerr, at one orbit-averaged
frequency `x = 0.06`, and `FvdMB` present it as information for developing
comparable-mass models rather than as a comparable-mass result. The eccentric
unfaithfulness figures come from a calibrated model over the range its calibration
covers. Extrapolation in eccentricity is extrapolation, and the eccentric parameter
space is larger than the circular one by two dimensions once anomaly is counted.

## Conventions

`e` and `p` are the standard Darwin-style geodesic parameters for the test-mass work,
which is a fourth eccentricity definition beyond the three in layer 02 and does not
coincide with any of them. `x = <M Omega>^(2/3)` is orbit-averaged. `FvdMB` denotes
Faggioli, van de Meent, Buonanno et al.; `AGB` denotes Albanesi, Gamba, Bernuzzi et al.;
`NCG` denotes Nagar, Chiaramello, Gamba et al.

## Failure modes

1. **Carrying a quasi-circular accuracy figure into an eccentric analysis.** The
   circular sector is three orders of magnitude better tested.
2. **Quoting an eccentricity without its definition.** There are at least four in play
   across this file's sources, and they disagree.
3. **Reading the `5 %` flux error as the waveform error.** The model is calibrated, so
   the waveform is better than its ingredient over the calibrated range, and equal to
   it outside.
4. **Assuming a flux error is a one-off.** It enters the phase evolution and accumulates
   over the inspiral, so a fixed fractional flux error is a growing phase error.
5. **Extrapolating the scattering agreement toward capture.** `NCG` state it degrades
   as the immediate-capture threshold is approached, which is where the interesting
   dynamics is.
6. **Omitting `m = 0` modes.** They scale with radial acceleration, which eccentricity
   makes large; see [[equatorial-asymmetry-and-the-recoil]].
7. **Treating "generic orbits" as a solved problem because one model covers them.**
   Coverage is not accuracy, and `1395` simulations across black holes, neutron stars,
   eccentricity, precession and scattering is thin per corner of that space.

## Boundary of this source

`FvdMB` test the analytic radiation-reaction force in the test-mass limit and say
explicitly that the purpose is to inform comparable-mass development; they make no
comparable-mass claim. `AGB` present the unified model and its validation. **Neither
compares the eccentric flux accuracy against the circular waveform accuracy, which is
the comparison drawn here.** None of these papers treats eccentricity measurement or the
definition ambiguity, which is layer 02, nor the astrophysical formation channels that
would populate eccentric systems, which is
`skills/knowledge/08_black_hole_astrophysics/`.

## Source

Albanesi, S., Gamba, R., Bernuzzi, S., Fontbuté, J., Gonzalez, A. and Nagar, A. (2025).
"Effective-one-body modeling for generic compact binaries with arbitrary orbits."
arXiv:2503.14580v1. **Open access.**

Faggioli, G., van de Meent, M., Buonanno, A., Gamboa, A., Khalil, M. and Khanna, G.
(2025). "Testing eccentric corrections to the radiation-reaction force in the test-mass
limit of effective-one-body models." arXiv:2405.19006v2. **Open access.**

Nagar, A. *et al.* (2025). arXiv:2407.04762v2, for the eccentric and scattering
unfaithfulness figures. **Open access.** See `references/sources.md`.
