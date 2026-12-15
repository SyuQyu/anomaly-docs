# Envy awakening: handoff

CLASS AWAKENING — ENVY: THE ECHO. The sixth Sin, built on the same system as Lust, Wrath, Pride, Greed and Gluttony
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md),
[GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md)).

Lobby "Mechanic [ANOMALY]" (place 111351856377896), **v448**, saved in Team Create, **not published** (publishing is the
owner's job). Every measurement, decision and test is in [ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md) (§13
Phase 0 audit to §18 Phase 5). This file is the short map. The Indonesian report is
[ENVY_AWAKENING_FINAL_REPORT_ID.md](ENVY_AWAKENING_FINAL_REPORT_ID.md).

Written 2026-12-15 by Aizu + Claude.

## What it does

When a gacha result is `Kind == "Role"`, `Id == "Envy"`, `New == true`, the lobby client plays a local cinematic after
the reveal:

1. Envy, arms folded at the end of the row, stops tapping his foot. His cracked white mask turns slowly to you.
2. He steps out from beside Sloth and walks over with his arms still folded, eyes locked on you the whole way.
3. **The echo.** You lean back and lift your chin; he copies half a beat later. You raise your left hand, palm out; he
   raises his right a quarter beat later, and the two hands hang facing each other. You lower the hand and tilt your
   head; he does it at exactly the same moment. Caption: one of "Nice trick. Mine now." / "Do that again." / "I've
   seen enough."
4. He **possesses you**. He dissolves in dark green puffs (limbs, then body, then head and hair). **The mask goes
   last:** it hangs in the air where his face was, crumbles to pale dust, and its green stream lands in your chest
   exactly on the chest pulse.
5. You lift the hand you raised, flex it, look at it, and fold your arms in his pose. The title
   `RARE CLASS ACQUIRED / ENVY / THE COPYCAT / NICE TRICK. MINE NOW.` in 2E8A4C.

Visual only: the server has already granted Envy. The scene gives nothing and doesn't equip. Everything lives in a
local `Workspace.ClassAwakening` holder that only the puller's client has. No voices (choral counts as voices). No new
prop: the hanging mask is his own `Accessory (Cracked MaskAccessory)` on the local clone.

## Where things are

| What | Path |
| --- | --- |
| Stage marks | `Workspace.RoleBoard.Awakening.Envy`: EnvyStart, SideMark, EchoMark (`ReferenceScale` 1.159), PlayerMark |
| Cameras | `Workspace.RoleBoard.Awakening.Envy.Cameras`: Open, Approach, Echo, Transfer, Final |
| Config | `ReplicatedStorage.ClassAwakeningAssets.ClassAwakeningConfig.CLASSES.Envy` (Sequence `TheEcho`) |
| Clips (12 KeyframeSequences) | `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips` |
| Effects | `Envy.Effects`: ChestPulse, EnvyTrail, EnvyPuff, MaskDust (green recolours of our own templates) |
| Audio | `Envy.Audio`: Pad, Rustle, Step, Wisp, Beat, Pulse, Title, Dissolve, Mask |
| Scene code | `StarterPlayer.StarterPlayerScripts.LobbyClient.ClassAwakening` (`Sequences.TheEcho`, `EnvyPreviews`, `PreviewSets.TheEcho`) |
| Clip authoring | `ServerStorage.ClassAwakeningAuthoring`: `EnvyClipSpec`, `EnvyReactionSpec`, `BuildEnvyClips` (with the shared `PoseBuilder` and `ReactionRig`) |
| Preview panel rows | `ReplicatedStorage.ClassAwakeningAssets.AwakeningPreviewConfig` |

### Code added to `ClassAwakening`

- **Mask:** `maskHang` (unwelds the clone's mask and anchors it where it is), `maskAway` (the `MaskDust` burst, the
  `Mask` sound, the fade, a stream from the mask to your chest), `maskHome` (welds it back for preview loops).
- **Cues:** `cue` (marker hookup), `chestPoint`, `turnCues`, `echoCues`, `envyReactionCues`, `echoEvents` (the
  possession timeline).
- **Shared code, two small changes:**
  - `setVisible` / `fadeAway` take one accessory to leave visible (the mask);
  - `streak` uses `Entry.Trail` (Gluttony falls back to `PackTrail`, unchanged).

  `reset` now also puts the mask back.

### Why he walks out with his arms folded

Sloth sleeps on the floor 2.8 studs south of him. The live showcase already overlaps Sloth by 0.26 (box test). With
hanging arms, or with his body squared up to you on his spot, his left arm went 0.49 into Sloth. So the body stays at
the showcase angle through the turn, the arms stay folded at chest height, and he squares up while walking, facing
you from the first step. The worst overlap in the whole scene is 0.25, during the turn on his spot (brief §15, §16).

## The scene (15.5 s, measured in Play on your R15 avatar)

Times from the moment the scene's holder appears.

