# Sloth awakening: handoff

CLASS AWAKENING — SLOTH: THE LONG WATCH. The seventh and last Sin, built on the same system as Lust, Wrath, Pride,
Greed, Gluttony and Envy ([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md),
[WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md), [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md),
[GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md), [GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md),
[ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md)).

Lobby "Mechanic [ANOMALY]" (place 111351856377896), **v460**, saved in Team Create, **not published** (publishing is the
owner's job). Every measurement, decision and test is in [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) (§13
Phase 0 audit to §18 Phase 5). This file is the short map. The Indonesian report is
[SLOTH_AWAKENING_FINAL_REPORT_ID.md](SLOTH_AWAKENING_FINAL_REPORT_ID.md).

Written 2026-12-15 by Aizu + Claude.

## What it does

When a gacha result is `Kind == "Role"`, `Id == "NightOwl"`, `New == true`, the lobby client plays a local cinematic
after the reveal:

1. Sloth is asleep on the snow at the end of the row, legs out, head down, goggles on. A puff of cold breath.
2. His head comes up, very slowly, and his goggles glint. He was never asleep. The camera pulls back to show you
   standing in front of him.
3. **He doesn't get up.** He plants his hands beside his thighs, leans forward and lifts an inch (a little snow puffs
   at each hand, a soft snow thud), then sinks back further than before. Not worth it.
4. His hand comes up beside his goggles, then points at you. You glance back over your shoulder, as if he must mean
   someone else; the heartbeat starts. Caption: "Saw you coming." or "Don't get up."
5. He **possesses you without moving**. His head rolls back, and he dissolves in grey-blue mist: legs, arms, body,
   then head with hood and goggles. His essence drifts over in a slow, high arc (the slowest of the Sins) and lands in
   your chest exactly on the chest pulse.
6. You jolt, blink heavily (head droops, snaps up), stretch with your arms overhead and settle in his stillness. The
   title `RARE CLASS ACQUIRED / SLOTH / THE NIGHT OWL / SAW YOU COMING.` in 788C96.

Visual only: the server has already granted Sloth. The scene gives nothing and doesn't equip. Everything lives in a
local `Workspace.ClassAwakening` holder that only the puller's client has. No voices (breathing, yawning, snoring,
sighing and humming count as voices): the breath is a visual puff only. No new prop and no walk: he is the only Sin
who never leaves his spot.

The class ID is `NightOwl` (the config key and the showcase model); the asset and stage folders are named `Sloth`.

## Where things are

| What | Path |
| --- | --- |
| Stage marks | `Workspace.RoleBoard.Awakening.Sloth.Stage`: SlothStart (his spot, no `ReferenceScale`), PlayerMark (due east, facing him) |
| Cameras | `Workspace.RoleBoard.Awakening.Sloth.Cameras`: Open, Watch, Transfer, Final |
| Config | `ReplicatedStorage.ClassAwakeningAssets.ClassAwakeningConfig.CLASSES.NightOwl` (Sequence `TheLongWatch`) |
| Clips (12 KeyframeSequences) | `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips` |
| Effects | `Sloth.Effects`: ChestPulse, SlothMist, SlothTrail, Glint, BreathPuff, SnowPuff (grey-blue recolours of our own templates, plus two new emitters) |
| Audio | `Sloth.Audio`: Pad, Glint, Snow, Settle, Point, Dissolve, Wisp, Beat, Pulse, Title |
| Scene code | `StarterPlayer.StarterPlayerScripts.LobbyClient.ClassAwakening` (`Sequences.TheLongWatch`, `SlothPreviews`, `PreviewSets.TheLongWatch`) |
| Clip authoring | `ServerStorage.ClassAwakeningAuthoring`: `SlothClipSpec`, `SlothReactionSpec`, `BuildSlothClips` (with the shared `PoseBuilder` and `ReactionRig`) |
| Preview panel rows | `ReplicatedStorage.ClassAwakeningAssets.AwakeningPreviewConfig` |

### Code added to `ClassAwakening`

