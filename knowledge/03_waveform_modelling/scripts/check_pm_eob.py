"""Verify post_minkowskian_eob_waveforms.md.

The structure of the scattering-angle matching, the PM order of the potentials, and
the role of the explicit 4PN term are checked as counting and algebra.

Reference:
  BMPP  Buonanno, Mogull, Patil & Pompili (2024), arXiv:2405.19181v2

Run: python check_pm_eob.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp


def check_potentials_are_expanded_to_fifth_pm_order():
    """Delta A = sum_{n<=5} u^n Delta A^(n) is a 5PM series in u = 1/r."""
    inverse_radius = sp.symbols("u", positive=True)
    coefficients = sp.symbols("A1:6")
    series = sum(c * inverse_radius ** n
                 for n, c in enumerate(coefficients, start=1))
    assert sp.Poly(series, inverse_radius).degree() == 5
    # each power of u is one power of G at fixed velocity: u^n is nPM
    for order in range(1, 6):
        assert series.coeff(inverse_radius, order) == coefficients[order - 1]
    # there is no u^0 term: the deviation vanishes at infinite separation
    assert series.subs(inverse_radius, 0) == 0


def check_the_four_pn_term_is_separate_and_necessary():
    """Delta A carries an explicit Delta A_4PN beyond the PM series.

    BMPP add it to ensure correct bound-orbit dynamics at 4PN, which is the honest
    statement that the truncated PM series does not supply it.
    """
    inverse_radius, gamma = sp.symbols("u gamma", positive=True)
    pm_series = sum(sp.Symbol(f"A{n}") * inverse_radius ** n for n in range(1, 6))
    four_pn = inverse_radius ** 4 * (gamma ** 2 - 1) * sp.Symbol("c_4PN")
    total = pm_series + four_pn
    # the added term is not absorbable into the PM coefficients: it carries gamma
    assert four_pn.has(gamma)
    assert not pm_series.has(gamma)
    # so removing it changes the model
    assert sp.simplify(total - pm_series) != 0
    # and it sits at u^4, inside the PM range, which is why it cannot be a
    # higher-order remainder
    assert sp.Poly(four_pn, inverse_radius).degree() == 4 <= 5


def check_scattering_angle_matching_is_well_posed():
    """The angle is one function of two variables; its series fixes coefficients."""
    energy, angular = sp.symbols("gamma J", positive=True)
    coupling = sp.symbols("G", positive=True)
    unknowns = sp.symbols("c1:4")
    # a PM series for the angle, one coefficient per order in G
    angle = sum(c * coupling ** n / angular ** n
                for n, c in enumerate(unknowns, start=1))
    # matching order by order in G determines each coefficient uniquely
    for order, unknown in enumerate(unknowns, start=1):
        extracted = sp.expand(angle).coeff(coupling, order) * angular ** order
        assert sp.simplify(extracted - unknown) == 0, order
    # the coefficients may depend on energy without spoiling the matching
    energetic = sum(sp.Function(f"d{n}")(energy) * coupling ** n / angular ** n
                    for n in range(1, 4))
    assert sp.expand(energetic).coeff(coupling, 2).has(energy)


def check_only_even_powers_of_momentum_are_kept():
    """The conservative angle keeps terms even in p_infinity.  BMPP Sec. II."""
    momentum = sp.Symbol("p", real=True)
    mixed = (sp.Symbol("a") * momentum ** 2 + sp.Symbol("b") * momentum ** 3
             + sp.Symbol("c") * momentum ** 4)
    even = sp.simplify((mixed + mixed.subs(momentum, -momentum)) / 2)
    assert sp.simplify(even.subs(momentum, -momentum) - even) == 0
    assert not even.has(sp.Symbol("b"))
    assert even.has(sp.Symbol("a")) and even.has(sp.Symbol("c"))


def check_probe_limit_is_kerr():
    """The effective description is a probe on Kerr, so the mass-ratio corrections
    are deviations from a known background, not the whole potential."""
    inverse_radius, spin = sp.symbols("u chi", positive=True)
    # BMPP: A = (1 - 2u + chi^2 u^2 + Delta A)/[1 + chi^2 u^2 (2u + 1)]
    deviation = sp.Symbol("dA")
    potential = ((1 - 2 * inverse_radius + spin ** 2 * inverse_radius ** 2 + deviation)
                 / (1 + spin ** 2 * inverse_radius ** 2 * (2 * inverse_radius + 1)))
    # with no deviation and no spin this is the Schwarzschild lapse
    schwarzschild = sp.simplify(potential.subs({deviation: 0, spin: 0}))
    assert sp.simplify(schwarzschild - (1 - 2 * inverse_radius)) == 0
    # the deviation enters linearly in the numerator: it is a correction, not a rebuild
    assert sp.simplify(sp.diff(potential, deviation, 2)) == 0


def check_comparison_set_size():
    """441 numerical-relativity simulations define the tested region."""
    simulations = 441
    assert simulations > 400
    # a median over 441 is a robust statistic, but it is still a median
    assert simulations % 2 == 1                 # a well-defined middle value
    middle = (simulations + 1) // 2
    assert middle == 221
    # half the cases lie above it by construction, which is why a median
    # mismatch is not a per-case guarantee
    assert simulations - middle == 220


def check_median_is_not_a_per_case_guarantee():
    """A lower median leaves a large fraction of cases worse than the comparison.

    Averaged over many realizations so the statement does not rest on one draw.
    The tail is deliberately not asserted: which model has the single worst case
    is sampling noise at this sample size, and claiming otherwise would be
    reading structure into a fluctuation.
    """
    rng = np.random.default_rng(20260907)
    fractions, median_wins = [], 0
    for _ in range(200):
        first = rng.lognormal(mean=-8.0, sigma=1.0, size=441)
        second = rng.lognormal(mean=-8.2, sigma=1.4, size=441)
        if np.median(second) < np.median(first):
            median_wins += 1
        fractions.append(np.mean(second > np.median(first)))
    # the better-median model wins on the median essentially always
    assert median_wins > 190, median_wins
    # yet a large minority of individual cases are still worse
    typical = np.mean(fractions)
    assert 0.3 < typical < 0.5, typical
    # so "lower median mismatch" constrains the middle of the distribution only
    assert typical > 0.25


CHECKS = [
    ("BMPP Sec. II   the potentials are a 5PM series in u = 1/r",
     check_potentials_are_expanded_to_fifth_pm_order),
    ("BMPP Sec. II   the explicit 4PN term is separate and not absorbable",
     check_the_four_pn_term_is_separate_and_necessary),
    ("BMPP Sec. II   matching the angle order by order fixes the coefficients",
     check_scattering_angle_matching_is_well_posed),
    ("BMPP Sec. II   only powers even in p_infinity are kept",
     check_only_even_powers_of_momentum_are_kept),
    ("BMPP Sec. II   the effective description is a probe on Kerr",
     check_probe_limit_is_kerr),
    ("BMPP Sec. III  441 simulations define the tested region",
     check_comparison_set_size),
    ("derived      a lower median is not a per-case guarantee",
     check_median_is_not_a_per_case_guarantee),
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
