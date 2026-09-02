"""Verify continuous_waves_and_the_spindown_limit.md and
coherent_and_semicoherent_searches.md.

Both files rest on scalings rather than on quoted values, so the scalings are rebuilt
from their definitions and the tabulated numbers fall out of them.  The spindown limits
are computed from catalogue timing parameters rather than copied, which is what makes
them checkable against the published limits for the Crab and Vela.

References:
  Riles, K. (2023), Living Rev. Rel. 26, 3, arXiv:2206.06447

Run: python check_continuous_waves.py
Requires: numpy
"""

import numpy as np

G = 6.674e-11
C = 2.99792458e8
KPC = 3.0856775814913673e19
MOMENT_OF_INERTIA = 1e38            # kg m^2, the fiducial neutron star

# f_rot (Hz), fdot_rot (Hz/s), distance (kpc)
PULSARS = {
    "Crab": (29.7, -3.7e-10, 2.0),
    "Vela": (11.19, -1.56e-11, 0.29),
    "J0537-6910": (62.0, -1.99e-10, 49.7),
    "J0437-4715": (173.7, -1.7e-16, 0.157),
}


def strain(ellipticity, spin_hz, distance_kpc, inertia=MOMENT_OF_INERTIA):
    return (16.0*np.pi**2*G*inertia*ellipticity*spin_hz**2
            / (C**4*distance_kpc*KPC))


def spindown_limit(spin_hz, spindown, distance_kpc, inertia=MOMENT_OF_INERTIA):
    """All rotational energy loss into gravitational waves."""
    return np.sqrt(5.0*G*inertia*abs(spindown)/(2.0*C**3*spin_hz))/(distance_kpc*KPC)


def ellipticity_from(amplitude, spin_hz, distance_kpc, inertia=MOMENT_OF_INERTIA):
    return (amplitude*C**4*distance_kpc*KPC
            / (16.0*np.pi**2*G*inertia*spin_hz**2))


def check_the_strain_table():
    """4.23e-26 for the fiducial star, and the quadratic spin dependence."""
    assert abs(strain(1e-6, 100.0, 1.0)/4.228e-26 - 1.0) < 0.01
    assert abs(strain(1e-6, 300.0, 1.0)/3.806e-25 - 1.0) < 0.01
    assert abs(strain(1e-6, 100.0, 10.0)/4.228e-27 - 1.0) < 0.01
    assert abs(strain(1e-8, 100.0, 1.0)/4.228e-28 - 1.0) < 0.01


def check_distance_wins_head_to_head_and_spin_wins_the_population():
    """The corrected claim.  A first draft of the file said a pulsar three times faster
    beats one ten times closer; it does not, 9 against 10, and this check caught it.

    The real argument is the dynamic range across the observed population: f_rot^2
    spans far more than 1/d does, so spin sets the ordering of targets even though
    distance wins any single head-to-head comparison.
    """
    assert abs(strain(1e-6, 300.0, 1.0)/strain(1e-6, 100.0, 1.0) - 9.0) < 1e-9
    assert abs(strain(1e-6, 100.0, 1.0)/strain(1e-6, 100.0, 10.0) - 10.0) < 1e-9
    assert strain(1e-6, 300.0, 10.0) < strain(1e-6, 100.0, 1.0)      # 9 loses to 10

    spin_range = (716.0/10.0)**2
    distance_range = 20.0/0.1
    assert abs(spin_range - 5.127e3) < 5.0, spin_range
    assert abs(distance_range - 2.0e2) < 1e-9
    assert abs(spin_range/distance_range - 25.6) < 0.2


def check_the_spindown_limits():
    """Computed from timing, and reproducing the published Crab and Vela figures."""
    limits = {name: spindown_limit(*values) for name, values in PULSARS.items()}
    assert abs(limits["Crab"]/1.42e-24 - 1.0) < 0.02, limits["Crab"]
    assert abs(limits["Vela"]/3.28e-24 - 1.0) < 0.02, limits["Vela"]
    assert abs(limits["J0537-6910"]/2.91e-26 - 1.0) < 0.02
    assert abs(limits["J0437-4715"]/5.08e-27 - 1.0) < 0.02


def check_the_equivalent_ellipticities():
    """The Crab spindown limit corresponds to 7.6e-4, the millisecond pulsar to 6.3e-9."""
    for name, expected in (("Crab", 7.63e-4), ("J0437-4715", 6.25e-9)):
        spin, spindown, distance = PULSARS[name]
        got = ellipticity_from(spindown_limit(spin, spindown, distance), spin, distance)
        assert abs(got/expected - 1.0) < 0.02, (name, got)


def check_beating_the_limit_bounds_the_energy_fraction():
    """E_gw/E_rot < (h_UL/h_sd)^2, so a factor of 2 in strain proves 25 percent."""
    for factor, fraction in ((2.0, 0.25), (3.0, 1.0/9.0), (10.0, 0.01)):
        assert abs((1.0/factor)**2 - fraction) < 1e-12
    # and a limit above the spindown limit bounds nothing new
    assert (1.0/0.5)**2 > 1.0


