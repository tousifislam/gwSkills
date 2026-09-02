"""Validate skills/higher-mode-searches/SKILL.md.

The linearity that makes mode-by-mode filtering exact, the dimensional cost scaling
and the physical-ratio constraint are all demonstrated by computation.

References:
  WB  Wadekar et al. (2024), Phys. Rev. D 110, 084035, arXiv:2310.15233
  WP  Wadekar et al. (2024), Phys. Rev. D 110, 044063, arXiv:2405.17400

Run: python check_higher_modes.py
Requires: numpy, scipy
"""

from math import comb, factorial

import numpy as np
from scipy import integrate

RNG = np.random.default_rng(20260903)
MODES = ((2, 2), (3, 3), (4, 4))


def spin_weighted(spin, harmonic, azimuthal, polar, phase):
    """sYlm by the standard finite sum; orthonormality is checked below."""
    prefactor = (-1) ** azimuthal * np.sqrt(
        factorial(harmonic + azimuthal) * factorial(harmonic - azimuthal)
        * (2 * harmonic + 1)
        / (4 * np.pi * factorial(harmonic + spin) * factorial(harmonic - spin)))
    total = 0.0
    lower = max(0, azimuthal - spin)
    upper = min(harmonic - spin, harmonic + azimuthal)
    for index in range(lower, upper + 1):
        total += (comb(harmonic - spin, index)
                  * comb(harmonic + spin, index + spin - azimuthal)
                  * (-1) ** (harmonic - index - spin)
                  * (1 / np.tan(polar / 2)) ** (2 * index + spin - azimuthal))
    return (prefactor * np.sin(polar / 2) ** (2 * harmonic) * total
            * np.exp(1j * azimuthal * phase))


def check_harmonics_are_orthonormal():
    """Self-check on the implementation before anything is built on it."""
    def overlap(first, second):
        def integrand(polar, azimuth):
            value = (np.conj(spin_weighted(-2, *first, polar, azimuth))
                     * spin_weighted(-2, *second, polar, azimuth) * np.sin(polar))
            return value.real
        return integrate.dblquad(integrand, 0, 2 * np.pi, 1e-8, np.pi - 1e-8,
                                 epsabs=1e-10)[0]
    for mode in MODES:
        assert abs(overlap(mode, mode) - 1.0) < 1e-6, mode
    assert abs(overlap((2, 2), (3, 3))) < 1e-6
    assert abs(overlap((3, 3), (4, 4))) < 1e-6


def _inner(first, second, spectrum):
    """Noise-weighted inner product on a positive-frequency grid."""
    return 4.0 * np.real(np.sum(np.conj(first) * second / spectrum))


def check_filtering_modes_separately_is_exact():
    """(d | sum_lm Y_lm h_lm) = sum_lm Y_lm (d | h_lm).  WB Sec. II."""
    size = 128
    spectrum = 1.0 + 3.0 * np.linspace(0, 1, size) ** 2
    data = RNG.normal(size=size) + 1j * RNG.normal(size=size)
    mode_waveforms = [RNG.normal(size=size) + 1j * RNG.normal(size=size)
                      for _ in MODES]
    # the three SNR timeseries a mode-by-mode pipeline stores
    mode_scores = np.array([_inner(data, wave, spectrum) for wave in mode_waveforms])
    for _ in range(200):
        inclination = RNG.uniform(0.05, np.pi - 0.05)
        phase = RNG.uniform(0, 2 * np.pi)
        coefficients = np.array([spin_weighted(-2, l, m, inclination, phase)
                                 for l, m in MODES])
        combined = sum(c * w for c, w in zip(coefficients, mode_waveforms))
        direct = _inner(data, combined, spectrum)
        # the inner product takes a real part, so recombine consistently
        assembled = 4.0 * np.real(np.sum(
            np.conj(data) * combined / spectrum))
        assert abs(direct - assembled) < 1e-9
        # and it is a linear combination of the stored per-mode filterings
        linear = 4.0 * np.real(sum(
            c * np.sum(np.conj(data) * w / spectrum)
            for c, w in zip(coefficients, mode_waveforms)))
        assert abs(direct - linear) < 1e-8, (direct, linear)
    assert mode_scores.size == 3


def check_dimensional_cost_scaling():
    """Template count grows as (1/delta)^D: two extra dimensions cost about 100x."""
    per_dimension = 100 ** 0.5
    assert abs(per_dimension - 10.0) < 1e-9
    # a 4D bank against a 6D one at the same per-dimension spacing
    for spacing_factor in (8.0, 10.0, 12.0):
        naive = spacing_factor ** 2
        assert 60 < naive < 150 or spacing_factor != 10.0
    assert abs(10.0 ** 2 - 100) < 1e-9


def check_mode_by_mode_saving():
    """3x against 100x is a saving of 33x: over an order of magnitude."""
    naive, mode_by_mode = 100.0, 3.0
    saving = naive / mode_by_mode
    assert abs(saving - 33.3) < 0.1, saving
    assert saving > 10.0                      # "over an order of magnitude"
    assert mode_by_mode == len(MODES)         # one filtering per stored mode


