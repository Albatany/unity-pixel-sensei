# Unity version matrix (2D focus)

Verified: 2026-11-28. Internal numbers: Unity 6.N = `6000.N`. Support status from [unity.com/releases/unity-6-releases](https://unity.com/releases/unity-6-releases).

| Version | Type / support | What matters for 2D / pixel art |
|---|---|---|
| 2019.4 LTS | out of support | URP 7: 2D lights and Pixel Perfect Camera live in `UnityEngine.Experimental.Rendering.Universal`. Input System 1.0 era. Many old YouTube tutorials. |
| 2020.3 LTS | out of support | URP 10. Legacy Input still the default. |
| 2021.3 LTS | out of support | URP 12: 2D classes in `UnityEngine.Rendering.Universal`. Aseprite Importer needs 2021.3.15f1+ (preinstalled in new 2D projects from 2021.3.28f1). |
| 2022.3 LTS | out of support | Cinemachine 3 possible (needs 2022.3+). Aseprite Importer preinstalled from 2022.3.2f1. |
| 6.0 LTS | supported through Oct 2026 (ended) | `velocity`→`linearVelocity`, `drag`→`linearDamping`; `isKinematic` deprecated; `FindObjectOfType` obsolete; Input System is the default; Cinemachine 3 default; TMP built into uGUI; Build Profiles replace Build Settings; `Rigidbody2D.Slide`; URP Render Graph by default (old passes run in Compatibility Mode). |
| 6.1 | update (superseded) | Aseprite Importer 1.2. |
| 6.2 | update (superseded) | Sprite Editor: preview changes in the Scene view. |
| 6.3 LTS | **current LTS, until Dec 2027** | Low-level 2D physics API (Box2D v3). 2D Renderer can render Mesh/Skinned Mesh Renderers with sprites ("Render 3D as 2D"). **Default assumption when the version is unknown.** |
| 6.4 | update | `InstanceID`→`EntityId` (deprecated); `FindFirstObjectByType` deprecated; **URP Compatibility Mode removed**: custom passes need Render Graph; custom 2D render passes in URP; runtime sprite atlases (`SpriteAtlasManager.CreateSpriteAtlas`). |
| 6.5 | update (Jun 2026) | Obsolete InstanceID APIs = compile errors; `LowLevelPhysics2D`→`PhysicsCore2D` (`Unity.U2D.Physics`); custom 2D lights/shadows (`Light2DProvider`, `ShadowShape2DProvider`); `Graphics.RenderSprite`; sprite BlendShape API; 2D Profiler module; Built-In RP deprecated; `[AutoStaticsCleanup]` resets statics without domain reload. |
| 6.6 | update (Sep 2026), last before 6.7 LTS | New projects: **Reload Scene only** on Play (no domain reload, so statics persist); `[SerializeField] Dictionary` works; new Hierarchy window by default; 2D lights filter by rendering layers; GPU-skinned sprites cast 2D shadows; Delaunay sprite mesh; 2D Animation/Tilemap/2D Graphics profiler modules. |
| 6.7 LTS / Unity 7 | not verified by this skill | Say so; check the official "What's new" and upgrade guide before answering. |

Release dates: 6.5 = 2026-06-15 (release notes 6000.5.0f1), 6.6 = early Sep 2026 (Unity Discussions announcement). Sources: what's-new pages for [6.3](https://docs.unity3d.com/Manual/WhatsNewUnity63.html), [6.4](https://docs.unity3d.com/6000.4/Documentation/Manual/WhatsNewUnity64.html), [6.5](https://docs.unity.com/en-us/engine/6000.5/manual/whats-new/unity65), [6.6](https://docs.unity.com/en-us/engine/6000.6/manual/whats-new/unity66); [Aseprite Importer](https://docs.unity3d.com/Packages/com.unity.2d.aseprite@1.1/manual/index.html); [Cinemachine 3](https://unity.com/blog/engine-platform/see-whats-new-with-cinemachine-3).

## Guessing a tutorial's version
Video/article year → likely editor: 2019–20 → 2019.4/2020.3; 2021–22 → 2021.3; 2023 → 2022.3; late 2024+ → Unity 6. Signs it's pre-6: `rb.velocity`, `FindObjectOfType`, `using Cinemachine;`, `Input.GetAxis`, "Build Settings".
