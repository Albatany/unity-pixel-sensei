# Player controllers

Templates: `assets/templates/PlayerController2D.cs` (platformer), `assets/templates/TopDownController2D.cs`. Both target Unity 6.0+ and use the default project-wide actions.

## Input by version
| Version | Use |
|---|---|
| 6.0+ (new projects) | `InputSystem.actions.FindAction("Move", true)` (project-wide actions) or a `PlayerInput` component |
| 2021.3–2022.3 with the Input System | an `InputActionReference` field, or `PlayerInput` + generated C# class |
| Legacy projects | `Input.GetAxisRaw("Horizontal")`, only if Active Input Handling includes Input Manager |

Read input in `Update` (`WasPressedThisFrame` is per frame). Apply it in `FixedUpdate`.

## Platformer feel (what the template does, and why)
- **Coyote time** (~0.1 s): you can still jump just after walking off a ledge.
- **Jump buffer** (~0.1 s): a press slightly before landing still counts.
- **Variable height**: release early → halve upward speed.
- Snappier falls: Rigidbody2D Gravity Scale 3–4, or raise gravity only while falling.
- Ground check: `Physics2D.OverlapBox` at the feet on a Ground layer. More robust than collision callbacks, and it doesn't trigger on walls.
- Stop sliding on walls: give the player collider a Physics Material 2D with Friction 0.

## Hooking up animation (Lean)
```csharp
static readonly int Speed = Animator.StringToHash("speed");
[SerializeField] Animator animator;
[SerializeField] SpriteRenderer sprite;
// in Update, after reading input:
animator.SetFloat(Speed, Mathf.Abs(x));
if (x != 0f) sprite.flipX = x < 0f;
```

## Common add-ons (only when asked)
Dash: set velocity for 0.15 s with gravity 0, then a cooldown. Wall jump: a side OverlapBox plus a short input lock. One-way platforms: a Platform Effector 2D on the platform collider (Used By Effector on).
