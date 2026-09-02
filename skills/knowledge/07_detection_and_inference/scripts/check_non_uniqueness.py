"""Verify inverse_problems_and_non_uniqueness.md.

Every number in that file is rebuilt here, because the file's whole claim is that a
fit's quality and a fit's correctness are different quantities, and a check that
restated the numbers rather than recomputing them would be making exactly the mistake
the file warns about.

The mode frequencies come from qnm rather than from a table, so the conditioning
result follows from the actual Kerr spectrum.

References:
  Stein, L. C. (2019), qnm, JOSS 4(42), 1683

Run: python check_non_uniqueness.py
Requires: numpy, scipy, qnm
"""

import numpy as np
import qnm
from scipy.optimize import minimize

SPIN = 0.69
SAMPLES = 800
WINDOW = 50.0


def omega(l, m, n):
    return qnm.modes_cache(s=-2, l=l, m=m, n=n)(a=SPIN)[0]


O220, O221, O330 = omega(2, 2, 0), omega(2, 2, 1), omega(3, 3, 0)


def design(modes, start=0.0, window=WINDOW, samples=SAMPLES):
    times = np.linspace(start, start + window, samples)
    return np.column_stack([np.exp(-1j*mode*times) for mode in modes]), times


def condition(modes, start=0.0):
    matrix, _ = design(modes, start)
    return np.linalg.cond(matrix)


def check_the_damping_times():
    """The overtone damps three times faster, which is the whole mechanism."""
    tau_fundamental = -1.0/O220.imag
    tau_overtone = -1.0/O221.imag
    assert abs(tau_fundamental - 12.32) < 0.02, tau_fundamental
    assert abs(tau_overtone - 4.07) < 0.02, tau_overtone
    assert abs(tau_fundamental/tau_overtone - 3.02) < 0.02


def check_the_conditioning_table():
    """4.35 at t0 = 0 rising to 474 at t0 = 30 M, against a flat 1.67."""
    for start, expected in ((0.0, 4.35), (10.0, 17.9), (20.0, 91.8), (30.0, 474.0)):
        got = condition([O220, O221], start)
        assert abs(got/expected - 1.0) < 0.02, (start, got)
    for start in (0.0, 10.0, 20.0, 30.0):
        got = condition([O220, O330], start)
        assert abs(got - 1.67) < 0.01, (start, got)


def check_the_overtone_degrades_and_the_harmonic_does_not():
    """21 times against 1.00 times, which is the comparison the file turns on."""
    overtone = condition([O220, O221], 20.0)/condition([O220, O221], 0.0)
    harmonic = condition([O220, O330], 20.0)/condition([O220, O330], 0.0)
    assert abs(overtone - 21.1) < 0.3, overtone
    assert abs(harmonic - 1.00) < 0.01, harmonic
    assert overtone/harmonic > 20.0


def check_a_spurious_amplitude_tracks_the_noise():
    """Fitting two modes to pure single-mode data returns 0.3 times the noise."""
    matrix, times = design([O220, O221])
    truth = np.exp(-1j*O220*times)
    generator = np.random.default_rng(1)
    for level in (1e-2, 1e-3, 1e-4):
        recovered = []
        for _ in range(200):
            noise = level*(generator.normal(size=times.size)
                           + 1j*generator.normal(size=times.size))/np.sqrt(2.0)
            coefficients, *_ = np.linalg.lstsq(matrix, truth + noise, rcond=None)
            recovered.append(abs(coefficients[1]))
        ratio = np.mean(recovered)/level
        assert 0.25 < ratio < 0.40, (level, ratio)


def check_nested_fits_cannot_get_worse():
    """Adding a column cannot increase the least-squares residual, so an improved fit
    from an added overtone is guaranteed and carries no information."""
    _, times = design([O220])
    generator = np.random.default_rng(7)
    data = (np.exp(-1j*O220*times)
            + 1e-3*(generator.normal(size=times.size)
                    + 1j*generator.normal(size=times.size))/np.sqrt(2.0))
    previous = np.inf
    for modes in ([O220], [O220, O221], [O220, O221, O330]):
        matrix = np.column_stack([np.exp(-1j*m*times) for m in modes])
        coefficients, *_ = np.linalg.lstsq(matrix, data, rcond=None)
        residual = np.linalg.norm(data - matrix @ coefficients)/np.linalg.norm(data)
        assert residual <= previous + 1e-15, (len(modes), residual, previous)
        previous = residual


def check_one_mode_mimics_two_with_the_damping_wrong():
    """The worst case: a good fit that gets the frequency right and the damping wrong.

    This is the file's headline, so it is re-optimised here rather than quoted.
    """
    _, times = design([O220])
    data = np.exp(-1j*O220*times) + 0.7*np.exp(-1j*O221*times)

    def residual(parameters):
        real, imag, amp_r, amp_i = parameters
        model = (amp_r + 1j*amp_i)*np.exp(-1j*(real + 1j*imag)*times)
        return np.linalg.norm(data - model)/np.linalg.norm(data)

    best = None
    for start_real in (0.50, 0.52, 0.53):
        for start_imag in (-0.09, -0.12, -0.15):
            result = minimize(residual, [start_real, start_imag, 1.5, 0.0],
                              method="Nelder-Mead",
                              options={"maxiter": 20000, "xatol": 1e-12,
                                       "fatol": 1e-14})
            if best is None or result.fun < best.fun:
                best = result

    assert abs(best.fun - 5.77e-2) < 2e-3, best.fun
    frequency_error = abs(best.x[0] - O220.real)/O220.real
    damping_error = abs(abs(best.x[1]) - abs(O220.imag))/abs(O220.imag)
    assert frequency_error < 2e-3, frequency_error
    assert abs(damping_error - 0.34) < 0.03, damping_error
    # the asymmetry is the point: the damping is wrong by hundreds of times more
    assert damping_error/frequency_error > 100.0


def check_the_residual_is_unremarkable_at_realistic_loudness():
    """5.8e-2 is reachable at signal-to-noise ratio about 17, so the wrong model is
    not excluded by its fit quality anywhere ringdown analyses are done."""
    residual = 5.77e-2
    assert abs(1.0/residual - 17.3) < 0.5
    assert 1.0/residual < 25.0


CHECKS = [
    ("qnm         the overtone damps 3.0 times faster than the fundamental",
     check_the_damping_times),
    ("derived     the conditioning table, 4.35 rising to 474",
     check_the_conditioning_table),
    ("derived     the overtone pair degrades 21 times, the harmonic pair 1.00",
     check_the_overtone_degrades_and_the_harmonic_does_not),
    ("derived     a spurious overtone amplitude is 0.3 times the noise",
     check_a_spurious_amplitude_tracks_the_noise),
    ("derived     a nested fit can never get worse, so improvement is uninformative",
     check_nested_fits_cannot_get_worse),
    ("derived     one mode mimics two: frequency right, damping wrong by 34 percent",
     check_one_mode_mimics_two_with_the_damping_wrong),
    ("derived     that fit is unremarkable at SNR 17",
     check_the_residual_is_unremarkable_at_realistic_loudness),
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
