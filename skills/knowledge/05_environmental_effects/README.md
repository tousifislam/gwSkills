# Layer 05: Environmental effects

Four knowledge files, 22 checks, all passing. Anchored on Cardoso, Biswas & Sarkar
(2025), arXiv:2511.14841, Part IV. Open access.

Layers 02, 03 and 04 assume vacuum. Layer 02 derives the inspiral from radiation
reaction alone, layer 03's waveform models are vacuum models, and layer 04's
ringdown is a vacuum ringdown. `CG` Part IV is explicit that this assumption has to
be quantified rather than asserted: a small effect accumulated over millions of
cycles is not a small effect.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `dynamical_friction_and_accretion.md` | CG 4.3, 4.4, (4.4.20)-(4.4.30) | Assuming slower motion always means more drag |
| `environmental_dephasing.md` | CG 4.5-4.7, (4.5.31)-(4.7.48) | Reading a negative PN order as a small effect |
| `tidally_perturbed_black_holes.md` | CG 4.8.1, (4.8.49)-(4.8.58) | Treating the tidal parameter as free |
| `exact_black_holes_in_matter.md` | CG 4.8.2, (4.8.59)-(4.8.71) | Reading a ringdown frequency as the remnant mass |

## Environmental PN order

Environmental effects enter the gravitational-wave phase at `-3 - gamma` PN order,
where `gamma` is the power of orbital separation in the environmental contribution
to `rdot`. For the three cases `CG` works out:

| Effect | `gamma` | PN order |
|---|---|---|
| Collisionless accretion | `3/2` | -4.5 |
| Isotropic collisionless friction | `5/2` | -5.5 |
| Depleted accretion disk | `9/2` | -7.5 |

All three orders are negative, so these effects are largest at wide separation and
vanish toward merger, the opposite of every vacuum PN correction. A `-4.5PN` term
grows by a factor of `1e9` between a late ground-based inspiral and an early LISA one.

Ground-based detectors are therefore nearly blind to environments and correspondingly
immune to being biased by them; LISA is sensitive to them and correspondingly
exposed. The difference follows from the exponent, not from noise curves.

Checked in `scripts/check_environments.py`: `check_accretion_and_friction_exponents`,
`check_pn_order_mapping`, `check_negative_orders_grow_toward_low_frequency`.

## Two joins to other layers

The Newtonian drag calculation is cut off by the light ring. `CG` takes
`R_min ~ 3 sqrt(3) m_p` for the Coulomb logarithm, and that is the photon capture
impact parameter derived in
`skills/knowledge/04_black_holes/light_ring_and_the_eikonal_correspondence.md`,
obtained by maximizing `r^2/f(r)`.

The Bondi-Hoyle rate reduces to layer 08's Bondi rate at zero velocity. The two
layers reached the same formula from opposite directions:
`skills/knowledge/08_black_hole_astrophysics/bondi_accretion_and_nuclear_length_scales.md`
from steady inflow onto a body at rest, this layer as the slow limit of a body
ploughing through a medium.

Checked in `scripts/check_environments.py`: `check_cutoff_is_the_light_ring`,
`check_bondi_hoyle_reduces_to_bondi`.

## The strong-field end, and the degeneracy it exposes

`CG` Sec. 4.8 replaces hand-placed matter with an exact stationary solution: an
Einstein cluster, an anisotropic fluid with zero radial pressure, around a black
hole. The lapse factorizes, `CG` Eq. (4.8.67),

```
f = ( 1 - 2 M_BH / r ) e^(2U)
```

and agrees with the closed-form solution. The entire leading effect of a halo is a
redshift, and frequency and damping rate carry the same one. So a matter-dressed
black hole rings like a heavier vacuum one: the environment is degenerate with the
quantity a ringdown measures best.

The degeneracy breaks in the ratio. In vacuum Schwarzschild `lambda = Omega_LR`
exactly, so

```
Omega_LR / lambda = 1 + 3 M M_BH / a_0^2
```

Derived here, not in `CG`. The redshift cancels identically and the first surviving
term is second order. The ringdown quality factor is therefore an environmental
observable that the frequency alone can never be.

Checked in `scripts/check_strong_field_environments.py`:
`check_exponent_is_twice_the_newtonian_potential`,
`check_redshift_is_the_whole_leading_effect`,
`check_quality_factor_breaks_the_degeneracy`.

## What this layer does not claim

`CG` calls its own treatment "a primitive way to consider environmental effects":
matter is placed by hand on a vacuum background, with no back-reaction, constant or
power-law densities, Newtonian drag, and linear motion.
`dynamical_friction_and_accretion.md` and `environmental_dephasing.md` record that
boundary. The dephasing result is first order in the environmental term, and the
regime where it matters most is the regime where that expansion is weakest.

## Checks

```
python scripts/check_environments.py
python scripts/check_strong_field_environments.py
```
