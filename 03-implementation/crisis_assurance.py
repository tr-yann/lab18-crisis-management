"""Validate crisis tabletop decision records and recovery acceptance evidence.

The validator assesses record completeness only. It cannot declare a real
incident recovered or certify crisis-management capability.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any

DECISION_FIELDS = (
    "question", "evidence_references", "uncertainties", "impact_assessment",
    "decision", "rationale", "decision_authority", "action_owner",
    "deadline", "dependency", "review_trigger", "approval_status",
)
RECOVERY_GATES = (
    "people_and_process_safety",
    "clean_recovery_source",
    "identity_configuration_data_integrity",
    "original_access_path_contained",
    "service_owner_acceptance",
    "residual_risk_approved",
)


def _valid_timestamp(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def assess_exercise_record(record: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(record, dict):
        raise ValueError("record must be an object.")
    status = record.get("exercise_status")
    if not isinstance(status, str) or status not in {"DESIGN_ONLY", "CONDUCTED"}:
        raise ValueError("exercise_status must be DESIGN_ONLY or CONDUCTED.")
    gaps: list[str] = []
    decisions = record.get("decisions", [])
    if not isinstance(decisions, list):
        raise ValueError("decisions must be a list.")
    decision_ids: set[str] = set()
    if status == "CONDUCTED" and not decisions:
        gaps.append("NO_DECISION_RECORDS")
    for index, decision in enumerate(decisions):
        prefix = f"decisions[{index}]"
        if not isinstance(decision, dict):
            gaps.append(f"{prefix}:NOT_AN_OBJECT")
            continue
        decision_id = decision.get("id")
        if not isinstance(decision_id, str) or not decision_id.strip() or decision_id in decision_ids:
            gaps.append(f"{prefix}:INVALID_OR_DUPLICATE_ID")
        else:
            decision_ids.add(decision_id)
        if not _valid_timestamp(decision.get("timestamp")):
            gaps.append(f"{prefix}:INVALID_TIMESTAMP_OR_TIMEZONE")
        for field in DECISION_FIELDS:
            value = decision.get(field)
            if field == "evidence_references":
                valid = isinstance(value, list) and bool(value) and all(isinstance(item, str) and item.strip() for item in value)
            elif field == "uncertainties":
                valid = isinstance(value, list) and all(isinstance(item, str) for item in value)
            elif field == "deadline":
                valid = _valid_timestamp(value)
            elif field == "approval_status":
                valid = isinstance(value, str) and value in {"APPROVED", "PENDING", "REJECTED"}
            else:
                valid = isinstance(value, str) and bool(value.strip())
            if not valid:
                gaps.append(f"{prefix}:MISSING_OR_INVALID_{field.upper()}")

    if status == "DESIGN_ONLY":
        return {
            "status": "DESIGN_ONLY_NOT_EXECUTED",
            "decision_count": len(decisions),
            "recovery_gates_passed": 0,
            "gaps": gaps,
            "statement": "A designed exercise pack is not evidence of participant performance or operational recovery.",
        }

    if not isinstance(record.get("exercise_id"), str) or not record["exercise_id"].strip():
        gaps.append("MISSING_EXERCISE_ID")
    if not isinstance(record.get("facilitator"), str) or not record["facilitator"].strip():
        gaps.append("MISSING_FACILITATOR")
    if not isinstance(record.get("participants"), list) or not record["participants"]:
        gaps.append("MISSING_PARTICIPANTS")
    if not _valid_timestamp(record.get("started_at")) or not _valid_timestamp(record.get("ended_at")):
        gaps.append("INVALID_EXERCISE_TIME_WINDOW")
    elif datetime.fromisoformat(record["ended_at"].replace("Z", "+00:00")) <= datetime.fromisoformat(record["started_at"].replace("Z", "+00:00")):
        gaps.append("INVALID_EXERCISE_TIME_ORDER")
    if not isinstance(record.get("after_action_review_reference"), str) or not record["after_action_review_reference"].strip():
        gaps.append("MISSING_AFTER_ACTION_REVIEW_REFERENCE")

    gates = record.get("recovery_gates")
    if not isinstance(gates, dict):
        gates = {}
        gaps.append("MISSING_RECOVERY_GATES")
    passed = 0
    failed_or_unproven = []
    for gate in RECOVERY_GATES:
        item = gates.get(gate)
        if not isinstance(item, dict):
            gaps.append(f"RECOVERY_GATE_MISSING:{gate}")
            failed_or_unproven.append(gate)
            continue
        if not isinstance(item.get("status"), str) or item.get("status") not in {"PASS", "FAIL", "NOT_TESTED"}:
            gaps.append(f"RECOVERY_GATE_INVALID_STATUS:{gate}")
            failed_or_unproven.append(gate)
        elif item["status"] == "PASS":
            passed += 1
        else:
            failed_or_unproven.append(gate)
        if not isinstance(item.get("evidence_reference"), str) or not item["evidence_reference"].strip():
            gaps.append(f"RECOVERY_GATE_EVIDENCE_MISSING:{gate}")
        if not isinstance(item.get("owner"), str) or not item["owner"].strip():
            gaps.append(f"RECOVERY_GATE_OWNER_MISSING:{gate}")

    if gaps or failed_or_unproven:
        result_status = "REQUIRES_REMEDIATION_OR_FURTHER_EVIDENCE"
    else:
        result_status = "READY_FOR_EXECUTIVE_REVIEW"
    return {
        "status": result_status,
        "decision_count": len(decisions),
        "recovery_gates_passed": passed,
        "recovery_gates_total": len(RECOVERY_GATES),
        "gates_not_passed": failed_or_unproven,
        "gaps": gaps,
        "statement": "This validator checks record completeness only; executive/service-owner authority must separately accept recovery.",
    }
