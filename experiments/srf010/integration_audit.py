"""Conservative cross-module dependency and prediction audit for RIF.

This module checks bookkeeping consistency. It does not evaluate whether a
physical hypothesis is true, derive physics, or promote benchmark code into
empirical evidence.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable, Mapping


class ClaimStatus(str, Enum):
    DEFINITION = "D0"
    POSTULATE = "P0"
    CONJECTURE = "C0"
    MATHEMATICAL_RESULT = "M1"
    NUMERICAL_RESULT = "N1"
    EMPIRICAL_COMPATIBILITY = "E1"
    INDEPENDENT_VALIDATION = "E2"
    REJECTED = "X"


@dataclass(frozen=True)
class Claim:
    claim_id: str
    description: str
    status: ClaimStatus
    dependencies: tuple[str, ...] = ()
    evidence: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.claim_id.strip():
            raise ValueError("claim_id cannot be empty")
        if not self.description.strip():
            raise ValueError("description cannot be empty")
        if len(set(self.dependencies)) != len(self.dependencies):
            raise ValueError(f"duplicate dependencies in {self.claim_id}")


@dataclass(frozen=True)
class PredictionSpec:
    """Minimum information needed for a discriminating physical prediction."""

    prediction_id: str
    observable: str = ""
    value_or_distribution: str = ""
    uncertainty: str = ""
    regime: str = ""
    standard_theory_expectation: str = ""
    discrimination_test: str = ""
    preregistered: bool = False

    def missing_fields(self) -> tuple[str, ...]:
        required = {
            "observable": self.observable,
            "value_or_distribution": self.value_or_distribution,
            "uncertainty": self.uncertainty,
            "regime": self.regime,
            "standard_theory_expectation": self.standard_theory_expectation,
            "discrimination_test": self.discrimination_test,
        }
        return tuple(name for name, value in required.items() if not value.strip())

    @property
    def is_discriminating_candidate(self) -> bool:
        return not self.missing_fields()


@dataclass(frozen=True)
class IntegrationReport:
    ordered_claim_ids: tuple[str, ...]
    missing_dependencies: tuple[tuple[str, str], ...]
    cycle_nodes: tuple[str, ...]
    prediction_gaps: Mapping[str, tuple[str, ...]]
    promotion_warnings: tuple[str, ...]

    @property
    def structurally_consistent(self) -> bool:
        return not self.missing_dependencies and not self.cycle_nodes

    @property
    def has_complete_prediction(self) -> bool:
        return any(not missing for missing in self.prediction_gaps.values())


def _topological_order(claims: Mapping[str, Claim]) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Return dependency-first order and nodes left over due to cycles."""
    indegree = {claim_id: 0 for claim_id in claims}
    dependents: dict[str, list[str]] = {claim_id: [] for claim_id in claims}
    for claim in claims.values():
        for dependency in claim.dependencies:
            if dependency in claims:
                indegree[claim.claim_id] += 1
                dependents[dependency].append(claim.claim_id)
    ready = sorted(key for key, degree in indegree.items() if degree == 0)
    order: list[str] = []
    while ready:
        current = ready.pop(0)
        order.append(current)
        for child in sorted(dependents[current]):
            indegree[child] -= 1
            if indegree[child] == 0:
                ready.append(child)
                ready.sort()
    cyclic = tuple(sorted(key for key, degree in indegree.items() if degree > 0))
    return tuple(order), cyclic


def audit_integration(
    claims: Iterable[Claim], predictions: Iterable[PredictionSpec] = ()
) -> IntegrationReport:
    """Audit dependency references, cycles and incomplete prediction specs.

    Numerical/benchmark claims are deliberately not auto-promoted. Claims at
    E1/E2 without explicit evidence references are flagged for human review.
    """
    claim_list = tuple(claims)
    by_id = {claim.claim_id: claim for claim in claim_list}
    if len(by_id) != len(claim_list):
        raise ValueError("claim_id values must be unique")

    missing = tuple(sorted(
        (claim.claim_id, dependency)
        for claim in claim_list
        for dependency in claim.dependencies
        if dependency not in by_id
    ))
    order, cycles = _topological_order(by_id)
    prediction_list = tuple(predictions)
    gaps = {
        prediction.prediction_id: prediction.missing_fields()
        for prediction in prediction_list
    }
    if len(gaps) != len(prediction_list):
        raise ValueError("prediction_id values must be unique")

    warnings = tuple(sorted(
        f"{claim.claim_id}: {claim.status.value} requires cited evidence for review"
        for claim in claim_list
        if claim.status in (ClaimStatus.EMPIRICAL_COMPATIBILITY, ClaimStatus.INDEPENDENT_VALIDATION)
        and not claim.evidence
    ))
    return IntegrationReport(order, missing, cycles, gaps, warnings)


def benchmark_claims() -> tuple[Claim, ...]:
    """Conservative default ledger for the present repository baseline."""
    return (
        Claim("H2a", "Reality admits a complete informational description", ClaimStatus.CONJECTURE),
        Claim("H2b", "Fundamental totality is static without external time", ClaimStatus.POSTULATE),
        Claim("H2c", "Internal relations support operational descriptions of change", ClaimStatus.CONJECTURE, ("H2a", "H2b", "SRF004")),
        Claim("H2d", "Effective spatial extent is unbounded", ClaimStatus.CONJECTURE, ("SRF003",)),
        Claim("H2e", "Informational extent is unbounded", ClaimStatus.CONJECTURE, ("H2a",)),
        Claim("H2f", "Electromagnetism emerges from relational information", ClaimStatus.CONJECTURE, ("SRF003", "SRF008", "SRF009")),
        Claim("SRF002", "Finite static scalar prototype", ClaimStatus.NUMERICAL_RESULT),
        Claim("SRF003", "Finite graph and spectral geometry prototype", ClaimStatus.NUMERICAL_RESULT, ("SRF002",)),
        Claim("SRF004", "Finite causal-order and relational-clock mathematics", ClaimStatus.MATHEMATICAL_RESULT),
        Claim("SRF005", "Algebraic symplectic-form checks", ClaimStatus.NUMERICAL_RESULT),
        Claim("SRF006", "Standard quantum mechanics benchmark oracle", ClaimStatus.NUMERICAL_RESULT),
        Claim("SRF007", "Standard singlet/CHSH benchmark oracle", ClaimStatus.NUMERICAL_RESULT, ("SRF006",)),
        Claim("SRF008", "Imposed compact-U(1) lattice gauge benchmark", ClaimStatus.NUMERICAL_RESULT),
        Claim("SRF009", "Imposed SR and weak-field GR benchmark", ClaimStatus.NUMERICAL_RESULT),
    )
