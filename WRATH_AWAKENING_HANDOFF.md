# Wrath awakening: handoff

Second class awakening ("The Warden's Oath"). The brief and the Phase 0 audit are in
[WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md). It is built on the Lust system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).

Status: **done** (Phases 0–6; Lobby v390, not published). A new Wrath plays the cinematic in Studio. In live,
`CanPlay("Wrath")` is false while its 12 animation IDs are 0, so players skip it until the owner publishes them.
Final report (Indonesian): [WRATH_AWAKENING_FINAL_REPORT_ID.md](WRATH_AWAKENING_FINAL_REPORT_ID.md).

## Stage (Phase 1)

`Workspace.RoleBoard.Awakening.Wrath`:

- The markers are copies of the Lust marker parts: anchored, Transparency 1, CanCollide, CanTouch and CanQuery off.
- Stage parts are red D8392E. PlayerMark is grey D2D2D0, and the camera parts are yellow F0C850 with a `FieldOfView`
  attribute.

### `Stage`

| Marker | Floor position | Facing | Use |
| --- | --- | --- | --- |
| `WrathStart` | -71.49, 80.18 | +X | his seated showcase spot (reference only; the code starts from the showcase pivot) |
| `StandMark` | **-69.55**, 80.18 | +X | where he stands after rising. Moved in Phase 3 so the backs of his legs clear the cushion's front lip (x -70.24 at y 1.8) |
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
| `Sequence` | `WardensOath` (written in Phase 3) |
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

`Timing`, `RiseMove`, `FadeOut`, `EmberFrom`, `TrailFrom`, `Pulse`, `GlowOut` and `Sounds` were added in Phase 3 (see
"Scene").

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

## Scene (Phase 3)

`Sequences.WardensOath` in `LobbyClient.ClassAwakening` uses the same View/camera handoff, proxy, overlay and
cleanup as Lust.

### Timeline

Measured in Play, in seconds from the moment the holder appears.

| Time | What happens |
| --- | --- |
| 0 | `Rumble` fades in (1.4 s) and the screen goes black |
| about 1.0 | Fade back in on `Establish`. The clone holds his seated idle, synced to the real showcase. The proxy plays `PlayerFaceWait` |
| about 1.0 | `WrathAwakeningRise` starts (0.3 s blend) and the camera moves to `Rise` |
| +0.7 (≈1.7) | `Creak`, and `glide` moves him from the seat pivot to `StandMark` over 0.6 s (Sine InOut, dropping the 0.46 seat height) |
| +1.55 | `WrathApproachWalk` plus the `walk()` route to the grab spot, with heavy `Step` sounds at pitch 0.72–0.86. Camera on `Advance` |
| ≈5.0 | `WrathClaimGrab`, camera on `Claim`. At the `Grab` marker: `PlayerGrabReaction`, the `Grab` sound, and the heartbeat (`Beat`, speeding up from 0.8 s down to 0.45 s). At the `Line` marker: one of the three lines as a caption |
| +2.4 hold | `WrathEmberFade`, camera on `Transfer`. Fade timeline below |
| ≈8.9 | Title (LEGENDARY CLASS ACQUIRED / WRATH in D8392E / THE WARDEN / YOUR FURY HAS A KEEPER.) with the `Title` sting. Rumble and sting fade out (1.2 s) |
| ≈12.5 | Fade to black, cleanup, back to the counter's Reveal shot, and the normal summary |

### Fade timeline

| Time into the fade | What happens |
| --- | --- |
| 0.25 | `Ignite`. `EmberBurst` clones on his Torso, Left Arm and Right Arm (12-particle burst plus a stream) |
| 0.5 | The caption goes off. His legs fade (0.5 s) |
| 0.7 | `Surge`. `EmberTrail` runs from his right shoulder to his hand (0.3 s), then into the player's chest (0.3 s) |
| 0.8 | `PlayerFuryReaction`. Its `Pulse` marker lands on the pulse |
| 0.8 | Torso, head, left arm and accessories fade (0.55 s) |
| 1.25 | The gripping right arm fades last (0.45 s) |
| 1.3 | The heartbeat stops, `Pulse` plays, the embers and trail stop emitting, and `ChestPulse` fires (red burst plus a glow to 1.6) |
| 1.85 | Camera on `Final`. At the `Settle` marker the proxy moves into the `PlayerFuryIdle` loop under the title |

All timings are in `ClassAwakeningConfig.CLASSES.Wrath`: `Timing`, `RiseMove`, `FadeOut`, `EmberFrom`, `TrailFrom`,
`Pulse`, `GlowOut` and `Sounds`.

### New pieces

- **New helpers:**
  - `glide`: a timed pivot move.
  - `standAt`: works out where he stands after rising.
  - `chestPulse`, `setEmitters` and `emberTrail`.
