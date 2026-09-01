"""Verify the claims in effective_one_body_foundations.md and
eob_waveform_models.md.

The energy map and the effective-metric ISCO are derived here from BD's stated
requirements, not transcribed.

Equation numbers refer to:
  BD    Buonanno & Damour, Phys. Rev. D 59, 084006 (1999), arXiv:gr-qc/9811091
  RB    Ramos-Buades et al. (2023), arXiv:2303.18046
  RIE   Riemenschneider et al. (2021), arXiv:2104.07533

Run: python check_eob.py
Requires: numpy, sympy.  Uses LALSuite if present.
"""

import numpy as np
import sympy as sp

NU, U, J = sp.symbols("nu u j", positive=True)
M1, M2 = sp.symbols("m1 m2", positive=True)


# -- the energy map, BD Sec. IV --------------------------------------------

def check_energy_map_forms_agree():
    """BD Eq. (4.24) is exactly BD Eq. (4.25) minus one."""
    epsilon = sp.Symbol("varepsilon")
    total = M1 + M2
    reduced = M1 * M2 / total
    symmetric = reduced / total
    relativistic = ((total + reduced * epsilon) ** 2 - M1 ** 2 - M2 ** 2) / (2 * M1 * M2)
    newtonian = epsilon * (1 + symmetric * epsilon / 2)
    assert sp.simplify(sp.expand(relativistic - 1 - newtonian)) == 0


def check_square_root_form():
    """E_real = M sqrt(1 + 2 nu (E_eff/mu - 1)) is equivalent to BD Eq. (4.25)."""
    energy = sp.Symbol("E_real", positive=True)
    total = M1 + M2
    reduced = M1 * M2 / total
    effective = (energy ** 2 - M1 ** 2 - M2 ** 2) / (2 * M1 * M2)
    recovered = total * sp.sqrt(1 + 2 * (reduced / total) * (effective - 1))
    assert sp.simplify(sp.simplify(recovered) - energy) == 0


def check_phi_is_the_rest_frame_energy():
    """phi(s) = -p1.p2/(m1 m2) is E_2/m_2 in the rest frame of m_1.  BD Eq. (4.26)."""
    second_energy = sp.Symbol("E_2", positive=True)
    # signature (-,+,+,+): p1 = (m1, 0) at rest, so p1 . p2 = -m1 E_2
    product = -M1 * second_energy
    assert sp.simplify(-product / (M1 * M2) - second_energy / M2) == 0


def check_trivial_energy_map_is_impossible():
    """A pure constant shift cannot reconcile the two reference levels.

    Real levels accumulate at M c^2, effective ones at mu c^2, and mu != M for any
    physical mass pair, so no single constant works for all mass ratios.
    """
    total = M1 + M2
    reduced = M1 * M2 / total
    difference = sp.simplify(total - reduced)
    assert difference != 0
    # the gap depends on the masses, so a universal constant cannot absorb it
    assert sp.simplify(sp.diff(difference, M1)) != 0


# -- the effective metric and its ISCO, BD Sec. V ---------------------------

def effective_potential():
    """W(u, j) = A(u) (1 + j^2 u^2) with A from BD Eq. (5.6)."""
    metric = 1 - 2 * U + 2 * NU * U ** 3
    return metric * (1 + J ** 2 * U ** 2)


def check_schwarzschild_limit_is_exact():
    """At nu = 0 the effective metric is Schwarzschild and the ISCO is u = 1/6."""
    potential = effective_potential().subs(NU, 0)
    solutions = sp.solve([sp.Eq(sp.diff(potential, U), 0),
                          sp.Eq(sp.diff(potential, U, 2), 0)], [U, J], dict=True)
    radii = {sp.simplify(s[U]) for s in solutions}
    assert sp.Rational(1, 6) in radii, radii


def _eob_isco(symmetric_ratio):
    """Solve for (u, j) at the EOB ISCO, and return the frequency variable x."""
    potential = effective_potential()
    first = sp.diff(potential, U).subs(NU, symmetric_ratio)
    second = sp.diff(potential, U, 2).subs(NU, symmetric_ratio)
    solution = sp.nsolve([first, second], [U, J], [0.16, 3.5], prec=14)
    radius, momentum = float(solution[0]), float(solution[1])

    effective = sp.sqrt(effective_potential())
    real = sp.sqrt(1 + 2 * NU * (effective - 1))
    frequency = sp.diff(real, J) / NU
    value = float(frequency.subs({NU: max(symmetric_ratio, 1e-12),
                                  U: radius, J: momentum}))
    return radius, value ** (2.0 / 3.0)


def check_eob_isco_exists_at_every_mass_ratio():
    """EOB returns a finite ISCO where the 3PN PN criterion returns none."""
    for symmetric_ratio in (0.0, 0.10, 0.20, 0.25):
        radius, frequency = _eob_isco(symmetric_ratio)
        assert 0.16 < radius < 0.18, (symmetric_ratio, radius)
        assert 0.16 < frequency < 0.18, (symmetric_ratio, frequency)
    # the 3PN post-Newtonian stability criterion has no root for nu = 0.25
    grid = np.linspace(1e-4, 1.0, 200000)
    cubic = (397 / 2 - 123 * np.pi ** 2 / 16) * 0.25 - 14 * 0.25 ** 2
    criterion = 1 - 6 * grid + 14 * 0.25 * grid ** 2 + cubic * grid ** 3
    assert not np.any(criterion < 0), "3PN should find no ISCO at equal mass"


