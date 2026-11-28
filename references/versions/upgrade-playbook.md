# Upgrade playbook

1. **Back up first.** Commit to git (add a Unity `.gitignore`: ignore `Library/ Temp/ Logs/ obj/ Build*/`). Upgrading is one-way for the Library cache.
2. **Pick the target.** Shipping or a class project: latest LTS (6.3). Want 6.6 features: 6.6. Big jumps (2021→6.x): go via each LTS if packages are heavy, so you fix warnings before they become errors.
3. **Update packages before opening in the new version** (Package Manager → Updates), including Asset Store packages.
4. **Open in the new editor** → accept the **API Updater** prompt. It rewrites most renames (velocity, damping, namespaces). Then check what it couldn't do.
5. **Audit:** `python scripts/audit_project.py <project> --format markdown`. Fix in order: errors → warnings → info.
6. **Fix by area:**
   - Input: if Active Input Handling = Input System only, legacy `Input.*` throws. Port to Input System, or temporarily set **Both** (Project Settings → Player → Active Input Handling) and port later.
   - Cinemachine 2→3: change the code first (`Unity.Cinemachine`, `CinemachineCamera`), then use the upgrade button in any old virtual camera's Inspector to convert the project data, prefabs included.
   - Pixel art in URP: remove the `com.unity.2d.pixel-perfect` package and use URP's Pixel Perfect Camera.
   - 6.4/6.5: replace `GetInstanceID()` and `int` object-id dictionaries with `EntityId`.
   - URP custom render passes (pixelation, palette, CRT effects): 6.4 removed Compatibility Mode, so port `Execute(...)` to `RecordRenderGraph(...)` (Unity's Render Graph samples in the URP package show the pattern).
   - 6.6 (new projects or if you turn domain reload off): reset statics (see below).
7. **Play-test every scene**, then make a build. Editor-only issues hide until build.

## Static reset (Unity 6.6 default, or Enter Play Mode without domain reload)
```csharp
public static GameManager Instance { get; private set; }

[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
static void ResetStatics() => Instance = null; // statics survive Play sessions without a domain reload
```
Unity 6.5+ alternative: mark the type `partial` and add `[AutoStaticsCleanup]` (namespace `Unity.Scripting.LifecycleManagement`) to the type or the static members; mark members that must persist with `[NoAutoStaticsCleanup]`.
Also unsubscribe static events and clear static lists in the same method. Unity 6.6's Project Auditor (with Roslyn analyzers) lists static fields that may need this.
