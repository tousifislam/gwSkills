"""Shared runner for the ideas check scripts.

An idea file carries a derived number: the size of its gap.  These scripts rebuild
that number from the definition rather than restating it, so a gap that was quoted
wrong fails here instead of being cited.

Requirements shared across this domain, all from
skills/knowledge/03_waveform_modelling/waveform_accuracy_requirements.md:

  single source        1 - M  <=  1 / rho^2
  population of N_s    1 - M  <=  1 / (N_s rho^2)

and from skills/knowledge/10_numerical_relativity/catalogue_error_budgets.md the
truncation mismatch floor of the SXS catalogue, 1e-4.
"""

import numpy as np

NR_MISMATCH_FLOOR = 1.0e-4          # layer 10, catalogue_error_budgets.md
GROUND_SNR = 25.0                   # a loud current-generation event
LISA_MBHB_SNR = 1000.0              # LWG Sec. 2.1.2, heavy seeds
STACKED_SOURCES = 10                # LWG Sec. 3.2.2


def mismatch_target(snr, sources=1):
    """The accuracy requirement.  Quadratic in SNR, linear in the number stacked."""
    return 1.0/(sources*snr**2)


def dephasing(mismatch):
    """The rms phase error corresponding to a mismatch.

    For a small phase perturbation the mismatch is half its variance, so the phase
    goes as the square root.  This is why a factor of 1000 in mismatch is only 31.6
    in the quantity a modeller actually controls.
    """
    return np.sqrt(2.0*mismatch)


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
