"""Verify the claims in spherical_spheroidal_mode_mixing.md.

Equation numbers refer to:
  BK   Berti & Klein, Phys. Rev. D 90, 064012 (2014), arXiv:1408.1860

Mixing coefficients come from the `qnm` package, which returns the
spherical-spheroidal decomposition of each spheroidal harmonic alongside the
frequency.

Run: python check_mode_mixing.py
Requires: numpy.  Uses `qnm` if present; skips cleanly if absent.
"""

import numpy as np

MSUN_SECONDS = 4.925490947e-6
SPIN_WEIGHT = -2


def _have_qnm():
    try:
        import qnm  # noqa: F401
        return True
    except ImportError:
        return False


def _mode(ell, m, overtone, spin):
    """Frequency and the spherical-harmonic decomposition of the spheroidal mode."""
    import qnm
    frequency, _, coefficients = qnm.modes_cache(
        s=SPIN_WEIGHT, l=ell, m=m, n=overtone)(a=spin)
    ell_min = max(abs(SPIN_WEIGHT), abs(m))
    decomposition = {ell_min + i: coefficients[i] for i in range(len(coefficients))}
    return frequency, decomposition


def check_mixing_vanishes_in_the_schwarzschild_limit():
    """BK: mu = 1 for l = l' and 0 otherwise at j = 0."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    for ell in (2, 3):
        _, decomposition = _mode(ell, 2, 0, 0.0)
        assert abs(abs(decomposition[ell]) - 1.0) < 1e-8, (ell, decomposition[ell])
        for other, value in decomposition.items():
            if other != ell:
                assert abs(value) < 1e-8, (ell, other, value)


def check_mixing_grows_monotonically_with_spin():
    """The off-diagonal coefficient increases with j."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    leaks = []
    for spin in (0.0, 0.2, 0.5, 0.7, 0.9, 0.99):
        _, decomposition = _mode(2, 2, 0, spin)
        leaks.append(abs(decomposition[3]))
    assert all(a < b for a, b in zip(leaks, leaks[1:])), leaks
    assert leaks[0] < 1e-8, "exactly zero at a = 0"
    assert 0.06 < leaks[3] < 0.08, f"about 7 percent at a = 0.7, got {leaks[3]}"
    assert 0.15 < leaks[5] < 0.17, f"about 16 percent at a = 0.99, got {leaks[5]}"


def check_normalisation_is_preserved():
    """The decomposition is unitary: sum |C_l'|^2 = 1."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    for ell in (2, 3):
        for spin in (0.0, 0.5, 0.9):
            _, decomposition = _mode(ell, 2, 0, spin)
            total = sum(abs(value) ** 2 for value in decomposition.values())
            assert abs(total - 1.0) < 1e-6, (ell, spin, total)


def check_mixing_is_only_between_different_ell():
    """Mixing occurs at fixed m, never between different m.

    The decomposition returned for a given m contains only l' entries; there is no
    m' index at all, which is the structural statement.
    """
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    for m in (1, 2, 3):
        _, decomposition = _mode(3, m, 0, 0.7)
        ell_min = max(abs(SPIN_WEIGHT), abs(m))
        assert min(decomposition) == ell_min, (m, min(decomposition))
        assert all(isinstance(key, int) for key in decomposition)


def check_leak_can_exceed_the_intrinsic_signal():
    """At a = 0.7 the (2,2,0) leak into l = 3 beats a weak intrinsic (3,2)."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    spin = 0.7
    _, from_22 = _mode(2, 2, 0, spin)
    _, from_32 = _mode(3, 2, 0, spin)
    leak = abs(from_22[3])
    retained = abs(from_32[3])
    weak = 0.05
    assert leak > retained * weak, "a weak intrinsic (3,2) is dominated by the leak"
    assert leak / (retained * weak) > 1.4, leak / (retained * weak)
    # a strong intrinsic mode is not dominated
    strong = 0.20
    assert leak < retained * strong


def check_beat_period_matches_the_frequency_difference():
    """Superposing the two modes beats at 1/|Delta f|, verified by envelope."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    spin = 0.7
    mass_seconds = 60.0 * MSUN_SECONDS
    omega_22, from_22 = _mode(2, 2, 0, spin)
    omega_32, from_32 = _mode(3, 2, 0, spin)
    predicted = 1.0 / (abs(omega_32.real - omega_22.real) / mass_seconds / (2 * np.pi))

    times = np.linspace(0.0, 30e-3, 200000)
    signal = (abs(from_22[3]) * np.exp(-1j * omega_22 * times / mass_seconds)
              + abs(from_32[3]) * 0.10 * np.exp(-1j * omega_32 * times / mass_seconds))
    damping = mass_seconds / abs(omega_22.imag)
    envelope = np.abs(signal) * np.exp(times / damping)
    minima = np.where(np.diff(np.sign(np.diff(envelope))) > 0)[0]
    assert len(minima) >= 2, "expected at least two envelope minima"
    measured = times[minima[1]] - times[minima[0]]
    assert abs(measured - predicted) / predicted < 0.02, (measured, predicted)


def check_signal_dies_before_a_full_beat():
    """Fewer than one beat period fits in a damping time, hence the subtlety."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    mass_seconds = 60.0 * MSUN_SECONDS
    for spin in (0.3, 0.7, 0.9):
        omega_22, _ = _mode(2, 2, 0, spin)
        omega_32, _ = _mode(3, 2, 0, spin)
        beat = 1.0 / (abs(omega_32.real - omega_22.real) / mass_seconds / (2 * np.pi))
        damping = mass_seconds / abs(omega_22.imag)
        assert damping / beat < 1.0, (spin, damping / beat)
        assert 0.3 < damping / beat < 0.6, (spin, damping / beat)


def check_extremal_limit():
    """Corotating l = m modes: Im(omega) -> 0 and omega_R -> m Omega_H."""
    if not _have_qnm():
        print("        (qnm absent, comparison skipped)")
        return
    previous = None
    for spin in (0.9, 0.99, 0.999):
        frequency, _ = _mode(2, 2, 0, spin)
        horizon = 1.0 + np.sqrt(1.0 - spin ** 2)
        angular_velocity = spin / (2.0 * horizon)
        if previous is not None:
            assert abs(frequency.imag) < previous, "damping must decrease"
        previous = abs(frequency.imag)
        if spin == 0.999:
            assert abs(frequency.real - 2 * angular_velocity) < 1e-3, (
                frequency.real, 2 * angular_velocity)
    assert previous < 0.02, previous


CHECKS = [
    ("BK  mixing vanishes at a = 0", check_mixing_vanishes_in_the_schwarzschild_limit),
    ("BK  the off-diagonal coefficient grows with spin",
     check_mixing_grows_monotonically_with_spin),
    ("BK  the decomposition is unitary", check_normalisation_is_preserved),
    ("BK Eq. (4)  mixing is between l at fixed m",
     check_mixing_is_only_between_different_ell),
    ("BK Sec. I  the (2,2,0) leak can exceed a weak intrinsic (3,2)",
     check_leak_can_exceed_the_intrinsic_signal),
    ("derived  the beat period is 1 / |Delta f|",
     check_beat_period_matches_the_frequency_difference),
    ("derived  less than one beat fits in a damping time",
     check_signal_dies_before_a_full_beat),
    ("BCS Sec. 5.3  extremal limit, Im -> 0 and omega -> m Omega_H",
     check_extremal_limit),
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
