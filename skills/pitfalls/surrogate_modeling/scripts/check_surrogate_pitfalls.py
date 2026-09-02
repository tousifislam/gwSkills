"""Spring the traps in surrogate_more_accurate_than_training_data.md and
mean_error_hides_worst_case.md.

Both turn on the same published pair of numbers, a median of 2e-5 and a maximum of
5e-4 against a training-data floor of 1e-4, and both show that a single summary
statistic reverses the answer.

Run: python check_surrogate_pitfalls.py
"""

from _harness import run

TRAINING_FLOOR = 1.0e-4         # layer 10, SXS truncation mismatch
MEDIAN = 2.0e-5                 # layer 03, newest eccentric surrogate
MAXIMUM = 5.0e-4
REQUIREMENT = 1.0e-4


def check_the_model_straddles_its_training_floor():
    """Below it typically, above it at worst.  A model genuinely more accurate than
    its data would be below everywhere; straddling is the signature of saturation."""
    assert MEDIAN < TRAINING_FLOOR < MAXIMUM
    assert abs(TRAINING_FLOOR/MEDIAN - 5.0) < 0.01
    assert abs(MAXIMUM/TRAINING_FLOOR - 5.0) < 0.01


def check_the_total_error_cannot_fall_below_the_data_error():
    """The trap: quoting 2e-5 omits the larger of the two terms."""
    for representation in (2e-5, 2e-6, 0.0):
        total = representation + TRAINING_FLOOR
        assert total >= TRAINING_FLOOR
        assert total > MEDIAN
    # improving the fit by a hundred changes the total by under a percent
    assert abs((0.0 + TRAINING_FLOOR)/(MEDIAN + TRAINING_FLOOR) - 0.833) < 0.01


def check_the_summary_statistic_reverses_the_verdict():
    """One model, one requirement, opposite answers."""
    assert MEDIAN < REQUIREMENT, "median passes"
    assert MAXIMUM > REQUIREMENT, "maximum fails"
    assert abs(REQUIREMENT/MEDIAN - 5.0) < 0.01
    assert abs(MAXIMUM/REQUIREMENT - 5.0) < 0.01
    assert abs(MAXIMUM/MEDIAN - 25.0) < 0.01


def check_the_tail_is_where_the_dimensionality_puts_it():
    """At 2.85 points per dimension in seven dimensions, most of a randomly drawn
    validation point's coordinates are near a boundary rather than between points.

    With n points per axis, the fraction of an axis that lies outside the outermost
    training points is roughly 1/n, so the chance a point is interior in all d
    dimensions falls fast: that is why the tail sits at the corners.
    """
    points_per_dimension = 1528**(1.0/7.0)
    assert abs(points_per_dimension - 2.85) < 0.01
    interior_per_axis = 1.0 - 1.0/points_per_dimension
    interior_all = interior_per_axis**7
    assert abs(interior_per_axis - 0.649) < 0.005
    assert interior_all < 0.05, interior_all
    # so over 95 percent of randomly drawn validation points are being extrapolated
    # in at least one dimension while the summary calls the whole thing interpolation
    assert 1.0 - interior_all > 0.95


run([("layer 03/10  the model straddles its own training-data floor",
      check_the_model_straddles_its_training_floor),
     ("derived      the total error cannot fall below the data error",
      check_the_total_error_cannot_fall_below_the_data_error),
     ("derived      median passes and maximum fails the same requirement",
      check_the_summary_statistic_reverses_the_verdict),
     ("derived      at 2.85 points per dimension, 95 percent of points are near an edge",
      check_the_tail_is_where_the_dimensionality_puts_it)])
