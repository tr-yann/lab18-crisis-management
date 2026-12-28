import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))
from crisis_assurance import RECOVERY_GATES, assess_exercise_record


DECISION = {
    "id": "DEC-001",
    "timestamp": "2026-12-28T10:15:00Z",
    "question": "Can the dispatch service be restored?",
    "evidence_references": ["evidence://restore-test-001"],
    "uncertainties": ["Supplier image integrity not yet independently verified"],
    "impact_assessment": "Two sites affected; no confirmed safety impact.",
    "decision": "Defer restoration pending clean-room validation",
    "rationale": "Integrity evidence is incomplete.",
    "decision_authority": "Incident commander under delegated authority",
    "action_owner": "Infrastructure lead",
    "deadline": "2026-12-28T12:00:00Z",
    "dependency": "Clean recovery image",
    "review_trigger": "Supplier provides verified image provenance",
    "approval_status": "APPROVED",
}


def _conducted_record():
    return {
        "exercise_status": "CONDUCTED",
        "exercise_id": "TABLETOP-2026-001",
        "facilitator": "Independent facilitator",
        "participants": [{"role": "CISO"}, {"role": "Operations"}],
        "started_at": "2026-12-28T09:00:00Z",
        "ended_at": "2026-12-28T10:30:00Z",
        "after_action_review_reference": "aar://TABLETOP-2026-001",
        "decisions": [DECISION],
        "recovery_gates": {
            gate: {"status": "PASS", "evidence_reference": f"evidence://{gate}", "owner": "Service owner"}
            for gate in RECOVERY_GATES
        },
    }


def test_design_only_is_never_mistaken_for_executed_exercise():
    result = assess_exercise_record({"exercise_status": "DESIGN_ONLY", "decisions": []})
    assert result["status"] == "DESIGN_ONLY_NOT_EXECUTED"
    assert "not evidence of participant performance" in result["statement"]


def test_complete_conducted_record_routes_to_executive_review_not_auto_acceptance():
    result = assess_exercise_record(_conducted_record())
    assert result["status"] == "READY_FOR_EXECUTIVE_REVIEW"
    assert result["recovery_gates_passed"] == 6
    assert "must separately accept recovery" in result["statement"]


def test_recovery_gate_not_tested_prevents_executive_readiness():
    record = _conducted_record()
    record["recovery_gates"]["clean_recovery_source"]["status"] = "NOT_TESTED"
    result = assess_exercise_record(record)
    assert result["status"] == "REQUIRES_REMEDIATION_OR_FURTHER_EVIDENCE"
    assert "clean_recovery_source" in result["gates_not_passed"]


def test_decision_without_evidence_owner_or_timezone_is_flagged():
    record = _conducted_record()
    record["decisions"][0]["evidence_references"] = []
    record["decisions"][0]["action_owner"] = ""
    record["decisions"][0]["timestamp"] = "2026-12-28T10:15:00"
    result = assess_exercise_record(record)
    assert any("EVIDENCE_REFERENCES" in gap for gap in result["gaps"])
    assert any("ACTION_OWNER" in gap for gap in result["gaps"])
    assert any("TIMESTAMP" in gap for gap in result["gaps"])


def test_duplicate_decision_ids_are_flagged():
    record = _conducted_record()
    record["decisions"].append({**DECISION})
    result = assess_exercise_record(record)
    assert any("DUPLICATE_ID" in gap for gap in result["gaps"])


def test_invalid_exercise_window_is_flagged():
    record = _conducted_record()
    record["ended_at"] = "2026-12-28T08:00:00Z"
    result = assess_exercise_record(record)
    assert "INVALID_EXERCISE_TIME_ORDER" in result["gaps"]


def test_missing_recovery_gate_evidence_is_flagged():
    record = _conducted_record()
    record["recovery_gates"]["people_and_process_safety"]["evidence_reference"] = ""
    result = assess_exercise_record(record)
    assert "RECOVERY_GATE_EVIDENCE_MISSING:people_and_process_safety" in result["gaps"]


def test_unknown_exercise_status_is_rejected():
    with pytest.raises(ValueError, match="exercise_status"):
        assess_exercise_record({"exercise_status": "COMPLETED"})
