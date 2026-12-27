from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_tabletop_pack_covers_all_injects_in_both_languages():
    document = (ROOT / "03-implementation/tabletop-exercise_en_fr.md").read_text(encoding="utf-8")
    english, french = document.split("## Français", maxsplit=1)
    for inject in ("I1", "I2", "I3", "I4", "I5", "I6"):
        assert inject in english
        assert inject in french


def test_tabletop_pack_requires_evidence_owned_decisions_and_recovery_gates():
    document = (ROOT / "03-implementation/tabletop-exercise_en_fr.md").read_text(encoding="utf-8")
    for term in (
        "Decision owner",
        "decision and rationale",
        "Recovery acceptance gates",
        "residual risk",
        "Responsable de décision",
        "Décision et justification",
        "Conditions d'acceptation du rétablissement",
        "risque résiduel",
    ):
        assert term.casefold() in document.casefold()


def test_tabletop_pack_does_not_claim_an_exercise_was_conducted():
    document = (ROOT / "03-implementation/tabletop-exercise_en_fr.md").read_text(encoding="utf-8")
    assert "has not been conducted with participants" in document
    assert "n'a pas été réalisé avec des participants" in document
