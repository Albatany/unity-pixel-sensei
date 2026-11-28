import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "skills" / "unity-pixel-sensei"
sys.path.insert(0, str(REPO / "tools"))
from build import build_prompt, build_zip  # noqa: E402


def test_zip_has_one_top_dir_one_skill_md_and_no_dev_files(tmp_path):
    skill = tmp_path / "unity-pixel-sensei"
    shutil.copytree(SKILL, skill)
    (skill / "evals" / "case").mkdir(parents=True)
    (skill / "evals" / "case" / "prompt.md").write_text("x")
    (skill / "scripts" / "__pycache__").mkdir(exist_ok=True)
    (skill / "scripts" / "__pycache__" / "a.pyc").write_text("x")
    names = zipfile.ZipFile(build_zip(skill, tmp_path / "out.zip")).namelist()
    assert {n.split("/")[0] for n in names} == {"unity-pixel-sensei"}
    assert sum(n.endswith("/SKILL.md") for n in names) == 1
    assert not [n for n in names if "/evals/" in n or "__pycache__" in n]


def test_zip_is_deterministic(tmp_path):
    a = build_zip(SKILL, tmp_path / "a.zip").read_bytes()
    b = build_zip(SKILL, tmp_path / "b.zip").read_bytes()
    assert a == b


def test_full_prompt_inlines_every_reference_and_template():
    prompt = build_prompt(SKILL, "full")
    for f in [*SKILL.glob("references/**/*.md"), *SKILL.glob("assets/templates/*.cs")]:
        assert f.read_text(encoding="utf-8").strip().splitlines()[0] in prompt, f.name


def test_lite_prompt_fits_small_context_and_keeps_core():
    prompt = build_prompt(SKILL, "lite")
    assert len(prompt) <= 24_000
    assert "Version Gate" in prompt and "| `rb-velocity` |" in prompt


def test_prompts_have_no_frontmatter():
    for tier in ("full", "lite"):
        prompt = build_prompt(SKILL, tier)
        assert not prompt.startswith("---") and "name: unity-pixel-sensei" not in prompt


def test_ollama_modelfile_embeds_lite_prompt(tmp_path):
    from build import build_all
    build_all(tmp_path)
    text = (tmp_path / "Modelfile").read_text()
    assert text.startswith("FROM ") and 'SYSTEM """' in text
    assert build_prompt(SKILL, "lite").strip() in text


def test_check_ignores_compression_but_catches_content_changes(tmp_path):
    from build import build_all, stale_files
    build_all(tmp_path)
    z = tmp_path / "unity-pixel-sensei.zip"
    with zipfile.ZipFile(z) as src:
        members = [(i, src.read(i)) for i in src.infolist()]
    with zipfile.ZipFile(z, "w") as out:  # different bytes (stored, not deflated), same contents
        for info, data in members:
            info.compress_type = zipfile.ZIP_STORED
            out.writestr(info, data)
    assert stale_files(tmp_path) == []
    (tmp_path / "system-prompt-lite.md").write_text("changed")
    assert stale_files(tmp_path) == ["system-prompt-lite.md"]


def test_lite_prompt_inlines_acebreaker_and_debugging():
    prompt = build_prompt(SKILL, "lite")
    assert "## File: references/acebreaker-method.md" in prompt
    assert "## File: references/debugging.md" in prompt
