# Wrath awakening: handoff

Second class awakening ("The Warden's Oath"). The brief and the Phase 0 audit are in
[WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md). It is built on the Lust system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).

Status: Phase 2 done (Lobby v386, not published). Wrath has no clips or sequence yet, so it never plays: `Find` skips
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
| `GrabMark` | -64.45, **79.60** | +X | where he stops to grab. Attribute `ReferenceScale` 1.16. Moved in Phase 2: 0.58 toward the player's right, so his right arm lines up with their left shoulder |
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

## Clips (Phase 2)

Built with the same `PoseBuilder` pipeline as Lust, into `ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips` as 12
KeyframeSequences with no scripts.

New authoring modules in `ServerStorage.ClassAwakeningAuthoring`:

- `WrathClipSpec`: Wrath's 4 clips.
- `WrathReactionSpec`: the player's 4 reactions, built for both R15 and R6.
- `ReactionRig`: the shared R15/R6 pose helpers, plus `ldip`, which drops the left shoulder alone. Lust's
  `PlayerReactionSpec` was left untouched.
- `BuildWrathClips`: the build script.

Rebuild in Edit with:

`local f = game.ServerStorage.ClassAwakeningAuthoring:Clone(); require(f.BuildWrathClips)(); f:Destroy()`

| Clip | Length | Loop | Markers | Content |
| --- | --- | --- | --- | --- |
| `WrathAwakeningRise` | 1.70 | no | Glare 0.18, Push 0.80, Up 1.45 | starts from his seated showcase pose (legs 76°); head snaps up, he seethes with his shoulders rising, leans forward 32° and pushes off his knees, stands, then chin down |
| `WrathApproachWalk` | 1.00 | yes | none | heavy in-place stride: legs +34/-26°, torso 12° forward with a shoulder roll, a 0.16 drop on each step, fists out at 10° |
| `WrathClaimGrab` | 2.50 | no | Grab 0.88, Line 1.35 | plants, looms, the arm swings up from above and lands at {116, 6}, then squeezes and breathes |
| `WrathEmberFade` | 1.90 | no | Trail 0.70, Pulse 1.35 | keeps gripping, leans in, nods, presses, eases off |
| `PlayerFaceWait` R15/R6 | 3.20 | yes | none | uneasy wait: weight shifts, a hand fidget, a swallow, a lean back |
| `PlayerGrabReaction` R15/R6 | 2.40 | no | none | flinch with the left shoulder pushed down, head pulled back, the right hand raised defensively; stare, swallow, hand tremble |
| `PlayerFuryReaction` R15/R6 | 2.40 | no | Pulse 0.50, Settle 2.20 | the heat hits (arch back, arms flung out), shaking, fists clench, a heavy breath, a ready stance with knees bent |
| `PlayerFuryIdle` R15/R6 | 3.00 | yes | none | ready stance, breathing, fists squeezing |

The `Animations` IDs in the config are still 0. The owner publishes these 12 later, the same way as Lust's.

### Paired grab check (Studio Play)

I played Wrath's grab and fade clips together with the player's wait, grab and fury reactions, sampling every
0.05 s. Overlaps are measured between part boxes, so they overstate the real meshes.

| Player | Wrath scale | Palm to shoulder (avg / max) | Overlap while reaching | Overlap while holding | Face accessory vs player head | Face to head (min) |
| --- | --- | --- | --- | --- | --- | --- |
| Your R15 avatar | 1.159 | 0.33 / 0.46 | 0.00 | 0.06 | 0.04 | 1.39 |
| Default R15 | 1.057 | 0.44 / 0.58 | 0.05 | 0.21 at the 2.0 s exhale | 0.12 | 1.30 |
| Default R6 | 0.950 | 0.61 / 0.80 | 0.10 | 0.27 at the 2.0 s exhale | 0.15 | 1.22 |

What changed to get there:

- **The grab spot:** moved 0.58 to the side, so his arm lines up with the player's left shoulder.
- **His lean:** cut from −14° to −8° while holding. The deeper lean dropped his shoulder, so the arm slid under the
  shoulder into the player's forearm.
- **The player's left arm:** in the wait and reaction poses it now hangs low instead of coming forward into his arm.
- **His arm angle:** solved against the player's real reaction poses to {116, 6}.
- **The arm's path:** it now swings up from above, so it no longer sweeps through the player's arm.

How fast the joints move at their peak:

| Clip | Peak speed |
| --- | --- |
| Rise | 268°/s |
| Walk | 416°/s |
| Fade | 57°/s |
| Grab | 823°/s, the arm's upswing into the grab, which is meant to be sudden |

No T-pose and no snapping.

Known items for the visual review:

- **Shoulder pads:** with the arm raised to grab, up to 24% of the arm sits inside the pads' box, against 9% at rest.
  The upper arm may poke through the front of the pads.
- **Smaller players (default R6):** the hand sinks about 0.27 into their arm at one breath. If it shows, add a
  per-rig nudge to the grab spot.
- **Rise and the bench:** the legs swing down at 0.97–1.45 s, so in Phase 3 the clone must already be moving
  toward `StandMark` by then, or his legs will pass through the bench front.

## Next

- **Phase 3:** the `WardensOath` sequence, ember effects, and sounds through the asset gate.
- **Phase 4:** the gacha (several new classes in one batch, Wrath first) and a WRATH section in the preview panel.
- **Phases 5–6:** regression and docs.
