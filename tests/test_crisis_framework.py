import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_bilingual_document_pairs_exist():
    stems = ("CRISIS_FRAMEWORK_ARCHITECTURE", "INCIDENT_TAXONOMY_AND_SCENARIO_CATALOGUE", "PLAYBOOK_STANDARD_AND_RESPONSE_LIBRARY", "EXECUTIVE_COMMAND_AND_COMMUNICATION", "SCENARIO_SPECIFIC_RESPONSE_PLAYBOOKS", "DASHBOARD_DATA_MODEL_AND_SECURITY", "IMPLEMENTATION_ROADMAP_AND_ACCEPTANCE", "READINESS_MATURITY_MODEL")
    for stem in stems:
        for lang in ("en", "fr"):
            path = ROOT / "docs" / f"{stem}.{lang}.md"
            assert path.is_file() and len(path.read_text(encoding="utf-8")) > 500


def test_taxonomy_and_playbooks_cover_twenty_categories():
    for lang in ("en", "fr"):
        taxonomy = (ROOT / "docs" / f"INCIDENT_TAXONOMY_AND_SCENARIO_CATALOGUE.{lang}.md").read_text(encoding="utf-8")
        playbook = (ROOT / "docs" / f"PLAYBOOK_STANDARD_AND_RESPONSE_LIBRARY.{lang}.md").read_text(encoding="utf-8")
        assert re.findall(r"\| C(\d{2}) \|", taxonomy) == [f"{n:02d}" for n in range(1, 21)]
        assert all(f"C{n:02d}" in playbook for n in range(1, 21))


def test_dashboard_is_local_and_catalogue_complete():
    page = (ROOT / "dashboard" / "index.html").read_text(encoding="utf-8")
    data = json.loads((ROOT / "dashboard" / "scenario-catalogue.json").read_text(encoding="utf-8"))
    assert "localStorage" in page and "Synthetic data only" in page
    assert "fetch(" not in page and "https://" not in page
    assert len(data) == 20 and [x["id"] for x in data] == [f"C{n:02d}" for n in range(1, 21)]


def test_new_documents_use_ascii_hyphens():
    paths = [p for p in (ROOT / "docs").glob("*.md") if any(k in p.name for k in ("CRISIS", "INCIDENT", "PLAYBOOK", "EXECUTIVE", "DASHBOARD", "IMPLEMENTATION", "MATURITY"))]
    forbidden = {chr(n) for n in (0x2010, 0x2011, 0x2012, 0x2013, 0x2014, 0x2212)}
    for path in paths:
        assert not any(c in path.read_text(encoding="utf-8") for c in forbidden), str(path)


def test_scenario_specific_playbooks_cover_all_twenty_categories():
    for lang in ("en", "fr"):
        content = (ROOT / "docs" / f"SCENARIO_SPECIFIC_RESPONSE_PLAYBOOKS.{lang}.md").read_text(encoding="utf-8")
        assert re.findall(r"\\| C(\\d{2}) ", content) == [f"{n:02d}" for n in range(1, 21)]
        assert "Recovery" in content or "Reprise" in content
