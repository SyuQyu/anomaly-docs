# Greed awakening: handoff

Fourth class awakening ("The Deal"). The brief and the Phase 0 audit are in
[GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md). It is built on the Lust, Wrath and Pride system:
[LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md).

Status: done, Phases 0–6 (Lobby v420, not published). Final report in Indonesian:
[GREED_AWAKENING_FINAL_REPORT_ID.md](GREED_AWAKENING_FINAL_REPORT_ID.md). A new Greed plays the cinematic in Studio. In live,
`CanPlay("Regular")` is false while its 12 animation IDs are 0, so players skip it until the owner publishes them.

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
| `Pitch` | -62.6, 5.4, 79.0 | -70.6, 3.4, 72.4 | 38 | opening shot (moved 2026-12-14, see "Camera calm-down"): Greed centred for the coin flip, Pride left, Gluttony right, the player just out of frame |
| `Rise` | -63.0, 4.8, 81.5 | -66.8, 3.9, 72.5 | 48 | side: Greed standing at the left, the player at the right |
| `Approach` | -56.5, 7.0, 66.5 | -66.2, 3.4, 72.2 | 50 | not used since the camera calm-down (the walk stays on `Rise`) |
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
| `Camera` | Start Pitch (cut under black), then Rise 1.6 s, Deal 1.4 s, Transfer 1.5 s, Final 1.6 s (all Sine InOut). Pitch and Approach moves removed in the camera calm-down |

`Timing`, `FadeOut`, `Pulse`, `GlowOut`, `Sounds`, `CoinFlip` and `Burst` were added in Phase 3 (see "Scene").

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

## Scene (Phase 3)

`Sequences.TheDeal` in `LobbyClient.ClassAwakening` uses the same View/camera handoff, proxy, overlay and cleanup
as the others.

### Timeline

Measured in Play from a fake x1 new Greed (preview panel), in seconds from the moment the holder appears. The whole
scene took **16.4 s**.

| Time | What happens |
| --- | --- |
| 0 | `Pad` fades in (1.6 s) and the screen goes black |
| about 0.6 | Fade in on `Pitch` (was `Establish`). The clone holds his showcase idle, synced to the real one. The proxy plays `PlayerDealWait` |
| about 1.0 | `GreedAwakeningRise`, the camera holds |
| 2.5 | `Flip`: the `Flip` ting; the coin leaves his left hand and arcs (1.4 × scale high, 3 spins, 0.45 s) to his right hand |
| 2.9 | `Catch`: the clink; the coin is welded to his right hand |
| 3.4 | `Rustle`, camera to `Rise`, `glide` to `StandMark` (0.6 s) |
| about 4.4 | `GreedSwaggerWalk` to `DealMark`, the camera holds on `Rise` (three steps) |
| 5.8 | `GreedDeal`, camera to `Deal`. `Offer`: the proxy switches to `PlayerHandshake` |
| 7.4 | `Grip`: the handshake sound and the heartbeat |
| about 8.7 | `Line`: the caption ("Pleasure doing business." / "Keep the change." / "Don't spend it all in one place.") |
| 9.2 | `Release`: the coin moves to the proxy's right hand, a soft clink, camera to `Transfer` |
| 9.6 | `GreedCoinFade` (fade timeline below) |
| 12.9 | Title (LEGENDARY CLASS ACQUIRED / GREED in D9A93A / THE REGULAR / EVERYTHING HAS A PRICE.) with the `Title` sting. The pad and sting fade out |
| 16.4 | Fade to black, cleanup, back to the counter's Reveal shot, and the normal summary |

### Fade timeline

| Time into the fade | What happens |
| --- | --- |
| 0.6 | Caption off |
| 1.6 | `Spill`. `GoldSpill` on his arms and legs, which fade (0.45 s) |
| 1.7 | The proxy switches to `PlayerGreedReaction` |
| 1.75 | `Wisp`. The coin fades as a `CoinTrail` runs from the player's palm into their chest (0.45 s) |
| 1.8 | `GoldSpill` on the torso, which fades (0.5 s) |
| 2.05 | `GoldSpill` on the head; the head and accessories fade last (0.45 s) |
| about 2.25 | The reaction's `Pulse` marker: the heartbeat stops, `Pulse`, `ChestPulse` (gold) |
| 2.6 | Camera to `Final`, the bursts stop emitting |
| 2.75 | A gold glint on the player's right hand |
| | The reaction's `Settle` marker moves the proxy into `PlayerGreedIdle` under the title |

