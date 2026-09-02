"""Verify opacity_composition_and_the_kilonova_colour.md.

The effective temperature exponents are composed from the luminosity and photosphere
scalings rather than quoted, which is what establishes that the colour measures
composition, and the naive neutron-to-seed count is carried out so that its failure
against Table 4 is a number rather than an assertion.

References:
  Metzger  Metzger (2020), Living Rev. Relativ. 23, 1, arXiv:1910.01617,
           Sec. 3.2, Table 4, Eq. (18)

Run: python check_opacity.py
Requires: numpy
"""

import numpy as np

SOLAR_MASS_G = 1.98892e33
LIGHT_CM = 2.99792458e10
DAY = 86400.0
STEFAN_BOLTZMANN = 5.670374419e-5
WIEN_CM_K = 0.28977719
LANTHANIDE_ONSET = 140          # mass number at which lanthanides begin

# Metzger Table 4
TABLE_FOUR = {"red": dict(electron_fraction=0.2, max_mass_number=200, opacity=30.0),
              "blue_purple": dict(electron_fraction=0.30, max_mass_number=130,
                                  opacity=3.0),
              "blue": dict(electron_fraction=0.40, max_mass_number=100, opacity=1.0)}


def peak_time(mass_msun, velocity_c, opacity, beta=3.0):
    return np.sqrt(3*mass_msun*SOLAR_MASS_G*opacity
                   / (4*np.pi*beta*velocity_c*LIGHT_CM*LIGHT_CM))


def peak_luminosity(mass_msun, velocity_c, opacity, efficiency=0.5):
    time = peak_time(mass_msun, velocity_c, opacity)
    return mass_msun*SOLAR_MASS_G*2e10*efficiency*(time/DAY)**-1.3


def effective_temperature(mass_msun, velocity_c, opacity):
    """Metzger Eq. (18) with the photosphere at R = v t_peak."""
    radius = velocity_c*LIGHT_CM*peak_time(mass_msun, velocity_c, opacity)
    return (peak_luminosity(mass_msun, velocity_c, opacity)
            / (4*np.pi*STEFAN_BOLTZMANN*radius**2))**0.25


def check_the_colour_ordering_follows_from_the_opacity_alone():
    """Red, purple and blue at fixed mass and velocity."""
    temperatures = {name: effective_temperature(1e-2, 0.2, row["opacity"])
                    for name, row in TABLE_FOUR.items()}
    assert abs(temperatures["red"] - 1304) < 10, temperatures
    assert abs(temperatures["blue_purple"] - 3372) < 15, temperatures
    assert abs(temperatures["blue"] - 5305) < 15, temperatures
    assert temperatures["red"] < temperatures["blue_purple"] < temperatures["blue"]
    # and the Wien peaks land in the infrared and the optical respectively
    wavelengths = {name: WIEN_CM_K/value*1e7 for name, value in temperatures.items()}
    assert wavelengths["red"] > 1500
    assert 400 < wavelengths["blue"] < 750


def check_the_temperature_exponents_are_composed():
    """T^4 ~ L/R^2 gives -0.163, -0.088 and -0.413 for M, v and kappa."""
    expected = {"mass": (0.35 - 1)/4, "velocity": (0.65 - 1)/4,
                "opacity": (-0.65 - 1)/4}
    assert abs(expected["mass"] + 0.1625) < 1e-9
    assert abs(expected["velocity"] + 0.0875) < 1e-9
    assert abs(expected["opacity"] + 0.4125) < 1e-9
    base = effective_temperature(1e-2, 0.2, 3.0)
    for factor, key, kwargs in ((2.0, "mass", dict(mass_msun=2e-2, velocity_c=0.2,
                                                   opacity=3.0)),
                                (2.0, "velocity", dict(mass_msun=1e-2, velocity_c=0.4,
                                                       opacity=3.0)),
                                (2.0, "opacity", dict(mass_msun=1e-2, velocity_c=0.2,
                                                      opacity=6.0))):
        measured = np.log(effective_temperature(**kwargs)/base)/np.log(factor)
        assert abs(measured - expected[key]) < 1e-6, (key, measured)


