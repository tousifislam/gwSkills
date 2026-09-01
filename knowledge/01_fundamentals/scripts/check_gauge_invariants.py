"""Verify the claims in gauge_invariant_metric_decomposition.md.

The decomposition and the gauge transformation laws are transcribed from the
paper; the invariance of Phi, Theta and Xi_i and the uniqueness relations are
derived here, so a transcription error surfaces as a failure.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_gauge_invariants.py
Requires: sympy
"""

import itertools

import sympy as sp

T, X, Y, Z = sp.symbols("t x y z")
SPACE = (X, Y, Z)
LEVI = sp.LeviCivita


def scalar(name):
    return sp.Function(name)(T, X, Y, Z)


def laplacian(expression):
    return sum(sp.diff(expression, coord, 2) for coord in SPACE)


def divergence_free_vector(prefix):
    """eps_i = curl(A)_i, which is divergence free identically."""
    potential = [sp.Function(f"{prefix}{k}")(T, X, Y, Z) for k in range(3)]
    vector = []
    for i in range(3):
        total = 0
        for j, k in itertools.product(range(3), repeat=2):
            total += LEVI(i, j, k) * sp.diff(potential[k], SPACE[j])
        vector.append(sp.expand(total))
    return vector


def tt_tensor():
    """A transverse-traceless spatial tensor: a plane wave along z."""
    argument = T - Z
    plus = sp.Function("hplus")(argument)
    cross = sp.Function("hcross")(argument)
    tensor = sp.zeros(3, 3)
    tensor[0, 0] = plus
    tensor[1, 1] = -plus
    tensor[0, 1] = cross
    tensor[1, 0] = cross
    return tensor


# -- gauge invariance, FH Eqs. (2.38)-(2.47) ---------------------------------

PHI_S, GAMMA, H_TRACE, LAMBDA = (scalar("phi"), scalar("gamma"),
                                 scalar("H"), scalar("lambda"))
BETA = divergence_free_vector("beta")
EPS = divergence_free_vector("eps")

A_GAUGE = scalar("A")
C_GAUGE = scalar("C")
B_GAUGE = divergence_free_vector("B")


def big_phi(phi, gamma, lam):
    """FH Eq. (2.45)."""
    return -phi + sp.diff(gamma, T) - sp.Rational(1, 2) * sp.diff(lam, T, 2)


def big_theta(trace, lam):
    """FH Eq. (2.46)."""
    return sp.Rational(1, 3) * (trace - laplacian(lam))


def big_xi(beta, eps):
    """FH Eq. (2.47)."""
    return [beta[i] - sp.Rational(1, 2) * sp.diff(eps[i], T) for i in range(3)]


def transformed_scalars():
    """FH Eqs. (2.38), (2.40), (2.41), (2.42)."""
    phi = PHI_S - sp.diff(A_GAUGE, T)
    gamma = GAMMA - A_GAUGE - sp.diff(C_GAUGE, T)
    trace = H_TRACE - 2 * laplacian(C_GAUGE)
    lam = LAMBDA - 2 * C_GAUGE
    return phi, gamma, trace, lam


def transformed_vectors():
    """FH Eqs. (2.39), (2.43)."""
    beta = [BETA[i] - sp.diff(B_GAUGE[i], T) for i in range(3)]
    eps = [EPS[i] - 2 * B_GAUGE[i] for i in range(3)]
    return beta, eps


def check_phi_is_gauge_invariant():
    phi, gamma, _, lam = transformed_scalars()
    difference = sp.expand(big_phi(phi, gamma, lam)
                           - big_phi(PHI_S, GAMMA, LAMBDA))
    assert difference == 0, f"residual {difference}"


def check_theta_is_gauge_invariant():
    _, _, trace, lam = transformed_scalars()
    difference = sp.expand(big_theta(trace, lam) - big_theta(H_TRACE, LAMBDA))
    assert difference == 0, f"residual {difference}"


def check_xi_is_gauge_invariant():
    beta, eps = transformed_vectors()
    after = big_xi(beta, eps)
    before = big_xi(BETA, EPS)
    for i in range(3):
        assert sp.expand(after[i] - before[i]) == 0, f"component {i}"


