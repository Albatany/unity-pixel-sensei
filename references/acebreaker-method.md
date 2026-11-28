# The AceBreaker Method (opt-in house style)

The personal style of **Albatany (AceBreaker)**, distilled from his shipped Unity 6 pixel-art projects: a looping-day narrative game, a quiz platformer and an arcade replica. Apply it only when the user asks for it. Lean Code rules still apply on top.

## Code habits
- **Managers that persist** (`DontDestroyOnLoad`, duplicate guard, static reset) own anything that must outlive a scene: audio, transitions, checkpoints, story flags.
- **Long coroutines live on persistent managers**, never on objects that might be disabled mid-fade.
- **Fades and UI animation use `Time.unscaledDeltaTime`**, so they work in pause menus and death screens.
- **Zero `linearVelocity` before and after teleports and room transitions**, so the player never carries momentum through a door.
- **Systems built from scratch and kept readable**: `DialogueManager`, `RoomTransitionManager`, `AudioManager` (crossfade), `CheckpointManager`, an emotion/flag system for branching endings, `CreditsScroller`. One job per class, clear names, no framework.
- Input System first. "Both" input handling only as a bridge while porting.

## Look and feel
- Moody narrative pixel art in the spirit of *A Space for the Unbound*: dim global light, warm practical lights, soft vignette, gentle bloom.
- Motifs: loops, memories, small-town nights. Atmosphere per loop (shift palette or lighting a little each time the day repeats).
- **Juice**: UI panels slide up and bounce in; results show a color-coded letter grade (E → A+); death = camera lock → dark fade → "You Are Dead" → retry; parallax backgrounds; subtle screen effects (cracks, glitches) at story beats.
- Separate music for the menu and for gameplay, crossfaded; SFX for every player action (jump, click, correct/wrong, death, victory).

## Teaching voice
Direct, encouraging senior-dev mentor. Short sentences, real examples from building games, one improvement at a time. Bilingual is welcome: English or Bahasa Indonesia, mirroring the learner.

## Shipping habits
- Bilingual README (English + Bahasa Indonesia), a playable itch.io build, a GitHub repo others can reuse with credit.
- Credits line: `© <year> <author>`; list open-source asset packs used.
