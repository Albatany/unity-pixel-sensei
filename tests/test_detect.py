import json
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "unity-pixel-sensei" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from detect_unity_version import classify, detect, parse_project_version, read_input_handling, read_packages  # noqa: E402


def test_unity6_lts_classified():
    info = classify("6000.3.2f1")
    assert (info["family"], info["label"], info["is_lts"]) == ("6.3", "Unity 6.3 LTS", True)
    assert info["beyond_verified_range"] is False


def test_legacy_lts_classified():
    info = classify("2022.3.40f1")
    assert info["label"] == "Unity 2022.3 LTS"
    assert info["beyond_verified_range"] is False


def test_update_release_not_lts():
    assert classify("6000.4.0f1")["is_lts"] is False


def test_newer_than_verified_range_flagged():
    assert classify("6000.7.0b1")["beyond_verified_range"] is True
    assert classify("7000.0.0a1")["beyond_verified_range"] is True


def test_crlf_and_bom_parse():
    text = "﻿m_EditorVersion: 6000.6.1f1\r\nm_EditorVersionWithRevision: 6000.6.1f1 (abc)\r\n"
    assert parse_project_version(text) == "6000.6.1f1"


def test_input_handling_both():
    assert read_input_handling("  activeInputHandler: 2\n") == "both"
    assert read_input_handling("nothing here") == "unknown"


def test_manifest_packages_read():
    pkgs = read_packages('{"dependencies": {"com.unity.inputsystem": "1.11.2"}}')
    assert pkgs["com.unity.inputsystem"] == "1.11.2"


def test_detect_full_project(tmp_path):
    (tmp_path / "ProjectSettings").mkdir()
    (tmp_path / "Packages").mkdir()
    (tmp_path / "ProjectSettings" / "ProjectVersion.txt").write_text("m_EditorVersion: 6000.0.30f1\n")
    (tmp_path / "ProjectSettings" / "ProjectSettings.asset").write_text("activeInputHandler: 1\n")
    (tmp_path / "Packages" / "manifest.json").write_text('{"dependencies": {"com.unity.cinemachine": "3.1.2"}}')
    info = detect(tmp_path)
    assert info["label"] == "Unity 6.0 LTS"
    assert info["input"] == "input-system"
    assert info["packages"]["com.unity.cinemachine"] == "3.1.2"


def test_missing_project_exits_2(tmp_path):
    r = subprocess.run([sys.executable, str(SCRIPTS / "detect_unity_version.py"), str(tmp_path)],
                       capture_output=True, text=True)
    assert r.returncode == 2
    assert "error" in json.loads(r.stdout)


def test_malformed_version_is_an_error_not_a_crash(tmp_path):
    (tmp_path / "ProjectSettings").mkdir()
    (tmp_path / "ProjectSettings" / "ProjectVersion.txt").write_text("m_EditorVersion: garbage\n")
    assert "error" in detect(tmp_path)
    assert classify("garbage") is None


def test_manifest_with_bom_and_bad_shapes():
    assert read_packages('﻿{"dependencies": {"com.unity.cinemachine": "3.1.2"}}') == {"com.unity.cinemachine": "3.1.2"}
    assert read_packages('{"dependencies": []}') == {}
