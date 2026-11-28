import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "skills" / "unity-pixel-sensei" / "scripts"))
from audit_project import RULES, audit_project, audit_text  # noqa: E402

U6, U66, U2022 = (6, 0), (6, 6), (2022, 3)
NEW_INPUT = {"input": "input-system", "packages": {}}


def ids(findings):
    return [f["id"] for f in findings]


def test_velocity_flagged_on_unity6_only():
    code = "rb.velocity = Vector2.zero;"
    assert "rb-velocity" in ids(audit_text(code, "A.cs", U6, {}))
    assert audit_text(code, "A.cs", U2022, {}) == []


def test_find_object_of_type_flagged_on_unity6():
    assert "find-object-of-type" in ids(audit_text("var p = FindObjectOfType<Player>();", "A.cs", U6, {}))


def test_legacy_input_severity_follows_input_handling():
    code = "float h = Input.GetAxis(\"Horizontal\");"
    assert audit_text(code, "A.cs", U6, NEW_INPUT)[0]["severity"] == "error"
    assert audit_text(code, "A.cs", U6, {"input": "both"})[0]["severity"] == "info"
    assert audit_text(code, "A.cs", U6, {"input": "legacy"}) == []


def test_cinemachine_namespace_needs_cm3():
    code = "using Cinemachine;"
    cm3 = {"packages": {"com.unity.cinemachine": "3.1.2"}}
    cm2 = {"packages": {"com.unity.cinemachine": "2.10.1"}}
    assert "cm-namespace" in ids(audit_text(code, "A.cs", U6, cm3))
    assert audit_text(code, "A.cs", U6, cm2) == []


def test_iskinematic_only_in_rigidbody2d_files():
    assert "rb2d-iskinematic" in ids(audit_text("Rigidbody2D rb;\nrb.isKinematic = true;", "A.cs", U6, {}))
    assert audit_text("Rigidbody rb;\nrb.isKinematic = true;", "A.cs", U6, {}) == []


def test_instance_id_escalates_to_error_on_6_5():
    code = "int id = gameObject.GetInstanceID();"
    assert audit_text(code, "A.cs", (6, 4), {})[0]["severity"] == "warning"
    assert audit_text(code, "A.cs", (6, 5), {})[0]["severity"] == "error"


def test_static_singleton_flagged_once_on_6_6_without_reset():
    code = "public static GameManager Instance { get; private set; }\nstatic int Instance2;"
    assert ids(audit_text(code, "A.cs", U66, {})).count("static-reset") == 1
    reset = code + "\n[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]"
    assert audit_text(reset, "A.cs", U66, {}) == []


def test_comment_matches_ignored_and_lines_are_1_based():
    findings = audit_text("// rb.velocity = x;\nvoid F() {}\nrb.velocity = v;", "A.cs", U6, {})
    assert [f["line"] for f in findings] == [3]


def test_project_scan_skips_library_and_survives_latin1(tmp_path):
    (tmp_path / "Assets").mkdir()
    (tmp_path / "Assets" / "Player.cs").write_bytes("// caf\xe9\nrb.velocity = v;".encode("latin-1"))
    (tmp_path / "Library").mkdir()
    (tmp_path / "Library" / "Gen.cs").write_text("rb.velocity = v;")
    findings = audit_project(tmp_path, U6, {})
    assert [Path(f["file"]).name for f in findings] == ["Player.cs"]


def test_rules_match_migration_table():
    table = (REPO / "skills/unity-pixel-sensei/references/versions/api-migration.md").read_text()
    rows = {m[0]: m[1] for m in re.findall(r"^\|\s*`([\w-]+)`\s*\|[^|]*\|[^|]*\|\s*([\d.]+)\s*\|", table, re.M)}
    for rule in RULES:
        assert rows.get(rule.id) == f"{rule.since[0]}.{rule.since[1]}", rule.id


def test_experimental_light2d_namespace_flagged_from_2021_3():
    code = "using UnityEngine.Experimental.Rendering.Universal;"
    assert "light2d-experimental" in ids(audit_text(code, "A.cs", (2021, 3), {}))
    assert audit_text(code, "A.cs", (2020, 3), {}) == []


def test_legacy_input_error_explains_runtime_exception():
    f = audit_text("Input.GetKeyDown(KeyCode.Space)", "A.cs", U6, NEW_INPUT)[0]
    assert "InvalidOperationException" in f["message"]


# --- final-review fixes ---
import os
import subprocess

AUDIT = REPO / "skills/unity-pixel-sensei/scripts/audit_project.py"


def test_cinemachine_non_numeric_version_does_not_crash():
    for ver in ("file:../cm", "https://github.com/x/cm.git", ""):
        assert audit_text("using Cinemachine;", "A.cs", U6, {"packages": {"com.unity.cinemachine": ver}}) == []


def test_real_world_rigidbody_names_flagged():
    for code in ("_rigidbody.velocity = v;", "m_Rigidbody2D.velocity = v;", "myRigidbody.velocity = v;",
                 "playerRb.velocity = v;", "RB.velocity = v;", "GetComponent<Rigidbody2D>().velocity = v;"):
        assert "rb-velocity" in ids(audit_text(code, "A.cs", U6, {})), code


def test_more_legacy_input_members_flagged():
    for code in ("Input.anyKeyDown", "Input.touchCount", "Input.mouseScrollDelta", "Input.inputString", "Input.anyKey"):
        assert ids(audit_text(code, "A.cs", U6, NEW_INPUT)) == ["legacy-input"], code


def test_skip_dirs_apply_only_at_project_root(tmp_path):
    for rel in ("Library/Gen.cs", "Scripts/Build/Tower.cs"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text("rb.velocity = v;")
    assert [Path(f["file"]).as_posix() for f in audit_project(tmp_path, U6, {})] == ["Scripts/Build/Tower.cs"]


def test_auto_statics_cleanup_counts_as_reset():
    code = "[AutoStaticsCleanup] public static GameManager Instance;"
    assert audit_text(code, "A.cs", U66, {}) == []


def test_urp_execute_override_escalates_on_6_4():
    code = "public override void Execute(ScriptableRenderContext context, ref RenderingData data) {}"
    assert audit_text(code, "A.cs", (6, 3), {})[0]["severity"] == "warning"
    assert audit_text(code, "A.cs", (6, 4), {})[0]["severity"] == "error"


def _cli(*args, env=None):
    return subprocess.run([sys.executable, str(AUDIT), *args], capture_output=True, text=True, env=env)


def test_cli_accepts_unity_version_strings(tmp_path):
    (tmp_path / "A.cs").write_text("rb.velocity = v;")
    for v in ("6000.3.2f1", "6000.3", "6.3", "Unity 6.3"):
        assert "rb-velocity" in _cli(str(tmp_path), "--version", v, "--format", "json").stdout, v
    bad = _cli(str(tmp_path), "--version", "6")
    assert bad.returncode == 2 and "Traceback" not in bad.stderr


def test_cli_rejects_missing_path(tmp_path):
    r = _cli(str(tmp_path / "nope"), "--version", "6.3")
    assert r.returncode == 2 and "not a directory" in r.stderr


def test_cli_survives_non_utf8_console(tmp_path):
    (tmp_path / "プレイヤー.cs").write_text("rb.velocity = v;", encoding="utf-8")
    r = _cli(str(tmp_path), "--version", "6.3", env={**os.environ, "PYTHONIOENCODING": "cp1252"})
    assert r.returncode == 0 and "Traceback" not in r.stderr
