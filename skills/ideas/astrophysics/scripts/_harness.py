"""Shared runner and constants for the astrophysics idea checks."""

import numpy as np

SOLAR_SECONDS = 4.925490947e-6
YEAR = 3.15576e7
H0_KM_S_MPC = 67.4
OMEGA_M = 0.315
OMEGA_L = 0.685
EDDINGTON_EFOLD_MYR = 45.0          # radiative efficiency 0.1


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
