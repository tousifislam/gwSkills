# ripple — Code Map

> **Provenance.** Mapped against ripple at commit 41a64d4, dated 2024-04-29, read 2026-09-02. Every path below is relative to the
> repository root. No path here is tied to any one machine.
>
> **If the code in front of you disagrees with this map, the code wins.** Read the
> `Falling back to exploration` section of `SKILL.md` before relying on anything here.

## Directory structure

```
src/ripple/
├── __init__.py
├── constants.py
├── noise.py                        # noise curves
├── typing.py
└── waveforms/
    ├── TaylorF2.py
    ├── IMRPhenomD.py
    ├── IMRPhenomD_utils.py         # the fits and coefficients
    ├── IMRPhenomD_QNMdata.py       # ringdown frequency and damping fits
    ├── IMRPhenomPv2.py
    └── IMRPhenomPv2_utils.py
setup.py
```

## Module guide

### `waveforms/IMRPhenomD.py` and `_utils.py`
The model and its calibrated coefficients, in JAX. **Read it beside
`skills/knowledge/03_waveform_modelling/phenomenological_construction.md`**, which describes
the piecewise ansatz and the collocation points these files implement.

### `waveforms/IMRPhenomD_QNMdata.py`
The ringdown fits: final mass, final spin, quasinormal frequency and damping time, embedded
as coefficients. **A remnant convention question is answered here**, and cross-checks against
[`../qnm/SKILL.md`](../qnm/SKILL.md) and layer 04's `final_mass_and_spin.md`.

### `waveforms/IMRPhenomPv2.py`
The precessing model, built by twisting the aligned-spin one, so
`skills/knowledge/03_waveform_modelling/twisting_up_and_its_limits.md` applies unchanged.

### `waveforms/TaylorF2.py`
The post-Newtonian frequency-domain approximant, pairing with
`skills/knowledge/02_binary_dynamics/taylor_approximants.md`, which establishes why
identical post-Newtonian information gives different waveforms depending on how it is
assembled.

## Why this package exists

**Differentiability**, not speed. A LALSuite waveform cannot supply a gradient without
finite differences, and gradient-based samplers
([`../flowMC/SKILL.md`](../flowMC/SKILL.md)) and analytic Fisher matrices both need one.
The cost is coverage: three models, reimplemented one at a time.

## The precision trap

Enable `jax_enable_x64` before use. JAX defaults to `float32` and a phase accumulated over
thousands of cycles will not survive it. **Comparing against `lalsimulation` in single and
then double precision is the persuasive demonstration**, and it is a two-line experiment.

## Dependencies

`jax`, `numpy`. Deliberately small; `lalsuite` is needed only for the comparison, not for
the package.
