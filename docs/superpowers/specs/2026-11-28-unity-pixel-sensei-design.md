# Unity Pixel Sensei — Design

**Date:** 2026-11-28
**Author:** Albatany (AceBreaker), drafted with Claude
**Status:** Approved 2026-11-28

---

## 1. Intent and the why

A skill pack that turns any AI assistant into a **Unity 2D pixel-art game-dev tutor**. It teaches like a professional lecturer, writes production-quality C#, and knows exactly what changed between Unity versions. It carries Albatany's own way of building games as an optional "house style".

Why it exists:
- **For learners:** most Unity tutorials on YouTube and blogs target older versions. Students follow a 2020 tutorial in Unity 6 and hit obsolete APIs (`rb.velocity`, `FindObjectOfType`, `Input.GetAxis` with the new Input System, Cinemachine 2 class names). AIs make the same mistakes. The skill fixes this at the source.
- **For Albatany:** a public, polished open-source project that shows his Unity, pixel-art and teaching skills. The goal is a repo popular enough to chase the GitHub Starstruck badge (16 → 128 → 512 → 4096 stars).

**Pitch line:** *"Stop your AI from writing Unity 2019 code."*

## 2. Goals, non-goals, anti-goals

**Goals**
1. One `SKILL.md` that works unchanged in every app that reads Agent Skills: Claude (app + Claude Code), ChatGPT, Codex, Cursor, GitHub Copilot, Gemini CLI, VS Code, OpenCode, Goose, Cline and others.
2. Installable from marketplaces: the Claude Code plugin marketplace, Agent Plugins 1.0 clients, `npx skills add`, plus a ChatGPT upload zip.
3. Usable with plain local models (Ollama, LM Studio) through a compiled system prompt.
4. Version-aware across **Unity 2019.4 LTS → Unity 6.6** (current as of 2026-11-28), with defined behavior for newer versions (6.7 LTS, Unity 7).
5. Teaches like a lecturer: diagnoses the learner's level, sets objectives, explains the why, gives worked examples, exercises and checks for understanding.
6. Strong at pixel art specifically: pixel-perfect setup, import settings, tilemaps, animation, 2D lights, atmosphere.
7. An optional "AceBreaker Method" layer: Albatany's code conventions, narrative pixel-art look and teaching voice.
8. A README and repo presentation that make strangers want to star it, in English and Indonesian.

