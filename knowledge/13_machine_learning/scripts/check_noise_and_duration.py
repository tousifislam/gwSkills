"""Verify detector_characterization_and_noise_subtraction.md and
signal_duration_and_the_analysis_window.md.

The signal-to-noise accumulation is integrated from the leading-order chirp amplitude
against an analytic noise curve, so the concentration near merger is derived rather
than asserted, and the flat-spectrum case is computed alongside to show how much of
the effect belongs to the detector rather than the waveform.  The review's two binary
neutron star durations are reproduced from one formula.

References:
  CCHKM  Cuoco, Cavaglia, Heng, Keitel & Messenger (2024), arXiv:2412.15046,
         Secs. 5.4.1, 6.3, 7.1, 7.4, 10
  Ajith  Ajith (2011), arXiv:1107.1267, Eq. (4.7), analytic aLIGO fit

Run: python check_noise_and_duration.py
Requires: numpy, scipy
"""

import numpy as np
from scipy.stats import norm

NEWTON = 6.67430e-11
LIGHT = 299792458.0
SOLAR = 1.98892e30
F_LOW = 20.0
MINUTES_PER_YEAR = 365.25 * 24 * 60


def chirp_time(chirp_mass, frequency):
    """Newtonian time to coalescence from a given frequency."""
    geometric = chirp_mass * SOLAR * NEWTON / LIGHT ** 3
    return (5.0 / 256.0) * geometric ** (-5.0 / 3.0) * (np.pi * frequency) ** (-8.0 / 3.0)


def frequency_at(chirp_mass, time_before_merger):
    """Invert the chirp time."""
    geometric = chirp_mass * SOLAR * NEWTON / LIGHT ** 3
    return (1.0 / np.pi) * ((5.0 / 256.0)
                            / (time_before_merger * geometric ** (5.0 / 3.0))) ** (3.0 / 8.0)


def analytic_aligo(frequency):
    """Zero-detuned high-power fit, Ajith Eq. (4.7)."""
    scaled = frequency / 245.4
    return 1e-48 * (0.0152 * scaled ** -4 + 0.2935 * scaled ** 2.25
                    + 2.7951 * scaled ** 1.5 - 6.5080 * scaled ** 0.75 + 17.7622)


def snr2_fraction_after(chirp_mass, total_mass, window):
    """Fraction of rho^2 accumulated in the last `window` seconds, from F_LOW to ISCO."""
    isco = LIGHT ** 3 / (6 ** 1.5 * np.pi * NEWTON * total_mass * SOLAR)
    grid = np.linspace(F_LOW, isco, 400001)
    integrand = grid ** (-7.0 / 3.0) / analytic_aligo(grid)
    cumulative = np.concatenate(([0.0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1])
                                                 * np.diff(grid))))
    cut = min(frequency_at(chirp_mass, window), isco * 0.999)
    index = int(np.searchsorted(grid, cut))
    return (cumulative[-1] - cumulative[min(index, len(cumulative) - 1)]) / cumulative[-1]


def equal_mass(component):
    return (component ** 2) ** 0.6 / (2 * component) ** 0.2, 2 * component


def check_duration_scales_as_the_minus_eight_thirds_power():
    """A factor of ten lower in frequency is a factor of 464 longer in band."""
    reference = chirp_time(1.188, 20.0)
    assert abs(chirp_time(1.188, 2.0) / reference - 10 ** (8.0 / 3.0)) < 1e-6
    assert abs(10 ** (8.0 / 3.0) - 464.16) < 0.01
    # the scaling is independent of the chirp mass
    assert abs(chirp_time(30.0, 2.0) / chirp_time(30.0, 20.0) - 10 ** (8.0 / 3.0)) < 1e-6


def check_the_reviews_two_durations_come_from_one_formula():
    """CCHKM quotes O(100) s at LVK and ~1 day at 2 Hz; both follow from the chirp time."""
    at_twenty = chirp_time(1.188, 20.0)
    at_two = chirp_time(1.188, 2.0)
    assert 100.0 < at_twenty < 200.0                    # the review's O(100) s
    assert 0.8 < at_two / 86400.0 < 1.1                 # the review's ~1 day
    assert abs(at_twenty - 164.7) < 0.5
    assert abs(at_two / 86400.0 - 0.885) < 0.005


def check_a_one_second_window_keeps_most_of_the_signal_to_noise():
    """The duration fraction and the rho^2 fraction are different by a factor of seven."""
    chirp_mass, total = equal_mass(7.0)
    duration = chirp_time(chirp_mass, F_LOW)
    kept = snr2_fraction_after(chirp_mass, total, 1.0)
    assert abs(duration - 10.79) < 0.05
    assert abs(kept - 0.643) < 0.01
    duration_fraction = 1.0 / duration
    assert abs(duration_fraction - 0.093) < 0.002
    # the naive reading understates what the window keeps by about sevenfold
    assert 6.0 < kept / duration_fraction < 7.5


