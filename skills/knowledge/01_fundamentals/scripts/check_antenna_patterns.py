"""Verify antenna_patterns_and_network_geometry.md.

All checks need LALSuite, since the subject is what LAL's detector structures
actually contain and how its response functions actually behave.

Equation numbers refer to:
  ABCF  Anderson, Brady, Creighton & Flanagan, Phys. Rev. D 63, 042003 (2001),
        arXiv:gr-qc/0008066, Appendix B.  This is the algorithm LALSuite cites
        and implements.

Run: python check_detector_response.py
Requires: numpy, lal
"""

import numpy as np

try:
    import lal
except ImportError:
    raise SystemExit("LALSuite not installed; skipping detector response checks.")


# LAL stores response tensors in float32, so this is the agreement floor
FLOAT32_FLOOR = 1e-6

SITES = {
    "H1": lal.LALDetectorIndexLHODIFF,
    "L1": lal.LALDetectorIndexLLODIFF,
    "V1": lal.LALDetectorIndexVIRGODIFF,
    "K1": lal.LALDetectorIndexKAGRADIFF,
    "E1": 16,
    "E2": 17,
    "E3": 18,
}


def arm_unit_vector(latitude, longitude, azimuth, altitude):
    """Arm direction in the Earth-fixed frame, from geodetic angles.

    Azimuth is measured from local North towards East.  SKILL.md section 2.
    """
    east = np.array([-np.sin(longitude), np.cos(longitude), 0.0])
    north = np.array([-np.sin(latitude) * np.cos(longitude),
                      -np.sin(latitude) * np.sin(longitude),
                      np.cos(latitude)])
    up = np.array([np.cos(latitude) * np.cos(longitude),
                   np.cos(latitude) * np.sin(longitude),
                   np.sin(latitude)])
    return (np.cos(altitude) * np.cos(azimuth) * north
            + np.cos(altitude) * np.sin(azimuth) * east
            + np.sin(altitude) * up)


def arms_of(detector):
    frame = detector.frDetector
    x_arm = arm_unit_vector(frame.vertexLatitudeRadians, frame.vertexLongitudeRadians,
                            frame.xArmAzimuthRadians, frame.xArmAltitudeRadians)
    y_arm = arm_unit_vector(frame.vertexLatitudeRadians, frame.vertexLongitudeRadians,
                            frame.yArmAzimuthRadians, frame.yArmAltitudeRadians)
    return x_arm, y_arm


def source_unit_vector(ra, dec, gmst):
    """Source direction in the Earth-fixed frame.  SKILL.md section 3."""
    gha = gmst - ra
    return np.array([np.cos(dec) * np.cos(gha), -np.cos(dec) * np.sin(gha), np.sin(dec)])


def check_tensor_reconstruction():
    """Section 2: D = (1/2)(x x - y y) reproduces detector.response."""
    for name, index in SITES.items():
        detector = lal.CachedDetectors[index]
        x_arm, y_arm = arms_of(detector)
        built = 0.5 * (np.outer(x_arm, x_arm) - np.outer(y_arm, y_arm))
        stored = np.array(detector.response)
        assert np.max(np.abs(built - stored)) < FLOAT32_FLOOR, name


def check_response_is_float32():
    """Section 2: detector.response is stored in single precision."""
    stored = np.array(lal.CachedDetectors[lal.LALDetectorIndexLHODIFF].response)
    assert stored.dtype == np.float32
    as_double = stored.astype(np.float64)
    assert np.max(np.abs(as_double - as_double.astype(np.float32).astype(np.float64))) == 0.0


def check_tensor_algebraic_properties():
    """D is symmetric and traceless for every site."""
    for name, index in SITES.items():
        stored = np.array(lal.CachedDetectors[index].response).astype(np.float64)
        assert np.max(np.abs(stored - stored.T)) < 1e-12, name
        assert abs(np.trace(stored)) < FLOAT32_FLOOR, name


def check_arm_opening_angles():
    """Section 2 and 5: 90 degrees for L-shaped sites, 60 for ET, KAGRA is 90.0005."""
    def opening(name):
        x_arm, y_arm = arms_of(lal.CachedDetectors[SITES[name]])
        return np.degrees(np.arccos(np.clip(np.dot(x_arm, y_arm), -1.0, 1.0)))

    for name in ["H1", "L1", "V1"]:
        assert abs(opening(name) - 90.0) < 1e-3, name
    # KAGRA is measurably not 90 degrees
    assert 1e-4 < abs(opening("K1") - 90.0) < 1e-2
    for name in ["E1", "E2", "E3"]:
        assert abs(opening(name) - 60.0) < 1e-3, name


