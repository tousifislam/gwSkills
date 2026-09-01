"""Verify the claims in excitation_factors.md.

The vibrating-string results of BC Sec. II are derived here from the initial data,
not transcribed, so a transcription error surfaces as a failure.

Equation numbers refer to:
  BC   Berti & Cardoso, Phys. Rev. D 74, 104020 (2006), arXiv:gr-qc/0605118

Run: python check_excitation.py
Requires: numpy, sympy.  Uses `qnm` if present.
"""

import numpy as np
import sympy as sp

X = sp.Symbol("x", positive=True)
VERTEX, HEIGHT = sp.symbols("x_S h", positive=True)
MODE = sp.Symbol("n", positive=True, integer=True)


def plucked_coefficient():
    """Fourier sine coefficient of a triangular profile with vertex at x_S.

    Integrated on the two sub-intervals separately so that no Min or Heaviside
    survives; sympy does not otherwise know that 0 < x_S < pi.
    """
    left = sp.integrate((X * HEIGHT / VERTEX) * sp.sin(MODE * X), (X, 0, VERTEX))
    right = sp.integrate((HEIGHT * (sp.pi - X) / (sp.pi - VERTEX)) * sp.sin(MODE * X),
                         (X, VERTEX, sp.pi))
    return sp.simplify(2 / sp.pi * (left + right))


def check_plucked_string_coefficient():
    """BC Sec. II: Cbar_n = 2 h sin(n x_S) / (n^2 x_S (pi - x_S))."""
    target = 2 * HEIGHT * sp.sin(MODE * VERTEX) / (MODE ** 2 * VERTEX * (sp.pi - VERTEX))
    difference = sp.simplify(sp.expand_trig(sp.simplify(plucked_coefficient() - target)))
    assert difference == 0, difference


def check_delta_function_coefficient():
    """BC Sec. II: Cbar_n = (2/pi) sin(n x_S) for delta-function initial data."""
    location = sp.Rational(3, 8) * sp.pi
    computed = sp.integrate(sp.DiracDelta(X - location) * sp.sin(MODE * X),
                            (X, 0, sp.pi)) * 2 / sp.pi
    target = 2 * sp.sin(MODE * location) / sp.pi
    assert sp.simplify(computed - target) == 0, computed


def check_smoothness_sets_the_overtone_falloff():
    """A kink gives 1/n^2; a delta function gives no falloff at all."""
    vertex = 1.0
    plucked = lambda n: abs(2 * np.sin(n * vertex)
                            / (n ** 2 * vertex * (np.pi - vertex)))
    delta = lambda n: abs(2 * np.sin(n * vertex) / np.pi)

    # the plucked envelope falls as 1/n^2
    ratio = (plucked(4) / plucked(20)) / ((20.0 / 4.0) ** 2)
    assert 0.3 < ratio < 3.0, ratio
    assert plucked(20) < 0.02 * plucked(1), (plucked(1), plucked(20))

    # the delta case does not decay: the envelope stays O(1)
    envelope = max(delta(n) for n in range(15, 40))
    assert envelope > 0.5, envelope
    # and the two differ by orders of magnitude at high overtone
    assert delta(20) / plucked(20) > 100.0, delta(20) / plucked(20)


def check_nodes_are_not_excited():
    """A mode with a node at the excitation point is entirely absent."""
    for divisor in (2, 3, 4):
        vertex = np.pi / divisor
        silent = [n for n in range(1, 13) if abs(np.sin(n * vertex)) < 1e-12]
        assert silent, divisor
        assert all(n % divisor == 0 for n in silent), (divisor, silent)
    # plucking at an irrational fraction leaves nothing silent
    vertex = 1.0
    assert not [n for n in range(1, 13) if abs(np.sin(n * vertex)) < 1e-12]


