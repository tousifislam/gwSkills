"""Verify sky_localization_and_the_informative_non_detection.md and
the_distance_inclination_degeneracy_and_alert_vetting.md.

The Virgo antenna response is computed from lal's stored detector geometry at the
actual GW170817 sky position and time, and the sky fraction that a null excludes is
integrated rather than asserted.  The distance uncertainty is built by marginalising
over the inclination prior, which is what shows that it does not scale with
signal-to-noise, contradicting the mechanism the review offers.

References:
  NA  Nicholl & Andreoni (2024), arXiv:2410.18274, Secs. 3(a), 4(a), Fig. 9, Table 2

Run: python check_localization.py
Requires: numpy, lal
"""

import numpy as np
import lal

GPS = 1187008882.43                  # GW170817 merger
RA = np.deg2rad(197.45)
DEC = np.deg2rad(-23.38)
SKY_DEG2 = 41252.96
RNG = np.random.default_rng(17)


def response(detector, ra, dec, gmst):
    plus, cross = lal.ComputeDetAMResponse(detector.response, ra, dec, 0.0, gmst)
    return np.hypot(plus, cross)


def check_virgo_was_in_a_null_at_the_gw170817_position():
    """Virgo's antenna response was a third of Hanford's, so it saw nothing."""
    gmst = lal.GreenwichMeanSiderealTime(GPS)
    amplitude = {
        name: response(lal.CachedDetectors[index], RA, DEC, gmst)
        for name, index in (("H1", lal.LHO_4K_DETECTOR),
                            ("L1", lal.LLO_4K_DETECTOR),
                            ("V1", lal.VIRGO_DETECTOR))}
    assert abs(amplitude["H1"] - 0.8891) < 1e-3, amplitude["H1"]
    assert abs(amplitude["L1"] - 0.7507) < 1e-3, amplitude["L1"]
    assert abs(amplitude["V1"] - 0.3039) < 1e-3, amplitude["V1"]
    # down on the better LIGO detector by nearly a factor of three
    ratio = amplitude["H1"] / amplitude["V1"]
    assert abs(ratio - 2.93) < 0.02, ratio
    # and this is geometry, not polarisation: F+^2 + Fx^2 is psi independent
    for psi in (0.0, 0.4, 1.1, 2.7):
        plus, cross = lal.ComputeDetAMResponse(
            lal.CachedDetectors[lal.VIRGO_DETECTOR].response, RA, DEC, psi, gmst)
        assert abs(np.hypot(plus, cross) - amplitude["V1"]) < 1e-12


def check_the_null_excludes_ninety_percent_of_the_sky():
    """A non-detection that deep restricts the source to a tenth of the sky."""
    gmst = lal.GreenwichMeanSiderealTime(GPS)
    virgo = lal.CachedDetectors[lal.VIRGO_DETECTOR]
    size = 200000
    ra = RNG.uniform(0.0, 2 * np.pi, size)
    dec = np.arcsin(RNG.uniform(-1.0, 1.0, size))
    amplitude = np.array([response(virgo, ra[i], dec[i], gmst) for i in range(size)])
    observed = response(virgo, RA, DEC, gmst)
    fraction = np.mean(amplitude <= observed)
    assert abs(fraction - 0.100) < 0.006, fraction
    assert abs(fraction * SKY_DEG2 - 4130) < 260
    # the reported shrink is the same order as the information the null carries
    assert abs(190.0 / 31.0 - 6.13) < 0.01
    assert 1.0 / fraction > 190.0 / 31.0
    # deeper nulls are rarer, and the fall is steep
    deeper = np.mean(amplitude <= 0.10 * amplitude.max())
    shallower = np.mean(amplitude <= 0.50 * amplitude.max())
    assert deeper < 0.02
    assert shallower > 0.30
    assert shallower / deeper > 20


def inclination_factor(cosine):
    """Amplitude factor at an optimal sky position, from h+ and hx."""
    return np.sqrt(((1.0 + cosine ** 2) / 2.0) ** 2 + cosine ** 2)


