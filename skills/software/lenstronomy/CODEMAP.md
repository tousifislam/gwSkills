# lenstronomy: code map

**Provenance.** Mapped against lenstronomy at upstream commit a8726f6, dated 2026-08-30,
read 2026-09-02; paths are relative to the repository root. Where the installed code
disagrees with this map, the code wins; see the `Falling back to exploration` section of
`SKILL.md`.

## Directory structure

```
lenstronomy/
├── LensModel/            # WHAT THE GW PACKAGES USE
│   ├── lens_model.py     # LensModel: deflection, ray shooting, magnification
│   ├── Profiles/         # one module per mass profile: SIS, SIE, NFW, EPL, SHEAR, ...
│   ├── Solver/           # the lens equation solver
│   └── LensParam/        # parameter handling
├── LightModel/           # source and lens light: electromagnetic side
├── ImSim/                # image simulation
├── Sampling/             # fitting infrastructure
├── Analysis/, Plots/, Util/, Cosmo/
```

## Module guide

### `LensModel/lens_model.py`: the interface
`LensModel(lens_model_list=[...])`, then `alpha` for deflection, `ray_shooting` for the lens
equation, `magnification`, `hessian`, `potential`. This is the whole surface the
gravitational-wave packages consume.

### `LensModel/Profiles/`
One module per mass profile. Read the parameterisation: `SIS`, `SIE`, `NFW` and `EPL` each
have several conventions in the literature and this library picks one,
so a `kwargs_lens` dictionary is only interpretable against the profile's own module.

### `LensModel/Solver/`
Numerical image finding. The number of images returned depends on the search settings, and
a missed image raises no warning, the same caution as
[`../lensinggw/SKILL.md`](../lensinggw/SKILL.md).

### The electromagnetic side
`LightModel/`, `ImSim/`, `Sampling/`, `Analysis/`. Substantial and not used by the
gravitational-wave packages, so not mapped further.

## The fork

`github.com/gipagano/lenstronomy` is Pagano's fork and is what the lensingGW work was
developed against. Checked 2026-09-02: its last push was June 2020 against upstream's
August 2026. This map is upstream. Reproducing a lensingGW result exactly may require the
fork, which lacks six years of upstream development.

## Gaps for gravitational waves

It is geometric optics throughout, which for light is essentially always right and for
gravitational waves is not. It has no notion of the Morse phase as an observable, because an
electromagnetic telescope measures intensity, in which it cancels. The gravitational-wave
packages must cover both gaps.

## Dependencies

`numpy`, `scipy`, `astropy`, and optional samplers. Widely installed and stable.
