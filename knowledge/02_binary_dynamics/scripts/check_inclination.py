"""Verify the claims in inclination_and_polarization_amplitudes.md.

The angular factors are derived here by projecting the circular-binary quadrupole
of layer 01 along a general direction, not taken from a source.

Run: python check_inclination.py
Requires: numpy
"""

import numpy as np

REDUCED = 0.25
SEPARATION = 10.0
OMEGA = SEPARATION ** -1.5
DISTANCE = 1.0e6
AMPLITUDE = 4.0 * REDUCED * OMEGA ** 2 * SEPARATION ** 2 / DISTANCE
SAMPLES = np.linspace(0.0, 2.0 * np.pi / OMEGA, 2001)


def quadrupole_second_derivative(time):
    """Layer 01, circular_binary_strain.md."""
    phase = 2.0 * OMEGA * time
    cosine = np.cos(phase)
    sine = np.sin(phase)
    matrix = np.array([[cosine, sine, 0.0],
                       [sine, -cosine, 0.0],
                       [0.0, 0.0, 0.0]])
    return -2.0 * OMEGA ** 2 * REDUCED * SEPARATION ** 2 * matrix


def polarizations(inclination, time):
    """h+ and hx in the (e_theta, e_phi) transverse basis."""
    direction = np.array([np.sin(inclination), 0.0, np.cos(inclination)])
    e_theta = np.array([np.cos(inclination), 0.0, -np.sin(inclination)])
    e_phi = np.array([0.0, 1.0, 0.0])
    projector = np.eye(3) - np.outer(direction, direction)
    operator = (np.einsum("ik,jl->ijkl", projector, projector)
                - 0.5 * np.einsum("ij,kl->ijkl", projector, projector))
    strain = (2.0 / DISTANCE) * np.einsum("ijkl,kl->ij", operator,
                                          quadrupole_second_derivative(time))
    plus = 0.5 * (e_theta @ strain @ e_theta - e_phi @ strain @ e_phi)
    cross = 0.5 * (e_theta @ strain @ e_phi + e_phi @ strain @ e_theta)
    return plus, cross


def amplitudes(inclination):
    values = np.array([polarizations(inclination, t) for t in SAMPLES])
    return np.max(np.abs(values[:, 0])), np.max(np.abs(values[:, 1]))


def check_plus_angular_factor():
    """h+ amplitude is A (1 + cos^2 iota) / 2."""
    for degrees in [0, 15, 30, 45, 60, 75, 90, 120, 180]:
        inclination = np.radians(degrees)
        plus, _ = amplitudes(inclination)
        expected = AMPLITUDE * (1.0 + np.cos(inclination) ** 2) / 2.0
        assert abs(plus - expected) / AMPLITUDE < 1e-6, (degrees, plus, expected)


def check_cross_angular_factor():
    """hx amplitude is A |cos iota|."""
    for degrees in [0, 15, 30, 45, 60, 75, 120, 180]:
        inclination = np.radians(degrees)
        _, cross = amplitudes(inclination)
        expected = AMPLITUDE * abs(np.cos(inclination))
        assert abs(cross - expected) / AMPLITUDE < 1e-6, (degrees, cross, expected)


def check_face_on_is_circularly_polarized():
    plus, cross = amplitudes(0.0)
    assert abs(plus - AMPLITUDE) / AMPLITUDE < 1e-6
    assert abs(cross - AMPLITUDE) / AMPLITUDE < 1e-6


def check_edge_on_kills_the_cross_polarization():
    plus, cross = amplitudes(np.pi / 2)
    assert cross / AMPLITUDE < 1e-12, cross
    assert abs(plus - AMPLITUDE / 2.0) / AMPLITUDE < 1e-6, plus


def check_edge_on_is_not_silent():
    """Failure mode 3: h+ is still A/2 edge on."""
    plus, _ = amplitudes(np.pi / 2)
    assert plus > 0.4 * AMPLITUDE


def check_polarizations_are_ninety_degrees_out_of_phase():
    inclination = np.radians(45.0)
    values = np.array([polarizations(inclination, t) for t in SAMPLES])
    plus = values[:, 0] - values[:, 0].mean()
    cross = values[:, 1] - values[:, 1].mean()
    correlation = np.mean(plus * cross) / (plus.std() * cross.std())
    assert abs(correlation) < 1e-10, correlation


