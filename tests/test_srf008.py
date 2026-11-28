import numpy as np
import pytest

from experiments.srf008.lattice_gauge import (
    gauge_transform,
    plaquette_angles,
    weak_field_action,
    wilson_action,
)


def test_plaquette_angles_are_gauge_invariant():
    rng = np.random.default_rng(42)
    links = rng.uniform(-0.2, 0.2, size=(5, 5, 2))
    chi = rng.uniform(-np.pi, np.pi, size=(5, 5))
    transformed = gauge_transform(links, chi)
    assert np.allclose(np.cos(plaquette_angles(links)),
                       np.cos(plaquette_angles(transformed)), atol=1e-12)


def test_wilson_action_is_gauge_invariant():
    rng = np.random.default_rng(7)
    links = rng.uniform(-np.pi, np.pi, size=(4, 4, 2))
    chi = rng.uniform(-np.pi, np.pi, size=(4, 4))
    transformed = gauge_transform(links, chi)
    assert np.isclose(wilson_action(links), wilson_action(transformed), atol=1e-12)


def test_constant_gauge_parameter_does_not_change_links():
    links = np.zeros((3, 3, 2))
    transformed = gauge_transform(links, np.full((3, 3), 1.234))
    assert np.allclose(transformed, links)


def test_wilson_action_approaches_quadratic_weak_field_action():
    rng = np.random.default_rng(11)
    links = rng.normal(0.0, 1e-3, size=(6, 6, 2))
    exact = wilson_action(links)
    quadratic = weak_field_action(links)
    assert np.isclose(exact, quadratic, rtol=1e-5, atol=1e-14)


def test_invalid_lattice_shape_and_coupling_are_rejected():
    with pytest.raises(ValueError):
        plaquette_angles(np.zeros((3, 3)))
    with pytest.raises(ValueError):
        wilson_action(np.zeros((3, 3, 2)), coupling=-1.0)
