---
id: black-hole-spectroscopy
title: Black hole spectroscopy and the no-hair test
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: berti-cardoso-starinets-2009
source_equations: ["163", "164"]
requires: [kerr-qnm-spectrum, quasinormal-mode-definition]
used_by: []
checks: scripts/check_quasinormal_modes.py
---

## Purpose

State what it takes to test the no-hair theorem with a ringdown, and why the
loudest events are the worst ones to try it on.

## The logic

For a Kerr black hole every QNM frequency and damping time is fixed by **two
numbers**, the mass and the spin. So:

- **One mode gives you `(M, a)`.** Two measurements, two unknowns, no test.
- **A second mode is a consistency check.** Its frequency and damping time are
  predicted, and agreement is the no-hair test.

This is why the field is called spectroscopy: the pattern of the spectrum, not any
single line, carries the physics.

## Three thresholds, not one

`BCS` Sec. 9.7 distinguishes three signal-to-noise criteria, and they are ordered:

```
rho_crit  <  rho_GLRT  <  rho_both
```

| Threshold | What it buys |
|---|---|
| `rho_crit` | resolve **either** the frequency or the damping time of the second mode |
| `rho_GLRT` | decide that a **second mode is present** at all |
| `rho_both` | resolve **both** frequency and damping time |

`BCS` argues the **GLRT criterion is the important one**: given a detection, it is
what decides whether a no-hair test can be done. And whenever the second mode is
detectable by GLRT, `rho > rho_crit` automatically, so at least the frequencies are
resolvable.

**A signal-to-noise ratio of about 30 to 40 is typically enough** to run the GLRT
test on the `l = m = 3` mode, provided the mass ratio satisfies `q >~ 1.5`.
[`BCS` Sec. 9.7]

`BCS` concludes that not only LISA but also advanced ground-based detectors have
the potential to identify black holes as the vacuum Kerr solutions.

## The catch, and it is a big one

**The second mode is usually `l = m = 3`, and that mode vanishes for equal
masses.**

The `q >~ 1.5` condition in the sentence above is not a detail. It follows from the
mode structure established in
`skills/knowledge/02_binary_dynamics/spherical_harmonic_modes.md`: for a non-spinning
equal-mass binary all **odd-`m`** modes vanish, `(3,3)` among them, and the
amplitude grows with asymmetry. **[verified]** there: `(3,3)` is exactly zero at
`q = 1` and 21 percent of `(2,2)` at `q = 3`.

So the mode amplitude `A(q)` that sets `rho_GLRT` is small precisely where the
system is most symmetric. **An equal-mass merger is the loudest kind of event and
the worst kind for spectroscopy.** The two requirements, loud and asymmetric, pull
against each other, and that tension is the central practical fact about ringdown
tests of general relativity.

## What ringdown can and cannot distinguish

`BCS` states that ringdown can distinguish black holes from exotic alternatives
such as boson stars and gravastars, and that these tests are **independent from and
complementary to** multipolar mapping of the spacetime with extreme-mass-ratio
inspirals, via Ryan's theorem and its generalizations. Two different observables,
two different detectors, one hypothesis.

## Matching inspiral to ringdown

`BCS` Sec. 9.8 is candid about the state of the art at the time: efforts to stitch
post-Newtonian or effective-one-body inspirals onto a ringdown "have used rather
crude models for ringdown excitation". The original effective-one-body approach
"simply attached the plunge waveform to the fundamental `l = m = 2` QNM".

Two facts from that section that have aged well:

- **QNM fits are used to check angular momentum conservation** in numerical
  relativity, by comparing three independent estimates: radiated at infinity, from
  isolated-horizon calculations, and from inverting a QNM fit.
- **Including more overtones improves agreement with numerical waveforms.** That
  is an empirical statement about fit quality, and it must be read against
  [[quasinormal-mode-definition]]: QNMs are not a complete set, so a better fit
  with more overtones is not by itself evidence that those overtones are physically
  excited.

## Failure modes

1. **Claiming a no-hair test from a single mode.** One mode determines `(M, a)`
   and tests nothing.
2. **Attempting spectroscopy on a near-equal-mass merger.** The second mode is
   suppressed exactly there.
3. **Quoting one SNR threshold.** There are three, for three different questions.
4. **Reading an improved multi-overtone fit as a detection of overtones.** See
   [[quasinormal-mode-definition]].
5. **Assuming loudness alone enables the test.** Asymmetry is the other
   requirement and it is in tension with loudness.
6. **Treating ringdown and extreme-mass-ratio tests as the same test.** `BCS` calls
   them independent and complementary.
7. **Starting the ringdown fit at the merger peak** without justifying that linear
   perturbation theory applies there.

## Boundary of this source

`BCS` is from 2009 and predates every observed ringdown. All of its detectability
estimates, event rates and detector curves are superseded; only the **criteria and
their structure** are carried here. Modern overtone-versus-nonlinearity debates,
start-time analyses, and actual measurements are outside it entirely.

## Source

Berti, Cardoso & Starinets (2009), arXiv:0905.2975, Secs. 9.7 and 9.8, and the
resolvability criteria of Eqs. (163), (164). The mass-ratio dependence of the mode
amplitude is cross-referenced to
`skills/knowledge/02_binary_dynamics/spherical_harmonic_modes.md`.
