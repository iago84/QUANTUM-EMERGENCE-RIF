import numpy as np
import pytest

from experiments.srf009.relativity_benchmarks import (
    lorentz_boost,
    lorentz_residual,
    metric_interval,
    minkowski_metric,
    proper_time_from_ct,
    transform_four_vector,
    weak_field_metric,
    weak_field_static_clock_rate,
)


def test_minkowski_signature_and_null_interval():
    eta = minkowski_metric()
    assert np.array_equal(np.diag(eta), [-1.0, 1.0, 1.0, 1.0])
    assert metric_interval(np.array([2.0, 2.0, 0.0, 0.0])) == pytest.approx(0.0)


@pytest.mark.parametrize("beta", [np.array([0.3, 0.0, 0.0]), np.array([0.1, -0.2, 0.3]), np.array([0.0, 0.0, -0.8])])
def test_arbitrary_direction_boost_preserves_minkowski_metric(beta):
    boost = lorentz_boost(beta)
    assert lorentz_residual(boost) < 1e-12
    assert np.linalg.det(boost) == pytest.approx(1.0)


def test_interval_invariant_under_boost():
    dx = np.array([5.0, 1.0, 2.0, -0.5])
    boost = lorentz_boost(np.array([0.2, -0.1, 0.3]))
    assert metric_interval(transform_four_vector(dx, boost)) == pytest.approx(metric_interval(dx))


def test_proper_time_for_rest_and_moving_timelike_displacements():
    c = 299_792_458.0
    assert proper_time_from_ct(np.array([2.0 * c, 0.0, 0.0, 0.0])) == pytest.approx(2.0)
    assert proper_time_from_ct(np.array([2.0 * c, 0.6 * c, 0.0, 0.0])) == pytest.approx((4.0 - 0.6**2)**0.5)


@pytest.mark.parametrize("dx", [np.array([1.0, 2.0, 0.0, 0.0]), np.zeros(4)])
def test_proper_time_rejects_spacelike_or_null(dx):
    with pytest.raises(ValueError):
        proper_time_from_ct(dx)


def test_boost_rejects_superluminal_speed():
    with pytest.raises(ValueError):
        lorentz_boost(np.array([1.0, 0.0, 0.0]))


def test_weak_field_metric_has_lorentzian_signature_and_newtonian_limit():
    phi = -1e-10 * (299_792_458.0**2)
    metric = weak_field_metric(phi)
    assert metric[0, 0] < 0 < metric[1, 1]
    assert metric[0, 0] == pytest.approx(-(1.0 + 2.0 * phi / 299_792_458.0**2))
    assert weak_field_static_clock_rate(phi) == pytest.approx(1.0 + phi / 299_792_458.0**2)


def test_weak_field_model_rejects_out_of_regime_values():
    with pytest.raises(ValueError):
        weak_field_metric(-1e-2 * 299_792_458.0**2)
