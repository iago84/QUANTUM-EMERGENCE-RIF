# SRF-004 Prototype — Finite Causal Order and Relational Clock

Implements DAG validation, topological bookkeeping, transitive closure/reduction, longest-chain length and interval cardinality. The relational-clock module defines a clock as a distinguished chain of tick-events embedded in a causal partial order.

For an event e, the reading is bounded by the number of clock ticks definitely in its causal past and the number not known to be in its causal future. Incomparable ticks widen the interval instead of being assigned an arbitrary order. The elapsed-tick reading similarly bounds ticks in the causal interval (a,b].

This is an order-derived discrete reading, not a derivation of physical duration. Converting ticks into seconds or another conventional unit requires external empirical calibration, reported with uncertainty. A topological sort is computational bookkeeping, not a physical clock.

Run:
```bash
pytest -q tests/test_srf004.py tests/test_srf004_clock.py tests/test_srf004_clock_exhaustive.py
```

The exhaustive test checks the bounds against all compatible linear extensions for every labelled poset up to four nodes. This verifies interval arithmetic for these finite cases; it does not establish a physical theory of time.
