"""Standard SR/weak-field GR reference calculations for SRF-009.

Coordinates use x^mu=(ct,x,y,z), signature (-,+,+,+). These benchmarks
impose the standard metric and field ansatz; they do not derive either from RIF.
"""
from __future__ import annotations

import numpy as np


def _finite_vector(value: np.ndarray, shape: tuple[int, ...], name: str) -> np.ndarray:
    array = np.asarray(value, dtype=float)
    if array.shape != shape or not np.all(np.isfinite(array)):
        raise ValueError(f"{name} must be finite with shape {shape}")
    return array


def minkowski_metric() -> np.ndarray:
    """Return eta_mu_nu=diag(-1,1,1,1) for coordinates (ct,x,y,z)."""
    return np.diag([-1.0, 1.0, 1.0, 1.0])


def metric_interval(displacement: np.ndarray, metric: np.ndarray | None = None) -> float:
    """Compute g_mu_nu dx^mu dx^nu for a finite 4-displacement."""
    dx = _finite_vector(displacement, (4,), "displacement")
    g = minkowski_metric() if metric is None else _finite_vector(metric, (4, 4), "metric")
    if not np.allclose(g, g.T, atol=1e-12, rtol=0.0):
        raise ValueError("metric must be symmetric")
    return float(dx @ g @ dx)


def lorentz_boost(beta: np.ndarray) -> np.ndarray:
    """Return a proper Lorentz boost for dimensionless 3-velocity v/c."""
    b = _finite_vector(beta, (3,), "beta")
    b2 = float(b @ b)
    if b2 >= 1.0:
        raise ValueError("boost speed must be strictly less than c")
    if b2 == 0.0:
        return np.eye(4)
    gamma = 1.0 / np.sqrt(1.0 - b2)
    spatial = np.eye(3) + ((gamma - 1.0) / b2) * np.outer(b, b)
    result = np.eye(4)
    result[0, 0] = gamma
    result[0, 1:] = -gamma * b
    result[1:, 0] = -gamma * b
    result[1:, 1:] = spatial
    return result


def transform_four_vector(vector: np.ndarray, transformation: np.ndarray) -> np.ndarray:
    """Apply a 4x4 coordinate transformation to a contravariant 4-vector."""
    x = _finite_vector(vector, (4,), "vector")
    matrix = _finite_vector(transformation, (4, 4), "transformation")
    return matrix @ x


def lorentz_residual(transformation: np.ndarray) -> float:
    """Frobenius norm of Lambda^T eta Lambda - eta."""
    matrix = _finite_vector(transformation, (4, 4), "transformation")
    eta = minkowski_metric()
    return float(np.linalg.norm(matrix.T @ eta @ matrix - eta, ord="fro"))


def proper_time_from_ct(displacement: np.ndarray) -> float:
    """Return proper time in seconds for a timelike displacement in (ct,x,y,z)."""
    interval = metric_interval(displacement)
    if interval >= 0.0:
        raise ValueError("proper time is defined here only for timelike displacements")
    return float(np.sqrt(-interval) / 299_792_458.0)


def weak_field_metric(
    potential: float, *, c: float = 299_792_458.0, gamma_ppn: float = 1.0
) -> np.ndarray:
    """Static isotropic weak-field metric, first order in Phi/c^2.

    ds^2 = -(1+2 Phi/c^2)(c dt)^2
           +(1-2 gamma_PPN Phi/c^2) d x_i d x_i.
    The PPN gamma parameter is supplied, not predicted.
    """
    if not np.isfinite(potential) or not np.isfinite(c) or c <= 0:
        raise ValueError("potential must be finite and c must be positive")
    if not np.isfinite(gamma_ppn):
        raise ValueError("gamma_ppn must be finite")
    eps = potential / (c * c)
    if abs(eps) > 1e-3:
        raise ValueError("weak-field expansion requires |Phi/c^2| <= 1e-3")
    g00 = -(1.0 + 2.0 * eps)
    gii = 1.0 - 2.0 * gamma_ppn * eps
    return np.diag([g00, gii, gii, gii])


def weak_field_static_clock_rate(potential: float, *, c: float = 299_792_458.0) -> float:
    """Return d(tau)/dt ~= 1 + Phi/c^2 for a static clock at fixed position."""
    if not np.isfinite(potential) or not np.isfinite(c) or c <= 0:
        raise ValueError("potential must be finite and c must be positive")
    eps = potential / (c * c)
    if abs(eps) > 1e-3:
        raise ValueError("weak-field expansion requires |Phi/c^2| <= 1e-3")
    return float(1.0 + eps)
