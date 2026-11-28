#!/usr/bin/env python3
"""Detect a Unity project's version, input handling and key packages.

Usage: python detect_unity_version.py <unity_project_dir>
Prints JSON. Exit code 2 if ProjectSettings/ProjectVersion.txt is missing.
Stdlib only, so it runs anywhere Python 3.8+ exists.
"""
import json
import re
import sys
from pathlib import Path

LTS = {"2019.4", "2020.3", "2021.3", "2022.3", "6.0", "6.3"}
VERIFIED_MAX = (6, 6)  # newest family this skill's references were checked against
INPUT = {"0": "legacy", "1": "input-system", "2": "both"}
KEY_PACKAGES = (
    "com.unity.render-pipelines.universal", "com.unity.inputsystem", "com.unity.cinemachine",
    "com.unity.2d.pixel-perfect", "com.unity.2d.aseprite", "com.unity.2d.animation",
    "com.unity.2d.tilemap.extras", "com.unity.textmeshpro", "com.unity.ugui",
)


def version_key(family):
    """Sort key: 2019.4 < 2022.3 < 6.0 < 6.6 < 7.0 (year versions come before Unity 6+)."""
    return (family[0] < 1000, family[0], family[1])


def parse_project_version(text):
    m = re.search(r"m_EditorVersion:\s*(\S+)", text.lstrip("﻿"))
    return m.group(1) if m else None


def classify(version):
    m = re.match(r"(\d+)\.(\d+)", version or "")
    if not m:
        return None
    major, minor = int(m.group(1)), int(m.group(2))
    # Unity 6+ uses 6000.N / 7000.N internally; marketing name is 6.N / 7.N
    fam = (major // 1000, minor) if major >= 6000 else (major, minor)
    family = f"{fam[0]}.{fam[1]}"
    lts = family in LTS
    return {
        "version": version,
        "family": family,
        "label": f"Unity {family}{' LTS' if lts else ''}",
        "is_lts": lts,
        "beyond_verified_range": version_key(fam) > version_key(VERIFIED_MAX),
    }


def read_input_handling(project_settings_text):
    m = re.search(r"activeInputHandler:\s*(\d)", project_settings_text)
    return INPUT.get(m.group(1), "unknown") if m else "unknown"


def read_packages(manifest_text):
    data = json.loads(manifest_text.lstrip("\ufeff"))
    deps = data.get("dependencies") if isinstance(data, dict) else None
    return {k: v for k, v in deps.items() if k in KEY_PACKAGES} if isinstance(deps, dict) else {}


def _read(path):
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else None


def detect(project_dir):
    root = Path(project_dir)
    text = _read(root / "ProjectSettings" / "ProjectVersion.txt")
    version = text and parse_project_version(text)
    info = classify(version) if version else None
    if not info:
        return {"error": f"No valid Unity version in {root / 'ProjectSettings' / 'ProjectVersion.txt'}"}
    settings = _read(root / "ProjectSettings" / "ProjectSettings.asset") or ""
    manifest = _read(root / "Packages" / "manifest.json")
    try:
        packages = read_packages(manifest) if manifest else {}
    except json.JSONDecodeError:
        packages = {}
    return {**info, "input": read_input_handling(settings), "packages": packages}


if __name__ == "__main__":
    result = detect(sys.argv[1] if len(sys.argv) > 1 else ".")
    print(json.dumps(result, indent=2))
    sys.exit(2 if "error" in result else 0)
