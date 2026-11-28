# SRF-004 — Causal Order Without Fundamental Clock

Status: finite mathematical prototype implemented; physical clock emergence not established.

## Objective
Formalize event precedence and test whether internal subsystems can provide operational clock readings without assuming an external fundamental time parameter.

## Mathematical starting point
A causal candidate is (C, ≺), where ≺ is irreflexive and transitive. A finite Hasse diagram is a DAG of cover relations. A topological ordering is computational bookkeeping, not a physical clock. Precedence alone does not determine elapsed duration.

## Implemented components
- DAG validation, topological order, transitive closure and reduction.
- Longest-chain lengths and interval cardinality.
- RelationalClock: a distinguished chain of clock tick-events embedded in the causal set.
- reading_at(e): lower/upper bounds on ticks at or before event e.
- elapsed_ticks(a,b): lower/upper bounds on clock ticks in causal interval (a,b].
- TickCalibration: optional conversion to conventional units with explicit external calibration uncertainty.

## Why readings are intervals
A partial order can leave some clock ticks incomparable with a system event. Imposing a total order would add information not contained in the causal structure. The implementation therefore counts definitely preceding ticks for the lower bound and ticks not known to be in the future for the upper bound. Incomparable ticks widen the result. If the bounds coincide, the reading is exact relative to the chosen finite causal set and clock chain.

## Calibration boundary
A count of relational ticks is dimensionless. Mapping it to seconds requires empirical calibration against an operational standard. Such calibration is not derived by the model and must not be presented as emergence of SI time. Clock stability, drift, resolution and back-reaction remain open research topics.

## Validation
Reject cycles and self-relations; verify closure/reduction on hand-built examples; test clock-chain validity; compare reading bounds against every compatible linear extension for all labelled posets up to four nodes. Exhaustive finite checks establish correctness of the bound algorithm in the tested domain, not physical validity.

## Remaining work packages
- 004A: causal-order representation and validation — implemented.
- 004B: chains, intervals and order statistics — initial implementation.
- 004C: larger causal-set benchmarks and random-poset scaling — pending.
- 004D: relational clock subsystem — initial construction implemented.
- 004E: calibration, resolution, drift and uncertainty — calibration boundary specified; drift/noise models pending.
- 004F: coupling clock readings to independent system observables — pending.

## Exit criteria
A physically meaningful clock requires an internally generated, repeatable clock subsystem, stable correlations with system observables, a quantified resolution/uncertainty model and a clear account of calibration. Otherwise report a mathematical order-clock only, or a no-go result. No physical-time claim follows from DAG generation alone.
