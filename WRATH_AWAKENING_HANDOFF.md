# Wrath awakening: handoff

Second class awakening ("The Warden's Oath"). The brief and the Phase 0 audit are in
[WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md). It is built on the Lust system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).

Status: Phase 1 done (Lobby v382, not published). Wrath has no clips or sequence yet, so it never plays: `Find` skips
it and `CanPlay("Wrath")` is false.

## Stage (Phase 1)

`Workspace.RoleBoard.Awakening.Wrath`:

- The markers are copies of the Lust marker parts: anchored, Transparency 1, CanCollide, CanTouch and CanQuery off.
- Stage parts are red D8392E. PlayerMark is grey D2D2D0, and the camera parts are yellow F0C850 with a `FieldOfView`
  attribute.

### `Stage`

| Marker | Floor position | Facing | Use |
| --- | --- | --- | --- |
| `WrathStart` | -71.49, 80.18 | +X | his seated showcase spot (reference only; the code starts from the showcase pivot) |
| `StandMark` | -69.80, 80.18 | +X | where he stands after rising, with his feet clear of the bench front (-70.2) |
| `GrabMark` | -64.30, 80.18 | +X | where he stops to grab. Attribute `ReferenceScale` 1.16 |
| `PlayerMark` | -62.00, 80.18 | **-X** | the player proxy, facing Wrath |

### `Cameras`

| Camera | Eye | Looks at | FOV |
| --- | --- | --- | --- |
| `Establish` | -60.5, 5.2, 90.5 | -67, 3.0, 79.5 | 50 |
| `Rise` | -58.4, 5.3, 82.9 | -70.5, 3.5, 79.4 | 42 |
| `Advance` | -61.0, 2.6, 85.5 | -67.0, 4.0, 80.2 | 45 |
| `Claim` | -63.4, 4.4, 86.0 | -63.3, 4.0, 80.2 | 46 |
| `Transfer` | -63.3, 4.6, 84.6 | -63.0, 4.1, 80.2 | 40 |
| `Final` | -66.8, 4.3, 82.0 | -62.0, 3.6, 80.2 | 45 |

The brief's `FadeMark` wasn't needed: he fades where he grabs.

### Measured in Play

Measured with the R15 test avatar: shoulder 4.43, so Wrath's scale is 1.159.

- **Distance:** grab to player is 2.30.
- **Face gap:** Wrath's 3D face to the player's head is 0.46.
- **Reach:** Wrath's right shoulder joint to the front of the player's left shoulder is 1.61. His arm reaches 1.83 at
  this scale, so the hand can rest there with the arm slightly short of straight.
- **Why 2.30:** the first spot (2.5) needed 2.32, which was too far. Resting on top of the shoulder would have needed
  2.21, also too far.
- **His feet:** they land on the floor (y 0.04) at both marks.
- **Every camera frames its targets.**
  - `Rise` was moved so the player's head sits at screen x +0.49 and doesn't cover Wrath.
  - `Advance` was moved so the player's arm no longer hides his head at the grab.
- **Spiked shoulder pads:** they stick 0.73 in front of his torso. This is a Phase 2 risk for the grabbing arm.

## Config (`ClassAwakeningConfig.CLASSES.Wrath`)

| Field | Value |
| --- | --- |
| `Sequence` | `WardensOath`, not written yet |
| `Assets` | `ReplicatedStorage.ClassAwakeningAssets.Wrath` (empty `Clips`, `Effects` and `Audio` folders) |
| `Showcase` | `Wrath` |
| `Stage` | `Wrath` |
| `Color` | D8392E |
| `Marks` | Player `PlayerMark`, Meet `GrabMark`, Stand `StandMark` |
| `Copy` | LEGENDARY CLASS ACQUIRED / WRATH / THE WARDEN / YOUR FURY HAS A KEEPER. |
| `Lines` | "Let them come.", "You run. I'll be right behind you.", "Don't you dare stop." |
| Clips | Rise, Walk, Grab, Fade (Wrath), plus Wait, GrabReaction, FuryReaction and Fury (proxy, R15/R6) |
| `Animations` | the 12 published IDs, all 0 for now |
| Movement | `Path` {}, `WalkSpeed` 3.2, `WalkTurn` 14, `Scale` same as Lust |
| `Camera` | Start, Rise, Advance, Claim, Transfer and Final |

`Timing`, `Sounds` and the effect settings come in Phases 2–3.

## Shared code changes (Phase 1)

`LobbyClient.ClassAwakening` now works per class. Lust's behaviour is unchanged.

- **Stage folder:** `prepare` uses `RoleBoard.Awakening.<entry.Stage>` when it is set.
- **Markers:** it checks `Marks.Player`, `Marks.Meet` and every `Path` name.
- **Clip list:** it is built from `entry.Clips`, and the keys in `ProxyClips` play on the proxy with the rig suffix.
- **Clone:** `scene.Lust` became `scene.Sin`, and the clone is `<Assets>Clone`.
- **Previews:** `fixedShot` uses `Marks.Player`, and `PARTNER` uses "Sin".
- **Find:** it skips registry entries whose sequence doesn't exist.
- **Play:** it sets the title's `ClassName` colour from `entry.Color`.

Backup: `ServerStorage.ScriptBackups.2026-12-11_BeforeWrathAwakening` holds ClassAwakening, GachaScreen,
AwakeningPreview, ClassAwakeningConfig, AwakeningPreviewConfig, and `RoleBoard_Awakening` (the Lust stage as it was).

## Tests (Phase 1, Studio Play, R15 avatar)

- **Lust fake x1 from the panel:** the cinematic ran once (holder 9.3 s → removed 23.0 s, about the same 13.7 s as
  before). The clone was named `LustClone`, the title read LUST, and the summary showed.
- **Lust `LustSurpriseHug` preview:** done.
- **`PlayerHugReactionR15` with Partner OFF:** done, so the renamed `PARTNER` path works.
- **`Find`:**
  - a new Wrath alone → nil;
  - Wrath, then Coins, then a new Lust → index 3, Medium;
  - a duplicate Lust → nil.
- **`CanPlay`:** Wrath false, Medium true.
- **`Preview("Wrath", "Walk")`:** found the Wrath stage, markers, proxy and clone, then stopped at
  "animation WrathAwakeningRise", as expected with no clips yet.
- **Not tested:** anything visual (screenshots still render black), R6 players, other avatar sizes.

## Next

- **Phase 2:** the 12 clips (`WrathClipSpec`, `WrathReactionSpec` and a build script in
  `ServerStorage.ClassAwakeningAuthoring`), with the paired grab checked for clipping.
- **Phase 3:** the `WardensOath` sequence, ember effects, and sounds through the asset gate.
- **Phase 4:** the gacha (several new classes in one batch, Wrath first) and a WRATH section in the preview panel.
- **Phases 5–6:** regression and docs.
