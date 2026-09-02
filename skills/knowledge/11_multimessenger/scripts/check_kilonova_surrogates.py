"""Verify kilonova_surrogates_and_the_ejecta_tension.md.

The load-bearing check springs the phenomenological-blue-component trap: adding free
parameters to a nested fit cannot raise the residual, and lowers it by about the number
of parameters added even when the component is absent.  The training-density figures
are read off the shipped surrogate_kne data as recorded in the file.

References:
  K23  Kedia et al. (2023), Phys. Rev. Research 5, 013168, arXiv:2211.04363v2
  R23  Ristic et al. (2023), Phys. Rev. Research 5, 043106
  L22  Lukosiute et al. (2022), MNRAS 516, 1137, arXiv:2204.00285v1

Run: python check_kilonova_surrogates.py
Requires: numpy
"""

import numpy as np

# read off surrogate_kne, 2021_Wollaeger_TorusPeanutWind1, theta00deg, t_0.125_days
EJECTA_POINTS = 450
EJECTA_DIMENSIONS = 4           # m_d, v_d, m_w, v_w
WAVELENGTHS = 9
TRAINING_ROWS = 4050
DISTINCT_MD_VALUES = 229
ANGLES, TIMES, MORPHOLOGIES = 6, 264, 4

NRSUR7DQ4_POINTS, NRSUR7DQ4_DIMENSIONS = 1528, 7

RNG = np.random.default_rng(5)


def check_the_training_set_shape_is_consistent():
    """Points times wavelengths is the Gaussian process training set."""
    assert EJECTA_POINTS * WAVELENGTHS == TRAINING_ROWS


def check_kilonova_surrogates_are_less_starved_than_waveform_ones():
    """4.61 per dimension against 2.85, because four dimensions is not seven."""
    kilonova = EJECTA_POINTS ** (1.0 / EJECTA_DIMENSIONS)
    waveform = NRSUR7DQ4_POINTS ** (1.0 / NRSUR7DQ4_DIMENSIONS)
    assert abs(kilonova - 4.61) < 0.01, kilonova
    assert abs(waveform - 2.85) < 0.01, waveform
    assert kilonova > waveform
    # and it is dimension, not simulation count, that does it: the kilonova set is
    # smaller in absolute terms
    assert EJECTA_POINTS < NRSUR7DQ4_POINTS


def check_the_sampling_is_space_filling_not_gridded():
    """229 distinct m_d values across 450 points is nearly one per point.  A product
    grid at this density would give four or five values per axis instead."""
    assert DISTINCT_MD_VALUES > 0.4 * EJECTA_POINTS
    grid_values_per_axis = EJECTA_POINTS ** (1.0 / EJECTA_DIMENSIONS)
    assert grid_values_per_axis < 5.0
    assert DISTINCT_MD_VALUES > 40 * grid_values_per_axis


def check_angle_and_time_are_stored_not_interpolated_jointly():
    """6336 stored Gaussian processes, so angle and time interpolation happens
    outside any of them, and outside their error estimates."""
    assert ANGLES * TIMES * MORPHOLOGIES == 6336


def check_a_free_blue_component_can_never_worsen_the_fit():
    """The nested-fit result of layer 07, in the kilonova setting."""
    samples = 1500
    n = 60
    base = np.vstack([np.ones(n), np.linspace(0, 1, n)]).T
    blue = np.vstack([np.exp(-np.linspace(0, 1, n) * 3),
                      np.exp(-np.linspace(0, 1, n) * 6)]).T
    combined = np.hstack([base, blue])

    def residual(design, data):
        coefficients, *_ = np.linalg.lstsq(design, data, rcond=None)
        return float(((data - design @ coefficients) ** 2).sum())

    drops = []
    for _ in range(samples):
        data = base @ np.array([1.0, -0.5]) + RNG.normal(size=n)
        drops.append(residual(base, data) - residual(combined, data))
    drops = np.array(drops)

    # it can never rise
    assert (drops >= -1e-9).all(), drops.min()
    # and it falls by about the number of parameters added, with none present
    assert abs(drops.mean() - 2.0) < 0.25, drops.mean()
    # noise alone reaches several units of chi-squared a fair fraction of the time
    assert np.percentile(drops, 95) > 4.0, np.percentile(drops, 95)


def check_the_improvement_scales_with_parameters_added():
    """Delta chi^2 grows as p, so a more elaborate phenomenological component is a
    higher bar, not a better fit."""
    n = 80
    base = np.vstack([np.ones(n), np.linspace(0, 1, n)]).T
    scales = np.linspace(1.0, 8.0, 8)
    grid = np.linspace(0, 1, n)

    def mean_drop(extra):
        added = np.vstack([np.exp(-grid * s) for s in scales[:extra]]).T
        combined = np.hstack([base, added])
        total = 0.0
        for _ in range(400):
            data = base @ np.array([1.0, -0.5]) + RNG.normal(size=n)
            c0, *_ = np.linalg.lstsq(base, data, rcond=None)
            c1, *_ = np.linalg.lstsq(combined, data, rcond=None)
            total += (((data - base @ c0) ** 2).sum()
                      - ((data - combined @ c1) ** 2).sum())
        return total / 400

    for extra in (1, 2, 4):
        assert abs(mean_drop(extra) - extra) < 0.5 * extra + 0.4, extra


CHECKS = [
    ("data          points x wavelengths is the training set",
     check_the_training_set_shape_is_consistent),
    ("derived       4.61 per dimension against 2.85 for NRSur7dq4",
     check_kilonova_surrogates_are_less_starved_than_waveform_ones),
    ("data          the ejecta sampling is space filling, not a product grid",
     check_the_sampling_is_space_filling_not_gridded),
    ("data          6336 stored GPs: angle and time are outside the error bands",
     check_angle_and_time_are_stored_not_interpolated_jointly),
    ("R23 + layer 07  a free blue component can never worsen the fit",
     check_a_free_blue_component_can_never_worsen_the_fit),
    ("derived       and it improves it by about the parameters added",
     check_the_improvement_scales_with_parameters_added),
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
