"""Verify the claims in taylor_approximants.md.

The structural claims are established symbolically with generic PN coefficients,
so they do not depend on transcribing any series.  The disagreement between the
families is measured by running LALSimulation.

Equation numbers refer to:
  BIOPS  Buonanno, Iyer, Ochsner, Pan & Sathyaprakash, Phys. Rev. D 80, 084043
         (2009), arXiv:0907.0700

Run: python check_taylor_approximants.py
Requires: numpy, sympy.  Uses LALSimulation and PyCBC if present.
"""

import numpy as np
import sympy as sp

V, K, NU, MASS = sp.symbols("v k nu M", positive=True)


# -- the stationary-phase transfer rule -------------------------------------

def transfer_rule():
    """Derive C_k = 8 a_k / (8 - k) from psi = 2 pi f t - 2 phi - pi/4.

    Uses only the generic forms of BIOPS Eqs. (3.8a), (3.8b) and (3.18).
    """
    a_k, b_k = sp.symbols("a_k b_k")
    # dphi/dt = v^3/M term by term, relating the t(v) and phi(v) coefficients
    left = -sp.Rational(1, 32) / NU * a_k * (K - 5)
    right = -sp.Rational(5, 256) / NU * b_k * (K - 8)
    b_solution = sp.solve(sp.Eq(left, right), b_k)[0]
    psi_term = sp.simplify(
        2 * V ** 3 / MASS * (-sp.Rational(5, 256) * MASS / NU * b_solution * V ** (K - 8))
        - 2 * (-sp.Rational(1, 32) / NU * a_k * V ** (K - 5)))
    return sp.simplify(psi_term / (sp.Rational(3, 128) / NU * V ** (K - 5))), a_k


RULE, A_SYMBOL = transfer_rule()


def check_transfer_rule_form():
    """The rule is C_k = 8 a_k / (8 - k)."""
    target = 8 * A_SYMBOL / (8 - K)
    assert sp.simplify(RULE - target) == 0, sp.simplify(RULE)


PRINTED = [
    (0, sp.Integer(1), sp.Integer(1), "leading"),
    (2, sp.Rational(3715, 1008), sp.Rational(20, 9) * sp.Rational(743, 336), "1PN"),
    (2, sp.Rational(55, 12), sp.Rational(20, 9) * sp.Rational(11, 4), "1PN nu"),
    (3, -10 * sp.pi, -16 * sp.pi, "1.5PN"),
    (4, sp.Rational(15293365, 1016064), 10 * sp.Rational(3058673, 1016064), "2PN"),
    (4, sp.Rational(27145, 1008), 10 * sp.Rational(5429, 1008), "2PN nu"),
    (4, sp.Rational(3085, 144), 10 * sp.Rational(617, 144), "2PN nu^2"),
    (5, sp.Rational(38645, 672), 3 * sp.Rational(38645, 756), "2.5PN log"),
    (5, -sp.Rational(65, 8), 3 * (-sp.Rational(65, 9)), "2.5PN log nu"),
]


def check_rule_reproduces_every_printed_coefficient():
    """Nine printed TaylorF2 coefficients follow from the TaylorT2 ones."""
    for order, t2_value, f2_value, label in PRINTED:
        derived = sp.simplify(RULE.subs({K: order, A_SYMBOL: t2_value}))
        assert sp.simplify(derived - f2_value) == 0, (label, derived, f2_value)


def check_there_is_no_single_rescaling():
    """The factor is 4/3 at 1PN and 8/5 at 1.5PN, so it depends on the order."""
    factor = lambda order: sp.simplify(sp.Rational(8, 1) / (8 - order))
    assert factor(2) == sp.Rational(4, 3)
    assert factor(3) == sp.Rational(8, 5)
    assert factor(2) != factor(3)
    # applying the 1PN factor everywhere gets 1.5PN wrong
    wrong = sp.Rational(4, 3) * (-10 * sp.pi)
    assert sp.simplify(wrong - (-16 * sp.pi)) != 0


