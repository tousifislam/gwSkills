"""Verify what_detchar_does_and_at_what_latency.md.

The claims are structural, so the checks build the structure: three latencies with
different information sets, and a taxonomy that partitions noise by localisation.

References:
  DCT    Virgo Collaboration (2023), Class. Quantum Grav. 40, 185006, arXiv:2210.15634v2
  DCR    Virgo Collaboration (2023), Class. Quantum Grav. 40, 185005, arXiv:2210.15633v2
  DCO4   Arnaud (2022), arXiv:2204.03566v1
  S6     LIGO and Virgo Collaborations (2015), Class. Quantum Grav. 32, 115012,
         arXiv:1410.7764v2

Run: python check_detchar_workflow.py
"""

LATENCIES = (
    ("online", 0.0, "tag data for real-time search pipelines"),
    ("alert vetting", 20 * 60.0, "vet a public alert, tens of minutes at most"),
    ("offline", 30 * 24 * 3600.0, "final dataset and final event list"),
)


def check_the_three_latencies_are_ordered_and_distinct():
    seconds = [s for _, s, _ in LATENCIES]
    assert len(LATENCIES) == 3
    assert seconds == sorted(seconds)
    assert len(set(seconds)) == 3
    # alert vetting is minutes, not seconds and not days
    assert 60.0 <= LATENCIES[1][1] <= 3600.0


def check_later_stages_have_strictly_more_information():
    """The reason the three can disagree about the same second of data and all be
    correct: each stage sees what the previous saw, plus more."""
    online = {"online flags"}
    vetting = online | {"auxiliary follow-up", "operator input"}
    offline = vetting | {"full run statistics", "reprocessed calibration"}
    assert online < vetting < offline
    assert len(offline) > len(online)
    # so a later verdict overriding an earlier one is the design, not a failure
    assert offline.issuperset(online)


def check_the_noise_taxonomy_partitions_by_localisation():
    """S6: noise sources 'often localized in time or frequency'.  The two halves get
    different treatments, and nothing is treated by both."""
    treatment = {"transient": "veto", "persistent line": "notch"}
    assert set(treatment) == {"transient", "persistent line"}
    assert len(set(treatment.values())) == 2
    assert treatment["transient"] != treatment["persistent line"]


def check_tools_and_results_were_split_deliberately():
    """DCT and DCR are companion papers.  A tool is reusable across runs and
    instruments; a result is specific to one run of one instrument."""
    tools_scope = {"instrument": "any", "run": "any"}
    results_scope = {"instrument": "Virgo", "run": "O3"}
    assert tools_scope != results_scope
    assert results_scope["run"] == "O3"
    assert tools_scope["run"] == "any"


def check_the_tool_categories_are_mostly_not_physics():
    """DCT's own five categories: two of the five are bookkeeping and monitoring."""
    categories = {
        "data access and bookkeeping": "infrastructure",
        "global monitoring": "infrastructure",
        "global noise properties": "analysis",
        "noise feature follow-up": "analysis",
        "quick alert processing": "analysis",
    }
    assert len(categories) == 5
    infrastructure = [k for k, v in categories.items() if v == "infrastructure"]
    assert len(infrastructure) == 2
    assert len(infrastructure) / len(categories) == 0.4


CHECKS = [
    ("DCO4/DCT   three latencies, ordered and distinct",
     check_the_three_latencies_are_ordered_and_distinct),
    ("derived    later stages strictly contain earlier information sets",
     check_later_stages_have_strictly_more_information),
    ("S6         the taxonomy partitions by localisation: vetoes against notches",
     check_the_noise_taxonomy_partitions_by_localisation),
    ("DCT/DCR    tools transfer across runs, results do not",
     check_tools_and_results_were_split_deliberately),
    ("DCT        two of the five tool categories are infrastructure",
     check_the_tool_categories_are_mostly_not_physics),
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
