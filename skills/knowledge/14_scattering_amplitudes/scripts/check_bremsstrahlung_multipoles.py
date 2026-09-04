"""Verify amplitude_and_mpm_waveforms_agree_once_frames_match.md.

The leading post-Minkowskian waveform of a scattering encounter is the Newtonian
quadrupole of the straight line deflected at first order in G, Fourier transformed.
That transform is derived here numerically and compared, component by component, to
the modified-Bessel form the amplitude calculation prints, in the one variable
u = omega b / v that does not scale in the post-Newtonian limit.  The transform
identity behind the Bessel functions is checked separately, and the one-loop odd
kernel's low-velocity limit is shown to be the printed multiplier of the tree.

References:
  GHR2  Georgoudis, Heissenberg & Russo (2024), Phys. Rev. D, arXiv:2402.06361,
        Eqs. (17a), (26), (50), (52), (57), (66)
  BDG1  Bini, Damour & Geralico (2024), arXiv:2309.14925v3
  BDG2  Bini, Damour & Geralico (2024), arXiv:2407.02076

Run: python check_bremsstrahlung_multipoles.py
Requires: mpmath, sympy
"""

import mpmath as mp
import sympy as sp

mp.mp.dps = 20


def third_derivative_components(b, v):
    """Q'''_ij(t) of mu x_i x_j along the deflected straight line, at O(G), with
    G M = mu = 1.  Returns callables for the 11, 12, 22, 33 trace-free components."""

    def parts(t):
        r = mp.sqrt(b ** 2 + v ** 2 * t ** 2)
        x = (b, v * t)
        vel = (0, v)
        acc = (-x[0] / r ** 3, -x[1] / r ** 3)
        # d/dt of -x/r^3
        rdot = v ** 2 * t / r
        jerk = (-vel[0] / r ** 3 + 3 * x[0] * rdot / r ** 4,
                -vel[1] / r ** 3 + 3 * x[1] * rdot / r ** 4)
        q = [[0, 0], [0, 0]]
        for i in range(2):
            for j in range(2):
                q[i][j] = (x[i] * jerk[j] + 3 * vel[i] * acc[j]
                           + jerk[i] * x[j] + 3 * acc[i] * vel[j])
        trace = q[0][0] + q[1][1]
        return {"11": q[0][0] - trace / 3, "12": q[0][1],
                "22": q[1][1] - trace / 3, "33": -trace / 3}

    return parts


def transform(component, b, v, omega):
    """int e^{i omega t} Q'''(t) dt, split into cosine and sine parts."""
    parts = third_derivative_components(b, v)
    cos_part = mp.quadosc(lambda t: parts(t)[component] * mp.cos(omega * t),
                          [-mp.inf, mp.inf], omega=omega)
    sin_part = mp.quadosc(lambda t: parts(t)[component] * mp.sin(omega * t),
                          [-mp.inf, mp.inf], omega=omega)
    return cos_part + 1j * sin_part


def bessel_form(u):
    """GHR2 Eq. (50), up to the common prefactor -4 G m^2 nu / (3 p_infinity):
    U_11 ~ K_0 + 3 u K_1, U_12 ~ 3 i (u K_0 + K_1), U_22 ~ -(2 K_0 + 3 u K_1), U_33 ~ K_0."""
    k0 = mp.besselk(0, u)
    k1 = mp.besselk(1, u)
    return {"11": k0 + 3 * u * k1, "12": 3j * (u * k0 + k1),
            "22": -(2 * k0 + 3 * u * k1), "33": k0}


def check_component_ratios_match_the_bessel_form():
    """The ratios of the 11, 12 and 22 components to the 33 component, which are
    free of every normalisation, agree with GHR2 Eq. (50) at three values of u."""
    b, v = mp.mpf(1), mp.mpf("0.3")
    for u in (mp.mpf("0.5"), mp.mpf(1), mp.mpf(2)):
        omega = u * v / b
        derived = {c: transform(c, b, v, omega) for c in ("11", "12", "22", "33")}
        printed = bessel_form(u)
        for component in ("11", "12", "22"):
            ratio_derived = derived[component] / derived["33"]
            ratio_printed = printed[component] / printed["33"]
            assert abs(ratio_derived - ratio_printed) < 1e-6 * abs(ratio_printed), \
                (u, component, ratio_derived, ratio_printed)


def check_u_is_the_pn_invariant_variable():
    """GHR2 Eq. (26): u = omega b / p_infinity.  Rescaling v -> lambda v and
    omega -> lambda omega leaves u, and hence every ratio above, unchanged."""
    b = mp.mpf(1)
    reference = None
    for v in (mp.mpf("0.2"), mp.mpf("0.4")):
        omega = mp.mpf(1) * v / b       # u = 1 in both cases
        ratio = transform("11", b, v, omega) / transform("33", b, v, omega)
        if reference is None:
            reference = ratio
        assert abs(ratio - reference) < 1e-6, (v, ratio, reference)