| Time | What happens |
| --- | --- |
| 0.6 | Pad in, fade, cut to `Open`; his showcase loop, foot tapping |
| ~1.0 | `Stop`: one last step on the snow and a rustle; the arms tighten |
| ~2.0 | `Look`: his mask turns to you; camera pulls back to `Approach` (2.2 s) |
| 2.9 | He steps out past Sloth and walks over, arms folded (1.5 s) |
| 4.4 | He stops 3.5 studs away (at your size); camera to `Echo` (1.6 s); the echo starts |
| ~5.1 / ~5.6 | You lean back, chin up / he copies 0.5 s later |
| ~6.3 / ~6.6 | Your left hand up, palm out / his right hand 0.25 s later |
| ~7.4 | Hands down and head tilt, both at once; a heartbeat |
| 8.0 | Caption |
| ~8.8 | `EnvyFade`; camera to `Transfer` (1.5 s) |
| 9.8 | Arms and legs puff and fade (`Dissolve`); the first green stream to your chest |
| 10.2 | **The mask is unwelded and hangs in the air**; head and hair fade around it |
| ~10.6 | The mask crumbles (`MaskDust`, the `Mask` sound) and streams to your chest |
| 11.1 | The stream lands on your chest pulse; heartbeat stops |
| ~11.3 | Camera to `Final` (1.6 s); you flex your hand and look at it |
| ~12.1 | You fold your arms in his pose |
| 12.5 | Title; you in the folded idle |
| 16.1 | Fade out, cleanup, back to the summary `ENVY / NEW / RARE · CLASS · NEW` |

**Camera:** 4 moves, 102° in all, peak 43°/s, every move 1.4 s or longer, no zoom in and out, no swing back (memory
`awakening-cameras-stay-calm`). The pull-back starts at the head turn so it isn't cut short by the short walk.

## Gacha and preview panel

No gacha code changed for Envy. He goes through the batch system (`FindAll`, `Play` with `Hold`, `Release`): Envy is
Rare, so any Legendary (Wrath, Pride, Greed) and Epic (Lust, Gluttony) Sin plays before him.

Panel rows (Studio only), `Pull25`–`Pull30`:
- x1 new Envy;
- x10 with Envy at #5;
- duplicate Envy;
- Envy #2 + Gluttony #7 (Gluttony plays first);
- Envy #3 + Wrath #8 (Wrath plays first);
- the "no scene" row, which is now a new **Sloth** (`NightOwl`, Rare).

Plus ENVY CLIPS and ENVY PLAYER CLIPS (R15 / R6). The Envy pulls use Sloth duplicates as filler.

## Fix in shared code (found in Phase 5)

A respawn with the gacha counter (or the supply counter) open left the camera on the **dead** character's Humanoid:
the camera froze and no ProximityPrompt showed any more, the keepers included. `GachaCounter.Finish` and
`SupplyCounter`'s `finish` now put the saved `CameraSubject` back only if it is still in `Workspace`, else the new
Humanoid. Backup `ScriptBackups.2026-12-14_BeforeRespawnCameraFix`. This was also Gluttony's "keeper stopped
responding" open item. Details: brief §18, [GACHA_COUNTER_HANDOFF.md](GACHA_COUNTER_HANDOFF.md).

## Tests that passed (details in the brief)

- **Clips** (Phase 2): the delays measured 0.5 / 0.25–0.3 / 0 s, always on the camera side. Closest gap between his
  body and yours 0.57 / 0.33 / 0.24 (your avatar / default R15 / R6 dummy), heads at least 2.68 apart, feet on the
  floor.
- **Scene** (Phase 3): every cue in order, the camera as above, the mask stream lands exactly on the pulse.
- **Preview loop:** the mask goes back on his face each loop, every part visible again, no leftovers.
- **Panel** (Phase 4): all five Envy pull rows give the right scene, order and summary; the Sloth row shows only the
  card; all 16 clip rows finish (your avatar and the R6 dummy).
- **Regression** (Phase 5):
  - Lust 13.7 s, Wrath 12.6 s, Pride 17.3 s, Greed 16.4 s, Gluttony 16.8 s, all as before with the right title colours.
  - Respawns during the walk, the caption, the hanging mask, the crumbling mask and the title are clean, and so is
    LEAVE after a full scene. The real Envy keeps his mask.
  - The server never has the holder, the clone or the effects.
- **Real server x10:** one batch rolled new Lust #5, Envy #6 and Pride #7. Pride, Lust and Envy played back to back.
  The server marks Envy owned with `Class` empty.
- **Phone text:** `ENVY` 227 of 464 design px, the role, line and widest caption all fit with room.
- **Console:** no errors from the cinematic code.

## Not tested

- **Visuals and sound by eye and ear.** Studio's 3D view rendered black in almost every capture this session. One real
  frame was seen (the two hands facing each other in the `Echo` shot, which reads as a mirror). Everything else is
  measured. **The owner should watch one run.**
