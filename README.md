# RIF — Quantum Emergence Project

**Relational Informational Framework (RIF)**  
Research programme: emergent quantum physics, relational geometry and unified physical correspondence.  
Documentation baseline: 0.5.0 · SRF-004 clock-model increment  
Status: exploratory research programme; no claim of experimentally validated new physics.

## Central hypothesis H2
Fundamental reality may be represented by an unbounded informational structure whose total configuration is static, while internal relations admit descriptions that observers interpret as change, motion and duration. Spatial and informational unboundedness are separate conjectures. Electromagnetic light is a possible emergent manifestation to be investigated, not identified by definition with information.

H2 is a hypothesis, not an established result. Its propositions are separated in docs/ONTOLOGY_AND_H2.md.

## Research sequence

| Work package | Subject | Repository status |
|---|---|---|
| SRF-002 | Static relational configurations | Finite scalar prototype |
| SRF-003 | Relational geometry | Graph/spectral prototype |
| SRF-004 | Causal order and operational clocks | DAG utilities, relational clock with ambiguity bounds, exhaustive small-poset validation |
| SRF-005 | Symplectic structure and action | Finite-dimensional 2-form checks |
| SRF-006 | Quantum correspondence | Research specification |
| SRF-007 | Entanglement, Bell and no-signalling | Research specification |
| SRF-008 | Electromagnetic emergence | Research specification |
| SRF-009 | Relativity and gravity | Research specification |
| SRF-010 | Integration and predictions | Research specification |

## Quick start

```bash
python -m pip install -r requirements.txt
python -m experiments.srf002.srf002 --sizes 32 64 128
python -m experiments.srf003.srf003 --sizes 32 64 128
pytest -q
```

## Repository map
- docs/: ontology, mathematics, research method, glossary, assumptions ledger, validation matrix, SRF specifications and roadmap.
- experiments/: numerical prototypes SRF-002…SRF-005.
- tests/: automated mathematical and numerical checks.
- references/: starting bibliography.
- research_log/: dated decisions and experiment outcomes.
- .github/workflows/: automated pytest workflow.

## Scientific discipline
Every claim is labelled as definition, postulate, conjecture, mathematical derivation, numerical result, empirical compatibility, independent validation or rejected/no-go. A graph simulation does not establish that the universe is a graph, that physical time is unreal, that light is information, or that Planck's constant emerges.

See docs/RESEARCH_METHOD.md, docs/EVIDENCE_AND_FALSIFICATION.md and docs/RESEARCH_ROADMAP.md. Reproducibility and explicit no-go results are first-class outputs.