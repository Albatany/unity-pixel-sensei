# Game systems: camera, scenes, managers, saves, audio, UI, dialogue

Pick the smallest item that solves the task. Templates live in `assets/templates/`.

## Camera
- Use Cinemachine. Cinemachine 3 (Unity 6 default): `using Unity.Cinemachine;`, add **Cinemachine Camera**, set Tracking Target = player, Position Control = Position Composer. Add **Cinemachine Confiner 2D** with a Polygon Collider 2D (set as trigger) to keep the view inside a level. Pixel art: add the **Cinemachine Pixel Perfect** extension.
- Cinemachine 2.x (2022.3 or older projects): `using Cinemachine;`, `CinemachineVirtualCamera`, Body = Framing Transposer.
- No Cinemachine: follow in `LateUpdate`.

## Scenes and persistent managers
- Load scenes with `SceneManager.LoadSceneAsync` (add every scene to the active Build Profile's scene list; on 2022.3 and older, File → Build Settings).
- A manager that must survive scene loads is a root GameObject with `DontDestroyOnLoad` and a duplicate guard (see `assets/templates/SceneFader.cs`).
- **Statics + Unity 6.6:** new projects don't reload the domain on Play, so reset every static (`Instance`, static events, static lists):
  ```csharp
  [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
  static void ResetStatics() => Instance = null;
  ```
  Unity 6.5+: or put `[AutoStaticsCleanup]` on a `partial` class (`using Unity.Scripting.LifecycleManagement;`).
- Long-running coroutines (fades, crossfades) belong on persistent managers, because a coroutine stops when its GameObject is disabled or destroyed.
- Anything time-based that must work while paused (`Time.timeScale = 0`) uses `Time.unscaledDeltaTime`.
- Don't add a singleton when a `[SerializeField]` reference works.

## Data
- ScriptableObjects for authored data (items, enemy stats, dialogue: `assets/templates/DialogueData.cs`).
- Unity 6.6+: `[SerializeField] Dictionary<TKey,TValue>` serializes natively (Inspector shows two columns). Older: two parallel lists, or a list of structs.

## Saving
- `assets/templates/SaveSystem.cs`: JSON in `Application.persistentDataPath`, write-then-swap so a crash can't corrupt the save.
- `JsonUtility` ignores Dictionary and properties. Save plain data classes, not MonoBehaviours.
- `PlayerPrefs` only for settings (volume, last level, high score).
- 6.4+: never save `GetInstanceID()` values (replaced by `EntityId`, and runtime ids aren't stable between sessions anyway). Save your own string ids.

## Audio
- `assets/templates/AudioManager.cs`: two music sources for crossfade, one SFX source using `PlayOneShot`.
- Volume sliders: route through an **AudioMixer** group and set an exposed parameter in decibels: `mixer.SetFloat("Music", Mathf.Log10(Mathf.Max(v, 0.0001f)) * 20f)`.

## UI
- uGUI (Canvas) for game UI is the simplest path. Canvas Scaler: Scale With Screen Size, using the pixel-art reference resolution.
- Text: TextMesh Pro (`TMP_Text`). Unity 6 includes it in the UI package; import TMP Essential Resources when prompted. Pixel fonts: import the TTF, create a TMP font asset with Render Mode **Raster** and Point filtering, sized to the font's native pixel size.
- UI Toolkit suits menus/tools. Choose it when the user asks or already uses it.
- Pause: `Time.timeScale = 0`, and drive UI animations on unscaled time.

## Dialogue and narrative
- `assets/templates/DialogueManager.cs`: typewriter text, the first press completes the line, the next press advances.
- Branching or story flags: start with a `HashSet<string>` of flags in a persistent manager plus conditions on lines. Move to Ink or Yarn Spinner only when the writing outgrows that.
- Block player movement while `dialogueManager.IsOpen`.
