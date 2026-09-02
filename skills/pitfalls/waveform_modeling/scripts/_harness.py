"""Shared runner for the pitfall checks.

A pitfall check does not verify a statement; it constructs the case where the tempting
inference gives the wrong answer and measures how wrong.  A warning nobody has made
spring is a warning nobody needs to believe.
"""


def run(checks):
    failures = 0
    for label, check in checks:
        try:
            check()
            print(f"  PASS  {label}")
        except AssertionError as exc:
            failures += 1
            print(f"  FAIL  {label}  ({exc})")
    print()
    if failures:
        print(f"{failures} of {len(checks)} checks failed")
        raise SystemExit(1)
    print(f"all {len(checks)} checks passed")
