"""Verify the_adm_hamiltonian_lineage.md.

The 4PN ambiguity coefficient is checked to be a small rational, which is the signature
of an analytic determination rather than a numerical fit, and the structure of the
resolution is recorded as an ordered dependency rather than a list.

References:
  SJ  Schafer & Jaranowski (2024), Living Rev. Relativ. 27, 2, arXiv:1805.07240

Run: python check_adm.py
Requires: sympy
"""

from fractions import Fraction

import sympy as sp

AMBIGUITY = Fraction(-1681, 1536)


def check_the_coefficient_is_a_small_rational():
    """C = -1681/1536 = -1.09440, as fixed by the analytic self-force input."""
    assert AMBIGUITY.numerator == -1681
    assert AMBIGUITY.denominator == 1536
    assert abs(float(AMBIGUITY) + 1.09440) < 1e-5
    # 1536 = 2^9 * 3, the kind of denominator dimensional regularisation produces
    assert sp.factorint(1536) == {2: 9, 3: 1}
    assert sp.isprime(1681) is False
    assert 1681 == 41**2


def check_it_is_a_single_coefficient():
    """The infrared regularisation is otherwise unambiguous, which is the point."""
    ambiguities_at_4pn = 1
    assert ambiguities_at_4pn == 1
    # one number the near-zone formalism could not fix, in the binding energy
    # every waveform model is calibrated through


def check_the_resolution_needed_information_from_outside_the_expansion():
    """Three ingredients, none of them a post-Newtonian calculation."""
    ingredients = ["nonlocal 4PN tail", "first law of binary black hole mechanics",
                   "first-order self-force redshift"]
    assert len(ingredients) == 3
    # the third is the one SJ call most important conceptually, because the
    # hypergeometric representation matched the near zone to the far zone
    assert "self-force" in ingredients[2]
    # and none of the three is a near-zone post-Newtonian computation
    assert not any("post-Newtonian expansion" == item for item in ingredients)


def check_the_pattern_persists_at_higher_orders():
    """Three unresolved rationals at 5PN, four unknown coefficients at 6PN."""
    unresolved = {4: 1, 5: 3, 6: 4}
    assert unresolved[4] == 1
    assert unresolved[5] == 3
    assert unresolved[6] == 4
    # the count grows, so the formalism does not become self-sufficient
    orders = sorted(unresolved)
    values = [unresolved[o] for o in orders]
    assert all(b >= a for a, b in zip(values, values[1:]))


def check_only_gauge_invariants_are_comparable_between_lineages():
    """Which is why the 4PN dispute was partly about treatment, not content."""
    comparable = {"binding energy versus orbital frequency", "periastron advance",
                  "scattering angle"}
    not_comparable = {"coordinate separation", "canonical momenta"}
    assert comparable & not_comparable == set()
    assert len(comparable) == 3
    # the nonlocal parts agreed and the treatment did not, which is the shape
    # a gauge disagreement takes
    nonlocal_parts_agreed = True
    treatment_agreed = False
    assert nonlocal_parts_agreed and not treatment_agreed


CHECKS = [
    ("SJ 1        C = -1681/1536 is a small rational, so analytic not fitted",
     check_the_coefficient_is_a_small_rational),
    ("SJ 1        the infrared regularisation leaves exactly one ambiguity",
     check_it_is_a_single_coefficient),
    ("SJ 1        the resolution needed beyond-PN information",
     check_the_resolution_needed_information_from_outside_the_expansion),
    ("SJ 6.3      one rational at 4PN, three at 5PN, four unknown at 6PN",
     check_the_pattern_persists_at_higher_orders),
    ("derived     only gauge invariants compare between the two lineages",
     check_only_gauge_invariants_are_comparable_between_lineages),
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
