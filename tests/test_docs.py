import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "skills/unity-pixel-sensei"
TPL = SKILL / "assets/templates"


def test_audit_command_quotes_plugin_root():
    assert '"${CLAUDE_PLUGIN_ROOT}/skills/unity-pixel-sensei/scripts/audit_project.py"' in (REPO / "commands/sensei-audit.md").read_text()


def test_readme_id_mirrors_english_sections():
    text = (REPO / "README.id.md").read_text()
    for marker in ("| Versi |", "Unity 6.6: 2 error", "## Struktur repo"):
        assert marker in text, marker


def test_skill_redirects_out_of_scope_and_keeps_english_comments():
    text = (SKILL / "SKILL.md").read_text()
    assert "3D" in text and "HDRP" in text
    assert re.search(r"comments in English", text)


def test_version_matrix_dates_6_6_september():
    assert "6.6 | update (Sep 2026)" in (SKILL / "references/versions/version-matrix.md").read_text()


def test_templates_guard_inspector_references():
    assert "groundCheck == null" in (TPL / "PlayerController2D.cs").read_text()
    dm = (TPL / "DialogueManager.cs").read_text()
    assert "panel == null || advanceAction == null" in dm
    assert "if (IsOpen) return;" in dm and "if (typing != null) StopCoroutine(typing);" in dm
    assert "sr.sprite" in (TPL / "ParallaxLayer.cs").read_text() and "sr && sr.sprite" in (TPL / "ParallaxLayer.cs").read_text()


def test_player_template_backport_note_mentions_input_system_1_8():
    assert "Input System 1.8" in (TPL / "PlayerController2D.cs").read_text().splitlines()[0]
