# SRF-003 — Emergent Relational Geometry

Status: prototype implemented; exploratory numerical study. Evidence: D0/N1 only.

## Question
Can geometric observables be reconstructed from relational data without supplying target coordinates to the reconstruction algorithm, and when is that reconstruction identifiable and stable?

## Graph families
1. Cycles: one-dimensional baseline.
2. Finite square/cubic lattices: known-dimensional controls.
3. Random geometric graphs: coordinates generate edges; positive control, not emergence from a non-geometric substrate.
4. Erdős–Rényi graphs: topology without embedded geometric construction.
5. Small-world graphs: controlled shortcut perturbations.
6. Degree-preserving rewired graphs: compare geometry-sensitive observables.

## Observables
Shortest-path distance; diffusion kernel and return probability; spectral density; spectral diffusion distance; scale-dependent spectral dimension; robustness to relabelling, deletion, weight noise and rewiring.

## Protocol
Generate families with recorded parameters/seeds; hide coordinates from reconstruction except positive controls; compute graph-only observables; compare with generating dimension only after reconstruction; repeat over sizes and seeds; compare null models; report confidence intervals and finite-size effects.

## Acceptance
Symmetric positive-semidefinite Laplacian for undirected nonnegative weights; symmetric nonnegative distances with zero diagonal; relabelling invariance; stable diffusion kernel; declared spectral-dimension fit window and residuals; robustness across sizes and seeds.

## Anti-circularity
Random geometric graphs already encode geometry in edge construction. Recovering it tests retention/reconstruction, not emergence from nothing.

## Exit criteria
Robust pipeline, identifiability limits, null-model comparison, finite-size analysis and independent reproduction. No automatic claim of physical spacetime.