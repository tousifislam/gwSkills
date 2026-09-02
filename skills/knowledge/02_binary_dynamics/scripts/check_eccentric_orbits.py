"""Verify the claims in peters_mathews_enhancement.md and eccentricity_evolution.md.

Every result is derived here by orbit-averaging the fluxes of layer 02 on an exact
Keplerian ellipse, using closed-form third derivatives of the quadrupole and
Gauss-Legendre quadrature in eccentric anomaly.  Nothing is transcribed from the
source, so a transcription error surfaces as a failure.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_eccentric_orbits.py
Requires: numpy.  Uses LALSuite if present.
"""

import numpy as np

# Geometric units with G = M = mu = a = 1, so the mean motion n = 1 and P = 2 pi.
#
# The integrands are smooth and 2 pi periodic in eccentric anomaly, so the uniform
# trapezoid rule converges spectrally.  256 nodes reaches machine precision, which
# a 4000-node Gauss-Legendre rule does not.
QUADRATURE_NODES = 256

LEVI_CIVITA = np.zeros((3, 3, 3))
for indices in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    LEVI_CIVITA[indices] = 1.0
for indices in [(0, 2, 1), (2, 1, 0), (1, 0, 2)]:
    LEVI_CIVITA[indices] = -1.0


def kepler_orbit(eccentric_anomaly, eccentricity):
    """Position, velocity, acceleration and jerk on a Kepler ellipse."""
    radius = 1.0 - eccentricity * np.cos(eccentric_anomaly)
    position = np.array([np.cos(eccentric_anomaly) - eccentricity,
                         np.sqrt(1.0 - eccentricity ** 2) * np.sin(eccentric_anomaly),
                         np.zeros_like(eccentric_anomaly)])
    # du/dt = 1/r, so v = (dx/du) / r
    velocity = np.array([-np.sin(eccentric_anomaly),
                         np.sqrt(1.0 - eccentricity ** 2) * np.cos(eccentric_anomaly),
                         np.zeros_like(eccentric_anomaly)]) / radius
    acceleration = -position / radius ** 3
    jerk = (-velocity / radius ** 3
            + 3.0 * np.einsum("i...,i...->...", position, velocity) * position / radius ** 5)
    return radius, position, velocity, acceleration, jerk


def quadrupole_derivatives(eccentric_anomaly, eccentricity):
    """Second and third time derivatives of the trace-free quadrupole."""
    radius, position, velocity, acceleration, jerk = kepler_orbit(eccentric_anomaly,
                                                                  eccentricity)
    identity = np.eye(3)[..., None]
    outer = lambda a, b: np.einsum("i...,j...->ij...", a, b)
    dot = lambda a, b: np.einsum("i...,i...->...", a, b)
    second = (2.0 * outer(velocity, velocity) + outer(acceleration, position)
              + outer(position, acceleration)
              - (2.0 / 3.0) * identity * (dot(velocity, velocity)
                                          + dot(position, acceleration)))
    third = (3.0 * outer(acceleration, velocity) + 3.0 * outer(velocity, acceleration)
             + outer(jerk, position) + outer(position, jerk)
             - (2.0 / 3.0) * identity * (3.0 * dot(velocity, acceleration)
                                         + dot(position, jerk)))
    return second, third, radius


def orbit_averages(eccentricity, nodes=QUADRATURE_NODES):
    """Period-averaged energy and angular momentum loss rates.

    Returns (dE/dt, dJ_z/dt) for the system, both negative.  The time weight is
    dt = r du, since du/dt = 1/r in these units.
    """
    anomaly = np.linspace(0.0, 2.0 * np.pi, nodes, endpoint=False)
    weights = np.full(nodes, 2.0 * np.pi / nodes)
    second, third, radius = quadrupole_derivatives(anomaly, eccentricity)
    power = (1.0 / 5.0) * np.einsum("ij...,ij...->...", third, third)
    torque = (2.0 / 5.0) * np.einsum("iab,ac...,bc...->i...",
                                     LEVI_CIVITA, second, third)[2]
    period = 2.0 * np.pi
    energy_rate = -np.sum(weights * power * radius) / period
    angular_rate = -np.sum(weights * torque * radius) / period
    return energy_rate, angular_rate


def enhancement(eccentricity):
    """f(e) of Peters & Mathews, B Eq. (548a)."""
    return ((1.0 + 73.0 * eccentricity ** 2 / 24.0 + 37.0 * eccentricity ** 4 / 96.0)
            / (1.0 - eccentricity ** 2) ** 3.5)