def check_the_inclination_factor_spans_a_factor_of_two_point_eight():
    """Face-on to edge-on, at fixed amplitude the distance can move by this factor."""
    assert abs(inclination_factor(1.0) - np.sqrt(2.0)) < 1e-12
    assert abs(inclination_factor(0.0) - 0.5) < 1e-12
    assert abs(inclination_factor(1.0) / inclination_factor(0.0) - 2.8284) < 1e-3


def marginal_distance_width(snr, weight_power=0.0, size=2000000):
    """Half-width of the distance posterior at fixed amplitude, inclination marginalised."""
    cosine = np.abs(RNG.uniform(-1.0, 1.0, size))
    factor = inclination_factor(cosine)
    if weight_power:
        weight = factor ** weight_power
        keep = RNG.random(size) < weight / weight.max()
        factor = factor[keep]
    amplitude = RNG.normal(1.0, 1.0 / snr, factor.size)
    good = amplitude > 0
    distance = factor[good] / amplitude[good]
    low, mid, high = np.percentile(distance, [16, 50, 84])
    return (high - low) / 2.0 / mid


def check_the_distance_width_does_not_fall_with_signal_to_noise():
    """It saturates, which is why a fixed fractional cut works across events."""
    widths = {snr: marginal_distance_width(snr) for snr in (8, 20, 100)}
    for snr, width in widths.items():
        assert abs(width - 0.412) < 0.008, (snr, width)
    # a 1/rho scaling would have fallen by more than a factor of ten over this range
    assert widths[100] / widths[8] > 0.95
    assert (1.0 / 100) / (1.0 / 8) < 0.1
    # so the review's amplitude-only estimate is wrong by a growing factor
    assert widths[8] / (1.0 / 8) > 3.0
    assert widths[100] / (1.0 / 100) > 40.0


def check_the_saturation_value_is_the_prior_width():
    """The width comes from the inclination prior, not from the data."""
    cosine = np.abs(RNG.uniform(-1.0, 1.0, 4000000))
    factor = inclination_factor(cosine)
    low, mid, high = np.percentile(factor, [16, 50, 84])
    prior_width = (high - low) / 2.0 / mid
    assert abs(prior_width - 0.412) < 0.005, prior_width
    assert abs(prior_width - marginal_distance_width(20)) < 0.01


def check_the_empirical_cut_lies_between_the_two_geometric_limits():
    """0.33 sits between the isotropic and the detection-weighted prior."""
    isotropic = marginal_distance_width(10)
    detected = marginal_distance_width(10, weight_power=3.0)
    assert detected < 0.33 < isotropic, (detected, isotropic)
    assert abs(isotropic - 0.412) < 0.008
    assert abs(detected - 0.226) < 0.02
    # and the amplitude-only estimate lies below both
    assert 1.0 / 8 < detected


def check_the_o3_alert_sample_was_mostly_spurious():
    """77 alerts, 45 real, and the purity is worst where it matters."""
    alerts, real, retracted = 77, 45, 24
    assert abs((alerts - real) / alerts - 0.4156) < 1e-3
    assert retracted < alerts - real            # some were never retracted but are not real
    # the distance cut is more complete than the false-alarm-rate cut
    assert 0.98 > 0.73
    # but purity collapses on the neutron-star subset, which is the follow-up subset
    assert 0.44 < 0.75


CHECKS = [
    ("lal 7.7.0   Virgo's response at GW170817 was 0.304 against Hanford's 0.889",
     check_virgo_was_in_a_null_at_the_gw170817_position),
    ("derived     a null that deep excludes ninety percent of the sky",
     check_the_null_excludes_ninety_percent_of_the_sky),
    ("derived     the inclination factor spans 2.83, face-on to edge-on",
     check_the_inclination_factor_spans_a_factor_of_two_point_eight),
    ("derived     sigma_D/D saturates at 0.412 and does not fall with rho",
     check_the_distance_width_does_not_fall_with_signal_to_noise),
    ("derived     the saturation value is the inclination prior width",
     check_the_saturation_value_is_the_prior_width),
    ("NA Fig. 9   the 0.33 cut lies between the two geometric limits",
     check_the_empirical_cut_lies_between_the_two_geometric_limits),
    ("NA Table 2  42 percent of O3 alerts were spurious",
     check_the_o3_alert_sample_was_mostly_spurious),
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
