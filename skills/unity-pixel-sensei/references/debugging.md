# Debugging decision trees

Always: ask for the exact console line (it includes `File.cs:line`) and that script. Answer as cause (1-2 lines) → fix → how to avoid it.

## NullReferenceException
1. Read `Script.cs:line` → which variable is null?
2. `[SerializeField]` not assigned in the Inspector (most common). Or it's assigned on the prefab but not the scene instance.
3. `GetComponent<T>()` on an object that doesn't have T → add `[RequireComponent(typeof(T))]`.
4. Order: you used it in `Awake` before another script set it → set your own refs in `Awake`, read other objects' refs in `Start`.
5. A destroyed object: it was destroyed on scene load; check `if (obj)` (Unity's null check also covers destroyed objects).

## `InvalidOperationException: You are trying to read Input using the UnityEngine.Input class…`
Active Input Handling is Input System only (the Unity 6 default) but code calls `Input.*`. Fix: port to the Input System (`references/systems/player-controller.md`), or set Project Settings → Player → Active Input Handling = **Both** while migrating (the Editor restarts).

## "Obsolete" warnings / errors after upgrading
Run `python scripts/audit_project.py <project>`, or match the message against `references/versions/api-migration.md`. Accept the API Updater prompt first, since it fixes most renames automatically.

## Blurry or shimmering pixel art
Filter Mode Point? Compression None? Mip maps off? Same PPU everywhere? Pixel Perfect Camera present (URP built-in, no 2D Pixel Perfect package)? Reference resolution scales by whole numbers? → `references/pixel-art/pixel-perfect-setup.md`.

## Jittery player or camera
- Moving a Rigidbody2D through `transform.position` → move with `linearVelocity` / `MovePosition` in `FixedUpdate`.
- Rigidbody2D Interpolate off → turn it on.
- Camera follows in `Update` → Cinemachine, or `LateUpdate`.
- Physics step vs high refresh rate: interpolation fixes it, so don't lower Fixed Timestep blindly.

## Falls through the floor / misses collisions
Fast objects: Collision Detection **Continuous**. Check the layers in the Layer Collision Matrix (Project Settings → Physics 2D). The tilemap needs Tilemap Collider 2D (+ Composite with Merge on Unity 6). Triggers don't stop movement: Is Trigger must be off for solid ground.

## OnTrigger/OnCollision never fires
At least one of the pair needs a Rigidbody2D. Use the 2D versions (`OnTriggerEnter2D(Collider2D other)`), check the exact signature, layers, and that Is Trigger is set on the right collider.

## State carries over between Play sessions (Unity 6.6)
Statics aren't reset (no domain reload by default in new 6.6 projects). Reset them in a `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` method, or turn domain reload back on in Project Settings → Editor → Enter Play Mode Settings.

## Coroutine stops halfway
Its GameObject got disabled/destroyed (e.g. a scene change). Run it on a persistent manager. Pausing with `timeScale = 0` freezes `WaitForSeconds` → use `WaitForSecondsRealtime` / `unscaledDeltaTime`.

## Works in the Editor, broken in the build
Scene missing from the Build Profile scene list; `Resources`/path assumptions; Editor-only code not wrapped in `#if UNITY_EDITOR`; Debug UI hiding errors → check the Player log.
