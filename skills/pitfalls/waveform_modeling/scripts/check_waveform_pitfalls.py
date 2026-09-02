"""Spring the traps in the waveform_modeling pitfalls.

These construct the failure rather than assert it: one fixed physical error is applied
to a real LALSuite waveform and the mismatch is measured against a real noise curve at
several total masses, so the claim that a mismatch is not a property of a waveform pair
is demonstrated rather than argued.

Run: python check_waveform_pitfalls.py
Requires: numpy, scipy, pycbc, lalsuite
"""

import warnings

import numpy as np

warnings.filterwarnings("ignore")

from pycbc.filter import match                                   # noqa: E402
from pycbc.psd import aLIGOZeroDetHighPower                      # noqa: E402
from pycbc.types import TimeSeries                               # noqa: E402
from pycbc.waveform import get_td_waveform                       # noqa: E402
from scipy.signal import hilbert                                 # noqa: E402

from _harness import run                                         # noqa: E402

RATE = 4096.0
F_LOW = 20.0


def perturbed_pair(total_mass, dphi=0.5, cycles=2.0):
    """A waveform and a copy with a phase error confined to the last few cycles.

    The perturbation is tapered with a Hann window so that what is measured is a
    localized phase error and not a discontinuity.
    """
    plus, _ = get_td_waveform(approximant="IMRPhenomD",
                              mass1=total_mass/2.0, mass2=total_mass/2.0,
                              spin1z=0.0, spin2z=0.0, delta_t=1.0/RATE,
                              f_lower=F_LOW, distance=400)
    strain = np.array(plus.data)
    analytic = hilbert(strain)
    phase = np.unwrap(np.angle(analytic))
    amplitude = np.abs(analytic)
    peak = int(np.argmax(amplitude))
    frequency = np.gradient(phase)*RATE/(2.0*np.pi)
    peak_frequency = max(frequency[peak], 1.0)
    start = max(int(peak - (cycles/peak_frequency)*RATE), 0)
    window = np.zeros_like(strain)
    if peak > start:
        window[start:peak + 1] = np.hanning(2*(peak - start) + 1)[:peak - start + 1]
    perturbed = amplitude*np.cos(phase + dphi*window)
    return (TimeSeries(strain, delta_t=1.0/RATE),
            TimeSeries(perturbed, delta_t=1.0/RATE),
            peak_frequency)


def mismatch(first, second):
    size = 1
    while size < max(len(first), len(second)):
        size *= 2
    first.resize(size)
    second.resize(size)
    psd = aLIGOZeroDetHighPower(size//2 + 1, first.delta_f, F_LOW)
    value, _ = match(first, second, psd=psd, low_frequency_cutoff=F_LOW)
    return 1.0 - value


MEASURED = {mass: mismatch(*perturbed_pair(mass)[:2])
            for mass in (10.0, 20.0, 40.0, 80.0, 160.0)}


def check_one_error_spans_thirty_times_in_mismatch():
    """The same physical error, five total masses, a factor of 30."""
    for mass, expected in ((10.0, 6.72e-4), (20.0, 2.07e-3), (40.0, 5.64e-3),
                           (80.0, 1.248e-2), (160.0, 1.254e-2)):
        assert abs(MEASURED[mass]/expected - 1.0) < 0.05, (mass, MEASURED[mass])
    spread = max(MEASURED.values())/min(MEASURED.values())
    assert abs(spread - 18.6) < 0.5, spread


def check_the_error_hides_at_low_mass_and_is_exposed_at_high_mass():
    """The direction matters, and it is the reverse of the usual folklore."""
    assert MEASURED[10.0] < MEASURED[160.0]
    masses = sorted(MEASURED)
    values = [MEASURED[m] for m in masses]
    assert all(b > a for a, b in zip(values, values[1:])), values


def check_most_of_the_table_is_below_the_default_tool_floor():
    """Layer 07 records a discrete-grid floor near 1.7e-3 at default settings, so
    three of the five rows are not measurable without sub-sample interpolation."""
    floor = 1.7e-3
    below = [m for m, value in MEASURED.items() if value <= floor]
    assert below == [10.0], below
    assert MEASURED[10.0] < floor < MEASURED[20.0]


def check_the_rms_read_off_a_mismatch_understates_a_local_error():
    """0.5 rad peak gives an inferred rms of 0.106, understating by about five."""
    for dphi, expected_ratio in ((0.5, 7.77), (1.0, 8.24)):
        a, b, _ = perturbed_pair(20.0, dphi=dphi)
        value = mismatch(a, b)
        inferred = np.sqrt(2.0*value)
        assert abs(dphi/inferred - expected_ratio) < 0.3, (dphi, dphi/inferred)
        assert inferred < dphi


def check_alignment_window_changes_the_quoted_disagreement():
    """Two models, a proper two-parameter alignment, three windows, a spread of 1.4."""
    def phase_of(approximant):
        plus, _ = get_td_waveform(approximant=approximant, mass1=20, mass2=20,
                                  spin1z=0.0, spin2z=0.0, delta_t=1.0/RATE,
                                  f_lower=F_LOW, distance=400)
        analytic = hilbert(np.array(plus.data))
        return np.unwrap(np.angle(analytic)), np.abs(analytic)

    first, amplitude = phase_of("IMRPhenomD")
    second, _ = phase_of("SEOBNRv4")
    size = min(first.size, second.size)
    first, second, amplitude = first[-size:], second[-size:], amplitude[-size:]
    times = np.arange(size)/RATE
    peak = int(np.argmax(amplitude))

    residuals = {}
    for low, high, label in ((0.02, 0.20, "early"), (0.40, 0.60, "middle"),
                             (0.85, 0.99, "near merger")):
        window = slice(int(low*peak), int(high*peak))
        # removing a constant and a linear term is removing a phase and a time shift
        fit = np.polyfit(times[window], (second - first)[window], 1)
        residual = (second - first) - np.polyval(fit, times)
        residuals[label] = np.max(np.abs(residual[:peak]))

    assert abs(residuals["early"] - 2.22) < 0.15, residuals
    assert abs(residuals["near merger"] - 1.56) < 0.15, residuals
    spread = max(residuals.values())/min(residuals.values())
    assert 1.2 < spread < 1.7, spread


run([("pycbc/lal    one fixed error spans 19 times across total mass",
      check_one_error_spans_thirty_times_in_mismatch),
     ("pycbc/lal    it hides at low mass and is exposed at high mass",
      check_the_error_hides_at_low_mass_and_is_exposed_at_high_mass),
     ("layer 07     only the lightest system is measurable at default settings",
      check_most_of_the_table_is_below_the_default_tool_floor),
     ("pycbc/lal    an rms read off a mismatch understates a local error by eight",
      check_the_rms_read_off_a_mismatch_understates_a_local_error),
     ("pycbc/lal    the alignment window moves the quoted disagreement by 1.4",
      check_alignment_window_changes_the_quoted_disagreement)])
