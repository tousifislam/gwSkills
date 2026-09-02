# lensingGW — Code Map

> **Provenance.** Mapped against lensingGW at commit 1e81393, dated 2021-05-19, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
lensinggw/
├── __init__.py
├── solver/
│   ├── images.py        # microimages: the adaptive image search
│   └── solver.py        # the lens equation machinery
├── constants/constants.py
├── utils/utils.py       # conversions, and the observables from image positions
└── examples/
    ├── binary_point_mass.py
    └── binary_point_mass_only_macromodel.py
setup.py
```

## Module guide

### `solver/images.py` — the part that matters
`microimages` refines a grid over the lens plane until the images are resolved, and returns
their positions together with the `pixel_width` it settled on. **That return value is a
warning**: the answer depends on the resolution, and an image the grid never resolved is not
reported as missing.

### `solver/solver.py`
The lens equation and its derivatives, delegating profile evaluation to `lenstronomy`. See
[`../lenstronomy/SKILL.md`](../lenstronomy/SKILL.md) for what a profile's `kwargs` mean,
since the conventions are that library's.

### `utils/utils.py`
Turns image positions into the observables: time delays, magnifications and **Morse phases**.
The Morse index is the output that distinguishes gravitational-wave lensing from the
electromagnetic case, and
`skills/knowledge/06_propagation_and_cosmology/wave_lensing_and_the_morse_phase.md` derives
why it is measurable only with higher modes present.

### `examples/`
Two worked binary point-mass cases, with and without a macromodel. **The practical entry
point** to a solver-driven package.

## Dependencies

`numpy`, `scipy`, `lenstronomy`, `astropy`, and `lalsuite` for the waveform side.

## Where it sits

The lensing group in this tree, by the question each answers:

| | |
|---|---|
| [`gw_lensing`](../gw_lensing/SKILL.md) | how often does lensing happen |
| **`lensinggw`** | **which images, with what delays and Morse phases** |
| [`glworia`](../glworia/SKILL.md) | what if geometric optics fails |
| [`modwaveforms`](../modwaveforms/SKILL.md) | what does the template look like |
| [`lenstronomy`](../lenstronomy/SKILL.md) | what is the lens model |
