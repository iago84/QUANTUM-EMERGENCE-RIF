# SRF-004 Prototype — Finite Causal Order

Implements DAG validation, topological bookkeeping, transitive closure/reduction, longest-chain length and interval cardinality. ClockCalibration makes an external clock scale and uncertainty explicit; it does not derive duration from order.

Run: `pytest -q tests/test_srf004.py`

Topological order and longest-chain length are graph-theoretic quantities, not physical time measurements.