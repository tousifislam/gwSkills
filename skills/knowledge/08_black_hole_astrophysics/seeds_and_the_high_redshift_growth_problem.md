---
id: seeds-and-the-high-redshift-growth-problem
title: Seeds, and why spin makes the highest-redshift quasars a timing problem
layer: 08_black_hole_astrophysics
version: 0.1.0
maturity: provisional
primary_source: arXiv:1807.11489
source_equations: ["5.51", "5.52", "5.53", "5.54"]
requires:
  - massive-black-hole-growth
  - kerr-qnm-spectrum
used_by: []
checks:
  - scripts/check_bh_astrophysics.py
---

## Purpose

`massive_black_hole_growth.md` establishes that Eddington-limited growth is
exponential with a mass-independent e-folding time set by the radiative efficiency
`epsilon`. This file asks what that permits in the **time actually available**, and
finds that the answer is decided by the black hole's spin. It supplies the seed
masses the growth calculation needs as initial conditions, and the reason the
highest-redshift quasars are the hardest fact in the subject to accommodate.

## The e-folding time is a function of spin alone

Integrating `COSM` Eq. (5.51) gives Eq. (5.52),

```
M(t) = M_0 exp[ f_Edd ((1-epsilon)/epsilon) (t - t_0) / t_Edd ]
```

so the e-folding time is `tau = (epsilon/(1-epsilon)) t_Edd / f_Edd`, with
`t_Edd = sigma_T c / (4 pi G m_p) = 0.450 Gyr` **[verified]**. At `f_Edd = 1` the
only free parameter is `epsilon`, and `epsilon` is fixed by the ISCO binding
energy, hence by the spin:

| `a` | `r_ISCO / M` | `epsilon` | `tau` |
|---|---|---|---|
| 0 | 6.000 | 0.0572 | 27 Myr |
| 0.93 | 2.104 | 0.1735 | 95 Myr |
| 0.998 | 1.237 | 0.3210 | 213 Myr |
| 1 (limit) | 1 | 0.4226 | 329 Myr |

**[verified]** from the Kerr ISCO, not transcribed. **A maximal accretor grows an
order of magnitude more slowly than a non-rotating one**, because it converts a
third of the rest mass it swallows into light instead of into mass.

### The extremal limit is a cusp

Approaching extremality, **[derived here, not in `COSM`]**

```
epsilon(a)  ->  1 - 1/sqrt(3) - (2^(2/3)/sqrt(3)) (1 - a)^(1/3)
```

**[verified]** to one percent over three decades in `1 - a`. The exponent is
`1/3`, so `depsilon/da` **diverges** at `a = 1`. This is the quantitative content
of `COSM`'s remark that `epsilon` "has a steep dependence on `a` for `a -> 1`", and
it is why `a = 0.998` and `a = 1` give visibly different efficiencies, 0.321 against
0.423, though the spins differ by 0.2 percent. **Near-extremal spin cannot be
treated as a small correction to extremal spin**, and quoting one for the other is
an error of a third in the growth rate.

**And this is a trap, not a parameter.** Prolonged prograde accretion spins a black
hole up within roughly one e-fold in mass. The very process that grows the hole
drives `epsilon` up and `tau` with it, so the growth rate degrades as the growth
proceeds. Spin cannot be assumed small for a hole that grew by accretion.

## The budget at z = 7.54

The record holder in `COSM` is ULAS J1342+0928, `M ~ 1e9 M_sun` at `z = 7.54`, when
the Universe was **0.693 Gyr** old **[verified]** in flat LCDM. Dividing:

| `a` | e-folds available in 0.693 Gyr | growth factor | **seed mass required for 1e9** |
|---|---|---|---|
| 0 | 25.4 | `1e11` | `0.009 M_sun` |
| 0.93 | 7.3 | `1.5e3` | `6.6e5 M_sun` |
| 0.998 | 3.3 | 27 | `3.9e7 M_sun` |

**[verified]**. Read the last column: it is the whole problem in one number. A
Schwarzschild accretor needs no seed worth the name. A spinning one needs a seed
larger than any proposed seeding mechanism produces.

## Seeding mechanisms

`COSM` Sec. 5.4.4 lists three, spanning four orders of magnitude in seed mass:

| Mechanism | Seed mass | Basis |
|---|---|---|
| Population III remnant | `1e2 - 1e3 M_sun` | metal-free gas cannot fragment, so the first stars are top-heavy |
| Runaway popIII mergers | `~1e3 M_sun` | collisional runaway in a dense metal-free cluster |
| Direct collapse | `1e4 - 1e5 M_sun` | `~1 M_sun/yr` inflow to a protogalactic centre at `z ~ 15`, via a marginally stable disk, a quasi-star, or direct collapse |

`COSM` records two problems with the popIII channel: fragmentation occurs even at
primordial metallicity, so the first stars may be less massive than assumed; and a
`~100 M_sun` remnant is too light to sink to the halo centre by dynamical friction,
so it wanders in the outskirts where there is no gas to accrete. **The seed's mass
controls not only where growth starts but whether it starts at all** - a connection
to `star_cluster_dynamics.md`, where the same segregation argument appears.