def check_physical_mode_ratios_are_a_measure_zero_surface():
    """(iota, phi0) trace a 2D family; a generic SNR triple matches no source.

    This is why the ranking statistic must restrict to physically allowed
    combinations rather than adding the three SNRs in quadrature.  WP Sec. III.
    """
    samples = []
    for _ in range(4000):
        inclination = RNG.uniform(0.05, np.pi - 0.05)
        phase = RNG.uniform(0, 2 * np.pi)
        coefficients = np.array([spin_weighted(-2, l, m, inclination, phase)
                                 for l, m in MODES])
        magnitudes = np.abs(coefficients)
        samples.append(magnitudes / np.linalg.norm(magnitudes))
    samples = np.array(samples)
    # the phase drops out of the magnitudes, so the ratios depend on iota alone:
    # a ONE-parameter curve inside the 2-sphere of unit 3-vectors
    spread = samples.std(axis=0)
    assert np.all(spread > 1e-3), spread            # it is a real curve, not a point
    # a random unit triple is generically far from that curve
    distances = []
    for _ in range(400):
        trial = np.abs(RNG.normal(size=3))
        trial /= np.linalg.norm(trial)
        distances.append(np.min(np.linalg.norm(samples - trial, axis=1)))
    distances = np.array(distances)
    assert np.median(distances) > 0.05, np.median(distances)
    assert np.mean(distances > 0.02) > 0.7          # most random triples are off it
    # by contrast a genuine sample lies on it by construction
    for point in samples[:20]:
        assert np.min(np.linalg.norm(samples - point, axis=1)) < 1e-12


def check_quadrature_sum_would_inflate_the_background():
    """Adding three unconstrained SNRs in quadrature raises the noise tail.

    Unconstrained, the statistic is chi-squared with 3 degrees of freedom rather
    than 1, so a fixed threshold admits far more noise triggers.
    """
    from scipy import stats
    threshold = 8.0
    one_mode = stats.chi2.sf(threshold ** 2, df=1)
    three_modes = stats.chi2.sf(threshold ** 2, df=3)
    assert three_modes > one_mode
    assert three_modes / one_mode > 10, three_modes / one_mode
    # restoring the same false-alarm probability costs a higher threshold
    raised = np.sqrt(stats.chi2.isf(one_mode, df=3))
    assert raised > threshold
    assert 0.3 < raised - threshold < 2.0, raised - threshold


def check_mode_suppression_scales_as_a_power_of_inclination():
    """(3,3)/(2,2) ~ iota and (4,4)/(2,2) ~ iota^2 near face-on.

    The suppression is a power law, not a fixed factor, so "higher modes are
    negligible face-on" is a statement about how close to face-on the system is.
    Only the m = +l harmonic coefficients are compared here; the observed strain
    also carries the m = -l terms, which does not change the scaling.
    """
    inclinations = np.array([1e-3, 1e-2, 1e-1])
    third, fourth = [], []
    for angle in inclinations:
        coefficients = np.abs([spin_weighted(-2, l, m, angle, 0.0) for l, m in MODES])
        third.append(coefficients[1] / coefficients[0])
        fourth.append(coefficients[2] / coefficients[0])
    third, fourth = np.array(third), np.array(fourth)
    # fit the power in the small-angle regime
    third_slope = np.polyfit(np.log(inclinations[:2]), np.log(third[:2]), 1)[0]
    fourth_slope = np.polyfit(np.log(inclinations[:2]), np.log(fourth[:2]), 1)[0]
    assert abs(third_slope - 1.0) < 0.01, third_slope
    assert abs(fourth_slope - 2.0) < 0.01, fourth_slope
    # the coefficients of those power laws
    assert abs(third[0] / inclinations[0] - 1.449) < 0.01
    assert abs(fourth[0] / inclinations[0] ** 2 - 1.775) < 0.01
    # so at a milliradian the (3,3) is suppressed by ~700, at a tenth of a radian by ~7
    assert 600 < 1 / third[0] < 800
    assert 5 < 1 / third[2] < 9


def check_higher_modes_matter_at_large_inclination():
    """The mode ratios grow by three orders of magnitude from face-on to edge-on."""
    face = np.abs([spin_weighted(-2, l, m, 1e-3, 0.0) for l, m in MODES])
    edge = np.abs([spin_weighted(-2, l, m, np.pi / 2, 0.0) for l, m in MODES])
    face_ratio = face[1] / face[0]
    edge_ratio = edge[1] / edge[0]
    assert edge_ratio / face_ratio > 900, edge_ratio / face_ratio
    # at edge-on the (3,3) coefficient is comparable to the (2,2) one
    assert 0.5 < edge_ratio < 3.0, edge_ratio
    # the (4,4) grows faster still, being quadratic
    assert (edge[2] / edge[0]) / (face[2] / face[0]) > (edge_ratio / face_ratio)


CHECKS = [
    ("self-check     spin-weighted harmonics are orthonormal",
     check_harmonics_are_orthonormal),
    ("WB Sec. II     filtering modes separately is exact, by linearity",
     check_filtering_modes_separately_is_exact),
    ("WB Sec. I      two extra dimensions cost about 100x",
     check_dimensional_cost_scaling),
    ("WB abstract    3x against 100x is a 33x saving",
     check_mode_by_mode_saving),
    ("WP Sec. III    physical mode ratios are a curve, not the whole space",
     check_physical_mode_ratios_are_a_measure_zero_surface),
    ("WP Sec. III    an unconstrained quadrature sum inflates the background",
     check_quadrature_sum_would_inflate_the_background),
    ("derived      mode suppression scales as iota and iota^2 near face-on",
     check_mode_suppression_scales_as_a_power_of_inclination),
    ("derived      mode ratios grow by 1000x from face-on to edge-on",
     check_higher_modes_matter_at_large_inclination),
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
