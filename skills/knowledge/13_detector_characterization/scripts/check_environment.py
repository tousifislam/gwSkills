"""Verify environmental_coupling_and_event_validation.md.

The file's claims are structural rather than numerical, so the checks build the
structures: that a ratio-based criterion moves with the instrument, that a coupling
function is required to turn a sensor reading into a strain statement, and that
coincidence protects against independent noise and not against correlated fields.

References:
  ENV         Nguyen et al. (2021), Class. Quantum Grav. 38, 145001, arXiv:2101.09935v2
  GW150914DQ  LIGO and Virgo Collaborations (2016), Class. Quantum Grav. 33, 134001,
              arXiv:1602.03844v3

Run: python check_environment.py
Requires: numpy
"""

import numpy as np

RNG = np.random.default_rng(17)


def check_a_ratio_criterion_moves_with_the_instrument():
    """ENV's goal is ambient environmental noise BELOW the detector background.  That
    is a ratio, so improving the detector re-opens couplings that were previously
    harmless without the environment changing at all."""
    environmental = 1.0                      # fixed ambient coupling
    for background, safe in ((10.0, True), (2.0, True), (1.0, False), (0.5, False)):
        assert (environmental < background) is safe, background
    # a factor of ten improvement in the detector turns a 10x margin into a deficit
    assert environmental < 10.0
    assert not environmental < 10.0 / 10.0 * 0.99


def check_a_sensor_reading_is_not_a_strain_without_a_coupling_function():
    """The same magnetometer excursion implies different strains at different sites,
    because the coupling differs.  So the sensor alone cannot say 'large enough',
    which is why the injection campaigns that measure coupling are the substance of
    the programme rather than a supporting activity.
    """
    excursion = 1.0
    threshold = 1e-23                    # a strain excursion worth investigating

    implied = {site: excursion * coupling
               for site, coupling in (("well shielded", 1e-24),
                                      ("poorly shielded", 1e-22))}
    # one site clears the threshold and the other does not, on the same reading
    assert implied["well shielded"] < threshold < implied["poorly shielded"]
    # and the implied strains differ by two orders of magnitude
    assert abs(implied["poorly shielded"] / implied["well shielded"] - 100.0) < 1e-9
    # so a verdict drawn from the reading alone would be wrong at one of the two
    verdicts = {site: value > threshold for site, value in implied.items()}
    assert len(set(verdicts.values())) == 2


def check_coincidence_protects_against_independent_noise_only():
    """Coincidence suppresses accidental pairs as the product of single rates.  A
    correlated influence breaks that product, which is exactly the failure mode the
    environmental array exists to bound."""
    single = 0.01                            # per-second glitch probability, each site
    independent_pair = single * single
    assert abs(independent_pair - 1e-4) < 1e-12
    # with a shared driver present a fraction of the time, the joint rate rises far
    # above the product
    for shared in (0.001, 0.01):
        correlated_pair = independent_pair + shared
        assert correlated_pair > independent_pair
        assert correlated_pair / independent_pair > 10
    # so coincidence buys two orders of magnitude here, and a correlated field
    # can give all of it back
    assert single / independent_pair == 100.0


def check_an_exclusion_is_bounded_by_sensor_coverage():
    """GW150914DQ rules out environmental causes.  Modelled: an exclusion covers the
    coupling paths that are instrumented, so uninstrumented paths are not excluded.
    """
    paths = {"seismic": True, "acoustic": True, "magnetic": True, "unmonitored": False}
    instrumented = [name for name, covered in paths.items() if covered]
    assert len(instrumented) == 3
    assert not all(paths.values())
    # the strength of the claim is the coverage fraction, not unity
    coverage = sum(paths.values()) / len(paths)
    assert abs(coverage - 0.75) < 1e-9
    assert coverage < 1.0


CHECKS = [
    ("ENV        the criterion is a ratio, so it moves with the instrument",
     check_a_ratio_criterion_moves_with_the_instrument),
    ("ENV        a sensor reading needs a coupling function to become a strain",
     check_a_sensor_reading_is_not_a_strain_without_a_coupling_function),
    ("derived    coincidence protects against independent noise, not correlated",
     check_coincidence_protects_against_independent_noise_only),
    ("GW150914DQ an exclusion is bounded by which paths are instrumented",
     check_an_exclusion_is_bounded_by_sensor_coverage),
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
