# Contributing

Thanks for helping keep AI Unity answers correct.

## Ground rules
- **Every version fact needs an official source** (docs.unity.com, docs.unity3d.com, unity.com release notes, or a package manual) linked next to it. No source, no merge.
- **Lean over long.** SKILL.md stays under ~150 lines. Depth goes in a focused file under `references/`, linked from the reference map.
- Templates target Unity 6.x, compile in CI, and follow the Lean Code rules in SKILL.md.

## Add or fix a version fact
1. Edit `skills/unity-pixel-sensei/references/versions/api-migration.md` (and `version-matrix.md` if it's a per-version change).
2. If the old API can be detected in code, add a `Rule` in `scripts/audit_project.py` with the **same id and `since`**. `tests/test_audit.py` checks that they match.
3. Add a test for the new rule.

## Develop
```bash
pip install -r requirements-dev.txt
pytest                       # scripts, build, templates (C# compile needs `mcs`: apt install mono-mcs)
python tools/validate.py     # Agent Skills spec + manifests + links
python tools/build.py        # regenerate dist/ (commit the result)
```
CI runs the same commands and fails if `dist/` is stale.

## Evals
Prompts in `skills/unity-pixel-sensei/evals/` use the skill-creator / `claude plugin eval` format. Add a case when you fix a behavior bug.
