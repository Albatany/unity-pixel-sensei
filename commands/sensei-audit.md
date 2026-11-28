---
description: Scan a Unity project for outdated APIs for its version
argument-hint: "[project path]"
---

Use the unity-pixel-sensei skill. Run `python "${CLAUDE_PLUGIN_ROOT}/skills/unity-pixel-sensei/scripts/audit_project.py" "<project>" --format markdown`, then fix errors first, warnings second, with minimal diffs. Project:

$ARGUMENTS
