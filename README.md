# RIF — Quantum Emergence Project

**Relational Informational Framework (RIF)**  
Research programme: emergent quantum physics, relational geometry and unified physical correspondence.  
Baseline: `0.3.0` · Documentation expansion: `0.4.0`  
Status: exploratory research programme; no claim of experimentally validated new physics.

## Central hypothesis H2

Fundamental reality may be represented by an unbounded informational structure whose total configuration is static, while internal relations admit descriptions that observers interpret as change, motion and duration. Spatial and informational unboundedness are separate conjectures. Electromagnetic light is a possible emergent manifestation to be investigated, not identified by definition with information.

H2 is a hypothesis, not an established result. The repository is designed to expose assumptions, derive consequences, test numerical models and record failure.

## Current research decisions

| Topic | Working position | Status |
|---|---|---|
| Fundamental substrate | Unknown; no graph/field/particle/spacetime ontology imposed | Open |
| Total configuration | Static under H2 | Postulate P0 |
| Internal relations | Candidate basis for effective change and geometry | Research question |
| Time | No external fundamental clock assumed | Postulate P0 |
| Infinite extent | Spatial and informational unboundedness treated separately | Conjecture |
| Light | Possible emergent informational/electromagnetic phenomenon | Un-derived |
| Determinism | Open | Un-decided |
| Quantum, relativity, gravity | Required correspondence targets | Not yet derived |

## Repository map

- `docs/`: ontology, mathematics, protocols, specifications SRF-002…SRF-010, glossary and validation standards.
- `experiments/`: executable prototypes and experiment notes.
- `tests/`: automated consistency and regression tests.
- `references/`: primary literature and reading map.
- `research_log/`: dated decisions, experiment outcomes and unresolved issues.

## Quick start

```bash
python -m pip install -r requirements.txt
python experiments/srf002/srf002.py
python experiments/srf003/srf003.py --sizes 32 64 128 256
pytest -q
```

## Research sequence

1. SRF-002 — static relational configurations and consistency functional.
2. SRF-003 — reconstruction and characterization of relational geometry.
3. SRF-004 — causal order and operational clocks without fundamental time.
4. SRF-005 — symplectic structure and action scale.
5. SRF-006 — quantum correspondence and probability rule.
6. SRF-007 — entanglement, Bell inequalities and no-signalling.
7. SRF-008 — electromagnetic/gauge emergence.
8. SRF-009 — Lorentzian geometry and gravity.
9. SRF-010 — integration, predictions and independent validation.

## Scientific discipline

Every statement must be labelled as definition, postulate, mathematical derivation, numerical result, empirical compatibility or independent validation. A graph simulation does not establish that the universe is a graph, that physical time is unreal, that light is information, or that Planck's constant emerges.

See `docs/RESEARCH_METHOD.md`, `docs/EVIDENCE_AND_FALSIFICATION.md` and `docs/RESEARCH_ROADMAP.md` before adding claims. Reproducibility and explicit no-go results are first-class outputs.
