import numpy as np
import pytest
from experiments.srf003.srf003 import (
    analyze_graph, cycle_adjacency, diffusion_distances, grid2d_adjacency, laplacian,
)


def test_cycle_laplacian_is_psd():
    L=laplacian(cycle_adjacency(12))
    assert np.allclose(L,L.T)
    assert np.linalg.eigvalsh(L).min()>-1e-9


def test_grid_shape_and_symmetry():
    A=grid2d_adjacency(4)
    assert A.shape==(16,16) and np.allclose(A,A.T)


def test_diffusion_distance_is_symmetric_nonnegative():
    D=diffusion_distances(laplacian(cycle_adjacency(10)),.8)
    assert np.allclose(D,D.T) and np.all(D>=0)
    assert np.array_equal(np.diag(D),np.zeros(D.shape[0]))


def test_relabeling_preserves_spectrum():
    A=cycle_adjacency(10); p=np.random.default_rng(4).permutation(10)
    assert np.allclose(np.linalg.eigvalsh(laplacian(A)),
                       np.linalg.eigvalsh(laplacian(A[np.ix_(p,p)])))


def test_analyze_graph():
    assert analyze_graph("cycle",cycle_adjacency(16),.7)["nodes"]==16


def test_invalid_asymmetric_graph():
    with pytest.raises(ValueError): laplacian(np.array([[0.,1.],[0.,0.]]))
