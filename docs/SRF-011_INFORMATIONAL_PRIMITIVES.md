# SRF-011 — Informational primitives and relational substrate

Version: 0.1 · Status: candidate formalization / mathematical prototype

## Research question
What is the least structure required to describe a static totality using distinguishable elements and relations, and what can be constructed without adding an external time parameter?

## Candidate representations

| Candidate | Primitive data | Strength | Cost / risk |
|---|---|---|---|
| Relational structure | Carrier X and named relations R_i subset X^n | Minimal, explicit, arbitrary arity in the abstract | Under-determined until relation types/axioms are chosen |
| Category-like structure | Objects, morphisms, identities, composition | Composition and subsystem maps are explicit | May presuppose directional/compositional structure |
| Hypergraph/incidence structure | Vertices and hyperedges | Represents multi-way relations | No semantics or composition by itself |
| Operator algebra | Algebra of observables/operators and states | Possible route toward quantum structures | Risks importing quantum structure too early |

**Working choice:** typed relational structure as a neutral baseline, not an ontological conclusion. The current implementation is finite and binary only.

## Primitive and information
A finite relational structure is R=(X,{R_i}), with R_i subset X^n_i. X is a carrier of distinguishable elements; relation tuples are bookkeeping. Bijections preserving all relations define isomorphic presentations.

Information is provisionally operationalized only as distinguishability relative to a specified relation family or readout. This is not Shannon information, algorithmic complexity, thermodynamic entropy or quantum information; those require additional structures not supplied here. In/out-degree profiles are coarse signatures and do not establish full structural equivalence.

## Composition and subsystem
For binary relations R,S subset XxX, define R;S={(x,z) | exists y: xRy and ySz}. This operation is associative and has the diagonal identity relation. This is relational chaining, not time evolution.

For Y subset X, restriction is the induced structure on Y, retaining only tuples whose elements all lie in Y. It does not imply physical closure or independence.

## Observer candidate and circularity
A minimal static observer description is a selected subsystem plus a supplied readout map to outcome labels. The map partitions subsystem elements into equal-outcome classes. This is not consciousness, a measurement theory or a derivation of Born probabilities. Since the map is supplied externally, observer emergence remains unresolved.

A non-circular construction must derive subsystem, readout alternatives and stability from the total relational structure without encoding observer identity, measurement basis or clock as hidden inputs.

## Staticity
No external time variable occurs in the primitive structure or operations. This syntactic absence does not prove physical timelessness. Order is not duration; a physical clock still requires an internally derived readout, calibration and uncertainty model. SRF-011 does not yet derive the SRF-004 clock from its substrate.

## Axiom register
- A1: finite set-like carrier of distinct elements (definition).
- A2: each named binary relation is a subset of XxX (definition; current implementation).
- A3: bijective relabellings preserving relations represent the same abstract structure (representation principle).
- A4: existential relational composition (definition; associativity follows mathematically).
- A5: subsystem is induced restriction (definition).
- A6: observer view uses a supplied subsystem-to-outcome map (modelling postulate, not derived).
- A7: no external fundamental-time coordinate in the substrate (H2b postulate, unverified).

## Implemented checks
The experiments/srf011 module implements finite binary structures, endpoint validation, composition, restriction, explicit bijective relabelling, coarse degree profiles and readout partitions. Ten tests cover malformed structures, composition/associativity, restriction, relabelling and readout validation. Full suite: 81 passed locally.

## Limits and next falsification gates
1. Generalize to typed arbitrary-arity relations.
2. Define structural equivalence through automorphisms; compare with coarse profiles.
3. Test restriction/composition compatibility and subsystem gluing.
4. Represent causal order without equating every relation with precedence.
5. Derive a non-circular observer/readout construction or record a no-go.
6. Identify measurable observables with dimensions and independent calibration.
7. Derive SRF-003 through SRF-009 structures rather than importing them as benchmarks.

## Conclusion
SRF-011 provides a small testable vocabulary for finite relational structures. It does not establish that information is fundamental or that time, space, observers or physical laws emerge. Its result is a separation between relational mathematics, observer/readout assumptions and untested physical interpretation.