## The two requirements do not meet

The comparison is the point:

- **Direct collapse supplies at most `1e5 M_sun`.**
- **Spin at the magnetohydrodynamic equilibrium `a = 0.93` demands `6.6e5 M_sun`.**

They miss by a factor of about seven, which is `COSM`'s own verdict of
**"marginally insufficient"**, reproduced here **[verified]** from the ISCO and the
cosmology rather than taken on the paper's word. The gap is a factor, not an order
of magnitude, which is why the subject is unsettled rather than closed.

`COSM` offers four mitigations, and they are all attacks on the same quantity:

1. **These quasars are rare.** The peak of quasar activity is `z ~ 2`, when the
   Universe is 3.3 Gyr old **[verified]**, nearly five times the budget above.
   The `z > 7` objects need not be typical.
2. **The equilibrium spin may be lower.** `a = 0.998` is the Thorne value from a
   thin disk. Fully relativistic magnetohydrodynamic accretion from a thick disk
   settles near `a = 0.93`, and near Eddington the inner disk does puff up.
3. **Chaotic accretion.** Gas arriving in randomly oriented pockets alternately
   spins the hole up and down, holding `a` low and `tau` short.
4. **Super-critical accretion.** In slim disks the photon diffusion time exceeds
   the viscous time, photons are advected inward with the flow, and the escaping
   `epsilon` falls below the thin-disk value.

**Every one of them lowers `epsilon`.** Items 2 and 3 do it by lowering the spin,
item 4 by breaking the assumption that the radiated energy escapes at all, item 1
by buying time instead. There is no proposal here that raises the seed mass. **The
literature treats the efficiency, not the seed, as the quantity with room to move.**

## Why this matters for gravitational waves

LISA measures the masses of merging massive black holes at high redshift directly,
without the accretion modelling that every electromagnetic mass estimate requires.
The three seeding channels predict different mass functions at `z > 10`, separated
by the four orders of magnitude in the table above. **The mass distribution of the
earliest mergers is the observable that separates them**, which is why seeding is
in a gravitational-wave knowledge base at all.

## Assumptions and domain of validity

1. **Continuous accretion at `f_Edd = 1`.** Real growth is episodic; duty cycles
   below one lengthen `tau` proportionally and make the table optimistic.
2. **Growth by accretion only.** Mergers add mass too, though `COSM` Sec. 5.5 notes
   accretion dominates. Mergers also change the spin, in the direction of lowering
   it for random orientations.
3. **The efficiency is the thin-disk ISCO value.** Advection-dominated and slim
   disks violate this, which is mitigation 4 above.
4. **Flat LCDM with `Omega_m = 0.31`, `h = 0.677`** for the age at redshift. The
   0.693 Gyr figure moves by a few percent under Planck-versus-local `H_0`.
5. **Seed masses are model outputs**, not measurements. None of the three channels
   has been observed.

## Failure modes

1. **Quoting `epsilon = 0.42` for `a = 0.998`.** That is the extremal `a = 1`
   value, `1 - 1/sqrt(3)`; the correct value at `a = 0.998` is **0.321**. See
   `references/sources.md`. The error inflates `tau` from 213 to 329 Myr and
   understates the available e-folds by a third. It does not change the conclusion.
2. **Treating the spin as a free parameter.** Accretion sets it, within about one
   e-fold, and the value it sets is high.
3. **Assuming a bigger seed solves the problem.** Between direct collapse and the
   requirement at `a = 0.93` there is a factor of seven, and no channel covers it.
   The efficiency has to move.
4. **Applying the budget to typical quasars.** It is a budget for the record
   holders. At `z = 2` there is five times as much time.
5. **Reading "0.7 Gyr" as a lookback time.** It is the age of the Universe at that
   redshift, so the elapsed time since the seed formed is shorter still.
6. **Assuming a popIII remnant sits at the halo centre.** Dynamical friction on a
   `100 M_sun` body is too weak; this is a mass-segregation statement, and
   `star_cluster_dynamics.md` gives the timescale.

## Boundary of this source

`COSM` states the seeding mechanisms without deriving any of them, and refers the
reader elsewhere for all three. It does not treat the halo mass function, the
metallicity threshold for fragmentation, the Lyman-Werner background that direct
collapse requires, or the spin evolution equation whose fixed point `a = 0.93` is.
The spin evolution in particular is where the argument is decided and is cited, not
developed. Predicted seed mass functions at `z > 10`, the LISA observable, are
outside it entirely.

## Source

Celoria, M., Oliveri, R., Sesana, A. and Mapelli, M. (2018). "Lecture notes on
black hole binary astrophysics." arXiv:1807.11489. Secs. 5.4.3 to 5.4.5,
Eqs. (5.51)-(5.54).

Kerr ISCO efficiencies, the ages in flat LCDM, and every entry in the two tables
are computed in `scripts/check_bh_astrophysics.py`, not transcribed.
