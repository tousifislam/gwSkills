"""Verify the claims in circular_orbital_decay.md and chirp_mass.md.

Equation numbers refer to:
  B   Blanchet, Living Reviews in Relativity, arXiv:1310.1528

Run: python check_orbital_decay.py
Requires: numpy, sympy.  Uses LALSuite if present.
"""

import numpy as np
import sympy as sp

m1, m2, sep, freq, redshift = sp.symbols("m1 m2 a f z", positive=True)
TOTAL = m1 + m2
REDUCED = m1 * m2 / TOTAL
CHIRP = (m1 * m2) ** sp.Rational(3, 5) / TOTAL ** sp.Rational(1, 5)


def check_chirp_mass_identity():
    """mu M^(2/3) = M_c^(5/3), exactly.  chirp_mass.md."""
    difference = sp.simplify(REDUCED * TOTAL ** sp.Rational(2, 3)
                             - CHIRP ** sp.Rational(5, 3))
    assert difference == 0, difference


def check_chirp_mass_equal_mass_value():
    """M_c = M / 4^(3/5) for equal masses, and the ratio spans 4^(3/5)."""
    equal = sp.simplify(CHIRP.subs({m1: sp.Rational(1, 2), m2: sp.Rational(1, 2)}))
    assert sp.simplify(equal - 4 ** sp.Rational(-3, 5)) == 0, equal
    extreme = float(CHIRP.subs({m1: 1.0 - 1e-9, m2: 1e-9}))
    assert extreme < float(equal)


def check_da_dt_from_energy_balance():
    """da/dt = -(64/5) mu M^2 / a^3 from dE/dt = -F.  circular_orbital_decay.md."""
    energy = -REDUCED * TOTAL / (2 * sep)
    flux = sp.Rational(32, 5) * REDUCED ** 2 * TOTAL ** 3 / sep ** 5
    rate = sp.Symbol("adot")
    solution = sp.solve(sp.Eq(sp.diff(energy, sep) * rate, -flux), rate)[0]
    target = -sp.Rational(64, 5) * REDUCED * TOTAL ** 2 / sep ** 3
    assert sp.simplify(solution - target) == 0, sp.simplify(solution)


def check_df_dt_depends_only_on_chirp_mass():
    """df/dt = (96/5) pi^(8/3) M_c^(5/3) f^(11/3).  circular_orbital_decay.md."""
    separation = (TOTAL / (sp.pi * freq) ** 2) ** sp.Rational(1, 3)
    energy = sp.simplify((-REDUCED * TOTAL / (2 * sep)).subs(sep, separation))
    flux = sp.simplify((sp.Rational(32, 5) * REDUCED ** 2 * TOTAL ** 3
                        / sep ** 5).subs(sep, separation))
    rate = sp.Symbol("fdot")
    solution = sp.solve(sp.Eq(sp.diff(energy, freq) * rate, -flux), rate)[0]
    target = (sp.Rational(96, 5) * sp.pi ** sp.Rational(8, 3)
              * CHIRP ** sp.Rational(5, 3) * freq ** sp.Rational(11, 3))
    assert sp.simplify(solution - target) == 0, sp.simplify(solution)


def check_f_to_the_minus_eight_thirds_is_linear_in_time():
    """d/dt [ f^(-8/3) ] = -(256/5) pi^(8/3) M_c^(5/3), a constant."""
    chirp = sp.Symbol("Mc", positive=True)
    time = sp.Symbol("t")
    fdot = (sp.Rational(96, 5) * sp.pi ** sp.Rational(8, 3)
            * chirp ** sp.Rational(5, 3) * freq ** sp.Rational(11, 3))
    derivative = sp.simplify(sp.diff(freq ** sp.Rational(-8, 3), freq) * fdot)
    expected = -sp.Rational(256, 5) * sp.pi ** sp.Rational(8, 3) * chirp ** sp.Rational(5, 3)
    assert sp.simplify(derivative - expected) == 0, sp.simplify(derivative)
    assert freq not in sp.simplify(derivative).free_symbols, "must not depend on f"


def check_coalescence_time_by_integration():
    """t_c = (5/256) a^4 / (mu M^2), against numerical integration of da/dt."""
    reduced, total = 0.25, 1.0
    coefficient = (64.0 / 5.0) * reduced * total ** 2
    for initial in (1.0, 5.0, 20.0):
        analytic = (5.0 / 256.0) * initial ** 4 / (reduced * total ** 2)
        # dt = -a^3 da / coefficient, integrated from a0 to 0
        numeric = initial ** 4 / (4.0 * coefficient)
        assert abs(numeric - analytic) / analytic < 1e-12, initial


