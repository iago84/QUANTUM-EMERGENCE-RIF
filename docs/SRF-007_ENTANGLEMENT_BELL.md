# SRF-007 — Entanglement, Bell Inequalities and No-Signalling

Status: standard-QM singlet benchmark oracle implemented; no RIF derivation completed.

## Objective
Reproduce quantum bipartite correlations, including Bell-inequality violations, while respecting operational no-signalling.

## Definitions
Specify parties A/B, settings x/y, outcomes a/b and P(a,b|x,y). State assumptions about measurement independence, locality/factorizability, determinism/stochasticity and contextuality.

## CHSH benchmark
\[
E(x,y)=\sum_{a,b\in\{-1,+1\}}abP(a,b|x,y),
\]
\[
S=E(0,0)+E(0,1)+E(1,0)-E(1,1).
\]
Standard local hidden-variable models satisfying Bell assumptions obey |S|≤2; quantum theory permits up to 2√2. Any violation must identify which assumption is relinquished.

## Implemented reference oracle
The finite-dimensional SRF-007 module uses the standard spin-singlet joint distribution for projective measurements along unit 3D directions:
\[
P(r,s|\mathbf a,\mathbf b)=\frac{1-rs\,\mathbf a\cdot\mathbf b}{4}.
\]
It computes correlations, CHSH values and the change in local marginals when remote measurement settings vary. This assumes the singlet state and standard quantum measurement probabilities. It is not a derivation of entanglement or no-signalling from RIF/H2.

## No-signalling
\[
\sum_bP(a,b|x,y)=P(a|x),\quad
\sum_aP(a,b|x,y)=P(b|y).
\]
These constrain observable marginals and do not imply absence of correlations.

## Work packages
Construct bipartite states; calculate joint/marginal distributions; reproduce CHSH settings; prove/test no-signalling; examine finite samples and detector noise; map predictions to explicit ontological assumptions.

## Exit criteria
Assumption ledger, quantitative CHSH results, no-signalling validation and comparison with Bell experiments. A Bell violation does not imply controllable superluminal communication.