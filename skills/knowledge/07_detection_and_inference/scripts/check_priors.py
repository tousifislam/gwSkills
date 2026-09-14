"""Verify pe_priors_lvk_and_ias.md.

The priors are read from code (bilby, bilby_pipe, cogwheel) and papers (GWTC-2.1,
GWTC-3, GWTC-4.0 methods, IAS O3a).  What this script checks is what those choices
imply: the chi_eff and chi_p distributions each spin prior induces, the mass-ratio
prior that uniform component masses imply, and how far the two distance priors differ.

References:
  GWTC4   Abac et al. (2025), arXiv:2508.18081
  IAS     Olsen et al. (2022), arXiv:2201.02252
  Roulet  Roulet et al. (2022), arXiv:2207.03508
  Callis  Callister (2021), arXiv:2104.09508

Run: python check_priors.py
Requires: numpy, scipy
"""

import numpy as np
from scipy import integrate

RNG = np.random.default_rng(20260914)
N = 2_000_000
AMAX = 0.99
H0 = 67.74
OMEGA_M = 0.3075
C_KM_S = 299792.458


def _isotropic_spins(q, n=N):
    """Uniform magnitudes on [0, AMAX], isotropic directions; q = m2/m1 <= 1."""
    a1 = RNG.uniform(0.0, AMAX, n)
    a2 = RNG.uniform(0.0, AMAX, n)
    cos1 = RNG.uniform(-1.0, 1.0, n)
    cos2 = RNG.uniform(-1.0, 1.0, n)
    chieff = (a1 * cos1 + q * a2 * cos2) / (1.0 + q)
    perp1 = a1 * np.sqrt(1.0 - cos1**2)
    perp2 = a2 * np.sqrt(1.0 - cos2**2)
    return chieff, _chi_p(q, perp1, perp2)


def _chi_p(q, perp1, perp2):
    return np.maximum(perp1, (4.0 * q + 3.0) / (4.0 + 3.0 * q) * q * perp2)


def _flat_chieff_disk_spins(q, n=N):
    """cogwheel IAS prior: chi_eff uniform on (-1, 1), aligned difference uniform in
    its allowed range (Roulet Eqs. B2, B3), in-plane uniform in the disk
    s_x^2 + s_y^2 < 1 - s_z^2."""
    chieff = RNG.uniform(-1.0, 1.0, n)
    low = np.maximum((1.0 + q) * chieff - q, -1.0)
    high = np.minimum((1.0 + q) * chieff + q, 1.0)
    s1z = RNG.uniform(low, high)
    s2z = ((1.0 + q) * chieff - s1z) / q
    keep = np.abs(s2z) <= 1.0
    s1z = s1z[keep]
    s2z = s2z[keep]
    perp1 = np.sqrt(1.0 - s1z**2) * np.sqrt(RNG.uniform(0.0, 1.0, s1z.size))
    perp2 = np.sqrt(1.0 - s2z**2) * np.sqrt(RNG.uniform(0.0, 1.0, s2z.size))
    return chieff[keep], _chi_p(q, perp1, perp2)


def check_isotropic_prior_piles_chi_eff_near_zero():
    """At q = 1 the isotropic prior puts 35.5 percent within 0.1 of zero; flat puts 10."""
    chieff, _ = _isotropic_spins(1.0)
    near_zero = np.mean(np.abs(chieff) < 0.1)
    assert abs(near_zero - 0.355) < 0.005, near_zero
    assert abs(near_zero / 0.1 - 3.55) < 0.06
    # density at zero is four times the flat density of 0.5
    density = np.mean(np.abs(chieff) < 0.01) / 0.02
    assert abs(density - 2.0) < 0.05, density


def check_isotropic_prior_suppresses_large_chi_eff():
    """|chi_eff| > 0.5 carries 3.5 percent of the isotropic prior and 50 percent of flat."""
    chieff, _ = _isotropic_spins(1.0)
    tail = np.mean(np.abs(chieff) > 0.5)
    assert abs(tail - 0.0347) < 0.002, tail
    assert 0.5 / tail > 14.0


def check_chi_eff_concentration_is_nearly_independent_of_q():
    chieff_half, _ = _isotropic_spins(0.5)
    near_zero = np.mean(np.abs(chieff_half) < 0.1)
    assert abs(near_zero - 0.354) < 0.005, near_zero


def check_both_priors_put_chi_p_away_from_zero():
    """chi_p is not flat under either prior, so a chi_p posterior peaking at a
    moderate value can be the prior."""
    _, chip_iso = _isotropic_spins(1.0)
    _, chip_ias = _flat_chieff_disk_spins(1.0)
    assert abs(np.median(chip_iso) - 0.544) < 0.005, np.median(chip_iso)
    assert abs(np.median(chip_ias) - 0.617) < 0.005, np.median(chip_ias)
    assert np.mean(chip_iso < 0.1) < 0.03
    assert np.mean(chip_ias < 0.1) < 0.015
    _, chip_iso_half = _isotropic_spins(0.5)
    assert abs(np.median(chip_iso_half) - 0.381) < 0.005, np.median(chip_iso_half)


