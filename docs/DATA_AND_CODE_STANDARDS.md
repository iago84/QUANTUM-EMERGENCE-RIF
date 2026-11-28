# Data, Code and Reproducibility Standards

## Directory conventions
- experiments/srfNNN/: source, local README, configuration and experiment notes.
- tests/: unit, property and regression tests.
- data/raw/: immutable external data with provenance and licence.
- data/processed/: derived data with scripts and checksums.
- results/: generated outputs; never hand-edit numerical results.
- research_log/: dated runs and decisions.

Large datasets should not be committed unless small, licensed and essential. Prefer acquisition scripts and stable source references.

## Code requirements
Pin or bound dependencies; document public functions; validate inputs; accept explicit random seeds; name tolerances; avoid hidden mutable global state; test normal, boundary and invalid inputs; ensure commands work from repository root.

## Result metadata
Record repository commit, experiment version, command, UTC timestamp, Python/dependency versions, seed, parameters, numerical backend and output checksum.

## Numerical reporting
Report units, precision, solver tolerances, convergence, residuals and uncertainty. For stochastic results report sample count, seed policy, distribution and confidence interval. For finite-size studies report every size and justify scaling windows.

## Security and integrity
Never commit secrets or private personal data. Verify licences. Treat external data and generated content as untrusted until checked.