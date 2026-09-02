"""Shared runner and constants for the data-analysis idea checks.

The requirement that governs this domain is the same one that governs waveform
modelling, restated: at signal-to-noise ratio rho the statistical width goes as 1/rho
while everything that is a property of the model does not.  Every derived number below
follows from that asymmetry.
"""

import numpy as np

GROUND_SNR = 25.0
LISA_MBHB_SNR = 1000.0
YEAR = 3.15576e7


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
