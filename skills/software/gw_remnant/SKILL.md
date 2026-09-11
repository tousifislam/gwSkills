---
name: gw_remnant
description: >
  Extracts remnant black hole properties directly from a gravitational waveform by
  integrating the radiated fluxes: remnant mass, dimensionless spin, recoil kick
  velocity, centre-of-mass trajectory, and peak luminosity, from any source of
  (t, h_lm) data. Load this before turning NR, surrogate or EOB mode data into remnant
  quantities, or when you need a flux-integral remnant rather than a fitting formula.
version: 0.1.0
maturity: provisional
kind: software-map
domain: [ringdown_and_remnants]
package: gw_remnant
mapped_against: "gw_remnant 0.4.0, repository state of 2026-08-19"
repository: https://github.com/tousifislam/gw_remnant
repository_access: public
pypi: https://pypi.org/project/gw-remnant/
documentation: https://tousifislam.github.io/gw_remnant/
related: [gwModels, gwGenealogy, gwsurrogate, sxs, pyseobnr]
---

# gw_remnant

Where `gwModels.remnants` evaluates a published fit at a point in parameter space,
`gw_remnant` computes remnant properties from the waveform itself: it forms `dh/dt` for
every mode, builds the energy, linear-momentum and angular-momentum fluxes, and
integrates them. The answer therefore inherits the accuracy and the systematics of the
waveform you feed it.

## Links

| | |
|---|---|
| Repository | https://github.com/tousifislam/gw_remnant |
| PyPI | https://pypi.org/project/gw-remnant/ |
| Install | `pip install gw_remnant` |
| Import | `import gw_remnant` |
| Documentation | https://tousifislam.github.io/gw_remnant/ |
| Key paper | [2301.07215](https://arxiv.org/abs/2301.07215) |

## What it is for

| Task | Where to go |
|---|---|
| Everything at once | `GWRemnantCalculator(time, h_dict, q).get_remnant_properties()` |
| Radiated energy, Bondi mass, remnant mass | `remnant_calculators.remnant_mass_calculator` |
| Linear momentum flux and kick | `remnant_calculators.kick_velocity_calculator` |
| Angular momentum flux and final spin | `remnant_calculators.remnant_spin_calculator` |
| Centre-of-mass displacement | `remnant_calculators.trajectory_calculator` |
| Peak GW luminosity | `remnant_calculators.peak_luminosity_calculator` |
| PN initial energy and angular momentum | `remnant_calculators.initial_energy_momenta` |
| Diagnostic plots | `gw_utils.gw_plotter.GWPlotter` |

## Minimal use

```python
from gw_remnant.gw_remnant_calculator import GWRemnantCalculator

calc = GWRemnantCalculator(time, h_dict, q=3.0, chi1=[0, 0, 0.5])
props = calc.get_remnant_properties()
calc.print_remnants()
```

## Conventions and traps

- `GWRemnantCalculator` inherits from every calculator class through a diamond MRO, so
  instantiating it runs the whole pipeline. That is convenient and it is also why a
  single bad mode can poison quantities you did not ask for.
- The remnant spin is `chi(t) = (L_initial + S1 + S2 - J_rad) / M(t)^2`, so it is only as
  good as the **PN initial angular momentum**, which is a separate model with its own
  validity range (circular to 5PN with an NR-calibrated pseudo-5PN term, aligned-spin to
  3PN, eccentric to 3PN). For a system outside that range the flux integral is fine and
  the initial condition is not.
- Mode content matters. Kick in particular converges slowly in `l`; a truncated mode set
  gives a converged-looking number that is wrong.
- Noisy input (BHPT or under-resolved NR) makes `dh/dt` far noisier than `h`. The
  optional spline filtering exists for this and changes the answer, so report whether it
  was on.
- `t = 0` is the peak of the `(2,2)` amplitude in the bundled waveform generators. Input
  from elsewhere is not automatically shifted.
- Waveform generation is dependency-injected: you load the surrogate module and pass it
  in. `gw_remnant` does not import `gwsurrogate` for you.

## Structure

`CODEMAP.md` in this directory maps the calculator classes, and gives the class
hierarchy explicitly, which is the fastest way to see what a given method has already
computed by the time it runs.

## Falling back to exploration

Mapped against **gw_remnant 0.4.0** (repository state of 2026-08-19).

```python
import gw_remnant
print(getattr(gw_remnant, "__version__", "?"), gw_remnant.__file__)
```

Go to [`../EXPLORATION.md`](../EXPLORATION.md) the moment a name here does not exist, a
signature disagrees, the installed version differs, or you are about to say this package
cannot do something. This map lists what was found; it never proves what is absent.
