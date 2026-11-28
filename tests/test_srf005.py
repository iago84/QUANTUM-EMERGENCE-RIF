import numpy as np
import pytest
from experiments.srf005.symplectic_checks import (
    exterior_derivative_2form, is_closed_2form, validate_constant_2form,
    pullback_constant_2form, is_symplectic_transformation,
)


def test_canonical_two_form_is_nondegenerate():
    omega = np.array([[0.0, 1.0], [-1.0, 0.0]])
    result = validate_constant_2form(omega)
    assert result["skew_symmetric"] and result["non_degenerate"]
    assert result["closed_for_constant_coefficients"]


def test_degenerate_form_is_rejected():
    assert not validate_constant_2form(np.zeros((4, 4)))["non_degenerate"]


def test_odd_dimension_rejected():
    with pytest.raises(ValueError):
        validate_constant_2form(np.zeros((3, 3)))


def test_closed_derivative_tensor():
    derivatives = np.zeros((3, 3, 3))
    assert is_closed_2form(derivatives)
    derivatives[0, 1, 2] = 1.0
    assert not is_closed_2form(derivatives)
    assert exterior_derivative_2form(derivatives).shape == (3, 3, 3)


def test_pullback_preserves_non_degeneracy_under_invertible_coordinate_change():
    omega = np.array([[0.0, 1.0], [-1.0, 0.0]])
    jacobian = np.array([[2.0, 0.0], [0.0, 0.5]])
    transformed = pullback_constant_2form(omega, jacobian)
    assert np.allclose(transformed, omega)
    assert validate_constant_2form(transformed)["non_degenerate"]


def test_symplectic_shear_preserves_canonical_form():
    identity = np.eye(2)
    zero = np.zeros((2, 2))
    symmetric = np.array([[1.0, 0.25], [0.25, -0.5]])
    omega = np.block([[zero, identity], [-identity, zero]])
    jacobian = np.block([[identity, zero], [symmetric, identity]])
    assert is_symplectic_transformation(omega, jacobian)


def test_non_symplectic_scaling_is_detected():
    omega = np.array([[0.0, 1.0], [-1.0, 0.0]])
    assert not is_symplectic_transformation(omega, np.diag([2.0, 1.0]))


def test_singular_coordinate_jacobian_is_rejected():
    omega = np.array([[0.0, 1.0], [-1.0, 0.0]])
    with pytest.raises(ValueError):
        pullback_constant_2form(omega, np.zeros((2, 2)))
