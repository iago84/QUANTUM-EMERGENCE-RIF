"""Small periodic U(1) lattice-gauge reference benchmark for SRF-008.

Link phases and gauge transformations are imposed as standard lattice-gauge
structure. This module tests gauge invariance; it does not derive U(1),
Maxwell electromagnetism or photons from RIF/H2.
"""
from __future__ import annotations

import numpy as np

TWO_PI = 2.0 * np.pi


def _wrap_angle(angle: np.ndarray) -> np.ndarray:
    return (np.asarray(angle, dtype=float) + np.pi) % TWO_PI - np.pi


def _validate_links(links: np.ndarray) -> np.ndarray:
    field = np.asarray(links, dtype=float)
    if field.ndim != 3 or field.shape[0] != field.shape[1] or field.shape[2] != 2:
        raise ValueError("links must have shape (N,N,2) on a square 2D lattice")
    if field.shape[0] < 2:
        raise ValueError("lattice side length must be at least two")
    if not np.all(np.isfinite(field)):
        raise ValueError("link phases must be finite")
    return field


def gauge_transform(links: np.ndarray, gauge_parameter: np.ndarray) -> np.ndarray:
    """Apply A_mu(x) -> A_mu(x) + chi(x+mu) - chi(x), modulo 2π."""
    field = _validate_links(links)
    chi = np.asarray(gauge_parameter, dtype=float)
    n = field.shape[0]
    if chi.shape != (n, n) or not np.all(np.isfinite(chi)):
        raise ValueError("gauge parameter must be a finite (N,N) array")
    transformed = np.empty_like(field)
    transformed[:, :, 0] = field[:, :, 0] + np.roll(chi, -1, axis=0) - chi
    transformed[:, :, 1] = field[:, :, 1] + np.roll(chi, -1, axis=1) - chi
    return _wrap_angle(transformed)


def plaquette_angles(links: np.ndarray) -> np.ndarray:
    """Return oriented U(1) plaquette angles on a periodic 2D lattice."""
    field = _validate_links(links)
    ax = field[:, :, 0]
    ay = field[:, :, 1]
    circulation = (
        ax
        + np.roll(ay, -1, axis=0)
        - np.roll(ax, -1, axis=1)
        - ay
    )
    return _wrap_angle(circulation)


def wilson_action(links: np.ndarray, coupling: float = 1.0) -> float:
    """Return the 2D compact-U(1) Wilson plaquette action."""
    if not np.isfinite(coupling) or coupling < 0.0:
        raise ValueError("coupling must be finite and nonnegative")
    field_strength = plaquette_angles(links)
    return float(coupling * np.sum(1.0 - np.cos(field_strength)))


def weak_field_action(links: np.ndarray, coupling: float = 1.0) -> float:
    """Quadratic small-plaquette-angle approximation to the Wilson action."""
    if not np.isfinite(coupling) or coupling < 0.0:
        raise ValueError("coupling must be finite and nonnegative")
    field_strength = plaquette_angles(links)
    return float(0.5 * coupling * np.sum(field_strength**2))
