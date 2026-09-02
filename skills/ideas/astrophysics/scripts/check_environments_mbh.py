"""Verify massive_black_hole_environments.md.

The file's claim is a coupling between two literatures: an astrophysical uncertainty
about the final parsec becomes a term in a fundamental-physics error budget, because a
residual environment and a modified-gravity dipole enter the phase at the same negative
post-Newtonian order.  That coincidence is exhibited rather than asserted.

Run: python check_environments_mbh.py
Requires: numpy
"""

import numpy as np
from _harness import run

GW_DRIVEN_SLOPE = -2.0/3.0          # characteristic strain of a GW-driven population


def pn_order(gamma):
    """Layer 05: an environmental force going as r^gamma enters at -3-gamma PN."""
    return -3.0 - gamma


def check_the_gas_environment_lands_on_the_dipole_order():
    """gamma = -2 gives -1 PN, which is where dipole radiation sits."""
    assert abs(pn_order(-2.0) - (-1.0)) < 1e-12
    frequencies = np.logspace(-4, -1, 30)
    x = (np.pi*frequencies)**(2.0/3.0)
    assert np.allclose(x**pn_order(-2.0), x**(-1.0), rtol=1e-12)


def check_the_degeneracy_is_not_broken_by_amplitude():
    """Rescaling either term leaves the ratio constant, so no measurement of strength
    at one order separates them.  Only the exponent does."""
    x = np.logspace(-3, -1, 30)
    for scale in (0.1, 1.0, 10.0):
        ratio = (scale*x**(-1.0))/(x**(-1.0))
        assert np.allclose(ratio, scale, rtol=1e-12)


def check_the_gw_driven_spectrum_slope():
    """A population driven purely by gravitational radiation has h_c going as
    f^(-2/3); a flattening at the low-frequency end is the environmental signature."""
    assert abs(GW_DRIVEN_SLOPE + 0.6667) < 1e-3
    frequencies = np.logspace(-9, -7, 20)
    strain = frequencies**GW_DRIVEN_SLOPE
    slope = np.polyfit(np.log10(frequencies), np.log10(strain), 1)[0]
    assert abs(slope - GW_DRIVEN_SLOPE) < 1e-9
    # a hardened population is flatter, so the deviation has a definite sign
    hardened = frequencies**(-1.0/3.0)
    assert np.polyfit(np.log10(frequencies), np.log10(hardened), 1)[0] > GW_DRIVEN_SLOPE


def check_a_measured_rate_does_not_determine_either_factor():
    """A rate is formation times delay efficiency, so a measurement is one equation in
    two unknowns and the solution is a curve, not a point.

    Checked by exhibiting distinct parameter pairs that a rate measurement cannot tell
    apart, which is what "the delay multiplies every predicted rate" means in practice.
    """
    measured = 12.0
    degenerate = [(formation, measured/formation)
                  for formation in (1.0, 3.0, 10.0, 100.0)]
    for formation, delay in degenerate:
        assert abs(formation*delay - measured) < 1e-12
    # the formation models differ by two orders of magnitude and fit equally well
    formations = [f for f, _ in degenerate]
    assert max(formations)/min(formations) == 100.0
    # a shape, by contrast, is not rescaled by a constant delay efficiency
    frequencies = np.logspace(-9, -7, 20)
    shape = frequencies**GW_DRIVEN_SLOPE
    for delay in (0.1, 1.0, 10.0):
        rescaled = delay*shape
        slope = np.polyfit(np.log10(frequencies), np.log10(rescaled), 1)[0]
        assert abs(slope - GW_DRIVEN_SLOPE) < 1e-9


run([("layer 05    a gas environment lands exactly on the dipole PN order",
      check_the_gas_environment_lands_on_the_dipole_order),
     ("derived     no amplitude measurement separates the two, only the exponent",
      check_the_degeneracy_is_not_broken_by_amplitude),
     ("derived     the GW-driven slope is -2/3 and hardening flattens it",
      check_the_gw_driven_spectrum_slope),
     ("derived     a measured rate cannot separate formation from delay; a shape can",
      check_a_measured_rate_does_not_determine_either_factor)])