def check_gha_frame_convention():
    """Section 3: the Earth-fixed source vector uses gha = gmst - ra, with -sin(gha)."""
    gps = lal.LIGOTimeGPS(1000000000)
    gmst = lal.GreenwichMeanSiderealTime(gps)
    detector = lal.CachedDetectors[lal.LALDetectorIndexLHODIFF]
    location = np.array(detector.location)
    rng = np.random.default_rng(4)
    for _ in range(50):
        ra = rng.uniform(0.0, 2.0 * np.pi)
        dec = np.arcsin(rng.uniform(-1.0, 1.0))
        s_hat = source_unit_vector(ra, dec, gmst)
        expected = -np.dot(location, s_hat) / lal.C_SI
        assert abs(lal.TimeDelayFromEarthCenter(detector.location, ra, dec, gps) - expected) < 1e-14

    # the opposite sign on the second component is a different, wrong answer
    ra, dec = 1.3, 0.4
    gha = gmst - ra
    mirrored = np.array([np.cos(dec) * np.cos(gha), +np.cos(dec) * np.sin(gha), np.sin(dec)])
    wrong = -np.dot(location, mirrored) / lal.C_SI
    assert abs(lal.TimeDelayFromEarthCenter(detector.location, ra, dec, gps) - wrong) > 1e-4


def _sky_and_psi_averaged_response(detector, n_theta=150, n_phi=300):
    """<F+^2> averaged over sky and psi.

    Averaging over psi turns F+^2 into (F+^2 + Fx^2)/2, because the cross term
    integrates away under the 2 psi rotation.
    """
    edges = np.linspace(-1.0, 1.0, n_theta + 1)
    sin_dec = 0.5 * (edges[:-1] + edges[1:])
    ra_grid = np.linspace(0.0, 2.0 * np.pi, n_phi, endpoint=False)
    total = 0.0
    for x in sin_dec:
        dec = np.arcsin(x)
        for ra in ra_grid:
            f_plus, f_cross = lal.ComputeDetAMResponse(detector.response, ra, dec, 0.0, 0.0)
            total += f_plus ** 2 + f_cross ** 2
    return 0.5 * total / (n_theta * n_phi)


def check_sky_average_depends_on_opening_angle():
    """Section 5: <F+^2> = sin^2(zeta) / 5, so ET is 3/20 and not 1/5."""
    for name in ["H1", "V1", "K1"]:
        value = _sky_and_psi_averaged_response(lal.CachedDetectors[SITES[name]])
        assert abs(value - 1.0 / 5.0) < 1e-4, f"{name}: {value}"

    et_value = _sky_and_psi_averaged_response(lal.CachedDetectors[SITES["E1"]])
    predicted = np.sin(np.radians(60.0)) ** 2 / 5.0
    assert abs(et_value - predicted) < 1e-4
    assert abs(et_value - 3.0 / 20.0) < 1e-4
    # and it is definitely not 1/5
    assert abs(et_value - 1.0 / 5.0) > 0.04


def check_psi_independence_of_power():
    """Section 4: F+^2 + Fx^2 does not depend on psi."""
    detector = lal.CachedDetectors[lal.LALDetectorIndexLHODIFF]
    rng = np.random.default_rng(8)
    for _ in range(20):
        ra = rng.uniform(0.0, 2.0 * np.pi)
        dec = np.arcsin(rng.uniform(-1.0, 1.0))
        reference = None
        for psi in np.linspace(0.0, np.pi, 9):
            f_plus, f_cross = lal.ComputeDetAMResponse(detector.response, ra, dec, psi, 0.0)
            power = f_plus ** 2 + f_cross ** 2
            if reference is None:
                reference = power
            assert abs(power - reference) < 1e-12


def check_nulls_exist():
    """Section 6: F+^2 + Fx^2 reaches zero somewhere on the sky."""
    detector = lal.CachedDetectors[lal.LALDetectorIndexLHODIFF]
    rng = np.random.default_rng(12)
    smallest = np.inf
    for _ in range(50000):
        ra = rng.uniform(0.0, 2.0 * np.pi)
        dec = np.arcsin(rng.uniform(-1.0, 1.0))
        f_plus, f_cross = lal.ComputeDetAMResponse(detector.response, ra, dec, 0.0, 0.0)
        smallest = min(smallest, f_plus ** 2 + f_cross ** 2)
    assert smallest < 1e-4


