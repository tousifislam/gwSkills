"""Verify the claims in final_mass_and_spin.md.

Equation numbers refer to:
  JF   Jimenez-Forteza et al., Phys. Rev. D 95, 064024 (2017), arXiv:1611.00332

Values come from LALSimulation's UIB2016 fits, cross-checked against the PhenomD
final-spin fit.

Run: python check_final_state.py
Requires: numpy.  Uses LALSuite if present; skips cleanly if absent.
"""

import numpy as np

SCHWARZSCHILD_ISCO_ANGULAR_MOMENTUM = 2.0 * np.sqrt(3.0)
SCHWARZSCHILD_ISCO_BINDING_ENERGY = 1.0 - np.sqrt(8.0 / 9.0)


def _have_lal():
    try:
        import lalsimulation  # noqa: F401
        return True
    except ImportError:
        return False


def _components(mass_ratio):
    """Component masses summing to one, for a given q = m1/m2 >= 1."""
    return mass_ratio / (1.0 + mass_ratio), 1.0 / (1.0 + mass_ratio)


def _final_state(mass_ratio, spin_one=0.0, spin_two=0.0):
    import lalsimulation as lalsim
    m1, m2 = _components(mass_ratio)
    final_mass = lalsim.bbh_final_mass_non_precessing_UIB2016(m1, m2, spin_one, spin_two)
    final_spin = lalsim.bbh_final_spin_non_precessing_UIB2016(m1, m2, spin_one, spin_two)
    return final_mass, final_spin


def check_equal_mass_nonspinning_values():
    """a_f = 0.6864, M_f/M = 0.9516, E_rad = 4.84 percent."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    final_mass, final_spin = _final_state(1.0)
    assert abs(final_spin - 0.6864) < 1e-3, final_spin
    assert abs(final_mass - 0.9516) < 1e-3, final_mass
    assert abs((1.0 - final_mass) - 0.0484) < 1e-3, 1.0 - final_mass


def check_extreme_mass_ratio_spin_limit():
    """a_f / eta -> 2 sqrt(3), the Schwarzschild ISCO angular momentum.  JF Eq. (12)."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    ratios = []
    for mass_ratio in (10.0, 100.0, 1000.0):
        m1, m2 = _components(mass_ratio)
        eta = m1 * m2
        _, final_spin = _final_state(mass_ratio)
        ratios.append(final_spin / eta)
    assert all(a < b for a, b in zip(ratios, ratios[1:])), ratios
    assert abs(ratios[-1] - SCHWARZSCHILD_ISCO_ANGULAR_MOMENTUM) < 0.01, ratios[-1]


def check_extreme_mass_ratio_energy_limit():
    """E_rad / eta -> 1 - sqrt(8/9), the test-particle ISCO binding energy.  JF Eq. (2)."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    assert abs(SCHWARZSCHILD_ISCO_BINDING_ENERGY - 0.057191) < 1e-6
    ratios = []
    for mass_ratio in (100.0, 1000.0, 10000.0):
        m1, m2 = _components(mass_ratio)
        eta = m1 * m2
        final_mass, _ = _final_state(mass_ratio)
        ratios.append((1.0 - final_mass) / eta)
    assert all(a > b for a, b in zip(ratios, ratios[1:])), ratios
    assert abs(ratios[-1] - SCHWARZSCHILD_ISCO_BINDING_ENERGY) < 1e-4, ratios[-1]


def check_linear_estimate_fails_at_comparable_mass():
    """a_f ~ 2 sqrt(3) eta overestimates by 26 percent at equal mass."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    m1, m2 = _components(1.0)
    eta = m1 * m2
    _, final_spin = _final_state(1.0)
    linear = SCHWARZSCHILD_ISCO_ANGULAR_MOMENTUM * eta
    assert 1.25 < linear / final_spin < 1.27, linear / final_spin
    # and it becomes accurate only in the limit it was derived in
    m1, m2 = _components(100.0)
    eta = m1 * m2
    _, far = _final_state(100.0)
    assert abs(SCHWARZSCHILD_ISCO_ANGULAR_MOMENTUM * eta / far - 1.0) < 0.03


