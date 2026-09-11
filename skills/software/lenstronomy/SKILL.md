---
name: lenstronomy
description: >
  The general-purpose gravitational lens modelling library, supplying the lens profiles,
  the lens equation solver and the coordinate conventions that the gravitational-wave
  lensing packages are built on. Load this when a lens model parameterisation, a
  convention, or an image-plane solver question comes up. Covers the fact that it is an
  electromagnetic-astronomy library, and the fork the lensingGW work was developed against.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [lensing]
package: lenstronomy
mapped_against: "lenstronomy at commit a8726f6, 2026-08-30, read 2026-09-02"
repository: https://github.com/lenstronomy/lenstronomy
repository_access: public
pypi: https://pypi.org/project/lenstronomy/
documentation: https://lenstronomy.readthedocs.io
related: [lensinggw, glworia, modwaveforms, gw_lensing]
knowledge:
  - knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md
  - knowledge/01_fundamentals/geometric_optics_regime.md
  - knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md
  - knowledge/06_propagation_and_cosmology/short_wave_expansion.md
---

# lenstronomy

`lenstronomy` is the general-purpose **gravitational lens modelling** library of
electromagnetic astronomy: lens mass profiles, light profiles, the lens equation solver,
image-plane and source-plane machinery, and the fitting infrastructure around them.

**It is in this tree because the gravitational-wave lensing packages depend on its
conventions rather than defining their own.**
[`../lensinggw/SKILL.md`](../lensinggw/SKILL.md) takes its `lens_model_list` and
`kwargs_lens` directly from here, so a question about what a profile's parameters mean is a
`lenstronomy` question.

## Links

| | |
|---|---|
| Repository | https://github.com/lenstronomy/lenstronomy |
| PyPI | https://pypi.org/project/lenstronomy/ |
| Documentation | https://lenstronomy.readthedocs.io |

**A fork matters here.** `github.com/gipagano/lenstronomy` is Pagano's fork, and it is the
one the lensingGW work was developed against. **[verified]** 2026-09-02: its last push was
**June 2020** while upstream was pushed in **August 2026**, so the fork is six years behind.
This map describes **upstream**. If reproducing a lensingGW result exactly, check which of
the two it was run against.

## Entry point

```python
from lenstronomy.LensModel.lens_model import LensModel

lens = LensModel(lens_model_list=["SIS", "SHEAR"])
alpha_x, alpha_y = lens.alpha(x, y, kwargs_lens)
beta_x, beta_y = lens.ray_shooting(x, y, kwargs_lens)
```

`LensModel` is the object the gravitational-wave packages consume. The rest of the library,
light profiles, imaging simulation, fitting, is for electromagnetic work.

## Conventions and traps

**This is an electromagnetic-astronomy library and its assumptions are electromagnetic.**
It works in **geometric optics** throughout, because for light that is essentially always
right. `skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md`
establishes that for gravitational waves it is not: the wavelength can approach the lens
scale, and then the whole image picture dissolves. **Nothing in `lenstronomy` will warn you
about that**, and [`../glworia/SKILL.md`](../glworia/SKILL.md) is the regime it does not
cover.

**And it has no notion of the Morse phase as an observable.** An electromagnetic telescope
measures intensity, in which the Morse phase cancels. The library computes the image
parities and time delays it needs; **turning those into the `n pi/2` phase applied to a
waveform is the gravitational-wave package's job**, not this one's.

**Angles are in arcseconds and the conventions are astronomical.** Coordinate orientation,
position angle definitions and the sign of the shear all follow astronomical practice.
**Mixing these with a gravitational-wave code's radians or its sky convention is the usual
source of a mirrored or rotated configuration**, which produces a valid-looking wrong
answer.

**The lens equation solver is numerical and its settings matter.** Image finding is a root
search over a grid, so the number of images returned depends on the search parameters. Same
caution as `lensinggw`: **a missed image is silent.**

**The parameterisation of a profile is not unique.** `SIS`, `SIE`, `NFW`, `EPL` and the rest
each have several conventions in the literature, and this library picks one.
`kwargs_lens` is where that choice lives, and it is the thing to read before comparing to a
paper.

## Module guide

See [`CODEMAP.md`](CODEMAP.md). The short version: `LensModel/` is what the
gravitational-wave packages use, with `Profiles/` holding one module per mass profile and
`Solver/` the lens equation; `LightModel/`, `ImSim/` and `Sampling/` are the
electromagnetic-imaging side.

## Falling back to exploration

**If the code in front of you disagrees with this map, the code wins.** This map describes
upstream commit `a8726f6`. Follow the protocol in [`../EXPLORATION.md`](../EXPLORATION.md):
read `lenstronomy/LensModel/lens_model.py` for the interface, then
`LensModel/Profiles/<your profile>.py` for what its `kwargs` mean, which is the question
that actually arises.

A good probe: for a singular isothermal sphere, confirm the Einstein radius you pass in is
the one you get back from the deflection at that radius. **Profile conventions are the
commonest silent error**, and a one-line round trip catches most of them.