- **Effects:** `oneShot` (a one-off particle burst that cleans itself up), `breathPuff`, `snowPress` (a puff at each
  hand at the snow top, plus the `Snow` sound), `goggleGlint`, `arc` (the essence along a curve that rises
  `ArcHeight` above the midpoint, instead of Envy's straight streak).
- **Cues:** `lookCues`, `notTodayCues`, `seeYouCues`, `slothReactionCues`, `driftEvents` (the possession timeline).
- **No shared code changed.** Sloth's code only adds; the other six Sins run the same code as before.

### Why he never gets up

He sits on the floor between Envy (2.8 studs north) and the end of the garage bench where Wrath sits (south). His live
showcase already overlaps both a little (box test: −0.32 into Envy, −0.06 into Wrath). A real get-up, or even sitting
up 16°, pushed him into them. So the whole performance stays inside the space he already takes: he sits up only 6–8°,
the almost-rise is a lean forward over his hands with a 0.13 lift, and his arms stay where they are in the world while
his body rises between them. Every clip is at or inside the showcase's overlap (worst −0.28 into Envy, +0.01 from
Wrath; brief §15). It is also the joke of the scene.

## The scene (16.6 s, measured in Play on your R15 avatar)

Times from the moment the scene's holder appears.

| Time | What happens |
| --- | --- |
| 0.56 | Pad in, fade, cut to `Open`: close and low on him asleep; a breath puff |
| after the cut | `SlothAwakeningLook`: another breath, then his head comes up slowly (71°/s at most) |
| 4.23 | His goggles glint, still in the close-up |
| 4.33–6.38 | Camera pulls back to `Watch`: you in front of him, side-on |
| 5.19 | The almost-rise: snow puffs at his hands, the snow thud; then he sinks back with a tired breath puff |
| 7.95 | The point; your glance over your shoulder; the heartbeat starts |
| 9.10 | Caption |
| ~9.8 | `SlothDrift` (his head rolls back), camera to `Transfer`; caption out 0.6 s later |
| 10.69 | The mist starts on his legs |
| 10.79 | **The arc** leaves his torso (1.2 s, rises 1.4 studs above the midpoint) |
| ~10.9 / 11.2 / 11.4 | Arms, torso, then head, hood and goggles fade in mist |
| 12.00 | The arc lands on your chest pulse; you jolt; heartbeat stops |
| ~12.5 | Camera to `Final` (2.0 s); a heavy blink about 1 s later |
| 13.81 | Title, just as you start the stretch; then you settle into his stillness |
| 17.18 | Fade out, cleanup, back to the summary `SLOTH / NEW / RARE · CLASS · NEW` |

**Camera:** 3 moves, 88° in all, all one direction, peak 48°/s, every move 1.6 s or longer, no zoom in and out, no
swing back (memory `awakening-cameras-stay-calm`). The shots stand about 55° round from east: from the north-east you
stand in front of him and hide his head (brief §14).

## Gacha and preview panel

No gacha code changed for Sloth. He goes through the batch system (`FindAll`, `Play` with `Hold`, `Release`): Sloth is
Rare, so every Legendary (Wrath, Pride, Greed) and Epic (Lust, Gluttony) Sin plays before him. With Envy (also Rare)
they play in batch order.

Panel rows (Studio only), `Pull30`–`Pull35`:
- x1 new Sloth;
- x10 with Sloth at #6;
- duplicate Sloth;
- Sloth #2 + Envy #7 (Sloth, then Envy);
- Sloth #2 + Lust #7 (Lust plays first);
- **the "no scene" row is now a new banner** (`Kind = "Banner"`, `Id = "Rust"`, `New = true`): every gacha role is a
  Sin with a scene now, so this checks that only a new class starts one.

Plus SLOTH CLIPS and SLOTH PLAYER CLIPS (R15 / R6). The Sloth pulls use Envy duplicates as filler (none in the
Sloth + Envy row).

## Tests that passed (details in the brief)

- **Clips** (Phase 2): every clip inside the showcase's own overlap with Envy and Wrath; his seat stays on the snow
  (lowest point 0.04); his gaze lands 2° from your head; the point is 0.5° from a point between your chest and a
  default R15 chest; the player clips keep the feet on the floor on your avatar, the default R15 and the R6 dummy.