def check_network_delay_bound():
    """Section 7: max inter-detector delay equals the baseline light time."""
    gps = lal.LIGOTimeGPS(1000000000)
    pairs = [("H1", "L1"), ("H1", "V1"), ("L1", "V1")]
    rng = np.random.default_rng(21)
    for first, second in pairs:
        a = lal.CachedDetectors[SITES[first]]
        b = lal.CachedDetectors[SITES[second]]
        baseline = np.linalg.norm(np.array(a.location) - np.array(b.location))
        light_time = baseline / lal.C_SI
        worst = 0.0
        for _ in range(3000):
            ra = rng.uniform(0.0, 2.0 * np.pi)
            dec = np.arcsin(rng.uniform(-1.0, 1.0))
            delay = (lal.TimeDelayFromEarthCenter(a.location, ra, dec, gps)
                     - lal.TimeDelayFromEarthCenter(b.location, ra, dec, gps))
            worst = max(worst, abs(delay))
        # never exceeds the light time, and random sampling gets close to it
        assert worst <= light_time * (1 + 1e-9), f"{first}-{second}"
        assert worst > 0.99 * light_time, f"{first}-{second}"


# -- WGS-84 ellipsoid, ABCF Eqs. (B11)-(B13) --------------------------------

WGS84_A = 6378137.0
WGS84_B = 6356752.314


def local_radius(latitude, squared):
    """R(phi) of ABCF Eq. (B13).

    `squared=True` is the correct normal radius of curvature.  `squared=False`
    is the expression as printed in the paper, with cos(phi) and sin(phi) in
    place of cos^2(phi) and sin^2(phi).
    """
    if squared:
        denominator = WGS84_A ** 2 * np.cos(latitude) ** 2 + WGS84_B ** 2 * np.sin(latitude) ** 2
    else:
        denominator = WGS84_A ** 2 * np.cos(latitude) + WGS84_B ** 2 * np.sin(latitude)
    return WGS84_A ** 2 / np.sqrt(denominator)


def geodetic_position(latitude, longitude, elevation, squared):
    """ABCF Eqs. (B11)-(B13)."""
    radius = local_radius(latitude, squared)
    return np.array([(radius + elevation) * np.cos(latitude) * np.cos(longitude),
                     (radius + elevation) * np.cos(latitude) * np.sin(longitude),
                     ((WGS84_B ** 2 / WGS84_A ** 2) * radius + elevation) * np.sin(latitude)])


def check_wgs84_radius_as_printed_is_wrong():
    """ABCF Eq. (B13) is printed with cos(phi), not cos^2(phi).

    The squared form reproduces LAL's stored detector locations to millimetres.
    The printed form is wrong by hundreds of kilometres.  The two coincide at
    the equator and at the poles, which is presumably how the typo survived.
    """
    for name in ["H1", "L1", "V1", "K1"]:
        detector = lal.CachedDetectors[SITES[name]]
        frame = detector.frDetector
        arguments = (frame.vertexLatitudeRadians, frame.vertexLongitudeRadians,
                     frame.vertexElevation)
        stored = np.array(detector.location)
        correct = geodetic_position(*arguments, squared=True)
        printed = geodetic_position(*arguments, squared=False)
        assert np.linalg.norm(correct - stored) < 0.01, f"{name}: {correct - stored}"
        assert np.linalg.norm(printed - stored) > 1.0e5, name

    # The two agree exactly at the equator and at the pole.
    for latitude in (0.0, np.pi / 2):
        assert abs(local_radius(latitude, True) - local_radius(latitude, False)) < 1e-6


# -- wave frame and pattern functions, ABCF Eqs. (B2)-(B10) -----------------

def wave_frame_axes(theta, phi, psi):
    """X and Y of ABCF Eqs. (B4), (B5)."""
    x_axis = np.array([np.sin(phi) * np.cos(psi) - np.sin(psi) * np.cos(phi) * np.cos(theta),
                       -(np.cos(phi) * np.cos(psi) + np.sin(psi) * np.sin(phi) * np.cos(theta)),
                       np.sin(psi) * np.sin(theta)])
    y_axis = np.array([-np.sin(phi) * np.sin(psi) - np.cos(psi) * np.cos(phi) * np.cos(theta),
                       np.cos(phi) * np.sin(psi) - np.cos(psi) * np.sin(phi) * np.cos(theta),
                       np.sin(theta) * np.cos(psi)])
    return x_axis, y_axis


