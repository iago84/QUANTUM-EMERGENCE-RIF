import numpy as np
import pytest

from experiments.srf006.quantum_benchmarks import (
    apply_unitary,
    is_unitary,
    normalize_state,
    standard_born_probabilities,
    two_path_interference,
    unitarity_residual,
)


def test_state_normalization_and_born_reference_probabilities():
    state = normalize_state(np.array([1.0, 1.0j]))
    assert np.isclose(np.linalg.norm(state), 1.0)
    probabilities = standard_born_probabilities(state)
    assert np.all(probabilities >= 0.0)
    assert np.isclose(probabilities.sum(), 1.0)
    assert np.allclose(probabilities, [0.5, 0.5])


def test_born_benchmark_rejects_unnormalized_state():
    with pytest.raises(ValueError):
        standard_born_probabilities(np.array([1.0, 1.0]))


def test_two_path_constructive_and_destructive_interference():
    constructive = two_path_interference(1.0 + 0j, 1.0 + 0j)
    destructive = two_path_interference(1.0 + 0j, -1.0 + 0j)
    assert np.isclose(constructive["coherent_probability"], 4.0)
    assert np.isclose(constructive["interference_term"], 2.0)
    assert np.isclose(destructive["coherent_probability"], 0.0)
    assert np.isclose(destructive["interference_term"], -2.0)


def test_complex_phase_controls_interference_term():
    result = two_path_interference(1.0 + 0j, 1.0j)
    assert np.isclose(result["coherent_probability"], 2.0)
    assert np.isclose(result["interference_term"], 0.0)


def test_unitarity_residual_and_state_evolution():
    hadamard = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / np.sqrt(2.0)
    state = np.array([1.0, 0.0], dtype=complex)
    assert is_unitary(hadamard)
    assert unitarity_residual(hadamard) < 1e-12
    evolved = apply_unitary(state, hadamard)
    assert np.isclose(np.linalg.norm(evolved), 1.0)
    assert np.allclose(standard_born_probabilities(evolved), [0.5, 0.5])


def test_nonunitary_operator_is_rejected():
    with pytest.raises(ValueError):
        apply_unitary(np.array([1.0, 0.0]), np.diag([1.0, 2.0]))
