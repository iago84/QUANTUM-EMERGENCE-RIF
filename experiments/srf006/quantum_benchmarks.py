"""Reference benchmarks for SRF-006 quantum correspondence.

These functions implement standard finite-dimensional quantum mechanics as a
comparison oracle. They do not derive complex amplitudes, the Born rule or
unitarity from RIF/H2.
"""
from __future__ import annotations

import numpy as np


def _complex_vector(state: np.ndarray) -> np.ndarray:
    vector = np.asarray(state, dtype=np.complex128)
    if vector.ndim != 1 or vector.size == 0:
        raise ValueError("state must be a non-empty one-dimensional vector")
    if not np.all(np.isfinite(vector)):
        raise ValueError("state amplitudes must be finite")
    return vector


def normalize_state(state: np.ndarray) -> np.ndarray:
    """Return a unit-norm representative of a nonzero finite state vector."""
    vector = _complex_vector(state)
    norm = float(np.linalg.norm(vector))
    if not np.isfinite(norm) or norm <= 0.0:
        raise ValueError("state norm must be finite and nonzero")
    return vector / norm


def standard_born_probabilities(state: np.ndarray, atol: float = 1e-10) -> np.ndarray:
    """Reference Born probabilities for an already normalized state.

    This explicitly assumes the Born rule; it is not an RIF derivation.
    """
    vector = _complex_vector(state)
    norm_squared = float(np.vdot(vector, vector).real)
    if not np.isclose(norm_squared, 1.0, atol=atol, rtol=0.0):
        raise ValueError("state must be normalized before applying Born probabilities")
    probabilities = np.abs(vector) ** 2
    return probabilities / probabilities.sum()


def two_path_interference(amplitude_a: complex, amplitude_b: complex) -> dict[str, float]:
    """Return coherent/incoherent two-path probabilities and their cross term."""
    a, b = complex(amplitude_a), complex(amplitude_b)
    values = np.asarray([a.real, a.imag, b.real, b.imag], dtype=float)
    if not np.all(np.isfinite(values)):
        raise ValueError("path amplitudes must be finite")
    coherent = float(abs(a + b) ** 2)
    incoherent = float(abs(a) ** 2 + abs(b) ** 2)
    return {
        "coherent_probability": coherent,
        "incoherent_probability": incoherent,
        "interference_term": coherent - incoherent,
    }


def unitarity_residual(operator: np.ndarray) -> float:
    """Frobenius residual ||U†U-I|| for a finite square operator."""
    matrix = np.asarray(operator, dtype=np.complex128)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("operator must be square")
    if not np.all(np.isfinite(matrix)):
        raise ValueError("operator entries must be finite")
    identity = np.eye(matrix.shape[0], dtype=np.complex128)
    return float(np.linalg.norm(matrix.conj().T @ matrix - identity, ord="fro"))


def is_unitary(operator: np.ndarray, atol: float = 1e-10) -> bool:
    return bool(unitarity_residual(operator) <= atol)


def apply_unitary(state: np.ndarray, operator: np.ndarray, atol: float = 1e-10) -> np.ndarray:
    """Apply a benchmark unitary to a normalized state vector."""
    vector = _complex_vector(state)
    matrix = np.asarray(operator, dtype=np.complex128)
    if matrix.shape != (vector.size, vector.size):
        raise ValueError("operator dimension must match state dimension")
    if not is_unitary(matrix, atol=atol):
        raise ValueError("operator is not unitary within the requested tolerance")
    if not np.isclose(np.linalg.norm(vector), 1.0, atol=atol, rtol=0.0):
        raise ValueError("state must be normalized")
    return matrix @ vector
