# SRF-010 — Integration audit utilities

This module checks research bookkeeping across the RIF work packages. It validates unique claim identifiers, dependency references, dependency cycles, and the completeness of prediction specifications. It also flags E1/E2 claims that lack evidence references.

It does not prove physical consistency, derive a unified theory, promote numerical benchmarks to empirical evidence, or generate predictions. The default ledger deliberately marks H2 as conjecture/postulate and SRF-002…009 as numerical benchmark results.

Run:

```bash
python -m pytest -q tests/test_srf010.py
python -m pytest -q
```

See `docs/SRF-010_UNIFICATION_AND_PREDICTIONS.md` for the cross-module gap analysis and exit decision.