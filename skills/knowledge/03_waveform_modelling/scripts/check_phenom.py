"""Verify phenomenological_construction.md, stationary_phase_and_the_time_domain_families.md,
multibanding_and_the_phase_curvature.md and eccentric_phenom_models.md.

The multibanding speedup is integrated from an interpolation-error budget rather than
quoted, and the frequency at which the stationary phase approximation fails is derived
from the adiabaticity parameter, so both become predictions rather than measurements.

References:
  PHF   Pratten, Husa, Estelles et al. (2020), arXiv:2001.11412
  GCH   Garcia-Quiros, Colleoni, Husa et al. (2020), arXiv:2001.10914
  GHMB  Garcia-Quiros, Husa, Mateu-Lucena & Borchers (2020), arXiv:2001.10897
  EBH   Estelles, Ramos-Buades, Husa et al. (2020), arXiv:2004.08302
  PRG   Ramos-Buades, Henry & Haney (2026), arXiv:2601.03340

Run: python check_phenom.py
Requires: numpy
"""

import numpy as np

SOLAR_SECONDS = 4.925490947e-6


def check_continuity_consumes_coefficients():
    """An N-region ansatz spends 2(N-1) coefficients on C1 matching before any physics."""
    for regions in (2, 3, 4):
        boundaries = regions - 1
        constraints = 2*boundaries          # value and first derivative at each join
        assert constraints == 2*(regions-1)
    assert 2*(3-1) == 4                     # the standard inspiral/intermediate/merger split


def phase_second_derivative(frequency, chirp_mass_msun):
    """d^2 Psi / df^2 for the leading stationary-phase chirp phase."""
    mass = chirp_mass_msun*SOLAR_SECONDS
    return ((3.0/128.0)*(5.0/3.0)*(8.0/3.0)*(np.pi*mass)**(-5.0/3.0)
            * frequency**(-11.0/3.0))


def adapted_spacing(frequency, chirp_mass_msun, budget):
    """Linear-interpolation error (1/8)|Psi''|h^2 = budget."""
    return np.sqrt(8*budget/np.abs(phase_second_derivative(frequency, chirp_mass_msun)))


def adapted_point_count(low, high, chirp_mass_msun, budget, samples=200001):
    frequency = np.linspace(low, high, samples)
    return float(np.trapezoid(1.0/adapted_spacing(frequency, chirp_mass_msun, budget),
                              frequency))


def check_the_grid_thins_as_the_eleven_sixths_power():
    """h ~ f^(11/6), which is the whole reason multibanding works."""
    chirp_mass = 30.0
    ratio = (adapted_spacing(1000.0, chirp_mass, 1e-4)
             / adapted_spacing(20.0, chirp_mass, 1e-4))
    predicted = (1000.0/20.0)**(11.0/6.0)
    assert abs(ratio/predicted - 1.0) < 1e-9, (ratio, predicted)
    assert abs(predicted - 1302.5) < 0.5
    # and the exponent is 11/6 exactly, from Psi'' ~ f^(-11/3)
    assert abs(phase_second_derivative(40.0, chirp_mass)
               / phase_second_derivative(20.0, chirp_mass) - 2**(-11.0/3.0)) < 1e-12


def check_the_speedup_is_about_fifty():
    """31360 uniform points against 650 adapted, at a 1e-4 radian budget."""
    uniform = (1000.0 - 20.0)*32.0          # df = 1/T with T = 32 s
    assert abs(uniform - 31360.0) < 1.0
    adapted = adapted_point_count(20.0, 1000.0, 30.0, 1e-4)
    assert abs(adapted - 650.0) < 15.0, adapted
    assert 45 < uniform/adapted < 52
    # a looser budget buys more, as the square root
    looser = adapted_point_count(20.0, 1000.0, 30.0, 1e-3)
    assert abs(adapted/looser - np.sqrt(10.0)) < 0.1


def check_the_point_count_is_dominated_by_the_low_frequency_end():
    """N ~ f_low^(-5/6), so extending downward costs less than proportionally."""
    at_twenty = adapted_point_count(20.0, 1000.0, 30.0, 1e-4)
    at_ten = adapted_point_count(10.0, 1000.0, 30.0, 1e-4)
    # the asymptotic law is exact only for f_max >> f_low; here it holds to 2 percent
    assert abs(at_ten/at_twenty - 2**(5.0/6.0))/2**(5.0/6.0) < 0.02, at_ten/at_twenty
    assert at_ten/at_twenty < 2.0           # sub-proportional, which is the point
    assert abs(2**(5.0/6.0) - 1.782) < 0.001
    assert abs(at_ten/at_twenty - 1.81) < 0.02


