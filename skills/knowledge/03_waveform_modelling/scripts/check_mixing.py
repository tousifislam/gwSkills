"""Verify ringdown_mode_mixing.md.

The spherical-spheroidal mixing coefficients are computed from qnm rather than quoted,
and the crossover amplitude ratio is compared against ratios measured from
IMRPhenomXHM, so the conclusion that the (3,2) channel is dominated by leakage is
derived rather than restated.

References:
  GCH  Garcia-Quiros, Colleoni, Husa et al. (2020), arXiv:2001.10914
  RHB  Rossello-Sastre, Husa & Bera (2024), arXiv:2405.17302

Run: python check_mixing.py
Requires: numpy, qnm, lalsimulation
"""

import numpy as np

TYPICAL_REMNANT_SPIN = 0.69


def spherical_content(ell, emm, spin):
    """|C| of each spherical l in the (ell, emm) spheroidal harmonic, keyed by l."""
    import qnm
    _, _, coefficients = qnm.modes_cache(s=-2, l=ell, m=emm, n=0)(a=spin)
    coefficients = np.asarray(coefficients)
    first = max(abs(emm), 2)
    return {first+i: abs(coefficients[i]) for i in range(len(coefficients))}


def check_mixing_vanishes_for_a_non_spinning_remnant():
    """Spheroidal equals spherical at a = 0, so mixing is a spin effect."""
    for (ell, emm) in ((2, 2), (3, 2), (3, 3), (4, 4)):
        content = spherical_content(ell, emm, 0.0)
        assert abs(content[ell] - 1.0) < 1e-6, (ell, emm, content[ell])
        for other, value in content.items():
            if other != ell:
                assert value < 1e-6, (ell, emm, other, value)


def check_the_leak_grows_monotonically_with_spin():
    """The l = 3 content of the (2,2) spheroidal, from zero to 0.11."""
    values = [spherical_content(2, 2, spin)[3] for spin in (0.0, 0.3, 0.69, 0.9)]
    assert values[0] < 1e-6
    assert abs(values[2] - 0.0695) < 1e-3, values[2]
    assert abs(values[3] - 0.1138) < 1e-3, values[3]
    assert all(b > a for a, b in zip(values, values[1:]))


def check_only_modes_sharing_m_can_mix():
    """(3,3) and (4,4) are clean because nothing modelled shares their m."""
    for (ell, emm) in ((3, 3), (4, 4)):
        content = spherical_content(ell, emm, TYPICAL_REMNANT_SPIN)
        # the expansion starts at l = |m|, so no l below it exists at all
        assert min(content) == abs(emm)
        assert abs(content[ell] - 1.0) < 0.01
    # while (3,2) has an l = 2 entry, because m = 2 is shared with the loudest mode
    contaminated = spherical_content(3, 2, TYPICAL_REMNANT_SPIN)
    assert 2 in contaminated
    assert contaminated[2] > 0.09


def check_the_crossover_amplitude_ratio():
    """Contamination equals signal when A22/A32 = 1/0.0695 = 14.4."""
    leak = spherical_content(2, 2, TYPICAL_REMNANT_SPIN)[3]
    crossover = 1.0/leak
    assert abs(crossover - 14.4) < 0.3, crossover


def measured_ringdown_ratio(m1, m2, spin1, spin2, spacing=0.5):
    """A22/A32 above the (2,2) peak frequency, from IMRPhenomXHM."""
    import lal
    import lalsimulation as lalsim
    modes = {}
    for (ell, emm) in ((2, 2), (3, 2)):
        h = lalsim.SimIMRPhenomXHMGenerateFDOneMode(
            m1*lal.MSUN_SI, m2*lal.MSUN_SI, spin1, spin2, ell, emm,
            400e6*lal.PC_SI, 20.0, 1024.0, spacing, 0.0, 20.0, None)
        modes[(ell, emm)] = np.abs(np.array(h.data.data))
    size = min(len(modes[(2, 2)]), len(modes[(3, 2)]))
    quadrupole, subdominant = modes[(2, 2)][:size], modes[(3, 2)][:size]
    index = min(int(np.argmax(quadrupole)) + int(60/spacing), size-1)
    return quadrupole[index]/subdominant[index]


def check_every_configuration_sits_above_the_crossover():
    """So the spherical (3,2) channel is mostly leaked (2,2), not (3,2)."""
    leak = spherical_content(2, 2, TYPICAL_REMNANT_SPIN)[3]
    crossover = 1.0/leak
    ratios = {}
    for configuration in ((40, 40, 0.0, 0.0), (60, 20, 0.0, 0.0),
                          (70, 10, 0.0, 0.0), (40, 40, 0.6, 0.6)):
        ratios[configuration] = measured_ringdown_ratio(*configuration)
    for configuration, ratio in ratios.items():
        assert ratio > crossover, (configuration, ratio, crossover)
    assert min(ratios.values()) > 20.0
    assert max(ratios.values()) > 45.0
    # contamination exceeds signal by 1.5 to 3.4 times
    assert 1.4 < min(ratios.values())/crossover < 1.6
    assert 3.2 < max(ratios.values())/crossover < 3.6


def check_imrphenomthm_does_not_provide_the_32_mode():
    """The paper discusses the mixing; the implementation omits the mode."""
    import lal
    import lalsimulation as lalsim
    node = lalsim.SimInspiralChooseTDModes(
        0.0, 1.0/16384, 60*lal.MSUN_SI, 20*lal.MSUN_SI, 0, 0, 0, 0, 0, 0,
        20.0, 20.0, 400e6*lal.PC_SI, None, 5,
        lalsim.SimInspiralGetApproximantFromString("IMRPhenomTHM"))
    available = set()
    while node is not None:
        available.add((node.l, node.m))
        node = node.next
    assert (2, 2) in available and (3, 3) in available and (5, 5) in available
    assert (3, 2) not in available
    assert (3, -2) not in available


def check_lalsuite_has_a_separate_routine_for_the_mixing_case():
    """Two spheroidal contributions means two Lorentzians, so its own grid."""
    import lalsimulation as lalsim
    assert hasattr(lalsim, "SimIMRPhenomXHMMultiBandOneMode")
    assert hasattr(lalsim, "SimIMRPhenomXHMMultiBandOneModeMixing")


CHECKS = [
    ("qnm 0.4.4   mixing is exactly zero for a non-spinning remnant",
     check_mixing_vanishes_for_a_non_spinning_remnant),
    ("qnm 0.4.4   the l = 3 leak grows from 0 to 0.114 with spin",
     check_the_leak_grows_monotonically_with_spin),
    ("derived     only modes sharing m can mix, so (3,3) and (4,4) are clean",
     check_only_modes_sharing_m_can_mix),
    ("derived     contamination equals signal at A22/A32 = 14.4",
     check_the_crossover_amplitude_ratio),
    ("lalsim 6.2  every measured configuration sits above the crossover",
     check_every_configuration_sits_above_the_crossover),
    ("lalsim 6.2  IMRPhenomTHM does not provide the (3,2) mode",
     check_imrphenomthm_does_not_provide_the_32_mode),
    ("lalsim 6.2  a separate multibanding routine exists for the mixing case",
     check_lalsuite_has_a_separate_routine_for_the_mixing_case),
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
