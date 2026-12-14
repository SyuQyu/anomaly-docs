# Greed awakening: handoff

Fourth class awakening ("The Deal"). The brief and the Phase 0 audit are in
[GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md). It is built on the Lust, Wrath and Pride system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md).

Status: Phase 1 done (Lobby v410, not published). There is no scene yet: `FindAll` skips Greed until
`Sequences.TheDeal` exists (Phase 3), and `CanPlay("Regular")` is false while there are no clips.

## Stage (Phase 1)

`Workspace.RoleBoard.Awakening.Greed`. The markers are copies of Pride's marker parts: anchored, Transparency 1,
CanCollide, CanTouch and CanQuery off. Stage parts are gold D9A93A, PlayerMark is grey D2D2D0, and the camera parts
are yellow F0C850 with a `FieldOfView` attribute.

### `Stage`

| Marker | Floor position | Facing | Use |
| --- | --- | --- | --- |
| `GreedStart` | -71.49, 72.08 | +X | his seat (reference only) |
| `StandMark` | -69.55, 72.60 | +X | where he stands after rising: 0.96 clear of the seat lip (x -70.51) and moved 0.52 away from Gluttony |
| `DealMark` | -65.62, 71.48 | +X | the handshake spot, `ReferenceScale` 1.159 |
| `PlayerMark` | -63.00, 72.60 | -X | the player proxy |

`DealMark` sits 2.26 × scale in front of the player and 0.97 × scale toward the player's right (Phase 0
handshake solve). With `ReferenceScale` 1.159 it moves with the player's size:

| Greed scale | `DealMark` used |
| --- | --- |
| 0.95 (smallest) | -65.15, 71.68 |
| 1.159 (your avatar) | -65.62, 71.48 |
| 1.40 (largest) | -66.16, 71.24 |

The walk from `StandMark` to `DealMark` is about 4.1 studs, with no waypoints (`Path = {}`, like Wrath).

### `Cameras`

| Camera | Eye | Looks at | FOV | Shot |
| --- | --- | --- | --- | --- |
| `Establish` | -56.0, 5.5, 79.0 | -67.0, 3.0, 72.3 | 50 | wide: Greed on the bench, the player on the right |
| `Pitch` | -59.8, 6.0, 74.2 | -71.2, 4.3, 72.1 | 36 | over the player's left shoulder onto Greed and the coin flip |
| `Rise` | -63.0, 4.8, 81.5 | -66.8, 3.9, 72.5 | 48 | side: Greed standing at the left, the player at the right |
| `Approach` | -56.5, 7.0, 66.5 | -66.2, 3.4, 72.2 | 50 | high, from behind the player: Greed walking toward them |
| `Deal` | -64.5, 4.9, 79.8 | -64.4, 4.4, 72.0 | 44 | side two-shot of the handshake |
| `Transfer` | -66.8, 5.2, 75.0 | -63.0, 4.7, 72.6 | 48 | the player's front-left: face, chest and the coin hand, away from Greed |
| `Final` | -67.2, 2.6, 74.2 | -63.0, 4.3, 72.6 | 45 | low angle on the player under the title |

## Config (`ClassAwakeningConfig.CLASSES.Regular`)

| Field | Value |
| --- | --- |
| `Sequence` | `TheDeal` (Phase 3) |
| `Assets` | `ReplicatedStorage.ClassAwakeningAssets.Greed` (empty `Clips`, `Effects` and `Audio` folders) |
| `Showcase` / `Stage` | `Regular` / `Greed` |
| `Color` | D9A93A |
| `Marks` | Player `PlayerMark`, Meet `DealMark`, Stand `StandMark` |
| `Copy` | LEGENDARY CLASS ACQUIRED / GREED / THE REGULAR / EVERYTHING HAS A PRICE. |
| `Lines` | "Pleasure doing business.", "Keep the change.", "Don't spend it all in one place." |
| Clips | Rise, Walk, Deal, Fade (Greed), plus Wait, Handshake, GreedReaction and Confident (proxy, R15/R6) |
| `Animations` | the 12 published IDs, all 0 for now |
| Movement | `Path` {}, `WalkSpeed` 3.0, `WalkTurn` 10, `RiseMove` 0.6 s Sine InOut |
| Props | `Coin` "Coin" (template in `Greed.Effects`, Phase 3), `Pouch` "MoneyPouchAccessory" |
| `Scale` | `PerShoulder` 1 / 3.82, `Min` 0.95, `Max` 1.4 (the same as Lust and Wrath) |
| `Camera` | Start Establish, then Pitch, Rise, Approach, Deal, Transfer, Final |

`Timing`, `FadeOut`, `Pulse`, `GlowOut` and `Sounds` come in Phase 3, with the scene.

No shared code changed in Phase 1. Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedAwakening` holds
ClassAwakening, GachaScreen, ClassAwakeningConfig, AwakeningPreviewConfig and AwakeningPreview.

## Tests (Phase 1, Studio Play, R15 avatar)

- **Config:** a clone of `ClassAwakeningConfig` requires cleanly. `CLASSES.Regular` has 12 animations and 8 clips;
  Medium, Wrath and Inspector are unchanged.
- **`FindAll`** for a new Greed, Pride, Wrath and Lust returns `Inspector, Wrath, Medium`: Greed is skipped while he
  has no sequence. A batch with only a new Greed returns nothing, so the gacha shows it normally.
- **`CanPlay`:** Regular false (no clips yet); Inspector, Wrath and Medium true (Studio clips).
- **`Preview("Regular", "Walk")`** returns false ("clip"), as expected.
- **Cameras:** every target was projected with the real viewport (1222 × 602) at the smallest, your and the largest
  scale (0.95, 1.159, 1.40), and ray-checked against walls, the other showcase Sins, and boxes standing in for Greed
  and the player.
  - Establish: Greed seated at x -0.13, the player at x +0.21, both full figure at every scale.
  - Pitch: Greed's head and the top of the coin flip in the centre (y +0.32), the player's head at the right edge.
  - Rise: Greed standing at x -0.27, the player at x +0.47. The player is cut at the shins.
  - Approach: Greed's whole walk and the player in frame (heads up to y +0.78).
  - Deal: both heads, both waists and the handshake point in frame at every scale (heads up to y +0.91).
  - Transfer: the player's head and chest at the centre. It was first placed behind Greed and his body blocked the
    player's face, so it moved to the player's front-left.
  - Final: the player's head at y +0.08..+0.92. It was first placed behind the handshake spot and Greed's body
    blocked it, so it moved to the player's front-left too.
  - No wall and no other Sin between any camera and its targets.
- **Console:** no errors (only the usual Studio DataStore warnings).
- **Not tested:**
  - anything visual by eye;
  - the real `prepare` for Greed (it stops at the missing clips);
  - R6 players;
  - the Gluttony clearance with a real pose (Phase 2).

## Next

- **Phase 2:** the 12 clips with `PoseBuilder` (`GreedClipSpec`, `GreedReactionSpec`, `BuildGreedClips`). The first
  frame must match his showcase pose. Paired check of the handshake (palm to palm) on your avatar, default R15 and the
  R6 dummy, and of the rise against Gluttony's right arm.
