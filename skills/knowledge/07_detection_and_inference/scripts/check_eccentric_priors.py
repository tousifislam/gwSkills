"""Verify eccentric_pe_priors_and_anomalies.md.

The priors and conventions are read from papers and code.  This script checks what
they imply: how much prior mass each eccentricity prior puts where eccentricity is
unmeasurable, how the Bayes factor for eccentricity moves with the prior and with the
log-uniform lower bound, how different a prior uniform in mean anomaly is from one
uniform in true anomaly, and how a quoted eccentricity changes with reference frequency.

References:
  Planas   Planas et al. (2025), arXiv:2504.15833
  Gupte    Gupte et al. (2025), arXiv:2404.14286
  RS22     Romero-Shaw et al. (2022), arXiv:2206.14695
  Peters   Peters (1964), Phys. Rev. 136, B1224

Run: python check_eccentric_priors.py
Requires: numpy, scipy
"""

import numpy as np
from scipy import integrate, optimize

RNG = np.random.default_rng(20260914)
EMAX = 0.5


def _log_uniform_mass_below(threshold, emin, emax=EMAX):
    return np.log(threshold / emin) / np.log(emax / emin)


def check_log_uniform_prior_puts_most_mass_where_e_is_unmeasurable():
    """Below e = 0.05 the log-uniform prior of Planas and Gupte holds 73 percent of its
    mass; the uniform prior holds 10.  Lowering emin to 1e-6 raises it to 83."""
    assert abs(_log_uniform_mass_below(0.05, 1e-4) - 0.730) < 1e-3
    assert abs(_log_uniform_mass_below(0.05, 1e-6) - 0.825) < 1e-3
    assert abs(0.05 / EMAX - 0.10) < 1e-12


def _bayes_factor(prior, likelihood, emin):
    grid = np.logspace(np.log10(emin), np.log10(EMAX), 200001)
    return np.trapezoid(prior(grid) * likelihood(grid), grid) / likelihood(0.0)


def _eccentric_likelihood(e):
    """Measured eccentricity: a peak at e = 0.2 of width 0.03."""
    return np.exp(-0.5 * ((e - 0.2) / 0.03)**2) + 1e-3 * np.exp(-0.5 * (e / 0.02)**2)


def _circular_likelihood(e):
    """No eccentricity: flat below 0.02, then falling."""
    return np.exp(-0.5 * (np.maximum(e - 0.02, 0.0) / 0.02)**2)


def _uniform(e):
    return np.full_like(e, 1.0 / EMAX)


def _log_uniform(emin):
    return lambda e: 1.0 / (e * np.log(EMAX / emin))


def check_bayes_factor_for_an_eccentric_signal_depends_on_the_lower_bound():
    """For a measured eccentricity the log-uniform Bayes factor scales as
    1/ln(emax/emin): moving emin from 1e-4 to 1e-6 costs a factor 0.66."""
    uniform = _bayes_factor(_uniform, _eccentric_likelihood, 1e-4)
    log_high = _bayes_factor(_log_uniform(1e-4), _eccentric_likelihood, 1e-4)
    log_low = _bayes_factor(_log_uniform(1e-6), _eccentric_likelihood, 1e-6)
    assert abs(uniform - 150.0) < 3.0, uniform
    assert abs(log_high - 45.8) < 1.0, log_high
    assert abs(log_low - 30.1) < 1.0, log_low
    expected = np.log(EMAX / 1e-4) / np.log(EMAX / 1e-6)
    assert abs(log_low / log_high - expected) < 0.02, (log_low / log_high, expected)


def check_log_uniform_prior_cannot_disfavour_eccentricity():
    """For a circular signal the uniform prior pays an Occam factor of about 11;
    the log-uniform prior cannot, because most of its mass is unresolvable."""
    uniform = _bayes_factor(_uniform, _circular_likelihood, 1e-4)
    log_high = _bayes_factor(_log_uniform(1e-4), _circular_likelihood, 1e-4)
    log_low = _bayes_factor(_log_uniform(1e-6), _circular_likelihood, 1e-6)
    assert abs(uniform - 0.090) < 0.003, uniform
    assert abs(log_high - 0.713) < 0.01, log_high
    assert abs(log_low - 0.813) < 0.01, log_low
    assert log_low > log_high > uniform


def _true_anomaly_from_mean(mean_anomaly, e):
    ecc_anomaly = mean_anomaly.copy()
    for _ in range(60):
        ecc_anomaly -= (ecc_anomaly - e * np.sin(ecc_anomaly) - mean_anomaly) / (1.0 - e * np.cos(ecc_anomaly))
    true = 2.0 * np.arctan2(np.sqrt(1.0 + e) * np.sin(ecc_anomaly / 2.0),
                            np.sqrt(1.0 - e) * np.cos(ecc_anomaly / 2.0))
    return np.angle(np.exp(1j * true))          # wrap to (-pi, pi]