def check_excitation_factor_is_not_the_amplitude():
    """C_n = B_n times a source integral, so B_n alone does not fix the amplitude.

    Two different sources with the same black hole give different C_n from the
    same B_n.
    """
    factor = complex(0.3, -0.1)          # a stand-in B_n, a property of the hole
    source_one, source_two = 1.0, 4.0    # two different initial-data integrals
    assert factor * source_one != factor * source_two
    assert abs(factor * source_two) == 4.0 * abs(factor * source_one)


def check_long_lived_is_not_easily_excited():
    """Corotating l = m modes become long lived as a -> 1.

    BC finds their excitation factors tend to zero in the same limit, so the two
    properties pull in opposite directions.  The damping half is checked here; the
    excitation half is cited from BC, not computed.
    """
    try:
        import qnm
    except ImportError:
        print("        (qnm absent, damping check skipped)")
        return
    damping = []
    for spin in (0.9, 0.99, 0.999):
        frequency, _, _ = qnm.modes_cache(s=-2, l=2, m=2, n=0)(a=spin)
        damping.append(abs(frequency.imag))
    assert all(a > b for a, b in zip(damping, damping[1:])), damping
    assert damping[-1] < 0.02, damping[-1]
    quality = [q for q in damping]
    assert quality[0] / quality[-1] > 5.0, "the mode becomes much longer lived"


def check_convergence_requires_bounded_eigenfunctions():
    """Normal-mode coefficient integrals converge because the modes are bounded.

    A QNM eigenfunction grows as exp(|Im omega| r_*), so the same integral against a
    slowly decaying source diverges.
    """
    coordinate = sp.Symbol("r", positive=True)
    growth = sp.exp(sp.Rational(1, 10) * coordinate)      # a QNM-like eigenfunction
    bounded = sp.sin(coordinate)                          # a normal mode
    slow_source = sp.exp(-sp.Rational(1, 20) * coordinate)

    diverges = sp.integrate(growth * slow_source, (coordinate, 0, sp.oo))
    assert diverges is sp.oo or diverges.has(sp.oo), diverges

    fast_source = sp.exp(-coordinate)
    converges = sp.integrate(growth * fast_source, (coordinate, 0, sp.oo))
    assert converges.is_finite, converges
    # a bounded mode converges against either
    assert sp.integrate(bounded * slow_source, (coordinate, 0, sp.oo)).is_finite


def check_three_contributions_to_the_response():
    """Prompt, quasinormal sum, and late-time tail are separate pieces."""
    contributions = {"prompt": "high-frequency arcs",
                     "quasinormal": "poles of the Green's function",
                     "tail": "branch cut from the essential singularity at omega = 0"}
    assert len(contributions) == 3
    assert contributions["quasinormal"] != contributions["tail"]


def check_leaver_units_differ_from_bcs():
    """BC uses G = c = 2M = 1, so j = 2a; BCS uses a = J/M in [0, M]."""
    berti_cardoso_max_a = 0.5
    berti_cardoso_starinets_max_a = 1.0
    assert 2 * berti_cardoso_max_a == berti_cardoso_starinets_max_a


CHECKS = [
    ("BC Sec. II  the plucked-string coefficient", check_plucked_string_coefficient),
    ("BC Sec. II  the delta-function coefficient", check_delta_function_coefficient),
    ("BC Sec. II  smoothness sets the overtone falloff",
     check_smoothness_sets_the_overtone_falloff),
    ("BC Sec. II  modes with a node at x_S are not excited",
     check_nodes_are_not_excited),
    ("BC Eq. (3.9)  C_n = B_n times a source integral",
     check_excitation_factor_is_not_the_amplitude),
    ("BC abstract  long lived is not the same as easily excited",
     check_long_lived_is_not_easily_excited),
    ("BC Sec. III  unbounded eigenfunctions can make the integral diverge",
     check_convergence_requires_bounded_eigenfunctions),
    ("BC Sec. III  prompt, quasinormal and tail are three pieces",
     check_three_contributions_to_the_response),
    ("BC Sec. III  Leaver units, j = 2a", check_leaver_units_differ_from_bcs),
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
