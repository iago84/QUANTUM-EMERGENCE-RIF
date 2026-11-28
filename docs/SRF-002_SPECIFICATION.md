# SRF-002 — Static Relational Configuration

Status: finite numerical prototype; toy model only. Evidence: D0/N1 for implementation checks, no physical validation.

## Objective
Study stationary scalar configurations on finite relational structures as a computational testbed for H2. This does not establish that the universe is a graph or that the scalar is physical information.

## Representation
Finite weighted undirected graph G=(V,E,W), graph Laplacian L=D-W and real scalar assignment Phi:V→R.

## Exploratory functional
\[
F[\Phi]=\frac12\Phi^T L\Phi+\frac g4\sum_i(\Phi_i^2-v^2)^2-J^T\Phi.
\]
Stationary points solve the gradient equation. Non-convexity means initialization and local minima must be considered.

## Questions
Existence and stability of stationary solutions; sensitivity to initialization, graph size, topology, source placement and parameters; separation of graph invariants from representation artifacts.

## Controls
Zero/nonzero source; multiple initial states; multiple sizes and topologies; gradient norm and solver status; finite-size scaling; parameter sensitivity; alternative solvers.

## Limitations
Phi is not yet a defined information measure. The functional is selected, not derived from H2. Numerical stationarity does not prove physical staticity. Optimizer iterations are not physical time.

## Exit criteria
Reproducible mathematical baseline with sensitivity analysis and clear separation of generic results from graph/functional artifacts.