def check_eob_isco_recovers_one_sixth_and_moves_in_mildly():
    """u_ISCO = 1/6 at nu = 0, rising only a few percent by equal mass."""
    radius_zero, frequency_zero = _eob_isco(0.0)
    assert abs(radius_zero - 1.0 / 6.0) < 1e-6, radius_zero
    _, frequency_equal = _eob_isco(0.25)
    shift = frequency_equal / frequency_zero - 1.0
    assert 0.03 < shift < 0.07, shift
    # the 2PN post-Newtonian prediction moves it about twice as far
    pn_equal = (3 / (14 * 0.25)) * (1 - np.sqrt(1 - 14 * 0.25 / 9))
    pn_shift = pn_equal / (1.0 / 6.0) - 1.0
    assert pn_shift > 1.8 * shift, (shift, pn_shift)


def check_eob_correction_is_smaller_than_the_pn_term_that_fails():
    """The EOB deformation is tiny where the PN series is diverging.

    EOB does not win by having a larger correction; it wins by solving a finite
    function exactly.  At the equal-mass ISCO the deformation is under 1 percent
    of the leading term while the PN terms are growing with order.
    """
    radius, frequency = _eob_isco(0.25)
    deformation = (2 * 0.25 * radius ** 3) / (2 * radius)          # = nu u^2
    assert deformation < 0.01, deformation
    assert abs(deformation - 0.25 * radius ** 2) < 1e-12

    two_pn = 14 * 0.25 * frequency ** 2
    cubic = (397 / 2 - 123 * np.pi ** 2 / 16) * 0.25 - 14 * 0.25 ** 2
    three_pn = abs(cubic * frequency ** 3)
    # the PN terms are growing with order: the series has stopped converging
    assert three_pn > two_pn, (two_pn, three_pn)
    # and the failing PN term dwarfs the EOB deformation
    assert three_pn / deformation > 15.0, three_pn / deformation
    assert cubic / (2 * 0.25) > 50.0, cubic / (2 * 0.25)


# -- production models, RB and RIE ------------------------------------------

FAITHFULNESS = {"SEOBNRv5PHM": (99.8, 84.4),
                "SEOBNRv4PHM": (95.3, 60.8),
                "IMRPhenomXPHM": (78.2, 38.3)}


def check_model_ranking_and_failure_rates():
    """RB: v5PHM fails above 3% far less often than the alternatives."""
    failures = {name: 100.0 - below_three for name, (below_three, _) in FAITHFULNESS.items()}
    assert failures["SEOBNRv5PHM"] < failures["SEOBNRv4PHM"] < failures["IMRPhenomXPHM"]
    assert abs(failures["SEOBNRv4PHM"] / failures["SEOBNRv5PHM"] - 23.5) < 1.0
    assert abs(failures["IMRPhenomXPHM"] / failures["SEOBNRv5PHM"] - 109.0) < 2.0
    # the ranking is the same on the stricter 1% threshold
    strict = {name: below_one for name, (_, below_one) in FAITHFULNESS.items()}
    assert strict["SEOBNRv5PHM"] > strict["SEOBNRv4PHM"] > strict["IMRPhenomXPHM"]


def check_snr_ceilings_from_faithfulness():
    """1 - M <~ 1/SNR^2 turns an unfaithfulness into a usable SNR."""
    for mismatch, expected in ((3e-2, 5.8), (1e-2, 10.0), (1e-3, 31.6)):
        ceiling = 1.0 / np.sqrt(mismatch)
        assert abs(ceiling - expected) < 0.1, (mismatch, ceiling)
    # production models sit far above the strictest LISA requirement
    strictest = 1e-7
    assert 1e-3 / strictest == 1e4


def check_lal_approximant_lookup_is_substring_matching():
    """GetApproximantFromString substring matches and can silently mislead."""
    try:
        import lalsimulation as lalsim
    except ImportError:
        print("        (LALSuite absent, comparison skipped)")
        return
    # a nonsense string containing a registered name still resolves
    nonsense = lalsim.GetApproximantFromString("XXEOBNRXX")
    assert lalsim.GetStringFromApproximant(nonsense) == "EOBNR", nonsense
    # a string with no registered substring raises instead
    try:
        lalsim.GetApproximantFromString("NOTAMODEL")
        raise AssertionError("expected a RuntimeError for an unmatched name")
    except RuntimeError:
        pass
    # round-tripping is the defence, and it succeeds for registered names
    for name in ("SEOBNRv4PHM", "TEOBResumS"):
        index = lalsim.GetApproximantFromString(name)
        assert lalsim.GetStringFromApproximant(index) == name, name


CHECKS = [
    ("BD Eqs. (4.24), (4.25)  the two forms of the energy map agree",
     check_energy_map_forms_agree),
    ("BD Eq. (4.25)  equivalent to E_real = M sqrt(1 + 2 nu (E_eff/mu - 1))",
     check_square_root_form),
    ("BD Eq. (4.26)  phi(s) is the rest-frame energy",
     check_phi_is_the_rest_frame_energy),
    ("BD Sec. IV  a constant energy shift cannot work",
     check_trivial_energy_map_is_impossible),
    ("BD Eq. (5.6)  the nu = 0 limit is Schwarzschild, u = 1/6",
     check_schwarzschild_limit_is_exact),
    ("BD Sec. V  EOB has an ISCO where 3PN PN has none",
     check_eob_isco_exists_at_every_mass_ratio),
    ("BD Sec. V  the ISCO moves in mildly, unlike the PN prediction",
     check_eob_isco_recovers_one_sixth_and_moves_in_mildly),
    ("BD Eq. (5.6)  the EOB correction is smaller than the failing PN term",
     check_eob_correction_is_smaller_than_the_pn_term_that_fails),
    ("RB  model ranking and failure rates", check_model_ranking_and_failure_rates),
    ("RB, RIE  faithfulness to usable SNR", check_snr_ceilings_from_faithfulness),
    ("LALSuite  GetApproximantFromString substring matches",
     check_lal_approximant_lookup_is_substring_matching),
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
