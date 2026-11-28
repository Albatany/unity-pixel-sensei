<p align="center">
  <img src="docs/assets/banner.svg" alt="Unity Pixel Sensei: stop your AI from writing Unity 2019 code" width="100%">
</p>

<p align="center">
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-ff3b6b"></a>
  <img alt="Unity 2019.4 to 6.6" src="https://img.shields.io/badge/Unity-2019.4%20→%206.6-2ec4b6">
  <img alt="Verified" src="https://img.shields.io/badge/facts%20verified-2026--11--28-ffd166">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-blue"></a>
  <a href="https://github.com/Albatany/unity-pixel-sensei/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/Albatany/unity-pixel-sensei?style=flat&color=yellow"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.id.md">Bahasa Indonesia</a>
</p>

# Unity Pixel Sensei

**An AI skill that turns Claude, ChatGPT, Codex, Cursor, Copilot, Gemini CLI or a local model into a Unity 2D pixel-art tutor that knows which Unity version you're on, and writes lean, senior-level C# for it.**

Most Unity tutorials were recorded for older versions, and most AI assistants learned from them. So you get `rb.velocity` in Unity 6, `using Cinemachine;` with Cinemachine 3, and `Input.GetAxis` in a project that only has the new Input System, which throws at runtime. Sensei checks your version first, then answers for *that* version.

> **Recommended to use a Unity connector (if your AI workspace supports it).**
> Unity's official [MCP Server](https://unity.com/blog/unity-ai-mcp-how-to-get-started) (in the AI Assistant package, Unity 6.0+, needs a Unity AI subscription or trial) lets your AI read your scene, console and project directly. Sensei then checks instead of guessing. Without a connector, everything still works: paste your error or script.

---

## Before / after (illustrative)

You ask: *"make my player move and jump"* in a Unity 6.3 project.

```csharp
// ❌ Typical answer trained on 2019-era tutorials
float h = Input.GetAxis("Horizontal");          // throws: project uses the Input System only
rb.velocity = new Vector2(h * speed, rb.velocity.y); // obsolete in Unity 6
```

```csharp
// ✅ Unity Pixel Sensei: Unity 6.0+ (assumed 6.3 LTS, stated in one line)
move = InputSystem.actions.FindAction("Move", true);       // default project-wide actions
rb.linearVelocity = new Vector2(move.ReadValue<Vector2>().x * moveSpeed, rb.linearVelocity.y);
```
…plus coyote time, jump buffering, the Editor setup steps, and one line on what it skipped. Full script: [`PlayerController2D.cs`](skills/unity-pixel-sensei/assets/templates/PlayerController2D.cs).

## What it does

| | |
|---|---|
| 🧭 **Version Gate** | Reads your version (from what you say, `ProjectVersion.txt`, or a detector script) before writing a single line. Unknown? It assumes **6.3 LTS** and tells you. |
| 🛠 **Build mode** | Complete, copy-pasteable scripts plus short Editor steps. |
| 🎓 **Teach mode** | Lecturer flow: objective → concept + why → worked example → exercise → quiz → next step. A 12-module curriculum from zero to an itch.io release. Answers in your language (Bahasa Indonesia welcome). |
| 🔁 **Upgrade mode** | Paste code from an old YouTube tutorial and get it back fixed, plus an `old → new · why · since` table. |
| 🐞 **Debug mode** | Decision trees for NullReference, Input System exceptions, blurry or jittery pixel art, statics that survive Play mode (Unity 6.6) and more. |
| 🥷 **AceBreaker mode** | Opt-in house style from the author's own shipped pixel-art games: persistent managers, unscaled-time fades, juicy UI, moody lighting. |
| ✂️ **Lean Code** | "Lazy senior dev" rules inspired by *ponytail*: the smallest complete solution, Unity built-ins first, no speculative abstractions, comments only for the *why*. |
| 🪶 **Token-light** | SKILL.md is ≈1.5k tokens. 12 focused reference files (≈700 tokens each) load only when needed. Edits show only the changed code. |
| 🔍 **Project auditor** | `audit_project.py` scans your C# for APIs that are outdated *for your version* (13 rules, each traced to Unity docs). |
| 🎨 **Pixel-art depth** | PPU strategy, import settings, URP Pixel Perfect Camera, Aseprite Importer, tilemaps + Rule Tiles, 2D lights, atmosphere recipes. |

## Install

| Where | How |
|---|---|
| **Claude Code** | `/plugin marketplace add Albatany/unity-pixel-sensei` then `/plugin install unity-pixel-sensei@unity-pixel-sensei` |
| **Claude app** (web/desktop) | Upload [`dist/unity-pixel-sensei.zip`](dist/unity-pixel-sensei.zip) in your Skills settings |
| **ChatGPT** | Skills → Create → *Upload from your computer* → [`dist/unity-pixel-sensei.zip`](dist/unity-pixel-sensei.zip) · [guide](adapters/chatgpt/README.md) |
| **Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Goose, Cline…** | `npx skills add Albatany/unity-pixel-sensei` |
| **Agent Plugins 1.0 clients** | `npx plugins add Albatany/unity-pixel-sensei` (root [`plugin.json`](plugin.json)) |
| **Ollama** | `ollama create unity-sensei -f dist/Modelfile` · [guide](adapters/local-models/README.md) |
| **LM Studio / Open WebUI / any chat** | Paste [`dist/system-prompt-lite.md`](dist/system-prompt-lite.md) (≈5k tokens) or [`-full`](dist/system-prompt-full.md) (≈14k) as the system prompt |
| **Manual** | Copy [`skills/unity-pixel-sensei/`](skills/unity-pixel-sensei) into your agent's skills folder (e.g. `~/.claude/skills/`, `.github/skills/`, `~/.codex/skills/`) |

