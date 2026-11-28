# Mathematical Foundations — RIF

These are candidate tools and notation, not a completed fundamental theory.

## Relational representation
A finite candidate is \(\mathfrak R=(V,\mathcal R,\mu,\Phi,\mathcal C)\): elements, relations, optional weights/measures, state labels and constraints. Graphs are only one specialization; hypergraphs, categories, causal sets, operator algebras and continuous structures remain possible.

## Weighted graph specialization
For symmetric nonnegative adjacency \(W\), degree matrix \(D\) and Laplacian \(L=D-W\):
\[
L=L^\top,\qquad x^\top Lx=\frac12\sum_{ij}W_{ij}(x_i-x_j)^2\geq0.
\]
These are graph-theoretic facts, not physical claims.

## Static scalar toy functional
\[
\mathcal F[\Phi]=\frac12\Phi^\top L\Phi+\frac g4\sum_i(\Phi_i^2-v^2)^2-J^\top\Phi.
\]
Stationarity gives \(L\Phi+g\Phi\odot(\Phi^2-v^2)-J=0\). This functional is chosen for exploration, not derived from H2. Without units and a measurement map, its variables are mathematical parameters, not physical information.

## Diffusion and spectral dimension
\[
K(\tau)=e^{-\tau L},\quad P(\tau)=|V|^{-1}\mathrm{Tr}K(\tau),\quad
d_s(\tau)=-2\frac{d\log P}{d\log\tau}.
\]
Finite-size effects, Laplacian normalization and fitting windows matter. Every estimate must report the fitting interval, estimator, residuals and uncertainty.

## Causal order
A strict partial order is irreflexive and transitive; incomparability is allowed. A finite Hasse diagram is a DAG of cover relations. Order defines precedence, not duration.

## Symplectic structure
A symplectic manifold \((M,\omega)\) has a closed, non-degenerate 2-form: \(d\omega=0\) and \(\omega^n\ne0\). RIF must derive this structure or label it as an added postulate.

## Action scale
\([S]=ML^2T^{-1}\). A dimensionless graph cannot determine physical action without independently justified dimensional structure. Fitting a coefficient to h is not deriving h.

## Quantum and continuum correspondence
Hilbert spaces, inner products, unitarity, observables and Born probabilities do not follow from relational notation alone. A continuum claim requires controlled scaling, convergence of observables/operators, topology and metric signature. Never equate graph size, iteration index or diffusion parameter with physical length or time without derivation.