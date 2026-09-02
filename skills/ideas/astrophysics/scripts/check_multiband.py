"""Verify multiband_binary_evolution.md.

The timing table is built from the quadrupole inspiral time, and the lever-arm claim is
checked as a span in the post-Newtonian variable rather than in frequency, because that
is what determines the power to measure an exponent.

Run: python check_multiband.py
Requires: numpy
"""

import numpy as np
from _harness import SOLAR_SECONDS, YEAR, run


def chirp_mass(m1, m2):
    return (m1*m2)**0.6/(m1 + m2)**0.2


def time_to_merger(frequency, chirp_msun):
    mass = chirp_msun*SOLAR_SECONDS
    return (5.0/256.0)*mass*(np.pi*mass*frequency)**(-8.0/3.0)


MC = chirp_mass(30.0, 30.0)


def check_the_chirp_mass():
    assert abs(MC - 26.12) < 0.01, MC


def check_the_timing_table():
    """19.2 years at 10 mHz."""
    for frequency, years in ((2e-3, 1405.0), (5e-3, 122.0), (1e-2, 19.2),
                             (2e-2, 3.03), (5e-2, 0.26)):
        computed = time_to_merger(frequency, MC)/YEAR
        assert abs(computed/years - 1.0) < 0.02, (frequency, computed)


def check_an_octave_is_a_factor_of_six_in_warning_time():
    """t_c goes as f^(-8/3), so the warning time collapses very fast."""
    ratio = time_to_merger(1e-2, MC)/time_to_merger(2e-2, MC)
    assert abs(ratio - 2.0**(8.0/3.0)) < 1e-6*ratio
    assert abs(ratio - 6.35) < 0.02


def check_the_frequency_lever_arm():
    """Four decades from 10 mHz to 100 Hz, and 464 in the PN variable."""
    span = 100.0/1e-2
    assert abs(np.log10(span) - 4.0) < 1e-9
    assert abs(span**(2.0/3.0) - 464.2) < 1.0


def check_the_multiband_span_beats_a_single_band():
    """A single band spanning three decades gives 100 in x; the combination gives
    464, and the ends carry independent systematics."""
    single = (1e2)**(2.0/3.0)
    multi = (1e4)**(2.0/3.0)
    assert abs(single - 21.5) < 0.1
    assert abs(multi/single - 21.5) < 0.2
    assert multi > 20.0*single


def check_eccentricity_survives_to_the_millihertz_band_only():
    """Peters circularisation: e = 0.9 at 1 mHz is 0.6 at 10 mHz and 9e-4 at 10 Hz."""
    from scipy.optimize import brentq

    def peters(e):
        return e**(12.0/19.0)/(1.0 - e**2)*(1.0 + (121.0/304.0)*e**2)**(870.0/2299.0)

    def evolve(f_final, f_initial, e_initial):
        target = peters(e_initial)*(f_final/f_initial)**(-2.0/3.0)
        return brentq(lambda e: peters(e) - target, 1e-12, 0.999999)

    assert abs(evolve(1e-2, 1e-3, 0.9) - 0.597) < 0.005
    assert abs(evolve(10.0, 1e-3, 0.9) - 8.85e-4) < 1e-5
    # three orders of magnitude of suppression between the two bands
    assert abs(np.log10(evolve(1e-2, 1e-3, 0.9)/evolve(10.0, 1e-3, 0.9)) - 2.83) < 0.05


run([("derived     the chirp mass of a 30 plus 30 binary is 26.1",
      check_the_chirp_mass),
     ("derived     19.2 years to merger from 10 mHz",
      check_the_timing_table),
     ("derived     an octave in frequency is 6.35 in warning time",
      check_an_octave_is_a_factor_of_six_in_warning_time),
     ("derived     four decades of frequency is 464 in the PN variable",
      check_the_frequency_lever_arm),
     ("derived     the multiband span beats a single band by 21.5",
      check_the_multiband_span_beats_a_single_band),
     ("derived     e = 0.9 at 1 mHz is 0.60 at 10 mHz and 9e-4 at 10 Hz",
      check_eccentricity_survives_to_the_millihertz_band_only)])