def check_the_ellipticity_reach():
    """A 1e-25 limit at 1 kpc and 100 Hz reaches 2.4e-6, the crustal scale."""
    assert abs(ellipticity_from(1e-25, 100.0, 1.0)/2.365e-6 - 1.0) < 0.01
    assert abs(ellipticity_from(1e-26, 300.0, 0.2)/5.256e-9 - 1.0) < 0.01
    # the first is within an order of magnitude of the theoretical crustal maximum,
    # which is why these searches only recently became astrophysically interesting
    assert 1e-6 < ellipticity_from(1e-25, 100.0, 1.0) < 1e-5


def check_r_modes_are_outside_a_two_f_search():
    """4/3 f_rot against 2 f_rot: 400 Hz against 600 Hz at f_rot = 300."""
    spin = 300.0
    assert abs(2.0*spin - 600.0) < 1e-9
    assert abs((4.0/3.0)*spin - 400.0) < 1e-9
    assert abs(2.0/(4.0/3.0) - 1.5) < 1e-12
    # the separation is 200 Hz, far outside any targeted search band
    assert 2.0*spin - (4.0/3.0)*spin > 100.0


def check_the_two_sensitivity_exponents():
    """Coherent T^(-1/2), semi-coherent T^(-1/4), built from the accumulation."""
    def coherent(time):
        return time**-0.5

    def semicoherent(time, segment=1.0):
        return time**-0.25*segment**-0.25

    for factor, expected_coherent, expected_semi in ((2.0, 1.414, 1.189),
                                                     (4.0, 2.000, 1.414),
                                                     (10.0, 3.162, 1.778)):
        assert abs(coherent(1.0)/coherent(factor) - expected_coherent) < 0.002
        assert abs(semicoherent(1.0)/semicoherent(factor) - expected_semi) < 0.002


def check_matching_a_coherent_search_needs_the_square_of_the_time():
    """Coherent 2 years equals semi-coherent 4; coherent 4 equals 16."""
    for coherent_years in (2.0, 4.0, 10.0):
        needed = coherent_years**2
        assert abs(needed**0.25 - coherent_years**0.5) < 1e-12, coherent_years
    assert 2.0**2 == 4.0
    assert 4.0**2 == 16.0


def check_the_template_count_scaling():
    """T x T^2 x T^2 = T^5, so doubling costs 32 and buys 1.41."""
    frequency, spindown, sky = 1, 2, 2
    assert frequency + spindown + sky == 5
    assert abs(2.0**5 - 32.0) < 1e-12
    assert abs(2.0**0.5 - 1.414) < 0.001
    # one day to one year
    assert abs(np.log10(365.0**5) - 12.81) < 0.01
    assert 365.0**5 > 6e12


def check_cost_outruns_sensitivity():
    """The file's conclusion: at fixed budget, a longer observation can be worse.

    Cost grows as T^5 and sensitivity as T^(1/4), so the sensitivity obtainable per
    unit of computing falls as T^(-19/4).  Checked as a monotonic decrease.
    """
    times = np.array([1.0, 2.0, 4.0, 10.0])
    per_cost = times**0.25/times**5
    assert np.all(np.diff(per_cost) < 0.0)
    assert abs(np.log10(per_cost[0]/per_cost[-1]) - 4.75) < 0.01


CHECKS = [
    ("derived     the fiducial strain table, 4.23e-26 at one kiloparsec",
     check_the_strain_table),
    ("derived     distance wins head to head, spin wins across the population",
     check_distance_wins_head_to_head_and_spin_wins_the_population),
    ("Riles       spindown limits reproduce the Crab and Vela figures",
     check_the_spindown_limits),
    ("derived     the Crab limit is eps = 7.6e-4, the millisecond pulsar 6.3e-9",
     check_the_equivalent_ellipticities),
    ("derived     beating the limit by 2 proves under 25 percent is gravitational",
     check_beating_the_limit_bounds_the_energy_fraction),
    ("derived     a 1e-25 limit reaches the crustal ellipticity scale",
     check_the_ellipticity_reach),
    ("derived     an r-mode at 4/3 f_rot is outside a 2 f_rot search",
     check_r_modes_are_outside_a_two_f_search),
    ("derived     coherent gains T^(1/2), semi-coherent T^(1/4)",
     check_the_two_sensitivity_exponents),
    ("derived     matching a coherent search needs the square of the time",
     check_matching_a_coherent_search_needs_the_square_of_the_time),
    ("derived     the template count goes as T^5: 32 times cost for 1.41",
     check_the_template_count_scaling),
    ("derived     at fixed budget a longer observation can be less sensitive",
     check_cost_outruns_sensitivity),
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
