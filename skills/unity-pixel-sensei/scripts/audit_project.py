#!/usr/bin/env python3
"""Flag C# code that is outdated for a project's Unity version.

Usage: python audit_project.py <unity_project_dir> [--version 6.3] [--format text|markdown|json]
Version, input handling and packages are auto-detected when ProjectSettings/ exists.
Rule ids and versions mirror references/versions/api-migration.md. Stdlib only.
"""
import argparse
import json
import re
import sys
from collections import namedtuple
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from detect_unity_version import classify, detect, version_key  # noqa: E402

Rule = namedtuple("Rule", "id pattern since severity message fix needs error_since")
# Rigidbody-like receivers: any identifier containing rb/rigid/body (case-insensitive), or GetComponent<Rigidbody2D>()
RB = r"(?i)(?:\b\w*(?:rb|rigid|body)\w*|GetComponent<Rigidbody2?D?>\(\))"

RULES = [
    Rule("rb-velocity", RB + r"\.velocity(?:X|Y)?\b", (6, 0), "warning",
         "Rigidbody(2D).velocity was renamed in Unity 6.", "Use linearVelocity (linearVelocityX/Y).", None, None),
    Rule("rb-drag", RB + r"\.(?:angularDrag|drag)\b", (6, 0), "warning",
         "Rigidbody(2D).drag/angularDrag were renamed in Unity 6.", "Use linearDamping / angularDamping.", None, None),
    Rule("rb2d-iskinematic", RB + r"\.isKinematic\b", (6, 0), "warning",
         "Rigidbody2D.isKinematic is deprecated in Unity 6.", "Use bodyType = RigidbodyType2D.Kinematic.", "rigidbody2d", None),
    Rule("find-object-of-type", r"\bFindObjectsOfType\b|\bFindObjectOfType\b", (6, 0), "warning",
         "FindObject(s)OfType is obsolete since Unity 6.", "Use FindAnyObjectByType / FindObjectsByType(FindObjectsSortMode.None).", None, None),
    Rule("find-first-object", r"\bFindFirstObjectByType\b", (6, 4), "warning",
         "FindFirstObjectByType is deprecated since Unity 6.4 (InstanceID ordering).", "Use FindAnyObjectByType.", None, None),
    Rule("instance-id", r"\bGetInstanceID\s*\(", (6, 4), "warning",
         "InstanceID is replaced by EntityId (deprecated 6.4, compile error 6.5+).", "Use GetEntityId() and EntityId keys.", None, (6, 5)),
    Rule("legacy-input", r"\bInput\.(?:GetAxis\w*|GetKey\w*|GetButton\w*|GetMouseButton\w*|mousePosition|mouseScrollDelta|touches|"
         r"touchCount|GetTouch|anyKey\w*|inputString|acceleration)\b",
         (2019, 4), "info", "Legacy UnityEngine.Input call.",
         "Use the Input System (InputAction / PlayerInput / InputSystem.actions).", "input", None),
    Rule("cm-namespace", r"^\s*using\s+Cinemachine\s*;", (2022, 3), "error",
         "Cinemachine 3 moved to the Unity.Cinemachine namespace.", "using Unity.Cinemachine;", "cinemachine3", None),
    Rule("cm-vcam", r"\bCinemachineVirtualCamera\b|\bCinemachineFreeLook\b", (2022, 3), "warning",
         "Replaced by CinemachineCamera in Cinemachine 3.", "Use CinemachineCamera (or CinemachineVirtualCameraBase).", "cinemachine3", None),
    Rule("light2d-experimental", r"\bUnityEngine\.Experimental\.Rendering\.Universal\b", (2021, 3), "warning",
         "2D lights/URP 2D classes left the Experimental namespace.", "using UnityEngine.Rendering.Universal;", None, None),
    Rule("lowlevel-physics2d", r"\bUnityEngine\.LowLevelPhysics2D\b", (6, 5), "warning",
         "LowLevelPhysics2D became PhysicsCore2D in Unity 6.5.", "Use the Unity.U2D.Physics namespace.", None, None),
    Rule("urp-execute", r"\boverride\s+void\s+Execute\s*\(\s*ScriptableRenderContext\b", (6, 0), "warning",
         "URP Compatibility Mode render pass. Render Graph is the default since Unity 6; Compatibility Mode was removed in 6.4.",
         "Implement RecordRenderGraph(RenderGraph, ContextContainer).", None, (6, 4)),
    Rule("static-reset", r"\bstatic\b[^;=(]*\bInstance\b", (6, 6), "info",
         "New Unity 6.6 projects skip domain reload: statics keep values between Play sessions.",
         "Reset statics in a [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] method "
         "(6.5+: or [AutoStaticsCleanup] on a partial type).",
         "no-reset", None),
]
SKIP_DIRS = {"Library", "Temp", "Logs", "obj", "Packages", "PackageCache", "Build", "Builds", ".git"}
SEVERITY_ORDER = {"error": 0, "warning": 1, "info": 2}


