"""Verify massive_black_hole_seeds.md.

The age of the universe is integrated rather than looked up, because the whole claim is
a comparison between a growth time and an age and quoting either one defeats the
comparison.  The duty cycle then follows as a ratio.

Run: python check_seed_growth.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.integrate import quad
from _harness import H0_KM_S_MPC, OMEGA_M, OMEGA_L, EDDINGTON_EFOLD_MYR, run

HUBBLE_INVERSE_SECONDS = H0_KM_S_MPC*1e3/3.0857e22


def age_myr(redshift):
    integrand = lambda z: 1.0/((1.0 + z)*np.sqrt(OMEGA_M*(1.0 + z)**3 + OMEGA_L))
    return quad(integrand, redshift, np.inf)[0]/HUBBLE_INVERSE_SECONDS/3.15576e13


def growth_time_myr(seed_msun, final_msun=1e9):
    return np.log(final_msun/seed_msun)*EDDINGTON_EFOLD_MYR


def duty_cycle(seed_msun, redshift=7.0):
    return growth_time_myr(seed_msun)/age_myr(redshift)


def check_the_age_of_the_universe():
    """761 Myr at redshift 7, integrated for Planck parameters."""
    assert abs(age_myr(7.0) - 761.0) < 5.0, age_myr(7.0)
    assert abs(age_myr(10.0) - 472.0) < 5.0, age_myr(10.0)
    assert abs(age_myr(6.0) - 930.0) < 5.0, age_myr(6.0)


def check_the_duty_cycles():
    """95 percent for a light seed, 54 percent for a heavy one."""
    assert abs(growth_time_myr(100.0) - 725.0) < 2.0
    assert abs(duty_cycle(100.0) - 0.953) < 0.01, duty_cycle(100.0)
    assert abs(duty_cycle(1e3) - 0.817) < 0.01
    assert abs(duty_cycle(1e5) - 0.545) < 0.01
    # the light seed is the one in trouble, and only just
    assert duty_cycle(100.0) < 1.0


def check_the_requirement_is_logarithmic_in_the_seed_mass():
    """A factor of 10 lower seed costs 2.3 e-foldings, 104 Myr, a seventh of the
    available time.  That is why the tension is severe and shallow at once."""
    extra = growth_time_myr(10.0) - growth_time_myr(100.0)
    assert abs(extra - np.log(10.0)*EDDINGTON_EFOLD_MYR) < 1e-9
    assert abs(extra - 103.6) < 1.0, extra
    assert abs(extra/age_myr(7.0) - 0.136) < 0.005


def check_a_light_seed_fails_at_higher_redshift():
    """At redshift 10 there is not enough time at any duty cycle."""
    assert duty_cycle(100.0, redshift=10.0) > 1.0
    assert abs(duty_cycle(100.0, redshift=10.0) - 1.54) < 0.05
    # a heavy seed still fits
    assert duty_cycle(1e5, redshift=10.0) < 1.0


def check_the_efficiency_assumption_is_the_lever():
    """The e-folding time scales with the radiative efficiency, so halving it halves
    the growth time.  Stated so the conclusion can be rescaled rather than believed."""
    for efficiency, efold in ((0.1, 45.0), (0.05, 22.5)):
        time = np.log(1e9/100.0)*efold
        assert abs(time - 16.12*efold) < 0.1
    assert abs(np.log(1e9/100.0)*22.5/age_myr(7.0) - 0.477) < 0.01


run([("derived     the age of the universe at z = 7 is 761 Myr",
      check_the_age_of_the_universe),
     ("derived     a 100 solar mass seed needs a 95 percent duty cycle",
      check_the_duty_cycles),
     ("derived     ten times lower seed costs a seventh of the available time",
      check_the_requirement_is_logarithmic_in_the_seed_mass),
     ("derived     a light seed does not fit at redshift 10 at all",
      check_a_light_seed_fails_at_higher_redshift),
     ("derived     the radiative efficiency is the lever, and rescales the result",
      check_the_efficiency_assumption_is_the_lever)])