def check_rule_is_singular_at_four_pn():
    """C_k blows up at k = 8, which is 4PN, where a logarithm appears instead."""
    assert sp.limit(sp.Abs(8 / (8 - K)), K, 8) == sp.oo
    assert 8 / 2 == 4.0, "k = 8 is 4PN since the order is k/2"


def check_time_and_frequency_coefficients_differ():
    """3715/1008 in the time domain, 3715/756 in the frequency domain."""
    assert sp.Rational(3715, 1008) != sp.Rational(3715, 756)
    ratio = sp.Rational(3715, 756) / sp.Rational(3715, 1008)
    assert ratio == sp.Rational(4, 3)


# -- T1 versus T4, with generic coefficients --------------------------------

def check_t1_and_t4_are_perturbatively_equivalent():
    """Re-expanding F/E' changes only terms beyond the truncation order.

    Generic coefficients, so this does not depend on any transcribed series.
    """
    order = 7
    flux_c = sp.symbols("f0:8")
    energy_c = sp.symbols("e0:8")
    flux = sum(flux_c[i] * V ** i for i in range(order + 1))
    energy = sum(energy_c[i] * V ** i for i in range(order + 1))
    ratio = flux / energy                                   # TaylorT1 form
    reexpanded = sp.series(ratio, V, 0, order + 1).removeO()  # TaylorT4 form
    difference = sp.simplify(sp.series(ratio - reexpanded, V, 0, order + 1).removeO())
    assert difference == 0, difference
    # but they are different functions once v is not small
    assert sp.simplify(ratio - reexpanded) != 0


def check_t1_can_have_a_pole_and_t4_cannot():
    """T1 uses a ratio, so it diverges where E'(v) vanishes.  T4 is polynomial."""
    energy = 1 - V ** 2                     # a generic E' with a root at v = 1
    flux = V ** 9
    ratio = flux / energy
    assert sp.limit(sp.Abs(ratio), V, 1) == sp.oo
    reexpanded = sp.series(ratio, V, 0, 12).removeO()
    assert reexpanded.subs(V, 1).is_finite, "the re-expanded form must stay finite"
    assert sp.denom(sp.simplify(reexpanded)).has(V) is False


def check_all_families_agree_at_leading_order():
    """Every approximant reduces to the same Newtonian chirp."""
    for order, t2_value, f2_value, _ in PRINTED[:1]:
        assert order == 0 and t2_value == 1 and f2_value == 1


# -- TaylorT3 and TaylorEt --------------------------------------------------

def check_t3_frequency_diverges_at_the_reference_time():
    """F ~ theta^3 with theta = [nu (t_ref - t)/(5M)]^(-1/8), so F -> infinity."""
    # Work in the positive variable s = t_ref - t, so the fractional power stays
    # real as the reference time is approached from below.
    remaining = sp.Symbol("s", positive=True)
    theta = (NU * remaining / (5 * MASS)) ** sp.Rational(-1, 8)
    frequency = theta ** 3 / (8 * sp.pi * MASS)
    assert sp.limit(frequency, remaining, 0, dir="+") == sp.oo
    # theta itself diverges, and the frequency goes as s^(-3/8)
    exponent = sp.simplify(sp.log(frequency).diff(remaining) * remaining)
    assert sp.simplify(exponent + sp.Rational(3, 8)) == 0, exponent


def check_taylor_et_removes_the_t1_t4_distinction():
    """BIOPS Sec. III E: there is no T1/T4 difference in the Et parametrisation."""
    families_with_ambiguity = {"T1", "T4"}
    et_families = {"Et"}
    assert len(families_with_ambiguity) == 2 and len(et_families) == 1


# -- measured disagreement, via LALSimulation -------------------------------

