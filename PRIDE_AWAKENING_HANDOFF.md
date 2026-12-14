# Pride awakening: handoff

Third class awakening ("The Appraisal"). The brief and the Phase 0 audit are in
[PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md). It is built on the Lust and Wrath system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md).

Status: done, Phases 0–6 (Lobby v401, not published). Final report in Indonesian:
[PRIDE_AWAKENING_FINAL_REPORT_ID.md](PRIDE_AWAKENING_FINAL_REPORT_ID.md). A new Pride plays the cinematic in Studio. In live,
`CanPlay("Inspector")` is false while its 13 animation IDs are 0, so players skip it until the owner publishes them.

## Stage (Phase 1)

`Workspace.RoleBoard.Awakening.Pride`. The markers are copies of Wrath's marker parts: anchored, Transparency 1,
CanCollide, CanTouch and CanQuery off. Stage parts are cyan 3FC8E8, PlayerMark is grey D2D2D0, and the camera parts
are yellow F0C850 with a `FieldOfView` attribute.

### `Stage`

| Marker | Floor position | Facing | Use |
| --- | --- | --- | --- |
| `PrideStart` | -71.49, 76.13 | +X | his throne spot (reference only) |
| `StandMark` | -69.55, 76.13 | +X | where he stands after rising, clear of the cushion lip (x -70.18) |
| `PrideWaypoint01` | -66.04, 78.59 | | the player's front-left. The walk from `StandMark` touches the circle here, so it never cuts inside it |
| `PrideWaypoint02` | -64.50, 79.13 | | left side, 3.0 from the player |
| `PrideWaypoint03` | -62.38, 78.25 | | back-left, 3.0 |
| `PrideWaypoint04` | -62.10, 76.13 | | straight behind, 2.4 |
| `PrideWaypoint05` | -62.38, 74.01 | | back-right, 3.0 |
| `PrideWaypoint06` | -65.40, 72.93 | | right side, a little forward, 3.3 |
| `VerdictMark` | -66.66, 74.39 | +X | in front of the player and 1.74 to their right, so his right arm lines up with their face |
| `PlayerMark` | -64.50, 76.13 | -X | the player proxy, facing the bench |

Every waypoint and `VerdictMark` have `ReferenceScale` 1.276 (1.16 × 1.1, because Pride is scaled 10 % above the
player; see Clips). The circle grows and shrinks with the player's size, like Lust's hug point and Wrath's grab point.

