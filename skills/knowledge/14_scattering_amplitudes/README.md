# Layer 14: Scattering amplitudes and the post-Minkowskian programme

Nine knowledge files, 57 checks, all passing. Anchored on thirteen open-access papers
supplied in five groups: an overview, the worldline effective-field-theory route from
scattering to binary dynamics, waveforms directly from amplitudes, cross-checks against
the classical multipolar formalism, and the soft, tail and memory structure. Two
supporting papers were added for coefficients the supplied set states without deriving.
Sources and their unused remainder are in [`references/sources.md`](references/sources.md).

**This layer is the scattering side of layer 02.**
`skills/knowledge/02_binary_dynamics/post_minkowskian_expansion.md` and
`amplitudes_to_classical_observables.md` say what a post-Minkowskian order is and that
it is computed from amplitudes. This layer says what has been computed, what organises
it, where the map to bound orbits breaks, and how the waveform from an amplitude was
reconciled with the waveform from the multipolar expansion. **It stops where spin,
tides and bound-orbit waveform models begin.**

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `scattering_observables_and_the_pm_programme.md` | SNOW, D20, PRY | Reading "5PM" as complete, or testing mass polynomiality on the total angle |
| `test_body_scattering_angle_and_the_pm_coefficients.md` | D20, KP | Using the geodesic 3PM coefficient as the two-body one |
| `boundary_to_bound_map.md` | KP, SNOW | Continuing the whole 4PM angle to bound orbits |
| `radiation_reaction_enters_through_angular_momentum_first.md` | DKLNP, D20 | Dropping the angular-momentum loss because energy loss is "leading" |
| `tails_make_the_conservative_dynamics_nonlocal_at_4pm.md` | DKLP4, DKLP5 | Treating the 4PM logarithm as a free coefficient |
| `in_in_formalism_and_the_conservative_dissipative_split.md` | PRY, DKLNP | Equating "conservative" with "even under time reversal" |
| `waveform_from_the_five_point_amplitude_and_the_cut.md` | GHR1, ACIK | Taking the classical part of the one-loop amplitude as the waveform |
| `soft_expansion_fixes_memory_and_tails_from_momenta_alone.md` | SEN, ADV, GGHP | Reading a `1/u^2` coefficient as physical without a time origin |
| `amplitude_and_mpm_waveforms_agree_once_frames_match.md` | GHR2, BDG1, BDG2 | Reading the 2023 disagreement as an error in either formalism |

## Numbers derived here, none of them quoted

**Two PM orders per self-force order.** The impulse at `G^n` is `m1 m2` times a symmetric
polynomial in the masses, and in `nu` that is a polynomial of degree `floor((n-1)/2)`,
derived for `n = 1` to `7`. **So 4PM is the last order first-order self-force can fix,
and 5PM is the first it cannot**, which is what the title of the 5PM paper says.

**The geodesic scattering angle, by quadrature, gives the PM coefficients.**
`c_1 = 2(2 gamma^2 - 1)/(gamma^2 - 1)` to `1e-10`, `c_2 = (3 pi/4)(5 gamma^2 - 1)/(gamma^2 - 1)`
to `1e-9`, and the test-body `c_3` to `1e-6`, at three energies. **The closed forms are
checked against the integral, not the other way round.**

**Einstein's `6 pi / j^2` from scattering alone.** `chi(j) + chi(-j)` kills the odd PM
orders and doubles the even ones; the 2PM angle gives `(3 pi / 2)(5 gamma^2 - 1)/(h j^2)`,
exact in velocity, and `6 pi / j^2` at `gamma -> 1`. No bound orbit was used.

