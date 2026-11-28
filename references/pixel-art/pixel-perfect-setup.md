# Pixel-perfect setup (URP)

Verified: 2026-11-28 · [URP pixel perfect camera](https://docs.unity3d.com/Manual/urp/2d-pixelperfect-prep-sprites.html) · [component reference](https://docs.unity.com/en-us/engine/6000.6/manual/unity2d/2d-urp/2d-pixelperfect/ref)

## 1. Pick numbers once
- **PPU** (pixels per unit): one value for the whole game, e.g. 16 for 16×16 tiles. Every sprite uses it.
- **Reference resolution** that scales by whole numbers to 1920×1080: 320×180 (6×), 384×216 (5×), 480×270 (4×), 640×360 (3×).

## 2. Import settings (select all art → Inspector)
Texture Type **Sprite (2D and UI)** · Pixels Per Unit = PPU · Filter Mode **Point (no filter)** · Compression **None** · Generate Mip Maps **off**. Save as a Preset and add it to Project Settings → Preset Manager so new art imports correctly.
Sprite Editor: set Pivot to **Custom**, Pivot Unit Mode **Pixels**, so pivots sit on pixels.

## 3. Camera
1. Main Camera → Add Component → **Pixel Perfect Camera** (built into URP; the Universal 2D template already has it). Never install the `com.unity.2d.pixel-perfect` package in URP: it only works with the Built-In RP.
2. Asset Pixels Per Unit = PPU. Reference Resolution = your choice above.
3. **Grid Snapping**: *Pixel Snapping* (sprites snap to the pixel grid, cheap) or *Upscale Render Texture* (renders at reference resolution, then upscales: the most "authentic" look, and rotation stays pixelated).
4. **Crop Frame**: Letterbox/Pillarbox/Windowbox to keep integer scale on odd screens; Stretch Fill fills the screen (pick its Filter Mode).
5. Cinemachine: add the **Cinemachine Pixel Perfect** extension to the Cinemachine camera so its zoom respects the Pixel Perfect Camera.

## 4. Movement without shimmer
- Rigidbody2D: **Interpolate** on the player.
- Move in `FixedUpdate` with `linearVelocity` (6.0+) or `velocity` (≤2022.3), never `transform.position` on a physics body.
- Camera follow: Cinemachine (keeps damping smooth), or follow in `LateUpdate`.
- Scene view: set grid snap increment to `1/PPU` so placed objects land on pixels.

## Quick diagnosis
| Symptom | Usual cause |
|---|---|
| Blurry sprites | Filter Mode not Point, or compression on |
| Lines/gaps between tiles | Compression or mip maps on; no Sprite Atlas (add one, or set Padding); camera not pixel perfect |
| Jitter while moving | No interpolation, camera follows in `Update`, or non-integer scale (wrong reference resolution / Crop Frame) |
| Pixels of different sizes | Mixed PPU across sprites, or Stretch Fill without upscaling |