- Whether the 7° lean and 14° head tilt read big enough, especially on a phone.
- A live server with other players watching (it's local only, so they should see nothing).
- A real R6 player (only the R6 preview dummy).
- A real phone, and the Device Simulator.
- The `Mask` sound by ear.

## Looser clips (v463, 2026-12-15)

Owner note: Envy's animation looked stiff. All 4 of his clips and all 8 player clips were rebuilt; same lengths, same
marker names and times, so the scene code didn't change.

- **New authoring module `ServerStorage.ClassAwakeningAuthoring.LiveClip`.** `LiveClip.Bake(spec, joints, root, bases)`
  samples the spec at 24 fps with linear keys, so the motion between poses is baked in. Each key can set:
  - `Lag` per part (head and forearms arrive a few hundredths of a second late, which gives follow-through);
  - `Ease` / `Dir` for the motion *arriving* at that key (Sine, Quad, Cubic, Linear);
  - `Markers`, or a clip-level `Markers = { Name = time }`.
  A clip can add `Live(t)`, a moving overlay (breathing, small head drift) multiplied on top, so holds aren't frozen,
  or `Sample(t)` for a fully procedural loop. `LiveClip.Wave(t, period, phase)` is the helper.
- **`EnvyClipSpec`:** breathing overlay; in-between arm poses (tight, wide, swing, over, creep); the walk is a
  procedural `stalk(t)` (legs 6 ± 16°, torso bob, roll and yaw, head counter, a small fold bounce, swing foot lifts
  up to 0.2).
- **`EnvyReactionSpec`:** per-rig groups for lag (head, arms, forearms), breathing, and new in-between poses
  (`watchDrift`, `leanSwing`, `leanHold`, `reach`, `tiltPast`, `recoil`, `foldIn`).
- **`BuildEnvyClips`** bakes with `LiveClip`. Keyframes now 25–106 per clip (were under 20).
- **Checks against the old clips** (same setup): Turn vs Sloth overlap −0.31 (same); Echo gaps to the player 0.69 (R6)
  and 0.56 (R15 default, the raise overshoot; still no contact); feet within 0.02 of the old ranges. Head peak speed
  dropped: Turn 130 → 98°/s, Echo 133 → 116°/s, player reaction 299 → 266°/s. One full x1 run in Play: 16.1 s, no
  errors. Not watched by eye at full speed.
- Backup `ScriptBackups.2026-12-15_BeforeEnvyLoosen` (the three modules and the old `Clips` folder).
- Gluttony's hand-off and player clips use the same module since v467.

## Known items for the visual review

- **Length 15.5 s**, against the 12–13 s target (Lust 13.7, Wrath 12.6, Pride 17.3, Greed 16.4, Gluttony 16.8). Most of
  it is the echo itself (4.3 s). To tighten, in config: `Timing.WalkAt`, `EchoHold`, `HoldAfter`; or drop the first
  gesture (the fallback in brief §4 D), which needs new clips.
- **Sloth:** up to 0.25 studs of box overlap during the turn on his spot, the same as the live showcase (0.26).
- **The hanging mask** is anchored where it was in the frame it unwelds. If his head moved at that moment it may sit a
  little off from where the face was.

## Owner actions

1. **Publish the 12 Envy clips** (rebuilt in v463, so publish these):
   - right-click each KeyframeSequence in `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips`, then Save to Roblox
     (Jothem Studio group);
   - send the 12 IDs for `ClassAwakeningConfig.CLASSES.Envy.Animations`.

   Until then live skips the scene (`CanPlay("Envy")` is false while any ID is 0) and the gacha works as normal.
2. The Lust, Wrath, Pride, Greed and Gluttony clips are also still waiting to be published.
3. Watch one Envy run in Studio (the panel row `PULL x1  NEW ENVY`) and say if the echo reads and the length is right.
4. Publish the place when happy (it also ships the respawn camera fix).

## Versions and backups

| Version | Change |
| --- | --- |
| v437 | Phase 1: stage, cameras, config |
| v440 | Phase 2: the 12 clips |
| v443 | Phase 3: the scene |
| v444 | Mask sound attributes |
| v445 | Phase 4: panel rows |
| v448 | Phase 5: the respawn camera fix in `GachaCounter` and `SupplyCounter` |
| v463 | Looser clips: all 12 rebuilt with `LiveClip` |

Phase 6 changed nothing in the place.

Backups in `ServerStorage.ScriptBackups`:
- `2026-12-14_BeforeEnvyAwakening`;
- `2026-12-14_BeforeEnvyClips`;
- `2026-12-14_BeforeEnvyScene`;
- `2026-12-14_BeforeEnvyGacha`;
- `2026-12-14_BeforeRespawnCameraFix`;
- `2026-12-15_BeforeEnvyLoosen`.

## Next

Sloth, the last Sin. Same pipeline and the same calm-camera rules. Every Sin ends by possessing the player. Sloth sleeps
on the floor, so his get-up will need the same care as Gluttony's. When Sloth gets a scene, the panel's "no scene" row
has no Sin left to use: point it at a non-Sin class or remove it.