def _true_anomaly_density(v, e):
    """Density of the true anomaly when the mean anomaly is uniform."""
    return (1.0 - e**2)**1.5 / (2.0 * np.pi * (1.0 + e * np.cos(v))**2)


def check_uniform_mean_anomaly_is_not_uniform_true_anomaly():
    """Time is spent near apocentre, so a prior uniform in mean anomaly weights
    apocentre over pericentre by ((1+e)/(1-e))^2 in true anomaly."""
    for e, ratio in ((0.1, 1.494), (0.2, 2.250), (0.4, 5.444)):
        analytic = _true_anomaly_density(np.pi, e) / _true_anomaly_density(0.0, e)
        assert abs(analytic - ratio) < 1e-3, (e, analytic)
        mean_anomaly = RNG.uniform(0.0, 2.0 * np.pi, 2_000_000)
        true = _true_anomaly_from_mean(mean_anomaly, e)
        near_peri = np.mean(np.abs(true) < 0.1)
        near_apo = np.mean(np.pi - np.abs(true) < 0.1)
        assert abs(near_apo / near_peri / ratio - 1.0) < 0.03, (e, near_apo / near_peri)


def check_half_orbit_around_pericentre_gets_less_than_half_the_prior():
    for e, expected in ((0.1, 0.4364), (0.2, 0.3735), (0.4, 0.2523)):
        analytic = integrate.quad(_true_anomaly_density, -np.pi / 2.0, np.pi / 2.0, args=(e,))[0]
        assert abs(analytic - expected) < 1e-3, (e, analytic)
        true = _true_anomaly_from_mean(RNG.uniform(0.0, 2.0 * np.pi, 1_000_000), e)
        assert abs(np.mean(np.abs(true) < np.pi / 2.0) - analytic) < 0.003


def _peters_semimajor(e):
    """Peters (1964) Eq. (5.11) up to a constant: a(e)."""
    return e**(12.0 / 19.0) / (1.0 - e**2) * (1.0 + 121.0 / 304.0 * e**2)**(870.0 / 2299.0)


def _eccentricity_at_frequency(e_ref, frequency_ratio):
    """Evolve under Peters with f_orb propto a^(-3/2) to frequency_ratio * f_ref."""
    target = _peters_semimajor(e_ref) * frequency_ratio**(-2.0 / 3.0)
    return optimize.brentq(lambda e: _peters_semimajor(e) - target, 1e-12, e_ref)


def check_eccentricity_at_20_hz_is_about_half_that_at_10_hz():
    """Leading order e propto f^(-19/18) gives 0.481.  The full Peters relation gives
    0.4812, 0.4879, 0.5084, 0.5433, 0.6546 for e10 = 0.01, 0.1, 0.2, 0.3, 0.5, so the
    leading-order rule is 1.4 percent off at 0.1 and 36 percent off at 0.5."""
    leading = 2.0**(-19.0 / 18.0)
    assert abs(leading - 0.4811) < 1e-4
    for e10, expected in ((0.01, 0.4812), (0.1, 0.4879), (0.2, 0.5084), (0.3, 0.5433), (0.5, 0.6546)):
        ratio = _eccentricity_at_frequency(e10, 2.0) / e10
        assert abs(ratio - expected) < 2e-4, (e10, ratio)
    assert abs(_eccentricity_at_frequency(0.5, 2.0) / 0.5 / leading - 1.3606) < 1e-3


CHECKS = [
    ("log-uniform [1e-4, 0.5]: 73% of prior below e = 0.05, uniform 10%",
     check_log_uniform_prior_puts_most_mass_where_e_is_unmeasurable),
    ("eccentric signal: B = 150 uniform, 45.8 and 30.1 log-uniform by emin",
     check_bayes_factor_for_an_eccentric_signal_depends_on_the_lower_bound),
    ("circular signal: B = 0.09 uniform, 0.71 and 0.81 log-uniform",
     check_log_uniform_prior_cannot_disfavour_eccentricity),
    ("uniform mean anomaly weights apocentre by ((1+e)/(1-e))^2",
     check_uniform_mean_anomaly_is_not_uniform_true_anomaly),
    ("half orbit around pericentre: 0.436, 0.374, 0.252 of prior at e = 0.1, 0.2, 0.4",
     check_half_orbit_around_pericentre_gets_less_than_half_the_prior),
    ("e20 / e10 = 0.481 at leading order; Peters gives 0.488 at e10 = 0.1, 0.655 at 0.5",
     check_eccentricity_at_20_hz_is_about_half_that_at_10_hz),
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
