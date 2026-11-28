import numpy as np
import pytest
from experiments.srf002.srf002 import (
    SRFConfig, cycle_laplacian, diffusion_distance_matrix,
    solve_static_configuration, static_functional, static_gradient,
)


def test_laplacian_properties():
    L = cycle_laplacian(16, 1.0)
    assert np.allclose(L, L.T)
    assert np.linalg.eigvalsh(L).min() > -1e-10
    assert np.allclose(L @ np.ones(16), 0)


def test_constant_vector_is_zero_mode():
    L = cycle_laplacian(12, 0.7)
    assert np.allclose(L @ np.ones(12), 0.0)


def test_gradient_matches_finite_difference():
    cfg = SRFConfig(n_nodes=8)
    L, J = cycle_laplacian(8, cfg.coupling), np.zeros(8)
    x, eps = np.linspace(.2, .9, 8), 1e-6
    numerical = np.zeros_like(x)
    for i in range(len(x)):
        xp, xm = x.copy(), x.copy()
        xp[i] += eps; xm[i] -= eps
        numerical[i] = (static_functional(xp, L, J, cfg)
                        - static_functional(xm, L, J, cfg))/(2*eps)
    assert np.allclose(static_gradient(x, L, J, cfg), numerical, atol=1e-6)


def test_static_solution_stationarity():
    result = solve_static_configuration(SRFConfig(n_nodes=32))
    assert result["stationarity_residual_inf"] < 1e-5
    assert result["functional_final"] <= result["functional_initial"] + 1e-9


def test_diffusion_distance_properties():
    D = diffusion_distance_matrix(cycle_laplacian(12, 1), .8)
    assert np.allclose(D, D.T)
    assert np.all(D >= 0)
    assert np.array_equal(np.diag(D), np.zeros(D.shape[0]))


def test_invalid_size():
    with pytest.raises(ValueError):
        cycle_laplacian(3, 1)
