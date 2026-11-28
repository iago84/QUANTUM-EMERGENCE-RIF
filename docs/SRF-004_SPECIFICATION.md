# SRF-004 — Causal Order Without Fundamental Clock

Status: research specification; prototype pending.

## Objective
Formalize event precedence and test whether internal subsystems can provide operational clock readings without an external fundamental time parameter.

## Mathematical starting point
A causal candidate is (C,≺), with ≺ irreflexive and transitive. A finite Hasse diagram is a DAG of cover relations. A topological ordering is computational bookkeeping, not a physical clock.

## Work packages
- 004A: DAG generation, validation, transitive closure and reduction.
- 004B: chains, antichains, intervals and longest-chain statistics.
- 004C: compare with known finite causal-set benchmarks.
- 004D: define an internal clock subsystem and observable.
- 004E: define calibration, resolution, drift and uncertainty.
- 004F: test system observables conditioned on clock readings.

## Clock requirements
Specify clock states, ordering observable, repeatable correlation with system events, calibration, resolution, uncertainty and clock-comparison method. Do not assume periodicity if it is the target to be explained.

## Validation
Reject cycles; verify irreflexivity/transitivity; compare closure/reduction against hand-built cases; distinguish chain length from duration; test clock stability under perturbations.

## Exit criteria
Formal causal order plus an operational clock construction, or a documented no-go result. DAG generation alone is not emergent time.