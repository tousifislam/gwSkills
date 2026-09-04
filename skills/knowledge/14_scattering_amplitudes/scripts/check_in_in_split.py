"""Verify in_in_formalism_and_the_conservative_dissipative_split.md.

The retarded propagator is the time-symmetric one plus a piece odd under time
reversal, and the square of that odd piece is even.  That is the whole content of
"second order in the radiation-reaction force produces conservative-like effects", and
it is checked as a statement about parity rather than described.  The Feynman and
retarded prescriptions share their principal-value part and differ in the parity of
their on-shell part, which is why a "conservative" sector defined by the Feynman i0
prescription is not the same as the time-symmetric one.

References:
  PRY    Porto, Riva & Yang (2025), JHEP, arXiv:2409.05860
  DKLNP  Dlapa, Kalin, Liu, Neef & Porto (2023), PRL 130, 101401, arXiv:2210.05541
  D20    Damour (2020), arXiv:2010.01641, Eq. (6.8)

Run: python check_in_in_split.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

t = sp.Symbol("t", real=True)


def check_retarded_is_symmetric_plus_odd():
    """G_ret = (G_ret + G_adv)/2 + (G_ret - G_adv)/2, with G_adv(t) = G_ret(-t)."""
    retarded = sp.Function("G")(t)
    advanced = retarded.subs(t, -t)
    symmetric = (retarded + advanced) / 2
    dissipative = (retarded - advanced) / 2
    assert sp.simplify(symmetric + dissipative - retarded) == 0
    assert sp.simplify(symmetric.subs(t, -t) - symmetric) == 0
    assert sp.simplify(dissipative.subs(t, -t) + dissipative) == 0


def check_square_of_odd_is_even():
    """(G_ret - G_adv)^2 is even under t -> -t: a second-order radiation-reaction
    term has the parity of a conservative one."""
    retarded = sp.Function("G")(t)
    dissipative = (retarded - retarded.subs(t, -t)) / 2
    square = sp.expand(dissipative ** 2)
    assert sp.simplify(square.subs(t, -t) - square) == 0
    # and the product of an odd piece with an even piece stays odd
    symmetric = (retarded + retarded.subs(t, -t)) / 2
    cross = sp.expand(symmetric * dissipative)
    assert sp.simplify(cross.subs(t, -t) + cross) == 0


def check_feynman_and_retarded_share_the_principal_part():
    """In frequency space, with a finite regulator epsilon:

        G_ret = 1 / ((w + i eps)^2 - k^2),   G_F = 1 / (w^2 - k^2 + i eps).

    Off shell both tend to 1/(w^2 - k^2).  On shell, Im G_ret is odd in w and Im G_F
    is even in w.  The even part is what survives in an even-in-velocity observable.
    """
    k = 1.0
    eps = 1e-3
    grid = np.linspace(-3, 3, 6001)
    retarded = 1 / ((grid + 1j * eps) ** 2 - k ** 2)
    feynman = 1 / (grid ** 2 - k ** 2 + 1j * eps)
    off_shell = np.abs(np.abs(grid) - k) > 0.1
    assert np.allclose(retarded[off_shell].real, feynman[off_shell].real, rtol=1e-3)
    # parity of the on-shell parts
    mirrored = lambda arr: arr[::-1]
    assert np.allclose(retarded.imag, -mirrored(retarded.imag), atol=1e-9)
    assert np.allclose(feynman.imag, mirrored(feynman.imag), atol=1e-9)


def check_feynman_is_not_time_symmetric():
    """G_F - (G_ret + G_adv)/2 is not zero: it is the even on-shell part.  So a
    conservative sector defined with the Feynman i0 keeps something the
    time-symmetric propagator drops, and the two definitions differ on shell."""
    k = 1.0
    eps = 1e-3
    grid = np.linspace(-3, 3, 6001)
    retarded = 1 / ((grid + 1j * eps) ** 2 - k ** 2)
    advanced = 1 / ((grid - 1j * eps) ** 2 - k ** 2)
    feynman = 1 / (grid ** 2 - k ** 2 + 1j * eps)
    difference = feynman - (retarded + advanced) / 2
    assert np.max(np.abs(difference.imag)) > 100.0     # a delta-function spike
    assert np.allclose(difference.imag, difference.imag[::-1], atol=1e-9)
    # the on-shell imaginary part of the Feynman propagator is even, so it is
    # what an even-in-velocity observable picks up
    assert np.max(np.abs(feynman.imag - feynman.imag[::-1])) < 1e-9


def check_dissipative_angle_is_odd_in_p_infinity():
    """D20 Eq. (6.8): chi_3^rad = -2 nu p_infinity C^rad(gamma) / h^2.

    The radiative angle carries one power of p_infinity times a function of gamma,
    so it is odd under p_infinity -> -p_infinity while the conservative pieces are
    even.  Its square is even again.
    """
    p, nu, h = sp.symbols("p nu h", positive=True)
    C = sp.Symbol("C")
    radiative = -2 * nu * p * C / h ** 2
    assert sp.simplify(radiative.subs(p, -p) + radiative) == 0
    assert sp.simplify((radiative ** 2).subs(p, -p) - radiative ** 2) == 0


def check_boundary_term_is_a_total_derivative():
    """A memory term appears as a boundary term in the effective action: a total
    time derivative integrates to the difference of its endpoints, so it depends only
    on the asymptotic states and not on the path between them."""
    f = sp.Function("f")
    T = sp.Symbol("T", positive=True)
    integral = sp.integrate(sp.diff(f(t), t), (t, -T, T))
    assert sp.simplify(integral - (f(T) - f(-T))) == 0


CHECKS = [
    ("derived        G_ret = time-symmetric + odd part",
     check_retarded_is_symmetric_plus_odd),
    ("derived        odd squared is even: RR^2 has conservative parity",
     check_square_of_odd_is_even),
    ("derived        Feynman and retarded share the principal-value part",
     check_feynman_and_retarded_share_the_principal_part),
    ("derived        the Feynman prescription is not the time-symmetric one on shell",
     check_feynman_is_not_time_symmetric),
    ("D20 Eq. (6.8)  the 3PM radiative angle is odd in p_infinity",
     check_dissipative_angle_is_odd_in_p_infinity),
    ("derived        a boundary term depends on the endpoints alone",
     check_boundary_term_is_a_total_derivative),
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