def _applies(rule, text, ctx):
    if rule.needs == "rigidbody2d":
        return "Rigidbody2D" in text
    if rule.needs == "input":
        return ctx.get("input") in ("input-system", "both")
    if rule.needs == "cinemachine3":
        m = re.match(r"(\d+)\.", ctx.get("packages", {}).get("com.unity.cinemachine") or "")
        return bool(m) and int(m.group(1)) >= 3  # file:/git URLs: version unknown, skip
    if rule.needs == "no-reset":
        return "RuntimeInitializeOnLoadMethod" not in text and "AutoStaticsCleanup" not in text
    return True


def _severity(rule, family, ctx):
    if rule.id == "legacy-input":
        return "error" if ctx.get("input") == "input-system" else "info"
    if rule.error_since and version_key(family) >= version_key(rule.error_since):
        return "error"
    return rule.severity


def audit_text(text, path, family, ctx):
    findings = []
    active = [r for r in RULES if version_key(family) >= version_key(r.since) and _applies(r, text, ctx)]
    for n, line in enumerate(text.splitlines(), 1):
        code = line.split("//", 1)[0]  # shortcut: ignores /* */ blocks and "//" inside strings; fine for a lint pass
        for r in active:
            if r.id == "static-reset" and any(f["id"] == r.id for f in findings):
                continue
            if re.search(r.pattern, code):
                sev = _severity(r, family, ctx)
                findings.append({"id": r.id, "file": path, "line": n, "severity": sev,
                                 "message": _message(r, sev), "fix": r.fix, "code": line.strip()})
    return findings


def audit_project(root, family, ctx):
    root = Path(root)
    base = root / "Assets" if (root / "Assets").is_dir() else root
    findings = []
    for cs in sorted(base.rglob("*.cs")):
        # generated/cache folders only exist at the project root; everything under Assets/ is user code
        if base == root and cs.relative_to(root).parts[0] in SKIP_DIRS:
            continue
        text = cs.read_bytes().decode("utf-8", errors="replace").lstrip("﻿")
        findings += audit_text(text, str(cs.relative_to(root)), family, ctx)
    return sorted(findings, key=lambda f: (SEVERITY_ORDER[f["severity"]], f["file"], f["line"]))


def _message(rule, severity):
    if rule.id == "legacy-input" and severity == "error":
        return rule.message + " Throws InvalidOperationException: Active Input Handling is Input System only."
    return rule.message


def _format(findings, fmt, label):
    if fmt == "json":
        return json.dumps(findings, indent=2)
    if not findings:
        return f"No outdated APIs found for {label}."
    counts = {s: sum(f["severity"] == s for f in findings) for s in SEVERITY_ORDER}
    head = f"{label}: {counts['error']} error, {counts['warning']} warning, {counts['info']} info"
    if fmt == "markdown":
        rows = [f"| {f['severity']} | `{f['file']}:{f['line']}` | {f['message']} | {f['fix']} |" for f in findings]
        return "\n".join([f"**{head}**", "", "| Severity | Where | Problem | Fix |", "|---|---|---|---|", *rows])
    return "\n".join([head] + [f"[{f['severity']:<7}] {f['file']}:{f['line']}  {f['message']}  -> {f['fix']}"
                               for f in findings])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("project", nargs="?", default=".")
    ap.add_argument("--version", help="Unity family, e.g. 6.3 or 2022.3 (auto-detected if omitted)")
    ap.add_argument("--format", choices=["text", "markdown", "json"], default="text")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows pipes default to cp1252
    if not Path(args.project).is_dir():
        print(f"error: {args.project} is not a directory (pass the Unity project folder)", file=sys.stderr)
        return 2

    info = detect(args.project)
    ctx = info if "error" not in info else {}
    if args.version:
        m = re.search(r"(\d+)\.(\d+)", args.version)
        info = classify(m.group(0)) if m else None  # accepts 6.3, 6000.3.2f1, "Unity 6.3", 2022.3
    if not info or "error" in info:
        print("Unity version unknown: pass --version (e.g. --version 6.3 or 6000.3.2f1)", file=sys.stderr)
        return 2
    label = info["label"]
    family = tuple(int(x) for x in info["family"].split("."))
    findings = audit_project(args.project, family, ctx)
    print(_format(findings, args.format, label))
    return 1 if any(f["severity"] == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