All timings are in `ClassAwakeningConfig.CLASSES.Regular`.

### New code

- **The coin** (all local, in the holder, so cleanup removes it):
  - `makeCoin` clones `Greed.Effects.Coin`, sized to Greed's scale.
  - `coinTo` welds it to a hand's grip attachment (`RightGripAttachment`, on R6 arms and R15 hands alike).
  - `coinFlip` flies it from his left hand to his right on an arc while it spins (`CoinFlip` in the config).
  - `coinTrail` sends the gold trail from the coin to the player's chest and fades the coin.
  - `coinAway` removes it; `reset` calls it between preview loops.
- **`handOf`, `gripOf`, `fistGlint`:** small helpers for the hands and the last glint.
- **`glassBurst`** now takes its template from `Entry.Burst` (Greed uses `GoldSpill`); Pride keeps `GlassBurst` by
  default.
- **Previews (`GreedPreviews`):** Rise (with the flip), Walk, Deal / Handshake (`dealPair`, with the coin hand-off),
  Fade / GreedReaction (`spillPair`), Wait, Confident.

### Assets

- **`Greed.Effects`:** `GoldSpill` (gold haze and falling gold sparks), `ChestPulse` (gold), `Glint` (gold),
  `CoinTrail` (warm white to gold), and the `Coin` (our own cylinder, Metal, D9A93A).
- **`Greed.Audio`:**
  - new and gated: `Shake` and `Spill` (see ASSET_SECURITY_REPORT.md);
  - copied from Pride: `Pad` (slowed), `Glint`, `Flip` (Pride's `Glint` pitched up), `Catch` (Pride's `Crown`),
    `Step`, `Rustle`, `Wisp`, `Beat`, `Pulse`, `Title`.

### Preview panel (pulled forward from Phase 4)

- `PULL x1  NEW GREED`;
- the "no scene" row is now `NEW GLUTTONY` (Greed has a scene);
- GREED CLIPS and GREED PLAYER CLIPS (R15 and R6).

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedAwakening` (taken before Phase 1; Phase 3 changed only
`ClassAwakening`, `ClassAwakeningConfig` and `AwakeningPreviewConfig`).

### Tests (Phase 3, Studio Play, R15 avatar)

- **Fake x1 new Greed from the panel, run twice in full:**
  - every cue in order (see the timeline);
  - the caption "Pleasure doing business.";
  - the title GREED in D9A93A, THE REGULAR, EVERYTHING HAS A PRICE.;
  - the summary "GREED / NEW / LEGENDARY · CLASS · NEW";
  - `Class` stayed empty;
  - afterwards the real Greed is visible with his NameTag, nothing hidden, no coin left anywhere.
- **The coin:** made at `Flip`, flies 0.46 s, welded to his right hand at `Catch`, moved to your `RightHand` at
  `Release`, removed with the holder.
- **The server during the scene:** no `ClassAwakening` folder.
- **Previews (cloned module):** all returned `true`:
  - Rise, Walk, Deal, Fade, Wait and Confident on your avatar;
  - Handshake on the R6 dummy with Partner OFF;
  - GreedReaction on the R6 dummy; Handshake on the R15 dummy;
  - Deal with the Front camera.
  - Pride's Verdict, Wrath's Grab and Lust's Hug still work.
  - Camera Custom afterwards, no holder, no coin.
- **Loop mode (Fade):** exactly one coin at any moment over 12 s of loops. Cancel removed everything.
- **Respawn during the walk:** the scene stopped in the same frame as the new character. Afterwards:
  - holder gone, camera Custom;
  - the real Greed visible with his NameTag;
  - LobbyHud on, fade hidden, ambience 0.100;
  - 0 coins, 0 stray effects, no heartbeat playing.
- **Respawn during the handshake:** the respawn reached the server about 4 s late (tool delay) and landed in the fade;
  the cleanup was the same and clean.
- **Console:** no errors from the cinematic code.

**Not tested:**

- visuals and sound by ear (the coin's orientation in the hand and the spill in particular);
- R6 players;
- phone text;
- a real server pull;
- the batch chains with Lust, Wrath and Pride (Phase 4);
- the `Deal` camera was framed in Phase 1 for the handshake spot before it moved 0.22; it arrives on cue, but its
  framing was not re-projected.

### Known items for the visual review

- **Length:** 16.4 s (Lust 13.7, Wrath 12.6, Pride 17.1). Easy to tighten: `WalkAt`, `DealHold`, `PushAt`.
- **The coin in the hand:** it sits on the grip attachment, turned flat. On some avatars it may look edge-on.
- **The two-finger salute:** a straight R6 arm stops about 0.12 short of his brow.

## Camera calm-down (2026-12-14, Lobby v420)

The owner said Greed's camera made them dizzy. Compared with the other scenes it moved the most:

| Scene | Moves | Total turn | Fastest turn |
| --- | --- | --- | --- |
| Lust | 4 | 28° | 10°/s |
| Wrath | 5 | 194° | 101°/s |
| Pride | 6 | 429° | 205°/s (one move) |
| Greed before | 6 | 377° | 186°/s |
| **Greed after** | **4** | **139° measured** | **60°/s measured** |

What was wrong: a zoom in then straight back out (FOV 50 → 36 → 48 in 2 s), the walk shot swinging to the far side
(96°) and the handshake shot swinging back (118° in 1.0 s), and four moves in a row while Greed was also moving.
The old `Pitch` shot was also blocked by the player's own avatar (a big hat filled half the frame).

Changes:

- `ClassAwakeningConfig.CLASSES.Regular.Camera`: `Start = "Pitch"`; the `Pitch` and `Approach` moves are gone; Rise
  1.2 → 1.6 s, Deal 1.0 → 1.4 s, Transfer 1.2 → 1.5 s.
- `Workspace.RoleBoard.Awakening.Greed.Cameras.Pitch` moved to a clean opening shot (eye -62.6, 5.4, 79.0, looking
  at -70.6, 3.4, 72.4, FOV 38). The old marker is in the backup.
- `LobbyClient.ClassAwakening`: `TheDeal` and `GreedPreviews.Rise` only frame `Pitch`/`Approach` when the config has
  them; `GreedPreviews.Walk` cuts to `Approach` or else `Rise`.
- Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedCamera` (ClassAwakening, ClassAwakeningConfig,
  PitchMarker).

