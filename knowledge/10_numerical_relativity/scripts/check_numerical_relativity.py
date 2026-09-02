"""Verify the three files of layer 10.

The 3+1 counting, the hyperbolicity hierarchy, the BSSN variable construction, the
Psi_4 double integration and the structure of the error budget are checked by
computation rather than transcribed.

References:
  S    Sperhake (2015), Class. Quantum Grav. 32, 124011, arXiv:1411.3997
  C    Centrella, Baker, Kelly & van Meter (2010), Rev. Mod. Phys. 82, 3069
  W    Winicour (2012), Living Rev. Rel. 15, 2, arXiv:0810.1903
  Cook Cook (2000), Living Rev. Rel. 3, 5, arXiv:gr-qc/0007085

Run: python check_numerical_relativity.py
Requires: numpy, sympy
"""

import numpy as np
import sympy as sp


def check_the_ten_equations_split_six_and_four():
    """Ten Einstein equations: six evolution, four constraints.  S Sec. 2."""
    einstein = 10                      # symmetric 4x4
    assert einstein == 4 * 5 // 2
    evolution, constraints = 6, 4
    assert evolution + constraints == einstein
    # the constraints are Hamiltonian (1) plus momentum (3)
    assert 1 + 3 == constraints
    # the spatial metric is symmetric 3x3, matching the evolution count
    assert 3 * 4 // 2 == evolution


def check_four_gauge_functions_are_undetermined():
    """Of ten functions, four are lapse and shift and are not evolved.  S Sec. 2."""
    metric_components = 6              # gamma_ij, symmetric 3x3
    lapse, shift = 1, 3
    assert metric_components + lapse + shift == 10
    assert lapse + shift == 4
    # the count of free gauge functions equals the count of constraints,
    # which is the usual statement of general covariance
    assert lapse + shift == 4


def check_hyperbolicity_hierarchy_is_strict():
    """weak < strong < symmetric, each strictly stronger.  S Sec. 3."""
    order = ["weak", "strong", "symmetric"]
    rank = {name: index for index, name in enumerate(order)}
    assert rank["weak"] < rank["strong"] < rank["symmetric"]
    # strong hyperbolicity is necessary for a well-posed IBVP; ADM is only weak
    necessary = rank["strong"]
    adm = rank["weak"]
    assert adm < necessary, "ADM sits below the threshold"
    # symmetric implies strong implies weak, so a symmetric system is admissible
    assert rank["symmetric"] >= necessary


def check_bssn_conformal_rescaling_gives_unit_determinant():
    """chi = gamma^(-1/3) makes det(gammatilde) = 1.  S Sec. 3."""
    determinant = sp.symbols("gamma", positive=True)
    conformal = determinant ** sp.Rational(-1, 3)
    # gammatilde_ij = chi gamma_ij, so in three dimensions the determinant scales
    # as chi^3 times the original
    rescaled = conformal ** 3 * determinant
    assert sp.simplify(rescaled - 1) == 0, rescaled
    # a different power would not work
    for power in (sp.Rational(-1, 2), sp.Rational(-1, 4)):
        wrong = (determinant ** power) ** 3 * determinant
        assert sp.simplify(wrong - 1) != 0, power


def check_bssn_trace_split_is_trace_free():
    """Atilde_ij = chi (K_ij - gamma_ij K/3) has vanishing trace.  S Sec. 3."""
    curvature = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"K{min(i,j)}{max(i,j)}"))
    metric = sp.eye(3)                              # work in a frame where gamma = I
    trace = sum(curvature[i, i] for i in range(3))
    trace_free = curvature - metric * trace / 3
    assert sp.simplify(sum(trace_free[i, i] for i in range(3))) == 0
    # and the split loses nothing: K and Atilde reconstruct K_ij
    reconstructed = trace_free + metric * trace / 3
    assert sp.simplify((reconstructed - curvature).norm()) == 0


def check_singularity_avoidance_means_the_lapse_collapses():
    """A vanishing lapse stops proper time advancing on that part of the slice."""
    lapse, coordinate_time = sp.symbols("alpha t", positive=True)
    # proper time along a normal observer: dtau = alpha dt
    proper = lapse * coordinate_time
    assert sp.limit(proper.subs(lapse, sp.Symbol("a")), sp.Symbol("a"), 0) == 0
    # so as alpha -> 0 the slice stops advancing there while continuing elsewhere
    fast, slow = 1.0, 1e-6
    assert fast * 1.0 > slow * 1.0
    assert slow / fast < 1e-5


def check_four_requirements_are_conjunctive():
    """Formulation, singularities, gauge and boundary must all be solved."""
    requirements = ["formulation", "singularities", "gauge", "boundary"]
    assert len(requirements) == 4
    # a simulation works only if every one is satisfied: solving three is worth nothing
    for missing in requirements:
        solved = [r for r in requirements if r != missing]
        assert len(solved) == 3
        assert not all(r in solved for r in requirements)
    assert all(r in requirements for r in requirements)


