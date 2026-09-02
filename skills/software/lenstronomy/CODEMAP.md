# lenstronomy — Code Map

> **Provenance.** Mapped against lenstronomy at upstream commit a8726f6, dated 2026-08-30, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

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

### `LensModel/lens_model.py` — the interface
`LensModel(lens_model_list=[...])`, then `alpha` for deflection, `ray_shooting` for the lens
equation, `magnification`, `hessian`, `potential`. **This is the whole surface the
gravitational-wave packages consume.**

### `LensModel/Profiles/`
One module per mass profile. **The parameterisation is the thing to read**: `SIS`, `SIE`,
`NFW` and `EPL` each have several conventions in the literature and this library picks one,
so a `kwargs_lens` dictionary is only interpretable against the profile's own module.

### `LensModel/Solver/`
Numerical image finding. The number of images returned depends on the search settings, and
**a missed image is silent**, the same caution as
[`../lensinggw/SKILL.md`](../lensinggw/SKILL.md).

### The electromagnetic side
`LightModel/`, `ImSim/`, `Sampling/`, `Analysis/`. Substantial and not used by the
gravitational-wave packages. Named here so their absence from the rest of this map is
deliberate.

## The fork

`github.com/gipagano/lenstronomy` is Pagano's fork and is what the lensingGW work was
developed against. **[verified]** its last push was **June 2020** against upstream's
**August 2026**. This map is upstream. **Reproducing a lensingGW result exactly may require
the fork**, and the difference between them is six years of upstream development.

## What this library does not know about

**It is geometric optics throughout**, which for light is essentially always right and for
gravitational waves is not. And **it has no notion of the Morse phase as an observable**,
because an electromagnetic telescope measures intensity, in which it cancels. Both gaps are
the gravitational-wave packages' responsibility, not this one's.

## Dependencies

`numpy`, `scipy`, `astropy`, and optional samplers. Widely installed and stable.
