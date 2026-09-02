# Layer 10: Numerical relativity

Nine knowledge files, 42 checks, all passing. Anchored on Sperhake (2015),
arXiv:1411.3997, with Centrella, Baker, Kelly & van Meter (2010), arXiv:1010.5260,
Winicour (2012), arXiv:0810.1903, Cook (2000), arXiv:gr-qc/0007085, and
Lehner & Pretorius (2014), arXiv:1405.4840, Baumgarte & Shapiro (2003),
arXiv:gr-qc/0211028, and Cardoso, Gualtieri, Herdeiro & Sperhake (2015),
arXiv:1409.0014. **All seven sources offered have now been used.**

**This layer exists because it is the reference frame for most of the others and was
missing.** Layers 02, 03 and 04 carry post-Newtonian, post-Minkowskian,
effective-one-body, perturbative and surrogate models, every one of which is
calibrated or validated against numerical relativity. Before this layer, numerical
relativity appeared only as passing mentions, and
`skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md` set targets
against it without stating its own error.

## Files

| File | Source | Exists to prevent |
|---|---|---|
| `the_3plus1_decomposition_and_hyperbolicity.md` | S 2, 3; Cook 2 | Reading ADM's failure as a numerical problem |
| `the_2005_breakthrough.md` | S; C | Attributing the breakthrough to computing power |
| `waveform_extraction_and_the_error_budget.md` | W 1; C IV; Cook | Quoting a convergence study as the error budget |
| `initial_data_and_junk_radiation.md` | Cook 2, 2.2, 3.2 | Treating junk radiation as a numerical artefact |
| `matter_and_the_astrophysical_reach.md` | LP 2, 5 | Expecting a neutron-star waveform to reach BBH accuracy by refining |
| `choosing_coordinates.md` | BS 2.1, 5 | Choosing `alpha = 1` because it is simplest |
| `numerical_relativity_beyond_waveforms.md` | Cardoso 2, 3, 5, 6 | Reading "numerical relativity" as "BBH waveforms" |
| `catalogue_error_budgets.md` | Boyle; Healy & Lousto; Ferguson | Quoting "numerical relativity error" as one number |
| `neutrino_transport_and_the_electron_fraction.md` | Foucart 2, 6, (2) | Quoting an ejecta electron fraction without the transport scheme |

## Why the equations would not run

The sharp answer, and it is not "it was hard":

```
weakly hyperbolic  <  strongly hyperbolic  <  symmetric hyperbolic
```

**Strong hyperbolicity is necessary for a well-posed initial boundary value problem,
and the ADM equations are only weakly hyperbolic.** The equations were never wrong;
they were written in a form that cannot be evolved, which is why the fix was a
reformulation rather than a better integrator.

Three further obstacles had to be solved at the same time, the singularities inside
the domain, the four undetermined gauge functions, and the artificial outer boundary.
**[verified]** as a conjunction: solving three of the four is worth nothing, which is
why progress looked slow and then sudden.

## Two independent routes, and why that matters

2005 produced generalized harmonic evolution with excision, and the moving-puncture
method with `1 + log` slicing. **They share no essential technique, and they agree.**
That is the same independence argument this repository makes for search pipelines and
for samplers, arriving at the level of the field's foundation.

## The error budget

| Source | Shrinks with resolution? | Shrinks with extraction radius? |
|---|---|---|
| truncation | **yes** | no |
| finite extraction radius | no | **yes** |
| outer boundary | no | **no** |
| junk radiation | no | no |

**Only one of the four is a convergence error** **[verified]**. A clean convergence
plot bounds a quarter of the budget, and refinement reaches a floor set by the other
three: with a fourth-order scheme the coarse regime returns an order of `4` and the
fine regime under `2` **[verified]**.

## Junk radiation is a theorem

`Cook` records Garat and Price: **no spatial slicing of Kerr is axisymmetric,
conformally flat, and smooth as `a -> 0`.** So conformally flat data for a spinning
black hole cannot be Kerr, and since Kerr is stationary, the data must carry a
dynamical component that is spurious by construction.

**It follows that junk vanishes at zero spin and grows with it**, Schwarzschild *is*
conformally flat in isotropic coordinates, **[verified]** exactly. That is a prediction
of the theorem, not an observation about codes.

## Matter changes the numerics, not only the physics

Vacuum evolution is **linearly degenerate**: smooth data stay smooth, so high-order
finite differencing and spectral methods apply. **Hydrodynamics shocks**, so
finite-volume shock-capturing schemes are required, and those are first order at a
discontinuity whatever their formal order. **[verified]**: the measured order of the
total collapses toward the shock order.

**So a binary-neutron-star waveform cannot be brought to binary-black-hole accuracy by
refining.** The methods differ because the equations do.

## The gauge problem, exactly

The simplest slicing, `alpha = 1`, fails in closed form. In vacuum the trace of the
extrinsic curvature obeys `dK/dt = A_ij A^ij + K^2/3`, whose right-hand side is
non-negative, so any perturbation grows without bound:

```
K( t )  =  3 K_0 / ( 3 - K_0 t )        singular at   t = 3 / K_0
```

**[verified]** in closed form and by integration, **and the blow-up time is
resolution independent**. No refinement postpones it; the gauge must change. Maximal
slicing does so by imposing `K = 0`, which turns the lapse into the solution of an
**elliptic** equation, accurate, expensive, and the reason the hyperbolic `1 + log`
driver of the 2005 methods matters.

## What the catalogues actually report

| | SXS | RIT | MAYA |
|---|---|---|---|
| method | **spectral** | finite differencing | finite differencing |
| convergence | exponential | ~4th order | **measured 2.12-2.94** |
| truncation mismatch | `~1e-4` | | |
| remnant mass, spin | 0.03%, 0.1% | 4th-order convergent | |
| radiative quantities | | **5%** | |
| measurement systematic | | | tapering, `~1e-3` |

**Two convergence classes, so "numerical relativity error" is not one quantity.**

**And the sharpest consequence is a trap.** SXS's truncation mismatch of `1e-4` sits
**17 times below** the default `pycbc.filter.match` time-grid floor of `1.7e-3`
**[verified]**. A mismatch computed against SXS at default settings is measuring the
time grid, not the waveform. Above `rho ~ 71` the catalogue becomes the error floor
rather than the model being tested **[verified]**.

## Checks

```
python scripts/check_numerical_relativity.py
python scripts/check_initial_data.py
python scripts/check_gauge_conditions.py
python scripts/check_catalogues.py
```


