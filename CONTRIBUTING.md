# Contributing to RIF

## Principles
- Keep the distinction between hypothesis, derivation, simulation and empirical result explicit.
- Prefer the smallest falsifiable model over feature accumulation.
- Preserve negative results and failed tests.
- Do not claim physical emergence when the target structure is encoded in the input.
- Do not introduce external time into H2 models without declaring and justifying it.

## Before submitting changes
1. Read the research charter, method protocol and relevant SRF specification.
2. Add or update tests for every new mathematical behavior.
3. Record units, assumptions, parameters and parameter provenance.
4. Run pytest -q from repository root.
5. Update the research log, checklist and assumptions ledger.
6. State limitations and what the result does not establish.

## Documentation
Use the experiment template for substantial runs. Use evidence labels D0/P0/C0/M1/N1/E1/E2/X. References must be checked against primary sources before formal publication.

## Scope control
Do not add speculative claims to README as results. A new physical claim requires a derivation, observable and falsification criterion.