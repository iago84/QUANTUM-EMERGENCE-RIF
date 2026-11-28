# SRF-008 Prototype — Lattice U(1) Gauge Benchmark

Implements a small periodic 2D compact-U(1) lattice reference: link-phase gauge transformations, oriented plaquette angles, the Wilson plaquette action and its weak-field quadratic approximation.

This is an imposed standard lattice-gauge model used to test gauge invariance and numerical conventions. It does **not** derive U(1), Maxwell equations, Lorentzian spacetime, electromagnetic waves or photons from RIF/H2. It is a kinematic/gauge benchmark, not an electromagnetic emergence result.

Run: `pytest -q tests/test_srf008.py`.