def check_htt_is_gauge_invariant():
    """FH Eq. (2.44): h^TT_ij does not transform.

    The substantive statement is that the whole gauge shift of h_ij is absorbed
    by the transformation laws for H, eps_i and lambda, leaving no residue for
    h^TT_ij to absorb.  A residue here would mean the gauge shift has a
    transverse-traceless part, and h^TT_ij would not be gauge invariant.
    """
    xi = [B_GAUGE[j] + sp.diff(C_GAUGE, SPACE[j]) for j in range(3)]
    for i, j in itertools.product(range(3), repeat=2):
        shift = -(sp.diff(xi[j], SPACE[i]) + sp.diff(xi[i], SPACE[j]))
        delta_trace = -2 * laplacian(C_GAUGE)
        delta_lambda = -2 * C_GAUGE
        delta_eps = [-2 * B_GAUGE[k] for k in range(3)]
        absorbed = sp.Rational(1, 3) * delta_trace * (1 if i == j else 0)
        absorbed += sp.Rational(1, 2) * (sp.diff(delta_eps[j], SPACE[i])
                                         + sp.diff(delta_eps[i], SPACE[j]))
        absorbed += sp.diff(delta_lambda, SPACE[i], SPACE[j])
        if i == j:
            absorbed -= sp.Rational(1, 3) * laplacian(delta_lambda)
        residue = sp.expand(shift - absorbed)
        assert residue == 0, f"component ({i},{j}) leaves residue {residue}"


def check_gauge_parameters_do_not_all_cancel():
    """A control: an arbitrary combination is NOT invariant.

    Without this, the invariance checks above would pass for a formula that
    happened to be identically zero.
    """
    phi, gamma, _, lam = transformed_scalars()
    naive = -phi + sp.diff(gamma, T)  # Phi with the lambda term dropped
    difference = sp.expand(naive - (-PHI_S + sp.diff(GAMMA, T)))
    assert difference != 0, "the control combination should not be invariant"


# -- uniqueness of the decomposition, FH text following Eq. (2.36) -----------

def assembled_spatial_metric():
    """h_ij from FH Eq. (2.31)."""
    tensor = tt_tensor()
    result = sp.zeros(3, 3)
    for i, j in itertools.product(range(3), repeat=2):
        value = tensor[i, j]
        value += sp.Rational(1, 3) * H_TRACE * (1 if i == j else 0)
        value += sp.Rational(1, 2) * (sp.diff(EPS[j], SPACE[i])
                                      + sp.diff(EPS[i], SPACE[j]))
        value += sp.diff(LAMBDA, SPACE[i], SPACE[j])
        if i == j:
            value -= sp.Rational(1, 3) * laplacian(LAMBDA)
        result[i, j] = sp.expand(value)
    return result


def check_gamma_is_determined():
    """grad^2 gamma = d_i h_ti, from FH Eq. (2.30)."""
    h_ti = [BETA[i] + sp.diff(GAMMA, SPACE[i]) for i in range(3)]
    divergence = sum(sp.diff(h_ti[i], SPACE[i]) for i in range(3))
    assert sp.expand(divergence - laplacian(GAMMA)) == 0


def check_lambda_is_determined():
    """2 grad^2 grad^2 lambda = 3 d_i d_j h_ij - grad^2 H."""
    h_ij = assembled_spatial_metric()
    double = sum(sp.diff(h_ij[i, j], SPACE[i], SPACE[j])
                 for i in range(3) for j in range(3))
    expected = 2 * laplacian(laplacian(LAMBDA))
    assert sp.expand(3 * double - laplacian(H_TRACE) - expected) == 0


def check_epsilon_is_determined():
    """3 grad^2 eps_i = 6 d_j h_ij - 2 d_i H - 4 d_i grad^2 lambda."""
    h_ij = assembled_spatial_metric()
    for i in range(3):
        divergence = sum(sp.diff(h_ij[i, j], SPACE[j]) for j in range(3))
        right = (6 * divergence - 2 * sp.diff(H_TRACE, SPACE[i])
                 - 4 * sp.diff(laplacian(LAMBDA), SPACE[i]))
        assert sp.expand(3 * laplacian(EPS[i]) - right) == 0, f"component {i}"


def check_function_counting():
    """16 free functions, 6 constraints, 10 independent, 6 gauge invariant."""
    free = 4 + 6 + 6           # scalars, vector components, tensor components
    constraints = 1 + 1 + 3 + 1  # FH Eqs. (2.32)-(2.35)
    assert free - constraints == 10
    invariant = 1 + 1 + (3 - 1) + (6 - 3 - 1)
    assert invariant == 6
    assert 10 - invariant == 4   # four gauge functions, matching xi^a


CHECKS = [
    ("Eq. (2.45)  Phi is gauge invariant", check_phi_is_gauge_invariant),
    ("Eq. (2.46)  Theta is gauge invariant", check_theta_is_gauge_invariant),
    ("Eq. (2.47)  Xi_i is gauge invariant", check_xi_is_gauge_invariant),
    ("Eq. (2.44)  h^TT_ij does not transform", check_htt_is_gauge_invariant),
    ("control  a truncated combination is not invariant",
     check_gauge_parameters_do_not_all_cancel),
    ("Eq. (2.30)  gamma is uniquely determined", check_gamma_is_determined),
    ("Eq. (2.31)  lambda is uniquely determined", check_lambda_is_determined),
    ("Eq. (2.31)  eps_i is uniquely determined", check_epsilon_is_determined),
    ("Sec. 2.2  16 - 6 = 10 functions, 6 gauge invariant", check_function_counting),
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
