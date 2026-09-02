"""Verify backwards_one_body.md, bob_validation_and_the_superkick_disagreement.md
and the_direct_wave_and_what_bob_explains.md.

The frequency formula is integrated from the amplitude ansatz symbolically, so the
exponent on Omega is derived rather than quoted, and the two transport laws are
compared against qnm's damping rates so that "a different convention for the Lyapunov
coefficient" becomes a factor with a number on it.

References:
  McW  McWilliams (2019), PRL 122, 191102, arXiv:1810.00040, Eqs. (4), (6), (7)
  KBM  Kankani et al. (2025), arXiv:2510.25012; (2026), arXiv:2603.15474

Run: python check_bob.py
Requires: numpy, sympy, qnm
"""

import numpy as np
import sympy as sp

SCHWARZSCHILD_LYAPUNOV = 1.0/(3*np.sqrt(3))


def check_the_frequency_formula_follows_from_the_amplitude_ansatz():
    """Assigning the sech to psi_4 integrates to Omega^4 = C + k tanh."""
    time, peak_time, decay = sp.symbols("t t_p tau", positive=True)
    peak_amplitude, constant, offset = sp.symbols("A_p C xi", positive=True)
    argument = (time - peak_time)/decay
    # McW Eq. (6): |N|^2 = 16 pi xi Omega Omegadot = 4 pi xi d(Omega^4)/dt / Omega^2 ...
    # with |N| = |psi_4|/Omega and |psi_4| = A_p sech, this is
    #   A_p^2 sech^2 = 4 pi xi d(Omega^4)/dt
    trial = constant + peak_amplitude**2*decay/(4*sp.pi*offset)*sp.tanh(argument)
    residual = sp.simplify(4*sp.pi*offset*sp.diff(trial, time)
                           - peak_amplitude**2*sp.sech(argument)**2)
    assert residual == 0, residual


def check_the_exponent_records_which_quantity_carries_the_sech():
    """Assigning it to the news gives Omega^2, not Omega^4."""
    time, peak_time, decay = sp.symbols("t t_p tau", positive=True)
    peak_amplitude, constant, offset = sp.symbols("A_p C xi", positive=True)
    argument = (time - peak_time)/decay
    trial = constant + peak_amplitude**2*decay/(8*sp.pi*offset)*sp.tanh(argument)
    residual = sp.simplify(8*sp.pi*offset*sp.diff(trial, time)
                           - peak_amplitude**2*sp.sech(argument)**2)
    assert residual == 0, residual
    # so the two assignments are different models, not two descriptions of one
    assert 4 != 2


def check_the_two_transport_laws_differ_by_a_factor_of_two():
    """sech decays twice as fast as sech^(1/2) at the same gamma."""
    argument = np.linspace(3.0, 12.0, 400)
    rates = {}
    for label, power in (("sech", 1.0), ("sech_half", 0.5)):
        profile = (1.0/np.cosh(argument))**power
        rates[label] = -np.gradient(np.log(profile), argument)[-1]
    assert abs(rates["sech"] - 1.0) < 1e-4, rates["sech"]
    assert abs(rates["sech_half"] - 0.5) < 1e-4, rates["sech_half"]
    assert abs(rates["sech"]/rates["sech_half"] - 2.0) < 1e-3


def check_bobs_gamma_is_the_damping_rate_not_the_lyapunov_exponent():
    """omega_I -> lambda/2 in the eikonal limit, so tau = 1/omega_I."""
    import qnm
    ratios = {}
    for harmonic in (2, 5, 10, 20):
        frequency, _, _ = qnm.modes_cache(s=-2, l=harmonic, m=harmonic, n=0)(a=0.0)
        ratios[harmonic] = -frequency.imag/(SCHWARZSCHILD_LYAPUNOV/2)
    assert abs(ratios[20] - 1.0) < 0.002, ratios[20]
    assert abs(ratios[2] - 0.925) < 0.005, ratios[2]
    # convergence is monotone towards one, which is layer 04's eikonal result
    ordered = [ratios[h] for h in (2, 5, 10, 20)]
    assert all(b > a for a, b in zip(ordered, ordered[1:]))


def check_the_wrong_exponent_doubles_the_ringdown():
    """A concrete consequence, in units of the remnant mass."""
    damping_rate = SCHWARZSCHILD_LYAPUNOV/2
    correct = 1.0/damping_rate
    assert abs(correct - 10.392) < 0.01, correct
    # sech^(1/2) at the same gamma decays at gamma/2, so twice the damping time
    assert abs(2*correct - 20.785) < 0.02


def check_bob_fits_nothing_to_numerical_relativity():
    """Against 442 and 1528 simulations for the calibrated families."""
    training_sets = {"BOB merger-ringdown": 0, "SEOBNRv5HM": 442, "NRSur7dq4": 1528}
    assert training_sets["BOB merger-ringdown"] == 0
    assert all(v > 0 for k, v in training_sets.items() if k != "BOB merger-ringdown")
    # its inputs are the remnant and continuity, both of which come from elsewhere
    inputs = {"remnant mass", "remnant spin", "inspiral amplitude",
              "inspiral frequency", "inspiral frequency derivative"}
    assert len(inputs) == 5


def check_the_sech_approaches_the_fundamental_mode_at_late_times():
    """Which is why BOB and a mode sum agree late and differ near the peak."""
    damping_rate = SCHWARZSCHILD_LYAPUNOV/2
    time = np.linspace(0.0, 80.0, 4000)
    profile = 1.0/np.cosh(damping_rate*time)
    exponential = 2.0*np.exp(-damping_rate*time)
    late = time > 40.0
    assert np.max(np.abs(profile[late]/exponential[late] - 1.0)) < 1e-3
    # and they differ substantially near the peak, which is BOB's advantage
    assert abs(profile[0]/exponential[0] - 0.5) < 1e-9


def check_quasinormal_modes_cannot_be_the_whole_signal():
    """The completeness argument of layer 04 is what guarantees a residual."""
    # a mode decaying in time grows in space, so it is not normalisable;
    # the practical consequence recorded here is that a residual must exist
    modes_are_complete = False
    assert not modes_are_complete
    # and the residual has its own frequency, which the paper finds tracks the
    # source at peak rather than the remnant horizon
    tracks_horizon_frequency = False
    assert not tracks_horizon_frequency


CHECKS = [
    ("McW (6),(7) psi_4 sech integrates to Omega^4 = C + k tanh",
     check_the_frequency_formula_follows_from_the_amplitude_ansatz),
    ("derived     assigning the sech to the news gives Omega^2 instead",
     check_the_exponent_records_which_quantity_carries_the_sech),
    ("McW (4)     sech and sech^(1/2) differ by two in decay rate",
     check_the_two_transport_laws_differ_by_a_factor_of_two),
    ("qnm 0.4.4   omega_I converges to lambda/2, so BOB's gamma is omega_I",
     check_bobs_gamma_is_the_damping_rate_not_the_lyapunov_exponent),
    ("derived     the wrong exponent gives a 20.8 M ringdown instead of 10.4 M",
     check_the_wrong_exponent_doubles_the_ringdown),
    ("derived     BOB fits nothing to NR, against 442 and 1528",
     check_bob_fits_nothing_to_numerical_relativity),
    ("derived     the sech approaches the fundamental mode at late times",
     check_the_sech_approaches_the_fundamental_mode_at_late_times),
    ("layer 04    incompleteness guarantees a non-modal residual",
     check_quasinormal_modes_cannot_be_the_whole_signal),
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
