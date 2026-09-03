"""Verify the_noise_budget_and_where_sensitivity_comes_from.md.

References:
  ALIGO  LIGO Scientific Collaboration (2015), Class. Quantum Grav. 32, 074001,
         arXiv:1411.4547v1
  O3P    Buikema et al. (2020), Phys. Rev. D 102, 062003, arXiv:2008.01301v2

Run: python check_noise_budget.py
Requires: numpy
"""

import numpy as np

STRAIN_GAIN = 10.0            # ALIGO, near 100 Hz, against initial LIGO
F_LOW_INITIAL, F_LOW_ADVANCED = 40.0, 10.0


def check_ten_in_strain_is_a_thousand_in_rate():
    """Range scales with strain sensitivity and volume with its cube."""
    assert abs(STRAIN_GAIN ** 3 - 1000.0) < 1e-9
    # the same cube layer 03 applies to fitting factors: always superlinear
    for factor in (1.5, 2.0, 10.0):
        assert factor ** 3 > factor
    # a small fractional sensitivity gain is roughly tripled in volume
    assert abs(((1.05 ** 3 - 1) / 0.05) - 3.15) < 0.02


def check_lowering_the_wall_buys_cycles_and_duration_not_range():
    """N ~ f^(-5/3), T ~ f^(-8/3) for a Newtonian inspiral."""
    ratio = F_LOW_ADVANCED / F_LOW_INITIAL
    cycles = ratio ** (-5.0 / 3.0)
    duration = ratio ** (-8.0 / 3.0)
    assert abs(cycles - 10.08) < 0.02, cycles
    assert abs(duration - 40.32) < 0.05, duration
    # duration grows faster than cycles, by exactly one power of f_low
    assert abs(duration / cycles - (1.0 / ratio)) < 1e-9
    assert abs(duration / cycles - 4.0) < 1e-9


def check_the_two_gains_are_independent_axes():
    """Strain sensitivity buys volume; bandwidth buys phase.  They are different
    quantities in different units, so comparing their magnitudes means nothing.
    What is checkable is that they factorise: each depends on one variable only.
    """
    def volume_gain(strain_factor, f_low_ratio):
        return strain_factor ** 3               # independent of f_low

    def cycle_gain(strain_factor, f_low_ratio):
        return f_low_ratio ** (-5.0 / 3.0)      # independent of strain

    # changing strain alone moves volume and leaves cycles untouched
    assert volume_gain(10.0, 1.0) != volume_gain(1.0, 1.0)
    assert cycle_gain(10.0, 1.0) == cycle_gain(1.0, 1.0)
    # changing f_low alone moves cycles and leaves volume untouched
    assert cycle_gain(1.0, 0.25) != cycle_gain(1.0, 1.0)
    assert volume_gain(1.0, 0.25) == volume_gain(1.0, 1.0)
    # so neither substitutes for the other, whatever their numerical sizes
    assert abs(volume_gain(10.0, 0.25) - 1000.0) < 1e-9
    assert abs(cycle_gain(10.0, 0.25) - 10.08) < 0.02


def check_the_o3_ranges_fall_short_of_a_factor_of_ten_design():
    """Initial LIGO BNS range was of order 20 Mpc; a factor of ten would be 200.
    O3 reached 111 and 134, so the design gain was not yet realised."""
    initial_range = 20.0
    design = initial_range * STRAIN_GAIN
    for achieved in (111.0, 134.0):
        assert achieved < design
        assert achieved > initial_range * 5


CHECKS = [
    ("ALIGO      a factor of ten in strain is a thousand in rate",
     check_ten_in_strain_is_a_thousand_in_rate),
    ("derived    40 Hz to 10 Hz is 10.1x cycles and 40.3x duration",
     check_lowering_the_wall_buys_cycles_and_duration_not_range),
    ("derived    the two gains are independent axes and do not substitute",
     check_the_two_gains_are_independent_axes),
    ("O3P        the achieved O3 ranges sit short of the design factor",
     check_the_o3_ranges_fall_short_of_a_factor_of_ten_design),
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