**Non-goals (v1)**
- 3D, HDRP, VR/XR and DOTS/ECS-heavy content (mentioned only to redirect).
- An MCP server or live project inspection (that's v2).
- Generating art assets (the skill advises on pixel art; it doesn't draw it).

**Anti-goals (it fails if…)**
- It states a version fact that's wrong, or presents an API as current when it's obsolete for the user's version. **Accuracy beats coverage.**
- It forces the AceBreaker style on people who didn't ask for it.
- It only works well in Claude.
- The README overpromises (fake benchmarks, fake star counts, bought stars).

## 3. Constraints

- **Agent Skills spec:** `name` must be kebab-case, ≤64 chars and match its folder. `description` ≤1024 chars. Only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are allowed in the frontmatter. The SKILL.md body should be under ~500 lines (~5k tokens); depth goes in `references/`.
- **Self-contained:** the skill can't assume any other skill is installed. ChatGPT users upload just this one folder.
- **Claude Code marketplace:** `.claude-plugin/marketplace.json` at the repo root, with `name`, `owner` and `plugins` required. The plugin source `"."` points at the repo root.
- **Agent Plugins 1.0:** a root `plugin.json` with `$schema` + `name`. Skills go in `skills/<name>/`.
- **Local models:** small context windows (8k–32k). The compiled prompt needs a "lite" size tier.
- **Facts:** every version claim is checked against official Unity docs/release notes and recorded with a "verified" date. Anything unverified is marked as such or left out.

## 4. Approaches considered

| # | Approach | Trade-off | Decision |
|---|----------|-----------|----------|
| 1 | **One flagship skill with modes** + deep `references/` + Claude Code slash-command shortcuts | Works the same everywhere, one zip, one source of truth. The SKILL.md router has to be well designed. | **Chosen** |
| 2 | A set of 4–5 separate skills | Looks bigger and each triggers more precisely, but each needs its own copy of the version knowledge. Several uploads for ChatGPT users, and the copies drift apart. | Rejected |
| 3 | Skill + MCP server (project inspection, live docs) | Most powerful, but needs Node.js, can't be uploaded to ChatGPT, and is heavy for local models. | Deferred to v2 |

Albatany left the how to me, so #1 is my call.

## 5. Decisions made (by Albatany)

- **"Own style" = all three, layered:** standard best practice as the base, with the "AceBreaker Method" (code habits + narrative pixel-art look + teaching voice) as an opt-in layer and showcase.
- Must work beyond Claude: ChatGPT, local models, and any AI that supports plugins/skills, installable from a marketplace.
- Deliverable is a zip containing the full repo (README etc.). Albatany pushes it to GitHub himself.

## 6. Design

### 6.1 Product shape

**Name:** `unity-pixel-sensei` (display name "Unity Pixel Sensei"). *Sensei* means teacher and nods to the Japanese pixel-art tradition. The name is used for the skill, the plugin and the repo.

**Five modes, chosen automatically from the request:**

| Mode | Triggered by | What the AI does |
|------|--------------|------------------|
| **Build** | "make a player controller", "add a dialogue system" | Writes complete, copy-pasteable C# for the user's version, with setup steps in the Editor. |
| **Teach** | "explain", "teach me", "I'm a beginner", "make a lesson/quiz" | Lecturer flow: check level → objective → concept and why → worked example → guided exercise → check understanding → recap. |
| **Upgrade** | "my tutorial code doesn't work", "migrate to Unity 6", pasted old code | Translates old code to the user's version, explaining each change with the version it changed in ("Tutorial Translator"). |
| **Debug** | errors, NullReference, "my sprite is blurry" | A structured diagnosis that teaches the fix, not just patches it. |
| **AceBreaker** | "AceBreaker style", "Albatany method", or opted in | Applies the house conventions (§6.5). |

**Version Gate (runs before every mode):**
1. Find the Unity version: from what the user said, or `ProjectSettings/ProjectVersion.txt`, or `Packages/manifest.json` (a script handles this where code can run).
2. If it's unknown, ask once. If no answer comes, assume **Unity 6.3 LTS** and say so.
3. Label version-sensitive code (`// Unity 6.0+`). If the user's version is newer than the verified range, say so and point to the upgrade guide instead of guessing.

### 6.2 Repo layout

```
unity-pixel-sensei/
├── .claude-plugin/
│   ├── marketplace.json        # Claude Code marketplace (source ".")
│   └── plugin.json             # Claude Code plugin manifest
├── plugin.json                 # Agent Plugins 1.0 (ChatGPT/Codex/Copilot/Cursor/VS Code/Kiro)
├── skills/
│   └── unity-pixel-sensei/
│       ├── SKILL.md            # router: version gate, modes, quality bar, reference map
│       ├── references/
│       │   ├── versions/       # version matrix, API migration table, upgrade playbook
│       │   ├── pixel-art/      # pixel-perfect setup, art pipeline, tilemaps, lighting
│       │   ├── systems/        # player, camera, architecture, dialogue, UI, audio, save
│       │   ├── teaching/       # lecturer playbook, 12-module curriculum, quiz patterns
│       │   ├── debugging.md
│       │   └── acebreaker-method.md
│       ├── scripts/
│       │   ├── detect_unity_version.py   # reads ProjectVersion.txt + manifest.json
│       │   └── audit_project.py          # flags outdated APIs for the detected version
│       └── assets/templates/   # complete C# starter scripts
├── commands/                   # Claude Code slash shortcuts: /sensei-lesson, /sensei-upgrade, ...
├── adapters/
│   ├── chatgpt/README.md       # upload steps
│   └── local-models/           # Ollama Modelfile example + LM Studio steps
├── dist/                       # built: skill zip (ChatGPT), system prompts (full + lite)
├── tools/build.py, tools/validate.py
├── evals/                      # test cases (skill-creator format)
├── docs/                       # this design doc, banner art
├── .github/                    # issue templates, CI that validates the skill
├── README.md, README.id.md     # English + Bahasa Indonesia
├── LAUNCH.md                   # honest star-growth playbook
├── CONTRIBUTING.md, CHANGELOG.md, LICENSE (MIT)
```

### 6.3 Install paths covered

| Platform | How |
|----------|-----|
| Claude Code | `/plugin marketplace add Albatany/unity-pixel-sensei` → `/plugin install unity-pixel-sensei@unity-pixel-sensei` |
| Claude app | Upload `dist/unity-pixel-sensei.zip` as a skill |
| ChatGPT | Skills → Create → Upload from your computer → `dist/unity-pixel-sensei.zip` |
| Codex, Cursor, Copilot, Gemini CLI, OpenCode, Goose, Cline… | `npx skills add Albatany/unity-pixel-sensei`, or copy the skill folder into the tool's skills dir |
| Agent Plugins clients | `npx plugins add Albatany/unity-pixel-sensei` (root `plugin.json`) |
| Ollama / LM Studio | `dist/system-prompt-lite.md` (small models) or `-full.md`, plus a Modelfile example |

### 6.4 Knowledge coverage

- **Versions:** support status for 2019.4, 2020.3, 2021.3, 2022.3, 6.0, 6.1, 6.2, 6.3 LTS, 6.4, 6.5, 6.6. Per-version 2D-relevant changes. An old→new API table with the "since" version for each entry (physics renames, find APIs, Input System defaults, TextMeshPro moving into UGUI, Cinemachine 2→3, Render Graph, Built-In pipeline deprecation, `LowLevelPhysics2D`→`PhysicsCore2D`, the 6.6 default of no domain reload and what it does to static fields, 6.6 native Dictionary serialization).
- **Pixel art:** PPU strategy, import settings (Point filter, no compression, mip maps off), URP Pixel Perfect Camera vs the legacy package, Cinemachine pixel-perfect, sub-pixel jitter, Aseprite Importer, slicing, pivots, animation, Tilemap + Rule Tiles, 2D lights and shadows, post-processing that respects pixels.
- **Systems:** platformer and top-down controllers (coyote time, jump buffer), camera, managers/singletons that survive fast enter play mode, ScriptableObjects, event channels, scene transitions, save systems, dialogue and branching flags, UI (UGUI vs UI Toolkit, pixel fonts), audio with crossfade.
- **Teaching:** the lecturer playbook, a 12-module curriculum from zero to a shipped itch.io game, quiz and exercise patterns. Replies in the learner's language (e.g. Bahasa Indonesia), with code comments in English unless asked otherwise.

### 6.5 The AceBreaker Method (opt-in)

Drawn from Albatany's own shipped projects (*Hari yang Terus Berulang*, the statue-quiz platformer, the Flappy Bird replica):
- **Code habits:** persistent managers (`DontDestroyOnLoad`) own long-running coroutines so they aren't cut off when objects disable. Fades use `Time.unscaledDeltaTime` so they work while paused. Zero `linearVelocity` around teleports and room transitions. Systems are built from scratch and kept readable (DialogueManager, RoomTransitionManager, AudioManager with crossfade, CheckpointManager, a flag system for branching endings).
- **Look:** moody narrative pixel art in the spirit of *A Space for the Unbound*. Atmospheric lighting, looping-day and memory motifs, juicy UI (slide-up/bounce panels, letter-grade results, death fade sequences, parallax).
- **Voice:** direct, encouraging senior-dev mentor. Bilingual READMEs, and credits in the form "© Albatany".

### 6.6 Quality bar (written into SKILL.md)

- Code is complete and compiles for the stated version: full classes, `using` lines, `[SerializeField]`, null-safe, no "..." placeholders.
- Every script comes with its Editor setup steps (components, layers, Inspector values).
- When it truly matters, version differences are shown side by side.
- The AI says when it's unsure and points to the exact Unity docs page instead of inventing APIs.

### 6.7 Verification

- `tools/validate.py` checks the frontmatter against the Agent Skills rules, JSON manifests, relative links and SKILL.md length.
- Python scripts are run against fixture projects (sample `ProjectVersion.txt` / C# files).
- 3 eval cases (beginner lesson in Bahasa Indonesia, old-tutorial translation to Unity 6.6, blurry pixel art debug) are run with the skill and reviewed.
- Version facts are spot-checked against docs.unity.com before shipping.

### 6.8 Launch (honest)

`LAUNCH.md` covers: a before/after demo GIF, social preview image, GitHub topics, a release with assets, posting plan (r/Unity2D, r/gamedev, r/ClaudeAI, r/ChatGPTCoding, X #gamedev #pixelart, Show HN, dev.to, Indonesian Unity communities), awesome-list submissions and quick issue responses. It states plainly that stars come from distribution and usefulness, and that buying stars breaks GitHub's terms.

## 7. Calls I made (check these)

1. Name `unity-pixel-sensei`.
2. GitHub owner **`Albatany`** in all install commands (where GoGreen lives). Switching to `AceBreaker-Cell` is a find-and-replace.
3. License **MIT**: it maximizes adoption and still requires the copyright notice ("© 2026 Albatany") in copies.
4. English-first README + full `README.id.md`. SKILL.md in English (best across models), answering in the user's language.
5. Version range 2019.4 → 6.6, deep for 2021.3+; 2019.4/2020.3 mostly for translating old tutorials.
6. Default assumed version when unknown: Unity 6.3 LTS (the current LTS).
7. Testing is done inline (I run the eval prompts myself) rather than with parallel helper agents; a full with-vs-without benchmark can be added on request.

## 8. Left to the builder

Exact wording of each reference file, the curriculum module titles, template script details, README visuals (ASCII/SVG banner in a pixel/glitch style), and Claude Code slash-command names.

## 9. Amendment (2026-11-28, from Albatany after approval)

1. **Lean Code (ponytail-inspired):** coding output follows "lazy senior dev" rules: the smallest complete solution; Unity built-ins and installed packages before custom code; no speculative abstraction, options or boilerplate; comments explain only the why; known limits are marked `// shortcut: <limit>, <when to upgrade>`. New scripts stay complete and copy-pasteable. Edits to an existing script show only the changed members plus where they go, unless the full file is asked for.
2. **Minimal tokens:** SKILL.md body ≈150 lines max. Reference files are small and single-topic, and the AI opens at most what the task needs (usually 0–1). Replies are terse by default: no preamble, no recap. Only Teach mode uses the full lecturer shape.
3. **README** carries: "Recommended to use a Unity connector (if your AI workspace supports it)", pointing to Unity's official MCP Server (AI Assistant package, Unity 6.0+).