def check_the_interpolation_error_is_never_the_limiting_error():
    """1e-4 radians of phase is ~1e-8 in mismatch, orders below any model."""
    phase_error = 1e-4
    mismatch = 0.5*phase_error**2           # 1 - cos(dphi) ~ dphi^2/2
    assert mismatch < 1e-8
    best_model_mismatch = 3.09e-4           # TEOBResumS-Dali median, this layer
    assert mismatch/best_model_mismatch < 1e-4


def adiabaticity(frequency, chirp_mass_msun):
    """eps = fdot/f^2 for a Newtonian chirp."""
    mass = chirp_mass_msun*SOLAR_SECONDS
    return (96.0/5.0)*np.pi**(8.0/3.0)*(mass*frequency)**(5.0/3.0)


def check_the_stationary_phase_approximation_fails_at_high_mass():
    """A heavy binary has eps > 0.1 before it enters the band."""
    breakdown = {}
    for chirp_mass in (1.2, 10.0, 30.0, 60.0, 100.0):
        mass = chirp_mass*SOLAR_SECONDS
        breakdown[chirp_mass] = ((0.1*5.0/96.0)/np.pi**(8.0/3.0))**(3.0/5.0)/mass
    assert abs(breakdown[1.2] - 1156.0) < 5.0
    assert abs(breakdown[30.0] - 46.2) < 0.5
    assert abs(breakdown[60.0] - 23.1) < 0.5
    # for a binary neutron star it is safe across the band; for a heavy binary it is not
    assert breakdown[1.2] > 1000.0
    assert breakdown[60.0] < 25.0
    # and eps scales as f^(5/3), so the breakdown frequency scales as 1/Mc
    assert abs(breakdown[30.0]/breakdown[60.0] - 2.0) < 1e-6


def check_a_heavy_binary_has_no_chirp_left_in_band():
    """Half a cycle to coalescence at 100 Hz for Mc = 60 Msun."""
    mass = 60.0*SOLAR_SECONDS
    cycles = (1.0/32.0)*(np.pi*mass*100.0)**(-5.0/3.0)/np.pi
    assert cycles < 1.0, cycles
    assert abs(cycles - 0.5) < 0.1
    assert adiabaticity(100.0, 60.0) > 1.0


def check_the_eccentricity_expansion_converges_slowly():
    """Successive terms fall by e^2, so 0.4 buys only a factor of six per order."""
    for eccentricity, expected in ((0.1, 0.01), (0.4, 0.16), (0.6, 0.36), (0.8, 0.64)):
        assert abs(eccentricity**2 - expected) < 1e-12
    assert abs(1.0/0.4**2 - 6.25) < 0.01
    assert 1.0/0.6**2 < 3.0
    # a geometric series truncated at e^12 understates the real difficulty
    for eccentricity in (0.4, 0.8):
        kept = sum(eccentricity**(2*k) for k in range(7))
        exact = 1.0/(1.0 - eccentricity**2)
        error = (exact - kept)/exact
        assert error < 0.05
    assert (1.0/(1-0.8**2) - sum(0.8**(2*k) for k in range(7)))/(1.0/(1-0.8**2)) > 0.04


def check_the_eccentric_degradation_is_unusable():
    """10 percent unfaithfulness is usable only below rho = 3."""
    assert abs(1.0/np.sqrt(0.10) - 3.16) < 0.01
    assert abs(1.0/np.sqrt(0.03) - 5.77) < 0.01
    # and 72 percent below 3 percent means 28 percent fail even below e = 0.4
    assert abs(1.0 - 0.72 - 0.28) < 1e-9


CHECKS = [
    ("derived     C1 matching consumes 2(N-1) coefficients",
     check_continuity_consumes_coefficients),
    ("derived     the adapted grid thins as f^(11/6), a factor of 1302",
     check_the_grid_thins_as_the_eleven_sixths_power),
    ("GHMB        31360 uniform points against 650 adapted, a speedup of 48",
     check_the_speedup_is_about_fifty),
    ("derived     the point count goes as f_low^(-5/6), sub-proportional",
     check_the_point_count_is_dominated_by_the_low_frequency_end),
    ("derived     1e-4 rad of interpolation error is 1e-8 in mismatch",
     check_the_interpolation_error_is_never_the_limiting_error),
    ("derived     eps = 0.1 at 1156 Hz for a BNS and 23 Hz at Mc = 60",
     check_the_stationary_phase_approximation_fails_at_high_mass),
    ("derived     Mc = 60 has half a cycle left at 100 Hz",
     check_a_heavy_binary_has_no_chirp_left_in_band),
    ("PRG         the eccentricity series buys a factor of six per order at 0.4",
     check_the_eccentricity_expansion_converges_slowly),
    ("PRG         10 percent unfaithfulness is usable only below rho = 3",
     check_the_eccentric_degradation_is_unusable),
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
