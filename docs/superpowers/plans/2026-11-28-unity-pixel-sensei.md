# Unity Pixel Sensei Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship a cross-platform Agent Skill + plugin repo, `unity-pixel-sensei`, that makes any AI a version-aware Unity 2D pixel-art tutor, packaged as a zip ready to push to GitHub.

**Architecture:** One self-contained skill (`skills/unity-pixel-sensei/`). Its SKILL.md is a router (Version Gate → Build/Teach/Upgrade/Debug/AceBreaker) that loads `references/` on demand. Two Python helper scripts run where code execution exists. The repo root doubles as a Claude Code marketplace, an Agent Plugins 1.0 plugin and an `npx skills` source. `tools/build.py` emits the ChatGPT/Claude upload zip and the local-model system prompts.

**Tech Stack:** Markdown (Agent Skills spec), JSON manifests, Python 3.10+ stdlib (scripts, build, validate), pytest + PyYAML (dev only), C# templates for Unity.

**Spec:** `docs/superpowers/specs/2026-11-28-unity-pixel-sensei-design.md`

## Global Constraints

- Skill name `unity-pixel-sensei` everywhere: skill folder, frontmatter `name`, plugin names, marketplace name, repo name.
- GitHub owner in all install commands: `Albatany`. Copyright line: `© 2026 Albatany`. License: MIT.
- SKILL.md frontmatter keys only from {name, description, license, compatibility, metadata, allowed-tools}. `description` ≤ 1024 chars with no `<` or `>`. Body ≤ 500 lines.
- **Amendment:** SKILL.md body ≤ 150 lines (validator cap stays 500; Task 4 targets 150). Lean Code rules + terse replies per spec §9. README carries the Unity connector line (spec §9.3).
- Exactly one file named `SKILL.md` inside the skill folder (`evals/` excluded from packaging).
- Version range: Unity 2019.4 LTS → 6.6 (current on 2026-11-28). Default assumed version when unknown: **Unity 6.3 LTS**, stated to the user.
- Every version fact in `references/versions/` cites an official Unity source and carries `Verified: 2026-11-28`. Unverified claims are left out.
- Helper scripts use only the Python stdlib (they run on users' machines). pytest/PyYAML are dev-only.
- README in English plus a full `README.id.md` (Bahasa Indonesia).
- The AceBreaker Method is opt-in only, never applied by default.
- No fake metrics, star counts or testimonials anywhere.

## Review Focus

1. **No Unity version given** → the skill assumes 6.3 LTS *and says so in one line*. Pinned by eval `beginner-lesson-indonesian` (Task 11).
2. **ProjectVersion.txt newer than the verified range** (`6000.7.x`, `7000.0.x`) → detect script reports `beyond_verified_range: true` and doesn't crash. Pinned in Task 2.
3. **CRLF line endings / BOM in ProjectVersion.txt or C# files** (Windows users) → parsed correctly. Pinned in Tasks 2 and 3.
4. **Audit run on a full project** → skips `Library/`, `Temp/`, `PackageCache/`, `Packages/`; doesn't crash on non-UTF-8 files; ignores matches inside `//` comments. Pinned in Task 3.
5. **Upload zip** → one top-level folder, one SKILL.md, no `evals/`, no `__pycache__`. Lite prompt stays ≤ 24,000 chars for 8k-context local models. Pinned in Task 9.

---

### Task 1: Repo scaffold, manifests, validator

**Files:**
- Create: `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `plugin.json`, `LICENSE`, `.gitignore`, `requirements-dev.txt`
- Create: `tools/validate.py`
- Test: `tests/test_validate.py`, fixtures in `tests/fixtures/repo_ok/`

**Interfaces:**
- Produces: `validate_repo(root: Path) -> list[str]` (empty list = valid); CLI `python tools/validate.py [root]` exits 0/1 and prints each error.

- [ ] **Step 1: Write failing tests** — `test_ok_fixture_has_no_errors`, `test_bad_name_reported` (name `Unity_Sensei` → error contains "kebab-case"), `test_missing_reference_reported` (SKILL.md links `references/nope.md` → error contains "nope.md"), `test_manifest_name_mismatch_reported` (marketplace plugin name ≠ skill name → error contains "mismatch"), `test_skill_md_over_500_lines_reported`, `test_extra_skill_md_reported`.
- [ ] **Step 2: Run** `python -m pytest tests/test_validate.py -q` → FAIL (module missing).
- [ ] **Step 3: Implement `validate_repo`**: frontmatter rules from the Agent Skills spec (same checks as skill-creator `quick_validate.py`), name == folder, line cap, every `references/...`/`scripts/...`/`assets/...` path mentioned in SKILL.md exists, JSON files parse, and names agree across `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (`plugins[0].source == "."`).
- [ ] **Step 4: Write manifests.** Marketplace: `name` and `plugins[0].name` = `unity-pixel-sensei`, `owner.name` = `Albatany`, `source` = `"."`. Root `plugin.json`: `$schema` = `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`, `name`, `version` `1.0.0`, `description`, `license` `MIT`.
- [ ] **Step 5: Run tests** → PASS.
- [ ] **Step 6: Commit** `chore: scaffold repo, manifests and validator`.

### Task 2: `detect_unity_version.py`

**Files:**
- Create: `skills/unity-pixel-sensei/scripts/detect_unity_version.py`
- Test: `tests/test_detect.py`, fixtures `tests/fixtures/projects/{u2021,u6000_3,u6000_7,u7000,crlf}/`

**Interfaces:**
- Produces: `parse_project_version(text: str) -> str | None` (e.g. `"6000.3.2f1"`); `classify(version: str) -> dict` with keys `version`, `family` (`"6.3"`, `"2022.3"`), `label` (`"Unity 6.3 LTS"`), `is_lts: bool`, `beyond_verified_range: bool`; `read_input_handling(project_settings_text: str) -> str` returning `"legacy"|"input-system"|"both"|"unknown"` (from `activeInputHandler: 0|1|2`); `read_packages(manifest_text: str) -> dict[str, str]`; `detect(project_dir: Path) -> dict`. CLI prints JSON.

- [ ] **Step 1: Write failing tests** — `6000.3.2f1` → family `6.3`, label `Unity 6.3 LTS`, is_lts True; `2022.3.40f1` → `Unity 2022.3 LTS`; `6000.4.0f1` → is_lts False; `6000.7.0b1` and `7000.0.0a1` → `beyond_verified_range` True; CRLF + BOM text parses; `activeInputHandler: 2` → `"both"`; manifest returns `com.unity.inputsystem` version; missing ProjectVersion.txt → `{"error": ...}` and exit code 2.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement.** LTS families: 2019.4, 2020.3, 2021.3, 2022.3, 6.0, 6.3. Verified max family: 6.6. `6000.N` maps to `6.N`.
- [ ] **Step 4: Run** → PASS. **Step 5: Commit** `feat: unity version detector`.

### Task 3: `audit_project.py`

**Files:**
- Create: `skills/unity-pixel-sensei/scripts/audit_project.py`
- Test: `tests/test_audit.py`, fixture C# files in `tests/fixtures/cs/`

**Interfaces:**
- Consumes: `detect()` from Task 2 (imported when the script sits next to it; otherwise `--version 6.3`).
- Produces: `RULES: list[Rule]` (`Rule(id, pattern, since: tuple[int,int], severity, message, fix, needs: str|None)`); `audit_text(text: str, path: str, family: tuple[int,int], ctx: dict) -> list[Finding]`; `audit_project(root: Path, family, ctx) -> list[Finding]`; CLI `--format text|markdown|json`.

- [ ] **Step 1: Write failing tests** — `rb.velocity = x` flagged `rb-velocity` for 6.x, not flagged for 2022.3; `FindObjectOfType<Player>()` flagged for 6.x; `Input.GetAxis` → severity `error` when `ctx["input"] == "input-system"`, `info` when `"both"`; `using Cinemachine;` flagged only when `ctx["packages"]["com.unity.cinemachine"]` ≥ 3; `// rb.velocity` in a comment not flagged; `Library/` files skipped; latin-1 bytes don't crash; line numbers are 1-based.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement.** The rule IDs and `since` values must match the table in `references/versions/api-migration.md` (Task 5). Only include rules whose facts Task 5 verified.
- [ ] **Step 4: Run** → PASS. **Step 5: Commit** `feat: outdated API auditor`.

### Task 4: SKILL.md router

**Files:**
- Create: `skills/unity-pixel-sensei/SKILL.md`

**Interfaces:**
- Consumes: every reference path from Tasks 5–8 (written first as a map, then validated as files land).

- [ ] **Step 1: Write frontmatter**: `name`, a pushy `description` (Unity, 2D, pixel art, C#, tutorial/lesson, migration, errors, Unity 6, "even if they don't say Unity version"), `license: MIT`, `metadata` (author Albatany, version 1.0.0, verified-range "2019.4-6.6").
- [ ] **Step 2: Write body sections**: Version Gate · Mode selection · Quality bar · Lecturer response shape · Reference map (when to open which file) · Scripts (when code can run) · AceBreaker opt-in · Language rule · When unsure.
- [ ] **Step 3: Run** `python tools/validate.py` → only "missing reference" errors for files not written yet.
- [ ] **Step 4: Commit** `feat: SKILL.md router`.

### Task 5: Version references (research-gated)

**Files:**
- Create: `references/versions/version-matrix.md`, `references/versions/api-migration.md`, `references/versions/upgrade-playbook.md`

- [ ] **Step 1: Research** each claim on docs.unity.com / unity.com release pages (what's-new pages 6.1–6.6, upgrade guides, Cinemachine 3 and Input System docs). Record the source URL next to each row.
- [ ] **Step 2: Write** the matrix (version → LTS/support window → 2D-relevant changes), the migration table (`id | old | new | since | severity | source`) and the playbook (backup/VCS, Project Auditor, the order to fix things, the fast-enter-play-mode statics fix).
- [ ] **Step 3: Cross-check** that every `RULES` id in Task 3 appears in the table with the same `since` value: `python -m pytest tests/test_audit.py -q -k table_sync` (`test_rules_match_migration_table` parses the markdown table).
- [ ] **Step 4: Commit** `docs: verified version references`.

### Task 6: Pixel-art references

**Files:** `references/pixel-art/pixel-perfect-setup.md`, `art-pipeline.md`, `tilemaps.md`, `lighting-atmosphere.md`

- [ ] **Step 1: Write**, with version callouts where behavior differs (URP Pixel Perfect Camera vs the legacy package, Aseprite Importer availability, 6.5 custom 2D lights, 6.6 rendering layers for 2D lights).
- [ ] **Step 2: Run** `python tools/validate.py` → no errors for these paths. **Step 3: Commit.**

### Task 7: Systems references + C# templates

**Files:** `references/systems/{player-controller,camera,architecture,narrative-dialogue,ui-audio,save-system}.md`; `assets/templates/{PlayerController2D,PersistentSingleton,SceneFader,AudioManager,DialogueManager,DialogueLine,SaveSystem,ParallaxLayer}.cs`

- [ ] **Step 1: Write the templates** for Unity 6.x with the Input System, `linearVelocity`, `[SerializeField]`, XML doc comments, and version notes in the header comment. `PersistentSingleton` resets its static fields via `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]`.
- [ ] **Step 2: Compile check**: if `mcs` can be installed, compile all templates against `tests/unity_stubs/UnityEngine.cs` (minimal stubs) → 0 errors. Otherwise do a structured manual review and say so in the final report.
- [ ] **Step 3: Write the references** pointing to the templates. **Step 4: Commit.**

### Task 8: Teaching, debugging, AceBreaker references

**Files:** `references/teaching/{lecturer-playbook,curriculum,quiz-patterns}.md`, `references/debugging.md`, `references/acebreaker-method.md`

- [ ] **Step 1: Write**: the lecturer loop, the 12-module curriculum, debugging decision trees (blurry sprites, jitter, NullReference, Input System exception, statics not resetting), the AceBreaker Method from spec §6.5.
- [ ] **Step 2: Run** `python tools/validate.py` → 0 errors (all SKILL.md references now exist). **Step 3: Commit.**

### Task 9: Build pipeline, Claude commands, adapters

**Files:** `tools/build.py`, `tests/test_build.py`, `commands/{sensei-lesson,sensei-upgrade,sensei-audit,sensei-pixel-setup,sensei-acebreaker}.md`, `adapters/chatgpt/README.md`, `adapters/local-models/{README.md,Modelfile.example}`

**Interfaces:**
- Produces: `build_zip(skill_dir: Path, out: Path) -> Path`; `build_prompt(skill_dir: Path, tier: Literal["full","lite"]) -> str`; CLI writes `dist/unity-pixel-sensei.zip`, `dist/system-prompt-full.md`, `dist/system-prompt-lite.md`.

- [ ] **Step 1: Write failing tests** — zip has a single top dir `unity-pixel-sensei/`, exactly one `SKILL.md`, no `evals/`/`__pycache__`; full prompt contains the text of every reference file; lite prompt ≤ 24,000 chars and contains "Version Gate" and the migration table; prompts carry no YAML frontmatter.
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement.** **Step 4: Run** → PASS.
- [ ] **Step 5: Write the commands** (each loads the skill and fixes a mode) and adapters. **Step 6: Commit.**

### Task 10: README, docs, community files, CI

**Files:** `README.md`, `README.id.md`, `LAUNCH.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `docs/assets/banner.svg`, `docs/assets/social-preview.svg`, `.github/workflows/validate.yml`, `.github/ISSUE_TEMPLATE/{bug,version-fact}.yml`

- [ ] **Step 1: Write the README**: banner, pitch, before/after example, feature grid, install matrix (spec §6.3), mode examples, version coverage table, audit demo output (real output from Task 3 run on a fixture), FAQ, credits. Mirror it in `README.id.md`.
- [ ] **Step 2: CI** runs `pytest` + `python tools/validate.py` + `python tools/build.py --check`.
- [ ] **Step 3: Run** `python tools/validate.py` (also checks README relative links) → 0 errors. **Step 4: Commit.**

### Task 11: Evals and inline test runs

**Files:** `skills/unity-pixel-sensei/evals/{beginner-lesson-indonesian,translate-old-tutorial-unity66,blurry-pixel-art-debug}/{prompt.md,case.yaml,graders/*.md}`

- [ ] **Step 1: Write the cases** in the skill-creator format.
- [ ] **Step 2: Run each prompt** following SKILL.md (inline), save outputs to `../unity-pixel-sensei-workspace/iteration-1/<case>/with_skill/outputs/`.
- [ ] **Step 3: Grade** against the graders; fix SKILL.md/references for any failure; re-run the failing case.
- [ ] **Step 4: Commit** `test: eval cases`.

### Task 12: Final verification and packaging

- [ ] **Step 1: Run** `python -m pytest -q && python tools/validate.py && python tools/build.py` → all green.
- [ ] **Step 2: Fact spot-check**: re-open 5 random rows of `api-migration.md` against their source URLs.
- [ ] **Step 3: Commit** and zip the repo (including `.git`, excluding `__pycache__`) as `unity-pixel-sensei-v1.0.0.zip`; also deliver `dist/unity-pixel-sensei.zip`.
