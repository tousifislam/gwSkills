"""Verify hierarchical_black_hole_growth.md.

The maximum non-spinning recoil is found by maximising the fit rather than quoting its
peak, so both the value and the mass ratio at which it occurs are results.  The
comparison against escape velocities is then arithmetic.

References:
  Gonzalez et al. (2007), the non-spinning recoil fit v = A eta^2 sqrt(1-4 eta)(1+B eta)

Run: python check_retention.py
Requires: numpy, scipy
"""

import numpy as np
from _harness import run

A, B = 1.2e4, -0.93
ESCAPE_VELOCITIES = {"young cluster": 10.0, "globular cluster": 50.0,
                     "small nuclear cluster": 100.0, "nuclear star cluster": 300.0,
                     "massive galaxy": 600.0}


def recoil(eta):
    return A*eta**2*np.sqrt(max(1.0 - 4.0*eta, 0.0))*(1.0 + B*eta)


def maximum_recoil():
    etas = np.linspace(1e-6, 0.2499999, 2000000)
    values = A*etas**2*np.sqrt(1.0 - 4.0*etas)*(1.0 + B*etas)
    index = int(np.argmax(values))
    return values[index], etas[index]


def mass_ratio(eta):
    root = np.sqrt(1.0 - 4.0*eta)
    return (1.0 - root)/(1.0 + root)


def check_the_maximum_and_where_it_occurs():
    """175 km/s at eta = 0.195, mass ratio 0.36."""
    value, eta = maximum_recoil()
    assert abs(value - 175.2) < 0.5, value
    assert abs(eta - 0.1951) < 5e-4, eta
    assert abs(mass_ratio(eta) - 0.362) < 0.005


def check_the_kick_vanishes_at_both_ends():
    """Equal mass and extreme mass ratio both give zero, which is why there is an
    interior maximum at all and why mass ratio selection is an escape route."""
    assert abs(recoil(0.25)) < 1e-9
    assert recoil(1e-4) < 1.0
    assert recoil(0.1951) > recoil(0.24)
    assert recoil(0.1951) > recoil(0.05)


def check_the_non_spinning_maximum_escapes_a_globular_cluster():
    """By 3.5, and a small nuclear cluster by 1.8."""
    value, _ = maximum_recoil()
    assert abs(value/ESCAPE_VELOCITIES["globular cluster"] - 3.50) < 0.02
    assert abs(value/ESCAPE_VELOCITIES["small nuclear cluster"] - 1.75) < 0.02
    assert value > ESCAPE_VELOCITIES["young cluster"]
    assert value < ESCAPE_VELOCITIES["nuclear star cluster"]
    assert value < ESCAPE_VELOCITIES["massive galaxy"]


def check_the_superkick_escapes_everything():
    """Thousands of km/s exceeds every environment in the table, including the last."""
    superkick = 3000.0
    for name, escape in ESCAPE_VELOCITIES.items():
        assert superkick > escape, name
    assert superkick/max(ESCAPE_VELOCITIES.values()) > 4.0


def check_retention_requires_masses_within_sixteen_percent():
    """Solving recoil(eta) = 50 km/s gives the mass ratio a globular cluster can keep.

    It is 0.84, so the two black holes must be within 16 percent of each other in
    mass with zero spin.  That is a far narrower window than "near-equal helps", and
    it is the quantitative form of the escape route.
    """
    from scipy.optimize import brentq
    threshold = brentq(lambda e: recoil(e) - ESCAPE_VELOCITIES["globular cluster"],
                       0.2, 0.2499999)
    assert abs(mass_ratio(threshold) - 0.838) < 0.005, mass_ratio(threshold)
    assert recoil(0.25) == 0.0
    assert recoil(0.249) < ESCAPE_VELOCITIES["globular cluster"]
    assert recoil(0.245) > ESCAPE_VELOCITIES["globular cluster"]
    # a nuclear star cluster retains almost everything non-spinning instead
    assert recoil(0.1951) < ESCAPE_VELOCITIES["nuclear star cluster"]


run([("derived     the maximum non-spinning recoil is 175 km/s at q = 0.36",
      check_the_maximum_and_where_it_occurs),
     ("derived     the kick vanishes at equal and extreme mass ratio",
      check_the_kick_vanishes_at_both_ends),
     ("derived     it escapes a globular cluster by 3.5",
      check_the_non_spinning_maximum_escapes_a_globular_cluster),
     ("layer 03    the superkick escapes every environment listed",
      check_the_superkick_escapes_everything),
     ("derived     a globular cluster retains only masses within 16 percent",
      check_retention_requires_masses_within_sixteen_percent)])
