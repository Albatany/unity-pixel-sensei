#!/usr/bin/env python3
"""Validate the repo against the Agent Skills spec and our own manifest rules.

Usage: python tools/validate.py [repo_root]   (exit 1 on any error)
"""
import json
import re
import sys
from pathlib import Path

import yaml

ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_LINES = 500
# Bundled-resource paths mentioned in SKILL.md, e.g. references/versions/api-migration.md
RESOURCE_RE = re.compile(r"\b((?:references|scripts|assets)/[\w./-]+\.\w+)")
MD_LINK_RE = re.compile(r"\]\(([^)#\s]+)")


def check_skill(skill: Path) -> list[str]:
    errors = []
    md = skill / "SKILL.md"
    text = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not m:
        return [f"{md}: missing YAML frontmatter"]
    meta, body = yaml.safe_load(m.group(1)) or {}, m.group(2)

    if extra := set(meta) - ALLOWED_KEYS:
        errors.append(f"{md}: frontmatter keys not allowed: {sorted(extra)}")
    name, desc = str(meta.get("name", "")), str(meta.get("description", "")).strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"{md}: name '{name}' must be kebab-case, max 64 chars")
    if name != skill.name:
        errors.append(f"{md}: name '{name}' must match folder '{skill.name}'")
    if not desc or len(desc) > 1024 or re.search(r"[<>]", desc):
        errors.append(f"{md}: description must be 1-1024 chars without angle brackets")
    if len(body.splitlines()) > MAX_LINES:
        errors.append(f"{md}: body exceeds {MAX_LINES} lines")

    for ref in sorted(set(RESOURCE_RE.findall(body))):
        if not (skill / ref).exists():
            errors.append(f"{md}: referenced file missing: {ref}")

    skill_mds = [p for p in skill.rglob("SKILL.md") if "evals" not in p.relative_to(skill).parts]
    if len(skill_mds) != 1:
        errors.append(f"{skill}: must contain exactly one SKILL.md, found {len(skill_mds)}")
    return errors


def check_manifests(root: Path, skill_names: list[str]) -> list[str]:
    errors, names = [], {}
    for rel in ("plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        try:
            data = json.loads((root / rel).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            errors.append(f"{rel}: {e}")
            continue
        names[rel] = data.get("name")
        if rel.endswith("marketplace.json"):
            plugins = data.get("plugins") or [{}]
            names[rel + " plugins[0]"] = plugins[0].get("name")
            if plugins[0].get("source") != ".":
                errors.append(f"{rel}: plugins[0].source must be '.'")
    expected = skill_names[0] if len(skill_names) == 1 else None
    for rel, n in names.items():
        if n != expected:
            errors.append(f"{rel}: name mismatch ('{n}' vs skill '{expected}')")
    return errors


def check_md_links(root: Path) -> list[str]:
    errors = []
    for md in [*root.glob("*.md"), *root.glob("adapters/**/*.md"), *root.glob("docs/*.md")]:
        for link in MD_LINK_RE.findall(md.read_text(encoding="utf-8")):
            if "://" not in link and not link.startswith("mailto:") and not (md.parent / link).exists():
                errors.append(f"{md.relative_to(root)}: broken link {link}")
    return errors


def validate_repo(root: Path) -> list[str]:
    root = Path(root)
    skills = sorted(p.parent for p in root.glob("skills/*/SKILL.md"))
    if not skills:
        return ["no skills/*/SKILL.md found"]
    errors = [e for s in skills for e in check_skill(s)]
    return errors + check_manifests(root, [s.name for s in skills]) + check_md_links(root)


if __name__ == "__main__":
    errs = validate_repo(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    print("\n".join(errs) or "OK: repo is valid")
    sys.exit(1 if errs else 0)
