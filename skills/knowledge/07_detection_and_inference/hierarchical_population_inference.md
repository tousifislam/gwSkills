---
id: hierarchical-population-inference
title: The denominator is the whole problem
layer: 07_detection_and_inference
version: 0.1.0
maturity: provisional
primary_source: Ezquiaga and van de Meent (2026), NBI lecture notes
source_equations: ["7.2.68", "7.2.69", "7.2.70", "7.2.71"]
requires:
  - bayesian-parameter-estimation-and-the-fisher-matrix
  - cosmological-propagation-and-standard-sirens
used_by: []
checks:
  - scripts/check_inference.py
---

## Purpose

`skills/knowledge/08_black_hole_astrophysics/formation_channels.md` distinguishes channels
by the mass and spin distributions they predict. Those distributions are inferred with
the hierarchical likelihood of `EvdM` Eq. (7.2.71), whose selection denominator
`Int dtheta p_pop(theta|lambda) p_det(theta)` must not be dropped.

## The structure

Given `N_obs` events with per-event posteriors `p(theta|d_i)` from
`bayesian_parameter_estimation_and_the_fisher_matrix.md`, infer the
**hyper-parameters** `lambda` of a population model `p_pop(theta|lambda)`. The
inference is hierarchical: the per-event inference happens first, and its output is
the input here.

Naively, `EvdM` Eq. (7.2.68) is a product of `p_pop(theta_i|lambda)` over events.
That assumes every event is detected and every parameter measured exactly. Both
assumptions fail, and the fixes are different in kind.

## Selection effects: the denominator

Detectors are not equally sensitive to all sources. Since `rho ~ h` and
`h ~ M_z^(5/3)/d_L`, heavy and nearby binaries are easier to see. Defining
`p_det(theta)` in `[0,1]`, `EvdM` Eq. (7.2.69) becomes

```
p({d_i}|lambda)  =  Prod_i  p_pop(theta_i|lambda) / Int dtheta p_pop(theta|lambda) p_det(theta)
```

The numerator's `p_det(theta_i)` cancels because a detected event has
`p_det = 1` by construction. The denominator is the only place the selection
function appears.

Omitting the denominator biases every result. By simulation: drawing from a
power-law mass distribution, applying a detection probability that rises with mass,
and fitting without the denominator recovers a significantly flatter slope than the
truth, while including it recovers the truth. The detected population is not the
astrophysical population.

`EvdM` notes the practical route: **injections.** Simulated signals added to real
noise and passed through the real search measure `p_det(theta)` empirically, which is
why injection campaigns are run alongside every catalogue.

Checked in `scripts/check_inference.py`: `check_ignoring_selection_biases_the_population`.

## Measurement uncertainty: marginalize, do not point-estimate

Each event's parameters are uncertain, so the population likelihood for one event is
an integral over its posterior, `EvdM` Eq. (7.2.70):

```
p(d_i|lambda) = Int dtheta  p(theta|d_i) p_pop(theta|lambda)
```

Putting both together, `EvdM` Eq. (7.2.71):

```
p({d_i}|lambda) = Prod_i [ Int dtheta p(theta|d_i) p_pop(theta|lambda) ]
                        / [ Int dtheta p_pop(theta|lambda) p_det(theta) ]
```

Using each event's best-fit point instead of its posterior underestimates the
population's width, because the scatter of point estimates already contains
measurement scatter that then gets attributed to the population. By
simulation, point estimates recover a broader distribution than the truth, and the
inflation grows as measurement error grows.

The two corrections push in opposite directions on different quantities. Selection biases the *location* of
the inferred distribution toward what is easy to detect; ignoring measurement error
inflates its *width*. Neither substitutes for the other.

Checked in `scripts/check_inference.py`: `check_point_estimates_inflate_the_inferred_width`, `check_the_two_biases_act_on_different_quantities`.

## Assumptions and domain of validity

1. **Events are independent.** Safe for gravitational waves, as `EvdM` says.
2. **`p_det` depends on parameters only**, through the waveform and a fixed noise
   curve. Time-varying detector sensitivity requires care.
3. **The population model is correct in form.** A wrong parametrization gives a
   confident wrong answer; this is the dominant systematic in practice.
4. **Per-event posteriors were computed with a known prior**, which must be divided
   out before reweighting to the population prior. `EvdM` does not mention this and
   it is a standard trap.
5. **The denominator integral must be evaluated accurately**, usually by Monte Carlo
   over injections, and its variance can dominate the inference.
6. **A rate is not inferred here.** `EvdM` writes the shape likelihood; the absolute
   merger rate needs an inhomogeneous Poisson treatment.

## Failure modes

1. **Omitting the selection denominator.** The inferred distribution is then the detected one, not the astrophysical one.
2. **Using point estimates instead of posteriors.** Inflates the inferred width.
3. **Forgetting to divide out the per-event sampling prior.** The posteriors were computed under some prior, and reusing them under another double-counts it.
4. **Trusting the denominator's Monte Carlo without an effective-sample-size check.** A poorly converged integral biases everything.
5. **Interpreting a mass function measured at high redshift without the redshifted mass caveat** from `skills/knowledge/06_propagation_and_cosmology/cosmological_propagation_and_standard_sirens.md`. Distant sources appear heavier; that is redshift, not astrophysics.
6. **Reporting a population feature whose significance rests on a handful of events near threshold**, where `p_det` is smallest and its uncertainty largest.
7. **Assuming a flexible model removes the need for the denominator.** It does not; selection acts on the data regardless of the model.

## Boundary of this source

`EvdM` writes the hierarchical likelihood with selection effects and stops, referring
to Mandel, Farr & Gair (2018) for the formalism. It does not treat rate inference,
the Poisson formulation, non-parametric population models, Monte Carlo convergence
criteria for the selection integral, or the sampling-prior division. No worked
example is given.

## Source

Ezquiaga, J. M. and van de Meent, M. (2026). "Black Holes and Gravitational Waves."
Lecture notes, Niels Bohr Institute, University of Copenhagen. Sec. 7.2.3,
Eqs. (7.2.68)-(7.2.71). Version dated 3 March 2026.
Mandel, I., Farr, W. M. and Gair, J. R. (2019), *MNRAS* **486**, 1086.