def _q_density(q):
    """bilby UniformInComponentsMassRatio: p(q) propto (1+q)^(2/5) q^(-6/5)."""
    return (1.0 + q)**0.4 / q**1.2


def check_uniform_component_masses_favour_unequal_q():
    norm = integrate.quad(_q_density, 0.125, 1.0)[0]
    above = integrate.quad(_q_density, 0.8, 1.0)[0] / norm
    below = integrate.quad(_q_density, 0.125, 0.25)[0] / norm
    assert abs(above - 0.1004) < 1e-3, above
    assert abs(below - 0.3570) < 1e-3, below
    assert abs(_q_density(0.125) / _q_density(1.0) - 9.633) < 0.01


def check_mass_ratio_density_by_sampling_component_masses():
    """Draw m1, m2 uniform, keep a narrow chirp-mass slice, compare with the formula."""
    # p(Mc, q) separates into Mc times a function of q, so any chirp-mass slice has the
    # same q density provided the mass box does not clip it: for Mc in [25, 35] and
    # q > 0.3, m1 < 76 and m2 > 16, inside [5, 200].
    m1 = RNG.uniform(5.0, 200.0, 4 * N)
    m2 = RNG.uniform(5.0, 200.0, 4 * N)
    heavy = np.maximum(m1, m2)
    light = np.minimum(m1, m2)
    mchirp = (heavy * light)**0.6 / (heavy + light)**0.2
    q = light / heavy
    band = (mchirp > 25.0) & (mchirp < 35.0) & (q > 0.3)
    hist, edges = np.histogram(q[band], bins=14, range=(0.3, 1.0), density=True)
    centres = 0.5 * (edges[1:] + edges[:-1])
    model = _q_density(centres)
    model /= integrate.quad(_q_density, 0.3, 1.0)[0]
    assert np.max(np.abs(hist / model - 1.0)) < 0.05, hist / model


def _comoving_distance(z):
    integrand = lambda x: 1.0 / np.sqrt(OMEGA_M * (1.0 + x)**3 + 1.0 - OMEGA_M)
    return C_KM_S / H0 * integrate.quad(integrand, 0.0, z)[0]


def _distance_prior_ratio(z):
    """Density of UniformSourceFrame over density uniform in dL^2, both in z,
    normalised to agree at z -> 0."""
    def pair(zz):
        dc = _comoving_distance(zz)
        ez = np.sqrt(OMEGA_M * (1.0 + zz)**3 + 1.0 - OMEGA_M)
        dvc = dc**2 * C_KM_S / H0 / ez
        source_frame = dvc / (1.0 + zz)
        dl = (1.0 + zz) * dc
        ddl = dc + (1.0 + zz) * C_KM_S / H0 / ez
        euclidean = dl**2 * ddl
        return source_frame / euclidean, dl
    small, _ = pair(1e-4)
    ratio, dl = pair(z)
    return ratio / small, dl


def check_source_frame_distance_prior_falls_below_euclidean():
    """LVK's comoving-volume and source-frame-time prior against dL^2 (used for
    initial sampling in GWTC-2.1 and GWTC-3 and by cogwheel's luminosity-volume prior)."""
    for z, expected in ((0.198, 0.413), (0.511, 0.138), (0.779, 0.064)):
        ratio, _ = _distance_prior_ratio(z)
        assert abs(ratio - expected) < 0.01, (z, ratio)
    ratio, dl = _distance_prior_ratio(0.198)
    assert abs(dl - 1000.0) < 10.0, dl


CHECKS = [
    ("isotropic spins: 35.5% of chi_eff within 0.1 of zero at q = 1",
     check_isotropic_prior_piles_chi_eff_near_zero),
    ("isotropic spins: |chi_eff| > 0.5 is 3.5%, against 50% flat",
     check_isotropic_prior_suppresses_large_chi_eff),
    ("the concentration barely depends on q",
     check_chi_eff_concentration_is_nearly_independent_of_q),
    ("chi_p prior medians 0.544 (isotropic) and 0.617 (IAS) at q = 1",
     check_both_priors_put_chi_p_away_from_zero),
    ("uniform component masses: P(q > 0.8) = 0.100, P(q < 0.25) = 0.357",
     check_uniform_component_masses_favour_unequal_q),
    ("the q density matches sampled component masses",
     check_mass_ratio_density_by_sampling_component_masses),
    ("source-frame distance prior is 0.41, 0.14, 0.06 of dL^2 at 1, 3, 5 Gpc",
     check_source_frame_distance_prior_falls_below_euclidean),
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
