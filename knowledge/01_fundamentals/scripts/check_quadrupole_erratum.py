"""Verify the Eq. (4.23) erratum claims in tt_projection_operator.md.

arXiv v1 and v2, and the published New J. Phys. 7, 204, print the quadrupole
formula with the transverse projection only.  arXiv v3 corrects it to the full
transverse-traceless projection.  These checks assert that the two forms differ,
that only the v3 form is traceless, and that the difference vanishes on the
orbital axis, which is why the error survived the paper's own worked example.

Equation numbers refer to:
  FH  Flanagan & Hughes, New J. Phys. 7, 204 (2005), arXiv:gr-qc/0501041

Run: python check_quadrupole_erratum.py
Requires: numpy
"""

import numpy as np

RNG = np.random.default_rng(20051005)
TOL = 1e-13

# Circular binary parameters, geometric units.  Values are arbitrary; every
# claim below is a structural statement, not a numerical coincidence.
MU = 0.25
SEPARATION = 10.0
OMEGA = SEPARATION ** -1.5
DISTANCE = 1.0e6


def quadrupole_second_derivative(time):
    """d^2 Ibar_ij / dt^2 for a circular binary.  FH Eq. (4.42), corrected.

    The printed Eq. (4.42) carries -sin(2 Omega t) in the (2,1) entry, which
    makes it asymmetric.  See circular_binary_strain.md.
    """
    phase = 2.0 * OMEGA * time
    cos = np.cos(phase)
    sin = np.sin(phase)
    matrix = np.array([[cos, sin, 0.0],
                       [sin, -cos, 0.0],
                       [0.0, 0.0, 0.0]])
    return -2.0 * OMEGA ** 2 * MU * SEPARATION ** 2 * matrix


def projector(n):
    return np.eye(3) - np.outer(n, n)


def strain_v3(n, time):
    """FH Eq. (4.23) as printed in arXiv v3.  Transverse and traceless."""
    p = projector(n)
    source = quadrupole_second_derivative(time)
    transverse = p @ source @ p
    return (2.0 / DISTANCE) * (transverse - 0.5 * p * np.trace(p @ source))


def strain_v1(n, time):
    """FH Eq. (4.23) as printed in arXiv v1, v2 and New J. Phys.  Transverse only."""
    p = projector(n)
    source = quadrupole_second_derivative(time)
    return (2.0 / DISTANCE) * (p @ source @ p)


def random_directions(count):
    vectors = RNG.normal(size=(count, 3))
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


TIMES = np.linspace(0.0, 2.0 * np.pi / OMEGA, 37)
Z_AXIS = np.array([0.0, 0.0, 1.0])
X_AXIS = np.array([1.0, 0.0, 0.0])


def check_v3_is_traceless():
    for n in random_directions(200):
        for time in TIMES:
            assert abs(np.trace(strain_v3(n, time))) < TOL


def check_v3_is_transverse():
    for n in random_directions(200):
        for time in TIMES:
            assert np.abs(strain_v3(n, time) @ n).max() < TOL


def check_v1_is_not_traceless():
    """The published form fails to be traceless away from the orbital axis."""
    offenders = 0
    for n in random_directions(200):
        traces = [abs(np.trace(strain_v1(n, time))) for time in TIMES]
        if max(traces) > 1e-12:
            offenders += 1
    assert offenders == 200, f"only {offenders} of 200 directions showed a trace"


def check_forms_agree_on_the_orbital_axis():
    """This is why the error survived two versions and refereeing.

    FH Sec. 4.4 evaluates the field on the z axis only.
    """
    for time in TIMES:
        difference = strain_v3(Z_AXIS, time) - strain_v1(Z_AXIS, time)
        assert np.abs(difference).max() < TOL


def check_forms_differ_off_axis():
    for n in random_directions(200):
        if abs(abs(n[2]) - 1.0) < 1e-6:
            continue
        differences = [np.abs(strain_v3(n, t) - strain_v1(n, t)).max() for t in TIMES]
        assert max(differences) > 1e-12


def check_spurious_trace_is_the_size_of_the_signal():
    """At n = x the published form's trace reaches h of FH Eq. (4.43).

    The error is not a small correction.  It is the same order as the waveform.
    """
    expected = 4.0 * MU * OMEGA ** 2 * SEPARATION ** 2 / DISTANCE
    traces = [abs(np.trace(strain_v1(X_AXIS, time))) for time in TIMES]
    assert abs(max(traces) - expected) / expected < 1e-10, (
        f"max spurious trace {max(traces)}, expected {expected}")


def check_trace_free_input_does_not_rescue_the_v1_form():
    """Feeding the trace-free Ibar rather than I does not make v1 traceless.

    The source used above is already trace free, so this is implicit, but it is
    the specific misconception worth pinning: trace removal in three-space is not
    the TT projection.
    """
    source = quadrupole_second_derivative(0.3 / OMEGA)
    assert abs(np.trace(source)) < TOL, "input is already trace free"
    assert abs(np.trace(strain_v1(X_AXIS, 0.3 / OMEGA))) > 1e-12


CHECKS = [
    ("v3 Eq. (4.23)  output is traceless", check_v3_is_traceless),
    ("v3 Eq. (4.23)  output is transverse", check_v3_is_transverse),
    ("v1 Eq. (4.23)  output is NOT traceless off axis", check_v1_is_not_traceless),
    ("erratum  v1 and v3 agree on the orbital axis", check_forms_agree_on_the_orbital_axis),
    ("erratum  v1 and v3 differ off axis", check_forms_differ_off_axis),
    ("erratum  spurious trace reaches h of Eq. (4.43)",
     check_spurious_trace_is_the_size_of_the_signal),
    ("erratum  trace-free input does not rescue v1",
     check_trace_free_input_does_not_rescue_the_v1_form),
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
