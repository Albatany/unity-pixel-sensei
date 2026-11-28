# 2D lighting and atmosphere (URP 2D Renderer)

Verified: 2026-11-28 · [New in 6.5](https://docs.unity.com/en-us/engine/6000.5/manual/whats-new/unity65) · [New in 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/whats-new/unity66)

## Setup
- The project must use URP with the **2D Renderer** (Universal 2D template). Lights: GameObject → Light → 2D → Global / Spot / Freeform / Sprite.
- Start with one **Global Light 2D** at low intensity (0.2–0.4, slightly blue for night), then add Spot lights for warm sources.
- Sprites need the default **Sprite-Lit-Default** material to receive light. Sprite-Unlit ignores lights, which suits UI and glowing FX.
- Shadows: add **Shadow Caster 2D** to walls/props; enable Shadows on the light. Unity 6.6: GPU-skinned sprites can cast shadows.
- Normal maps (secondary texture `_NormalMap` in the Sprite Editor) give pixel art depth; keep them low-contrast.
- Code namespace: `UnityEngine.Rendering.Universal` (2019.4-era tutorials use `UnityEngine.Experimental.Rendering.Universal`).

## Version notes
- 6.4: custom 2D render passes (Scriptable Renderer Features for 2D).
- 6.5: custom light shapes (`Light2DProvider`) and shadow shapes (`ShadowShape2DProvider`).
- 6.6: choose which lights affect which objects with **rendering layers** as well as sorting layers; strip unused 2D light shader variants.

## Atmosphere recipe (moody narrative pixel art)
1. Limited palette (16–32 colors). Darken backgrounds, keep the player brightest.
2. Global Light 2D dim and cool; warm Spot lights on lamps and windows; flicker by animating intensity (±10%).
3. Global Volume → Bloom (low intensity, high threshold), Vignette (0.2–0.35), Color Adjustments for mood. Keep bloom subtle: it softens pixel edges.
4. Parallax layers (far = slower) and particle dust/rain with Point-filtered particle textures at the project PPU.
5. Fades and transitions on unscaled time so they still play while the game is paused.
