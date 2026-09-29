---
id: cosmic-strings
title: A string network radiates across every band at once, which makes it the one source a single detector cannot confirm
domain: cosmology
version: 0.1.0
status: open
maturity: active-research
origin_type: white-paper
statement_strength: community-identified-opportunity
question: What distinguishes a cosmic string network from an astrophysical background, given that its defining signature is a spectrum flat across twelve decades of frequency?
requires: [stochastic-background-detection, early-universe-backgrounds, hellings-downs-correlation, gw-frequency-bands, burst-sources-and-the-energy-distance-wall]
possible_routes: [multi-band spectral consistency, individual cusp bursts, the shape of the low-frequency turnover, coincidence between pulsar timing and the millihertz band]
software: [pycbc, bilby]
sources: [arXiv:2204.05434]
checks: scripts/check_strings.py
---

## Question

The signature is a flat spectrum. How do you confirm a flat spectrum?

## Why it matters

Among the cosmological targets, cosmic strings are the one whose prediction is shared
across every gravitational-wave band, which makes them testable across instruments and
hard to test with any single one.

## The size of the gap

**The signature.** A network of cosmic strings reaches a scaling solution and radiates
from loops formed throughout cosmic history. Loops formed at different times radiate at
different frequencies today, and because the network's properties are scale-invariant,
the resulting energy density is nearly flat in frequency over the radiation era:
`Omega_gw ~ constant`.

**The astrophysical backgrounds it must be distinguished from.** A population of
inspiralling binaries gives `Omega_gw ~ f^(2/3)`, which follows from the `f^(-2/3)`
characteristic strain of [[merger-rate-densities]]:

| source | `Omega_gw` slope |
|---|---|
| Cosmic strings, radiation era | `0` |
| Inspiralling binaries | `+2/3` |
| Inflationary, standard | `0` to slightly negative |

Two of the three are flat. The binary foreground is distinguishable by slope, and the
primordial one is not.

**The reach.** A flat spectrum spans every band, so the same network predicts a signal in
pulsar timing at `1e-8` Hz, in LISA at `1e-3` Hz, and in ground-based detectors at `1e2`
Hz, ten orders of magnitude. A detection in one band therefore makes a parameter-free
prediction in the other two, which no other source considered here does.

For the same reason a single-band detection does not confirm the model. A flat spectrum
over one band's limited range is consistent with many sources. Confirmation is the
coincidence across bands, which requires the instruments to operate simultaneously and
their limits to be quoted in a common variable, and no collaboration is currently tasked
with doing that.

Checked in `scripts/check_strings.py`: `check_the_binary_background_slope`,
`check_the_span_across_bands`.

## What is missing

1. **Joint limits across the three bands in a common parameterisation.** Each community
   quotes its own bound on the string tension. A joint analysis is arithmetic and is not
   routinely published.
2. **The low-frequency turnover.** The flat spectrum breaks where loops formed near
   matter-radiation equality contribute, giving a feature whose position depends on the
   loop distribution. That feature is a second discriminator, in the pulsar timing band,
   where a background has now been observed.
3. **Individual bursts.** Cusps and kinks on loops emit beamed bursts rather than a
   background, and a burst detection would be unambiguous in a way no background is. See
   [[burst-sources-and-the-energy-distance-wall]] for what a burst search costs.

Item 3 would settle it: a background is a statement about a spectrum and a burst is an
event, and the observational standards for the two are not comparable.

## How you would know you succeeded

Consistent limits or detections in at least two bands, expressed as bounds on the same
string tension, with the loop distribution stated. A single-band bound is not a test of the
model, and the literature reports many of them.

## Epistemic status

Cosmic strings are named by the LISA cosmology white paper
[community-identified-opportunity], and the flat radiation-era spectrum is standard.
Derived here, not in the source: the comparison table of spectral slopes, the derivation
of `f^(2/3)` for the binary foreground from the `f^(-2/3)` strain, the ten-decade span,
and the argument that a single-band detection cannot confirm the model while a burst
would.

## Sources

Auclair, P. *et al.* (2023). arXiv:2204.05434. Open access.