def polarization_tensors(theta, phi, psi):
    """e+ and ex of ABCF Eqs. (B2), (B3)."""
    x_axis, y_axis = wave_frame_axes(theta, phi, psi)
    plus = np.outer(x_axis, x_axis) - np.outer(y_axis, y_axis)
    cross = np.outer(x_axis, y_axis) + np.outer(y_axis, x_axis)
    return plus, cross


def check_wave_frame_is_orthonormal_and_z_points_at_the_detector():
    """ABCF Eqs. (B4), (B5): X, Y orthonormal and Z = X ^ Y = -s.

    The paper states that Z points from the source towards the detector, so it
    is the propagation direction and the negative of the sky direction s.
    """
    rng = np.random.default_rng(7)
    for _ in range(500):
        theta = np.arccos(rng.uniform(-1.0, 1.0))
        phi = rng.uniform(0.0, 2.0 * np.pi)
        psi = rng.uniform(0.0, 2.0 * np.pi)
        x_axis, y_axis = wave_frame_axes(theta, phi, psi)
        assert abs(np.dot(x_axis, x_axis) - 1.0) < 1e-13
        assert abs(np.dot(y_axis, y_axis) - 1.0) < 1e-13
        assert abs(np.dot(x_axis, y_axis)) < 1e-13
        sky = np.array([np.sin(theta) * np.cos(phi),
                        np.sin(theta) * np.sin(phi),
                        np.cos(theta)])
        assert np.max(np.abs(np.cross(x_axis, y_axis) + sky)) < 1e-13


def check_abcf_closed_form_pattern_functions():
    """ABCF Eqs. (B9), (B10) follow from Eqs. (B2)-(B6) for arms along x and y."""
    tensor = 0.5 * (np.outer([1.0, 0.0, 0.0], [1.0, 0.0, 0.0])
                    - np.outer([0.0, 1.0, 0.0], [0.0, 1.0, 0.0]))
    rng = np.random.default_rng(11)
    for _ in range(500):
        theta = np.arccos(rng.uniform(-1.0, 1.0))
        phi = rng.uniform(0.0, 2.0 * np.pi)
        psi = rng.uniform(0.0, 2.0 * np.pi)
        plus, cross = polarization_tensors(theta, phi, psi)
        f_plus = np.einsum("ij,ij->", tensor, plus)
        f_cross = np.einsum("ij,ij->", tensor, cross)
        closed_plus = (-0.5 * (1 + np.cos(theta) ** 2) * np.cos(2 * phi) * np.cos(2 * psi)
                       - np.cos(theta) * np.sin(2 * phi) * np.sin(2 * psi))
        closed_cross = (0.5 * (1 + np.cos(theta) ** 2) * np.cos(2 * phi) * np.sin(2 * psi)
                        - np.cos(theta) * np.sin(2 * phi) * np.cos(2 * psi))
        assert abs(f_plus - closed_plus) < 1e-13
        assert abs(f_cross - closed_cross) < 1e-13


def check_lal_uses_the_abcf_polarization_angle():
    """psi_LAL = +psi_ABCF, with no sign flip.

    LAL cites ABCF for its response algorithm; this confirms it follows ABCF's
    polarization convention exactly.  Treatments using the opposite sign exist in the
    literature, and the sign-flipped reconstruction is checked to fail here.
    """
    detector = lal.CachedDetectors[lal.LALDetectorIndexLHODIFF]
    response = np.array(detector.response, dtype=np.float64)
    rng = np.random.default_rng(13)
    worst_same = 0.0
    worst_flipped = 0.0
    for _ in range(500):
        ra = rng.uniform(0.0, 2.0 * np.pi)
        dec = np.arcsin(rng.uniform(-1.0, 1.0))
        psi = rng.uniform(0.0, 2.0 * np.pi)
        gmst = rng.uniform(0.0, 2.0 * np.pi)
        f_plus, f_cross = lal.ComputeDetAMResponse(detector.response, ra, dec, psi, gmst)
        theta = np.pi / 2 - dec
        phi = ra - gmst
        for sign in (+1.0, -1.0):
            plus, cross = polarization_tensors(theta, phi, sign * psi)
            built_plus = np.einsum("ij,ij->", response, plus)
            built_cross = np.einsum("ij,ij->", response, cross)
            error = max(abs(built_plus - f_plus), abs(built_cross - f_cross))
            if sign > 0:
                worst_same = max(worst_same, error)
            else:
                worst_flipped = max(worst_flipped, error)
    assert worst_same < FLOAT32_FLOOR, worst_same
    assert worst_flipped > 0.1, worst_flipped


