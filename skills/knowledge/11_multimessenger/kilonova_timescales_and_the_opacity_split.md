---
id: kilonova-timescales-and-the-opacity-split
title: The blue and red components are one formula evaluated at two opacities sixty apart
layer: 11_multimessenger
version: 0.1.0
maturity: provisional
primary_source: Metzger (2020), Living Rev. Relativ. 23, 1, arXiv:1910.01617
source_equations: ["6", "7", "8"]
requires:
  - counterpart-searches-and-the-galaxy-count
used_by:
  - kilonova-surrogates-and-the-ejecta-tension
checks:
  - scripts/check_kilonova.py
---

## Purpose

`references/sources.md` records "Kilonova modelling" as the largest still-needed entry in
this layer: `counterpart_searches_and_the_galaxy_count.md` computes how deep a search must
go without being able to say how bright the target is, and `NA` state the luminosity
function is not observationally constrained. **This file supplies the part that is not a
luminosity function but a timescale**, which is what decides whether a search finds
anything at all.

## The peak timescale

Radiation escapes when the diffusion time falls to the expansion time. With ejecta mass
`M`, velocity `v` and opacity `kappa`, `Metzger` Eq. (7):

```
t_peak  =  sqrt( 3 M kappa / (4 pi beta v c) )
        ~  1.6 d  (M/1e-2 Msun)^(1/2)  (v/0.1c)^(-1/2)  (kappa/1 cm^2 g^-1)^(1/2)
```

with `beta ~ 3` set by the density profile. **[verified]**: evaluating the closed form at
those reference values with `beta = 3` gives `1.54 d`, against the quoted `1.6 d`, a `4 %`
agreement consistent with `beta` being approximate.

**Every dependence is a square root** **[verified]**, so the timescale is remarkably
insensitive to the ejecta properties: four times the mass is twice the duration, four
times the velocity is half.

## The split is the opacity, and only the opacity

`Metzger` gives `kappa ~ 0.5` to `30 cm^2 g^-1` across lanthanide-free to lanthanide-rich
matter. At fixed mass and velocity **[verified]**:

| | `kappa` | `t_peak` |
|---|---|---|
| **blue**, lanthanide-free | `0.5` | `0.77 d` |
| **red**, lanthanide-rich | `30` | `5.95 d` |

**A factor of `60` in opacity is a factor of `7.75` in timescale, its square root**
**[verified]**, and that turns "about a day" into "about a week". **The two-component
kilonova is not two mechanisms.** It is one formula evaluated at two opacities, and the
opacities differ because lanthanides have open `f` shells and therefore forests of lines
that blanket the optical.

**So the colour and the timescale are the same statement.** High opacity means late peak
*and* the spectral peak pushed to the infrared, because the ejecta stays optically thick
in the optical for longer. A search cadence and a filter choice are one decision.

## Why radioactivity is not optional

Matter leaves the merger at `R_0 <~ 1e6 cm` and above `1e9 K`, but expands to
`R_peak = v t_peak` before becoming transparent. Adiabatic expansion leaves a fraction
`R_0/R_peak` of the initial thermal energy **[verified]**:

| | `R_peak` | `R_0/R_peak` |
|---|---|---|
| blue | `4.0e14 cm` | `2.5e-9` |
| red | `3.1e15 cm` | `3.3e-10` |

**Nine orders of magnitude.** The merger's own heat cannot power the transient, so the
emission must be continuously reheated, and `Metzger` Eq. (8) gives Arnett's law:
`L_peak ~ Qdot(t_peak)`, the heating rate evaluated at the peak. **A kilonova is a
calorimeter for r-process decay**, and that is why detecting one is a nucleosynthesis
measurement rather than only a localization.

## What it costs to be late

`counterpart_searches_and_the_galaxy_count.md` records that GW170817's optical campaign
began about `10` hours after merger, because the sun had to set in Chile. Against the
timescales above **[verified]**:

