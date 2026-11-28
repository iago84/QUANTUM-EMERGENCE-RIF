import numpy as np
import pytest
from experiments.srf005.symplectic_checks import (
    exterior_derivative_2form, is_closed_2form, validate_constant_2form,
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
