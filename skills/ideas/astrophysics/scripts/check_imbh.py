"""Verify intermediate_mass_black_holes.md.

Two results are rebuilt.  The merger frequency of an intermediate-mass binary is
computed from the innermost stable circular orbit rather than quoted, so its landing in
the unobserved band is a consequence rather than an assertion.  And the white dwarf
disruption limit is obtained by evaluating layer 11's tidal condition at a white
dwarf's compactness, with the neutron star case recomputed alongside it to confirm the
same expression reproduces the number that file already carries.

References:
  BBC   Bellovary, Brooks, Colpi et al. (2019), arXiv:1903.08144
  EGS   Eracleous, Gezari, Sesana et al. (2019), arXiv:1902.06612

Run: python check_imbh.py
Requires: numpy
"""

import numpy as np
from _harness import SOLAR_SECONDS, run

TIDAL_COEFFICIENT = 2.42        # layer 11, what_emits_light_and_what_does_not.md
R_ISCO = 6.0
KM_PER_SOLAR_MASS = 1.4766      # GM_sun/c^2 in km


def f_isco(total_mass_msun):
    """Gravitational-wave frequency at the Schwarzschild innermost stable orbit."""
    return 1.0/(6.0**1.5*np.pi*total_mass_msun*SOLAR_SECONDS)


def compactness(mass_msun, radius_km):
    return mass_msun*KM_PER_SOLAR_MASS/radius_km


def maximum_mass_ratio(mass_msun, radius_km):
    """Layer 11: disruption outside the ISCO needs q < (C_t/(C r_ISCO))^(3/2)."""
    return (TIDAL_COEFFICIENT/(compactness(mass_msun, radius_km)*R_ISCO))**1.5


def check_the_isco_frequency_formula():
    """4397 Hz for one solar mass, which anchors the whole table."""
    assert abs(f_isco(1.0) - 4397.0) < 5.0, f_isco(1.0)


def check_intermediate_masses_land_in_the_unobserved_band():
    """1e3 and 1e4 solar masses merge at 4.4 and 0.44 Hz."""
    for mass, frequency in ((1e2, 43.97), (1e3, 4.397), (1e4, 0.4397), (1e5, 0.04397)):
        assert abs(f_isco(mass)/frequency - 1.0) < 0.01, mass
    ground_low, lisa_high = 10.0, 0.1
    assert f_isco(1e2) > ground_low                 # reachable from the ground
    assert f_isco(1e5) < lisa_high                  # reachable by LISA
    assert lisa_high < f_isco(1e4) < f_isco(1e3) < ground_low   # neither


def check_the_gap_spans_two_decades_in_mass():
    """The unobserved band 0.1 to 10 Hz corresponds to 1e3 to 1e5 solar masses."""
    low = 1.0/(6.0**1.5*np.pi*10.0*SOLAR_SECONDS)
    high = 1.0/(6.0**1.5*np.pi*0.1*SOLAR_SECONDS)
    assert abs(np.log10(high/low) - 2.0) < 1e-9
    assert abs(low - 439.7) < 1.0
    assert abs(high - 4.397e4) < 100.0


def check_the_tidal_expression_reproduces_the_neutron_star_case():
    """Layer 11 gives q_max = 3.58 for a 1.4 solar mass, 12 km neutron star.  The same
    expression must return it before being trusted at a white dwarf's compactness."""
    q_max = maximum_mass_ratio(1.4, 12.0)
    assert abs(q_max - 3.58) < 0.02, q_max
    assert abs(compactness(1.4, 12.0) - 0.1723) < 0.001


def check_a_white_dwarf_is_disrupted_only_by_an_intermediate_mass_hole():
    """1.8e5 solar masses for a 0.6 solar mass, 1e4 km white dwarf."""
    q_max = maximum_mass_ratio(0.6, 1e4)
    limit = q_max*0.6
    assert abs(q_max - 3.07e5) < 5e3, q_max
    assert abs(limit - 1.84e5) < 3e3, limit
    # a heavier white dwarf is more compact, so the limit falls
    heavier = maximum_mass_ratio(1.0, 5.5e3)*1.0
    assert heavier < limit
    assert abs(heavier - 5.8e4) < 2e3, heavier
    # and the limit sits below the massive black hole range, which is the selectivity
    assert limit < 1e6


def check_the_boson_mass_coincidence_is_the_same_mass_range():
    """The superradiance file's unreached range corresponds to 1e2 to 1e5 solar masses,
    which is this file's range, because mu goes as 1/M."""
    hbar, c, G, msun, ev = 1.0545718e-34, 2.99792458e8, 6.674e-11, 1.98892e30, 1.602176634e-19
    mu = lambda m: hbar*c**3/(G*m*msun)/ev
    assert abs(mu(1e2)/1.34e-12 - 1.0) < 0.02
    assert abs(mu(1e5)/1.34e-15 - 1.0) < 0.02
    assert abs(np.log10(1e5/1e2) - 3.0) < 1e-9


run([("derived     f_ISCO is 4397 Hz at one solar mass",
      check_the_isco_frequency_formula),
     ("derived     1e3 and 1e4 solar masses merge where nothing observes",
      check_intermediate_masses_land_in_the_unobserved_band),
     ("derived     the 0.1 to 10 Hz gap is two decades in mass",
      check_the_gap_spans_two_decades_in_mass),
     ("layer 11    the tidal expression reproduces the neutron star q_max of 3.58",
      check_the_tidal_expression_reproduces_the_neutron_star_case),
     ("derived     a white dwarf is disrupted only below 1.8e5 solar masses",
      check_a_white_dwarf_is_disrupted_only_by_an_intermediate_mass_hole),
     ("derived     the superradiance gap is the same mass range",
      check_the_boson_mass_coincidence_is_the_same_mass_range)])