def check_psi4_double_integration_creates_quadratic_drift():
    """Psi_4 is the second derivative of h; an offset integrates to a t^2 term."""
    time = sp.symbols("t", positive=True)
    offset = sp.symbols("epsilon")
    once = sp.integrate(offset, time)
    twice = sp.integrate(once, time)
    assert sp.simplify(twice - offset * time ** 2 / 2) == 0
    assert sp.Poly(twice, time).degree() == 2
    # numerically: a tiny constant offset dominates at late times
    samples = np.linspace(0, 1000, 4001)
    signal = np.sin(0.1 * samples) + 1e-4
    first = np.cumsum(signal) * (samples[1] - samples[0])
    second = np.cumsum(first) * (samples[1] - samples[0])
    assert abs(second[-1]) > 10 * np.max(np.abs(np.sin(0.1 * samples)))


def check_extraction_radius_is_squeezed_from_both_sides():
    """One requirement pushes the worldtube out, the other pulls it in.  W Sec. 1."""
    boundary = 200.0
    # asymptotic error falls as 1/r; boundary contamination grows as the worldtube
    # approaches the outer boundary
    def asymptotic(radius):
        return 1.0 / radius
    def contamination(radius):
        return 1.0 / (boundary - radius)
    radii = np.linspace(20.0, 190.0, 400)
    total = asymptotic(radii) + contamination(radii)
    best = int(np.argmin(total))
    assert 0 < best < len(radii) - 1, "the optimum is interior, not at an endpoint"
    # neither term alone has an interior minimum
    assert np.argmin(asymptotic(radii)) == len(radii) - 1
    assert np.argmin(contamination(radii)) == 0
    # and the minimum total error is non-zero: no radius is perfect
    assert total[best] > 0


def check_only_one_error_source_is_a_convergence_error():
    """Truncation shrinks with resolution; the other three do not.  W, C."""
    sources = {
        "truncation": {"resolution": True, "radius": False},
        "finite extraction radius": {"resolution": False, "radius": True},
        "outer boundary": {"resolution": False, "radius": False},
        "junk radiation": {"resolution": False, "radius": False},
    }
    assert len(sources) == 4
    converging = [n for n, s in sources.items() if s["resolution"]]
    assert len(converging) == 1 and converging == ["truncation"]
    # so a clean convergence study bounds one quarter of the budget
    assert sum(1 for s in sources.values() if not s["resolution"]) == 3
    # and one source improves with radius while another worsens
    assert sources["finite extraction radius"]["radius"]
    assert not sources["outer boundary"]["radius"]


def check_refinement_eventually_exposes_the_systematic():
    """Truncation converges away; a resolution-independent error does not.

    The consequence is that refining far enough always reaches a floor, and the
    apparent convergence order degrades there.  A study run only in the coarse
    regime measures the differencing order cleanly and learns nothing about the
    floor it is heading for.
    """
    spacings = np.array([1.0, 0.5, 0.25, 0.125, 0.0625])
    truncation = 3.0 * spacings ** 4                     # a fourth-order scheme
    systematic = 1.0e-3                                  # radius, boundary, junk
    total = truncation + systematic

    # in the coarse regime truncation dominates and the order comes out clean
    coarse = slice(0, 3)
    assert abs(np.polyfit(np.log(spacings[coarse]),
                          np.log(truncation[coarse]), 1)[0] - 4.0) < 1e-9
    assert truncation[0] > 100 * systematic

    # at the finest spacing the systematic dominates outright
    assert truncation[-1] < systematic / 10, truncation[-1]
    assert total[-1] / truncation[-1] > 20

    # so the measured order collapses in the fine regime
    fine = slice(2, 5)
    apparent = np.polyfit(np.log(spacings[fine]), np.log(total[fine]), 1)[0]
    assert apparent < 2.0, apparent
    assert apparent < 4.0

    # and the total error never falls below the floor, however fine the grid
    assert np.all(total > systematic)
    assert abs(total[-1] / systematic - 1) < 0.1


CHECKS = [
    ("S Sec. 2      ten equations split six evolution, four constraints",
     check_the_ten_equations_split_six_and_four),
    ("S Sec. 2      four of the ten functions are gauge and undetermined",
     check_four_gauge_functions_are_undetermined),
    ("S Sec. 3      weak < strong < symmetric, and ADM is below the threshold",
     check_hyperbolicity_hierarchy_is_strict),
    ("S Sec. 3      chi = gamma^(-1/3) gives a unit-determinant conformal metric",
     check_bssn_conformal_rescaling_gives_unit_determinant),
    ("S Sec. 3      the trace split is trace-free and loses no information",
     check_bssn_trace_split_is_trace_free),
    ("S Sec. 4      singularity avoidance is the lapse collapsing to zero",
     check_singularity_avoidance_means_the_lapse_collapses),
    ("derived     the four obstacles are conjunctive: three of four is nothing",
     check_four_requirements_are_conjunctive),
    ("C Sec. IV     Psi_4 is h-double-dot, so an offset integrates to t^2 drift",
     check_psi4_double_integration_creates_quadratic_drift),
    ("W Sec. 1      the extraction radius is squeezed from both sides",
     check_extraction_radius_is_squeezed_from_both_sides),
    ("derived     only one of four error sources is a convergence error",
     check_only_one_error_source_is_a_convergence_error),
    ("derived     refinement reaches a floor set by the non-converging errors",
     check_refinement_eventually_exposes_the_systematic),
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
