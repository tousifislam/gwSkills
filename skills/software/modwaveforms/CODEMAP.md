# modwaveforms — Code Map

> **Provenance.** Mapped against modwaveforms at commit ff71786, dated 2025-10-07, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
modwaveforms/
├── __init__.py
├── geomoptics.py         # one_image_BBH, two_images_BBH, fold_caustic, cusp_caustic
├── fdsm.py               # the same family, frequency-domain stationary-phase forms
├── waveoptics.py         # pointlens, and the Laguerre machinery it needs
└── utils/
    ├── point_mass.py     # the point lens
    └── constants.py
examples/
setup.py
```

## Module guide

### `geomoptics.py` and `fdsm.py`
`one_image_BBH` and `two_images_BBH` apply the lensing observables, including the **Morse
phase**, to a base waveform. `fold_caustic` and `cusp_caustic` are **separate functions
rather than parameter choices**, because near a caustic the stationary-phase treatment
changes form and the two-image expression is outside its own derivation.

### `waveoptics.py`
`pointlens` and `laguerre`, `F_pointlens`. A different regime from `geomoptics`, not a
refinement of it.

### `utils/point_mass.py`
The lens itself.

## The Morse phase, and why the waveform choice decides everything

`skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md`
establishes that the Morse phase shifts every mode by the same `n pi/2`, so with a
`(2,2)`-only waveform it is **exactly degenerate with the coalescence phase**. It records
two further facts these functions implement: `n = 2` gives `-1` times the original, and
`n = 1` gives the **Hilbert transform**, verified numerically against
`scipy.signal.hilbert`. **A constant phase rotation is the wrong operation for the odd
case.**

## Dependencies

`numpy`, `scipy`, `bilby`, `lalsuite`. The base waveform comes from LALSuite through bilby,
so the higher-mode content of the result is whatever approximant is chosen.
