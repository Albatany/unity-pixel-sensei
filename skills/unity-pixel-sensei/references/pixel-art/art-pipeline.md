# Art pipeline: sprites, Aseprite, animation, tilemaps

Verified: 2026-11-28 · [Aseprite Importer](https://docs.unity3d.com/Packages/com.unity.2d.aseprite@5.0/manual/index.html) · [Composite Collider 2D](https://docs.unity3d.com/Manual/2d-physics/collider/composite-collider/combine-colliders-composite-collider-2d.html)

## Sprites
- Sheets: Sprite Mode **Multiple** → Sprite Editor → Slice → *Grid By Cell Size* (e.g. 16×16) → Apply.
- Pack sprites that are drawn together into a **Sprite Atlas** (fewer draw calls, no bleeding). Unity 6.4+ can also build atlases at runtime (`SpriteAtlasManager.CreateSpriteAtlas`).
- Sorting: use **Sorting Layers** (Background, World, Player, FX, UI) and **Sorting Group** on multi-sprite characters. Top-down depth: Transparency Sort Mode **Custom Axis** (0, 1, 0) on the URP **Renderer 2D** asset (Built-In RP: Project Settings → Graphics), with sprite pivots at the feet.

## Aseprite (recommended)
- Package **2D Aseprite Importer** (`com.unity.2d.aseprite`): drop `.aseprite`/`.ase` files straight into Assets. It needs 2021.3.15f1+ and comes preinstalled in new 2D projects from 2021.3.28f1 / 2022.3.2f1.
- Import Mode **Animated Sprite** + Animation Clip enabled → it generates clips from Aseprite tags and a (read-only) Animator Controller. To customize, make your own Animator Controller and use the generated clips.
- Match the importer's Pixels Per Unit to the project PPU.

## Animation
- Frame animation: select the frames → drag into the Scene → Unity creates the clip and Animator. Set sample rate to the art's fps (8–12 is typical).
- Animator: parameters `speed` (float), `grounded` (bool), `jump` (trigger). Turn **Has Exit Time off** on gameplay transitions and set Transition Duration to 0 for crisp pixel animation.
- Drive it with cached parameter hashes: `static readonly int Speed = Animator.StringToHash("speed");`.

## Tilemaps
1. GameObject → 2D Object → Tilemap → Rectangular (Isometric/Hexagonal for those styles).
2. Window → 2D → Tile Palette → create a palette → drag the sliced sheet in to make tiles.
3. Use one Tilemap per layer: Ground, Decor, Foreground (higher sorting order).
4. **Rule Tiles** (auto-tiling) come from **2D Tilemap Extras** (`com.unity.2d.tilemap.extras`).
5. Collision: on the Ground tilemap add **Tilemap Collider 2D** + **Composite Collider 2D** (adds a Rigidbody2D: set Body Type **Static**). Merge the shapes:
   - Unity 6: Tilemap Collider 2D → **Composite Operation = Merge**.
   - 2022.3 and older: tick **Used By Composite**.
6. Unity 6.6: the Tile Palette can filter tilemaps by name and lock brushes to the active tilemap.
