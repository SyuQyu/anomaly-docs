# Greed awakening: handoff

Fourth class awakening ("The Deal"). The brief and the Phase 0 audit are in
[GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md). It is built on the Lust, Wrath and Pride system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md).

Status: Phase 2 done (Lobby v414, not published). The 12 clips exist; there is no scene yet. `FindAll` skips
Greed until `Sequences.TheDeal` exists (Phase 3).

## Stage (Phase 1)

`Workspace.RoleBoard.Awakening.Greed`. The markers are copies of Pride's marker parts: anchored, Transparency 1,
CanCollide, CanTouch and CanQuery off. Stage parts are gold D9A93A, PlayerMark is grey D2D2D0, and the camera parts
are yellow F0C850 with a `FieldOfView` attribute.

### `Stage`

| Marker | Floor position | Facing | Use |
| --- | --- | --- | --- |
| `GreedStart` | -71.49, 72.08 | +X | his seat (reference only) |
| `StandMark` | -69.55, 72.60 | +X | where he stands after rising: 0.96 clear of the seat lip (x -70.51) and moved 0.52 away from Gluttony |
| `DealMark` | -65.84, 71.48 | +X | the handshake spot, `ReferenceScale` 1.159 (moved 0.22 back in Phase 2) |
| `PlayerMark` | -63.00, 72.60 | -X | the player proxy |

`DealMark` sits 2.45 × scale in front of the player and 0.97 × scale toward the player's right. Phase 0 solved
2.26 with straight arms; Phase 2 found an R15 arm needs a bit more room to bend at the elbow without its forearm
hugging the belly, so it moved back 0.19 × scale. With `ReferenceScale` 1.159 it moves with the player's size:

| Greed scale | `DealMark` used |
| --- | --- |
| 0.95 (smallest) | -65.33, 71.68 |
| 1.159 (your avatar) | -65.84, 71.48 |
| 1.40 (largest) | -66.43, 71.24 |

The walk from `StandMark` to `DealMark` is about 3.9 studs, with no waypoints (`Path = {}`, like Wrath).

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

## Clips (Phase 2)

Built with the same `PoseBuilder` pipeline into `ReplicatedStorage.ClassAwakeningAssets.Greed.Clips`: 12
KeyframeSequences, no scripts.

New authoring modules in `ServerStorage.ClassAwakeningAuthoring`: `GreedClipSpec`, `GreedReactionSpec` (uses the
shared `ReactionRig`, plus a per-rig right arm for the handshake) and `BuildGreedClips`. Rebuild in Edit with:

`local f = game.ServerStorage.ClassAwakeningAuthoring:Clone(); require(f.BuildGreedClips)(); f:Destroy()`

| Clip | Length | Loop | Markers | Content |
| --- | --- | --- | --- | --- |
| `GreedAwakeningRise` | 3.75 | no | Flip 1.3, Catch 1.75, Push 2.35, Up 3.0 | starts exactly on the showcase pose (difference 0.0000); the drumming stops and his head comes up with a tilt; the left hand drops to the pouch, comes up and flicks the coin; the right hand catches it; he leans in, rises without using his knees, rolls his shoulders, and ends with the coin hand low and the left hand on the pouch |
| `GreedSwaggerWalk` | 0.90 | yes (Movement) | none | loose walk: shoulders swing and roll, the coin hand swings, the left hand stays on the pouch, head tilted toward the player |
| `GreedDeal` | 3.95 | no | Offer 0.8, Grip 1.6, Line 2.85, Release 3.35 | plant, offer the right hand, wait, grip, two pumps, a left-hand point at the player ("it's a deal"), let go, settle |
| `GreedCoinFade` | 2.90 | no | Spill 1.65, Pulse 2.1 | a two-finger salute from the brow that flicks outward, a step back, a grin with the chin up |
| `PlayerDealWait` R15/R6 | 3.20 | yes | none | wary: a glance at his hands, a weight shift, looks back up |
| `PlayerHandshake` R15/R6 | 4.35 | no | none | starts at Greed's `Offer`: looks at the hand, hesitates, reaches, takes it at 0.8 (Greed's `Grip`), two pumps in time with his, a small nod at the line, then holds the hand palm up and looks down at the coin |
| `PlayerGreedReaction` R15/R6 | 2.40 | no | Pulse 0.55, Settle 2.2 | from the palm look: closes the fist, the pulse lifts them, settles, then a loose stance with the weight on one leg |
| `PlayerGreedIdle` R15/R6 | 3.00 | yes | none | the loose stance with a slow breath and a small toss of the fist |

