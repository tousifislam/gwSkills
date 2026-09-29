---
id: orbital-precession-and-the-carrier-phase
title: Orbital precession, and where the physical phase comes from
layer: 02_binary_dynamics
version: 0.1.0
maturity: provisional
primary_source: blanchet-lrr
source_equations: ["593", "594", "595", "596", "597", "598", "599", "602", "603", "604"]
requires: [spin-orbit-and-spin-spin, spin-supplementary-conditions]
used_by: []
checks: scripts/check_precession.py
---

## Purpose

The post-Newtonian series phase of [[spin-orbit-and-spin-spin]] is the carrier
phase `phi`; the physical phase is `Phi = phi - alpha`, with `alpha` from the Euler
system [`B` Eq. (602)], and `Phi + alpha = phi + O(S^2)` [`B` Eq. (603)].

## The geometry

`B` sets up three frames [`B` Sec. 3.6.3, Fig. 9]:

| Frame | Basis | Fixed to |
|---|---|---|
| Source, inertial | `{x, y, z}` with `z = J/J` | the total angular momentum |
| Orbital plane | `{x_l, y_l, l}` | the instantaneous plane |
| Moving triad | `{n, lambda, l}` | the separation vector and the orbital normal |

The inertial frame is tied to the total angular momentum, not the orbital one,
with `y = z x N / |z x N|` orthogonal to the plane containing `z` and the line of
sight `N`. Three Euler angles connect them: `alpha` and `iota`, the spherical
coordinates of `l` in the inertial frame, and `Phi`, the position of `n` within the
orbital plane.

```
sin(iota) = |J x l| / J                                       [B Eq. (597)]
```

Total angular momentum is conserved when radiation reaction is neglected,
`dJ/dt = 0` [`B` Eq. (593)], and splits as

```
J = L + S/c                                                   [B Eq. (594)]
```

`L` is not purely orbital. `B`: "Although `L` is called the
'orbital' angular momentum, it actually includes both non-spin and spin
contributions." The split between `L` and `S` is fixed by the choice of spin
variables, here the conserved-norm spins of
[[spin-supplementary-conditions]].

## The precession system

With `Omega` the orbital frequency and `varpi` the precessional frequency, the
triad obeys [`B` Eqs. (595), (596)]:

```
dn/dt      = Omega lambda
dlambda/dt = -Omega n + varpi l
dl/dt      = -varpi lambda
```

or, with `Omega_vec = Omega l` and `varpi_vec = varpi n`, simply
`dn/dt = Omega_vec x n`, `dl/dt = varpi_vec x l`.

Translating to the Euler angles gives [`B` Eq. (602)]:

```
dalpha/dt = varpi sin(Phi) / sin(iota)
diota/dt  = varpi cos(Phi)
dPhi/dt   = Omega - varpi sin(Phi) / tan(iota)
```

## Why the carrier phase works

Add the first and third equations. The `varpi sin(Phi)` terms almost cancel:

```
d(Phi + alpha)/dt = Omega + varpi sin(Phi) [ 1/sin(iota) - 1/tan(iota) ]
                  = Omega + varpi sin(Phi) tan(iota/2)
```

using `(1 - cos i)/sin i = tan(i/2)`.

`B` argues that the components of `L` along `n` and `lambda` are `O(S)`, so from
Eq. (594) `sin(iota)` is itself `O(S)`. With `varpi = O(S)`, the residual is
`varpi x tan(iota/2) = O(S) x O(S)`:

```
Phi + alpha = phi + O(S^2)                                    [B Eq. (603)]
```

Setting `varpi ~ S` and `iota ~ S`, the residual expands to
`S^2 sin(Phi)/2`, leading power exactly two. The carrier phase is

```
phi = INT Omega dt = Omega (t - t_0) + phi_0                  [B Eq. (604)]
```

This integral requires `Omega` constant at linear order in spin: only the spin
components along `l` contribute to `Omega` at linear order, and those components
are themselves constant at linear order [`B`]. Without either fact, `phi` is no
longer `Omega (t - t_0)`.

Checked in `scripts/check_precession.py`: `check_half_angle_identity`,
`check_carrier_phase_residual`, `check_residual_is_second_order_in_spin`,
`check_sin_iota_is_first_order_in_spin`,
`check_carrier_phase_integrates_only_if_omega_is_constant`.

## What this means in practice

1. `alpha` is a computable quantity, obtained by integrating Eq. (602a).
2. The relation `Phi = phi - alpha` is `O(S^2)` accurate, a linear-in-spin
   result. For strongly precessing systems with large spins the residual is not
   negligible, and the split is no longer simply subtractive.
3. The precession cone opens as `O(S)`. Small spins mean small `iota`, which makes
   the correction second order.
4. The inertial frame is tied to `J`, not `L`. `J` stays fixed; `L` and the
   orbital plane precess around it. A calculation that fixes the orbital plane
   has no inertial frame. Checked in `scripts/check_precession.py`:
   `check_precession_preserves_the_triad`, `check_total_angular_momentum_is_conserved`,
   `check_inertial_frame_is_tied_to_j_not_l`.

## Assumptions and domain of validity

1. Radiation reaction neglected, so `J` is conserved. Over an inspiral it is
   not, and the precession must be evolved alongside the decay.
2. Quasi-circular orbits.
3. Linear order in spin throughout. Eq. (603) is `O(S^2)` accurate; the
   solution `B` constructs is "restricted to the linear SO level".
4. Conserved-norm spin variables. See [[spin-supplementary-conditions]].
5. `sin(iota) = O(S)` uses the expression for `L` at next-to-next-to-leading
   spin-orbit order, which `B` takes from Bohé et al.

## Failure modes

1. **Treating `alpha` as unphysical or ignorable.** It is the difference between the series output and the observable phase.
2. **Using `Phi = phi - alpha` at quadratic order in spin.** It carries an `O(S^2)` error by construction.
3. **Assuming `L` is purely orbital.** It contains spin contributions, and the `L`-versus-`S` split depends on the spin variables chosen.
4. **Building an inertial frame on the orbital angular momentum.** `L` precesses; `J` does not, absent radiation reaction.
5. **Integrating `phi = Omega (t - t_0)` when `Omega` is not constant.** That form holds only at linear order in spin, and not once radiation reaction enters.
6. **Assuming `iota` is an observable inclination.** It is the angle between `J` and `L`, not between the line of sight and the orbital plane; [[inclination-and-polarization-amplitudes]] uses `iota` differently (`check_iota_is_not_the_observer_inclination`).

## Boundary of this source

`B` Sec. 3.6.3 gives the closed-form solution for the triad at linear spin-orbit
order in the conservative dynamics. Precession with radiation reaction, the
precession-averaged and orbit-averaged formalisms used to build precessing
waveform models, and the transformation into the frame a detector actually sees
are all outside it. Layer 03.

## Source

Blanchet, *Living Reviews in Relativity*, arXiv:1310.1528, Sec. 3.6.3,
Eqs. (593)-(604) and Fig. 9. The solution is attributed there to Blanchet et al.
(2011) and Marsat et al. (2013), with the frame conventions following Arun et al.
(2009).
