# SRF-005 Prototype — Symplectic Algebra Checks

Checks skew-symmetry and non-degeneracy of finite-dimensional candidate 2-form matrices, closure from supplied derivatives, pullback under invertible linear coordinate changes and preservation under symplectic transformations.

For x = J y, the pulled-back constant 2-form is Ω' = Jᵀ Ω J. A symplectic transformation additionally satisfies Jᵀ Ω J = Ω. These checks validate supplied mathematical objects; they do not derive the 2-form, phase space or action scale from RIF. Numerical rank is tolerance-dependent.

Run: `pytest -q tests/test_srf005.py`.