def check_lal_azimuth_is_measured_from_north():
    """LAL's arm azimuth is from North towards East; ABCF Eq. (B17) is from East.

    ABCF writes n^x with cos(psi_x) on the East basis vector, so its azimuth is
    measured North of East.  LAL's frDetector azimuths are compass azimuths.
    The two differ by pi/2, and using ABCF's convention on LAL's stored angles
    gives a badly wrong tensor.
    """
    for name in ["H1", "L1", "V1"]:
        detector = lal.CachedDetectors[SITES[name]]
        frame = detector.frDetector
        stored = np.array(detector.response, dtype=np.float64)
        from_north = arms_of(detector)
        built_north = 0.5 * (np.outer(from_north[0], from_north[0])
                             - np.outer(from_north[1], from_north[1]))
        assert np.max(np.abs(built_north - stored)) < FLOAT32_FLOOR, name

        def from_east(azimuth, altitude):
            east = np.array([-np.sin(frame.vertexLongitudeRadians),
                             np.cos(frame.vertexLongitudeRadians), 0.0])
            north = np.array([-np.sin(frame.vertexLatitudeRadians) * np.cos(frame.vertexLongitudeRadians),
                              -np.sin(frame.vertexLatitudeRadians) * np.sin(frame.vertexLongitudeRadians),
                              np.cos(frame.vertexLatitudeRadians)])
            up = np.array([np.cos(frame.vertexLatitudeRadians) * np.cos(frame.vertexLongitudeRadians),
                           np.cos(frame.vertexLatitudeRadians) * np.sin(frame.vertexLongitudeRadians),
                           np.sin(frame.vertexLatitudeRadians)])
            return (np.cos(altitude) * np.cos(azimuth) * east
                    + np.cos(altitude) * np.sin(azimuth) * north
                    + np.sin(altitude) * up)

        x_arm = from_east(frame.xArmAzimuthRadians, frame.xArmAltitudeRadians)
        y_arm = from_east(frame.yArmAzimuthRadians, frame.yArmAltitudeRadians)
        built_east = 0.5 * (np.outer(x_arm, x_arm) - np.outer(y_arm, y_arm))
        assert np.max(np.abs(built_east - stored)) > 0.1, name


CHECKS = [
    ("section 2  D rebuilt from geodetic geometry, 7 sites", check_tensor_reconstruction),
    ("section 2  detector.response is float32", check_response_is_float32),
    ("section 2  D symmetric and traceless", check_tensor_algebraic_properties),
    ("section 2  arm opening angles: 90, 90.0005 (K1), 60 (ET)", check_arm_opening_angles),
    ("section 3  gha = gmst - ra with -sin on component 2", check_gha_frame_convention),
    ("section 5  <F+^2> = sin^2(zeta)/5, ET is 3/20 not 1/5", check_sky_average_depends_on_opening_angle),
    ("section 4  F+^2 + Fx^2 is psi-independent", check_psi_independence_of_power),
    ("section 6  antenna pattern nulls exist", check_nulls_exist),
    ("section 7  max delay equals baseline light time", check_network_delay_bound),
    ("section 2  ABCF Eq. (B13) as printed is wrong by >100 km",
     check_wgs84_radius_as_printed_is_wrong),
    ("section 4  ABCF wave frame orthonormal, Z points at the detector",
     check_wave_frame_is_orthonormal_and_z_points_at_the_detector),
    ("section 4  ABCF Eqs. (B9), (B10) follow from (B2)-(B6)",
     check_abcf_closed_form_pattern_functions),
    ("section 4  psi_LAL = +psi_ABCF, no sign flip",
     check_lal_uses_the_abcf_polarization_angle),
    ("section 2  LAL azimuth is from North, ABCF (B17) is from East",
     check_lal_azimuth_is_measured_from_north),
]


def main():
    print(f"LALSuite: lal {lal.__version__}\n")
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
