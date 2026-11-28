"""SRF-002 finite static scalar-field toy model; not a physical theory."""
from __future__ import annotations
from dataclasses import dataclass
import argparse
import json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize


@dataclass(frozen=True)
class SRFConfig:
    n_nodes: int = 64
    coupling: float = 1.0
    potential_strength: float = 0.35
    preferred_amplitude: float = 1.0
    source_strength: float = 0.08
    source_width: float = 2.0
    diffusion_scale: float = 0.8
    optimizer_tolerance: float = 1e-10
    max_iterations: int = 20000
    seed: int = 17


def cycle_laplacian(n: int, coupling: float) -> np.ndarray:
    if n < 4 or coupling <= 0:
        raise ValueError("n >= 4 and coupling > 0 required")
    a = np.zeros((n, n))
    for i in range(n):
        j = (i + 1) % n
        a[i, j] = a[j, i] = coupling
    return np.diag(a.sum(axis=1)) - a


def make_source(n: int, strength: float, width: float) -> np.ndarray:
    if width <= 0:
        raise ValueError("width must be positive")
    idx = np.arange(n)
    distance = np.minimum(idx, n - idx)
    return strength * np.exp(-0.5 * (distance / width) ** 2)


def static_functional(phi, laplacian, source, config: SRFConfig) -> float:
    g, v = config.potential_strength, config.preferred_amplitude
    return float(0.5 * phi @ laplacian @ phi
                 + 0.25 * g * np.sum((phi**2 - v**2)**2)
                 - source @ phi)


def static_gradient(phi, laplacian, source, config: SRFConfig) -> np.ndarray:
    g, v = config.potential_strength, config.preferred_amplitude
    return laplacian @ phi + g * phi * (phi**2 - v**2) - source


def solve_static_configuration(config: SRFConfig) -> dict:
    if config.potential_strength < 0 or config.preferred_amplitude <= 0:
        raise ValueError("invalid potential or amplitude")
    L = cycle_laplacian(config.n_nodes, config.coupling)
    J = make_source(config.n_nodes, config.source_strength, config.source_width)
    rng = np.random.default_rng(config.seed)
    initial = config.preferred_amplitude + 0.05 * rng.standard_normal(config.n_nodes)
    fun = lambda x: static_functional(x, L, J, config)
    jac = lambda x: static_gradient(x, L, J, config)
    result = minimize(fun, initial, jac=jac, method="L-BFGS-B",
                      options={"ftol": config.optimizer_tolerance,
                               "gtol": config.optimizer_tolerance,
                               "maxiter": config.max_iterations})
    phi = np.asarray(result.x)
    return {"success": bool(result.success), "optimizer_message": str(result.message),
            "optimizer_iterations": int(result.nit),
            "functional_initial": float(fun(initial)), "functional_final": float(fun(phi)),
            "stationarity_residual_inf": float(np.linalg.norm(jac(phi), ord=np.inf)),
            "field": phi, "laplacian": L, "source": J,
            "laplacian_eigenvalues": np.linalg.eigvalsh(L)}


def diffusion_distance_matrix(laplacian: np.ndarray, diffusion_scale: float) -> np.ndarray:
    if diffusion_scale <= 0:
        raise ValueError("diffusion_scale must be positive")
    vals, vecs = eigh(laplacian)
    z = vecs * np.sqrt(np.exp(-2 * diffusion_scale * np.maximum(vals, 0)))[None, :]
    norms, gram = np.sum(z*z, axis=1), z @ z.T
    distances = np.sqrt(np.maximum(norms[:, None] + norms[None, :] - 2*gram, 0))
    # The self-distance is exactly zero; enforce it to remove cancellation noise.
    np.fill_diagonal(distances, 0.0)
    return distances


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", nargs="+", type=int, default=[32, 64, 128, 256])
    parser.add_argument("--output", default="srf002_results.json")
    args = parser.parse_args()
    reports = []
    for n in args.sizes:
        cfg = SRFConfig(n_nodes=n)
        r = solve_static_configuration(cfg)
        reports.append({"n": n, "success": r["success"],
                        "stationarity_residual_inf": r["stationarity_residual_inf"],
                        "functional_final": r["functional_final"]})
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump({"status": "exploratory toy model", "reports": reports}, f, indent=2)


if __name__ == "__main__":
    main()