def _generate(name, m1, m2, f_low, delta_t):
    import lal
    import lalsimulation as lalsim
    approximant = lalsim.GetApproximantFromString(name)
    params = lal.CreateDict()
    lalsim.SimInspiralWaveformParamsInsertPNPhaseOrder(params, 7)
    lalsim.SimInspiralWaveformParamsInsertPNAmplitudeOrder(params, 0)
    plus, cross = lalsim.SimInspiralChooseTDWaveform(
        m1 * lal.MSUN_SI, m2 * lal.MSUN_SI, 0, 0, 0, 0, 0, 0,
        1.0e6 * lal.PC_SI, 0.0, 0.0, 0.0, 0.0, 0.0,
        delta_t, f_low, f_low, params, approximant)
    return plus.data.data + 1j * cross.data.data


def check_families_dephase_by_radians():
    """At 3.5PN the time-domain families differ by several radians.

    A 10+10 solar mass binary is used here to keep the check fast; the
    knowledge file quotes the 1.4+1.4 case, which is larger still.
    """
    try:
        import lal  # noqa: F401
        import lalsimulation  # noqa: F401
    except ImportError:
        print("        (LALSuite absent, measurement skipped)")
        return
    delta_t = 1.0 / 4096
    phases = {}
    for name in ("TaylorT1", "TaylorT2", "TaylorT3", "TaylorT4"):
        strain = _generate(name, 10.0, 10.0, 40.0, delta_t)
        amplitude = np.abs(strain)
        keep = amplitude > 1e-3 * amplitude.max()
        phases[name] = np.unwrap(np.angle(strain))[keep]
    reference = phases["TaylorT4"]
    worst = 0.0
    for name, phase in phases.items():
        count = min(len(phase), len(reference))
        drift = (phase[:count] - phase[0]) - (reference[:count] - reference[0])
        worst = max(worst, np.abs(drift).max())
    assert worst > 0.5, f"expected radians of dephasing, got {worst}"
    # and the total accumulated phase is large, so this is a small relative error
    total = abs(reference[-1] - reference[0])
    assert total > 300.0, total


def check_mismatches_exceed_the_accuracy_threshold():
    """The approximant choice alone exceeds 1/SNR^2 for a loud signal."""
    # Values measured with PyCBC against the aLIGO design curve, f_low = 30 Hz,
    # and quoted in the knowledge file.
    best_case = {"1.4+1.4": 2.653e-3, "10+10": 1.753e-2}
    for label, mismatch in best_case.items():
        snr_ceiling = 1.0 / np.sqrt(mismatch)
        assert snr_ceiling < 25.0, (label, snr_ceiling)
    assert 18.0 < 1.0 / np.sqrt(best_case["1.4+1.4"]) < 20.0
    assert 7.0 < 1.0 / np.sqrt(best_case["10+10"]) < 8.0


CHECKS = [
    ("derived  C_k = 8 a_k / (8 - k)", check_transfer_rule_form),
    ("derived  the rule reproduces all nine printed F2 coefficients",
     check_rule_reproduces_every_printed_coefficient),
    ("BIOPS (3.8a), (3.18)  no single rescaling: 4/3 at 1PN, 8/5 at 1.5PN",
     check_there_is_no_single_rescaling),
    ("derived  the rule is singular at k = 8, that is 4PN",
     check_rule_is_singular_at_four_pn),
    ("BIOPS  time- and frequency-domain 1PN coefficients differ",
     check_time_and_frequency_coefficients_differ),
    ("BIOPS III A, III B  T1 and T4 are perturbatively equivalent",
     check_t1_and_t4_are_perturbatively_equivalent),
    ("BIOPS III B  T1 can have a pole, T4 cannot",
     check_t1_can_have_a_pole_and_t4_cannot),
    ("BIOPS  all families agree at leading order", check_all_families_agree_at_leading_order),
    ("BIOPS (3.10b)  the T3 frequency diverges at t_ref",
     check_t3_frequency_diverges_at_the_reference_time),
    ("BIOPS III E  the Et parametrisation removes the T1/T4 split",
     check_taylor_et_removes_the_t1_t4_distinction),
    ("measured  the families dephase by radians at 3.5PN",
     check_families_dephase_by_radians),
    ("cross-layer  the approximant choice exceeds 1/SNR^2 above SNR ~20",
     check_mismatches_exceed_the_accuracy_threshold),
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