def check_amplitude_ratio_measures_inclination():
    """A_x / A_+ = 2 cos(iota) / (1 + cos^2 iota), monotonic on [0, 90]."""
    ratios = []
    for degrees in [0, 20, 40, 60, 80, 90]:
        inclination = np.radians(degrees)
        plus, cross = amplitudes(inclination)
        expected = 2.0 * np.cos(inclination) / (1.0 + np.cos(inclination) ** 2)
        assert abs(cross / plus - expected) < 1e-6, degrees
        ratios.append(cross / plus)
    assert all(a > b for a, b in zip(ratios, ratios[1:])), ratios


def check_inclination_and_its_supplement_differ_in_the_cross_sign():
    """iota and 180 - iota give the same h+ and opposite-sign hx."""
    time = SAMPLES[7]
    plus_a, cross_a = polarizations(np.radians(50.0), time)
    plus_b, cross_b = polarizations(np.radians(130.0), time)
    assert abs(plus_a - plus_b) / AMPLITUDE < 1e-9
    assert abs(cross_a + cross_b) / AMPLITUDE < 1e-9
    assert abs(cross_a) / AMPLITUDE > 1e-3


def check_on_axis_amplitude_matches_layer_one():
    """A reproduces h of Flanagan & Hughes Eq. (4.43) on the orbital axis."""
    plus, cross = amplitudes(0.0)
    magnitude = np.sqrt(plus ** 2 + cross ** 2) / np.sqrt(2.0)
    assert abs(magnitude - AMPLITUDE) / AMPLITUDE < 1e-6


def check_chirp_mass_form_of_the_amplitude():
    """A = 4 M_c^(5/3) Omega^(2/3) / r, using mu M^(2/3) = M_c^(5/3)."""
    total = 1.0
    chirp = (REDUCED ** 3 * total ** 2) ** 0.2
    from_chirp = 4.0 * chirp ** (5.0 / 3.0) * OMEGA ** (2.0 / 3.0) / DISTANCE
    assert abs(from_chirp - AMPLITUDE) / AMPLITUDE < 1e-12, (from_chirp, AMPLITUDE)


def check_rotating_the_basis_mixes_the_polarizations():
    """A psi rotation mixes h+ and hx through 2 psi, so neither is basis free."""
    plus, cross = 0.7, -0.3
    for psi in [0.1, 0.7, 1.3]:
        rotated_plus = plus * np.cos(2 * psi) + cross * np.sin(2 * psi)
        rotated_cross = -plus * np.sin(2 * psi) + cross * np.cos(2 * psi)
        assert abs(rotated_plus ** 2 + rotated_cross ** 2
                   - (plus ** 2 + cross ** 2)) < 1e-12
        assert abs(rotated_plus - plus) > 1e-3


CHECKS = [
    ("derived  h+ amplitude is A (1 + cos^2 iota)/2", check_plus_angular_factor),
    ("derived  hx amplitude is A |cos iota|", check_cross_angular_factor),
    ("limit  face on is circularly polarized", check_face_on_is_circularly_polarized),
    ("limit  edge on kills hx", check_edge_on_kills_the_cross_polarization),
    ("failure mode  edge on is not silent, h+ = A/2", check_edge_on_is_not_silent),
    ("phase  h+ and hx are 90 degrees out of phase",
     check_polarizations_are_ninety_degrees_out_of_phase),
    ("inference  A_x/A_+ is monotonic in inclination",
     check_amplitude_ratio_measures_inclination),
    ("convention  iota and 180-iota differ in the sign of hx",
     check_inclination_and_its_supplement_differ_in_the_cross_sign),
    ("layer 01  on-axis amplitude matches FH Eq. (4.43)",
     check_on_axis_amplitude_matches_layer_one),
    ("chirp mass  A = 4 M_c^(5/3) Omega^(2/3) / r", check_chirp_mass_form_of_the_amplitude),
    ("convention  a psi rotation mixes the polarizations",
     check_rotating_the_basis_mixes_the_polarizations),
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
