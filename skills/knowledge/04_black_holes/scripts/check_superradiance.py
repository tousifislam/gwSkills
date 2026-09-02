"""Verify superradiance.md.

The Wronskian identity, the second-law inequality and the two limits of the
closed-form amplification factor are derived here rather than transcribed.

Equation numbers refer to:
  CG  Cardoso, Biswas & Sarkar (2025), arXiv:2511.14841

Run: python check_superradiance.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

COORDINATE = sp.symbols("r_star", real=True)
FREQUENCY, HORIZON, AZIMUTHAL = sp.symbols("omega Omega_H m", positive=True)


def _wronskian(field):
    """W = psi dpsi*/dr_* - psi* dpsi/dr_*, with the conjugate taken explicitly."""
    conjugate = field.subs(sp.I, -sp.I)
    return sp.simplify(field * sp.diff(conjugate, COORDINATE)
                       - conjugate * sp.diff(field, COORDINATE))


def check_wronskian_at_infinity():
    """W(+inf) = 2 i omega (|A_in|^2 - |A_out|^2); the cross terms cancel."""
    incoming, outgoing = sp.symbols("A_in A_out", positive=True)
    field = (incoming * sp.exp(-sp.I * FREQUENCY * COORDINATE)
             + outgoing * sp.exp(sp.I * FREQUENCY * COORDINATE))
    value = sp.expand(_wronskian(field))
    expected = 2 * sp.I * FREQUENCY * (incoming ** 2 - outgoing ** 2)
    assert sp.simplify(value - expected) == 0, value
    assert not value.has(COORDINATE)          # constant, as it must be


def check_wronskian_at_the_horizon():
    """W(-inf) = 2 i (omega - m Omega_H) |A_T|^2."""
    transmitted = sp.symbols("A_T", positive=True)
    shifted = FREQUENCY - AZIMUTHAL * HORIZON
    field = transmitted * sp.exp(-sp.I * shifted * COORDINATE)
    value = sp.simplify(_wronskian(field))
    assert sp.simplify(value - 2 * sp.I * shifted * transmitted ** 2) == 0, value
    assert not value.has(COORDINATE)


def check_superradiance_condition():
    """|A_in|^2 - |A_out|^2 = ((omega - m Omega_H)/omega)|A_T|^2, so omega < m Omega_H."""
    incoming, outgoing, transmitted = sp.symbols("A_in A_out A_T", positive=True)
    shifted = FREQUENCY - AZIMUTHAL * HORIZON
    balance = sp.Eq(2 * sp.I * FREQUENCY * (incoming ** 2 - outgoing ** 2),
                    2 * sp.I * shifted * transmitted ** 2)
    solved = sp.solve(balance, outgoing ** 2)[0]
    assert sp.simplify(solved - (incoming ** 2
                                 + (AZIMUTHAL * HORIZON - FREQUENCY) / FREQUENCY
                                 * transmitted ** 2)) == 0, solved
    # numerically: amplification exactly inside the band, absorption outside
    def excess(freq, spin_rate=0.5, mode=2, trans=1.0, inc=1.0):
        return (mode * spin_rate - freq) / freq * trans ** 2 / inc ** 2
    assert excess(0.5) > 0                       # omega < m Omega_H
    assert excess(1.0) == 0                      # exactly at the threshold
    assert excess(1.5) < 0                       # above it, absorption
    # m = 0 has an empty band
    assert excess(0.5, mode=0) < 0


def check_amplification_needs_transmission():
    """The excess is proportional to |A_T|^2: a perfect reflector does not amplify."""
    transmitted = sp.symbols("A_T", nonnegative=True)
    excess = (AZIMUTHAL * HORIZON - FREQUENCY) / FREQUENCY * transmitted ** 2
    assert excess.subs(transmitted, 0) == 0
    assert sp.diff(excess, transmitted).subs(
        {transmitted: 1, AZIMUTHAL: 2, HORIZON: 0.5, FREQUENCY: 0.5}) > 0


def check_second_law_forces_amplification():
    """Sdot >= 0 with (omega - m Omega) < 0 forces Z_m < 0.  CG Eq. (2.9.119)."""
    absorbed, power, temperature = sp.symbols("Z_m P_m T", positive=True)
    spin_rate = sp.symbols("Omega", positive=True)
    shifted = FREQUENCY - AZIMUTHAL * spin_rate
    # the co-rotating energy change, CG Eq. (2.9.118)
    corotating = sp.simplify(1 - AZIMUTHAL * spin_rate / FREQUENCY)
    assert sp.simplify(corotating - shifted / FREQUENCY) == 0
    entropy = shifted / (FREQUENCY * temperature) * absorbed * power
    # with Z_m > 0 (absorption) the entropy falls whenever omega < m Omega
    inside = entropy.subs({FREQUENCY: 1, AZIMUTHAL: 2, spin_rate: 1,
                           temperature: 1, absorbed: 1, power: 1})
    assert inside < 0, inside                    # forbidden, so Z_m must flip sign
    flipped = entropy.subs({FREQUENCY: 1, AZIMUTHAL: 2, spin_rate: 1,
                            temperature: 1, absorbed: -1, power: 1})
    assert flipped > 0


def _amplification(barrier, frequency):
    """CG Eq. (2.9.130), with the branch continued for V_0 > 1/2."""
    root = np.lib.scimath.sqrt(1 - 4 * barrier ** 2)
    return ((np.cosh(2 * np.pi * barrier)
             - np.cosh(2 * np.pi * (barrier - 2 * frequency)))
            / (np.cos(np.pi * root).real
               + np.cosh(2 * np.pi * (barrier - 2 * frequency))))


def check_low_frequency_amplification_is_large():
    """At omega = V_0/2 the closed form goes as 1/V_0^2, exactly."""
    barrier = sp.symbols("V_0", positive=True)
    expression = ((sp.cosh(2 * sp.pi * barrier) - 1)
                  / (sp.cos(sp.pi * sp.sqrt(1 - 4 * barrier ** 2)) + 1))
    assert sp.limit(expression * barrier ** 2, barrier, 0) == 1
    for value in (0.05, 0.1, 0.2):
        assert abs(_amplification(value, value / 2) * value ** 2 - 1) < 0.06, value
    assert _amplification(0.05, 0.025) > 400      # far above 100 percent


def check_large_coupling_limit_is_tanh():
    """A -> tanh(2 pi omega) as V_0 -> infinity.  Derived, not in CG."""
    for frequency in (0.1, 0.5, 2.0):
        target = np.tanh(2 * np.pi * frequency)
        barriers = np.array([10.0, 30.0, 100.0])   # cosh overflows beyond
        gaps = np.array([abs(_amplification(barrier, frequency) - target)
                         for barrier in barriers])
        assert np.all(np.diff(gaps) < 0), (frequency, gaps)      # monotone approach
        assert gaps[-1] < 1e-2, (frequency, gaps[-1])
        # the residual falls as 1/V_0, so the limit is approached but slowly
        assert 2.5 < gaps[1] / gaps[2] < 4.0, (frequency, gaps)   # ~1/V_0
    # CG's "100 percent, unless omega = 0" is the tanh saturating
    assert abs(np.tanh(2 * np.pi * 0.5) - 1) < 5e-3
    assert np.tanh(0.0) == 0.0
    # and it is approached from above for frequencies in the saturated range
    assert _amplification(30.0, 2.0) > 1.0


def check_spin_down_closes_the_band():
    """Extracting angular momentum shrinks omega < m Omega_H: the process self-limits."""
    def horizon_rate(spin):
        return spin / (2 * (1 + np.sqrt(1 - spin ** 2)))     # Omega_H M
    spins = np.array([0.99, 0.9, 0.7, 0.5, 0.2, 0.0])
    rates = np.array([horizon_rate(spin) for spin in spins])
    assert np.all(np.diff(rates) < 0)            # slower as it spins down
    assert abs(horizon_rate(1.0) - 0.5) < 1e-9   # extremal
    assert horizon_rate(0.0) == 0.0              # Schwarzschild never superradiates
    band = 2 * rates                             # m = 2
    assert band[0] > band[-1]
    assert band[-1] == 0.0


CHECKS = [
    ("CG Eq. (2.9.116)  W(+inf) = 2 i omega (|A_in|^2 - |A_out|^2)",
     check_wronskian_at_infinity),
    ("CG Eq. (2.9.116)  W(-inf) = 2 i (omega - m Omega_H) |A_T|^2",
     check_wronskian_at_the_horizon),
    ("CG Sec. 2.9.1   amplification exactly for omega < m Omega_H",
     check_superradiance_condition),
    ("CG Sec. 2.9.1   the excess is proportional to the transmitted flux",
     check_amplification_needs_transmission),
    ("CG Eq. (2.9.119)  the second law forces Z_m < 0 in the band",
     check_second_law_forces_amplification),
    ("CG Eq. (2.9.130)  A -> 1/V_0^2 at omega = V_0/2, far above 100 percent",
     check_low_frequency_amplification_is_large),
    ("derived        A -> tanh(2 pi omega) as V_0 -> infinity",
     check_large_coupling_limit_is_tanh),
    ("derived        spin-down closes the superradiant band",
     check_spin_down_closes_the_band),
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
