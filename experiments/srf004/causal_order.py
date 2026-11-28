"""Finite causal-order utilities for RIF SRF-004.
A DAG encodes precedence only; it does not supply physical durations.
"""
from __future__ import annotations
from collections import deque
from dataclasses import dataclass
from typing import Iterable


class CausalOrderError(ValueError):
    """Input edges do not define a finite strict partial order."""


def _normalize(nodes: Iterable[int], edges: Iterable[tuple[int, int]]):
    node_set, edge_set = set(nodes), set(edges)
    if not node_set:
        raise CausalOrderError("at least one node is required")
    for u, v in edge_set:
        if u not in node_set or v not in node_set:
            raise CausalOrderError("edge references unknown node")
        if u == v:
            raise CausalOrderError("self-relations violate irreflexivity")
    return node_set, edge_set


def topological_order(nodes: Iterable[int], edges: Iterable[tuple[int, int]]) -> list[int]:
    node_set, edge_set = _normalize(nodes, edges)
    outgoing = {n: [] for n in node_set}
    indegree = {n: 0 for n in node_set}
    for u, v in edge_set:
        outgoing[u].append(v)
        indegree[v] += 1
    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in outgoing[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(node_set):
        raise CausalOrderError("directed cycle detected")
    return order


def transitive_closure(nodes: Iterable[int], edges: Iterable[tuple[int, int]]) -> set[tuple[int, int]]:
    node_set, edge_set = _normalize(nodes, edges)
    order = topological_order(node_set, edge_set)
    outgoing = {n: [] for n in node_set}
    for u, v in edge_set:
        outgoing[u].append(v)
    reach = {n: set() for n in node_set}
    for u in reversed(order):
        for v in outgoing[u]:
            reach[u].add(v)
            reach[u].update(reach[v])
    return {(u, v) for u in node_set for v in reach[u]}


def transitive_reduction(nodes: Iterable[int], edges: Iterable[tuple[int, int]]) -> set[tuple[int, int]]:
    node_set, edge_set = _normalize(nodes, edges)
    closure = transitive_closure(node_set, edge_set)
    return {(u, v) for u, v in closure
            if not any((u, w) in closure and (w, v) in closure
                       for w in node_set if w not in (u, v))}


def longest_chain_lengths(nodes: Iterable[int], edges: Iterable[tuple[int, int]]) -> dict[int, int]:
    node_set, edge_set = _normalize(nodes, edges)
    order = topological_order(node_set, edge_set)
    incoming = {n: [] for n in node_set}
    for u, v in edge_set:
        incoming[v].append(u)
    lengths = {}
    for node in order:
        lengths[node] = max((lengths[p] + 1 for p in incoming[node]), default=0)
    return lengths


def interval_cardinality(nodes: Iterable[int], edges: Iterable[tuple[int, int]], a: int, b: int) -> int:
    node_set, edge_set = _normalize(nodes, edges)
    if a not in node_set or b not in node_set:
        raise CausalOrderError("interval endpoint is unknown")
    closure = transitive_closure(node_set, edge_set)
    if (a, b) not in closure:
        return 0
    return sum(1 for x in node_set if x not in (a, b)
               and (a, x) in closure and (x, b) in closure)


@dataclass(frozen=True)
class ClockCalibration:
    """Explicit operational mapping; not an emergent-time derivation."""
    scale_seconds_per_tick: float
    offset_seconds: float = 0.0
    uncertainty_seconds: float = 0.0

    def duration(self, tick: float) -> tuple[float, float]:
        if self.scale_seconds_per_tick <= 0 or self.uncertainty_seconds < 0:
            raise ValueError("scale must be positive and uncertainty nonnegative")
        return (self.offset_seconds + self.scale_seconds_per_tick * tick,
                self.uncertainty_seconds)
