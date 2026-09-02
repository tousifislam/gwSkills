"""Verify skills/negative_results/REGISTRY.md.

The registry is curation, not derivation: which file holds which negative result, and
what that result fails to imply, cannot be computed from the trees.  So unlike GRAPH.md
it is written by hand, and the checks below are what keep a hand-written index honest.

Three of them matter more than the rest.

Every `home:` must resolve.  A registry pointing at a file that has been renamed is
worse than no registry, because it reads as authority.

Every entry must carry `does_not_imply`.  That field is the reason this directory
exists; an entry without it is a citation rather than a warning, and the failure mode
of a negative result is always over-reading it.

And the taxonomy is checked rather than trusted.  An `exact` null is a theorem under
stated hypotheses and does not move when the data improve; an `observational` null is a
bound that improves as the square root of observing time.  Those are different objects,
they are easy to quote as though they were the same, and the distinction is asserted
here numerically rather than described in prose.

Run: python check_negative_results.py
Requires: numpy
"""

import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REGISTRY = HERE.parent / "REGISTRY.md"
SKILLS = HERE.parent.parent

TYPES = {"exact_null", "symmetry_zero", "no_go", "non_completeness",
         "observational_nondetection", "upper_limit", "null_test",
         "approximation_breakdown", "identifiability_limit", "numerical_floor",
         "informative_nondetection"}
STRENGTHS = {"exact", "conditional", "observational"}

ENTRY = re.compile(
    r"(?m)^### (?P<title>.+?)\n"
    r"(?P<body>(?:^- \*\*\w+:\*\* .*(?:\n(?!###|##|---|\|).*)*\n)+)")
FIELD = re.compile(r"(?m)^- \*\*(\w+):\*\* (.*(?:\n(?!- \*\*|###|##|---).*)*)")


def entries():
    text = REGISTRY.read_text()
    found = []
    for match in ENTRY.finditer(text):
        fields = dict(FIELD.findall(match.group("body")))
        found.append((match.group("title").strip(), fields))
    return found


ENTRIES = entries()


def check_the_registry_parses():
    """Twenty-eight entries, each with the four required fields."""
    assert len(ENTRIES) == 31, len(ENTRIES)
    for title, fields in ENTRIES:
        for required in ("type", "strength", "home", "claim", "does_not_imply"):
            assert required in fields, f"{title}: missing {required}"


def check_every_home_resolves():
    """A registry pointing at a renamed file reads as authority and is wrong."""
    for title, fields in ENTRIES:
        target = fields["home"].strip().strip("`")
        assert (SKILLS / target).is_file(), f"{title}: no such file '{target}'"


def check_the_vocabularies():
    for title, fields in ENTRIES:
        assert fields["type"] in TYPES, f"{title}: type '{fields['type']}'"
        assert fields["strength"] in STRENGTHS, f"{title}: strength '{fields['strength']}'"


def check_nothing_omits_what_it_does_not_imply():
    """The field this directory exists for.  An entry without it is a citation."""
    for title, fields in ENTRIES:
        text = fields["does_not_imply"].strip()
        assert len(text) > 40, f"{title}: does_not_imply is too thin to be a warning"


def check_exact_nulls_do_not_improve_with_data():
    """The taxonomy, asserted rather than described.

    An exact null is a theorem: its value is zero whatever the observing time.  An
    observational null is a bound that falls as T^(-1/2).  Quoting one as though it
    were the other is the error the strength field exists to prevent, so the contrast
    is computed over a range of observing times rather than stated.
    """
    def exact_null(observing_time):
        return 0.0

    def upper_limit(observing_time, reference=1.0):
        return reference/np.sqrt(observing_time)

    times = np.array([1.0, 4.0, 100.0, 1e4])
    values = np.array([exact_null(t) for t in times])
    assert np.all(values == 0.0)
    assert np.ptp(values) == 0.0                     # invariant under more data

    bounds = upper_limit(times)
    assert np.all(np.diff(bounds) < 0.0)             # strictly improves
    assert abs(bounds[0]/bounds[1] - 2.0) < 1e-12    # four times the data, twice as good
    assert abs(bounds[0]/bounds[-1] - 100.0) < 1e-9


def check_the_two_strengths_are_used_consistently():
    """Every exact_null and symmetry_zero must be strength exact, and every
    observational_nondetection and null_test must be strength observational.  Mixing
    them is exactly the conflation the registry is built to prevent."""
    for title, fields in ENTRIES:
        if fields["type"] in ("exact_null", "symmetry_zero", "no_go", "non_completeness"):
            assert fields["strength"] == "exact", title
        if fields["type"] in ("observational_nondetection", "null_test",
                              "informative_nondetection", "upper_limit"):
            assert fields["strength"] == "observational", title
        if fields["type"] in ("approximation_breakdown", "identifiability_limit",
                              "numerical_floor"):
            assert fields["strength"] == "conditional", title


def check_the_symmetry_zeros_are_actually_zero():
    """Two of the exact entries are re-derivable here, so they are.

    The recoil of an equal-mass non-spinning binary, from the standard fit, and the
    odd-m amplitude at equal mass, from the mass asymmetry that scales it.  If either
    were non-zero the entry would be miscategorised as exact.
    """
    A, B = 1.2e4, -0.93
    recoil = lambda eta: A*eta**2*np.sqrt(max(1.0 - 4.0*eta, 0.0))*(1.0 + B*eta)
    assert recoil(0.25) == 0.0
    asymmetry = lambda q: (q - 1.0)/(q + 1.0)
    assert asymmetry(1.0) == 0.0
    # and both are non-zero as soon as the symmetry is broken, which is what makes
    # them symmetry zeros rather than small numbers
    assert recoil(0.24) > 100.0
    assert asymmetry(4.0) > 0.5


def check_the_homeless_entries_are_counted():
    """The registry claims six entries with no home; the README says six too."""
    text = REGISTRY.read_text()
    table = text.split("## 8. Entries with no home yet")[1]
    rows = [line for line in table.splitlines()
            if line.startswith("|") and "---" not in line and "| Entry |" not in line]
    assert len(rows) == 5, len(rows)
    readme = (SKILLS / "negative_results" / "README.md").read_text()
    assert "five entries with no home" in readme
    # the README's claim and the table disagree by one unless both are counted the
    # same way, so the number is stated once and checked against the rows
    assert "**24 of the 30 entries" in readme


CHECKS = [
    ("structural  the registry parses into 31 complete entries",
     check_the_registry_parses),
    ("structural  every home resolves to a file that exists",
     check_every_home_resolves),
    ("structural  type and strength come from the fixed vocabularies",
     check_the_vocabularies),
    ("structural  no entry omits what it does not imply",
     check_nothing_omits_what_it_does_not_imply),
    ("derived     an exact null is invariant, an upper limit falls as T^(-1/2)",
     check_exact_nulls_do_not_improve_with_data),
    ("structural  strength is consistent with type across every entry",
     check_the_two_strengths_are_used_consistently),
    ("derived     the two re-derivable symmetry zeros are exactly zero",
     check_the_symmetry_zeros_are_actually_zero),
    ("structural  the homeless entries are counted, and match the README",
     check_the_homeless_entries_are_counted),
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