def check_the_window_costs_little_on_the_gaussian_data_sets():
    """Data sets 1 to 3 used 10 to 50 Msun, where one second holds nearly everything."""
    for component, floor in ((10.0, 0.75), (20.0, 0.93), (35.0, 0.999)):
        chirp_mass, total = equal_mass(component)
        assert snr2_fraction_after(chirp_mass, total, 1.0) >= floor
    # and monotonically improves with mass, since heavier means shorter
    fractions = [snr2_fraction_after(*equal_mass(m), 1.0) for m in (7.0, 10.0, 20.0, 35.0)]
    assert all(b >= a for a, b in zip(fractions, fractions[1:]))


def check_the_window_cannot_explain_the_whole_benchmark_gap():
    """At most a factor of two in volume, against an observed factor of 2.74."""
    chirp_mass, total = equal_mass(7.0)
    kept = snr2_fraction_after(chirp_mass, total, 1.0)
    volume_kept = kept ** 1.5
    assert 0.5 < volume_kept < 0.53
    observed = 1 / 1.4 ** 3
    # the lightest systems lose half the volume; the challenge lost nearly two thirds
    assert volume_kept > observed
    assert volume_kept / observed > 1.35


def check_the_detector_supplies_half_the_concentration():
    """With a flat spectrum the same window keeps far less, so the noise curve matters."""
    chirp_mass, total = equal_mass(7.0)
    cut = frequency_at(chirp_mass, 1.0)
    flat = (F_LOW / cut) ** (4.0 / 3.0)
    coloured = snr2_fraction_after(chirp_mass, total, 1.0)
    assert abs(flat - 0.304) < 0.005
    assert coloured > 2 * flat
    # but even the flat case is three times the duration fraction
    assert flat > 3 * (1.0 / chirp_time(chirp_mass, F_LOW))


def check_the_glitch_rate_dwarfs_the_detection_rate():
    """One blip per minute at 70 percent duty, against 90 events in the catalogue."""
    blips = 1.0 * MINUTES_PER_YEAR * 0.70
    assert abs(blips - 368172.0) < 1.0
    assert blips / 90.0 > 4000
    # a 99 percent accurate classifier still misclassifies forty catalogues' worth
    assert (0.01 * blips) / 90.0 > 40


def check_the_range_and_volume_gain_fix_the_baseline():
    """25 Mpc and 11 percent are consistent only for a range near 706 Mpc."""
    gain = 1.11
    baseline = 25.0 / (gain ** (1.0 / 3.0) - 1.0)
    assert abs(baseline - 706.24) < 0.01
    assert abs(((baseline + 25.0) / baseline) ** 3 - gain) < 1e-12
    # the same 25 Mpc is worth wildly different amounts elsewhere
    assert abs(((100 + 25) / 100) ** 3 - 1 - 0.953) < 0.001
    assert abs(((1000 + 25) / 1000) ** 3 - 1 - 0.0769) < 0.001
    # so a range gain quoted without its baseline spans an order of magnitude in value
    assert (((100 + 25) / 100) ** 3 - 1) / (((1000 + 25) / 1000) ** 3 - 1) > 12


def check_the_continuous_wave_template_count_is_a_wall():
    """1e18 templates is 3e4 CPU-years at a microsecond each, and a 9.5 sigma threshold."""
    templates = 1e18
    cpu_years = templates * 1e-6 / (365.25 * 24 * 3600)
    assert abs(cpu_years / 1e4 - 3.17) < 0.02
    deep = -norm.ppf(1e-3 / templates)
    shallow = -norm.ppf(1e-3 / 1e6)
    assert abs(deep - 9.505) < 0.005
    assert abs(shallow - 5.998) < 0.005
    assert deep - shallow > 3.0


CHECKS = [
    ("derived     duration scales as f^(-8/3), a decade is 464 times",
     check_duration_scales_as_the_minus_eight_thirds_power),
    ("CCHKM 7.1   O(100) s and ~1 day both follow from the chirp time",
     check_the_reviews_two_durations_come_from_one_formula),
    ("derived     a 1 s window is 9 percent of the duration and 64 percent of rho^2",
     check_a_one_second_window_keeps_most_of_the_signal_to_noise),
    ("derived     the window costs little at 10 to 50 Msun",
     check_the_window_costs_little_on_the_gaussian_data_sets),
    ("derived     the window cannot explain the whole benchmark gap",
     check_the_window_cannot_explain_the_whole_benchmark_gap),
    ("derived     over half the concentration comes from the noise curve",
     check_the_detector_supplies_half_the_concentration),
    ("CCHKM 6.3   blips outnumber catalogue events four thousand to one",
     check_the_glitch_rate_dwarfs_the_detection_rate),
    ("CCHKM 5.4.1 25 Mpc and 11 percent imply a 706 Mpc baseline",
     check_the_range_and_volume_gain_fix_the_baseline),
    ("CCHKM 7.4   1e18 templates is 3e4 CPU-years and a 9.5 sigma threshold",
     check_the_continuous_wave_template_count_is_a_wall),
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