def check_transform_identity():
    """GHR2 Eq. (66): int e^{i omega t} dt / [1 + (p t / b)^2]^alpha
                      = 2^(3/2 - alpha) sqrt(pi) u^(alpha - 1/2) K_(alpha - 1/2)(u) (b / p) / Gamma(alpha)."""
    b, p = mp.mpf(1), mp.mpf("0.5")
    for alpha in (mp.mpf("1.5"), mp.mpf("2.5")):
        for u in (mp.mpf("0.7"), mp.mpf("1.5")):
            omega = u * p / b
            value = mp.quadosc(lambda t: mp.cos(omega * t) / (1 + (p * t / b) ** 2) ** alpha,
                               [-mp.inf, mp.inf], omega=omega)
            closed = (2 ** (mp.mpf(3) / 2 - alpha) * mp.sqrt(mp.pi) * u ** (alpha - mp.mpf(1) / 2)
                      * mp.besselk(alpha - mp.mpf(1) / 2, u) * b / (p * mp.gamma(alpha)))
            assert abs(value - closed) < 1e-10, (alpha, u, value, closed)


def check_memory_pole_sits_in_the_12_component():
    """u K_0 + K_1 -> 1/u as u -> 0: the 12 component carries the 1/omega memory
    pole, because the velocity kick is along b and the velocity along e.  The 33
    component has only the logarithm."""
    u = sp.Symbol("u", positive=True)
    twelve = sp.series(u * sp.besselk(0, u) + sp.besselk(1, u), u, 0, 1).removeO()
    assert sp.limit(twelve * u, u, 0) == 1
    thirty_three = sp.series(sp.besselk(0, u), u, 0, 1).removeO()
    assert sp.limit(thirty_three * u, u, 0) == 0
    assert thirty_three.has(sp.log)


def check_one_loop_odd_kernel_low_velocity():
    """GHR2 Eq. (17a): B_1O^(i) = -[sigma (sigma^2 - 3/2) / (sigma^2 - 1)^(3/2)] pi G E omega A_0.
    At low velocity the bracket is -1/(2 v^3), and with omega = u p_infinity / b and
    E -> m this is Eq. (52): U_O = (pi G m u / (2 b p_infinity^2)) U_LO."""
    v = sp.Symbol("v", positive=True)
    sigma = 1 / sp.sqrt(1 - v ** 2)
    bracket = sigma * (sigma ** 2 - sp.Rational(3, 2)) / (sigma ** 2 - 1) ** sp.Rational(3, 2)
    assert sp.limit(bracket * v ** 3, v, 0) == -sp.Rational(1, 2)
    leading = -1 / (2 * v ** 3)
    G, m, b, u = sp.symbols("G m b u", positive=True)
    omega = u * v / b
    multiplier = sp.simplify(-leading * sp.pi * G * m * omega)
    assert sp.simplify(multiplier - sp.pi * G * m * u / (2 * b * v ** 2)) == 0


def check_radiated_energy_leading_term():
    """GHR2 Eq. (57): E_rad / (m nu^2) = (G^3 m^3 / b^3) pi p_infinity (37/15 + ...).
    With m^4 nu^2 = mu^2 M^2 this is the (37 pi / 15) G^3 mu^2 M^2 v / b^3 derived in
    check_radiated_energy_and_angular_momentum.py."""
    m1, m2 = sp.symbols("m1 m2", positive=True)
    m = m1 + m2
    nu = m1 * m2 / m ** 2
    mu = m1 * m2 / m
    assert sp.simplify(m * nu ** 2 * m ** 3 - mu ** 2 * m ** 2) == 0


CHECKS = [
    ("GHR2 Eq. (50)  Newtonian bremsstrahlung quadrupole is K_0, K_1 of u = omega b / v",
     check_component_ratios_match_the_bessel_form),
    ("GHR2 Eq. (26)  u is the variable that does not scale in the PN limit",
     check_u_is_the_pn_invariant_variable),
    ("GHR2 Eq. (66)  the Bessel transform identity",
     check_transform_identity),
    ("derived        the 1/omega memory pole sits in the 12 component",
     check_memory_pole_sits_in_the_12_component),
    ("GHR2 Eq. (17a) the odd one-loop kernel is the tree times pi G m u / (2 b v^2)",
     check_one_loop_odd_kernel_low_velocity),
    ("GHR2 Eq. (57)  37/15 in their normalisation is 37/15 in this layer's",
     check_radiated_energy_leading_term),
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
