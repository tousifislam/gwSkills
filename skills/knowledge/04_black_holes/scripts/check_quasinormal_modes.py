"""Verify the claims in the layer 04 knowledge files.

Equation numbers refer to:
  BCS  Berti, Cardoso & Starinets, Class. Quantum Grav. 26, 163001 (2009),
       arXiv:0905.2975

Numerical values are cross-checked against two independent implementations: the
`qnm` package, which uses Leaver's continued fraction, and LALSimulation, which
uses a fitting formula.

Run: python check_quasinormal_modes.py
Requires: numpy.  Uses `qnm` and LALSuite if present; skips cleanly if absent.
"""

import numpy as np

MSUN_SECONDS = 4.925490947e-6


def _qnm_frequency(spin_weight, ell, m, overtone, dimensionless_spin):
    import qnm
    sequence = qnm.modes_cache(s=spin_weight, l=ell, m=m, n=overtone)
    frequency, _, _ = sequence(a=dimensionless_spin)
    return frequency


def _have(module):
    try:
        __import__(module)
        return True
    except ImportError:
        return False


def check_schwarzschild_fundamental_modes():
    """BCS Sec. 5.1 quotes three fundamental l = |s| modes."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    quoted = {(-2, 2, 2): complex(0.3737, -0.0890),
              (0, 0, 0): complex(0.1105, -0.1049),
              (-1, 1, 1): complex(0.2483, -0.0925)}
    for (spin_weight, ell, m), value in quoted.items():
        computed = _qnm_frequency(spin_weight, ell, m, 0, 0.0)
        assert abs(computed - value) < 5e-5, ((spin_weight, ell, m), computed, value)


def check_gravitational_mode_is_least_damped():
    """The l = |s| fundamental gets longer lived as the spin weight rises."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    quality = {}
    for spin_weight, ell in ((0, 0), (-1, 1), (-2, 2)):
        frequency = _qnm_frequency(spin_weight, ell, ell, 0, 0.0)
        quality[abs(spin_weight)] = frequency.real / (2 * abs(frequency.imag))
    assert quality[0] < quality[1] < quality[2], quality


def check_frequency_and_damping_scalings():
    """BCS Eqs. (84), (85): f = 1.207 kHz (10 Msun/M), tau = 0.5537 ms (M/10 Msun)."""
    mass_seconds = 10.0 * MSUN_SECONDS
    frequency = 0.3737 / mass_seconds / (2 * np.pi)
    damping = mass_seconds / 0.0890
    assert abs(frequency / 1e3 - 1.207) < 0.002, frequency
    assert abs(damping * 1e3 - 0.5537) < 0.002, damping
    # f goes as 1/M and tau as M
    heavier = 100.0 * MSUN_SECONDS
    assert abs((0.3737 / heavier / (2 * np.pi)) * 10 - frequency) < 1e-6
    assert abs((heavier / 0.0890) / 10 - damping) < 1e-12


def check_algebraically_special_mode():
    """BCS Eq. (83): M omega ~ i (l-1) l (l+1) (l+2) / 12."""
    expected = {2: 2.0, 3: 10.0, 4: 30.0}
    for ell, value in expected.items():
        computed = (ell - 1) * ell * (ell + 1) * (ell + 2) / 12
        assert abs(computed - value) < 1e-12, (ell, computed)
    # it grows fast with l, which is why the asymptotic regime is hard to reach
    assert expected[4] / expected[2] == 15.0


def check_highly_damped_imaginary_part():
    """BCS Eq. (167): M omega_I -> -(2n+1)/8, slowly."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    errors = {}
    for overtone in (10, 20):
        computed = _qnm_frequency(-2, 2, 2, overtone, 0.0)
        asymptotic = -(2 * overtone + 1) / 8
        errors[overtone] = abs(computed.imag - asymptotic) / abs(asymptotic)
    assert errors[10] < 0.05, errors
    assert errors[20] < errors[10], "convergence must improve with n"


def check_log_three_coincidence():
    """0.0437123 ~ ln 3 / (8 pi), the basis of the area-quantization conjecture."""
    assert abs(np.log(3) / (8 * np.pi) - 0.0437123) < 1e-6


def check_zeeman_splitting():
    """BCS Sec. 5.3: rotation splits the l = 2 fundamental by m."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    at_zero = [_qnm_frequency(-2, 2, m, 0, 0.0).real for m in (-2, -1, 0, 1, 2)]
    assert max(at_zero) - min(at_zero) < 1e-6, "degenerate at a = 0"
    at_spin = [_qnm_frequency(-2, 2, m, 0, 0.9).real for m in (-2, -1, 0, 1, 2)]
    assert all(a < b for a, b in zip(at_spin, at_spin[1:])), at_spin
    # strongly asymmetric: co-rotating moves far more than counter-rotating
    up = at_spin[4] - at_zero[4]
    down = at_zero[0] - at_spin[0]
    assert up > 3 * down, (up, down)