- **Scene** (Phase 3): every cue in order, the camera as above, the arc lands exactly on the pulse (two runs).
- **Preview loop:** `Drift` looped twice; every part came back visible, the mist bursts didn't pile up.
- **Panel** (Phase 4): all five Sloth pull rows give the right scenes and order; the duplicate and the new banner play
  nothing; all 12 clip rows finish (your avatar and the R6 dummy).
- **Regression** (Phase 5):
  - Lust 13.7 s, Wrath 12.7 s, Pride 17.3 s, Greed 16.4 s, Gluttony 16.9 s, Envy 16.1 s (holder time), all as before,
    with the right titles.
  - Respawns at 2.0, 5.2, 9.3, 11.0 and 14.0 s into Sloth's scene are clean against a snapshot of the idle lobby, and
    so is LEAVE after a full scene. The keeper's E reopened the gacha after every respawn.
  - The server never has the holder or the clone, and its Sloth doesn't change during a scene.
- **Phone text:** `SLOTH` 285 of 464 design px, `THE NIGHT OWL` 237, `SAW YOU COMING.` 202; captions 195 and 151 of
  600, one line each.
- **Console:** no errors from the cinematic code.

## Not tested

- **The whole scene by eye and ear.** Only two moments were seen on screen (the mist on his legs as the arc leaves,
  and the `Transfer` frame after he has gone). Everything else is measured. **The owner should watch one run.**
- Whether the goggle glint and the snow puffs read on a phone, and whether the point reads from `Watch`: it aims
  almost along the line of sight, so it may read as "his arm comes forward" more than a sharp point.
- Two real players on one server (the scene is local only, so others should see nothing).
- A real server pull that rolls a new Sloth (the fake pulls use the same reveal path).
- A real R6 player (only the R6 preview dummy), a real phone, and the Device Simulator.
- The `Snow` sound by ear.

## Known items for the visual review

- **Length 16.6 s**, against the 11–12 s target (Lust 13.7, Wrath 12.6, Pride 17.3, Greed 16.4, Gluttony 16.8, Envy
  15.5). The slow head lift, the almost-rise and the point each take 2.5–3.4 s. To tighten, in config
  `CLASSES.NightOwl.Timing`: `WatchAt`, `SeeYouAt`, `DriftAt`, `HoldAfter`; a faster head lift needs a new
  `SlothAwakeningLook` clip.
- **The dropped line:** "Wake me if it's interesting." was on screen for only about 0.2 s when chosen, so `Lines` has
  two lines now.
- **Overlap with the neighbours:** his right arm against Envy's leg and his left arm against Wrath's hanging arm, as
  in the showcase (never worse than it).

## Owner actions

1. **Publish the 12 Sloth clips:**
   - right-click each KeyframeSequence in `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips`, then Save to Roblox
     (Jothem Studio group);
   - send the 12 IDs for `ClassAwakeningConfig.CLASSES.NightOwl.Animations`.

   Until then live skips the scene (`CanPlay("NightOwl")` is false while any ID is 0) and the gacha works as normal.
2. The Lust, Wrath, Pride, Greed, Gluttony and Envy clips are also still waiting to be published.
3. Watch one Sloth run in Studio (the panel row `PULL x1  NEW SLOTH`) and say if the look, the refusal and the point
   read, and whether the length is right.
4. Publish the place when happy.

## Versions and backups

| Version | Change |
| --- | --- |
| v450 | Phase 1: stage, cameras, config |
| v454 | Phase 2: the 12 clips |
| v458 | Phase 3: the scene |
| v459 | `Snow` sound: SoundGroup set, insert tag removed |
| v460 | Phase 4: panel rows, the "no scene" row became the new-banner row |

Phases 5 and 6 changed nothing in the place.

Backups in `ServerStorage.ScriptBackups`:
- `2026-12-15_BeforeSlothAwakening`;
- `2026-12-15_BeforeSlothClips`;
- `2026-12-15_BeforeSlothScene`;
- `2026-12-15_BeforeSlothGacha`.

## Next

All seven Sins now have an awakening. What is left is the owner's: publish the clips of all seven, watch each scene
once (by eye and ear, ideally on a phone too), and publish the place.
