import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate import validate_repo  # noqa: E402

NAME = "unity-pixel-sensei"


def make_repo(root: Path, name=NAME, body="See references/a.md.\n", mp_name=NAME):
    skill = root / "skills" / name
    (skill / "references").mkdir(parents=True)
    (skill / "references" / "a.md").write_text("# A\n")
    (skill / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Unity tutor.\n---\n{body}")
    (root / ".claude-plugin").mkdir()
    (root / ".claude-plugin" / "plugin.json").write_text(json.dumps({"name": NAME}))
    (root / ".claude-plugin" / "marketplace.json").write_text(json.dumps(
        {"name": NAME, "owner": {"name": "Albatany"}, "plugins": [{"name": mp_name, "source": "."}]}))
    (root / "plugin.json").write_text(json.dumps(
        {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "name": NAME}))
    return root


def test_ok_repo_has_no_errors(tmp_path):
    assert validate_repo(make_repo(tmp_path)) == []


def test_bad_name_reported(tmp_path):
    errors = validate_repo(make_repo(tmp_path, name="Unity_Sensei"))
    assert any("kebab-case" in e for e in errors)


def test_missing_reference_reported(tmp_path):
    errors = validate_repo(make_repo(tmp_path, body="Open references/nope.md\n"))
    assert any("nope.md" in e for e in errors)


def test_manifest_name_mismatch_reported(tmp_path):
    errors = validate_repo(make_repo(tmp_path, mp_name="other"))
    assert any("mismatch" in e for e in errors)


def test_skill_md_over_500_lines_reported(tmp_path):
    errors = validate_repo(make_repo(tmp_path, body="x\n" * 501))
    assert any("500" in e for e in errors)


def test_extra_skill_md_reported(tmp_path):
    repo = make_repo(tmp_path)
    (repo / "skills" / NAME / "references" / "SKILL.md").write_text("x")
    assert any("one SKILL.md" in e for e in validate_repo(repo))


def test_broken_readme_link_reported(tmp_path):
    repo = make_repo(tmp_path)
    (repo / "README.md").write_text("[guide](docs/missing.md) [web](https://x.y)\n")
    errors = validate_repo(repo)
    assert any("docs/missing.md" in e for e in errors)
    assert not any("x.y" in e for e in errors)
