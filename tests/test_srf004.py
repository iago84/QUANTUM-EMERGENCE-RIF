import pytest
from experiments.srf004.causal_order import (
    CausalOrderError, ClockCalibration, interval_cardinality,
    longest_chain_lengths, topological_order, transitive_closure,
    transitive_reduction,
)


def test_topological_order_and_closure():
    nodes = {0, 1, 2, 3}
    edges = {(0, 1), (1, 2), (0, 3)}
    order = topological_order(nodes, edges)
    assert order.index(0) < order.index(1) < order.index(2)
    assert (0, 2) in transitive_closure(nodes, edges)


def test_cycle_and_self_relation_are_rejected():
    with pytest.raises(CausalOrderError):
        topological_order({0, 1}, {(0, 1), (1, 0)})
    with pytest.raises(CausalOrderError):
        topological_order({0}, {(0, 0)})


def test_transitive_reduction_removes_implied_edge():
    assert transitive_reduction({0, 1, 2}, {(0, 1), (1, 2), (0, 2)}) == {(0, 1), (1, 2)}


def test_chain_lengths_and_interval_cardinality():
    nodes, edges = {0, 1, 2, 3}, {(0, 1), (1, 2), (2, 3)}
    assert longest_chain_lengths(nodes, edges)[3] == 3
    assert interval_cardinality(nodes, edges, 0, 3) == 2


def test_clock_calibration_is_explicit_and_validated():
    clock = ClockCalibration(0.5, offset_seconds=1.0, uncertainty_seconds=0.02)
    assert clock.duration(4) == (3.0, 0.02)
    with pytest.raises(ValueError):
        ClockCalibration(0).duration(2)