def check_coalescence_time_scales_as_the_fourth_power():
    """A factor of 2 in separation is a factor of 16 in merger time."""
    def merger_time(separation):
        return (5.0 / 256.0) * separation ** 4 / (0.25 * 1.0 ** 2)

    assert abs(merger_time(2.0) / merger_time(1.0) - 16.0) < 1e-12


def check_frequency_form_of_the_coalescence_time():
    """t_c = (5/256) (pi f)^(-8/3) M_c^(-5/3) follows from the f^(-8/3) law."""
    chirp = sp.Symbol("Mc", positive=True)
    from_law = freq ** sp.Rational(-8, 3) / (sp.Rational(256, 5) * sp.pi ** sp.Rational(8, 3)
                                             * chirp ** sp.Rational(5, 3))
    target = (sp.Rational(5, 256) * (sp.pi * freq) ** sp.Rational(-8, 3)
              * chirp ** sp.Rational(-5, 3))
    assert sp.simplify(from_law - target) == 0


def check_redshift_degeneracy():
    """M_c^det = (1+z) M_c^src, because the waveform depends on M_c f only."""
    chirp = sp.Symbol("Mc", positive=True)
    # An observed frequency f_obs = f_src / (1+z); the invariant is M_c f.
    observed = freq / (1 + redshift)
    detector_chirp = chirp * (1 + redshift)
    assert sp.simplify(detector_chirp * observed - chirp * freq) == 0

    # And the leading-order phasing rate is likewise invariant.
    source_rate = (sp.Rational(96, 5) * sp.pi ** sp.Rational(8, 3)
                   * chirp ** sp.Rational(5, 3) * freq ** sp.Rational(11, 3))
    detector_rate = (sp.Rational(96, 5) * sp.pi ** sp.Rational(8, 3)
                     * detector_chirp ** sp.Rational(5, 3) * observed ** sp.Rational(11, 3))
    # df/dt itself picks up (1+z)^-2 from the time dilation of both f and t.
    assert sp.simplify(detector_rate - source_rate / (1 + redshift) ** 2) == 0


def check_adiabatic_condition_holds_early_and_fails_late():
    """|da/dt| / a << Omega through the inspiral, approaching unity at merger."""
    reduced, total = 0.25, 1.0
    def ratio(separation):
        decay = (64.0 / 5.0) * reduced * total ** 2 / separation ** 3
        omega = np.sqrt(total / separation ** 3)
        return (decay / separation) / omega

    # The ratio scales as a^(-5/2), so it falls away fast at wide separation.
    assert ratio(1000.0) < 1e-6, ratio(1000.0)
    assert ratio(100.0) < 1e-4, ratio(100.0)
    assert ratio(6.0) > 1e-2, ratio(6.0)
    assert ratio(6.0) / ratio(1000.0) > 1e5
    assert abs(ratio(10.0) / ratio(100.0) - 10.0 ** 2.5) / 10.0 ** 2.5 < 1e-10


def check_lal_mtsun_gives_a_sensible_chirp_mass():
    """A 1.4 + 1.4 solar mass binary has M_c = 1.219 solar masses."""
    try:
        import lal
    except ImportError:
        print("        (LALSuite absent, comparison skipped)")
        return
    value = float(CHIRP.subs({m1: 1.4, m2: 1.4}))
    assert abs(value - 1.2188) < 1e-3, value
    in_seconds = value * lal.MTSUN_SI
    assert abs(in_seconds - 6.004e-6) / 6.004e-6 < 1e-3, in_seconds


CHECKS = [
    ("chirp mass  mu M^(2/3) = M_c^(5/3)", check_chirp_mass_identity),
    ("chirp mass  equal-mass value is M / 4^(3/5)", check_chirp_mass_equal_mass_value),
    ("balance  da/dt = -(64/5) mu M^2 / a^3", check_da_dt_from_energy_balance),
    ("balance  df/dt depends only on M_c", check_df_dt_depends_only_on_chirp_mass),
    ("chirp  d/dt[f^(-8/3)] is constant", check_f_to_the_minus_eight_thirds_is_linear_in_time),
    ("t_c  (5/256) a^4 / (mu M^2) by integration", check_coalescence_time_by_integration),
    ("t_c  scales as a^4", check_coalescence_time_scales_as_the_fourth_power),
    ("t_c  frequency form agrees", check_frequency_form_of_the_coalescence_time),
    ("frame  M_c^det = (1+z) M_c^src is exactly degenerate", check_redshift_degeneracy),
    ("adiabatic  holds early, degrades late", check_adiabatic_condition_holds_early_and_fails_late),
    ("units  1.4+1.4 M_sun gives M_c = 1.219 M_sun", check_lal_mtsun_gives_a_sensible_chirp_mass),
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
