"""Verify burst_sources_and_the_energy_distance_wall.md.

The energy-distance relation is derived from the Isaacson flux rather than quoted, and
the frequency penalty is integrated against an analytic noise curve, so the review's
"Galactic detection distances" is reproduced from its own quoted sensitivity.

References:
  PL     Powell & Lasky (2025), PASA DAWES review, arXiv:2410.12105, Secs. 2, 11
  Ajith  Ajith (2011), arXiv:1107.1267, Eq. (4.7), analytic aLIGO fit

Run: python check_bursts.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

LIGHT = 2.99792458e8
NEWTON = 6.67430e-11
SOLAR = 1.98892e30
PARSEC = 3.0856775814913673e16

QUOTED_ENERGY = 1e-10          # Msun c^2, PL Sec. 11
QUOTED_DISTANCE_KPC = 10.0
QUOTED_FREQUENCY = 70.0


def analytic_aligo(frequency):
    """Zero-detuned high-power fit, Ajith Eq. (4.7)."""
    scaled = frequency / 245.4
    return 1e-48 * (0.0152 * scaled ** -4 + 0.2935 * scaled ** 2.25
                    + 2.7951 * scaled ** 1.5 - 6.5080 * scaled ** 0.75 + 17.7622)


def check_the_energy_relation_follows_from_the_isaacson_flux():
    """E = 4 pi D^2 Int F dt collapses to (pi^2 c^3 / G) D^2 f^2 hrss^2."""
    light, newton, distance, frequency, rss = sp.symbols(
        "c G D f h_rss", positive=True)
    flux = light ** 3 / (16 * sp.pi * newton)
    energy = 4 * sp.pi * distance ** 2 * flux * (2 * sp.pi * frequency) ** 2 * rss ** 2
    target = sp.pi ** 2 * light ** 3 / newton * distance ** 2 * frequency ** 2 * rss ** 2
    assert sp.simplify(energy - target) == 0
    # the f^2 is the term that does the damage, and it is not optional
    assert sp.degree(sp.Poly(sp.simplify(energy), frequency)) == 2


def strain_from_energy(energy_msun, distance_kpc, frequency):
    energy = energy_msun * SOLAR * LIGHT ** 2
    distance = distance_kpc * 1e3 * PARSEC
    return np.sqrt(energy * NEWTON
                   / (np.pi ** 2 * LIGHT ** 3 * distance ** 2 * frequency ** 2))


def check_the_quoted_sensitivity_inverts_to_a_sensible_strain():
    """PL's 1e-10 Msun c^2 at 10 kpc and 70 Hz is a 1e-22 strain."""
    rss = strain_from_energy(QUOTED_ENERGY, QUOTED_DISTANCE_KPC, QUOTED_FREQUENCY)
    assert abs(rss - 9.81e-23) / 9.81e-23 < 0.01, rss
    # and the scaling is the one the formula demands
    assert abs(strain_from_energy(4 * QUOTED_ENERGY, QUOTED_DISTANCE_KPC,
                                  QUOTED_FREQUENCY) / rss - 2.0) < 1e-9
    assert abs(strain_from_energy(QUOTED_ENERGY, 2 * QUOTED_DISTANCE_KPC,
                                  QUOTED_FREQUENCY) / rss - 0.5) < 1e-9


def energy_penalty(frequency):
    """Both penalties: the noise floor, and the f^2 in the energy."""
    noise = np.sqrt(analytic_aligo(frequency) / analytic_aligo(QUOTED_FREQUENCY))
    return noise ** 2 * (frequency / QUOTED_FREQUENCY) ** 2


def check_the_frequency_penalty_is_a_factor_of_a_hundred():
    """The advertised sensitivity is not where any burst source emits."""
    assert abs(energy_penalty(QUOTED_FREQUENCY) - 1.0) < 1e-9
    assert abs(energy_penalty(700.0) - 112.0) < 2.0
    assert abs(energy_penalty(2500.0) - 8945.0) < 60.0
    # the f^2 term dominates the noise term across the band of interest
    for frequency in (200.0, 500.0, 700.0, 1000.0):
        noise_only = analytic_aligo(frequency) / analytic_aligo(QUOTED_FREQUENCY)
        assert (frequency / QUOTED_FREQUENCY) ** 2 > noise_only


def reach_kpc(energy_msun, frequency):
    threshold_at_10kpc = QUOTED_ENERGY * energy_penalty(frequency)
    return QUOTED_DISTANCE_KPC * np.sqrt(energy_msun / threshold_at_10kpc)


def check_a_galactic_centre_supernova_is_below_threshold():
    """PL's 'Galactic detection distances' follows, after a factor of 112."""
    neutrino_driven = reach_kpc(1e-9, 700.0)
    assert abs(neutrino_driven - 3.0) < 0.2, neutrino_driven
    assert neutrino_driven < 8.0                      # the Galactic centre
    magneto_rotational = reach_kpc(1e-8, 700.0)
    assert abs(magneto_rotational - 9.5) < 0.5
    assert magneto_rotational > neutrino_driven
    # taking the advertised 70 Hz number at face value would have given 10 kpc
    naive = QUOTED_DISTANCE_KPC * np.sqrt(1e-9 / QUOTED_ENERGY)
    assert naive > 8.0
    assert naive / neutrino_driven > 9.0


def check_the_post_merger_signal_is_far_shorter_ranged_than_its_own_inspiral():
    """A detected merger is a thousand times too far for its own remnant."""
    remnant = reach_kpc(1e-5, 2500.0)
    assert abs(remnant - 33.0) < 3.0
    gw170817_distance_kpc = 40.0 * 1e3
    assert gw170817_distance_kpc / remnant > 1000


def check_the_energy_gap_is_the_whole_story():
    """Ten orders in energy, five in distance, fourteen in volume."""
    ratio = 3.0 / 1e-9
    assert abs(np.log10(ratio) - 9.48) < 0.01
    assert abs(np.sqrt(ratio) / 5.48e4 - 1.0) < 0.01
    assert abs(np.log10(ratio ** 1.5) - 14.2) < 0.05
    # no search improvement is worth a factor of 1e14 in volume
    assert ratio ** 1.5 > 1e13


CHECKS = [
    ("derived     E = (pi^2 c^3/G) D^2 f^2 hrss^2 from the Isaacson flux",
     check_the_energy_relation_follows_from_the_isaacson_flux),
    ("PL 11       1e-10 Msun c^2 at 10 kpc, 70 Hz is hrss = 9.8e-23",
     check_the_quoted_sensitivity_inverts_to_a_sensible_strain),
    ("derived     the same search is 112 times worse at 700 Hz",
     check_the_frequency_penalty_is_a_factor_of_a_hundred),
    ("derived     a neutrino-driven supernova reaches 3 kpc, not 8",
     check_a_galactic_centre_supernova_is_below_threshold),
    ("derived     a merger is 1000 times too far for its own post-merger signal",
     check_the_post_merger_signal_is_far_shorter_ranged_than_its_own_inspiral),
    ("derived     1e9 in energy is 1e14 in accessible volume",
     check_the_energy_gap_is_the_whole_story),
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
