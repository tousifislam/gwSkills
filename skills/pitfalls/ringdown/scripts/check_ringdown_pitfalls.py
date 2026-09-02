"""Spring the traps in the ringdown pitfalls.

The mode frequencies come from qnm rather than a table, and each check constructs the
situation in which the tempting inference gives the wrong answer.

Run: python check_ringdown_pitfalls.py
Requires: numpy, scipy, qnm
"""

import numpy as np
import qnm
from scipy.optimize import minimize

from _harness import run

SPIN = 0.69
SAMPLES = 800
WINDOW = 50.0


def omega(l, m, n):
    return qnm.modes_cache(s=-2, l=l, m=m, n=n)(a=SPIN)[0]


O220, O221, O330 = omega(2, 2, 0), omega(2, 2, 1), omega(3, 3, 0)


def times(start=0.0):
    return np.linspace(start, start + WINDOW, SAMPLES)


def condition(modes, start=0.0):
    grid = times(start)
    return np.linalg.cond(np.column_stack([np.exp(-1j*m*grid) for m in modes]))


def check_adding_a_mode_can_never_worsen_the_fit():
    """The improvement is guaranteed before any data are seen, so it is uninformative."""
    grid = times()
    generator = np.random.default_rng(7)
    data = (np.exp(-1j*O220*grid)
            + 1e-3*(generator.normal(size=grid.size)
                    + 1j*generator.normal(size=grid.size))/np.sqrt(2.0))
    previous = np.inf
    for modes in ([O220], [O220, O221], [O220, O221, O330]):
        matrix = np.column_stack([np.exp(-1j*m*grid) for m in modes])
        coefficients, *_ = np.linalg.lstsq(matrix, data, rcond=None)
        residual = np.linalg.norm(data - matrix @ coefficients)/np.linalg.norm(data)
        assert residual <= previous + 1e-15, (len(modes), residual, previous)
        previous = residual


def check_a_fit_to_data_with_no_overtone_returns_one():
    """0.3 times the noise, at every noise level, so the threshold is a third."""
    grid = times()
    matrix = np.column_stack([np.exp(-1j*m*grid) for m in (O220, O221)])
    truth = np.exp(-1j*O220*grid)
    generator = np.random.default_rng(1)
    for level in (1e-2, 1e-3, 1e-4):
        recovered = []
        for _ in range(200):
            noise = level*(generator.normal(size=grid.size)
                           + 1j*generator.normal(size=grid.size))/np.sqrt(2.0)
            coefficients, *_ = np.linalg.lstsq(matrix, truth + noise, rcond=None)
            recovered.append(abs(coefficients[1]))
        assert 0.25 < np.mean(recovered)/level < 0.40, (level, np.mean(recovered)/level)


def check_one_mode_mimics_two_with_the_damping_wrong():
    """A good fit and the wrong physics: frequency to 0.08 percent, damping off 34."""
    grid = times()
    data = np.exp(-1j*O220*grid) + 0.7*np.exp(-1j*O221*grid)

    def residual(parameters):
        real, imag, amp_r, amp_i = parameters
        model = (amp_r + 1j*amp_i)*np.exp(-1j*(real + 1j*imag)*grid)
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
    assert frequency_error < 2e-3
    assert abs(damping_error - 0.34) < 0.03
    assert damping_error/frequency_error > 100.0
    # and it is unremarkable at the loudness ringdown analyses are done at
    assert abs(1.0/best.fun - 17.3) < 0.5


def check_starting_later_makes_the_overtone_fit_worse_conditioned():
    """21 times worse by t0 = 20 M, while the harmonic fit does not move."""
    assert abs(condition([O220, O221], 20.0)/condition([O220, O221], 0.0) - 21.1) < 0.3
    assert abs(condition([O220, O330], 20.0)/condition([O220, O330], 0.0) - 1.00) < 0.01
    for start, expected in ((0.0, 4.35), (10.0, 17.9), (20.0, 91.8), (30.0, 474.0)):
        assert abs(condition([O220, O221], start)/expected - 1.0) < 0.02, start
    for start in (0.0, 10.0, 20.0, 30.0):
        assert abs(condition([O220, O330], start) - 1.67) < 0.01


def check_the_cause_is_a_damping_time():
    """The overtone damps three times faster, which is why later is worse."""
    fundamental = -1.0/O220.imag
    overtone = -1.0/O221.imag
    assert abs(fundamental - 12.32) < 0.02
    assert abs(overtone - 4.07) < 0.02
    assert abs(fundamental/overtone - 3.02) < 0.02
    # by t0 = 20 M the overtone has decayed through five of its own damping times
    assert abs(20.0/overtone - 4.91) < 0.05


def check_the_spherical_channel_is_mostly_contamination():
    """Contamination equals signal at A22/A32 = 14.4, and the real ratio is 22 to 49."""
    leakage = 0.069                       # (2,2) spheroidal power in the l = 3 channel
    equal_at = 1.0/leakage
    assert abs(equal_at - 14.4) < 0.2, equal_at
    for measured, expected in ((22.0, 1.5), (49.0, 3.4)):
        assert abs(measured/equal_at - expected) < 0.1, measured
    # so the channel is between 1.5 and 3.4 times more contamination than signal
    assert 22.0/equal_at > 1.0


def check_the_mixing_vanishes_at_zero_spin():
    """Which is why a low-spin test will not reveal the problem."""
    zero = qnm.modes_cache(s=-2, l=2, m=2, n=0)(a=0.0)[2]
    spinning = qnm.modes_cache(s=-2, l=2, m=2, n=0)(a=SPIN)[2]
    off_diagonal_zero = np.sum(np.abs(zero[1:]))
    off_diagonal_spin = np.sum(np.abs(spinning[1:]))
    assert off_diagonal_zero < 1e-10, off_diagonal_zero
    assert off_diagonal_spin > 1e-2, off_diagonal_spin


run([("derived      adding a mode can never worsen the fit, so improvement is free",
      check_adding_a_mode_can_never_worsen_the_fit),
     ("derived      a fit to data with no overtone returns 0.3 times the noise",
      check_a_fit_to_data_with_no_overtone_returns_one),
     ("derived      one mode mimics two: frequency right, damping wrong by 34 percent",
      check_one_mode_mimics_two_with_the_damping_wrong),
     ("qnm          starting later degrades the overtone fit 21 times, harmonic 1.00",
      check_starting_later_makes_the_overtone_fit_worse_conditioned),
     ("qnm          the cause is a damping time, 4.07 M against 12.32 M",
      check_the_cause_is_a_damping_time),
     ("layer 03/04  the spherical (3,2) channel is 1.5 to 3.4 times contamination",
      check_the_spherical_channel_is_mostly_contamination),
     ("qnm          the mixing is exactly zero at zero spin",
      check_the_mixing_vanishes_at_zero_spin)])
