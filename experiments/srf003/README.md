# SRF-003 — Relational Geometry Prototype

Compares cycle, finite 2D grid and random geometric graph families using graph Laplacian spectrum, shortest paths, diffusion distances and exploratory spectral-dimension curves.

Random geometric graphs are generated from coordinates, so reconstruction does not demonstrate geometry from a non-geometric substrate. Spectral dimension is finite-size and fitting-window dependent.

Run: `python -m experiments.srf003.srf003 --sizes 32 64 128`. Tests: `pytest -q tests/test_srf003.py`.