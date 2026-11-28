"""Finite-dimensional checks for candidate RIF SRF-005 2-forms."""
from __future__ import annotations
import numpy as np


def validate_constant_2form(matrix: np.ndarray, atol: float = 1e-10) -> dict:
    """Check skew-symmetry and non-degeneracy of a constant 2-form matrix."""
    omega = np.asarray(matrix, dtype=float)
    if omega.ndim != 2 or omega.shape[0] != omega.shape[1]:
        raise ValueError("2-form matrix must be square")
    if omega.shape[0] % 2:
        raise ValueError("a non-degenerate skew form requires even dimension")
    skew = bool(np.allclose(omega, -omega.T, atol=atol))
    rank = int(np.linalg.matrix_rank(omega, tol=atol))
    return {
        "dimension": int(omega.shape[0]),
        "skew_symmetric": skew,
        "rank": rank,
        "non_degenerate": bool(skew and rank == omega.shape[0]),
        "closed_for_constant_coefficients": bool(skew),
    }


def exterior_derivative_2form(derivatives: np.ndarray) -> np.ndarray:
    """Compute dω[i,j,k] = ∂iω[j,k] + ∂jω[k,i] + ∂kω[i,j]."""
    d = np.asarray(derivatives, dtype=float)
    if d.ndim != 3 or len(set(d.shape)) != 1:
        raise ValueError("derivatives must have shape (n,n,n)")
    return d + np.transpose(d, (1, 2, 0)) + np.transpose(d, (2, 0, 1))


def is_closed_2form(derivatives: np.ndarray, atol: float = 1e-10) -> bool:
    return bool(np.allclose(exterior_derivative_2form(derivatives), 0.0, atol=atol))


def pullback_constant_2form(matrix: np.ndarray, jacobian: np.ndarray) -> np.ndarray:
    """Pull back a constant 2-form under x = J y: Ω' = J.T @ Ω @ J."""
    omega = np.asarray(matrix, dtype=float)
    jac = np.asarray(jacobian, dtype=float)
    if omega.ndim != 2 or omega.shape[0] != omega.shape[1]:
        raise ValueError("2-form matrix must be square")
    if jac.shape != omega.shape:
        raise ValueError("Jacobian must be square and match the 2-form dimension")
    if not np.all(np.isfinite(omega)) or not np.all(np.isfinite(jac)):
        raise ValueError("matrices must contain only finite values")
    if np.linalg.matrix_rank(jac) != jac.shape[0]:
        raise ValueError("coordinate Jacobian must be invertible")
    return jac.T @ omega @ jac


def is_symplectic_transformation(
    omega: np.ndarray, jacobian: np.ndarray, atol: float = 1e-10
) -> bool:
    """Check whether J preserves the supplied form: J.T Ω J = Ω."""
    omega = np.asarray(omega, dtype=float)
    jac = np.asarray(jacobian, dtype=float)
    if omega.ndim != 2 or omega.shape[0] != omega.shape[1]:
        raise ValueError("2-form matrix must be square")
    if jac.shape != omega.shape:
        raise ValueError("Jacobian must match the 2-form dimension")
    if not validate_constant_2form(omega, atol=atol)["non_degenerate"]:
        raise ValueError("omega must be a non-degenerate constant 2-form")
    if not np.all(np.isfinite(jac)):
        raise ValueError("Jacobian must contain only finite values")
    if np.linalg.matrix_rank(jac) != jac.shape[0]:
        return False
    return bool(np.allclose(jac.T @ omega @ jac, omega, atol=atol))