- **`prepare`:** also checks `Marks.Stand`.
- **Previews:** are now chosen per sequence (`PreviewSets`). Lust's are unchanged.
- **Wrath previews:**
  - `Rise`, with the glide;
  - `Walk`, from `StandMark`;
  - `Grab` and `GrabReaction` (the grab pair);
  - `Fade` and `FuryReaction` (the fire pair, sounds only, like Lust's possession pair);
  - `Wait`;
  - `Fury`.
  - Each has its own partner map.
  - `fixedShot` treats `Rise` like Lust's `Turn`.
- **Effects** in `Wrath.Effects`:
  - `EmberBurst`: a Haze emitter (smoke, dark red) and an Embers emitter (sparkles, orange to D8392E, rising).
  - `ChestPulse`: red.
  - `EmberTrail`: a red trail plus a `Core.Sparks` emitter.
  - All are recoloured copies of Lust's templates.
- **Audio** in `Wrath.Audio`:
  - New and gated: Rumble, Creak, Grab, Ignite, Surge (details in ASSET_SECURITY_REPORT.md).
  - Copied from Lust: Step, Beat, Pulse, Title.

### Tests (Phase 3, Studio Play, R15 avatar)

- **Fake x1 new Wrath from the preview panel, run twice:**
  - Every cue came in order: Rumble, Creak (1.7 s), 4 steps, Grab with the heartbeat (5.0 s), the caption, Ignite
    (6.8 s), Surge with the trail (7.3 s), Pulse (7.9 s), the title in D8392E (8.9 s).
  - Holder removed at 12.5 s.
  - The summary showed "WRATH / NEW / LEGENDARY · CLASS · NEW".
  - The player's `Class` stayed empty (no auto-equip).
- **Bench:** I checked the actual cushion edge with raycasts. The front lip is at x -70.24 (y 1.8), and the support at
  x -71.27 below y 1.3.
  - With the new timing, the backs of his legs slide off the seat for about 0.2 s while he moves forward (as in a real
    stand-up).
  - From 1.2 s into the rise there is no overlap.
  - His feet land at y 0.04.
- **Previews (cloned module):** Rise, Walk, Grab and Fade on your avatar all returned `true`. So did:
  - Wait;
  - GrabReaction on the R6 dummy with Partner OFF;
  - FuryReaction with Partner OFF;
  - Fury on the R6 dummy;
  - Grab with the Front camera.
  - Lust's Hug preview still works.
  - Camera Custom afterwards.
- **Respawn at 8.0 s** (during the fade), using the server's `LoadCharacter`:
  - The holder was gone 0.4 s later.
  - Camera Custom.
  - The original Wrath visible again, with its NameTag on.
  - Overlay and fade hidden.
  - Ambience back to 0.10.
  - 0 stray effects.

**Not tested:**

- visuals and sound by ear;
- the brief's camera shake per step (left out: it would need new camera code);
- R6 players;
- phone text with the longer line "You run. I'll be right behind you.";
- a real server pull;
- the x10 that has both a new Lust and a new Wrath (Phase 4).

## Gacha integration (Phase 4)

### Trigger rule

Per batch:

- **What plays:** every result that is `Kind == "Role"` and `New == true`, and whose class has a registry entry and a
  sequence. Duplicate IDs in a batch count once.
- **When:** after all the tokens land.
- **Order:** rarest first (`ClassAwakeningConfig.RARITY_ORDER` Legendary 3, Epic 2, Rare 1, from `result.Rarity`),
  then by position in the batch.
- **Gates:** each class still has to pass `CanPlay` and the per-session `awakened` check (previews skip that check).

### Code changes

- **`ClassAwakening.FindAll(results)`:** new. Returns the ordered class IDs. `Find` is kept but no longer used by
  the gacha.
- **`ClassAwakening.Play(classId, { ..., Hold = true })`:** if the scene finishes normally, cleanup leaves
  `AwakeningFade` black instead of fading in. Behind the black, the camera is back on the counter. The next `Play`
  keeps the black instead of resetting the fade. If a scene is cancelled, it never holds.
- **`ClassAwakening.Release(gui)`:** new. Fades a held black screen back in.
- **`GachaScreen.awaken(classIds, current)`:**
  - The start delay and the chrome/menu slide-out happen once.
  - It plays each class with `Hold` on every scene but the last.
  - It calls `Release` at the end, or on abort.
  - Then the chrome comes back and the normal summary shows.
- **`GachaScreen.reveal`:** builds the queue from `FindAll` and marks every queued class as played.
- **Bug fix in `duck` / `unduck`:** chaining two scenes ducked the ambience while it was still fading back up, so the
  half-restored volume was saved and the ambience stayed quiet (0.063 instead of 0.10).
  - A module-level `restoring` table now remembers the real volume and cancels the pending restore.
  - Ambience is back to 0.100 after a chain.
  - This also protects Lust.

### Preview panel

The panel title is now "AWAKENING PREVIEW".

| Rows | What they do |
| --- | --- |
| Pulls | x1 new Lust, x10 new Lust at #5, x1 duplicate Lust, **x1 new Wrath, x10 new Wrath at #8, x1 duplicate Wrath, x10 new Lust #3 + new Wrath #7**, and x1 new Pride as the "no scene" check |
| WRATH CLIPS | Rise, Walk, Grab, Fade |
| WRATH PLAYER CLIPS | R15 and R6: FaceWait, GrabReaction, FuryReaction, FuryIdle |

Rows can carry `Class`. The `AwakeningPreview` script uses `row.Class or CLASS`.

### Tests (Phase 4, Studio Play, R15 avatar)

| Test | Result |
| --- | --- |
| x10 new Lust #3 + new Wrath #7 | Wrath scene, then Lust scene. Between them the screen stayed fully black (fade max transparency 0.00) and the holder swapped in the same frame. Titles WRATH D8392E, then LUST 966EA0. The summary kept the server order (LUST #3, WRATH #7). Fade hidden at the end |
| x10 new Wrath at #8 | exactly one scene |
| x1 duplicate Wrath / x1 new Pride | no scene. Normal lines, e.g. "PRIDE · NEW   Interesting..." |
| Wrath clip rows | WrathAwakeningRise, WrathClaimGrab, PlayerFuryIdleR15 (your avatar) and PlayerGrabReactionR6 (dummy) all "Done" |
| Respawn during the Wrath scene of the Lust + Wrath x10 | Lust never started, the black was released, camera Custom, LobbyHud back, both showcase Sins visible |
| Ambience after a chain (after the fix) | 0.100 before, 0.025 ducked during both scenes, 0.100 three seconds after |

**Not tested:**

- a real server pull that rolls both (very unlikely odds);
- an x10 with three or more new classes (only Lust and Wrath have scenes);
- visuals and sound by ear.

## Regression (Phase 5, Studio Play, R15 avatar, Lobby v390)

| Test | Result |
| --- | --- |
| Real server x10 batches 1–10 (admin gave 50,000 coins; a x10 costs 3,600) | **Batch 1:** new Lust #6, duplicate Lust #9, new Pride: one Lust scene. **Batch 10:** new Wrath #2, duplicate Wrath #7: one Wrath scene (12.7 s). In between: duplicates and other Sins, no scene |
| After the real new Wrath | `ClassOwned_Wrath` true, `ClassXp_Wrath` 300 (the duplicate's XP), `Class` still empty (not equipped). Summary: #2 WRATH LEGENDARY · CLASS · NEW, #7 WRATH +300 XP LEGENDARY · CLASS · DUPLICATE. Server and client attributes match |
| Respawn during the rise (≈2.7 s in) | clean |
| Respawn during the walk (Wrath at x -69.3) | clean |
| Respawn during the grab, caption on screen | clean, caption hidden |
| Respawn during the title (≈10.5 s in) | clean, title hidden |
| Respawn during the fade (Phase 3) and during the Lust + Wrath chain (Phase 4) | clean |
| LEAVE after a Wrath scene | camera Custom, own character visible, walk speed 16, LobbyHud on, ambience 0.100 |
| Reopen, then a real x1 | Chalk, normal line, no scene |
| Server during a client's Wrath scene | no `ClassAwakening` folder, the showcase Wrath at its normal pivot, 0 hidden parts, NameTag on, the player's character untouched, `Class` empty. The client meanwhile had its holder, with the original Wrath hidden only locally (11 parts) |
| Phone (simulated iPhone 7, 666 × 374, Fit 0.316, TouchScale 1.6) | The longest line "You run. I'll be right behind you." is 13 px, uses 198 of 303 px and fits. Title: Tag "LEGENDARY CLASS ACQUIRED" 10 px, WRATH 49 px, THE WARDEN 15 px, line 10 px. All on screen, all fit. Simulator reset to default afterwards |
| Console | no errors from the cinematic code (only the usual Studio DataStore warnings) |

"Clean" means that, after a respawn:

- the holder is gone;
- the camera is back to Custom;
- the original Wrath is visible, with its NameTag on;
- the fade and overlay are hidden;
- LobbyHud is on;
- the ambience is at 0.100/0.100;
- no ember effects are left.

**Not tested:**

- a real second player (the server check above stands in for it);
- a real R6 player (the game uses R15 avatars; only the R6 dummy previews were run);
- gamepad;
- visuals and sound by ear;
- published animation IDs.

## Next

- **Owner:**
  - Watch and listen in Play (preview panel: "PULL x1 NEW WRATH").
  - Publish the 12 KeyframeSequences in `ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips` and send their IDs for
    `ClassAwakeningConfig.CLASSES.Wrath.Animations`.
- **Later tuning, only if it shows when watched:** a per-rig nudge of `GrabMark` for small or R6 avatars, and the
  shoulder pads if the raised arm pokes through them.
- **Not built:** the brief's camera shake per step (needs new camera code).
