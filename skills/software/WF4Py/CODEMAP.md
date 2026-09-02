# WF4Py — Code Map

> **Provenance.** Mapped against WF4Py at commit `38c5436`, dated 2023-01-17, read
> 2026-09-02. Every path below is relative to the repository root. No path here is tied
> to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
WF4Py/
├── __init__.py                        # re-exports every model and WFutils as utils
├── waveforms.py                       # thin module importing the model classes
├── WFutils.py                         # constants, unit conversions, shared helpers
└── waveform_models/
    ├── WFclass_definition.py          # WaveFormModel ABC, and NewtInspiral
    ├── TaylorF2_RestrictedPN.py       # restricted post-Newtonian, frequency domain
    ├── IMRPhenomD.py                  # aligned spin, dominant mode
    ├── IMRPhenomD_NRTidalv2.py        # IMRPhenomD plus the NRTidalv2 tidal phase
    ├── IMRPhenomHM.py                 # higher modes
    ├── IMRPhenomNSBH.py               # neutron star black hole, with disruption
    └── IMRPhenomXAS.py                # the X family dominant mode
```

## Module guide

### `waveform_models/WFclass_definition.py` — the interface
`WaveFormModel` is an abstract base class. Every model implements:

| method | returns |
|---|---|
| `Phi(f, **kwargs)` | the gravitational-wave phase, **without** reference phase or `t_c` |
| `Ampl(f, **kwargs)` | the amplitude |
| `fcut(**kwargs)` | the cut-off frequency |
| `tau_star(f, **kwargs)` | time to coalescence |

The constructor stores `objType` (`BBH`, `BNS` or `NSBH`), `fcutPar`, and the four
capability flags `is_tidal`, `is_HigherModes`, `is_Precessing`, `is_eccentric`.
**`fcutPar` is in hertz for some models and adimensional `Mf` for others**, which the
class docstring states and which is the trap the `SKILL.md` records.

`NewtInspiral` lives in this file as the minimal concrete example and is the right
thing to read first.

### `WFutils.py` — constants and conversions
Shared physical constants and the mass, spin and unit conversions the models use.
Re-exported as `WF4Py.utils`. Read this before comparing any dimensionful quantity
against another package, since it is where the gigaparsec convention is fixed.

### The model files
One class per file, each subclassing `WaveFormModel`. `IMRPhenomD.py` and
`IMRPhenomXAS.py` are the two aligned-spin dominant-mode models and are the readable
Python form of the construction described in
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md`.
`IMRPhenomHM.py` is the largest at about nine hundred lines and adds the higher modes.
`IMRPhenomNSBH.py` carries the disruption physics that decides whether there is any
matter left outside the remnant, which is the subject of
`skills/knowledge/11_multimessenger/what_emits_light_and_what_does_not.md`.

## Dependencies

`numpy`, `scipy`, and `h5py` for the tabulated data. **No JAX, no LALSuite**, which is
the reason to reach for it: it is a readable reference implementation with a very small
dependency surface. `gwfast` is where the same models appear with automatic
differentiation.

## Relationship to gwfast

`gwfast/waveforms.py` carries classes of the same names, and the two are close
relatives. **They are not guaranteed identical.** `gwfast` adds `LAL_WF` and
`TEOBResumSPA_WF` wrappers that `WF4Py` does not have, and its models are written for
JAX tracing. Treat a convention established in one as a hypothesis about the other.

## Tutorial

`WF4Py_tutorial.ipynb` at the repository root is the fastest way to see the calling
convention, and `IMRPhenomXAS_Comparison.png` is the authors' own comparison against
LALSuite.
