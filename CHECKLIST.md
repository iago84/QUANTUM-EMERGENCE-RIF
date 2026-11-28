# RIF Research Checklist — 0.6.1-dev

## Documentation
- [x] H2 split into independently testable subclaims.
- [x] Spatial and informational unboundedness separated.
- [x] Static totality distinguished from relational order and duration.
- [x] Light/information correspondence explicitly un-derived.
- [x] Research method, glossary, evidence governance and data standards.
- [x] SRF-002…SRF-010 specifications and exit criteria.
- [x] Assumptions ledger, experiment template and validation matrix.
- [x] Roadmap, decision records, bibliography and contribution guide.

## Code and validation
- [x] SRF-011 finite relational carrier and named binary relations.
- [x] SRF-011 relation composition, induced restriction and explicit bijective relabelling.
- [x] SRF-011 static observer/readout candidate; readout remains supplied input.
- [x] SRF-011 axiom register and circularity/limitations documented.
- [x] SRF-002 finite scalar prototype.
- [x] SRF-003 graph geometry/spectral prototype.
- [x] SRF-004 DAG and relational clock with ambiguity bounds.
- [x] SRF-004 exhaustive linear-extension comparison for labelled posets up to four nodes (5,196 assertions).
- [x] SRF-005 2-form algebra, linear coordinate pullback and symplectic-map checks.
- [x] SRF-006 standard-QM reference benchmarks: normalization, Born probabilities, two-path interference intensities and unitarity.
- [x] SRF-007 standard-QM singlet oracle: joint probabilities, CHSH and no-signalling checks.
- [x] SRF-008 compact-U(1) lattice gauge oracle: gauge transformations, plaquette invariance and Wilson action.
- [x] SRF-009 special-relativity oracle: Minkowski interval, arbitrary Lorentz boosts, invariance and proper time.
- [x] SRF-009 weak-field GR reference metric and static-clock-rate approximation (PPN gamma explicitly supplied).
- [x] Local complete test suite: 63 passed.
- [x] GitHub Actions run 71: 63 passed on Python 3.12 / NumPy 2.5.5.
- [ ] Add larger random-poset and causal-set benchmarks.
- [ ] Model clock drift, noise, finite resolution and back-reaction.
- [ ] Couple internal clock readings to independent system observables.
- [ ] Validate SRF-003 spectral-dimension estimator against analytic graph families.
- [ ] Add nonlinear symplectic coordinate transformations and conditioning tests.
- [ ] Derive symplectic structure from relational primitives, or document no-go.
- [ ] Derive quantum and Bell rules from RIF primitives; benchmark oracles alone are not derivations.
- [ ] Add finite-sample/detector-noise Bell simulations.
- [ ] Derive U(1) gauge structure and Maxwell continuum limit from RIF.
- [ ] Add 3+1D lattice, Lorentzian dynamics, wave and polarization benchmarks.
- [ ] Derive Lorentzian signature, invariant speed and Lorentz transformations from RIF primitives.
- [ ] Derive gravitational dynamics/field equations or document a no-go; compare independent predictions with observational bounds.
- [ ] Add reproducible experiment metadata output.\n- [ ] Define a single relational state space and common dynamical/constraint formulation across SRF-002…009.\n- [ ] Audit dimensional constants, free parameters, degeneracies and empirical bounds.\n- [ ] Derive and preregister an independently testable RIF-specific quantitative prediction.

## Scientific gates
- [ ] Generalize SRF-011 from binary to typed arbitrary-arity relations.
- [ ] Define automorphism-based structural equivalence and quantify coarse-graining loss.
- [ ] Test subsystem restriction and composition/gluing compatibility.
- [ ] Derive observer/readout structure without supplying it externally, or record a no-go.
- [ ] Operational definition and measure for information.
- [ ] Observer and operational clock construction derived from internal model.
- [ ] Geometry reconstruction without target geometry encoded in inputs.
- [ ] Controlled continuum/scaling limits.
- [ ] Symplectic structure/action derivation or no-go.
- [ ] Quantum probability/interference derivation or no-go.
- [ ] Bell/CHSH and no-signalling derivation or no-go.
- [ ] Maxwell/gauge correspondence.
- [ ] Lorentzian/gravitational correspondence.
- [ ] Novel quantitative prediction and independent test.

## Release discipline
- [ ] Every claim has D0/P0/C0/M1/N1/E1/E2/X status.
- [ ] Experiments record parameters, seed, environment and limitations.
- [ ] Negative results are preserved.
- [ ] Tests pass on a clean environment.
- [ ] README, roadmap, log and version updated together.