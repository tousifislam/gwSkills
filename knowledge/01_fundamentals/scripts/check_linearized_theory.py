"""Verify the claims in the Sec. 2 knowledge files.

Covers metric_perturbation_and_linearization.md,
gauge_transformations_and_lorenz_gauge.md, linearized_einstein_equations.md and
transverse_traceless_gauge.md.

Everything is computed symbolically from the definitions, not transcribed from
the paper, so a transcription error in a knowledge file shows up as a failure.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_linearized_theory.py
Requires: sympy
"""

import itertools

import sympy as sp

COORDS = sp.symbols("t x y z")
ETA = sp.diag(-1, 1, 1, 1)
RANGE4 = range(4)


def symmetric_field(prefix):
    """A general symmetric rank-2 field of the four coordinates."""
    entries = {}
    for a, b in itertools.combinations_with_replacement(RANGE4, 2):
        entries[(a, b)] = sp.Function(f"{prefix}{a}{b}")(*COORDS)
        entries[(b, a)] = entries[(a, b)]
    return sp.Matrix(4, 4, lambda a, b: entries[(a, b)])


def trace_reverse(h):
    """hbar_ab = h_ab - (1/2) eta_ab h.  FH Sec. 2."""
    trace = sum(ETA.inv()[a, b] * h[a, b] for a in RANGE4 for b in RANGE4)
    return sp.Matrix(4, 4, lambda a, b: h[a, b] - sp.Rational(1, 2) * ETA[a, b] * trace)


def spacetime_trace(h):
    inverse = ETA.inv()
    return sp.expand(sum(inverse[a, b] * h[a, b] for a in RANGE4 for b in RANGE4))


def christoffel(h):
    """Gamma^a_bc to first order.  FH Eq. (2.2)."""
    inverse = ETA.inv()
    gamma = {}
    for a, b, c in itertools.product(RANGE4, repeat=3):
        total = 0
        for d in RANGE4:
            total += inverse[a, d] * (sp.diff(h[d, b], COORDS[c])
                                      + sp.diff(h[d, c], COORDS[b])
                                      - sp.diff(h[b, c], COORDS[d]))
        gamma[(a, b, c)] = sp.Rational(1, 2) * total
    return gamma


def riemann_up(h, index_sets):
    """R^a_bcd = d_c Gamma^a_bd - d_d Gamma^a_bc, for the requested index sets."""
    gamma = christoffel(h)
    result = {}
    for a, b, c, d in index_sets:
        result[(a, b, c, d)] = sp.expand(sp.diff(gamma[(a, b, d)], COORDS[c])
                                         - sp.diff(gamma[(a, b, c)], COORDS[d]))
    return result


def gauge_shift(h, xi):
    """h_ab -> h_ab - 2 d_(a xi_b).  FH Eq. (2.8)."""
    return sp.Matrix(4, 4, lambda a, b: h[a, b]
                     - sp.diff(xi[a], COORDS[b]) - sp.diff(xi[b], COORDS[a]))


def wave_operator(field):
    """box = grad^2 - d_t^2, from the (-,+,+,+) signature."""
    return (sp.diff(field, COORDS[1], 2) + sp.diff(field, COORDS[2], 2)
            + sp.diff(field, COORDS[3], 2) - sp.diff(field, COORDS[0], 2))


H = symmetric_field("h")
RITJT_SETS = [(a, 0, b, 0) for a in RANGE4 for b in RANGE4]


def check_trace_reversal_is_an_involution():
    once = trace_reverse(H)
    twice = trace_reverse(once)
    difference = sp.expand(twice - H)
    assert difference == sp.zeros(4, 4), f"residual {difference}"


def check_trace_reversal_flips_the_trace():
    hbar = trace_reverse(H)
    assert sp.expand(spacetime_trace(hbar) + spacetime_trace(H)) == 0


def check_riemann_is_gauge_invariant():
    """FH Eq. (2.3) is invariant under FH Eq. (2.8), for arbitrary xi."""
    xi = [sp.Function(f"xi{a}")(*COORDS) for a in RANGE4]
    shifted = gauge_shift(H, xi)
    before = riemann_up(H, RITJT_SETS)
    after = riemann_up(shifted, RITJT_SETS)
    for key in before:
        assert sp.expand(before[key] - after[key]) == 0, f"component {key} shifted"


def check_lorenz_gauge_divergence_shift():
    """d^a hbar'_ab = d^a hbar_ab - box xi_b.  FH Eq. (2.12)."""
    xi = [sp.Function(f"xi{a}")(*COORDS) for a in RANGE4]
    inverse = ETA.inv()
    before = trace_reverse(H)
    after = trace_reverse(gauge_shift(H, xi))
    for b in RANGE4:
        div_before = sum(inverse[a, c] * sp.diff(before[c, b], COORDS[a])
                         for a in RANGE4 for c in RANGE4)
        div_after = sum(inverse[a, c] * sp.diff(after[c, b], COORDS[a])
                        for a in RANGE4 for c in RANGE4)
        # xi_b here carries a lower index, matching FH Eq. (2.8).
        expected = sp.expand(div_before - wave_operator(xi[b]))
        assert sp.expand(div_after - expected) == 0, f"component {b}"


