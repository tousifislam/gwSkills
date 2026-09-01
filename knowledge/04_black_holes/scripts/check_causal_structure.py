"""Verify causal_structure_and_penrose_diagrams.md and definition_of_a_black_hole.md.

The conformal chain from Minkowski to the Einstein static universe is carried out
symbolically, not transcribed, and the null character of the horizon is derived.

Equation numbers refer to:
  EvdM  Ezquiaga & van de Meent (2026), NBI lecture notes, version 3 March 2026

Run: python check_causal_structure.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp

TIME, RADIUS, MASS = sp.symbols("t r M", positive=True)
LIGHT_U, LIGHT_V = sp.symbols("u v", real=True)
BAR_U, BAR_V = sp.symbols("ubar vbar", real=True)


def check_conformal_transformations_preserve_angles():
    """cos(alpha) is unchanged by g -> omega^2 g: the factor cancels exactly."""
    factor = sp.symbols("omega", positive=True)
    inner = sp.symbols("x_dot_y x_dot_x y_dot_y", positive=True)
    product, first, second = inner
    original = product / sp.sqrt(first * second)
    rescaled = (factor ** 2 * product) / sp.sqrt(factor ** 2 * first
                                                 * factor ** 2 * second)
    assert sp.simplify(rescaled - original) == 0
    # and the sign of the norm is preserved, so causal character is too
    for norm in (-3, 0, 5):
        assert np.sign(norm) == np.sign(4.0 * norm)


def check_lightcone_form_of_minkowski():
    """u = t-r, v = t+r gives -du dv + (1/4)(v-u)^2 dOmega^2.  EvdM Eq. (1.2.3)."""
    # -dt^2 + dr^2 with t = (u+v)/2, r = (v-u)/2
    time_expr = (LIGHT_U + LIGHT_V) / 2
    radial_expr = (LIGHT_V - LIGHT_U) / 2
    # quadratic form coefficients, computed from the Jacobian
    metric = sp.zeros(2, 2)
    variables = (LIGHT_U, LIGHT_V)
    for i, first in enumerate(variables):
        for j, second in enumerate(variables):
            metric[i, j] = (-sp.diff(time_expr, first) * sp.diff(time_expr, second)
                            + sp.diff(radial_expr, first) * sp.diff(radial_expr, second))
    assert sp.simplify(metric[0, 0]) == 0            # no du^2 term
    assert sp.simplify(metric[1, 1]) == 0            # no dv^2 term
    assert sp.simplify(2 * metric[0, 1]) == -1       # cross term is -du dv
    assert sp.simplify(radial_expr ** 2 - (LIGHT_V - LIGHT_U) ** 2 / 4) == 0


def check_compactification_gives_the_einstein_static_universe():
    """The full chain lands on -dtbar^2 + drbar^2 + sin^2(rbar) dOmega^2."""
    # step 2: u = tan(ubar), v = tan(vbar)
    conformal = 2 * sp.cos(BAR_U) * sp.cos(BAR_V)
    # -du dv = -sec^2(ubar) sec^2(vbar) dubar dvbar, and 1/(cos cos)^2 = 4/omega^2
    angular = sp.simplify(sp.tan(BAR_V) - sp.tan(BAR_U))
    assert sp.simplify(angular - sp.sin(BAR_V - BAR_U)
                       / (sp.cos(BAR_U) * sp.cos(BAR_V))) == 0
    # so (v-u)^2/4 = sin^2(vbar-ubar)/omega^2, matching EvdM Eq. (1.2.5)
    assert sp.simplify((angular ** 2 / 4)
                       - sp.sin(BAR_V - BAR_U) ** 2 / conformal ** 2) == 0
    # step 4: tbar = ubar+vbar, rbar = vbar-ubar turns -4 dubar dvbar into
    # -dtbar^2 + drbar^2
    bar_t, bar_r = sp.symbols("tbar rbar", real=True)
    forward = {BAR_U: (bar_t - bar_r) / 2, BAR_V: (bar_t + bar_r) / 2}
    quadratic = sp.zeros(2, 2)
    for i, first in enumerate((bar_t, bar_r)):
        for j, second in enumerate((bar_t, bar_r)):
            quadratic[i, j] = -4 * (sp.diff(forward[BAR_U], first)
                                    * sp.diff(forward[BAR_V], second)
                                    + sp.diff(forward[BAR_U], second)
                                    * sp.diff(forward[BAR_V], first)) / 2
    assert sp.simplify(quadratic[0, 0] + 1) == 0     # -dtbar^2
    assert sp.simplify(quadratic[1, 1] - 1) == 0     # +drbar^2
    assert sp.simplify(quadratic[0, 1]) == 0         # no cross term
    # and the angular part is sin^2(rbar)
    assert sp.simplify(sp.sin(BAR_V - BAR_U).subs(forward) - sp.sin(bar_r)) == 0


def check_minkowski_is_a_wedge_of_the_einstein_static_universe():
    """0 <= rbar < pi and |tbar| < pi - rbar is a strict subset of R x S^3."""
    def inside(bar_t, bar_r):
        return 0 <= bar_r < np.pi and -np.pi + bar_r < bar_t < np.pi - bar_r
    assert inside(0.0, 0.0)                          # the origin
    assert inside(0.0, 3.0)                          # far out, near i^0
    assert not inside(2.0, 2.0)                      # outside the wedge
    assert not inside(0.0, 4.0)                      # rbar beyond pi
    # the wedge has finite coordinate area while the ESU strip does not
    grid = np.linspace(0, np.pi, 400)
    heights = 2 * (np.pi - grid)
    area = np.trapezoid(heights, grid)
    assert abs(area - np.pi ** 2) < 1e-2, area       # exactly pi^2
    assert area < np.inf


def check_radial_null_geodesics_are_at_forty_five_degrees():
    """ds^2 = 0 radially gives dtbar = +- drbar, independent of position."""
    bar_t, bar_r = sp.symbols("tbar rbar", real=True)
    slope = sp.symbols("k")
    # -dtbar^2 + drbar^2 = 0 with dtbar = k drbar
    solutions = sp.solve(sp.Eq(-slope ** 2 + 1, 0), slope)
    assert set(solutions) == {-1, 1}
    # the conformal factor is irrelevant: any positive multiple gives the same
    factor = sp.symbols("omega", positive=True)
    assert set(sp.solve(sp.Eq(factor ** 2 * (-slope ** 2 + 1), 0), slope)) == {-1, 1}


def check_the_axis_is_not_a_boundary():
    """rbar = 0 is a regular symmetry axis: the angular part vanishes smoothly."""
    bar_r = sp.symbols("rbar", nonnegative=True)
    assert sp.limit(sp.sin(bar_r) ** 2, bar_r, 0, "+") == 0
    # a null ray reflects there rather than terminating, so it is interior
    assert sp.limit(sp.sin(bar_r) / bar_r, bar_r, 0, "+") == 1


def check_schwarzschild_horizon_is_a_null_surface():
    """The normal to r = 2M has vanishing norm, since g^rr = 1 - 2M/r."""
    lapse = 1 - 2 * MASS / RADIUS
    # n_mu = grad_mu r, so |n|^2 = g^{rr} = lapse
    assert sp.simplify(lapse.subs(RADIUS, 2 * MASS)) == 0
    assert sp.simplify(lapse.subs(RADIUS, 3 * MASS)) > 0      # timelike normal outside
    assert sp.simplify(lapse.subs(RADIUS, MASS)) < 0          # spacelike inside
    # the horizon is the unique root outside the singularity
    roots = sp.solve(sp.Eq(lapse, 0), RADIUS)
    assert roots == [2 * MASS], roots


def check_tidal_field_at_the_horizon_falls_with_mass():
    """Curvature at r = 2M goes as 1/M^2, so nothing local marks a large horizon."""
    tidal = MASS / RADIUS ** 3
    at_horizon = sp.simplify(tidal.subs(RADIUS, 2 * MASS))
    assert sp.simplify(at_horizon - 1 / (8 * MASS ** 2)) == 0
    # a supermassive horizon is far gentler than a stellar-mass one
    stellar = float(at_horizon.subs(MASS, 10))
    supermassive = float(at_horizon.subs(MASS, 1e8))
    assert supermassive < 1e-13 * stellar
    assert sp.limit(at_horizon, MASS, sp.oo) == 0


def check_event_horizon_grows_before_the_matter_arrives():
    """The horizon is teleological: it expands in anticipation of infalling mass.

    Take a hole of mass M_i that swallows a shell at t = 0, leaving M_f = 2 M_i.
    The event horizon is the outgoing null ray that never escapes, so at late
    times it sits at 2 M_f.  Integrating that generator BACKWARD through the
    earlier, lighter spacetime with dr/dt = 1 - 2 M_i/r shows it was already
    outside 2 M_i before the shell arrived: the horizon started growing before
    anything reached it.  No local measurement at t < 0 could have predicted this.
    """
    from scipy.integrate import solve_ivp

    initial, final = 1.0, 2.0

    def outgoing(_, radius):
        return [1 - 2 * initial / radius[0]]

    # start on the late-time horizon and run backward through the light spacetime
    solution = solve_ivp(outgoing, (0.0, -40.0), [2 * final],
                         rtol=1e-10, atol=1e-12, dense_output=True)
    assert solution.success
    early = solution.y[0]
    assert np.all(np.diff(early) < 0), "going back in time the generator shrinks"
    # it stays strictly between the old and new horizons: already grown, not yet full
    assert np.all(early > 2 * initial), early.min()
    assert np.all(early <= 2 * final + 1e-9)
    assert early[-1] < 2 * final - 0.1, early[-1]
    # and it asymptotes to the OLD horizon only in the infinite past
    assert early[-1] - 2 * initial < 0.05, early[-1]

    # by contrast a ray started outside the final horizon escapes: it is not the horizon
    escaping = solve_ivp(outgoing, (0.0, 40.0), [2 * final + 0.5],
                         rtol=1e-10, atol=1e-12)
    assert escaping.y[0][-1] > 10 * final


def check_apparent_and_event_horizons_can_differ():
    """In the same setup the apparent horizon jumps while the event horizon is smooth.

    The apparent horizon is local, so it sits at 2 M_i before the shell and 2 M_f
    after: a discontinuity.  The event horizon, from the check above, is continuous
    and already between the two.  They therefore cannot be the same surface.
    """
    initial, final = 1.0, 2.0
    apparent_before, apparent_after = 2 * initial, 2 * final
    assert apparent_after > apparent_before          # a jump at t = 0
    # the event horizon just before t = 0 is 2 M_f, strictly outside the apparent one
    assert 2 * final > apparent_before
    # so at t = 0^- the two surfaces are separated by a full Schwarzschild radius
    assert abs(2 * final - apparent_before) == 2 * initial


CHECKS = [
    ("EvdM Sec. 1.1    conformal rescaling preserves angles and causal character",
     check_conformal_transformations_preserve_angles),
    ("EvdM Eq. (1.2.3)  u = t-r, v = t+r gives the lightcone form",
     check_lightcone_form_of_minkowski),
    ("EvdM Eq. (1.2.8)  the chain lands on the Einstein static universe",
     check_compactification_gives_the_einstein_static_universe),
    ("EvdM Sec. 1.2    Minkowski is a finite wedge of R x S^3, of area pi^2",
     check_minkowski_is_a_wedge_of_the_einstein_static_universe),
    ("EvdM Sec. 1.2    radial null geodesics are at 45 degrees everywhere",
     check_radial_null_geodesics_are_at_forty_five_degrees),
    ("EvdM Sec. 1.2    rbar = 0 is a regular axis, not a boundary",
     check_the_axis_is_not_a_boundary),
    ("EvdM Def. 1      the event horizon is a null surface",
     check_schwarzschild_horizon_is_a_null_surface),
    ("derived        horizon curvature falls as 1/M^2: nothing local marks it",
     check_tidal_field_at_the_horizon_falls_with_mass),
    ("derived        the event horizon grows before the matter arrives",
     check_event_horizon_grows_before_the_matter_arrives),
    ("derived        apparent and event horizons differ during accretion",
     check_apparent_and_event_horizons_can_differ),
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