**`37 pi / 15` and `16 / 5`.** Integrating the Einstein fluxes along the straight line
deflected at `O(G)`: `Delta E = (37 pi/15) G^3 mu^2 M^2 v / b^3` and
`Delta J = (16/5) G^2 mu^2 M v^2 / b`. **Angular momentum is lost one order in `G` before
energy**, because a straight line has a second derivative and no third, and this is why
radiation reaction enters the angle at 3PM through `J_rad` and not `E_rad`. The `16/5`
is the small-velocity limit of Damour's exact `I(v)`, and the `37/15` is printed by the
one-loop waveform paper in its own normalisation.

**The coefficient of the tail logarithm is `2 G M` times the flux.** From the
partie-finie definition, `s d/ds Pf_s = -2 f(0)`, so the scale dependence of the 4PM
Hamiltonian is `2 G M F_N`. **That is why the `O(G^5)` logarithm is exact in the mass
ratio when the rest is not**: it needs only the 4PM flux.

**A periodic orbit turns the tail into logarithms of its harmonics**, with no cross
terms; a scattering orbit has no harmonics. That is the whole reason the
boundary-to-bound map fails at 4PM and the whole reason a small-eccentricity expansion
repairs it.

**The Newtonian bremsstrahlung quadrupole is `K_0`, `K_1` of `u = omega b / v`**, derived
by transforming the deflected line and matched, ratio by ratio, to the printed Bessel
form to one part in a million. The `12` component carries the `1/omega` memory pole.

**The soft dictionary.** A step is `i/omega`; `1/u` is `-gamma_E - log omega` exactly;
`1/u^2` is `omega (1 - gamma_E - log omega)`; `log u / u^2` is `(1/2) omega log^2 omega`.
Derived from the integrals, not the review.

**`1491 / 400` three times.** The conservative `O(nu^2)` pieces of the 4PM angle in the
failed-tail paper sum to exactly zero, as the degree rule requires; the total sums to
`1491/400`. The same rational is the `v^3` coefficient of the radiated momentum along
the impact parameter at 4PM, and the one-loop waveform paper finds it as the "pure
tail" interference term. **One number, three papers, one origin: radiation.**

## Three arguments that are structural, and are checked as structures

**The cut is a frame change.** `W(p + Delta p / 2) - W(p) = (Delta p/2) dW/dp + O(G^2)`,
which is an `O(G^3)` term in `h`, the one-loop order, and it is what the KMOC
two-massive-particle cut supplies. The amplitude's natural frame and the multipolar
frame are the same frame.

**The infrared divergence is a time shift and the tail is not.** A phase linear in
`omega` translates the waveform and leaves its modulus alone; `omega log omega` has a
frequency-dependent group delay. And `G M omega ~ v^3`, so the rescattering cut is the
1.5PN tail.

**Odd squared is even.** The retarded propagator is time-symmetric plus odd; the square
of the odd part is even; so a term second order in the radiation-reaction force has the
parity of a conservative one. The Feynman and retarded propagators share their
principal-value part and differ in the parity of the on-shell part, which is why
"conservative" is a prescription and not a parity.

## What this layer does not cover

**No spin, no tides, no absorption**, in any file. **No explicit PM coefficient beyond
the test-body 3PM** is transcribed: the 4PM and 5PM results live in sixty to seventy
polynomials each and their ancillary files are the authority. **No bound-orbit waveform
model** uses any of this here; the effective-one-body side is in layer 03. **No
two-loop waveform exists yet**, and the 4PM multipolar waveform is recorded as the
benchmark waiting for one. **The strong-field plane-wave waveform** is recorded for its
statement that first order on a background contains every PM order, and for its two
cautions, and no further. [`references/sources.md`](references/sources.md) records what
each of the fifteen still holds.

```
python scripts/check_mass_polynomiality.py
python scripts/check_test_body_angle.py
python scripts/check_boundary_to_bound.py
python scripts/check_radiated_energy_and_angular_momentum.py
python scripts/check_nonlocal_tail.py
python scripts/check_in_in_split.py
python scripts/check_waveform_frame.py
python scripts/check_soft_expansion.py
python scripts/check_bremsstrahlung_multipoles.py
```
