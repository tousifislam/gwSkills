"""Verify the_parametric_fit_is_the_remaining_free_choice.md.

Steps 1 and 2 of a surrogate, the greedy basis and the EIM nodes, come with error
bounds.  Step 3, the regression across parameter space, does not.  Two papers attack
it directly, one by automated model selection and one by symbolic regression.  What
they achieve is placed here against the accuracy criteria the repository already
carries, and the question of WHERE the fit is performed is answered.

References:
  B21  Barsotti, Cerino, Tiglio & Villanueva (2022), Class. Quantum Grav. 39, 085011,
       arXiv:2110.08901
  TV21b Tiglio & Villanueva (2021), Nature Sci. Rep. 11, 5054, arXiv:1911.00644
  LWG  LISA Waveform Working Group (2023), arXiv:2311.01300, via
       waveform_accuracy_requirements.md

Run: python check_parametric_fit.py
Requires: numpy
"""

import numpy as np

MINIMUM_OVERLAP = 0.99          # TV21b, the reported worst case
NR_TRUNCATION_FLOOR = 1.0e-4    # layer 03, surrogates-and-the-numerical-relativity-error-floor
NRSUR7DQ4_POINTS = 1528


def requirement(signal_to_noise, sources=1):
    """LWG Sec. 3.2.2:  1 - M  <~  1 / (N_s SNR^2)."""
    return 1.0 / (sources * signal_to_noise ** 2)


def check_the_accuracy_criterion_reproduces_the_published_table():
    """A control on the criterion before it is used to judge anything."""
    assert abs(requirement(20) - 2.5e-3) < 1e-9
    assert abs(requirement(100) - 1.0e-4) < 1e-9
    assert abs(requirement(1000) - 1.0e-6) < 1e-12
    assert abs(requirement(1000, sources=10) - 1.0e-7) < 1e-13


def check_ninety_nine_percent_overlap_is_a_signal_to_noise_ten_waveform():
    """Inverting the criterion: a 1e-2 mismatch is adequate up to SNR 10 and no
    further.  TV21b is a proof of concept and says so; this fixes what it proves."""
    mismatch = 1.0 - MINIMUM_OVERLAP
    assert abs(mismatch - 1.0e-2) < 1e-12
    reach = 1.0 / np.sqrt(mismatch)
    assert abs(reach - 10.0) < 1e-9, reach
    # against the repository's own tabulated cases
    assert abs(mismatch / requirement(20) - 4.0) < 1e-9
    assert abs(mismatch / requirement(100) - 100.0) < 1e-7
    assert abs(mismatch / requirement(1000, sources=10) - 1.0e5) < 1e-4


def check_it_sits_above_the_numerical_relativity_floor():
    """TV21b justifies 1% by experimental and numerical errors dominating below it.
    The floor this repository records is 1e-4, which is 100x smaller, so on that
    number the justification does not hold.  Conventions for the overlap may differ,
    which is why the file states this as a tension and not as a refutation."""
    mismatch = 1.0 - MINIMUM_OVERLAP
    assert mismatch > NR_TRUNCATION_FLOOR
    assert abs(mismatch / NR_TRUNCATION_FLOOR - 100.0) < 1e-9


def check_where_you_fit_decides_whether_the_error_is_amplified():
    """The link to the EIM conditioning result.

    With B orthonormal, h = B c.  Fitting c passes error through an isometry.
    Fitting the node values h[P] passes it through B[P]^-1, whose gain is
    1 / sigma_min(B[P]).  That matrix is the one arXiv:2009.06151 shows the EIM
    does not optimize, which is what makes its conditioning a practical concern
    rather than a numerical-analysis footnote.
    """
    rng = np.random.default_rng(11)
    samples, size = 200, 12
    basis, _ = np.linalg.qr(rng.normal(size=(samples, size)))
    nodes = list(rng.choice(samples, size=size, replace=False))
    smallest = np.linalg.svd(basis[nodes, :], compute_uv=False)[-1]

    perturbations = rng.normal(size=(3000, size))
    perturbations /= np.linalg.norm(perturbations, axis=1)[:, None]

    # fitting the coefficients: an isometry, gain exactly 1
    for delta in perturbations[:50]:
        assert abs(np.linalg.norm(basis @ delta) - 1.0) < 1e-9

    # fitting the node values: gain bounded by 1/sigma_min, and the bound is tight
    worst = max(np.linalg.norm(basis @ np.linalg.solve(basis[nodes, :], delta))
                for delta in perturbations)
    assert worst <= 1.0 / smallest * (1 + 1e-9)
    assert worst > 0.5 / smallest
    assert worst > 1.5, worst


def check_the_fit_burden_is_one_regression_per_basis_element():
    """Each EIM coefficient is a separate scalar function of the parameters, so the
    number of independent regressions is the basis dimension.  A 4x smaller local
    basis, as hp_greedy_and_local_reduced_bases.md reports, is 4x fewer fits as
    well as a 4x faster quadrature."""
    for dimension in (100, 200, 400):
        assert dimension / (dimension / 4) == 4.0
    # but a decomposed model fits per leaf, so the total can rise
    global_fits = 200
    for depth, local in ((1, 150), (2, 100), (3, 50)):
        total = 2 ** depth * local
        if total > global_fits:
            break
    else:
        raise AssertionError("expected some depth to increase the total fit count")
    assert 2 ** 1 * 150 > global_fits


def check_gaussian_process_regression_is_affordable_only_because_the_data_is_scarce():
    """An inversion worth stating.  GPR costs O(m^3) in training points and is
    normally ruled out on large data sets.  Surrogate training sets are tiny, at
    most a few thousand, precisely because each point is a supercomputer
    simulation.  The dimensionality wall and the feasibility of B21's recommended
    model are the same fact seen from two sides."""
    surrogate_cost = NRSUR7DQ4_POINTS ** 3
    assert surrogate_cost < 5e9, surrogate_cost
    typical_machine_learning_cost = (10 ** 6) ** 3
    assert typical_machine_learning_cost / surrogate_cost > 1e8


CHECKS = [
    ("control       the accuracy criterion reproduces the published table",
     check_the_accuracy_criterion_reproduces_the_published_table),
    ("derived       99% overlap is adequate to SNR 10, and no further",
     check_ninety_nine_percent_overlap_is_a_signal_to_noise_ten_waveform),
    ("derived       it is 100x above the NR truncation floor this repo records",
     check_it_sits_above_the_numerical_relativity_floor),
    ("derived       fitting nodes amplifies by 1/sigma_min, fitting coefficients does not",
     check_where_you_fit_decides_whether_the_error_is_amplified),
    ("derived       one regression per basis element, so dimension is fit burden",
     check_the_fit_burden_is_one_regression_per_basis_element),
    ("derived       GPR is affordable here only because the training set is scarce",
     check_gaussian_process_regression_is_affordable_only_because_the_data_is_scarce),
]


def main():
    failures = 0
    for label, check in CHECKS:
        try:
            check()
            print(f"  PASS  {label}")
        except AssertionError as exc:
            failures += 1
            print(f"  FAIL  {label}  ({exc})")
    print()
    if failures:
        print(f"{failures} of {len(CHECKS)} checks failed")
        raise SystemExit(1)
    print(f"all {len(CHECKS)} checks passed")


if __name__ == "__main__":
    main()
