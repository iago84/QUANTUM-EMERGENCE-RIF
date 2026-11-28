import pytest

from experiments.srf010.integration_audit import (
    Claim, ClaimStatus, PredictionSpec, audit_integration, benchmark_claims,
)


def test_default_claim_ledger_is_dependency_consistent_and_acyclic():
    report = audit_integration(benchmark_claims())
    assert report.structurally_consistent
    assert report.missing_dependencies == ()
    assert report.cycle_nodes == ()
    assert report.ordered_claim_ids.index("SRF002") < report.ordered_claim_ids.index("SRF003")


def test_dependency_order_places_prerequisites_before_dependents():
    claims = [
        Claim("C", "third", ClaimStatus.CONJECTURE, ("B",)),
        Claim("A", "first", ClaimStatus.DEFINITION),
        Claim("B", "second", ClaimStatus.MATHEMATICAL_RESULT, ("A",)),
    ]
    order = audit_integration(claims).ordered_claim_ids
    assert order.index("A") < order.index("B") < order.index("C")


def test_missing_dependency_is_reported_without_silent_repair():
    report = audit_integration([Claim("A", "claim", ClaimStatus.CONJECTURE, ("UNKNOWN",))])
    assert not report.structurally_consistent
    assert report.missing_dependencies == (("A", "UNKNOWN"),)


def test_dependency_cycle_is_detected():
    report = audit_integration([
        Claim("A", "first", ClaimStatus.CONJECTURE, ("B",)),
        Claim("B", "second", ClaimStatus.CONJECTURE, ("A",)),
    ])
    assert report.cycle_nodes == ("A", "B")
    assert not report.structurally_consistent


def test_prediction_spec_requires_all_discriminating_fields():
    prediction = PredictionSpec("P-001", observable="clock-rate difference")
    report = audit_integration([], [prediction])
    assert not report.has_complete_prediction
    assert set(report.prediction_gaps["P-001"]) == {
        "value_or_distribution", "uncertainty", "regime",
        "standard_theory_expectation", "discrimination_test",
    }


def test_complete_prediction_is_only_a_candidate_not_empirical_evidence():
    prediction = PredictionSpec(
        "P-002", observable="dimensionless ratio", value_or_distribution="0.01 +/- 0.001",
        uncertainty="1 sigma statistical plus systematic budget", regime="specified low-energy regime",
        standard_theory_expectation="0 within stated uncertainty",
        discrimination_test="blind preregistered comparison against calibrated null model",
        preregistered=True,
    )
    report = audit_integration([], [prediction])
    assert report.has_complete_prediction
    assert report.prediction_gaps["P-002"] == ()


def test_e1_and_e2_claims_without_evidence_are_flagged():
    report = audit_integration([
        Claim("E1", "compatibility", ClaimStatus.EMPIRICAL_COMPATIBILITY),
        Claim("E2", "replication", ClaimStatus.INDEPENDENT_VALIDATION),
    ])
    assert len(report.promotion_warnings) == 2


def test_duplicate_claims_and_prediction_ids_are_rejected():
    claim = Claim("A", "claim", ClaimStatus.DEFINITION)
    with pytest.raises(ValueError):
        audit_integration([claim, claim])
    prediction = PredictionSpec("P")
    with pytest.raises(ValueError):
        audit_integration([], [prediction, prediction])
