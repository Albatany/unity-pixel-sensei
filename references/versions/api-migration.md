# API migration table

Verified: 2026-11-28 against Unity docs and release notes. Rows with a backticked id are checked by `scripts/audit_project.py` (same id and `since`). "since" = first Unity family where the old form is obsolete or wrong.

| id | old | new | since | severity | source |
|---|---|---|---|---|---|
| `rb-velocity` | `rb.velocity`, `velocityX/Y` | `rb.linearVelocity`, `linearVelocityX/Y` | 6.0 | warning | Unity 6.0 release notes (Physics 2D: "velocity is now linearVelocity"); [Rigidbody2D.linearVelocity](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Rigidbody2D-linearVelocity.html) |
| `rb-drag` | `rb.drag`, `rb.angularDrag` | `rb.linearDamping`, `rb.angularDamping` | 6.0 | warning | Unity 6.0 release notes; [Rigidbody2D.linearDamping](https://docs.unity3d.com/ScriptReference/Rigidbody2D-linearDamping.html) |
| `rb2d-iskinematic` | `rb2d.isKinematic = true` | `rb2d.bodyType = RigidbodyType2D.Kinematic` | 6.0 | warning | Unity 6.0 release notes ("Rigidbody2D.isKinematic is deprecated"). 3D `Rigidbody.isKinematic` is still current. |
| `find-object-of-type` | `FindObjectOfType<T>()`, `FindObjectsOfType<T>()` | `FindAnyObjectByType<T>()`, `FindObjectsByType<T>(FindObjectsSortMode.None)` | 6.0 | warning | [Upgrade to Unity 6.0](https://docs.unity.com/en-us/engine/6000.0/manual/upgrade-guides/upgrade-guide-unity6) (obsolete since 2023.1) |
| `find-first-object` | `FindFirstObjectByType<T>()` | `FindAnyObjectByType<T>()` | 6.4 | warning | [InstanceID → EntityId migration](https://docs.unity3d.com/Manual/instanceid-to-entityid-migration.html); [6.6 ref](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/object/findfirstobjectbytype) |
| `instance-id` | `GetInstanceID()`, `int` object ids | `GetEntityId()`, `EntityId` keys | 6.4 | warning (error 6.5+) | [InstanceID → EntityId migration](https://docs.unity3d.com/Manual/instanceid-to-entityid-migration.html): deprecated 6.4, compile errors 6.5 |
| `legacy-input` | `Input.GetAxis/GetKey/GetButton…` | Input System: `InputAction`, `PlayerInput`, `InputSystem.actions` | 2019.4 | info; error if Active Input Handling = Input System only | [Input System install](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.18/manual/Installation.html); Unity 6 makes it the default ([Unity Learn](https://learn.unity.com/tutorial/6712ae08edbc2a05a71b5446)) |
| `cm-namespace` | `using Cinemachine;` | `using Unity.Cinemachine;` | 2022.3 | error (with Cinemachine 3.x) | [Upgrade from Cinemachine 2](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineUpgradeFrom2.html) |
| `cm-vcam` | `CinemachineVirtualCamera`, `CinemachineFreeLook` | `CinemachineCamera` | 2022.3 | warning (with Cinemachine 3.x) | same; CM3 needs 2022.3+, default in Unity 6 |
| `light2d-experimental` | `using UnityEngine.Experimental.Rendering.Universal;` | `using UnityEngine.Rendering.Universal;` | 2021.3 | warning | [URP 12 Light2D](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@12.0/api/UnityEngine.Rendering.Universal.Light2D.html) (`[MovedFrom]` the experimental namespace) |
| `lowlevel-physics2d` | `UnityEngine.LowLevelPhysics2D` | `Unity.U2D.Physics` (PhysicsCore2D) | 6.5 | warning | [Upgrade to Unity 6.5](https://docs.unity3d.com/Manual/UpgradeGuideUnity65.html) |
| `urp-execute` | `ScriptableRenderPass.Execute(ScriptableRenderContext, ref RenderingData)` (Compatibility Mode) | `RecordRenderGraph(RenderGraph, ContextContainer)` | 6.0 | warning (error 6.4+) | Render Graph is the URP 17 default ([URP upgrade](https://docs.unity3d.com/Manual/urp/upgrade-guide-unity-6-1.html)); 6.3 hides Compatibility Mode behind `URP_COMPATIBILITY_MODE`, 6.4 removes it ([planned breaking changes 6.4](https://discussions.unity.com/t/planned-breaking-changes-in-unity-6-4/1682100)) |
| `static-reset` | `static Instance` never reset | reset in `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]`; 6.5+: or `[AutoStaticsCleanup]` on a `partial` type | 6.6 | info | [New in 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/whats-new/unity66): new projects default to **Reload Scene only** (no domain reload); [AutoStaticsCleanup](https://docs.unity3d.com/ScriptReference/Unity.Scripting.LifecycleManagement.AutoStaticsCleanupAttribute.html) |
| - | TextMesh Pro package `com.unity.textmeshpro` | built into `com.unity.ugui` 2.0 (same `TMPro` namespace) | 6.0 | info | [uGUI 2.0 changelog](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/changelog/CHANGELOG.html) (merged in 2023.2) |
| - | 2D Pixel Perfect package in a URP project | URP's built-in **Pixel Perfect Camera** | URP | error-prone | [URP pixel perfect](https://docs.unity3d.com/6/Documentation/Manual/urp/2d-pixelperfect.html): the package works only with Built-In RP |
| - | Built-In Render Pipeline for new projects | URP (2D Renderer) | 6.5 | info | [Upgrade to 6.5](https://docs.unity3d.com/Manual/UpgradeGuideUnity65.html): BiRP deprecated, supported through 6.7 LTS |
| - | Custom `Dictionary` serialization wrappers | `[SerializeField] Dictionary<TKey,TValue>` | 6.6 | info | [New in 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/whats-new/unity66) |

## Cross-version safe picks

- Finding objects: `FindAnyObjectByType<T>()` works on 2022.3 LTS and every Unity 6 version. If it doesn't exist in an older project, `FindObjectOfType<T>()` is correct there.
- Physics: on 2022.3 or older use `velocity`. On 6.0+ use `linearVelocity`. Never mix them in one answer without a version tag.
- Prefer `[SerializeField]` references set in the Inspector over any `Find*` call.
