# SRF-005 Prototype — Symplectic Algebra Checks

Checks skew-symmetry and non-degeneracy of finite-dimensional candidate 2-form matrices and local closure from supplied derivatives. For constant coefficients, closedness follows from zero derivatives.

This validates a supplied object; it does not derive the 2-form, phase space or action scale from RIF. Numerical rank is tolerance-dependent.

Run: `pytest -q tests/test_srf005.py`.