One `SKILL.md` follows the open [Agent Skills](https://agentskills.io/specification) standard, so the same folder works everywhere above.

## Try it

```text
Teach me tilemaps with collision in Unity 6.3. I'm a beginner. Pakai Bahasa Indonesia ya.
This tutorial code is from 2021, make it work in Unity 6.6: <paste>
My pixel art looks blurry and shimmers when the camera moves.
Add a dialogue system with a typewriter effect, AceBreaker style.
Make a 5-question quiz about Rigidbody2D for my class.
```

Claude Code slash commands: `/sensei-lesson`, `/sensei-upgrade`, `/sensei-audit`, `/sensei-pixel-setup`, `/sensei-acebreaker`.

## The auditor

```bash
python skills/unity-pixel-sensei/scripts/audit_project.py path/to/MyGame
```
Real output (long lines trimmed) on a demo project with tutorial-era code:
```text
Unity 6.6: 2 error, 3 warning, 1 info
[error  ] Assets/Scripts/PlayerMovement.cs:2   Cinemachine 3 moved to the Unity.Cinemachine namespace.  -> using Unity.Cinemachine;
[error  ] Assets/Scripts/PlayerMovement.cs:11  Legacy UnityEngine.Input call. Throws InvalidOperationException: Active Input Handling is Input System only.
[warning] Assets/Scripts/PlayerMovement.cs:12  Rigidbody(2D).velocity was renamed in Unity 6.  -> Use linearVelocity (linearVelocityX/Y).
[warning] Assets/Scripts/PlayerMovement.cs:13  FindObject(s)OfType is obsolete since Unity 6.  -> Use FindAnyObjectByType / FindObjectsByType(...)
[warning] Assets/Scripts/PlayerMovement.cs:13  Replaced by CinemachineCamera in Cinemachine 3.
[info   ] Assets/Scripts/PlayerMovement.cs:6   New Unity 6.6 projects skip domain reload: statics keep values between Play sessions.
```
Python 3.8+, no dependencies. `--version` accepts `6.3`, `6000.3.2f1` or `2022.3`. `--format markdown|json` for reports and CI.

## Version coverage

| Version | Highlights Sensei knows about |
|---|---|
| 2019.4 – 2022.3 LTS | Experimental → `Rendering.Universal` 2D namespace, Aseprite Importer arrival, Cinemachine 2 vs 3 |
| 6.0 LTS | `linearVelocity` / `linearDamping`, `bodyType`, `FindAnyObjectByType`, Input System default, TMP inside uGUI, Render Graph |
| 6.3 LTS | Box2D v3 low-level 2D physics, 3D meshes in the 2D renderer |
| 6.4 – 6.5 | `EntityId` replaces InstanceID, URP Compatibility Mode removed, `PhysicsCore2D`, custom 2D lights & shadows, Built-In RP deprecated, `[AutoStaticsCleanup]` |
| 6.6 | No domain reload by default (reset your statics!), serialized `Dictionary`, 2D light rendering layers |

Full table with sources: [`api-migration.md`](skills/unity-pixel-sensei/references/versions/api-migration.md) · [`version-matrix.md`](skills/unity-pixel-sensei/references/versions/version-matrix.md). Newer than 6.6? Sensei says so instead of inventing APIs.

## Repo layout

```text
skills/unity-pixel-sensei/   the skill: SKILL.md, references/, scripts/, assets/templates/, evals/
commands/                    Claude Code slash commands
dist/                        built zip, system prompts, Ollama Modelfile (python tools/build.py)
adapters/                    ChatGPT and local-model guides
tools/ tests/                validator, build, test suite (CI runs them on every push)
```

## FAQ

**Does it only work with Claude?** No. The skill is plain Markdown in the open Agent Skills format; see the install table.
**Is the C# tested?** CI compiles all templates (against Unity API stubs) and checks them for outdated APIs. They target Unity 6.x. Test in your editor too, and please open an issue if something breaks.
**Where do the version facts come from?** Unity's docs, upgrade guides and release notes, linked row by row. Found a mistake? Use the *Version fact* issue template.
**Unity 6.7 / Unity 7?** Not verified yet. Sensei tells you so. PRs with sources are welcome.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Run `pip install -r requirements-dev.txt && pytest && python tools/validate.py && python tools/build.py`.

## Credits

Made by **Albatany** ([AceBreaker](https://github.com/Albatany)): game-programming student, pixel artist and developer.
Lean Code rules inspired by the *ponytail* skill. Built on the open [Agent Skills](https://agentskills.io) and [Agent Plugins](https://vercel.com/blog/introducing-agent-plugins) standards.
Not affiliated with or endorsed by Unity Technologies. "Unity" is a trademark of Unity Technologies.

If Sensei saved you from one `velocity` error, a ⭐ helps other devs find it.

MIT © 2026 Albatany
