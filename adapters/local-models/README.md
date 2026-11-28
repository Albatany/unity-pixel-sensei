# Use Unity Pixel Sensei with local models

Two routes. Pick by the tool you run.

## A. An agent that reads skills (best)
OpenCode, Goose, Cline, Continue, Kilo, Roo and similar agents read `SKILL.md` folders and can run the helper scripts, even when they're backed by a local model (Ollama, LM Studio, llama.cpp server).
```bash
npx skills add Albatany/unity-pixel-sensei
```
Or copy `skills/unity-pixel-sensei/` into the agent's skills folder (see its docs).

## B. Plain chat with a local model (system prompt)
Models in Ollama / LM Studio / Open WebUI don't load skills by themselves. Use a compiled prompt:

| File | Size | Use with |
|---|---|---|
| [`dist/system-prompt-lite.md`](../../dist/system-prompt-lite.md) | ~5k tokens (core tables, debugging, AceBreaker) | models with 12k+ context; `dist/Modelfile` sets 16k |
| [`dist/system-prompt-full.md`](../../dist/system-prompt-full.md) | ~14k tokens | 32k+ context models |

### Ollama
```bash
ollama create unity-sensei -f dist/Modelfile   # edit FROM in dist/Modelfile to use another model
ollama run unity-sensei
```
For the full prompt, copy `dist/Modelfile`, paste the contents of `system-prompt-full.md` between the `"""` lines, and raise `num_ctx` to 32768.

### LM Studio / Open WebUI / Jan
Paste `system-prompt-lite.md` (or `-full`) into the **System Prompt** field of a new chat or preset. Set the context length to at least 12k (lite) or 32k (full).

## Tips for small models
- Say your Unity version in the first message ("Unity 6.3"): small models follow the Version Gate more reliably when they don't have to ask.
- Ask for one thing per message. The lite prompt leaves out the pixel-art pipeline, lighting and systems references, so paste the error line and the script.
