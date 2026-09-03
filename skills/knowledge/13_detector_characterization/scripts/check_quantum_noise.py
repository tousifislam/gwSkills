"""Verify quantum_noise_and_the_standard_quantum_limit.md.

References:
  QMT   Danilishin & Khalili (2012), Living Rev. Rel. 15, 5, arXiv:1203.1706v2
  ITGW  Bond, Brown, Freise & Strain (2016), Living Rev. Rel. 19, 3, arXiv:0909.3661v3

Run: python check_quantum_noise.py
Requires: numpy
"""

import numpy as np

HBAR = 1.054571817e-34
ALIGO_MASS, ALIGO_LENGTH = 40.0, 4000.0
ALIGO_DESIGN_100HZ = 4e-24


def total_quantum_noise(power_scale):
    """Shot noise falls as 1/sqrt(P), radiation pressure rises as sqrt(P)."""
    return np.hypot(1.0 / np.sqrt(power_scale), np.sqrt(power_scale))


def check_more_power_is_not_better():
    """The sum has a minimum, and it is symmetric in log power about that minimum."""
    assert abs(total_quantum_noise(1.0) - np.sqrt(2.0)) < 1e-9
    for scale in (0.25, 4.0):
        assert abs(total_quantum_noise(scale) - 2.0616) < 1e-3, scale
    # quartering and quadrupling are equally bad
    assert abs(total_quantum_noise(0.25) - total_quantum_noise(4.0)) < 1e-12
    # and the minimum really is at equality
    grid = np.logspace(-2, 2, 4001)
    values = np.array([total_quantum_noise(p) for p in grid])
    assert abs(grid[values.argmin()] - 1.0) < 0.01


def check_the_standard_quantum_limit_for_advanced_ligo():
    """h_SQL = sqrt(8 hbar / (m Omega^2 L^2))."""
    omega = 2 * np.pi * 100.0
    h_sql = np.sqrt(8 * HBAR / (ALIGO_MASS * omega ** 2 * ALIGO_LENGTH ** 2))
    assert abs(h_sql - 1.827e-24) < 5e-27, h_sql
    # it sits about a factor of two below the design curve at that frequency
    assert 1.5 < ALIGO_DESIGN_100HZ / h_sql < 3.0


def check_the_sql_scalings_explain_the_design_choices():
    """h_SQL falls as 1/sqrt(m) and as 1/L, which is why test masses got heavier and
    why arm length is the most valuable parameter in a detector design."""
    omega = 2 * np.pi * 100.0

    def sql(mass, length):
        return np.sqrt(8 * HBAR / (mass * omega ** 2 * length ** 2))

    base = sql(ALIGO_MASS, ALIGO_LENGTH)
    # quadrupling the mass halves the SQL
    assert abs(sql(4 * ALIGO_MASS, ALIGO_LENGTH) / base - 0.5) < 1e-9
    # doubling the arm length halves it too, so length is the stronger lever
    assert abs(sql(ALIGO_MASS, 2 * ALIGO_LENGTH) / base - 0.5) < 1e-9
    # a 40 km arm, as proposed for Cosmic Explorer, is a factor of ten
    assert abs(sql(ALIGO_MASS, 10 * ALIGO_LENGTH) / base - 0.1) < 1e-9


def check_the_sql_falls_with_frequency():
    """h_SQL ~ 1/Omega, so the quantum limit is worst at low frequency, where in
    practice seismic and thermal noise dominate anyway."""
    def sql(freq):
        omega = 2 * np.pi * freq
        return np.sqrt(8 * HBAR / (ALIGO_MASS * omega ** 2 * ALIGO_LENGTH ** 2))

    for low, high in ((10.0, 100.0), (100.0, 1000.0)):
        assert abs(sql(low) / sql(high) - 10.0) < 1e-9


CHECKS = [
    ("QMT       more power is not better: the sum has a minimum",
     check_more_power_is_not_better),
    ("QMT       h_SQL = 1.83e-24 /sqrt(Hz) for aLIGO at 100 Hz",
     check_the_standard_quantum_limit_for_advanced_ligo),
    ("derived   1/sqrt(m) and 1/L: why arm length is the strongest lever",
     check_the_sql_scalings_explain_the_design_choices),
    ("derived   h_SQL ~ 1/Omega, so it is worst where other noises already dominate",
     check_the_sql_falls_with_frequency),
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