def tt_plane_wave():
    """A TT plane wave along z.  FH Eqs. (2.22), (2.23)."""
    omega, k = sp.symbols("omega k", positive=True)
    plus = sp.Function("hplus")
    cross = sp.Function("hcross")
    argument = COORDS[0] - COORDS[3]
    h = sp.zeros(4, 4)
    h[1, 1] = plus(argument)
    h[2, 2] = -plus(argument)
    h[1, 2] = cross(argument)
    h[2, 1] = cross(argument)
    return h, omega, k


def check_tt_wave_satisfies_the_gauge_conditions():
    h, _, _ = tt_plane_wave()
    assert h[0, 0] == 0
    for i in RANGE4:
        assert h[0, i] == 0, "h_ti must vanish, FH Eq. (2.18)"
    spatial_trace = sum(h[i, i] for i in (1, 2, 3))
    assert sp.simplify(spatial_trace) == 0, "traceless, FH Eq. (2.19)"
    for j in (1, 2, 3):
        divergence = sum(sp.diff(h[i, j], COORDS[i]) for i in (1, 2, 3))
        assert sp.simplify(divergence) == 0, "transverse, FH Eq. (2.20)"


def check_riemann_from_tt_metric():
    """R_itjt = -(1/2) d_t^2 h^TT_ij.  FH Eq. (2.21)."""
    h, _, _ = tt_plane_wave()
    components = riemann_up(h, [(i, 0, j, 0) for i in (1, 2, 3) for j in (1, 2, 3)])
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            # R_itjt = eta_ii R^i_tjt, and eta_ii = +1 for spatial i.
            lowered = components[(i, 0, j, 0)]
            expected = -sp.Rational(1, 2) * sp.diff(h[i, j], COORDS[0], 2)
            assert sp.simplify(lowered - expected) == 0, f"component ({i},{j})"


def check_tt_wave_is_a_vacuum_solution():
    h, _, _ = tt_plane_wave()
    for a in RANGE4:
        for b in RANGE4:
            assert sp.simplify(wave_operator(h[a, b])) == 0


def check_trace_reversal_is_trivial_for_tt():
    """A TT perturbation is its own trace reverse.  FH Sec. 2.1."""
    h, _, _ = tt_plane_wave()
    assert sp.simplify(spacetime_trace(h)) == 0
    assert sp.expand(trace_reverse(h) - h) == sp.zeros(4, 4)


def check_wave_operator_sign():
    """box = grad^2 - d_t^2 follows from the (-,+,+,+) signature."""
    field = sp.Function("f")(*COORDS)
    inverse = ETA.inv()
    from_metric = sum(inverse[a, b] * sp.diff(field, COORDS[a], COORDS[b])
                      for a in RANGE4 for b in RANGE4)
    assert sp.expand(from_metric - wave_operator(field)) == 0


def check_dispersion_relation():
    """box hbar = 0 forces omega = |k| for a plane wave.  FH Eq. (2.17)."""
    omega, kz = sp.symbols("omega kz", positive=True)
    field = sp.exp(sp.I * (kz * COORDS[3] - omega * COORDS[0]))
    residual = sp.simplify(wave_operator(field) / field)
    solutions = sp.solve(sp.Eq(residual, 0), omega)
    assert kz in solutions, f"expected omega = kz, got {solutions}"


CHECKS = [
    ("Sec. 2  trace reversal is an involution", check_trace_reversal_is_an_involution),
    ("Sec. 2  hbar^a_a = -h", check_trace_reversal_flips_the_trace),
    ("Eq. (2.3)  linearized Riemann is gauge invariant", check_riemann_is_gauge_invariant),
    ("Eq. (2.12)  divergence shifts by box xi_b", check_lorenz_gauge_divergence_shift),
    ("Eqs. (2.18)-(2.20)  TT wave satisfies the gauge conditions",
     check_tt_wave_satisfies_the_gauge_conditions),
    ("Eq. (2.21)  R_itjt = -(1/2) hddot^TT_ij", check_riemann_from_tt_metric),
    ("Eq. (2.16)  the TT wave is a vacuum solution", check_tt_wave_is_a_vacuum_solution),
    ("Sec. 2.1  h^TT equals its own trace reverse", check_trace_reversal_is_trivial_for_tt),
    ("Sec. 2  box = grad^2 - d_t^2", check_wave_operator_sign),
    ("Eq. (2.17)  omega = |k|, no dispersion", check_dispersion_relation),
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
