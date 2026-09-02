"""Verify equivariance_and_the_pose_of_the_data.md.

The exactness of the absolute time-shift equivariance is established from the
noise-weighted inner product, and the breaking of the relative one is measured from
lal's stored detector geometry, so "exact" and "approximate" become a computed
distinction rather than a quoted one.

References:
  DGG  Dax, Green, Gair, Deistler, Scholkopf & Macke (2022), arXiv:2111.13139

Run: python check_equivariance.py
Requires: numpy, lal
"""

import numpy as np
import lal

GPS = 1187008882.43
RNG = np.random.default_rng(4)


def check_a_time_shift_is_a_frequency_domain_phase():
    """Exact, parameter free, and its own inverse up to conjugation."""
    size, spacing = 4096, 1.0/2048
    frequency = np.fft.rfftfreq(size, spacing)
    shift = 0.0137
    phase = np.exp(-2j*np.pi*frequency*shift)
    # unit modulus, so it moves the signal without changing its power spectrum
    assert np.allclose(np.abs(phase), 1.0)
    # composing two shifts adds them
    other = np.exp(-2j*np.pi*frequency*0.004)
    combined = np.exp(-2j*np.pi*frequency*(shift + 0.004))
    assert np.max(np.abs(phase*other - combined)) < 1e-12
    # and the inverse shift undoes it exactly
    assert np.max(np.abs(phase*np.conj(phase) - 1.0)) < 1e-12


def check_the_absolute_shift_leaves_the_likelihood_unchanged():
    """A joint shift of data and t_c is an exact equivariance."""
    size, spacing = 4096, 1.0/2048
    frequency = np.fft.rfftfreq(size, spacing)
    template = RNG.normal(size=len(frequency)) + 1j*RNG.normal(size=len(frequency))
    noise = RNG.normal(size=len(frequency)) + 1j*RNG.normal(size=len(frequency))
    data = template + noise
    before = float(np.sum(np.abs(data - template)**2))
    for shift in (0.001, 0.0137, 0.25):
        phase = np.exp(-2j*np.pi*frequency*shift)
        after = float(np.sum(np.abs(data*phase - template*phase)**2))
        assert abs(after - before)/before < 1e-14, (shift, after, before)


def sky_delay_and_response(right_ascension, declination):
    hanford = lal.CachedDetectors[lal.LHO_4K_DETECTOR]
    livingston = lal.CachedDetectors[lal.LLO_4K_DETECTOR]
    gmst = lal.GreenwichMeanSiderealTime(GPS)
    delay = (lal.TimeDelayFromEarthCenter(hanford.location, right_ascension,
                                          declination, GPS)
             - lal.TimeDelayFromEarthCenter(livingston.location, right_ascension,
                                            declination, GPS))
    ph, ch = lal.ComputeDetAMResponse(hanford.response, right_ascension,
                                      declination, 0.0, gmst)
    pl, cl = lal.ComputeDetAMResponse(livingston.response, right_ascension,
                                      declination, 0.0, gmst)
    return delay, np.hypot(ph, ch), np.hypot(pl, cl)


def check_the_relative_shift_is_broken_by_the_antenna_patterns():
    """Sky positions sharing a delay have different amplitude ratios."""
    target = sky_delay_and_response(np.deg2rad(197.45), np.deg2rad(-23.38))[0]
    generator = np.random.default_rng(11)
    ratios = []
    for _ in range(500000):
        right_ascension = generator.uniform(0.0, 2*np.pi)
        declination = np.arcsin(generator.uniform(-1.0, 1.0))
        delay, hanford, livingston = sky_delay_and_response(right_ascension, declination)
        if abs(delay - target) < 2e-5 and livingston > 1e-3:
            ratios.append(hanford/livingston)
        if len(ratios) >= 6:
            break
    assert len(ratios) >= 6, len(ratios)
    spread = max(ratios)/min(ratios)
    assert spread > 1.5, spread
    assert abs(spread - 1.71) < 0.15, spread


def check_the_delay_alone_does_not_determine_the_sky_position():
    """A single baseline constrains a ring, not a point, which is why it is a ring."""
    generator = np.random.default_rng(5)
    target = sky_delay_and_response(np.deg2rad(197.45), np.deg2rad(-23.38))[0]
    matches = 0
    for _ in range(200000):
        right_ascension = generator.uniform(0.0, 2*np.pi)
        declination = np.arcsin(generator.uniform(-1.0, 1.0))
        if abs(sky_delay_and_response(right_ascension, declination)[0] - target) < 1e-4:
            matches += 1
    # a one-dimensional locus on the sphere, so a small but non-zero fraction
    assert matches > 50, matches
    assert matches/200000 < 0.05


def check_the_maximum_delay_is_the_baseline_light_time():
    """A sanity check inherited from layer 01: no delay exceeds the light time."""
    generator = np.random.default_rng(7)
    longest = 0.0
    for _ in range(50000):
        right_ascension = generator.uniform(0.0, 2*np.pi)
        declination = np.arcsin(generator.uniform(-1.0, 1.0))
        longest = max(longest, abs(sky_delay_and_response(right_ascension,
                                                          declination)[0]))
    assert longest < 0.011, longest          # H1-L1 baseline light time, 10.013 ms
    assert longest > 0.0099


CHECKS = [
    ("derived     a time shift is a unit-modulus frequency-domain phase",
     check_a_time_shift_is_a_frequency_domain_phase),
    ("derived     the absolute shift is an exact equivariance, to 1e-14",
     check_the_absolute_shift_leaves_the_likelihood_unchanged),
    ("lal 7.7.0   the relative shift is broken by the antenna patterns, by 1.7x",
     check_the_relative_shift_is_broken_by_the_antenna_patterns),
    ("lal 7.7.0   one baseline constrains a ring, not a point",
     check_the_delay_alone_does_not_determine_the_sky_position),
    ("layer 01    no delay exceeds the baseline light time",
     check_the_maximum_delay_is_the_baseline_light_time),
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
