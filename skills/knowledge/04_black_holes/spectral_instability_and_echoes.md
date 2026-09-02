---
id: spectral-instability-and-echoes
title: The spectrum is unstable, the early signal is not
layer: 04_black_holes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2511.14841
source_equations: ["3.3.25", "3.3.26", "3.3.27", "3.3.28"]
requires:
  - black-hole-response-and-late-time-tails
  - light-ring-and-the-eikonal-correspondence
  - irreducible-mass-and-energy-extraction
used_by:
  - black-hole-spectroscopy
checks:
  - scripts/check_response.py
---

## Purpose

`black_hole_spectroscopy.md` treats quasinormal frequencies as a fingerprint to be
measured. This file records the strongest known objection to that programme, and
its resolution. **A tiny, distant deformation of the potential changes the
quasinormal spectrum completely.** If that were the end of the story, spectroscopy
would be hopeless. It is not, and understanding why is what separates a robust
ringdown claim from a fragile one.

## The instability

Deform the potential by an arbitrarily small bump far away, `CG` Eq. (3.3.25):

```
V_eps = V_2^- + eps V_bump
```

The bump is meant to mimic matter, a shell of gas, stars or dust, far from the hole.
Together with the light-ring peak it forms a **cavity**. **The quasinormal spectrum
of the deformed system bears no resemblance to the vacuum spectrum**: the
longest-lived modes are now cavity modes with `Re(omega) ~ 1/a` for a bump at
distance `a`, and damping *lower* than the vacuum fundamental. Since `a` can be
made large, the new fundamental frequency can be made arbitrarily far from the
Schwarzschild value by an arbitrarily small bump.

**This is a genuine instability of the spectrum, not a numerical artefact.**

## The resolution: the early signal is a local process

`CG`'s argument is the important part, and it is a causality argument.

When a source crosses the light ring it excites radiation there. That is **a local
relaxation**, and it **cannot yet have known that a bump exists at distance `a`.**
So the prompt signal rings at the **vacuum** Schwarzschild quasinormal frequency,
**even though that frequency plays no role whatever in the spectrum of the full
system.**

What happens next: the light-ring burst has high frequency, `Omega_LR ~ 1/M`, much
larger than the cavity scale `1/a`, so it **tunnels straight out**. The
low-frequency remnant is reflected by the bump, returns to the light ring, is
partly reflected again, and a fraction escapes each round trip. **Those are the
echoes.** Only at very late times do the true modes of the full system appear.

**So the spectrum is unstable and the observable early signal is stable.** They are
not in conflict, they are answers to different questions: the spectrum is a
statement about `t -> infinity`, the prompt ringdown about a local process at
`t ~ M`. `CG`'s analogy is a guitar struck in a concert hall: the string modes
describe the attack, the room modes the late reverberation, and asking which is
"the" spectrum is asking the wrong question.

## When are the two phases separable

Distinct phases require the light ring to have relaxed before the first echo
arrives. Taking three e-folding times, `3/lambda = 9 sqrt(3) M`, against an echo
delay `2a`, `CG` Eq. (3.3.26):

```
a  >~  (9 sqrt(3) / 2) M  =  7.79 M
```

**[verified]** from the Lyapunov exponent of
`light_ring_and_the_eikonal_correspondence.md`, not transcribed. **Below that
separation the prompt ringdown and the echoes overlap and cannot be told apart.**

## The cavity mode, and a dimensional slip

For a strongly reflecting cavity of size `a`, `CG` estimates the fundamental by
tracking how much a trapped wave loses per bounce. Low-frequency absorption at the
horizon takes `|A_out|^2 = |A_0|^2 (1 - 16 (M omega)^2)` per interaction, and after
`N = t/a` interactions, `CG` Eq. (3.3.27):

```
|A_out|^2 = |A_0|^2 ( 1 - 16 (M omega)^2 t / a )
```

Reading that as `A ~ A_0 e^(Im(omega) t)` with `omega ~ 1/a` gives

```
omega_QNM  ~  1/a  -  i 8 M^2 / a^3
```

**`CG` prints `- i 8M/a^3`, which is dimensionally impossible**: in geometric units
`M/a^3` has dimension `1/length^2`, not `1/length`. The correct power is `M^2`.
**[verified]** by carrying the algebra through and by dimensional analysis. See
`references/sources.md`. The physics is unaffected: **damping falls as `a^-3`, so a
larger cavity traps longer**, which is the instability restated.

**The `16 (M omega)^2` is the horizon area in disguise.** The low-frequency `l = 0`
greybody factor is `A_H omega^2 / pi`, and with `A_H = 16 pi M^2` from
`irreducible_mass_and_energy_extraction.md` that is exactly `16 (M omega)^2`
**[verified]**. **The leak rate out of the cavity is set by the horizon area**, which
is the one place the horizon enters this whole discussion.

## Near-horizon structure: the same argument, inverted

`CG` notes the analysis applies unchanged to a bump placed *close* to the hole,

```
r_bump = 2M (2 + eps)
```

which models a horizonless object whose surface sits just outside where the horizon
would be. **This is why echoes are a horizon test and the ringdown is not.** The
prompt ringdown comes from the light ring at `3M` and is identical for any object
with the same light ring; the echoes come from whatever sits at `2M`, and their
delay measures how close to the horizon the reflecting surface is. **Absence of
echoes constrains the surface; presence of a normal ringdown constrains nothing
about it.**

## Assumptions and domain of validity

1. **A single bump in a one-dimensional potential.** Real matter distributions are
   not delta functions or Gaussians, and `CG` calls this "a dirty and foggy
   shortcut".
2. **Odd-parity gravitational perturbations** for concreteness; `CG` states the
   conclusions are general.
3. **The cavity estimate assumes strong reflection** and `M/a << 1`, so that the
   low-frequency absorption formula applies.
4. **Linear perturbation theory** throughout, on a static background.
5. The matter is modelled as a change to the potential with **no back-reaction on
   the geometry**; the honest treatment is the strong-field problem in `CG` Sec. 4.8.

## Failure modes

1. **Concluding spectroscopy is impossible.** The observable prompt ringdown is
   stable; the spectrum is not the observable.
2. **Concluding the instability does not matter.** It governs the late-time signal
   and any analysis extending to late times.
3. **Quoting `omega ~ 1/a - i 8M/a^3`.** The damping is `8M^2/a^3`.
4. **Expecting resolvable echoes for a nearby bump.** They need `a >~ 7.8 M`.
5. **Claiming a ringdown detection excludes an exotic compact object.** It cannot:
   the prompt signal is a light-ring process. Echo searches are the relevant test.
6. **Treating a measured deviation from the Kerr spectrum as new physics** without
   bounding the environment. This is the same warning as in
   `skills/knowledge/05_environmental_effects/environmental_dephasing.md`, arriving from
   the ringdown rather than the inspiral.
7. **Assuming the cavity mode has a lower quality factor.** It has a *higher* one:
   longer lived, and lower frequency.

## Boundary of this source

`CG` gives a toy potential and an order-of-magnitude cavity estimate. It does not
derive the pseudospectrum or condition numbers that quantify spectral instability
in the modern literature, does not treat rotation, and does not compute echo
templates or their detectability. The back-reacting problem, matter and black hole
solved together in General Relativity, is deferred to its Sec. 4.8 and is not used
here.

## Source

Cardoso, V., Biswas, S. and Sarkar, S. (2025). "The Physics of Black Holes and
Their Environments: Consequences for Gravitational Wave Science."
arXiv:2511.14841. **Open access.** Secs. 3.3, 3.3.1, 3.3.2,
Eqs. (3.3.25)-(3.3.28).
