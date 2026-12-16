from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_gdpr_breach_notification_does_not_wait_for_confirmed_exfiltration():
    doc = (ROOT / "03-implementation/executive-briefing_en.md").read_text(encoding="utf-8")
    assert "without undue delay" in doc
    assert "public disclosure or proof of exfiltration is not a prerequisite" in doc


def test_backup_recoverability_and_ransom_decision_are_not_assumed():
    doc = (ROOT / "03-implementation/executive-briefing_en.md").read_text(encoding="utf-8")
    assert "availability is not yet proof of recoverability" in doc
    assert "default position is not to pay" in doc
