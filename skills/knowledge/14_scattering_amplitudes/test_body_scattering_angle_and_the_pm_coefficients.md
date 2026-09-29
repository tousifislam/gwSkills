---
id: test-body-scattering-angle-and-the-pm-coefficients
title: The first two PM orders are the geodesic, and the geodesic is a quadrature
layer: 14_scattering_amplitudes
version: 0.1.0
maturity: provisional
primary_source: arXiv:2010.01641
secondary_sources: ["arXiv:1910.03008", "arXiv:2204.05194"]
source_equations: ["5.3", "5.4", "5.6"]
requires:
  - scattering-observables-and-the-pm-programme
used_by:
  - boundary-to-bound-map
checks:
  - scripts/check_test_body_angle.py
---

## Purpose

Every PM coefficient is a function of `gamma` multiplying a power of `G M / b`. Its
test-body value follows by quadrature of the Schwarzschild geodesic equation, which
reproduces the closed forms of `c_1`, `c_2`, `c_3` to `1e-10`, `1e-9` and `1e-6`, so a
misprinted coefficient fails a fit instead of being copied.

## The geodesic angle

A test body of energy `gamma` per unit mass and impact parameter `b` in Schwarzschild
has, in `u = 1/r` with `G = M = 1` and `L = b sqrt(gamma^2 - 1)`,

```
( du / dphi )^2  =  [ gamma^2 - ( 1 - 2u ) ( 1 + L^2 u^2 ) ] / L^2
```

and the deflection is twice the integral from `u = 0` to the turning point, minus `pi`.
At low velocity this reduces to Rutherford, `2 G M / (b v^2)`.

Expanding the quadrature in `epsilon = G M / b` by a polynomial fit at three energies,
`gamma = 1.25`, `2` and `5`, gives the coefficients:

```
chi  =  c_1 epsilon + c_2 epsilon^2 + c_3 epsilon^3 + ...

c_1  =  2 ( 2 gamma^2 - 1 ) / ( gamma^2 - 1 )                              to 1e-10
c_2  =  ( 3 pi / 4 ) ( 5 gamma^2 - 1 ) / ( gamma^2 - 1 )                   to 1e-9
c_3  =  2 ( 64 gamma^6 - 120 gamma^4 + 60 gamma^2 - 5 ) / ( 3 ( gamma^2 - 1 )^3 )   to 1e-6
```

`c_1` is `D20` Eq. (5.4) in the `j` normalisation, `chi_1 = (2 gamma^2 - 1) / sqrt(gamma^2 - 1)`
with `chi / 2 = sum chi_n / j^n`; `c_2` is the 2PM coefficient whose `j`-form
`(3 pi / 8)(5 gamma^2 - 1) / h` appears in `KP` Eq. (5.19). The conversion is `D20` Eq. (5.6),
`G E / b = p_infinity / j`, which holds exactly.

Checked in `scripts/check_test_body_angle.py`: `check_newtonian_limit`, `check_one_pm`,
`check_two_pm`, `check_three_pm_test_body`, `check_b_to_j_conversion`.

## What is test-body exact and what is not

`skills/knowledge/14_scattering_amplitudes/scattering_observables_and_the_pm_programme.md`
derives that 1PM and 2PM carry no mass-ratio dependence beyond a single factor of `h`.
The two coefficients above, with `M` replaced by `E`, are therefore the complete two-body
1PM and 2PM angles. This is the content of `KP`'s "no-recoil" observation: "the map
between the scattering angle for a test-particle and the two-body dynamics to 2PM".

3PM is where the mass ratio first enters on its own. The `c_3` above is the geodesic
part only; `D20` Eq. (6.8) writes the full 3PM angle as the Schwarzschild piece minus
`2 nu p_infinity C(gamma) / h^2`, and `BCRSSZ` computed the `nu` term.

## Two facts about the coefficients

**2PM is a 1PN effect.** At fixed Newtonian deflection `theta = epsilon / v^2`,
`c_2 epsilon^2 / (c_1 epsilon) = (3 pi / 2) theta v^2 + O(v^4)`, so the 2PM correction to the angle is suppressed by `v^2` relative to the Newtonian one, and
this is the overlap `post_minkowskian_expansion.md` describes: 2PM at `v^0` sits at 1PN.

**High-energy limit.** The test-body coefficients stay finite:
`c_1 -> 4` and `c_3 -> 128/3` as `gamma -> infinity`. The `nu`-dependent 3PM term does
not: `D20`'s abstract records that the conservative 3PM result "involves a high-energy
logarithmic divergence", and that the radiation-reaction contribution of
`skills/knowledge/14_scattering_amplitudes/radiation_reaction_enters_through_angular_momentum_first.md`
carries the same divergence with the opposite sign, so a finite high-energy limit needs
both.

Checked in `scripts/check_test_body_angle.py`: `check_two_pm_is_a_1pn_effect`,
`check_high_energy_growth`.

## Assumptions and domain of validity

1. Schwarzschild, non-spinning, geodesic. The quadrature is exact for a test body
   and nothing else.
2. The fit is at `epsilon <= 0.0035`, well inside the convergence of the PM series;
   the fitted `c_3` is good to one part in a million, `c_4` and beyond are not tested.
3. `gamma > 1` throughout. Bound orbits are the subject of
   `skills/knowledge/14_scattering_amplitudes/boundary_to_bound_map.md`.
4. The closed forms are the conservative coefficients. Radiative corrections start
   at 3PM and are odd in `p_infinity`.
5. Units `G = M = 1` in the quadrature; restoring them is the replacement
   `epsilon = G M / b`, and for two bodies `G E / b`.

## Failure modes

1. **Using `c_3` above as the 3PM two-body coefficient.** It is the `nu -> 0` piece only.
2. **Comparing a coefficient in `G M / b` with one in `1 / j` without the factor of `h`.**
   They differ by `h^n`.
3. **Expecting the PM series to be an expansion in `v`.** `c_2 / c_1` is not small at
   high velocity; it is small at low velocity, and that is the 1PN statement.
4. **Reading the finite high-energy limit of the test-body angle as a property of the
   two-body angle.** The conservative 3PM two-body angle diverges logarithmically.
5. **Trusting a printed coefficient over the quadrature.** The quadrature is the
   reference.

## Boundary of this source

`D20` is a ten-page paper on the radiative 3PM angle; this file takes only its
statement of the conservative coefficients, Eqs. (5.3), (5.4), and the conversion
Eq. (5.6). The radiative content is used in
`radiation_reaction_enters_through_angular_momentum_first.md`. `KP` is used for
Eq. (5.19) and the no-recoil remark. The 3PM `nu` term, the 4PM coefficients with their
elliptic integrals, and everything at 5PM are in `DKLNP`, `DKLP4` and `DKLP5` and are
not transcribed in `14_scattering_amplitudes`.

## Source

`D20`: Damour, T. (2020). "Radiative contribution to classical gravitational scattering
at the third order in G." *Phys. Rev. D* **102**, 124008. arXiv:2010.01641v1. Open
access. Eqs. (5.3), (5.4), (5.6), (6.8).

`KP`: Kälin, G. and Porto, R. A. (2020). "From Boundary Data to Bound States." *JHEP*
**01**, 072. arXiv:1910.03008v4. Open access. Eq. (5.19), Sec. 7.

`BCRSSZ`: Bern, Z., Cheung, C., Roiban, R., Shen, C.-H., Solon, M. P. and Zeng, M. (2019).
*JHEP* **10**, 206. arXiv:1908.01493v2. Open access. For the 3PM `nu` term, cited
through `D20`.
