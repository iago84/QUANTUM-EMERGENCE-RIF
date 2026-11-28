# SRF-009 Prototype — Relativity and Weak-Field Gravity Benchmarks

This module implements reference calculations for special relativity using coordinates `x^mu=(ct,x,y,z)` and signature `(-,+,+,+)`: Minkowski intervals, arbitrary-direction Lorentz boosts, metric-preservation residuals and proper time for timelike displacements. It also implements a static, isotropic, first-order weak-field metric with an explicit supplied PPN `gamma` parameter and the corresponding first-order static-clock rate.

These are standard SR/GR benchmark equations imposed as targets. They do **not** derive Lorentz symmetry, a Lorentzian metric, the equivalence principle, the gravitational field equations, the PPN parameters or gravity from RIF/H2. The weak-field ansatz is valid only when `|Phi/c^2|` is small; the implementation rejects values above `1e-3` as a conservative software guard, not a universal physical boundary.

Run: `python -m pytest -q tests/test_srf009.py`.