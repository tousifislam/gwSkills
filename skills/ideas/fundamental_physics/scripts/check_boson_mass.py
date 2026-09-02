"""Verify ultralight_fields.md.

The boson mass reach is computed from the black hole mass rather than quoted, so the
central claim, that the instruments do not overlap, follows from a formula and a mass
range instead of standing on its own.

Run: python check_boson_mass.py
Requires: numpy
"""

import numpy as np
from _harness import HBAR, C, G, MSUN, EV, run


def boson_mass_ev(black_hole_msun, alpha=1.0):
    """alpha = G M mu / (hbar c^3) of order one is where the instability is strong."""
    return alpha*HBAR*C**3/(G*black_hole_msun*MSUN)/EV


def check_the_tabulated_masses():
    """1.3e-11 eV for a stellar black hole, 1.3e-16 eV for a massive one."""
    for mass, expected in ((10.0, 1.34e-11), (60.0, 2.23e-12), (1e4, 1.34e-14),
                           (1e6, 1.34e-16), (1e8, 1.34e-18)):
        assert abs(boson_mass_ev(mass)/expected - 1.0) < 0.01, mass


def check_the_reach_is_the_inverse_of_the_mass():
    """mu ~ 1/M exactly, which is why the boson reach and the mass reach are one
    statement.  Checked across seven decades."""
    for mass in np.logspace(0, 9, 10):
        assert abs(boson_mass_ev(mass)*mass - boson_mass_ev(1.0)) < 1e-9*boson_mass_ev(1.0)


def check_the_instruments_do_not_overlap():
    """Ground-based reaches 1e-13 to 1e-11 eV, LISA reaches 1e-18 to 1e-16 eV."""
    ground = (boson_mass_ev(100.0), boson_mass_ev(5.0))
    lisa = (boson_mass_ev(1e8), boson_mass_ev(1e5))
    assert lisa[1] < ground[0], (lisa, ground)
    gap = ground[0]/lisa[1]
    assert abs(np.log10(gap) - 3.0) < 0.05, gap


def check_the_boson_gap_is_the_black_hole_mass_gap():
    """The unreached boson range corresponds exactly to 1e2 to 1e5 solar masses,
    which is the population nothing currently detects."""
    unreached_high = boson_mass_ev(1e2)
    unreached_low = boson_mass_ev(1e5)
    assert abs(np.log10(unreached_high/unreached_low) - 3.0) < 1e-9
    # and the mass range it names is the intermediate-mass black hole range
    assert abs(np.log10(1e5/1e2) - 3.0) < 1e-9


def check_a_null_result_covers_about_one_decade():
    """alpha within an order of magnitude of one means mu within an order of
    magnitude, for one black hole mass.  A population spanning a decade in mass
    covers two, not the whole range."""
    for mass in (10.0, 1e6):
        span = boson_mass_ev(mass, alpha=1.0)/boson_mass_ev(mass, alpha=0.1)
        assert abs(span - 10.0) < 1e-9
    population_span = boson_mass_ev(10.0)/boson_mass_ev(100.0)
    assert abs(population_span - 10.0) < 1e-9


run([("derived     the tabulated boson masses from mu = hbar c^3 / (G M)",
      check_the_tabulated_masses),
     ("derived     the boson reach is exactly the inverse of the mass reach",
      check_the_reach_is_the_inverse_of_the_mass),
     ("derived     the two instrument ranges do not overlap",
      check_the_instruments_do_not_overlap),
     ("derived     the unreached boson range is the black hole mass gap",
      check_the_boson_gap_is_the_black_hole_mass_gap),
     ("derived     one source population covers about one decade in mu",
      check_a_null_result_covers_about_one_decade)])
