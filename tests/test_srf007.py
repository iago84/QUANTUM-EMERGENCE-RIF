import numpy as np
import pytest

from experiments.srf007.bell_benchmarks import (
    chsh_parameter,
    correlation_from_distribution,
    marginal_probabilities,
    no_signalling_residual,
    singlet_joint_distribution,
)


def test_singlet_distribution_is_normalized_and_nonnegative():
    z = np.array([0.0, 0.0, 1.0])
    x = np.array([1.0, 0.0, 0.0])
    distribution = singlet_joint_distribution(z, x)
    assert np.all(distribution >= 0.0)
    assert np.isclose(distribution.sum(), 1.0)
    assert np.allclose(distribution, np.full((2, 2), 0.25))


def test_singlet_perfect_anti_correlation_for_equal_axes():
    z = np.array([0.0, 0.0, 1.0])
    distribution = singlet_joint_distribution(z, z)
    assert np.isclose(correlation_from_distribution(distribution), -1.0)
    assert np.isclose(distribution[0, 1], 0.5)
    assert np.isclose(distribution[1, 0], 0.5)


def test_singlet_marginals_are_uniform():
    a = np.array([0.0, 0.0, 1.0])
    b = np.array([1.0, 0.0, 0.0])
    marginal_a, marginal_b = marginal_probabilities(singlet_joint_distribution(a, b))
    assert np.allclose(marginal_a, [0.5, 0.5])
    assert np.allclose(marginal_b, [0.5, 0.5])


def test_chsh_reaches_tsirelson_bound_for_optimal_settings():
    a0 = np.array([0.0, 0.0, 1.0])
    a1 = np.array([1.0, 0.0, 0.0])
    b0 = np.array([1.0, 0.0, 1.0]) / np.sqrt(2.0)
    b1 = np.array([-1.0, 0.0, 1.0]) / np.sqrt(2.0)
    result = chsh_parameter(a0, a1, b0, b1)
    assert np.isclose(result["abs_S"], 2.0 * np.sqrt(2.0))
    assert result["abs_S"] > result["local_bound"]
    assert result["abs_S"] <= result["quantum_tsirelson_bound"] + 1e-10


def test_singlet_is_no_signalling_for_multiple_settings():
    a_settings = (np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]))
    b_settings = (
        np.array([1.0, 0.0, 1.0]) / np.sqrt(2.0),
        np.array([-1.0, 0.0, 1.0]) / np.sqrt(2.0),
    )
    assert no_signalling_residual(a_settings, b_settings) < 1e-12


def test_non_unit_measurement_direction_is_rejected():
    with pytest.raises(ValueError):
        singlet_joint_distribution(np.array([0.0, 0.0, 2.0]), np.array([0.0, 0.0, 1.0]))


def test_invalid_joint_distribution_is_rejected():
    with pytest.raises(ValueError):
        correlation_from_distribution(np.array([[0.5, 0.5], [0.5, -0.5]]))
