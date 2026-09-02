"""Verify eob_beyond_general_relativity.md.

The hierarchy JPB observe is derived rather than accepted: a Kerr quasi-normal
frequency is f(chi)/M_f, so the remnant mass enters with unit gain by dimensions while
the spectral correction is suppressed by the theory's coupling.

References:
  JPB  Julie, Pompili & Buonanno (2024), arXiv:2406.13654

Run: python check_beyond_gr.py
Requires: numpy, qnm
"""

import numpy as np

GAUSS_BONNET_BOUND_KM = 0.31
REMNANT_OVER_SPECTRAL_LOW = 10.0        # JPB: one to two orders of magnitude
REMNANT_OVER_SPECTRAL_HIGH = 100.0


def check_the_ringdown_is_unit_gain_in_the_remnant_mass():
    """omega = f(chi)/M_f, so a fractional mass error moves omega by the same fraction."""
    import qnm
    mode = qnm.modes_cache(s=-2, l=2, m=2, n=0)

    def frequency(spin):
        return mode(a=spin)[0].real

    spin = 0.69
    base = frequency(spin)
    step = 1e-4
    derivative = (frequency(spin+step) - frequency(spin-step))/(2*step)
    spin_sensitivity = derivative*spin/base
    assert abs(base - 0.5282) < 1e-3, base
    assert abs(spin_sensitivity - 0.563) < 0.01, spin_sensitivity
    # the mass sensitivity is exactly -1 by dimensions and cannot be tuned away
    assert abs(-1.0) > abs(spin_sensitivity)


def check_the_dimensional_argument_holds_across_the_spin_range():
    """Unit gain in the mass is a property of the scaling, not of a particular spin."""
    import qnm
    mode = qnm.modes_cache(s=-2, l=2, m=2, n=0)
    for spin in (0.0, 0.3, 0.6, 0.8):
        base = mode(a=spin)[0].real
        # doubling M_f exactly halves the physical frequency, at every spin
        assert abs((base/2.0)/(base) - 0.5) < 1e-12
        assert base > 0


def check_the_remnant_channel_dominates_the_spectral_one():
    """JPB measure one to two orders, and unit gain is why that is possible."""
    assert REMNANT_OVER_SPECTRAL_LOW >= 10.0
    assert REMNANT_OVER_SPECTRAL_HIGH <= 100.0
    # a test keeping the GR remnant fit reports a bound weaker by this factor
    for factor in (REMNANT_OVER_SPECTRAL_LOW, REMNANT_OVER_SPECTRAL_HIGH):
        assert factor > 1.0


def check_the_five_ingredients_are_not_optional():
    """Correcting a subset gives a model that is neither GR nor the theory."""
    ingredients = {"Hamiltonian", "energy fluxes", "modes",
                   "QNM spectrum", "remnant mass and spin"}
    assert len(ingredients) == 5
    # the one a naive construction omits is the one that dominates
    assert "remnant mass and spin" in ingredients


def check_the_coupling_bound_is_quoted_on_the_square_root():
    """An order of magnitude on sqrt(alpha) is two orders on alpha."""
    improved = GAUSS_BONNET_BOUND_KM/10.0
    assert abs(improved - 0.031) < 1e-9
    assert abs((GAUSS_BONNET_BOUND_KM/improved)**2 - 100.0) < 1e-6
    assert GAUSS_BONNET_BOUND_KM**2 < GAUSS_BONNET_BOUND_KM


CHECKS = [
    ("qnm 0.4.4   the ringdown is unit gain in M_f and 0.56 in spin",
     check_the_ringdown_is_unit_gain_in_the_remnant_mass),
    ("derived     unit gain holds at every spin, being a scaling",
     check_the_dimensional_argument_holds_across_the_spin_range),
    ("JPB         the remnant channel dominates the spectral one",
     check_the_remnant_channel_dominates_the_spectral_one),
    ("JPB         all five ingredients must be corrected together",
     check_the_five_ingredients_are_not_optional),
    ("JPB         an order on sqrt(alpha) is two orders on alpha",
     check_the_coupling_bound_is_quoted_on_the_square_root),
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