### What the arm solver changed

Solved with the real joints (Greed's R6 rig, the default R15 rig and the R6 dummy):

- **No push off the knees.** Seated, his thighs angle down and his straight arms end about 0.5 above them. So he
  rises with his arms forward for balance instead, like Pride.
- **No chain tug.** A straight R6 arm stops 0.43 in front of his own chest. It became a shoulder roll and a neck
  tilt.
- **No two-handed clasp** (Phase 0): his left hand is 0.52 short. It is a left-hand point at the player instead.
- **The coin flip** goes from the left hand (pouch side) to the right hand.
- **The player's handshake arm:** reaching inward to the meeting point needs the upper arm turned in (66°) with the
  elbow bent about 60°. `ReactionRig` has no upper-arm twist, so `GreedReactionSpec` sets the right upper arm
  directly for those keys (R15) and the whole right arm (R6, straight arm through the grip point).
- **Greed's arms on the seat:** his showcase arms are authored with a twist. Rebuilding them as plain angles made his
  right arm swing into Pride's arm on the backrest (11 %), so the first two keys keep his showcase arms and only move
  the head and the left hand.

### Paired check (Studio Play)

Greed and a copy of each player were placed on the real marks at their real scales. The clips ran together, sampled
every 0.05 s (`PlayerHandshake` starts at Greed's `Offer`; `PlayerGreedReaction` at `Spill`). Overlaps are measured
between part boxes, so they overstate the real meshes.

| Player | Greed scale | Hand gap while shaking (avg / max) | Greed's right arm in player | Rest of Greed in player | Player in Greed | Faces (min) | Fade overlap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Your R15 avatar | 1.159 | 0.45 / 0.45 | 4 % | 0 % | 2 % | 2.92 | 0 % |
| Default R15 | 1.042 | 0.10 / 0.37 | 4 % | 0 % | 1 % | 2.63 | 0 % |
| R6 dummy | 0.95 | 0.09 / 0.27 | 4 % | 0 % | 0 % | 2.42 | 0 % |

- **Your avatar's hand gap (0.45)** is sideways: your arm proportions put your hand 0.41 further in than the
  default rig with the same angles. Your grip point still sits inside Greed's fist block (0.38 from its centre line,
  the fist is 0.58 wide on each side), so it reads as a clasp. The 4 % is that contact.
- **Gluttony and Pride:** the rise, the glide to `StandMark` and the first 2 studs of the walk never touch Gluttony
  (0 %). Pride's arm on the backrest touches Greed's right shoulder by 4 % only in the showcase pose itself (it is
  already like that on the bench); after the first 0.75 s, 0 %.
- **Faces** stay at least 2.42 apart.

Peak joint speeds (measured in Play):

| Clip | Peak |
| --- | --- |
| Rise | 353°/s (the left hand going to the pouch) |
| SwaggerWalk | 280°/s (hips) |
| Deal | 379°/s (the left-hand point) |
| CoinFade | 432°/s (the salute flick, meant to be quick) |
| Player clips | 34–390°/s (the highest is the wrist closing into a fist) |

Several keys were spread out to get here (first passes measured up to 713°/s). No T-pose and no snapping.

Known items for the visual review:

- **The flick:** the coin itself is not in the clip; Phase 3 tweens it from the left hand to the right on `Flip` and
  `Catch`.
- **Your avatar's handshake** meets at the outer edge of his fist (see above). Other avatars land between 0.1 and 0.45.
- **The salute:** a straight R6 arm stops about 0.12 short of his brow, so it reads as a salute from the side of the
  head.

## Next

- **Phase 3:** `Sequences.TheDeal`, the coin prop and its helpers (flip, catch, hand-off to the player's grip),
  effects (falling gold, coin trail, glint), sounds through the asset gate, and `GreedPreviews`.
