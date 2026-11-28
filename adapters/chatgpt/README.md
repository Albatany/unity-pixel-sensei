# Use Unity Pixel Sensei in ChatGPT / Codex

ChatGPT and Codex read the same open **Agent Skills** format (`SKILL.md`), so nothing needs converting.

## ChatGPT (skills)
1. Download [`dist/unity-pixel-sensei.zip`](../../dist/unity-pixel-sensei.zip) from this repo (or from the latest GitHub Release).
2. In ChatGPT open **Skills → Create → Upload from your computer** and pick the zip.
3. Start a chat: *"Teach me how to make a pixel-perfect camera in Unity 6.3"*. ChatGPT loads the skill when it's relevant.

Skills created on the web and in the desktop app may not sync; upload it where you use it.

## Codex CLI / IDE
```bash
npx skills add Albatany/unity-pixel-sensei        # installs into supported agents
# or manually:
mkdir -p ~/.codex/skills && cp -r skills/unity-pixel-sensei ~/.codex/skills/
```

## Plugin directories (Agent Plugins 1.0)
The repo root has a `plugin.json` (Agent Plugins 1.0), so clients that support the standard can install the whole repo as a plugin:
```bash
npx plugins add Albatany/unity-pixel-sensei
```
