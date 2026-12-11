# Pride awakening: handoff

Third class awakening ("The Appraisal"). The brief and the Phase 0 audit are in
[PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md). It is built on the Lust and Wrath system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md).

Status: Phase 2 done (Lobby v396, not published). Pride has a stage, cameras, a config entry and 13 clips, but no
sequence yet. `FindAll` skips him until `Sequences.TheAppraisal` exists, and `CanPlay("Inspector")` is false.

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
| `Sequence` | `TheAppraisal`, not written yet |
| `Assets` | `ReplicatedStorage.ClassAwakeningAssets.Pride` (empty `Clips`, `Effects` and `Audio` folders) |
| `Showcase` / `Stage` | `Inspector` / `Pride` |
| `Color` | 3FC8E8 |
| `Marks` | Player `PlayerMark`, Meet `VerdictMark`, Stand `StandMark` |
| `Copy` | LEGENDARY CLASS ACQUIRED / PRIDE / THE INSPECTOR / NOTHING ESCAPES YOUR EYE. |
| `Lines` | "You'll do.", "Chin up. You represent me now.", "Don't disappoint me." |
| Clips | Rise, Walk, Side, Verdict, Fade (Pride), plus Wait, ChinReaction, PrideReaction and Proud (proxy, R15/R6) |
| `Animations` | the 13 published IDs, all 0 for now |
| Movement | `Path` PrideWaypoint01–06, `WalkSpeed` 3.0, `WalkTurn` 8, `RiseMove` 0.6 s Sine InOut |
| `Scale` | `PerShoulder` 1.1 / 3.82, `Min` 1.05, `Max` 1.54: 10 % taller than Lust and Wrath at the same player |
| `Camera` | Start Establish, then Appraise, Rise, Circle, Verdict, Transfer, Final |

`Timing`, `FadeOut`, `Sounds` and the effect settings come in Phase 3.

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

## Next

- **Phase 3:** `Sequences.TheAppraisal`, which needs new code:
  - `walk` facing the player (switching from `Walk` to `Side` at `PrideWaypoint01`);
  - the crown hand-off (head → hand at `Lift` → a short settle onto the proxy's `HatAttachment` at `Crown`, sized to
    the proxy's head, with the proxy's own hat hidden);
  - the glint and glass effects;
  - the sounds through the asset gate.