def check_opacity_dominates_the_colour():
    """One order in opacity beats two in mass."""
    opacity_effect = 30.0**0.4125
    mass_effect = 100.0**0.1625
    velocity_effect = 3.0**0.0875
    assert abs(opacity_effect - 4.067) < 0.005
    assert abs(mass_effect - 2.11) < 0.01
    assert abs(velocity_effect - 1.10) < 0.01
    assert opacity_effect > mass_effect > velocity_effect
    # and the prediction reproduces the direct calculation to four figures
    direct = (effective_temperature(1e-2, 0.2, 1.0)
              / effective_temperature(1e-2, 0.2, 30.0))
    assert abs(direct - opacity_effect) < 1e-3, (direct, opacity_effect)


def check_the_middle_row_sits_on_the_lanthanide_edge():
    """A_max = 130 against an onset at 140, a margin of ten."""
    assert TABLE_FOUR["blue_purple"]["max_mass_number"] < LANTHANIDE_ONSET
    assert LANTHANIDE_ONSET - TABLE_FOUR["blue_purple"]["max_mass_number"] == 10
    assert TABLE_FOUR["red"]["max_mass_number"] > LANTHANIDE_ONSET
    assert LANTHANIDE_ONSET - TABLE_FOUR["blue"]["max_mass_number"] == 40
    # so the middle row's margin is a quarter of the bottom row's
    assert 10/40 == 0.25


def check_the_neutron_to_seed_count_overshoots():
    """An upper bound, because alpha-rich freeze-out is omitted."""
    seed_mass, seed_charge = 90, 34

    def counted(electron_fraction):
        return seed_mass + seed_charge*(1 - electron_fraction)/electron_fraction

    assert abs(counted(0.20) - 226) < 1, counted(0.20)
    assert abs(counted(0.30) - 169) < 1, counted(0.30)
    assert abs(counted(0.40) - 141) < 1, counted(0.40)
    # every row is overshot, and worst at high electron fraction
    for name, row in TABLE_FOUR.items():
        assert counted(row["electron_fraction"]) > row["max_mass_number"], name
    overshoot = {name: counted(row["electron_fraction"])/row["max_mass_number"]
                 for name, row in TABLE_FOUR.items()}
    assert overshoot["blue"] > overshoot["red"]
    assert abs(overshoot["blue"] - 1.41) < 0.02
    # and the count would wrongly predict lanthanides in the bluest row
    assert counted(0.40) > LANTHANIDE_ONSET


def check_a_kilonova_cannot_ionize_itself():
    """Three to four orders short of the bound-free wall."""
    own = peak_luminosity(1e-2, 0.2, 3.0)
    assert abs(own - 8.75e40)/8.75e40 < 0.02, own
    for required, floor in ((1e42, 10), (1e44, 1000), (1e45, 10000)):
        assert required/own > floor
    assert 1e45/own > 1e4
    # which is why the emission is centred in the optical and infrared


def check_the_disk_wind_appears_in_two_rows():
    """The colour is a clock on whether the remnant survived."""
    prompt_black_hole = TABLE_FOUR["red"]
    surviving_neutron_star = TABLE_FOUR["blue"]
    assert prompt_black_hole["opacity"] > surviving_neutron_star["opacity"]
    assert (prompt_black_hole["electron_fraction"]
            < surviving_neutron_star["electron_fraction"])
    # neutrino irradiation from a survivor raises Y_e, which lowers kappa
    assert abs(prompt_black_hole["opacity"]/surviving_neutron_star["opacity"] - 30.0) < 1e-9


CHECKS = [
    ("Metzger T4  the colour ordering follows from the opacity alone",
     check_the_colour_ordering_follows_from_the_opacity_alone),
    ("derived     T_eff exponents are -0.163, -0.088 and -0.413",
     check_the_temperature_exponents_are_composed),
    ("derived     one order in opacity beats two in ejecta mass",
     check_opacity_dominates_the_colour),
    ("Metzger T4  A_max = 130 against a lanthanide onset at 140",
     check_the_middle_row_sits_on_the_lanthanide_edge),
    ("derived     the neutron-to-seed count overshoots by 41 percent at Y_e = 0.4",
     check_the_neutron_to_seed_count_overshoots),
    ("Metzger 3.2 a kilonova is four orders short of ionizing itself",
     check_a_kilonova_cannot_ionize_itself),
    ("Metzger T4  the disk wind appears red or blue by remnant lifetime",
     check_the_disk_wind_appears_in_two_rows),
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
