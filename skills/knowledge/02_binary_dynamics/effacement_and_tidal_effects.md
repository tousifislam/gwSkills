---
id: effacement-and-tidal-effects
title: The effacement principle, and why it is weaker than it sounds
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["17-31"]
requires: [pn-order-counting, circular-binary-flux]
used_by: []
checks: scripts/check_pn_structure.py
---

## Purpose

Justify treating neutron stars and black holes as structureless point masses, then
show quantitatively how much of that justification survives contact with real
numbers.

## The principle

**The internal structure of non-spinning compact bodies first affects the dynamics
and the radiation at 5PN order.** [`B` Sec. 1.1.3, after Damour] Below that, the
binary depends only on the masses, and possibly the spins. This is the effacement
principle, and it is what licenses the entire point-particle programme.

`B` verifies it by a Newtonian calculation with induced quadrupoles. For a body
with tidally induced quadrupole `q_a^ij = lambda_a E_a^ij` [`B` Eq. (24)],

```
lambda_a = (2/3) k_a r_a^5 / G                                [B Sec. 1.1.3]

Lambda_a = c^10 lambda_a / (G^5 m_a^5) = (2/3) k_a / K_a^5    [B Eq. (26)]

K_a = G m_a / (r_a c^2)                                       compactness
```

`k_a` is the dimensionless second **Love number**, of order unity or a tenth for
neutron stars. `Lambda_a` is the dimensionless tidal deformability.

For circular orbits the tidal terms appear in the energy and flux as

```
E = -(1/2) m nu c^2 x [ 1 - 9 nu ( X1^3 Lambda_1 + X2^3 Lambda_2 ) x^5 ]
                                                              [B Eq. (31a)]

F = (32 c^5 / 5G) x^5 nu^2
    [ 1 + 6 ( (X1 + 2nu) X1^3 Lambda_1 + (X2 + 2nu) X2^3 Lambda_2 ) x^5 ]
                                                              [B Eq. (31b)]
```

with `X_a = m_a/m` and `nu = X1 X2`. **The tidal correction is proportional to
`x^5`, hence 5PN.** [`B` Sec. 1.1.3]

## Why the principle is weaker than it sounds

`B` immediately adds the caveat, and it is the part worth carrying:

> But the numerical value of the coefficient involving the `Lambda_a`'s is to be
> taken into account.

For neutron stars, `K_a ~ 0.15` and `k_a ~ 0.1`, giving **`Lambda_a ~ 1000`**.
**[verified]**: `(2/3)(0.1)/(0.15^5) = 878`. And at merger `x ~ 0.15`, so
`x^5 ~ 7.6e-5`. **[verified]**, matching the `8e-5` `B` quotes.

Multiplying out for an equal-mass binary with `Lambda = 1000`: **[verified]**

| Quantity | Tidal correction at merger |
|---|---|
| Energy, `B` Eq. (31a) | **4.3 percent** |
| Flux, `B` Eq. (31b) | **11.4 percent** |

**A formally 5PN effect is an 11 percent correction to the flux at merger.** The
`x^5` suppression of `7.6e-5` is beaten by a coefficient of order `1500`. That is
why tidal deformability is measurable at all, and it is why GW170817 constrained
the neutron-star equation of state.

**"Effaced" means "enters at high PN order", not "negligible".** The two are only
the same when the coefficient is of order unity, and here it is not.

## Assumptions and domain of validity

1. **Non-spinning.** Spin-induced quadrupoles enter much earlier, at 2PN; see
   [[spin-supplementary-conditions]].
2. **Adiabatic tides**, with the quadrupole following the instantaneous tidal
   field through a constant `lambda_a`. Dynamical tides and resonances are outside
   this treatment.
3. `B`'s derivation here is **Newtonian**, with the factors of `c` cancelling. It
   establishes the order of entry, not the relativistic coefficient.
4. **Black holes have `k = 0`** in general relativity, so the effect is specific to
   material bodies. A binary black hole is effaced in the strong sense.
5. Linear response, `q = lambda E`. Valid while the deformation is small.

## Failure modes

1. **Reading "effaced at 5PN" as "negligible".** It is an 11 percent flux
   correction at neutron-star merger.
2. **Applying effacement to spinning bodies.** Spin structure enters at 2PN, not
   5PN.
3. **Applying it to black holes and material bodies interchangeably.** Black holes
   have vanishing Love number; the tidal terms are simply absent.
4. **Confusing `lambda_a`, `Lambda_a` and `k_a`.** `lambda` is dimensionful,
   `Lambda` is the dimensionless deformability of `B` Eq. (26), and `k` is the
   Love number. `Lambda = (2/3) k / K^5`, so a factor-of-2 error in compactness is
   a factor of 32 in `Lambda`.
5. **Using the mass-weighted combination `Lambda-tilde` where the per-body
   `Lambda_a` is meant.** `B` Eqs. (31) use the per-body quantities.
6. **Assuming the compactness enters the equations of motion earlier than 5PN.**
   `B` Sec. 1.2.1 records that it does not, verified explicitly to 2.5PN by direct
   calculation with extended bodies.

## Boundary of this source

`B` establishes the order of entry with a Newtonian argument and points to the
GW170817 constraints. The relativistic tidal coefficients, dynamical tides,
f-mode resonances, and the equation-of-state inference are outside this file.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Sec. 1.1.3,
Eqs. (17)-(31), and Sec. 1.2.1 for the equations of motion.
