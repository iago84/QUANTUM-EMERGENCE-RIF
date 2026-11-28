# SRF-006 Prototype — Standard Quantum Benchmarks

This module supplies a small finite-dimensional standard-QM reference oracle:
- state normalization;
- Born probabilities for an already normalized state;
- coherent versus incoherent two-path probabilities and interference term;
- unitarity residual and unitary state evolution.

**Important:** this is not a derivation of quantum mechanics from RIF. In particular, standard_born_probabilities explicitly assumes the Born rule. The module provides benchmark targets that a future RIF-derived model must recover without importing these rules as unexplained premises.

Run: `pytest -q tests/test_srf006.py`.
