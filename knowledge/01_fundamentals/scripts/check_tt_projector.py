"""Verify the algebraic claims in tt_projection_operator.md.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041v3

Run: python check_tt_projector.py
Requires: numpy
"""

import numpy as np

RNG = np.random.default_rng(20050105)
TOL = 1e-13


def random_directions(count):
    """Unit vectors drawn isotropically on the sphere."""
    vectors = RNG.normal(size=(count, 3))
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / norms


def projector(n):
    """P_ij = delta_ij - n_i n_j.  FH Eq. (4.20)."""
    return np.eye(3) - np.outer(n, n)


def lambda_operator(n):
    """Lambda_ij,kl = P_ik P_jl - (1/2) P_ij P_kl.  FH Eq. (4.22)."""
    p = projector(n)
    term_one = np.einsum("ik,jl->ijkl", p, p)
    term_two = np.einsum("ij,kl->ijkl", p, p)
    return term_one - 0.5 * term_two


def random_symmetric():
    """A random symmetric 3x3 tensor, with a non-zero trace."""
    matrix = RNG.normal(size=(3, 3))
    return matrix + matrix.T


def check_projector_is_transverse():
    for n in random_directions(200):
        assert np.abs(projector(n) @ n).max() < TOL


def check_projector_is_idempotent():
    for n in random_directions(200):
        p = projector(n)
        assert np.abs(p @ p - p).max() < TOL


def check_projector_trace_is_two():
    for n in random_directions(200):
        trace = np.trace(projector(n))
        assert abs(trace - 2.0) < TOL, f"P_kk = {trace}, expected 2"
    # The value 3 is what a naive three-space trace subtraction would assume.
    assert abs(np.trace(projector(random_directions(1)[0])) - 3.0) > 0.9


def check_lambda_annihilates_pure_trace():
    """Lambda_ij,kl delta_kl = 0, so I_ij and Ibar_ij give the same h^TT."""
    identity = np.eye(3)
    for n in random_directions(200):
        result = np.einsum("ijkl,kl->ij", lambda_operator(n), identity)
        assert np.abs(result).max() < TOL


def check_lambda_output_is_traceless():
    for n in random_directions(200):
        result = np.einsum("ijkl,kl->ij", lambda_operator(n), random_symmetric())
        assert abs(np.trace(result)) < TOL


def check_lambda_output_is_transverse():
    for n in random_directions(200):
        result = np.einsum("ijkl,kl->ij", lambda_operator(n), random_symmetric())
        assert np.abs(result @ n).max() < TOL


def check_lambda_is_idempotent():
    for n in random_directions(100):
        lam = lambda_operator(n)
        composed = np.einsum("ijmn,mnkl->ijkl", lam, lam)
        source = random_symmetric()
        once = np.einsum("ijkl,kl->ij", lam, source)
        twice = np.einsum("ijkl,kl->ij", composed, source)
        assert np.abs(once - twice).max() < TOL


def check_wrong_trace_coefficient_fails():
    """The (1/3) delta_ij delta_kl form does not produce a TT tensor.

    This is the reconstruction error named in failure mode 2.
    """
    failures = 0
    for n in random_directions(200):
        p = projector(n)
        wrong = (np.einsum("ik,jl->ijkl", p, p)
                 - (1.0 / 3.0) * np.einsum("ij,kl->ijkl", np.eye(3), np.eye(3)))
        result = np.einsum("ijkl,kl->ij", wrong, random_symmetric())
        if np.abs(result @ n).max() > 1e-8 or abs(np.trace(result)) > 1e-8:
            failures += 1
    assert failures == 200, "the wrong coefficient should fail for every direction"


CHECKS = [
    ("Eq. (4.20)  P is transverse to n", check_projector_is_transverse),
    ("Eq. (4.20)  P is idempotent", check_projector_is_idempotent),
    ("Eq. (4.20)  P_kk = 2, not 3", check_projector_trace_is_two),
    ("Eq. (4.22)  Lambda annihilates delta_kl", check_lambda_annihilates_pure_trace),
    ("Eq. (4.22)  Lambda output is traceless", check_lambda_output_is_traceless),
    ("Eq. (4.22)  Lambda output is transverse", check_lambda_output_is_transverse),
    ("Eq. (4.22)  Lambda is idempotent", check_lambda_is_idempotent),
    ("failure mode 2  (1/3) delta delta is not TT", check_wrong_trace_coefficient_fails),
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
