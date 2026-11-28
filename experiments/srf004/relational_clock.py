"""Relational operational-clock constructions for RIF SRF-004.

A clock reading is a count of clock events in the causal past of an event.
It gives an order-derived, discrete reading. It does not by itself define
seconds or prove that physical time is emergent.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Iterable

from .causal_order import CausalOrderError, transitive_closure


@dataclass(frozen=True)
class ClockReading:
    lower_ticks: int
    upper_ticks: int

    @property
    def ambiguous_ticks(self) -> int:
        return self.upper_ticks - self.lower_ticks

    @property
    def exact(self) -> bool:
        return self.lower_ticks == self.upper_ticks


@dataclass(frozen=True)
class RelationalClock:
    """A chain of distinguished tick-events embedded in a finite causal set.

    Incomparable clock ticks are not arbitrarily ordered: they widen the
    reading interval. This avoids smuggling a total order into a partial order.
    """
    nodes: frozenset[int]
    edges: frozenset[tuple[int, int]]
    ticks: tuple[int, ...]

    def __init__(
        self,
        nodes: Iterable[int],
        edges: Iterable[tuple[int, int]],
        ticks: Iterable[int],
    ):
        node_set = frozenset(nodes)
        edge_set = frozenset(edges)
        tick_tuple = tuple(ticks)
        if not node_set:
            raise CausalOrderError("at least one event is required")
        if len(set(tick_tuple)) != len(tick_tuple):
            raise CausalOrderError("clock tick events must be unique")
        if any(t not in node_set for t in tick_tuple):
            raise CausalOrderError("clock tick references an unknown event")
        closure = transitive_closure(node_set, edge_set)
        for i, earlier in enumerate(tick_tuple):
            for later in tick_tuple[i + 1:]:
                if (earlier, later) not in closure:
                    raise CausalOrderError(
                        "clock ticks must be supplied in strict causal order"
                    )
        object.__setattr__(self, "nodes", node_set)
        object.__setattr__(self, "edges", edge_set)
        object.__setattr__(self, "ticks", tick_tuple)

    def reading_at(self, event: int) -> ClockReading:
        """Bound the number of clock ticks at or before an event.

        Lower bound: ticks known to be in the causal past (or equal to event).
        Upper bound: ticks not known to be in the causal future.
        Incomparable ticks account for the interval width.
        """
        if event not in self.nodes:
            raise CausalOrderError("reading event is unknown")
        closure = transitive_closure(self.nodes, self.edges)
        lower = sum(t == event or (t, event) in closure for t in self.ticks)
        upper = sum(not (event, t) in closure for t in self.ticks)
        return ClockReading(lower, upper)

    def elapsed_ticks(self, start: int, end: int) -> ClockReading:
        """Bound clock ticks in the causal interval (start, end].

        The endpoints must be causally comparable in the requested direction.
        A tick incomparable with either endpoint may or may not lie inside
        the interval, and is reflected in the upper bound.
        """
        if start not in self.nodes or end not in self.nodes:
            raise CausalOrderError("interval endpoint is unknown")
        closure = transitive_closure(self.nodes, self.edges)
        if (start, end) not in closure:
            raise CausalOrderError("elapsed ticks require start to precede end")
        lower = sum(
            (start, t) in closure and (t == end or (t, end) in closure)
            for t in self.ticks
        )
        upper = sum(
            t != start and (t, start) not in closure
            and (end, t) not in closure
            for t in self.ticks
        )
        return ClockReading(int(lower), int(upper))


@dataclass(frozen=True)
class TickCalibration:
    """Optional empirical conversion from tick counts to conventional units.

    This calibration is external empirical input. It is not derived from
    causal order and must be reported with uncertainty.
    """
    units_per_tick: float
    uncertainty_units: float = 0.0

    def convert(self, reading: ClockReading) -> tuple[float, float]:
        if not isfinite(self.units_per_tick) or self.units_per_tick <= 0:
            raise ValueError("units_per_tick must be finite and positive")
        if not isfinite(self.uncertainty_units) or self.uncertainty_units < 0:
            raise ValueError("uncertainty must be finite and nonnegative")
        lower = reading.lower_ticks * self.units_per_tick
        upper = reading.upper_ticks * self.units_per_tick
        return lower, upper + self.uncertainty_units