ECCENTRICITIES = [0.0, 0.1, 0.3, 0.5, 0.6171, 0.9]


def check_enhancement_factor():
    """<F> = (32/5) f(e), derived by orbit averaging B Eq. (5)."""
    for eccentricity in ECCENTRICITIES:
        derived = -orbit_averages(eccentricity)[0]
        expected = (32.0 / 5.0) * enhancement(eccentricity)
        assert abs(derived - expected) / expected < 1e-12, (eccentricity, derived, expected)


def check_enhancement_is_one_at_zero_eccentricity():
    assert enhancement(0.0) == 1.0
    assert abs(-orbit_averages(0.0)[0] - 32.0 / 5.0) < 1e-12


def check_enhancement_magnitudes():
    """The factor is 11.9 for Hulse-Taylor and diverges as (1-e^2)^(-7/2)."""
    assert abs(enhancement(0.6171) - 11.857) < 0.01, enhancement(0.6171)
    assert enhancement(0.1) < 1.1
    assert enhancement(0.9) > 1000.0
    # divergence exponent
    close = 1.0 - 1e-6
    ratio = enhancement(close) / ((1.0 - close ** 2) ** -3.5)
    assert 1.0 < ratio < 5.0, ratio


def check_angular_momentum_flux():
    """<dJ/dt> = -(32/5) (1 + 7e^2/8) / (1-e^2)^2, derived from B Eq. (6)."""
    for eccentricity in ECCENTRICITIES:
        derived = orbit_averages(eccentricity)[1]
        expected = -(32.0 / 5.0) * (1.0 + 7.0 * eccentricity ** 2 / 8.0) \
            / (1.0 - eccentricity ** 2) ** 2
        assert abs(derived - expected) / abs(expected) < 1e-12, (eccentricity, derived)


def check_peters_da_dt_and_de_dt():
    """The Peters (1964) secular rates, from energy and angular momentum balance."""
    for eccentricity in [0.1, 0.3, 0.5, 0.6171, 0.9]:
        energy_rate, angular_rate = orbit_averages(eccentricity)
        separation = 1.0
        # E = -1/(2a) and J = sqrt(a(1-e^2)) in these units
        da_dt = 2.0 * separation ** 2 * energy_rate
        angular = np.sqrt(separation * (1.0 - eccentricity ** 2))
        de_dt = ((1.0 - eccentricity ** 2) * da_dt
                 - 2.0 * angular * angular_rate) / (2.0 * separation * eccentricity)
        want_a = -(64.0 / 5.0) * enhancement(eccentricity)
        want_e = -(304.0 / 15.0) * eccentricity \
            * (1.0 + 121.0 * eccentricity ** 2 / 304.0) \
            / (1.0 - eccentricity ** 2) ** 2.5
        assert abs(da_dt - want_a) / abs(want_a) < 1e-12, (eccentricity, da_dt, want_a)
        assert abs(de_dt - want_e) / abs(want_e) < 1e-11, (eccentricity, de_dt, want_e)


def check_radiation_always_circularizes():
    """de/dt < 0 for every e in (0,1), and e = 0 is a fixed point."""
    def de_dt(eccentricity):
        return -(304.0 / 15.0) * eccentricity \
            * (1.0 + 121.0 * eccentricity ** 2 / 304.0) \
            / (1.0 - eccentricity ** 2) ** 2.5

    for eccentricity in np.linspace(0.01, 0.99, 50):
        assert de_dt(eccentricity) < 0.0
    assert de_dt(0.0) == 0.0


def peters_separation(eccentricity, constant=1.0):
    """Peters (1964) a(e).  eccentricity_evolution.md."""
    return (constant * eccentricity ** (12.0 / 19.0) / (1.0 - eccentricity ** 2)
            * (1.0 + 121.0 * eccentricity ** 2 / 304.0) ** (870.0 / 2299.0))


