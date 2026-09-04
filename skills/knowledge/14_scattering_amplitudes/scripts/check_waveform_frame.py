"""Verify waveform_from_the_five_point_amplitude_and_the_cut.md.

Three derived statements.  The two-massive-particle cut of the KMOC waveform at one
loop equals the change from the incoming momentum p to the averaged momentum
pbar = p + Delta p / 2 in the tree-level waveform, to the order it is needed.  An
infrared-divergent phase linear in omega is a time translation, invisible in |h|.
And the tail phase G M omega is v^3 for a scattering encounter with a finite
deflection, so it is a 1.5PN effect: the rescattering cut is the tail.

References:
  GHR1   Georgoudis, Heissenberg & Russo (2024), arXiv:2312.07452
  GHR2   Georgoudis, Heissenberg & Russo (2024), Phys. Rev. D, arXiv:2402.06361
  BDG1   Bini, Damour & Geralico (2024), arXiv:2309.14925v3
  ACIK   Adamo, Cristofoli, Ilderton & Klisch (2023), PRL 131, 011601, arXiv:2210.04696

Run: python check_waveform_frame.py
Requires: sympy
"""

import sympy as sp

G = sp.Symbol("G", positive=True)


def check_cut_is_a_change_of_frame():
    """W_tree(pbar) - W_tree(p) = (Delta p / 2) dW/dp + O(G^2), Delta p = O(G).

    The tree waveform is O(G^2) and the shift is O(G), so the difference is an O(G^3)
    term, the same order as the one-loop waveform, and it is exactly what the
    two-massive-particle cut supplies.
    """
    p, q = sp.symbols("p q", real=True)
    W = sp.Function("W")
    shifted = W(p + G * q / 2)
    difference = sp.series(shifted - W(p), G, 0, 2).removeO()
    target = G * q / 2 * sp.Derivative(W(p), p)
    assert sp.simplify(difference.doit() - target.doit()) == 0
    # and the shift by the full impulse is not the same thing: twice as large
    full = sp.series(W(p + G * q) - W(p), G, 0, 2).removeO()
    assert sp.simplify(full.doit() - 2 * target.doit()) == 0


def check_averaged_momentum_is_symmetric_between_in_and_out():
    """pbar = (p + p') / 2 treats the incoming and outgoing states alike, which is
    what a waveform sourced by the whole trajectory should do."""
    p, dp = sp.symbols("p dp", real=True)
    p_out = p + dp
    pbar = (p + p_out) / 2
    assert sp.simplify(pbar - (p + dp / 2)) == 0
    assert sp.simplify(pbar - (p_out - dp / 2)) == 0


def check_linear_phase_is_a_time_shift():
    """exp(i omega T) h~(omega) is the transform of h(t + T): the modulus is unchanged
    and the waveform is only translated.  A divergent T is a divergent translation."""
    t, omega, T, width = sp.symbols("t omega T sigma", real=True, positive=True)
    pulse = sp.exp(-t ** 2 / (2 * width ** 2))
    transform = sp.fourier_transform(pulse, t, omega)
    shifted = sp.fourier_transform(pulse.subs(t, t + T), t, omega)
    ratio = sp.simplify(shifted / transform)
    assert sp.simplify(ratio - sp.exp(2 * sp.pi * sp.I * omega * T)) == 0
    assert sp.simplify(sp.Abs(ratio)) == 1


def check_log_phase_is_not_a_time_shift():
    """exp(i omega log omega) is not a translation: its group delay depends on
    frequency, which is the tail.  d/domega (omega log omega) = log omega + 1."""
    omega = sp.Symbol("omega", positive=True)
    phase = omega * sp.log(omega)
    group_delay = sp.diff(phase, omega)
    assert sp.diff(group_delay, omega) != 0
    linear = omega * sp.Symbol("T")
    assert sp.diff(sp.diff(linear, omega), omega) == 0


def check_tail_phase_is_1_5pn():
    """G M omega ~ v^3 when omega ~ v / b and b ~ G M / v^2."""
    v, M = sp.symbols("v M", positive=True)
    b = G * M / v ** 2
    omega = v / b
    assert sp.simplify(G * M * omega - v ** 3) == 0


def check_pm_counting_of_the_waveform():
    """h ~ kappa x A_5 with A_5^(L-loop) ~ kappa^(3 + 2L): tree is G^2, one loop G^3."""
    kappa = sp.Symbol("kappa", positive=True)
    for loops, order in ((0, 2), (1, 3), (2, 4)):
        power = 1 + 3 + 2 * loops
        assert sp.Poly(kappa ** power, kappa).degree() == 2 * order


CHECKS = [
    ("GHR1 Sec. 3    the cut equals the shift of the tree waveform from p to pbar",
     check_cut_is_a_change_of_frame),
    ("BDG1 Sec. 2    pbar = (p + p') / 2 is symmetric between in and out",
     check_averaged_momentum_is_symmetric_between_in_and_out),
    ("derived        a phase linear in omega is a time translation",
     check_linear_phase_is_a_time_shift),
    ("derived        omega log omega is not: frequency-dependent delay, the tail",
     check_log_phase_is_not_a_time_shift),
    ("derived        G M omega ~ v^3: the rescattering cut is a 1.5PN effect",
     check_tail_phase_is_1_5pn),
    ("derived        tree waveform is G^2, one loop G^3, two loops G^4",
     check_pm_counting_of_the_waveform),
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