Phase 2 mirrored the circle (it now goes round the player's left side first) and widened it at the sides. The verdict
moved to the player's front-right, because his right arm has to reach their chin.

### `Cameras`

| Camera | Eye | Looks at | FOV | Shot |
| --- | --- | --- | --- | --- |
| `Establish` | -56.5, 5.5, 82.5 | -67.5, 3.0, 76.1 | 50 | wide: the bench with Pride, the player on the right |
| `Appraise` | -62.6, 5.4, 77.4 | -71.3, 4.6, 76.1 | 38 | over the player's shoulder onto Pride on the throne |
| `Rise` | -63.5, 4.4, 82.0 | -67.8, 3.7, 76.6 | 45 | side: Pride standing, the player at the right of frame |
| `Circle` | -57.5, 8.0, 70.5 | -64.5, 2.8, 76.1 | 50 | high three-quarter wide over the whole circle |
| `Verdict` | -62.4, 4.6, 71.4 | -65.6, 4.3, 75.3 | 42 | side two-shot, waist up (moved in Phase 2 with the verdict) |
| `Transfer` | -67.6, 4.9, 77.7 | -64.5, 5.2, 76.1 | 40 | the player's face and the crown (moved in Phase 2, it stood where Pride now stands) |
| `Final` | -68.5, 3.2, 74.2 | -64.5, 4.4, 76.13 | 45 | low angle on the player under the title |

## Config (`ClassAwakeningConfig.CLASSES.Inspector`)

| Field | Value |
| --- | --- |
| `Sequence` | `TheAppraisal` (Phase 3) |
| `Assets` | `ReplicatedStorage.ClassAwakeningAssets.Pride` (empty `Clips`, `Effects` and `Audio` folders) |
| `Showcase` / `Stage` | `Inspector` / `Pride` |
| `Color` | 3FC8E8 |
| `Marks` | Player `PlayerMark`, Meet `VerdictMark`, Stand `StandMark` |
| `Copy` | LEGENDARY CLASS ACQUIRED / PRIDE / THE INSPECTOR / NOTHING ESCAPES YOUR EYE. |
| `Lines` | "You'll do.", "Chin up. You represent me now.", "Don't disappoint me." |
| Clips | Rise, Walk, Side, Verdict, Fade (Pride), plus Wait, ChinReaction, PrideReaction and Proud (proxy, R15/R6) |
| `Animations` | the 13 published IDs, all 0 for now |
| Movement | `Path` PrideWaypoint01–06, `WalkSpeed` 3.9, `WalkTurn` 8, `RiseMove` 0.6 s Sine InOut |
| Crown | `Crown` "GoldCrown", `Monocle` "MonocleAccessory", `CrownFit` 0.8 (the crown fits an R6 head 1.25 deep at size 1) |
| `Scale` | `PerShoulder` 1.1 / 3.82, `Min` 1.05, `Max` 1.54: 10 % taller than Lust and Wrath at the same player |
| `Camera` | Start Establish, then Appraise, Rise, Circle, Verdict, Transfer, Final |

`Timing`, `FadeOut`, `Pulse`, `GlowOut` and `Sounds` were added in Phase 3 (see "Scene").

## Shared code change (Phase 1)

`LobbyClient.ClassAwakening`:

- `prepare` stores `scene.PlayerFloor`.
- `route`: a waypoint with a `ReferenceScale` attribute is placed relative to the player mark and scaled by
  `scene.Scale / ReferenceScale`, the same rule as the meeting point. Waypoints without the attribute work as before.
  Lust's two waypoints have none, so Lust is unchanged.

Backup: `ServerStorage.ScriptBackups.2026-12-11_BeforePrideAwakening` holds ClassAwakening, GachaScreen,
ClassAwakeningConfig, AwakeningPreviewConfig and AwakeningPreview.

## Tests (Phase 1, Studio Play, R15 avatar)

- **Route, scaled to the player** (your avatar: shoulder 4.43, scale 1.159):

| Scale | Route | Walk time | Closest to the player |
| --- | --- | --- | --- |
| 1.159 (your avatar) | 14.84 studs | 4.27 s | 2.22 (on the chord between two waypoints) |
| 0.95 (smallest) | 12.99 | 4.56 | 1.82 |
| 1.40 (largest) | 17.03 | 4.05 | 2.68 |

  - Before the fix, the first leg from the bench came within 2.17 of the player, about shoulder to shoulder.
    `PrideWaypoint01` now makes it touch the circle instead.
- **Cameras:** every target was projected with the real viewport (1222 × 602) and ray-checked for walls.
  - Establish: Pride seated at x -0.14, the player at x +0.16, both full figure.
  - Appraise: Pride's head at the centre with the crown above it, the player's head lower right (x +0.67).
  - Rise: Pride's head x -0.16, his feet at the bottom edge, the player at x +0.67.
  - Circle: all eight route points, head and feet, are in frame (x -0.29..+0.26).
  - Verdict: both heads at y +0.44..+0.59, framed waist up.
  - Transfer: the player's head at the centre, the crown at y +0.42 after the re-aim (it was +0.95).
  - Final: the player's head at y +0.28.
  - No wall between any camera and its targets. One ray aimed at floor level hit the floor itself; feet just above
    it are clear.
- **Checks:**
  - `FindAll` for a new Pride, Wrath and Lust returns `Wrath, Medium`: Pride is skipped while he has no sequence.
  - `CanPlay`: Inspector false, Wrath and Medium true (Studio clips).
  - Lust's Walk preview and Wrath's Walk preview both finished (`true`) after the `route` change.
  - `Preview("Inspector", "Walk")` returns false ("clip"), as expected with no clips yet.
- **Not tested:**
  - anything visual (the 3D view still renders black in captures);
  - the real `prepare` for Pride (it stops at the missing clips);
  - R6 players.

## Clips (Phase 2)

Built with the same `PoseBuilder` pipeline into `ReplicatedStorage.ClassAwakeningAssets.Pride.Clips`: 13
KeyframeSequences, no scripts.

New authoring modules in `ServerStorage.ClassAwakeningAuthoring`: `PrideClipSpec`, `PrideReactionSpec` (uses the
shared `ReactionRig`) and `BuildPrideClips`. Rebuild in Edit with:

`local f = game.ServerStorage.ClassAwakeningAuthoring:Clone(); require(f.BuildPrideClips)(); f:Destroy()`

| Clip | Length | Loop | Markers | Content |
| --- | --- | --- | --- | --- |
| `PrideAwakeningRise` | 2.85 | no | Glint 0.85, Push 1.5, Up 2.15 | starts exactly on the throne pose (difference 0.0000); notices the player, leans in to peer, the arm comes off the backrest, sits up, stands smoothly, tugs his jacket, hands behind his back |
| `PrideInspectWalk` | 0.90 | yes | none | measured forward walk, hands behind his back, chin up, head turned 30° to the player (bench → circle) |
| `PrideSideStep` | 0.80 | yes | none | **new, the 13th clip.** Side-step to his right while facing the player, hands behind his back, looking them up and down (the circle) |
| `PrideVerdict` | 3.20 | no | Chin 0.72, Line 1.2, Lift 1.8, Crown 2.6 | plant, right hand under the chin, a small lift, hold; the hand goes to his own crown, carries it up, half a step in and a 12° lean, sets it on the player's head, then the arm goes up and back as he straightens |
| `PrideGlassFade` | 1.90 | no | Shatter 0.95, Pulse 1.35 | steps back 0.2, lowers the arm out to the side, a satisfied nod, chin up |
| `PlayerScrutinyWait` R15/R6 | 3.20 | yes | none | standing stiff, a glance left, a swallow, a glance right |
| `PlayerChinReaction` R15/R6 | 2.60 | no | none | starts at Pride's `Chin`: chin lifted (head up 14–16°, turned to him), a swallow, holds still; a small dip at 1.85 when the crown lands |
| `PlayerPrideReaction` R15/R6 | 2.40 | no | Pulse 0.5, Settle 2.2 | the pulse lifts them, a breath down, then shoulders back, chest up, chin up |
| `PlayerPrideIdle` R15/R6 | 3.00 | yes | none | proud stance with a slow breath and a cuff adjust |

### Why Pride is 10 % taller, and why he side-steps

Found with the arm solver (Pride's real joints, the `PoseBuilder` maths) and the paired check below:

- **Reach:** an R6 arm is straight and reaches 1.5 × scale from the shoulder. At the player's own height, the
  player's head top sits at Pride's highest possible hand, so he can't set a crown on it. At 1.1× he can come within
  about 0.45, and he looks down on the player, which suits him.
- **The monocle:** a straight arm can't touch his own face (the hand stops 0.39 away, beside the cheek). So he leans
  in and peers instead; the glint on the lens comes in Phase 3.
- **The circle:** an R6 body is 4 studs wide with the arms. Walking forward round the player at 2.4, his arm went
  through them. Facing the player and side-stepping needs only his depth (about 0.6). So the circle uses
  `PrideSideStep`; `PrideInspectWalk` is only for the walk from the bench to the circle.

### Paired check (Studio Play)

Pride and a copy of each player were placed on the real marks at their real scales. The clips ran together, sampled
every 0.05 s (`PlayerChinReaction` starts at the `Chin` marker). For the circle, Pride stood on every waypoint and at
the thirds of every leg, facing the player, in all four side-step phases. Overlaps are measured between part boxes, so
they overstate the real meshes.

| Player | Pride scale | Circle overlap | Hand to chin (avg) | Right arm in player | Rest of body in player | Faces (min) | Crown gap at `Crown` | Fade overlap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Your R15 avatar | 1.275 | 0 % | 0.42 | 14 % at 2.50 s, mostly the hand on top of the head | 0 % | 2.07 | 0.46 | 0 % |
| Default R15 | 1.163 | 4 %, his torso against their left arm | 0.36 | 23 % at 2.50 s | 2 % | 1.89 | 0.45 | 0 % |
| Default R6 | 1.050 | 10 %, the same spot | 0.26 | 27 % at 2.50 s | 1 % | 1.70 | 0.51 | 0 % |

Fixed along the way:

- The chin hand was 0.4 below the chin with the arm in the chest (32 %). Re-solved against the measured chin:
  {108, 0, -8}.
- The crown was about 1.0 short. Now 0.45–0.51 after the 1.1× scale and the half-step.
- At 3.0 s his arm swung down through the player's chest. It now goes up and back, and lowers out to the side in the
  fade.
- The circle cut through the default rigs at the sides (12–19 %). It now runs at 3.0 at the sides and diagonals.

Peak joint speeds:

| Clip | Peak |
| --- | --- |
| Rise | 239°/s |
| InspectWalk | 124°/s |
| SideStep | 70°/s |
| Verdict | 357°/s (the arm going from the chin to his crown) |
| GlassFade | 310°/s (it was 429°/s, slowed so he never rushes) |
| Player clips | 40–155°/s |

No T-pose and no snapping. Pride's arms behind his back touch his own torso box by up to 8 % (R6 arms can't bend).

Known items for the visual review:

- **Crown:** the hand stops 0.45–0.51 short of the player's head. Phase 3 carries the crown in his hand from `Lift` and
  settles it the rest of the way onto the head at `Crown`.
- **Chin:** the hand sits under the chin, but on blocky avatars it also touches the top of the chest.
- **Default R6:** the circle brushes their left arm on one leg (10 % box overlap). The game uses R15 avatars.

## Scene (Phase 3)

`Sequences.TheAppraisal` in `LobbyClient.ClassAwakening` uses the same View/camera handoff, proxy, overlay and cleanup
as Lust and Wrath.

### Timeline

Measured in Play from a fake x1 new Pride (preview panel), in seconds from the moment the holder appears. The whole
scene took **17.1 s**.

| Time | What happens |
| --- | --- |
| 0 | `Pad` fades in (1.6 s) and the screen goes black |
| about 1.0 | Fade in on `Establish`. The clone holds his throne idle, synced to the real showcase. The proxy plays `PlayerScrutinyWait` |
| about 1.0 | `PrideAwakeningRise`, camera to `Appraise`. At the `Glint` marker: a glint on his monocle and the `Glint` ting |
| +1.35 | `Rustle`, camera to `Rise`, and `glide` to `StandMark` (0.6 s) |
| +2.5 | `PrideInspectWalk` to `PrideWaypoint01`, camera to `Circle` |
| | At waypoint 1 he switches to `PrideSideStep` and faces the player round the circle to `VerdictMark` (steps every 0.4 s, pitched up) |
| ≈8.4 | `PrideVerdict`, camera to `Verdict`. `Chin`: `PlayerChinReaction`, a soft rustle, the heartbeat. `Line`: the caption. `Lift`: the crown moves from his head to his right hand with a clink |
| ≈10.2 | `Crown`: a clink, camera to `Transfer`, and the crown settles from his hand onto the player's head in 0.3 s, resized to their head |
| +3.05 | `PrideGlassFade`. Fade timeline below |
| ≈14.0 | Title (LEGENDARY CLASS ACQUIRED / PRIDE in 3FC8E8 / THE INSPECTOR / NOTHING ESCAPES YOUR EYE.) with the `Title` sting. The pad and sting fade out |
| ≈17.1 | Fade to black, cleanup, back to the counter's Reveal shot, and the normal summary |

### Fade timeline

| Time into the fade | What happens |
| --- | --- |
| 0.6 | Caption off |
| 0.95 | `Shimmer`. `GlassBurst` on his arms and legs, which fade (0.45 s) |
| 1.05 | `Wisp`. The crown fades as a gold-to-cyan `CrownTrail` runs from it into the player's chest (0.45 s) |
| 1.15 | `GlassBurst` on the torso, which fades (0.5 s). `PlayerPrideReaction` starts |
| 1.4 | `GlassBurst` on the head; the head, hair and monocle fade last (0.45 s) |
| 1.55 | A last glint on the monocle |
| ≈1.65 | The reaction's `Pulse` marker: the heartbeat stops, `Pulse`, `ChestPulse` (cyan) |
| 2.0 | Camera to `Final`, the bursts stop emitting |
| 2.35 | A glint in the player's right eye |
| | The reaction's `Settle` marker moves the proxy into `PlayerPrideIdle` under the title |

All timings are in `ClassAwakeningConfig.CLASSES.Inspector`.

### New code

- **`walk(scene, points, final, toScale, face, track)`:** two optional arguments.
  - `face` keeps him facing a point (the player) instead of the path.
  - `track` is the clip whose loop times the step sounds.
  - Lust and Wrath don't pass them, so they are unchanged.
- **`circleWalk`:** walks to waypoint 1 with `Walk`, then switches to `Side` and faces the player for the rest. The
  scale grows along the whole route.
- **The crown:**
  - `crownOf` saves the crown's weld and unit size the first time.
  - `holdCrown` re-welds it to his hand where it is (no jump), outside the Pride model.
  - `crownOn` hides the proxy's own hat-attachment accessories (only on the proxy), then settles the crown onto the
    proxy's `HatAttachment` and resizes it to the proxy's head (`CrownFit`).
  - `crownHome` puts it back, for preview loops.
  - Everything stays in the local holder, so cleanup removes it. The real Pride keeps his crown.
- **Effects:** `glint` (a glint plus a small light and the ting), `eyeOffset` (the right eye on R15 and R6 heads),
  `crownTrail`, `glassBurst`.
- **Previews:**
  - `PridePreviews`: Rise, Walk (and Side), Verdict / ChinReaction (with the crown hand-off), Fade / PrideReaction
    (sounds and effects, crown placed at once), Wait, Proud.
  - `reset` calls `crownHome` between loops.

### Assets

- **`Pride.Effects`:** copies of the Wrath templates, recoloured.
  - `GlassBurst`: pale cyan haze and cyan shards.
  - `ChestPulse`: cyan.
  - `Glint`: a flash plus a light.
  - `CrownTrail`: gold to cyan.
- **`Pride.Audio`:**
  - new and gated: Pad, Glint, Crown (see ASSET_SECURITY_REPORT.md);
  - copied from Lust: Step, Rustle, Shimmer, Wisp, Beat, Pulse, Title.

### Preview panel (pulled forward from Phase 4)

The MCP's Luau runs with its own copy of the modules, so a fake pull has to be clicked on the panel. So these rows
were added now:

- `PULL x1  NEW PRIDE`;
- the "no scene" row is now `NEW GREED` (Pride has a scene);
- PRIDE CLIPS and PRIDE PLAYER CLIPS (R15 and R6).

### Clip change

`PlayerChinReaction` was lengthened to 4.0 s. At 2.6 s it ended 0.8 s before the pride reaction started, which left
the proxy in its default pose. Now the proxy is never without a playing clip (measured: 0.00 s).

### Tests (Phase 3, Studio Play, R15 avatar)

- **Fake x1 new Pride from the panel, run three times:**
  - every cue in order (see the timeline);
  - the title PRIDE in 3FC8E8;
  - the summary "PRIDE / NEW / LEGENDARY · CLASS · NEW";
  - `Class` stayed empty;
  - the real Pride still has his crown, nothing hidden.
- **Crown on your head:** 0.13 from your `HatAttachment` (the crown's own offset), resized to 0.86 for a 1.06
  head. Your own hat was hidden on the proxy only (3 parts).
- **The server during the scene:** no `ClassAwakening` folder.
- **Previews (cloned module):** all returned `true`:
  - Rise, Walk, Verdict, Fade, Wait and Proud on your avatar;
  - ChinReaction on the R6 dummy with Partner OFF;
  - PrideReaction on the R6 dummy;
  - Verdict with the Front camera.
  - Lust's Hug and Wrath's Grab still work.
  - Camera Custom afterwards.
- **Loop mode (Fade):** a fresh crown on the head each loop. Cancel removed everything.
- **Respawn during the circle and with the crown on your head:**
  - holder gone, camera Custom;
  - the real Pride visible with his crown and NameTag;
  - fade and overlay hidden, HUD on, ambience 0.100;
  - 0 stray effects;
  - only one crown left in the world.
- **Console:** no errors from the cinematic code.

**Not tested:**

- visuals and sound by ear;
- R6 players;
- phone text;
- a real server pull;
- the batch chains with Wrath and Lust (Phase 4).

### Known items for the visual review

- **Length:** 17.1 s, longer than Lust (13.7) and Wrath (12.5), mostly the 4 s circle and the 3 s verdict. Easy to
  tighten after watching: `WalkSpeed`, `WalkAt`, `VerdictHold`.
- **Crown settle:** the crown slides about 0.45 from his hand to the head in 0.3 s.
- **Side-step at 3.9 × scale:** the feet may look like they slide.

## Gacha integration (Phase 4)

No gacha code changed. Pride goes through the batch system built for Wrath (`FindAll`, `Play` with `Hold`,
`Release`, `GachaScreen.awaken`):

- Every new class with a scene plays, rarest first, then by batch position.
- Pride and Wrath are both Legendary, so whichever comes first in the batch plays first. Lust (Epic) plays after both.

Backup: `ServerStorage.ScriptBackups.2026-12-11_BeforePrideGacha`.

### Preview panel

New pull rows in `AwakeningPreviewConfig`, added after the Phase 3 rows:

| Row | `FindAll` order |
| --- | --- |
| `PULL x1  NEW PRIDE` (Phase 3) | Inspector |
| `PULL x10  NEW PRIDE AT #4` | Inspector |
| `PULL x1  DUPLICATE PRIDE` | none |
| `PULL x10  NEW WRATH #2 + PRIDE #6` | Wrath, Inspector |
| `PULL x10  NEW PRIDE #3 + WRATH #8` | Inspector, Wrath |
| `PULL x10  NEW LUST #1 + PRIDE #5 + WRATH #9` | Inspector, Wrath, Medium |
| `PULL x1  NEW GREED (NO SCENE)` | none |

The rows share small result constants (`COINS`, `FLARE`, `PATCH`, `RUST`, `ENVY_OLD`, `PRIDE_DUPLICATE`) at the top
of the file.

### Tests (Phase 4, Studio Play, R15 avatar, panel clicks)

| Test | Result |
| --- | --- |
| x10 new Pride at #4 | one Pride scene; the summary shows PRIDE / NEW at #4 among the other nine; `Class` empty |
| x1 duplicate Pride | no scene; "PRIDE  +300 XP  LEGENDARY · CLASS · DUPLICATE" |
| x1 new Greed | no scene; "GREED  NEW" |
| Wrath #2 + Pride #6 | Wrath, then Pride. The holder swapped in the same frame under a fully black fade (transparency 0.00). Titles WRATH D8392E then PRIDE 3FC8E8. Summary WRATH then PRIDE. Fade hidden after, ambience 0.100 |
| Pride #3 + Wrath #8 | Pride, then Wrath, same checks |
| Lust #1 + Pride #5 + Wrath #9 | Pride → Wrath → Lust, both swaps fully black. Titles in each colour. Summary in batch order (LUST, PRIDE, WRATH). About 48 s in all. After: 0 showcase parts hidden, Pride's crown in place, ambience 0.100 |
| Respawn during Pride's crowning in the Pride + Wrath batch | Wrath never started. Holder gone, camera Custom, fade and overlay hidden, gacha closed, HUD on, ambience 0.100. Nothing hidden, one crown in the world, 0 stray effects |

**Not tested:**

- a real server pull with Pride, or with two classes (very unlikely odds);
- visuals and sound by ear.

**Note:** a batch with all three new classes runs about 48 s before the summary. That is rare (three first-time
Sins in one x10), but if it feels too long, the later scenes in a chain could skip their establishing beats.

## Regression (Phase 5, Studio Play, R15 avatar, Lobby v401)

| Test | Result |
| --- | --- |
| Lust fake x1 | LustClone scene 13.7 s, title LUST 966EA0 (as before) |
| Wrath fake x1 | WrathClone scene 12.6 s, title WRATH D8392E (as before) |
| Real server x10 batches (admin gave 120,000 coins; a x10 costs 3,600) | **Batch 3 rolled a new Pride and a new Lust.** The real chain played Pride (17.3 s), then Lust, then the summary with PRIDE / NEW. Batches 1–2: no new scene class, no scene |
| After the real new Pride | Server: `ClassOwned_Inspector` true, `Class` still empty (not equipped) |
| Server during the real Pride scene | no `ClassAwakening` folder; the showcase Pride at its normal pivot with his crown, 0 transparent parts, NameTag on |
| Respawn during the rise (2.2 s in) | clean |
| Respawn during the chin lift (caption about to show) | clean; no heartbeat left playing |
| Respawn during the glass fade (crown trail flying) | clean; the real Pride not left faded (0 transparent parts) |
| Respawn during the title | clean; title hidden |
| Respawn during the circle and with the crown on (Phase 3), and mid-chain (Phase 4) | clean |
| LEAVE right after a Pride scene | gacha closed, camera Custom, own character visible, walk speed 16, LobbyHud on, ambience 0.100, nothing hidden on the bench |
| Reopen, then a real x1 | 150 COINS, normal line, no scene |
| Phone (simulated iPhone 7, 666 × 374; the overlay renders at about 0.41) | Caption 13 px; the longest Pride line "Chin up. You represent me now." uses about 202 of 302 px. Title: Tag 10 px, PRIDE 49 px, THE INSPECTOR 15 px, "NOTHING ESCAPES YOUR EYE." 10 px using 169 of 248 px. All on screen, all fit. Simulator reset to default afterwards |
| Console | no errors from the cinematic code (only the usual Studio DataStore warnings) |

"Clean" means, after the respawn:

- the holder is gone;
- the camera is Custom;
- the real Pride is visible with his crown and NameTag, and there is only one crown in the world;
- the fade and overlay are hidden;
- LobbyHud is on;
- the ambience is at 0.100;
- there are no stray effects.

**Not tested:**

- a real second player (the server check stands in for it);
- a real R6 player (the game uses R15 avatars; only the R6 dummy previews ran);
- gamepad;
- visuals and sound by ear;
- published animation IDs.

## Next

- **Owner:**
  - watch it in Play (panel: `PULL x1  NEW PRIDE`);
  - publish the 13 KeyframeSequences in `ReplicatedStorage.ClassAwakeningAssets.Pride.Clips` and send their IDs for
    `ClassAwakeningConfig.CLASSES.Inspector.Animations`;
  - the 12 Wrath and 12 Lust clips are still waiting too.
- **Tuning after watching**, all in `ClassAwakeningConfig.CLASSES.Inspector`:
  - length (17.1 s): `WalkSpeed`, `WalkAt`, `VerdictHold`;
  - the crown's 0.45 slide onto the head: `CrownSettle`;
  - foot slide in the side-step: `WalkSpeed` or the `PrideSideStep` stride in `PrideClipSpec`.
- **Next Sin:** Greed, then Gluttony, Envy, Sloth. Each starts with a brief for approval.
