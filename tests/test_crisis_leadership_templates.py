from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAIRED_DOCUMENTS = (
    "docs/CRISIS_LEADERSHIP_CAPABILITY_PATHWAY",
    "07-templates/SITUATION_REPORT_TEMPLATE",
    "07-templates/DECISION_RECORD_TEMPLATE",
    "07-templates/CORRECTIVE_ACTION_AND_MONITORING_TEMPLATE",
    "07-templates/AFTER_ACTION_REVIEW_TEMPLATE",
)


def test_crisis_leadership_documents_are_available_in_both_languages():
    for stem in PAIRED_DOCUMENTS:
        assert (ROOT / f"{stem}.en.md").is_file()
        assert (ROOT / f"{stem}.fr.md").is_file()


def test_readme_links_to_the_crisis_leadership_work_products():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "CRISIS_LEADERSHIP_CAPABILITY_PATHWAY.en.md" in readme
    assert "SITUATION_REPORT_TEMPLATE.en.md" in readme
    assert "DECISION_RECORD_TEMPLATE.en.md" in readme
    assert "CORRECTIVE_ACTION_AND_MONITORING_TEMPLATE.en.md" in readme
    assert "AFTER_ACTION_REVIEW_TEMPLATE.en.md" in readme


def test_decision_template_matches_the_assurance_validator_contract():
    template = (ROOT / "07-templates/DECISION_RECORD_TEMPLATE.en.md").read_text(encoding="utf-8")
    required_fields = (
        "id:", "timestamp:", "question:", "evidence_references:", "uncertainties:",
        "impact_assessment:", "decision:", "rationale:", "decision_authority:",
        "action_owner:", "deadline:", "dependency:", "review_trigger:", "approval_status:",
    )
    for field in required_fields:
        assert field in template


def test_situation_reporting_and_monitoring_templates_cover_operational_handover():
    sitrep = (ROOT / "07-templates/SITUATION_REPORT_TEMPLATE.en.md").read_text(encoding="utf-8")
    action_register = (ROOT / "07-templates/CORRECTIVE_ACTION_AND_MONITORING_TEMPLATE.en.md").read_text(encoding="utf-8")
    assert "Verified, Unverified, Unknown" in sitrep
    assert "Next update due" in sitrep
    assert "Monitoring signal" in action_register
    assert "Monitoring owner" in action_register
    assert "Retest" in action_register


def test_new_crisis_leadership_documents_use_standard_hyphens_only():
    for stem in PAIRED_DOCUMENTS:
        for language in ("en", "fr"):
            content = (ROOT / f"{stem}.{language}.md").read_text(encoding="utf-8")
            assert not any(character in content for character in ("\u2012", "\u2013", "\u2014", "\u2212"))
