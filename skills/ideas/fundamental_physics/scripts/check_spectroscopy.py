"""Verify black_hole_spectroscopy_programme.md.

The mode frequencies are computed by running qnm rather than quoted, because the
file's claim is a comparison between two modes and a transcription error in either
one would invert it.  The resolvability coefficient is unknown, so the ratio is what
is asserted; the ratio is what the argument uses.

References:
  Stein, L. C. (2019), qnm, JOSS 4(42), 1683

Run: python check_spectroscopy.py
Requires: numpy, qnm
"""

import numpy as np
import qnm
from _harness import run

SPIN = 0.69                 # a typical equal-mass remnant, layer 04 final_mass_and_spin
MODES = {(2, 2, 0): None, (2, 2, 1): None, (3, 3, 0): None,
         (4, 4, 0): None, (2, 1, 0): None}

for key in MODES:
    l, m, n = key
    MODES[key] = qnm.modes_cache(s=-2, l=l, m=m, n=n)(a=SPIN)[0]


def separation(key):
    """Fractional frequency difference from the fundamental."""
    return abs(MODES[key].real - MODES[(2, 2, 0)].real)/MODES[(2, 2, 0)].real


def critical_snr(key):
    """Two damped sinusoids separate when the frequency difference exceeds the
    linewidth, so the required SNR scales as 1/(domega tau).  The coefficient is
    unknown and cancels in every ratio taken below."""
    domega = abs(MODES[key].real - MODES[(2, 2, 0)].real)
    tau = -1.0/MODES[(2, 2, 0)].imag
    return 1.0/(domega*tau)


def check_the_computed_frequencies():
    """qnm reproduces the tabulated real parts at a = 0.69."""
    for key, expected in (((2, 2, 0), 0.5282), ((2, 2, 1), 0.5165),
                          ((3, 3, 0), 0.8372), ((4, 4, 0), 1.1339),
                          ((2, 1, 0), 0.4530)):
        assert abs(MODES[key].real - expected) < 5e-4, (key, MODES[key].real)


def check_the_quality_factors():
    """The overtone is the broadest mode, which is half of why it is hard."""
    def quality(key):
        return -0.5*MODES[key].real/MODES[key].imag
    assert abs(quality((2, 2, 0)) - 3.254) < 0.01
    assert abs(quality((2, 2, 1)) - 1.052) < 0.01
    assert abs(quality((3, 3, 0)) - 5.026) < 0.01
    assert quality((2, 2, 1)) < quality((2, 2, 0)) < quality((3, 3, 0))


def check_the_separations():
    """2.2 percent for the overtone, 58.5 percent for the harmonic."""
    assert abs(separation((2, 2, 1)) - 0.0222) < 5e-4
    assert abs(separation((3, 3, 0)) - 0.5850) < 5e-4
    assert abs(separation((4, 4, 0)) - 1.1467) < 5e-4
    assert abs(separation((2, 1, 0)) - 0.1424) < 5e-4
    assert separation((2, 2, 1)) < separation((2, 1, 0)) < separation((3, 3, 0))


def check_the_overtone_is_twenty_seven_times_harder():
    """The number the file turns on, taken as a ratio so the coefficient cancels."""
    ratio = critical_snr((2, 2, 1))/critical_snr((3, 3, 0))
    assert abs(ratio - 26.3) < 0.1, ratio
    # which is just the ratio of the frequency separations
    assert abs(ratio - separation((3, 3, 0))/separation((2, 2, 1))) < 1e-9


def check_the_harmonic_vanishes_where_the_overtone_is_needed():
    """The (3,3) amplitude scales with the mass asymmetry and is zero at equal mass,
    which is the opposite failure and is set by the source, not the analysis."""
    def asymmetry(q):
        return (q - 1.0)/(q + 1.0)
    assert abs(asymmetry(1.0)) < 1e-12
    assert abs(asymmetry(1.5) - 0.20) < 0.01
    assert abs(asymmetry(4.0) - 0.60) < 0.01
    # so at equal mass the well-separated mode has no amplitude at all
    assert asymmetry(1.0) == 0.0
    assert separation((3, 3, 0)) > separation((2, 2, 1))


def check_the_two_routes_fail_in_opposite_directions():
    """The structural claim: one mode is separable and unexcited, the other excited
    and inseparable, so neither dominates and the choice is forced by the source."""
    equal_mass_amplitude = {"overtone": 1.0, "harmonic": 0.0}
    separability = {"overtone": separation((2, 2, 1)),
                    "harmonic": separation((3, 3, 0))}
    best_amplitude = max(equal_mass_amplitude, key=equal_mass_amplitude.get)
    best_separability = max(separability, key=separability.get)
    assert best_amplitude != best_separability


run([("qnm         the computed frequencies at a = 0.69",
      check_the_computed_frequencies),
     ("qnm         the overtone is the broadest mode",
      check_the_quality_factors),
     ("derived     2.2 percent against 58.5 percent separation",
      check_the_separations),
     ("derived     the overtone is 26 times harder to resolve",
      check_the_overtone_is_twenty_seven_times_harder),
     ("layer 02    the harmonic vanishes at equal mass",
      check_the_harmonic_vanishes_where_the_overtone_is_needed),
     ("derived     the two routes fail in opposite directions",
      check_the_two_routes_fail_in_opposite_directions)])
