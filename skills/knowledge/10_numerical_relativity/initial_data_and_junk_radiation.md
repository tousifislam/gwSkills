---
id: initial-data-and-junk-radiation
title: Junk radiation is a theorem, not an artefact
layer: 10_numerical_relativity
version: 0.1.0
maturity: provisional
primary_source: arXiv:gr-qc/0007085
source_equations: ["14", "16", "17"]
requires:
  - the-3plus1-decomposition-and-hyperbolicity
used_by:
  - waveform-extraction-and-the-error-budget
checks:
  - scripts/check_initial_data.py
---

## Purpose

By the Garat-Price theorem, conformally flat data for a spinning black hole cannot be
Kerr, so they contain a dynamical component that radiates as junk. The junk vanishes
at `a = 0`, where isotropic Schwarzschild is conformally flat with `psi = 1 + M/(2r)`,
grows with spin, and does not converge away. This extends the junk-radiation entry of
`waveform_extraction_and_the_error_budget.md` and supplies the constraint solve that
`the_3plus1_decomposition_and_hyperbolicity.md` deferred.

## The constraints are elliptic

The four constraints are conditions on a single slice. They are elliptic, solved
globally over the whole slice rather than marched forward, which makes initial-data
construction a different computational problem from evolution, with different codes.

The data are not free. `Cook` states that a decomposition yields "a set of
elliptic equations to be solved and a unique set of freely specifiable parameters
which must be fixed somehow", warning that **"seemingly similar sets of assumptions
applied to different decompositions can lead to physically different initial
conditions."**

Counting: 12 initial quantities `(gamma_ij, K_ij)` minus 4 constraints leaves 8, of
which 4 are gauge, so the physical content is 4 free functions, two
gravitational-wave polarizations and their time derivatives.

Checked in `scripts/check_initial_data.py`: `check_free_data_counting`.

## The York-Lichnerowicz decomposition

The standard route, `Cook` Sec. 2.2. Split the 3-metric into a conformal factor times
a background metric, `Cook` Eqs. (16), (17):

```
gamma_ij  =  psi^4  gammatilde_ij ,        gammatilde_ij = gamma^(-1/3) gamma_ij
```

so `det(gammatilde) = 1` and `gammatilde_ij` carries five degrees of freedom, six
components minus one determinant condition. The Hamiltonian constraint then becomes an
elliptic equation for the single function `psi`, with `gammatilde_ij` freely specified.
The conformal background is a choice, most commonly flat.

Checked in `scripts/check_initial_data.py`: `check_conformal_metric_carries_five_degrees_of_freedom`,
`check_hamiltonian_constraint_becomes_elliptic_for_one_function`.

## The Garat-Price theorem

Conformal flatness is chosen for convenience: with maximal slicing it admits an
analytic solution of the momentum constraints, which makes Bowen-York data possible.

`Cook` records the result of Garat and Price:

> **there is no spatial slicing of the Kerr spacetime that is axisymmetric,
> conformally flat, and smoothly goes to the Schwarzschild solution as `a -> 0`.**

Conformally flat data for a single spinning black hole therefore cannot be Kerr. Since
Kerr is stationary, `Cook` concludes that such data must contain a non-vanishing
dynamical component. Evolved, it radiates and settles to Kerr, but it was never Kerr
initially.

This radiation is spurious by construction. `Cook` adds that it "is unlikely that
the spurious gravitational radiation content of the initial data has any desirable
physical properties."

## Consequences for junk radiation

Junk radiation is a property of the initial data, not a numerical error. It does not
shrink with resolution or with extraction radius, and a better code cannot remove it.

It must vanish at zero spin. Schwarzschild is conformally flat on a constant-`t`
slice: isotropic coordinates give `gamma_ij = psi^4 delta_ij` with `psi = 1 + M/(2r)`,
so the theorem's obstruction disappears at `a = 0`.

Junk radiation therefore grows with spin from nothing at `a = 0`, a prediction of the
theorem, and high-spin simulations carry more junk and need longer initial transients
discarded.

Checked in `scripts/check_initial_data.py`: `check_schwarzschild_is_conformally_flat_in_isotropic_coordinates`,
`check_junk_radiation_does_not_converge_away`.

## Consequences for using a numerical waveform

1. **Discard the beginning.** How much is a judgement call, and it depends on spin.
2. **The post-junk binary is not the binary you asked for.** Mass and spin settle to
   values slightly different from the initial-data parameters, so catalogue metadata
   must say which is quoted.
3. **Better initial data is a physics problem, not a numerics one.** Reducing junk
   means abandoning conformal flatness; quasiequilibrium and thin-sandwich
   constructions exist for this reason.

## Assumptions and domain of validity

1. **The theorem is about Kerr**, axisymmetry, and smooth limits. It does not say
   every conformally flat datum is bad, only that it cannot be a spinning stationary
   hole.
2. **`Cook` is a 2000 review.** Initial-data construction has moved on, and
   quasiequilibrium methods that reduce junk are now standard.
3. **Different decompositions with the same-looking assumptions give different
   physics**, `Cook`'s own warning, which applies to any comparison across
   catalogues.
4. **The counting of free data assumes vacuum.** Matter adds its own constraints and
   its own freely specifiable content.
5. **Junk from conformal flatness is one source.** Non-quasicircular initial momenta
   and finite initial separation contribute their own transients.

## Failure modes

1. **Treating junk radiation as a numerical artefact.** It is a property of the data.
2. **Expecting it to converge away.** It does not shrink with resolution.
3. **Using conformally flat spinning data and calling it Kerr.** The theorem forbids
   it.
4. **Assuming junk is spin-independent.** It vanishes at `a = 0` and grows with spin.
5. **Comparing initial-data parameters with post-junk measured parameters.** They
   differ.
6. **Assuming two catalogues' initial data are equivalent because both say
   "conformally flat".** `Cook` warns that similar assumptions in different
   decompositions give different physics.
7. **Solving the constraints with an evolution code.** They are elliptic.

## Boundary of this source

`Cook` is a Living Review on initial data; Sec. 2 and the conformal flatness
discussion are used. Not used: the thin-sandwich and quasiequilibrium formalisms, the
Bowen-York solution in detail, puncture data construction, neutron-star binary initial
data, or the numerical methods for the elliptic solves. The Garat and Price theorem is
cited through `Cook` and not read in the original.

## Source

Cook, G. B. (2000). "Initial Data for Numerical Relativity." *Living Rev. Rel.* **3**,
5. arXiv:gr-qc/0007085. Open access. Secs. 2, 2.2, 3.2.

The theorem is Garat, A. and Price, R. H. (2000), *Phys. Rev. D* **61**, 124011,
quoted here as `Cook` states it.
