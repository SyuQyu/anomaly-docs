# Pride awakening: handoff

Third class awakening ("The Appraisal"). The brief and the Phase 0 audit are in
[PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md). It is built on the Lust and Wrath system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md).

Status: Phase 1 done (Lobby v393, not published). Pride has a stage, cameras and a config entry, but no clips or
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
| `PrideWaypoint01` | -65.53, 73.96 | | the player's front-right. The walk from `StandMark` touches the 2.4 circle here (64.6° + 3°), so it never cuts inside it |
| `PrideWaypoint02`–`06` | radius 2.4 round the player at 90°, 135°, 180°, 225°, 270° from their front | | right side, back-right, back, back-left, left side |
| `VerdictMark` | -66.27, 77.90 | toward the player | front-left at 45°, 2.5 from the player |
| `PlayerMark` | -64.50, 76.13 | -X | the player proxy, facing the bench |

Every waypoint and `VerdictMark` have `ReferenceScale` 1.16. The circle grows and shrinks with the player's size,
like Lust's hug point and Wrath's grab point.

### `Cameras`

| Camera | Eye | Looks at | FOV | Shot |
| --- | --- | --- | --- | --- |
| `Establish` | -56.5, 5.5, 82.5 | -67.5, 3.0, 76.1 | 50 | wide: the bench with Pride, the player on the right |
| `Appraise` | -62.6, 5.4, 77.4 | -71.3, 4.6, 76.1 | 38 | over the player's shoulder onto Pride on the throne |
| `Rise` | -63.5, 4.4, 82.0 | -67.8, 3.7, 76.6 | 45 | side: Pride standing, the player at the right of frame |
| `Circle` | -57.5, 8.0, 70.5 | -64.5, 2.8, 76.1 | 50 | high three-quarter wide over the whole circle |
| `Verdict` | -62.2, 4.5, 80.3 | -65.4, 4.2, 77.0 | 42 | side two-shot, waist up |
| `Transfer` | -67.4, 4.9, 74.5 | -64.5, 5.2, 76.1 | 40 | the player's face and the crown |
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
| Clips | Rise, Walk, Verdict, Fade (Pride), plus Wait, ChinReaction, PrideReaction and Proud (proxy, R15/R6) |
| `Animations` | the 12 published IDs, all 0 for now |
| Movement | `Path` PrideWaypoint01–06, `WalkSpeed` 3.0, `WalkTurn` 8, `RiseMove` 0.6 s Sine InOut, `Scale` the same as Lust and Wrath |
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

## Next

- **Phase 2:** the 12 clips. The chin lift and crown placement are checked numerically against your avatar, default
  R15 and the R6 dummy.