Tests (Studio Play, R15 avatar):

- The new opening shot was checked on a still setup (own avatar on `PlayerMark`, the real seated Greed): Greed
  centred with room for the coin, no one in front of him, the player just outside the frame.
- Full scene from `PULL x1  NEW GREED`: shots Pitch → Rise → Deal → Transfer → Final, one cut under black, fastest
  turn 60°/s (Sine peak during Transfer), fastest travel 5.6 studs/s, 139° in all, FOV change 21 in all (was 41).
  Greed's head is on screen on every shot except during Transfer (see below).
- Rise and Walk preview clips play (Rise shows Pitch then Rise, Walk holds on Rise). No client errors.

The owner watched it and confirmed it feels good now (2026-12-14). Known, unchanged: during `Transfer` the camera faces the player, so
Greed's head is at or past the frame edge while he spills into gold. The Studio preview panel leaves the camera in
Scriptable after a single clip; Pride's clips do the same, so that predates this change (Studio only).

## Gacha integration (Phase 4)

No gacha or cinematic code changed. Greed goes through the batch system built for Wrath (`FindAll`, `Play` with
`Hold`, `Release`, `GachaScreen.awaken`). Greed, Pride and Wrath are all Legendary, so they play in batch order; Lust
(Epic) plays after them.

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedGacha` (`AwakeningPreviewConfig`).

### Preview panel

New constant `GREED_DUPLICATE` and four rows after `PULL x1  NEW GREED`:

| Row | Panel button | `FindAll` order |
| --- | --- | --- |
| `PULL x1  NEW GREED` (Phase 3) | `Pull15` | Regular |
| `PULL x10  NEW GREED AT #6` | `Pull16` | Regular |
| `PULL x1  DUPLICATE GREED` | `Pull17` | none |
| `PULL x10  NEW GREED #2 + PRIDE #7` | `Pull18` | Regular, Inspector |
| `PULL x10  NEW LUST #1 + WRATH #4 + GREED #8` | `Pull19` | Wrath, Regular, Medium |
| `PULL x1  NEW GLUTTONY (NO SCENE)` | `Pull20` | none |

### Tests (Phase 4, Studio Play, R15 avatar, panel clicks)

