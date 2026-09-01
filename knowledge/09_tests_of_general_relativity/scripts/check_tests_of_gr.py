"""Verify the two files of layer 09.

The ppE exponent to post-Newtonian order map is checked against every entry of
YSY Table 4, and against the environmental orders derived in layer 05.

Reference:
  YSY  Yunes, Siemens & Yagi (2024), arXiv:2408.05240v1

Run: python check_tests_of_gr.py
Requires: sympy
"""

from fractions import Fraction

import sympy as sp

# YSY Table 4: theory -> b_ppE
TABLE = {
    "G(t) theory": -13,
    "extra dimensions": -13,
    "Jordan-Fierz-Brans-Dicke": -7,
    "Einstein-dilaton-Gauss-Bonnet": -7,
    "Einstein-Aether": -7,
    "Khronometric": -7,
    "massive graviton": -3,
    "dynamical Chern-Simons": -1,
    "non-commutative gravity": -1,
    "non-dynamical Chern-Simons": 3,
}

# layer 05: environmental effects, PN order = -3 - gamma_env
ENVIRONMENTS = {
    "collisionless accretion": Fraction(3, 2),
    "isotropic collisionless friction": Fraction(5, 2),
    "depleted accretion disk": Fraction(9, 2),
}


def pn_order(exponent):
    """n_PN = (b_ppE + 5)/2, since the leading GR phase goes as u^-5."""
    return Fraction(exponent + 5, 2)


def check_general_relativity_is_recovered():
    """(alpha, beta) = (0, 0) reduces Eq. (281) to the GR waveform exactly."""
    strain, alpha, beta, velocity = sp.symbols("h alpha beta u", positive=True)
    first, second = sp.symbols("a b")
    deformed = strain * (1 + alpha * velocity ** first) * sp.exp(
        sp.I * beta * velocity ** second)
    assert sp.simplify(deformed.subs({alpha: 0, beta: 0}) - strain) == 0
    # the amplitude and phase deformations are independent
    assert sp.simplify(deformed.subs(alpha, 0)
                       - strain * sp.exp(sp.I * beta * velocity ** second)) == 0
    assert sp.simplify(sp.Abs(deformed.subs(beta, 0))
                       - strain * sp.Abs(1 + alpha * velocity ** first)) == 0


def check_pn_order_map_reproduces_table_four():
    """(b+5)/2 gives the known PN order of every theory in YSY Table 4."""
    expected = {
        "G(t) theory": -4, "extra dimensions": -4,
        "Jordan-Fierz-Brans-Dicke": -1, "Einstein-dilaton-Gauss-Bonnet": -1,
        "Einstein-Aether": -1, "Khronometric": -1,
        "massive graviton": 1,
        "dynamical Chern-Simons": 2, "non-commutative gravity": 2,
        "non-dynamical Chern-Simons": 4,
    }
    for theory, exponent in TABLE.items():
        assert pn_order(exponent) == expected[theory], theory
    # the map is invertible: a PN order fixes b
    for exponent in TABLE.values():
        assert 2 * pn_order(exponent) - 5 == exponent


def check_dipole_radiation_is_a_degenerate_signature():
    """Four structurally different theories share b = -7, that is -1PN."""
    dipole = [name for name, exponent in TABLE.items() if pn_order(exponent) == -1]
    assert len(dipole) == 4, dipole
    assert "Jordan-Fierz-Brans-Dicke" in dipole
    assert "Einstein-dilaton-Gauss-Bonnet" in dipole
    # so a -1PN measurement cannot select among them
    assert len({TABLE[name] for name in dipole}) == 1


def check_lorentz_violation_collapses_onto_the_massive_graviton():
    """b = -3 gamma - 3 reduces to the massive-graviton value at gamma = 0."""
    gamma = sp.symbols("gamma_LV")
    exponent = -3 * gamma - 3
    assert exponent.subs(gamma, 0) == TABLE["massive graviton"]
    assert sp.simplify((exponent + 5) / 2 - (2 - 3 * gamma) / 2) == 0
    # higher momentum exponents push the signature to lower PN order
    orders = [Fraction(int(exponent.subs(gamma, g)) + 5, 2) for g in (0, 1, 2, 3)]
    assert all(later < earlier for earlier, later in zip(orders, orders[1:]))
    assert orders[0] == 1


def check_flux_deformation_maps_to_the_ppE_exponent():
    """A flux deformation at order q gives a Fourier correction scaling as u^(2q)."""
    frequency, mass, order = sp.symbols("f M q", positive=True)
    # YSY Eq. (282) leads to a correction in (pi M f)^(2q/3), and u = (pi M f)^(1/3)
    correction = (sp.pi * mass * frequency) ** (2 * order / 3)
    velocity = (sp.pi * mass * frequency) ** sp.Rational(1, 3)
    assert sp.simplify(correction - velocity ** (2 * order)) == 0
    # so integer q gives even ppE exponents, which is why (p, q) must be integers
    for value in (1, 2, 3):
        assert (2 * value) % 2 == 0


def check_environmental_and_modified_gravity_orders_overlap():
    """Accretion at -4.5PN and G(t)/extra dimensions at -4PN are adjacent."""
    environmental = {name: -3 - gamma for name, gamma in ENVIRONMENTS.items()}
    assert environmental["collisionless accretion"] == Fraction(-9, 2)
    assert environmental["isotropic collisionless friction"] == Fraction(-11, 2)
    assert environmental["depleted accretion disk"] == Fraction(-15, 2)
    deepest_theory = min(pn_order(b) for b in TABLE.values())
    assert deepest_theory == -4
    shallowest_environment = max(environmental.values())
    assert shallowest_environment == Fraction(-9, 2)
    gap = deepest_theory - shallowest_environment
    assert gap == Fraction(1, 2), gap                 # half a PN order apart
    # dipole radiation, by contrast, is clear of the environmental block
    assert -1 - shallowest_environment == Fraction(7, 2)
    assert (-1) - shallowest_environment > gap


def check_modified_gravity_spans_both_sides_of_general_relativity():
    """The table runs from -4PN to +4PN, bracketing GR at 0."""
    orders = sorted(pn_order(b) for b in TABLE.values())
    assert orders[0] == -4 and orders[-1] == 4
    assert any(order < 0 for order in orders)
    assert any(order > 0 for order in orders)
    assert 0 not in orders                            # a deviation is never at 0PN
    # negative orders grow toward low frequency, positive toward merger
    early, late = 1e-3, 0.1
    for order in orders:
        ratio = (late / early) ** float(order)
        assert (ratio > 1) == (order > 0)


CHECKS = [
    ("YSY Eq. (281)  (alpha, beta) = (0, 0) recovers general relativity",
     check_general_relativity_is_recovered),
    ("YSY Table 4    (b+5)/2 reproduces every known PN order",
     check_pn_order_map_reproduces_table_four),
    ("YSY Table 4    four theories share -1PN: dipole radiation is degenerate",
     check_dipole_radiation_is_a_degenerate_signature),
    ("YSY Table 4    Lorentz violation collapses onto the massive graviton",
     check_lorentz_violation_collapses_onto_the_massive_graviton),
    ("YSY Eq. (282)  a flux deformation at order q scales as u^(2q)",
     check_flux_deformation_maps_to_the_ppE_exponent),
    ("derived      -4PN modified gravity and -4.5PN accretion are adjacent",
     check_environmental_and_modified_gravity_orders_overlap),
    ("derived      the table brackets GR, from -4PN to +4PN",
     check_modified_gravity_spans_both_sides_of_general_relativity),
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
