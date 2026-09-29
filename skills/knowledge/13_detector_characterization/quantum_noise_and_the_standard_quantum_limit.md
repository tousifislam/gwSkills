---
id: quantum-noise-and-the-standard-quantum-limit
title: More laser power is not better, because the two quantum noises trade and their sum has a floor
layer: 13_detector_characterization
version: 0.1.0
maturity: provisional
primary_source: arXiv:1203.1706
secondary_sources: ["arXiv:0909.3661"]
source_equations: []
requires:
  - the-noise-budget-and-where-sensitivity-comes-from
used_by: []
checks:
  - scripts/check_quantum_noise.py
---

## Purpose

`the_noise_budget_and_where_sensitivity_comes_from.md` records that Advanced LIGO bought
high-frequency sensitivity with more laser power. Shot and radiation-pressure noise scale
oppositely with power, so their sum has a quantum-mechanical floor, the standard quantum
limit, `h_SQL = 1.83e-24 / sqrt(Hz)` for Advanced LIGO at `100 Hz`.

## Two noises, and they move in opposite directions

Light in an interferometer contributes two noises, both from the same vacuum fluctuation:

**Shot noise.** Photon counting statistics limit the phase measurement.

```
h_shot  ~  1 / sqrt(P)
```

**Radiation pressure noise.** Those same fluctuations push the mirrors.

```
h_rp  ~  sqrt(P)
```

Their quadrature sum has a minimum, and increasing power past it makes things worse:

| power | shot | radiation pressure | total |
|---|---|---|---|
| `x 0.25` | `2.00` | `0.50` | `2.06` |
| `x 1` | `1.00` | `1.00` | `1.41` |
| `x 4` | `0.50` | `2.00` | `2.06` |

Quartering and quadrupling the power raise the total by the same factor. The minimum,
where the two are equal, is the **standard quantum limit**.

## The standard quantum limit for Advanced LIGO

For a free mass of mass `m`, arm length `L`, at angular frequency `Omega`:

```
h_SQL  =  sqrt( 8 hbar / ( m Omega^2 L^2 ) )
```

For Advanced LIGO parameters, `m = 40 kg`, `L = 4 km`, `f = 100 Hz`:

```
h_SQL  =  1.83e-24  / sqrt(Hz)
```

against a design sensitivity near `4e-24 / sqrt(Hz)` at that frequency, so the SQL sits
a factor of about two below where Advanced LIGO was designed to operate.

`h_SQL` falls as `1/sqrt(m)` and as `1/L`, which is why test masses got heavier and why
arm length is the most valuable parameter in a detector design.

The SQL can be evaded. `QMT` treats the methods: the SQL follows from measuring one
quadrature with uncorrelated noise, and correlating the two quadratures evades it.
Squeezed-light injection, which `O3P` reports as an O3 upgrade, does this, so it changes
the limit rather than reducing one noise term.

Squeezing trades one quadrature against the other, so squeezing to reduce shot noise
increases radiation pressure noise. Frequency-dependent squeezing resolves this, which
is why the squeezing angle is an operational setting rather than a constant.

Checked in `scripts/check_quantum_noise.py`: `check_more_power_is_not_better`,
`check_the_standard_quantum_limit_for_advanced_ligo`,
`check_the_sql_scalings_explain_the_design_choices`.

## Optical layout shapes the response

`ITGW` is the companion: a textbook treatment of the optical techniques these detectors
are built from. Fabry-Perot arm cavities, power recycling and signal recycling change the
frequency response, and signal recycling in particular lets the detector's peak
sensitivity be tuned. A noise curve is therefore a design choice as much as a physical
limit, which matters when comparing detectors or projecting a future one.

## Assumptions and domain of validity

1. The `1/sqrt(P)` and `sqrt(P)` scalings are the free-mass, single-quadrature case.
   Real interferometers with signal recycling depart from them.
2. The SQL formula is for a free mass above the suspension resonance, which holds in
   the measurement band and not below it.
3. `40 kg` and `4 km` are Advanced LIGO's values, and the comparison to `4e-24` is a
   round design figure rather than a measured one.
4. Below roughly `50 Hz` seismic and thermal noise dominate, so the SQL is not the
   operative limit there.
5. `QMT` is a 2012 living review, so it predates the squeezing implementations it
   anticipates.
6. Nothing here derives the squeezing achieved in practice.

## Failure modes

1. **Assuming more laser power always helps.** Past the optimum it hurts, symmetrically.
2. **Treating the SQL as unbeatable.** It is a limit on one measurement strategy.
3. **Reading squeezing as free improvement.** It moves noise between quadratures.
4. **Quoting the SQL without the mass, arm length and frequency**; it depends on all three.
5. **Applying the SQL below the suspension resonance**, where the free-mass assumption
   fails.
6. **Comparing two detectors' noise curves without their signal-recycling configuration.**
7. **Assuming the quantum-noise contribution is fixed during a run.** The squeezing angle
   is tunable and is tuned.

## Boundary of this source

This file takes the two-noise structure, the standard quantum limit and its surmountability
from `QMT`, and the optical topology points from `ITGW`. Not used: the full linear quantum
measurement formalism, the two-photon formalism, the specific evasion schemes such as
variational readout and speed meters, and essentially all of `ITGW`'s treatment of
modelling technique.

## Source

`QMT`: Danilishin, S. L. and Khalili, F. Ya. (2012). "Quantum Measurement Theory in
Gravitational-Wave Detectors." *Living Reviews in Relativity* **15**, 5. arXiv:1203.1706v2.
Open access.

`ITGW`: Bond, C., Brown, D., Freise, A. and Strain, K. (2016). "Interferometer Techniques
for Gravitational-Wave Detection." *Living Reviews in Relativity* **19**, 3.
arXiv:0909.3661v3. Open access.