| component | peak | `10 h` as a fraction of it |
|---|---|---|
| **blue** | `0.77 d` | **`54 %`** |
| red | `5.95 d` | `7 %` |

**Half the blue component's rise was already over.** The red component is forgiving and
the blue one is not, which is the quantitative form of the argument for telescopes spread
in longitude, and of why the earliest photometry is the scarcest and most valuable data
a kilonova campaign produces.

## Where the ejecta comes from

`Metzger` Table 2 lists four sources for neutron-star mergers, and their velocities span a
factor of thirty:

| Source | `M_ej` (`Msun`) | `v_ej` (`c`) | present in NSBH? |
|---|---|---|---|
| tidal tails | `1e-4` to `1e-2` | `0.15` to `0.35` | **yes** |
| polar shocked | `1e-4` to `1e-2` | `0.15` to `0.35` | no |
| magnetar wind | `1e-2` | `0.2` to `1` | no |
| disk outflows | `1e-3` to `0.1` | `0.03` to `0.1` | **yes** |

**The two components present in neutron-star black-hole mergers are the tidal tails and
the disk outflow**, both of which require disruption, which is the condition
`what_emits_light_and_what_does_not.md` derives. And the polar shocked component, which is
absent, is the one produced at the contact interface between two stars: a black hole has
no surface to shock against.

## Inputs and output

Input: an ejecta mass, velocity and opacity, and a heating rate. Output: a peak time and
luminosity. **The opacity is the input the models disagree about**, since it requires
atomic data for lanthanides that is still being computed, and it enters the timescale as a
square root and the colour directly.

## Assumptions and domain of validity

The one-zone diffusion argument assumes homologous expansion, a single velocity and a
single opacity; real ejecta are stratified in all three, which is why observed kilonovae
show both components at once rather than one or the other. `beta ~ 3` is profile
dependent. Arnett's law requires `Qdot` falling less steeply than `t^-2`, which `Metzger`
states holds in most relevant cases and would fail for a sharply truncated heating source.

## Conventions

`kappa` is a grey opacity in `cm^2 g^-1`, a strong simplification of a
wavelength-dependent quantity. `Y_e` is the electron fraction, which sets whether
lanthanides form; `Metzger` Table 2 gives it per component. Velocities in units of `c`.

## Failure modes

1. **Treating blue and red kilonovae as separate mechanisms.** One formula, two
   opacities, and the factor between the timescales is the square root of the factor
   between the opacities.
2. **Quoting a peak timescale without the opacity.** It is the input that varies by `60`
   and the others by a few.
3. **Expecting the ejecta's initial heat to matter.** Adiabatic expansion removes nine
   orders of magnitude before transparency.
4. **Scheduling a search on the red timescale.** The blue component peaks in under a day,
   and half of that was gone before GW170817 was first observed.
5. **Applying the four-component table to a neutron-star black-hole merger.** Only the
   tidal and disk components exist, and only if the star disrupts at all.
6. **Using a single grey opacity for a spectrum.** It gives the timescale and not the
   colour evolution, which needs wavelength-dependent transfer.
7. **Reading `L_peak = Qdot(t_peak)` as a derivation of the luminosity.** It moves the
   problem to the heating rate, which is the r-process yield question this file does not
   answer.

## Boundary of this source

`Metzger` is a `47000`-word review, and this file uses its Secs. 3 and 3.2 and Eqs. (6) to
(8) only. **Its treatment of r-process nucleosynthesis, the heating rate `Qdot(t)`, the
thermalization efficiency, the wavelength-dependent opacities, the central-engine
variants, and the observed properties of AT2017gfo are all outside this file**, and the
heating rate in particular is what stands between a timescale and a luminosity. The
r-process yield question that `Corsi` Sec. 2.1 makes the leading science case remains
open here.

## Source

Metzger, B. D. (2020). "Kilonovae." *Living Rev. Relativ.* **23**, 1. arXiv:1910.01617.
Secs. 3, 3.1, 3.2, Eqs. (6), (7), (8), Table 2. **Open access.**
See `references/sources.md`.
