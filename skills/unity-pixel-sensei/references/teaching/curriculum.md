# Curriculum: zero to a shipped 2D pixel-art game (12 modules)

Target: Unity 6.3 LTS (adjust per Version Gate). Each module = one lesson + one mini project. Final deliverable: a playable build on itch.io.

| # | Module | Learner can… | Mini project | Key references |
|---|---|---|---|---|
| 1 | Unity tour & project setup | Install via Hub, create a Universal 2D project, use Scene/Game/Hierarchy/Inspector/Project | Place sprites and build a static scene | version-matrix |
| 2 | C# in Unity | Write a MonoBehaviour, use `Awake/Start/Update/FixedUpdate`, `[SerializeField]`, the console | A blinking light using a timer | lecturer-playbook |
| 3 | Pixel-perfect pipeline | Import settings, PPU, Pixel Perfect Camera, sprite atlas | A crisp, jitter-free test room | pixel-perfect-setup |
| 4 | Input & movement | Input System actions, Rigidbody2D, `linearVelocity` | A top-down walker | player-controller |
| 5 | Platformer physics | Ground check, jump, coyote time, buffer, colliders, layers | A one-screen platformer | player-controller |
| 6 | Tilemaps & level design | Tile Palette, Rule Tiles, Tilemap Collider + Composite | A 3-room level | art-pipeline |
| 7 | Animation | Aseprite import, Animator states, parameters, flipping | An animated player (idle/run/jump) | art-pipeline |
| 8 | Camera & feel | Cinemachine 3, Confiner 2D, screen shake (Impulse), parallax | A scrolling level with parallax | game-systems |
| 9 | Game loop & UI | Health, death/respawn, score, pause, TMP UI, scenes | Menu → level → game over | game-systems |
| 10 | Audio & atmosphere | AudioManager, mixer sliders, 2D lights, post-processing | A moody night scene with music | lighting-atmosphere |
| 11 | Data, saves, dialogue | ScriptableObjects, JSON saves, dialogue boxes | An NPC conversation + save/continue | game-systems |
| 12 | Polish & ship | Profiler basics, build settings/profiles, WebGL build, itch.io page | Publish the game | upgrade-playbook |

## Assessment ideas
- Weekly: a 5-question quiz (recall + "what breaks if…").
- Mid-course: code review of the module 5 project (correctness → readability → performance).
- Final: playable build + a short devlog explaining one system they built and one bug they fixed.

## Adapting
- Short workshop (1 day): modules 1, 3, 4, 6.
- Intro game-programming course: emphasize modules 2, 5, 9, 11 and require clean C#.
- Art-focused learners: emphasize 3, 6, 7, 10 and provide finished scripts from `assets/templates/`.
