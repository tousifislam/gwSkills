---
id: stationary-phase-and-the-time-domain-families
title: For a heavy binary the stationary phase approximation has broken down before the signal enters the band
layer: 03_waveform_modelling
version: 0.1.0
maturity: provisional
primary_source: Estellés et al. (2020), arXiv:2004.08302; Estellés et al. (2021), arXiv:2105.05872
source_equations: []
requires:
  - phenomenological-construction
used_by:
  - twisting-up-and-its-limits
checks:
  - scripts/check_phenom.py
---

## Purpose

There are two Phenom families, `X` in the frequency domain and `T` in the time domain,
built by overlapping groups and calibrated to overlapping data. **The usual explanation
for why both exist is that the time domain "does not use the stationary phase
approximation", stated as an advantage without a number attached.** This file attaches
one.

## The parameter that controls the approximation

The stationary phase approximation evaluates the Fourier integral of a chirp at its
saddle point, where the carrier phase is stationary against `2 pi f t`. The correction is
controlled by how far the frequency sweeps within one cycle:

```
eps  =  fdot / f^2
```

For a Newtonian chirp of chirp mass `Mc`,

```
eps  =  (96/5) pi^(8/3) ( G Mc f / c^3 )^(5/3)
```

**[verified]**. `eps` small means many cycles per e-folding of frequency, so the phase is
locally quadratic and the saddle-point expansion converges. `eps` approaching unity means
the frequency changes appreciably within a single cycle, and there is no stationary phase
to expand about.

## Where it fails, in hertz

Frequency at which `eps` reaches `0.1`, **[verified]**:

| `Mc` | `eps = 0.1` at |
|---|---|
| `1.2 M_sun` (binary neutron star) | `1156 Hz` |
| `10 M_sun` | `139 Hz` |
| `30 M_sun` | `46 Hz` |
| `60 M_sun` | `23 Hz` |
| `100 M_sun` | `14 Hz` |

**For a binary neutron star the approximation is excellent everywhere the detector is
sensitive.** For a heavy binary black hole it has broken down before the signal enters
the band. At `Mc = 60 M_sun` and `100 Hz` the system has `0.5` cycles left to
coalescence **[verified]**: there is no chirp there to apply a saddle-point expansion to.

**This is why frequency-domain Phenom models do not use the stationary phase
approximation through merger.** They use it in the inspiral, where `eps` is small, and
switch to a fitted ansatz exactly where it stops working, which is what the piecewise
construction of [[phenomenological-construction]] is for. The approximation is not a
model-wide assumption; it is a region-specific one, and the region boundary is where the
above table says it should be.

## What the time domain buys, and what it costs

`EBH` list three things the time domain permits: no stationary phase approximation, a
simple approximation for the precessing Euler angles during ringdown, and Euler angles
obtained by numerically evolving the spin dynamics.

**The second and third are the substantive ones, and both are about precession.** A
precessing signal carries **two timescales**, the orbital and the precessional, and the
stationary phase approximation maps one monotonic frequency to one time. Amplitude
modulation at the precession frequency is not monotonic in the orbital frequency, so the
Fourier integral has structure a single saddle point does not capture.
[[twisting-up-and-its-limits]] is where that construction lives, and the time-domain
family exists largely to sidestep this specific difficulty.

**The cost is the transform.** A time-domain model must be windowed and Fourier
transformed before it can be used in a frequency-domain likelihood, which introduces
tapering choices and their artefacts, and costs the transform. A frequency-domain model
returns `htilde(f)` directly.

## The two families are not one model in two representations

`IMRPhenomT` and `IMRPhenomX` are **separately constructed and separately calibrated**.
`IMRPhenomTHM` is calibrated to numerical relativity up to mass ratio `18` and to
Teukolsky solutions above; `IMRPhenomXHM` to hybrids reaching mass ratio `1000`. Their
mode content differs: `IMRPhenomTHM` models `(2,2)`, `(2,1)`, `(3,3)`, `(4,4)`, `(5,5)`
and **discusses `(3,2)` mode mixing without providing the mode**, which is
**[verified]** against `lalsimulation` 6.2.0: `SimInspiralChooseTDModes` with
`IMRPhenomTHM` returns ten modes and `(3,2)` is not among them, while `IMRPhenomXHM`
provides it through `SimIMRPhenomXHMGenerateFDOneMode`.

**So the two families do not have the same mode set**, and an analysis that switches
between them for a systematics check is also changing the physics content. See
[[ringdown-mode-mixing]] for why `(3,2)` is the one that is hard.

## Inputs and output

Input: binary parameters and a starting frequency. Output: modes, in whichever domain.
**`eps` is computable in advance from the chirp mass and the band**, so whether the
stationary phase approximation is safe for a given system is a question with a number
rather than a judgement.

## Assumptions and domain of validity

`eps` as written is Newtonian and is a scaling, not an error bound: it says where the
expansion parameter stops being small, not what the resulting waveform error is. The
`0.1` threshold is a convention. Spin and higher post-Newtonian corrections change the
coefficient and not the `f^(5/3)` scaling.

## Conventions

`Mc` is the source-frame chirp mass; redshifted masses shift the table by `(1+z)`.
`eps = fdot/f^2` is the standard adiabaticity parameter. `EBH` denotes Estellés,
Ramos-Buades, Husa et al.

## Failure modes

1. **Treating the stationary phase approximation as safe because the model is used for
   binary neutron stars.** It is safe there. It is not safe at high mass, and the
   heaviest events in the catalogue are exactly where it is worst.
2. **Reading "no stationary phase approximation" as a general accuracy claim.**
   Frequency-domain models do not use it through merger either; the difference is
   concentrated in the precessing sector.
3. **Assuming the two families share a mode set.** They do not. `(3,2)` is in `XHM` and
   not in `THM` **[verified]**.
4. **Using a time-domain model in a frequency-domain likelihood without checking the
   window.** The transform is not free of artefacts, which is the cost side of the trade.
5. **Applying the table to redshifted systems without redshifting the mass.** The
   detector-frame chirp mass is what enters.
6. **Assuming a small `eps` implies an accurate waveform.** It implies the saddle-point
   expansion converges, which is one error source among several.
7. **Switching families as a systematics test and attributing the difference to the
   domain.** The calibration sets, mode content and precession treatments all differ too.

## Boundary of this source

`EBH` present the time-domain models and list the advantages of the domain. **They do not
quantify where the stationary phase approximation fails, and no source used here gives
the frequency table above**; it is derived from the adiabaticity parameter. The mode-set
discrepancy was established by running `lalsimulation`, not by reading either paper.
Neither paper treats the windowing artefacts on the cost side.

## Source

Estellés, H., Ramos-Buades, A., Husa, S., García-Quirós, C., Colleoni, M., Haegel, L.
and Jaume, R. (2020). "IMRPhenomTP: A phenomenological time domain model."
arXiv:2004.08302v2. **Open access.**

Estellés, H., Husa, S., Colleoni, M., Keitel, D., Mateu-Lucena, M., García-Quirós, C.,
Ramos-Buades, A. and Borchers, A. (2020). arXiv:2012.11923v1, `IMRPhenomTHM`.
**Open access.**

Estellés, H., Colleoni, M., García-Quirós, C., Husa, S., Keitel, D., Mateu-Lucena, M.,
Planas, M. de L. and Ramos-Buades, A. (2021). "New twists in compact binary waveform
modelling: a fast time domain model for precession." arXiv:2105.05872v2.
**Open access.** Mode sets verified against `lalsimulation` 6.2.0.
See `references/sources.md`.
