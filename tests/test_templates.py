import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
TEMPLATES = REPO / "skills/unity-pixel-sensei/assets/templates"
STUBS = REPO / "tests/unity_stubs/UnityStubs.cs"


@pytest.mark.skipif(not shutil.which("mcs"), reason="mcs (Mono C# compiler) not installed")
def test_templates_compile_against_unity_stubs(tmp_path):
    sources = sorted(TEMPLATES.glob("*.cs"))
    assert len(sources) >= 6
    r = subprocess.run(["mcs", "-target:library", "-langversion:7.2", "-warnaserror+", "-nowarn:414",
                        f"-out:{tmp_path / 't.dll'}", str(STUBS), *map(str, sources)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_templates_use_unity6_apis():
    text = "\n".join(p.read_text() for p in TEMPLATES.glob("*.cs"))
    for outdated in ("rb.velocity", "FindObjectOfType", "Input.GetAxis", "using Cinemachine;"):
        assert outdated not in text
