"""Exhaustive small-poset check against every compatible linear extension."""
from itertools import combinations, permutations

from experiments.srf004.causal_order import transitive_closure
from experiments.srf004.relational_clock import RelationalClock


def test_clock_bounds_match_all_linear_extensions_for_posets_up_to_four_nodes():
    checks = 0
    for n in range(2, 5):
        nodes = set(range(n))
        possible_edges = list(combinations(range(n), 2))
        for mask in range(1 << len(possible_edges)):
            edges = {edge for i, edge in enumerate(possible_edges) if mask & (1 << i)}
            orders = []
            for order in permutations(range(n)):
                position = {event: index for index, event in enumerate(order)}
                if all(position[u] < position[v] for u, v in edges):
                    orders.append(order)
            closure = transitive_closure(nodes, edges)
            for count in range(n + 1):
                for ticks in combinations(range(n), count):
                    if any((ticks[i], ticks[j]) not in closure
                           for i in range(count) for j in range(i + 1, count)):
                        continue
                    clock = RelationalClock(nodes, edges, ticks)
                    positions = [{value: index for index, value in enumerate(order)}
                                 for order in orders]
                    for event in nodes:
                        possible = [sum(pos[tick] <= pos[event] for tick in ticks)
                                    for pos in positions]
                        result = clock.reading_at(event)
                        assert (result.lower_ticks, result.upper_ticks) == (
                            min(possible), max(possible)
                        )
                        checks += 1
                    for start, end in closure:
                        possible = [
                            sum(pos[start] < pos[tick] <= pos[end] for tick in ticks)
                            for pos in positions
                        ]
                        result = clock.elapsed_ticks(start, end)
                        assert (result.lower_ticks, result.upper_ticks) == (
                            min(possible), max(possible)
                        )
                        checks += 1
    assert checks == 5196