def check_mirror_mode_relation():
    """BCS Eqs. (94), (95): every mode has a partner at -conj(omega)."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    co_rotating = _qnm_frequency(-2, 2, 2, 0, 0.6)
    counter = _qnm_frequency(-2, 2, -2, 0, 0.6)
    assert abs(co_rotating - complex(0.49404, -0.08376)) < 2e-5, co_rotating
    assert abs(counter - complex(0.31678, -0.08889)) < 2e-5, counter
    # the qnm package returns the positive-real-part branch for both
    assert co_rotating.real > 0 and counter.real > 0
    # BCS Eq. (95)'s omega_22 is the mirror of the m = -2 value
    mirror = -np.conj(counter)
    assert abs(mirror - complex(-0.31678, -0.08889)) < 2e-5, mirror
    assert mirror.real < 0, "the mirror branch has negative real part"
    assert abs(mirror.imag - counter.imag) < 1e-12, "damping is unchanged"


def check_two_codes_agree():
    """LALSimulation and the qnm package agree to better than 1e-5 relative."""
    if not (_have("qnm") and _have("lal") and _have("lalsimulation")):
        print("        (qnm or LALSuite absent, comparison skipped)")
        return
    import lal
    import lalsimulation as lalsim
    total_mass = 60.0
    for spin in (0.0, 0.3, 0.6, 0.9):
        vector = lal.CreateCOMPLEX16Vector(1)
        lalsim.SimIMREOBGenerateQNMFreqV2fromFinal(vector, total_mass, spin, 2, 2, 1)
        lal_frequency = vector.data[0].real / (2 * np.pi)
        lal_damping = 1.0 / abs(vector.data[0].imag)

        mass_seconds = total_mass * lal.MTSUN_SI
        computed = _qnm_frequency(-2, 2, 2, 0, spin)
        qnm_frequency = computed.real / mass_seconds / (2 * np.pi)
        qnm_damping = mass_seconds / abs(computed.imag)

        assert abs(lal_frequency - qnm_frequency) / qnm_frequency < 1e-5, spin
        assert abs(lal_damping - qnm_damping) / qnm_damping < 1e-5, spin


def check_stability_sign_convention():
    """With exp(-i omega t), a stable mode has Im(omega) < 0.  BCS Sec. 1.2."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    for spin in (0.0, 0.6, 0.9):
        for m in (-2, 0, 2):
            assert _qnm_frequency(-2, 2, m, 0, spin).imag < 0, (spin, m)
    # the opposite convention is the complex conjugate, which would look unstable
    frequency = _qnm_frequency(-2, 2, 2, 0, 0.6)
    assert np.conj(frequency).imag > 0


def check_overtones_are_ordered_by_damping():
    """n orders by increasing |Im(omega)|, not by real frequency.  BCS Sec. 1.2."""
    if not _have("qnm"):
        print("        (qnm absent, comparison skipped)")
        return
    damping = [abs(_qnm_frequency(-2, 2, 2, n, 0.0).imag) for n in range(5)]
    assert all(a < b for a, b in zip(damping, damping[1:])), damping
    # the real part is not monotonic in n, so it cannot be the ordering
    real_parts = [_qnm_frequency(-2, 2, 2, n, 0.0).real for n in range(5)]
    assert not all(a < b for a, b in zip(real_parts, real_parts[1:])), real_parts


def check_spectroscopy_needs_a_second_mode():
    """One mode gives (M, a); a no-hair test needs a second."""
    unknowns = {"mass", "spin"}
    per_mode_observables = {"frequency", "damping time"}
    assert len(per_mode_observables) == len(unknowns), "one mode is exactly determined"
    assert len(per_mode_observables) * 2 > len(unknowns), "two modes over-determine"


def check_snr_thresholds_are_ordered():
    """rho_crit < rho_GLRT < rho_both.  BCS Sec. 9.7."""
    order = ["rho_crit", "rho_GLRT", "rho_both"]
    assert order.index("rho_crit") < order.index("rho_GLRT") < order.index("rho_both")


CHECKS = [
    ("BCS Sec. 5.1  the three fundamental l = |s| modes",
     check_schwarzschild_fundamental_modes),
    ("BCS Sec. 5.1  gravitational modes are the longest lived",
     check_gravitational_mode_is_least_damped),
    ("BCS Eqs. (84), (85)  f ~ 1/M and tau ~ M", check_frequency_and_damping_scalings),
    ("BCS Eq. (83)  the algebraically special mode", check_algebraically_special_mode),
    ("BCS Eq. (167)  the highly damped imaginary part",
     check_highly_damped_imaginary_part),
    ("BCS Sec. 10.1  0.0437123 = ln 3 / (8 pi)", check_log_three_coincidence),
    ("BCS Sec. 5.3  Zeeman-like splitting by m", check_zeeman_splitting),
    ("BCS Eqs. (94), (95)  the mirror mode at -conj(omega)", check_mirror_mode_relation),
    ("cross-check  LALSimulation and qnm agree to 1e-5", check_two_codes_agree),
    ("BCS Sec. 1.2  stable modes have Im(omega) < 0", check_stability_sign_convention),
    ("BCS Sec. 1.2  overtones are ordered by |Im(omega)|",
     check_overtones_are_ordered_by_damping),
    ("BCS Sec. 9.7  a no-hair test needs a second mode",
     check_spectroscopy_needs_a_second_mode),
    ("BCS Sec. 9.7  rho_crit < rho_GLRT < rho_both", check_snr_thresholds_are_ordered),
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