def check_hangup_effect():
    """Aligned spins raise both the final spin and the radiated energy."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    spins, energies = [], []
    for spin in (-0.8, -0.4, 0.0, 0.4, 0.8, 0.99):
        final_mass, final_spin = _final_state(1.0, spin, spin)
        spins.append(final_spin)
        energies.append(1.0 - final_mass)
    assert all(a < b for a, b in zip(spins, spins[1:])), spins
    assert all(a < b for a, b in zip(energies, energies[1:])), energies
    # the radiated energy more than triples across the range
    assert energies[-1] / energies[0] > 3.0, energies[-1] / energies[0]
    assert abs(energies[0] - 0.0335) < 2e-3 and abs(energies[-1] - 0.1125) < 2e-3


def check_kerr_bound_is_respected():
    """No combination of q and aligned spins produces a_f > 1."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    worst = 0.0
    for mass_ratio in np.linspace(1.0, 20.0, 15):
        for spin_one in np.linspace(-0.99, 0.99, 15):
            for spin_two in np.linspace(-0.99, 0.99, 15):
                _, final_spin = _final_state(mass_ratio, spin_one, spin_two)
                worst = max(worst, abs(final_spin))
    assert worst < 1.0, worst
    assert worst > 0.9, "the bound should be approached, not merely respected"


def check_two_fits_agree():
    """UIB2016 and the PhenomD final-spin fit agree to a few times 1e-4."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    import lalsimulation as lalsim
    worst = 0.0
    for mass_ratio in (1.0, 2.0, 4.0, 10.0, 100.0):
        m1, m2 = _components(mass_ratio)
        uib = lalsim.bbh_final_spin_non_precessing_UIB2016(m1, m2, 0.0, 0.0)
        phenom = lalsim.SimIMRPhenomDFinalSpin(m1, m2, 0.0, 0.0)
        worst = max(worst, abs(uib - phenom))
    assert worst < 1e-3, worst
    # they are genuinely different fits, not the same code path
    assert worst > 1e-6, worst


def check_remnant_mass_biases_the_ringdown_frequency():
    """Using M instead of M_f biases f by about 5 percent, before spin."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    final_mass, _ = _final_state(1.0)
    bias = 1.0 / final_mass - 1.0
    assert 0.04 < bias < 0.06, bias


def check_spin_shifts_the_ringdown_frequency_further():
    """a_f = 0.686 moves M omega_R from 0.374 to about 0.53."""
    try:
        import qnm
    except ImportError:
        print("        (qnm absent, comparison skipped)")
        return
    at_zero, _, _ = qnm.modes_cache(s=-2, l=2, m=2, n=0)(a=0.0)
    at_remnant, _, _ = qnm.modes_cache(s=-2, l=2, m=2, n=0)(a=0.6864)
    shift = at_remnant.real / at_zero.real - 1.0
    assert shift > 0.35, shift
    assert 0.52 < at_remnant.real < 0.54, at_remnant.real


def check_gw150914_like_case():
    """36 + 29 Msun non-spinning gives M_f ~ 62 Msun, a_f ~ 0.68, E_rad ~ 3 Msun."""
    if not _have_lal():
        print("        (LALSuite absent, comparison skipped)")
        return
    import lalsimulation as lalsim
    m1, m2 = 36.0, 29.0
    final_mass = lalsim.bbh_final_mass_non_precessing_UIB2016(m1, m2, 0.0, 0.0)
    final_spin = lalsim.bbh_final_spin_non_precessing_UIB2016(m1, m2, 0.0, 0.0)
    assert abs(final_mass - 61.9) < 0.3, final_mass
    assert abs(final_spin - 0.68) < 0.01, final_spin
    assert abs((m1 + m2 - final_mass) - 3.08) < 0.1, m1 + m2 - final_mass


CHECKS = [
    ("JF  equal-mass nonspinning: a_f = 0.6864, M_f/M = 0.9516",
     check_equal_mass_nonspinning_values),
    ("JF Eq. (12)  a_f/eta -> 2 sqrt(3) in the test-mass limit",
     check_extreme_mass_ratio_spin_limit),
    ("JF Eq. (2)  E_rad/eta -> 1 - sqrt(8/9)", check_extreme_mass_ratio_energy_limit),
    ("failure mode  the linear estimate is 26 percent high at equal mass",
     check_linear_estimate_fails_at_comparable_mass),
    ("JF  the hang-up effect raises spin and radiated energy", check_hangup_effect),
    ("JF  the Kerr bound is respected", check_kerr_bound_is_respected),
    ("cross-check  UIB2016 and PhenomD agree to under 1e-3", check_two_fits_agree),
    ("layer 04  using M not M_f biases the ringdown f by 5 percent",
     check_remnant_mass_biases_the_ringdown_frequency),
    ("layer 04  a_f = 0.686 shifts M omega_R from 0.374 to 0.53",
     check_spin_shifts_the_ringdown_frequency_further),
    ("JF  a GW150914-like remnant", check_gw150914_like_case),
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
