# SRF-009 — Relativity and gravitational correspondence

## Purpose

Establish reproducible reference tests against special relativity and a controlled weak-field gravitational metric. SRF-009 is a benchmark layer: matching it is a prerequisite for a viable relativistic RIF model, not evidence that RIF has derived relativity or gravity.

## Conventions and benchmark equations

Use coordinates `x^mu=(ct,x,y,z)` and metric signature `(-,+,+,+)`:

- Minkowski metric: `eta = diag(-1,1,1,1)`.
- Interval: `ds^2 = dx^T eta dx`.
- Lorentz transformations: `Lambda^T eta Lambda = eta`.
- For a timelike displacement, `d tau = sqrt(-ds^2)/c`.
- A boost is parameterized by `beta=v/c`, with `|beta|<1`; the implementation supports arbitrary 3D boost directions.

The weak-field reference uses a static isotropic first-order metric:

`ds^2 = -(1 + 2 Phi/c^2)(c dt)^2 + (1 - 2 gamma_PPN Phi/c^2) d x_i d x_i`.

Here `Phi` is the Newtonian potential convention (negative near an attractive isolated mass), and `gamma_PPN` is an externally supplied parameter. For a static clock, `d tau/dt ~= 1 + Phi/c^2` to first order. The standard GR reference value is `gamma_PPN=1`; this code does not infer that value. The weak-field expansion requires `|Phi/c^2| << 1`; the prototype rejects `|Phi/c^2| > 1e-3` as a conservative validity guard.

## Implemented checks

- Minkowski signature and null interval.
- Arbitrary-direction boosts preserve the metric and have determinant +1.
- Four-interval invariance under boosts.
- Proper-time calculation for timelike intervals and rejection of null/spacelike intervals.
- Weak-field metric signature and first-order static-clock rate.
- Rejection of superluminal boosts and out-of-regime weak-field inputs.

## What this does not establish

No derivation is supplied for Lorentz invariance, the metric, spacetime dimension, causal cones, equivalence principle, Einstein equations, Schwarzschild geometry, gravitational radiation, PPN parameters or the coupling between matter and geometry. No observational data are fitted here. The weak-field metric is an imposed standard-GR ansatz, not a derived solution of RIF dynamics.

## RIF/H2 research obligations

A genuine emergence result would need, at minimum:

1. A defined relational state space and operational observables, without encoding Minkowski geometry in the input.
2. A derived causal structure and a demonstrated continuum limit with Lorentzian signature.
3. A derivation of the invariant speed and Lorentz transformations, including quantitative error/scaling bounds.
4. A dynamical law whose controlled limit reproduces the relevant gravitational field equations, or a clearly specified alternative.
5. Independent predictions that differ from standard SR/GR and can be falsified, plus comparison with existing constraints.
6. Null models and negative results, with reproducible seeds, parameters and environment metadata.

## Status and exit criteria

Status: **benchmark prototype only**. SRF-009 cannot be marked as a successful RIF correspondence until the obligations above are met. Software tests establish implementation consistency only.