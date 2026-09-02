"""Shared runner and constants for the fundamental-physics idea checks."""

import numpy as np

HBAR = 1.0545718e-34
C = 2.99792458e8
G = 6.674e-11
MSUN = 1.98892e30
EV = 1.602176634e-19
SOLAR_SECONDS = 4.925490947e-6
GROUND_SNR = 25.0
LISA_MBHB_SNR = 1000.0
NR_MISMATCH_FLOOR = 1.0e-4          # layer 10, catalogue_error_budgets.md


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
