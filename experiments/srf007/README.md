# SRF-007 Prototype — Bell/CHSH Reference Benchmarks

Implements the standard quantum spin-singlet joint distribution for projective measurements along unit 3D directions, correlation extraction, CHSH parameter and a numerical no-signalling residual.

This is a standard-QM reference oracle. It assumes the singlet state and Born measurement probabilities; it does not derive entanglement, Bell correlations or no-signalling from RIF/H2. The Bell-local bound applies only under the assumptions of Bell's theorem; the quantum Tsirelson bound is shown as a reference.

Run: `pytest -q tests/test_srf007.py`.
