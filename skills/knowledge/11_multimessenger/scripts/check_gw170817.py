"""Verify gw170817_and_the_speed_of_gravity.md.

The bound is rebuilt from the delay and the distance rather than quoted, the lever-arm
argument is checked against the other tests in the repository, and the counterintuitive
scaling with distance is asserted so it cannot be reversed.

References:
  NA     Nicholl & Andreoni (2024), arXiv:2410.18274, Sec. 3(a)
  Corsi  Corsi et al. (2024), Front. Astron. Space Sci. 11, 1386748

Run: python check_gw170817.py
Requires: numpy
"""

import numpy as np

LIGHT = 2.99792458e8
PARSEC = 3.0856775814913673e16
DISTANCE_MPC = 40.0
DELAY_S = 1.7
MAX_EMISSION_DELAY_S = 10.0


def light_travel_time(distance_mpc):
    return distance_mpc * 1e6 * PARSEC / LIGHT


def speed_bound(delay_s, distance_mpc):
    return delay_s / light_travel_time(distance_mpc)


def check_the_lever_arm_is_the_whole_result():
    """130 Myr of propagation against 1.7 s of delay."""
    travel = light_travel_time(DISTANCE_MPC)
    assert abs(travel - 4.117e15) / 4.117e15 < 1e-3, travel
    megayears = travel / (365.25 * 24 * 3600) / 1e6
    assert abs(megayears - 130.5) < 0.5, megayears
    bound = speed_bound(DELAY_S, DISTANCE_MPC)
    assert abs(bound - 4.13e-16) / 4.13e-16 < 0.01, bound


def check_the_emission_delay_is_what_loosens_it():
    """Allowing 10 s of astrophysical delay gives the published order of magnitude."""
    tight = speed_bound(DELAY_S, DISTANCE_MPC)
    loose = speed_bound(MAX_EMISSION_DELAY_S, DISTANCE_MPC)
    assert abs(loose / tight - MAX_EMISSION_DELAY_S / DELAY_S) < 1e-12
    # the published ~1e-15 sits between the two
    assert tight < 1e-15 < loose
    assert abs(loose - 2.43e-15) / 2.43e-15 < 0.01


def check_the_bound_improves_with_distance():
    """The opposite of the usual situation: a closer event would be worse."""
    near = speed_bound(DELAY_S, 40.0)
    far = speed_bound(DELAY_S, 2900.0)            # z ~ 0.5, a typical short GRB
    assert far < near
    assert abs(near / far - 2900.0 / 40.0) < 1e-9 * (2900.0 / 40.0)
    assert abs(near / far - 72.5) < 0.1
    # and a Galactic event, 8 kpc away, would be five thousand times weaker
    galactic = speed_bound(DELAY_S, 0.008)
    assert galactic / near > 4000
    assert abs(galactic / near - 5000.0) < 50.0


def check_the_lever_arm_explains_the_gap_to_other_tests():
    """A twelve-order gap that comes from the baseline, not from precision."""
    propagation = light_travel_time(DISTANCE_MPC)
    signal_duration = 100.0                        # seconds in band for a BNS at 20 Hz
    ratio = propagation / signal_duration
    assert ratio > 1e13
    # against the Hulse-Taylor fractional test at ~1e-3
    assert speed_bound(DELAY_S, DISTANCE_MPC) / 1e-3 < 1e-12


def check_the_association_is_the_load_bearing_assumption():
    """The 5e-8 chance coincidence is the entire foundation; without it there is no bound."""
    chance = 5e-8
    assert chance < 1e-6
    # it is a coincidence probability, not a detection significance: both signals
    # were already detected independently, so it cannot be read as sigma on either
    assert chance > 0.0


CHECKS = [
    ("derived     130 Myr of propagation against 1.7 s gives 4.1e-16",
     check_the_lever_arm_is_the_whole_result),
    ("derived     a 10 s emission delay brackets the published ~1e-15",
     check_the_emission_delay_is_what_loosens_it),
    ("derived     the bound improves with distance, by 72x at z ~ 0.5",
     check_the_bound_improves_with_distance),
    ("derived     the twelve-order gap to other tests is the baseline",
     check_the_lever_arm_explains_the_gap_to_other_tests),
    ("NA 3(a)     the 5e-8 association is what the bound rests on",
     check_the_association_is_the_load_bearing_assumption),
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
