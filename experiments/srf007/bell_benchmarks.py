"""Standard quantum singlet correlations as an SRF-007 reference oracle.

This module assumes the spin-singlet state and projective spin measurements.
It is a benchmark for candidate RIF models, not a derivation of entanglement,
Born probabilities or Bell correlations from H2.
"""
from __future__ import annotations

import numpy as np

OUTCOMES = (-1.0, 1.0)


def _unit_direction(direction: np.ndarray) -> np.ndarray:
    vector = np.asarray(direction, dtype=float)
    if vector.shape != (3,) or not np.all(np.isfinite(vector)):
        raise ValueError("measurement direction must be a finite 3-vector")
    norm = float(np.linalg.norm(vector))
    if not np.isclose(norm, 1.0, atol=1e-10, rtol=0.0):
        raise ValueError("measurement direction must be normalized")
    return vector


def singlet_joint_distribution(direction_a: np.ndarray, direction_b: np.ndarray) -> np.ndarray:
    """Return P(a,b) for outcomes ordered (-1,+1) on each wing.

    For a spin singlet and unit measurement directions, P(r,s|a,b) =
    (1 - r*s*(a·b))/4. This standard-QM expression is assumed as reference.
    """
    a = _unit_direction(direction_a)
    b = _unit_direction(direction_b)
    correlation = float(np.clip(np.dot(a, b), -1.0, 1.0))
    return np.array([
        [(1.0 - r * s * correlation) / 4.0 for s in OUTCOMES]
        for r in OUTCOMES
    ], dtype=float)


def correlation_from_distribution(distribution: np.ndarray) -> float:
    probabilities = np.asarray(distribution, dtype=float)
    if probabilities.shape != (2, 2):
        raise ValueError("joint distribution must have shape (2,2)")
    if not np.all(np.isfinite(probabilities)) or np.any(probabilities < -1e-12):
        raise ValueError("probabilities must be finite and nonnegative")
    if not np.isclose(probabilities.sum(), 1.0, atol=1e-10):
        raise ValueError("joint distribution must be normalized")
    return float(sum(
        OUTCOMES[i] * OUTCOMES[j] * probabilities[i, j]
        for i in range(2) for j in range(2)
    ))


def singlet_correlation(direction_a: np.ndarray, direction_b: np.ndarray) -> float:
    return correlation_from_distribution(
        singlet_joint_distribution(direction_a, direction_b)
    )


def marginal_probabilities(distribution: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    probabilities = np.asarray(distribution, dtype=float)
    if probabilities.shape != (2, 2):
        raise ValueError("joint distribution must have shape (2,2)")
    if not np.all(np.isfinite(probabilities)) or np.any(probabilities < -1e-12):
        raise ValueError("probabilities must be finite and nonnegative")
    if not np.isclose(probabilities.sum(), 1.0, atol=1e-10):
        raise ValueError("joint distribution must be normalized")
    return probabilities.sum(axis=1), probabilities.sum(axis=0)


def chsh_parameter(
    a0: np.ndarray, a1: np.ndarray, b0: np.ndarray, b1: np.ndarray
) -> dict[str, float]:
    """Compute CHSH S = E00 + E01 + E10 - E11 for four unit directions."""
    e00 = singlet_correlation(a0, b0)
    e01 = singlet_correlation(a0, b1)
    e10 = singlet_correlation(a1, b0)
    e11 = singlet_correlation(a1, b1)
    value = e00 + e01 + e10 - e11
    return {
        "E00": e00, "E01": e01, "E10": e10, "E11": e11,
        "S": float(value), "abs_S": float(abs(value)),
        "local_bound": 2.0, "quantum_tsirelson_bound": 2.0 * np.sqrt(2.0),
    }


def no_signalling_residual(
    settings_a: tuple[np.ndarray, ...], settings_b: tuple[np.ndarray, ...]
) -> float:
    """Maximum change of either party's marginal under remote setting changes."""
    if not settings_a or not settings_b:
        raise ValueError("each party must have at least one measurement setting")
    distributions = {
        (i, j): singlet_joint_distribution(a, b)
        for i, a in enumerate(settings_a) for j, b in enumerate(settings_b)
    }
    residual = 0.0
    for i in range(len(settings_a)):
        marginals_a = [marginal_probabilities(distributions[i, j])[0]
                       for j in range(len(settings_b))]
        for marginal in marginals_a[1:]:
            residual = max(residual, float(np.max(np.abs(marginal - marginals_a[0]))))
    for j in range(len(settings_b)):
        marginals_b = [marginal_probabilities(distributions[i, j])[1]
                       for i in range(len(settings_a))]
        for marginal in marginals_b[1:]:
            residual = max(residual, float(np.max(np.abs(marginal - marginals_b[0]))))
    return residual
