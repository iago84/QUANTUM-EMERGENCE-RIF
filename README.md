# RIF — Quantum Emergence Project

**Relational Informational Framework (RIF)**  
Research programme: emergent quantum physics, relational geometry and unified physical correspondence.  
Documentation baseline: 0.6.1-dev · SRF-011 relational-primitives increment  
Status: exploratory research programme; no claim of experimentally validated new physics.

## Central hypothesis H2
Fundamental reality may be represented by an unbounded informational structure whose total configuration is static, while internal relations admit descriptions that observers interpret as change, motion and duration. Spatial and informational unboundedness are separate conjectures. Electromagnetic light is a possible emergent manifestation to be investigated, not identified by definition with information.

H2 is a hypothesis, not an established result. Its propositions are separated in `docs/ONTOLOGY_AND_H2.md`.

## Research sequence

| Work package | Subject | Repository status |
|---|---|---|
| SRF-002 | Static relational configurations | Finite scalar prototype |
| SRF-003 | Relational geometry | Graph/spectral prototype |
| SRF-004 | Causal order and operational clocks | Relational clock with ambiguity bounds and exhaustive small-poset validation |
| SRF-005 | Symplectic structure and action | 2-form checks and linear coordinate-covariance tests |
| SRF-006 | Quantum correspondence | Standard-QM benchmark oracle; RIF derivation pending |
| SRF-007 | Entanglement, Bell and no-signalling | Singlet benchmark oracle for CHSH and no-signalling; RIF derivation pending |
| SRF-008 | Electromagnetic emergence | Compact-U(1) lattice gauge oracle; Maxwell emergence pending |
| SRF-009 | Relativity and gravity | Minkowski/Lorentz and weak-field GR benchmark; RIF derivation pending |
| SRF-010 | Integration and predictions | Dependency/status/prediction audit implemented; unified dynamics and novel predictions pending |
| SRF-011 | Informational primitives | Finite relational substrate and observer-readout candidate; physical interpretation pending |

## Quick start

```bash
python -m pip install -r requirements.txt
python -m experiments.srf002.srf002 --sizes 32 64 128
python -m experiments.srf003.srf003 --sizes 32 64 128
pytest -q
```

## Scientific discipline
Every claim is labelled as definition, postulate, conjecture, mathematical derivation, numerical result, empirical compatibility, independent validation or rejected/no-go. Numerical tests validate implementations, not the physical truth of H2. SRF-006…009 currently contain standard-physics benchmark oracles, not RIF derivations.

See `docs/RESEARCH_METHOD.md`, `docs/EVIDENCE_AND_FALSIFICATION.md`  `docs/RESEARCH_ROADMAP.md` and `docs/SRF-011_INFORMATIONAL_PRIMITIVES.md`.