| Test | Result |
| --- | --- |
| x10 new Greed at #6 | one Greed scene (16.4 s); the summary shows GREED / NEW / LEGENDARY · CLASS · NEW at #6 among the other nine; `Class` empty |
| x1 duplicate Greed | no scene; "GREED  +300 XP  LEGENDARY · CLASS · DUPLICATE" |
| Greed #2 + Pride #7 | Greed, then Pride. The holder swapped in the same frame under a fully black fade (0.00). The coin was gone before Pride started. Titles GREED D9A93A then PRIDE 3FC8E8. Summary in batch order (GREED #2, PRIDE #7) |
| Lust #1 + Wrath #4 + Greed #8 | Wrath → Greed → Lust, both swaps fully black (0.00). Titles WRATH D8392E, GREED D9A93A, LUST 966EA0. Summary in batch order. About 43 s from the first scene to the summary. After: 0 hidden showcase parts, one crown, 0 coins, 0 stray effects, ambience 0.100 |
| Respawn during Greed's walk in the Greed + Pride batch | Pride never started. Holder gone, camera Custom, fade hidden, gacha closed, HUD on, ambience 0.100. 0 hidden parts, 0 coins, 0 effects, no heartbeat playing |
| x1 new Gluttony | no scene; "GLUTTONY  NEW  EPIC · CLASS · NEW" |
| Console | no errors from the cinematic code (client 0 errors or warnings; server only the usual Studio DataStore errors). Server never had a `ClassAwakening` folder |

**Not tested:** a real server pull with Greed; visuals and sound by ear.

**Note:** Greed + Wrath + Lust in one x10 runs about 43 s before the summary, and Greed + Pride + Wrath + Lust would
be about 60 s. Both are very rare (several first-time Sins in one x10).

## Regression (Phase 5, Studio Play, R15 avatar, Lobby v420)

No changes to the place in this phase.

| Test | Result |
| --- | --- |
| Lust fake x1 | LustClone scene 13.7 s, title LUST 966EA0 (as before) |
| Wrath fake x1 | WrathClone scene 12.7 s, title WRATH D8392E (as before) |
| Pride fake x1 | PrideClone scene 17.3 s, title PRIDE 3FC8E8 (as before) |
| Real server x10 (admin gave 120,000 coins) | **Batch 1 rolled a new Greed at #2** (with new Sloth and Gluttony). The real scene played GreedClone for 16.4 s, then the summary with GREED / NEW at #2. Server: `ClassOwned_Regular` true, `Class` still empty. The showcase Greed at his normal pivot, 0 transparent parts, NameTag on |
| Real server x10, batch 2 | only a duplicate Sloth; no scene |
| Real server x1 after reopening | no Sin; no scene |
| Respawn 1.2 s in (fade-in, before the flip) | clean |
| Respawn 2.4 s in, **coin in the air** | clean; 0 coins left |
| Respawn mid-handshake (requested with the caption on) | clean; server had no `ClassAwakening` folder during the scene |
| Respawn 13.6 s in, **title fully on** | clean; title hidden |
| Respawn during the walk and the fade (Phase 3), and mid-chain (Phase 4) | clean |
| LEAVE right after a Greed scene | gacha closed, camera Custom, own character visible, walk speed 16, LobbyHud on, ambience 0.100, nothing hidden on the bench, Greed's NameTag on |
| Phone text | compared in the same overlay with Pride's lines, which fit on a simulated iPhone 7 in Pride's Phase 5: Greed's longest caption "Don't spend it all in one place." is 203 px against Pride's 210; "EVERYTHING HAS A PRICE." 160 px against "NOTHING ESCAPES YOUR EYE." 184; "THE REGULAR" is shorter than "THE INSPECTOR". So Greed fits too. Not re-run in the Device Simulator |
| Console | client 0 errors or warnings; server only the usual Studio DataStore errors |

"Clean" means: holder gone, camera Custom, fade and overlay hidden, gacha closed, HUD on, ambience 0.100, nothing
hidden on the bench, 0 coins, 0 effects, no heartbeat or pad playing, walk speed 16.

**Not tested:** a live server with other players watching (visual only on the puller's client, so they should see
nothing), an R6 player avatar, and a real phone.

## Next

- **Owner:** publish the 12 Greed clips (and the 13 Pride, 12 Wrath, 12 Lust clips) and send the IDs for
  `ClassAwakeningConfig.CLASSES.Regular.Animations`.
- **Next Sin:** Gluttony, then Envy, then Sloth. Keep cameras calm (see "Camera calm-down").