def check_peters_relation_solves_the_flow():
    """a(e) satisfies da/de = (da/dt)/(de/dt)."""
    for eccentricity in [0.2, 0.4, 0.6, 0.8]:
        step = 1e-7
        numeric = (peters_separation(eccentricity + step)
                   - peters_separation(eccentricity - step)) / (2.0 * step)
        separation = peters_separation(eccentricity)
        da_dt = -(64.0 / 5.0) * enhancement(eccentricity) / separation ** 3
        de_dt = -(304.0 / 15.0) * eccentricity \
            * (1.0 + 121.0 * eccentricity ** 2 / 304.0) \
            / (separation ** 4 * (1.0 - eccentricity ** 2) ** 2.5)
        assert abs(numeric - da_dt / de_dt) / abs(numeric) < 1e-6, eccentricity


def check_blanchet_invariant_form():
    """B Eq. (14): e^2 (1+121e^2/304)^(145/121) / (1-e^2)^(19/6) is constant."""
    def invariant(eccentricity):
        separation = peters_separation(eccentricity)
        return (eccentricity ** 2 / (1.0 - eccentricity ** 2) ** (19.0 / 6.0)
                * (1.0 + 121.0 * eccentricity ** 2 / 304.0) ** (145.0 / 121.0)
                / separation ** (19.0 / 6.0))

    values = [invariant(e) for e in [0.2, 0.4, 0.6, 0.8]]
    assert max(values) / min(values) - 1.0 < 1e-9, values


def check_exponents_are_not_round_numbers():
    """Failure mode 2: the exponents are 12/19 and 870/2299, not 2/3 and 3/8."""
    assert abs(12.0 / 19.0 - 2.0 / 3.0) > 0.03
    assert abs(870.0 / 2299.0 - 3.0 / 8.0) > 0.0026
    wrong = peters_separation(0.5) / (1.0 * 0.5 ** (2.0 / 3.0) / (1.0 - 0.25)
                                      * (1.0 + 121.0 * 0.25 / 304.0) ** (3.0 / 8.0))
    assert abs(wrong - 1.0) > 0.01, wrong


def check_circularization_is_steep():
    """e ~ a^(19/12) at small e, so shrinking by 100 circularizes by ~1e-4."""
    small = 1e-3
    ratio = peters_separation(small * 10.0) / peters_separation(small)
    assert abs(ratio - 10.0 ** (12.0 / 19.0)) / 10.0 ** (12.0 / 19.0) < 1e-3, ratio


def check_hulse_taylor_period_decay():
    """B Eq. (12) reproduces <dP/dt> = -2.4e-12 for PSR B1913+16."""
    try:
        import lal
        solar_mass_seconds = lal.MTSUN_SI
    except ImportError:
        solar_mass_seconds = 4.925490947e-6
    mass_one = 1.4414 * solar_mass_seconds
    mass_two = 1.3867 * solar_mass_seconds
    period = 27906.98
    eccentricity = 0.6171
    rate = (-(192.0 * np.pi / 5.0) * (2.0 * np.pi / period) ** (5.0 / 3.0)
            * (mass_one * mass_two) / (mass_one + mass_two) ** (1.0 / 3.0)
            * enhancement(eccentricity))
    assert abs(rate - (-2.40e-12)) / 2.40e-12 < 0.02, rate
    # Without the enhancement factor the prediction is an order of magnitude out.
    without = rate / enhancement(eccentricity)
    assert abs(without) < abs(rate) / 10.0


CHECKS = [
    ("B Eq. (548a)  <F> = (32/5) f(e), by orbit averaging", check_enhancement_factor),
    ("B Eq. (548a)  f(0) = 1 recovers the circular flux",
     check_enhancement_is_one_at_zero_eccentricity),
    ("B Eq. (548a)  f(0.6171) = 11.9, diverges as (1-e^2)^(-7/2)",
     check_enhancement_magnitudes),
    ("B Eq. (6)  <dJ/dt> = -(32/5)(1+7e^2/8)/(1-e^2)^2", check_angular_momentum_flux),
    ("Peters 1964  da/dt and de/dt from balance", check_peters_da_dt_and_de_dt),
    ("Peters 1964  de/dt < 0 always, e = 0 is a fixed point",
     check_radiation_always_circularizes),
    ("Peters 1964  a(e) solves da/de", check_peters_relation_solves_the_flow),
    ("B Eq. (14)  the period-form invariant is constant", check_blanchet_invariant_form),
    ("failure mode  the exponents are not round numbers",
     check_exponents_are_not_round_numbers),
    ("circularization  e ~ a^(19/12) at small e", check_circularization_is_steep),
    ("B Eq. (12)  Hulse-Taylor <dP/dt> = -2.4e-12", check_hulse_taylor_period_decay),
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
