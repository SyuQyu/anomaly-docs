# Envy awakening: brief (approved 2026-12-14), Phase 0 audit, Phase 1

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — ENVY: THE ECHO
LOBBY CINEMATIC, SIXTH CLASS

Status: written 2026-12-14 by Aizu + Claude. The owner approved it unchanged. Phase 0 audit is in §13, Phase 1
(stage, cameras, config) in §14. The audit
changed three things, already written into §1, §2, §4 and §7: he looks off to the north, not at Pride; he keeps his
arms folded and sidesteps north before the walk, because his hanging arms would go through Sloth; and the marks move
0.9 studs north.

This is the sixth class awakening. It reuses everything built for Lust, Wrath, Pride, Greed and Gluttony
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md),
[GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md)):

- the trigger, `FindAll` and chaining;
- the per-class stage and config;
- the View/camera handoff and the player proxy;
- walk routes scaled to the player (`ReferenceScale`);
- cleanup, the title card, phone scale, the preview panel and the `CanPlay` gate;
- Gluttony's possession code (`puff`, `fadeAway` / `unfade`, the timed `FadeOut` groups, the essence streak into the
  chest, `reset` for preview loops).

Envy needs data, a stage, 12 clips and one new sequence. **No new prop.** Envy is already standing, so there is no
get-up problem like Gluttony's floor rise or the bench rises.

Order of the remaining Sins: **Envy** (Rare), then Sloth (Rare). The owner can change the order.

## 1. The concept

Envy stands at the end of the row with his arms folded, glaring off to the side and tapping his foot. When the
player binds him, **the tapping stops**. His cracked white mask turns slowly to the player. He steps out from beside
Sloth and walks over with his arms still folded, never taking his eyes off them, and uncrosses them only when he
stops in front of them.

He stops facing the player and **copies them**. The player shifts their weight; half a beat later he does the same,
like a mirror. The player raises a hand and looks at it; he does too, half a beat late. On the third gesture there is
no delay at all: he moves **at the same moment** as the player. He has learned them. He tilts his head and says the
line, then **possesses the player** like every other Sin. He dissolves in dark green puffs, arms and legs first, then
his body and his head. **The cracked mask goes last:** it hangs in the air for a beat, then turns to green dust and
streams into the player's chest after the rest of him. The player flexes the hand they raised, looks at it, and
settles into Envy's own stance: arms crossed, weight on one leg, head a little tilted.

It should feel **quiet, uncanny and a little sly**: being studied, then copied, then taken.

- Lust came from behind, playful. Wrath came straight at you. Pride circled and judged you. Greed made you an offer.
  Gluttony kitted you out. Envy **becomes you**.
- The echo is the defining moment. It is his perk made physical. Echo copies a teammate's repair and makes your
  next one quicker; in the scene, he copies the player a beat late and then in sync.
- The ending is the payoff of the echo. The player is left standing in **his** pose, so the copying now goes the
  other way.
- It must NOT be a jump scare or gore: no face peeling, no mask pressed onto the player's face, no twitching or
  glitching body, no screen distortion.
- It must NOT be a generic power-up: no mirror glass, no clone of the player, no beam, no halo, no screen flash.

His lore line is "Watches the others work and steals the trick. A teammate's finished repair makes their next one
quicker."

## 2. Existing facts (checked in Studio 2026-12-14, Lobby, Edit, read only)

| What | Value |
| --- | --- |
| Internal ID | `Envy` (shown as ENVY, "The copycat."), **Rare**, gacha weight 3 (the same odds as Sloth, 9 %) |
| Perk | `Echo`: when another player finishes a repair, the next repair hold is 3 % shorter (+0.2 %/level), for 45 s. Skill 2 `EchoLink` (LV 3): passes a smaller echo (1.5–2.2 %) to the nearest teammate within 30 studs, 45 s team cooldown |
| Showcase model | `Workspace.RoleBoard.Showcase.Envy`, R6, attribute `Sin = Envy` |
| Where | pivot (-71.07, 0.04, 86.12), facing +X. **The last Sin in the row**, standing |
| Showcase pose | `ShowcasePose`, 18 keyframes, 7 s loop, Action. Standing, both forearms held forward at chest height (the R6 version of folded arms), torso turned 16–26° and head 8–50° **to the north**, away from Pride (the older handoff says "at Pride"; measured in Play, it isn't). The right foot taps. Details in §13 |
| Showcase animation | `134485816146010`. Do not overwrite it |
| Look | white **cracked mask** on `FaceFrontAttachment`, messy black hair (`HairAttachment`), a black **left shoulder pad**, green mechanic jumpsuit shirt, dark green cargo pants, the "Stare" face |
| Colour | `#2E8A4C` dark green (`GachaCounterConfig`, name tag) |
| Title tag | Rare, so `RARE CLASS ACQUIRED`. `Copy.Tag` is a plain string in `ClassAwakeningConfig`, so no code change |
| Name tag | `Head.NameTag` |
| Floor | snow (`Workspace.Model.snow.Drop`) at y 0.47 from x -71 to -62 and z 83 to 89. His feet are at about 0.04, sunk into the snow layer. Phase 0 checks how the clone reads when it walks |
| Neighbours | Sloth (`NightOwl`) asleep on the floor 2.8 studs south (z 83.3). Wrath's bench seat at z 80.2. **Nothing north of him**: open floor, good for cameras |
| Other stages | Lust `RoleBoard.Awakening.Stage`, Wrath `.Wrath`, Pride `.Pride`, Greed `.Greed`, Gluttony `.Gluttony`. Leave all five as they are |

## 3. Trigger (strict)

- `result.Kind == "Role"`, `result.Id == "Envy"`, `result.New == true`.
- Same rules as before: after all tokens land, not for duplicates, visual only. No grant, no auto-equip, no new data.
- Add `Envy` to `ClassAwakeningConfig.CLASSES` with all animation IDs at 0, so live keeps skipping it through
  `CanPlay` until the owner publishes.
- **Batches:** already handled by `FindAll`. Envy is Rare, so in a batch he plays **after** any Legendary (Wrath,
  Pride, Greed) and Epic (Lust, Gluttony). No new decision needed.
- The preview panel's "no scene" check row moves from Envy to Sloth (Rare).

## 4. Scenes (target 12–13 s; Gluttony ran 16.8 s, so Envy keeps it tighter)

### A — Transition

Same as before: the token settles, the UI hides, a fade, the background ducks.

- Sound: a thin, cool pad, slightly uneasy (no voices). Fallback: Pride's pad at a lower pitch.

### B — The tapping stops

1. The local clone starts from his showcase pose: arms folded, looking off to the north, foot tapping.
2. The foot stops mid-tap. A beat of stillness.
3. His head turns slowly to the player (40–50°, about 1 s, no snap), then his body follows. The arms stay folded.

### C — The approach

1. One sidestep north, about 0.9 studs, to get clear of Sloth (§13).
2. A short, straight, unhurried walk to the player with his **arms still folded**, shoulders a little forward, head
   level and **locked on the player** the whole way.
3. No circling (that was Pride). Scaled to the player (`ReferenceScale`) like the other walks.
4. He stops at about 3 studs, facing the player, a little closer than is comfortable, and uncrosses his arms.

### D — The echo (the defining moment)

Three gestures. The player leads, he copies as a mirror (the player's right hand is his left):

1. **Weight shift.** The player shifts their weight to one leg. He copies **0.5 s later**.
2. **The hand.** The player raises a hand and turns it over, looking at it. He copies **0.25 s later**.
3. **The head tilt.** The player tilts their head, puzzled. He tilts his **at exactly the same time**.

The camera holds both of them side-on so the echo reads as a mirror. No contact, so this is not a paired reach like
Lust's hug or Gluttony's pouch: the clips only need matching timing and mirrored sides, checked on the owner's avatar,
default R15 and the R6 dummy.

- Fallback if three gestures run long: drop the weight shift and keep the hand and the tilt.

### E — The line

One short caption, no voice, in the same caption style:

- Primary: "Nice trick. Mine now."
- Alternatives: "Do that again." / "I've seen enough."

It should read as quiet and pleased with itself. Not cold like Pride, not angry like Wrath, not warm like Gluttony.

### F — Transfer: he possesses the player

1. He keeps the head tilt and lets his raised hand fall.
2. He **dissolves** in small dark green puffs, the same way the others fade: arms and legs first, then his body,
   then his hair and shoulder pad.
3. **The mask stays** in the air where his face was for about 0.4 s, then crumbles to green dust.
4. His **green essence streams from where he stood into the player's chest**, the mask's dust last.
5. One short pulse in the chest, exactly as the essence arrives. The player flexes the raised hand, looks at it,
   then folds their arms and shifts their weight to one leg, head a little tilted: **Envy's pose**.

Visual direction:

- Green `#2E8A4C` as the base, with a little pale grey-white (the mask's colour) for the dust.
- Low particle counts, short and controlled, in the PS1 low-poly look. The stream stays between him and the player.
- No mirror glass, no copy of the player, no beam, no halo, no screen flash, no glowing outline.

### G — Title

1. Hold the player's arms-crossed stance for about 0.5 s.
2. Show the existing title card in `#2E8A4C`:
   - `RARE CLASS ACQUIRED`
   - `ENVY`
   - `THE COPYCAT`
   - `NICE TRICK. MINE NOW.` (alternative: `DO THAT AGAIN.`)
3. Then cleanup and the normal summary, exactly like the others: `ENVY / RARE · CLASS · NEW`.

## 5. Camera (calm, from the start)

The same limits as Gluttony (memory: awakening cameras stay calm):

- 4 to 5 moves in all, each 1.4 s or longer, no faster than about 60°/s.
- No zoom in and straight back out. No swing to the other side of the action and back.
- The camera holds still while he turns and while he walks.
- Every shot is checked with the owner's own avatar standing on `PlayerMark` (big hats block shots) and with the
  neighbours in place (Sloth on the floor to the south).

Proposed shots, all from the **north-east** (open snowy road; from due north the whole Sin row lines up behind him,
see §13):

- `Open`: his mask and crossed arms, Pride's direction off-frame, for the tapping stop and the head turn.
- `Approach`: wide enough for the walk, on the same side as the echo shot.
- `Echo`: both of them side-on at the same height, so the mirror reads.
- `Transfer`: the player, with room for the hanging mask and the stream.
- `Final`.

## 6. Animation set

Built with the PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` (new `EnvyClipSpec`,
`EnvyReactionSpec`, `BuildEnvyClips`; reuse `ReactionRig`) into `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips`.

| Clip | Rig | Notes |
| --- | --- | --- |
| `EnvyAwakeningTurn` | R6 | showcase pose → the foot stops → slow head turn → body turns, arms stay folded → sidestep north. Markers `Stop`, `Look`, `Turn`, `Step` |
| `EnvyStalkWalk` | R6 | slow in-place loop, **arms folded**, shoulders forward, head steady |
| `EnvyEcho` | R6 | arms uncross, then three mirrored copies with the delays in §4 D, then the line beat. Markers `Uncross`, `Copy1`, `Copy2`, `Copy3`, `Line` |
| `EnvyFade` | R6 | lowers the raised hand, holds the tilt while he dissolves. Marker `Pulse` |
| `PlayerEnvyWait` R15 / R6 | both | uneasy, glancing at him as he comes closer |
| `PlayerEchoLead` R15 / R6 | both | the three gestures that he copies (weight shift, look at the hand, head tilt). Markers `Lead1`, `Lead2`, `Lead3` |
| `PlayerEnvyReaction` R15 / R6 | both | pulse, flexes the hand and looks at it, folds the arms, weight on one leg. Markers `Pulse`, `Settle` |
| `PlayerEnvyIdle` R15 / R6 | both | loop under the title: arms crossed, slow breath, a small head tilt |

12 clips, like the others. The sequence starts `PlayerEchoLead` and `EnvyEcho` on the same frame, so the delays are
in the clips, not in code.

## 7. Stage and props

- Add `Workspace.RoleBoard.Awakening.Envy` with `Stage` (EnvyStart, EchoMark, PlayerMark) and `Cameras` (the shots in
  §5). No `StandMark`: he is already standing.
- Markers anchored, invisible, collision, touch and query off. Stage parts in 2E8A4C.
- `PlayerMark` on open snow at about (-64.0, 87.0), facing -X; `EchoMark` about 3 studs in front of the player at
  (-67.0, 87.0); a `SideMark` at (-70.6, 87.0) for the sidestep. Measured in §13.
- **No props.** The hanging mask is his own `Accessory (Cracked MaskAccessory)`: the sequence unwelds it from the
  local clone and anchors it where it is before it fades. The real Envy is untouched.

## 8. Local only (same as before)

- Clone `Showcase.Envy` locally and hide the original on this client only.
- The dissolving clone and the hanging mask exist only in the local holder. The real Envy is untouched for everyone
  else.
- The player proxy clones the player's own avatar; the real character stays at the counter.
- Clean up on respawn, LEAVE, failure and anything else that ends the scene. The preview loop's `reset` puts the mask
  back on the clone.

## 9. Sound (through the asset gate)

| Cue | Idea |
| --- | --- |
| Pad | thin, cool, slightly uneasy pad, no voices |
| Stop | one last shoe tap on the snow, then nothing |
| Turn | a soft cloth rustle (Pride's `Rustle` as fallback) |
| Step | light, careful steps (Greed's `Step` at a higher pitch as fallback) |
| Copy | a soft cloth swish played twice by our own code, the second one quieter and later (an echo). On the third gesture both play together |
| Mask | a dry crumble as the mask turns to dust |
| Heartbeat | reuse Lust's Beat |
| Pulse | reuse Lust's Pulse |
| Title | the existing reveal boom |

Only Roblox, APM or ProSoundEffects library sounds that load, gated and recorded in `ASSET_SECURITY_REPORT.md`.
Never invent IDs. No voice, no whispering, no laughing, no choir.

## 10. Preview panel

Add an **ENVY** section to `AwakeningPreviewConfig`:

- Fake pulls: new x1, x10, duplicate, an Envy + Gluttony x10 (Epic first) and an Envy + Wrath x10 (Legendary first).
- The "no scene" check row moves from Envy to Sloth (Rare): "PULL x1 NEW SLOTH (NO SCENE)".
- Every Envy clip and player clip, R15 and R6.

## 11. Phases

0. **Audit:** his model and pose (crossed arms, how far he is turned towards Pride), the mask accessory and how it
   unwelds, his feet in the snow, the floor and neighbours around the route, `Model:ScaleTo` on his clone, existing
   sounds.
1. **Stage:** markers, calm cameras (checked with the owner's avatar on the mark), config entry.
2. **Animations:** the 12 clips, with the echo checked on the owner's avatar, default R15 and the R6 dummy (mirrored
   sides, the delays, both readable in the `Echo` shot).
3. **Sequence:** the new sequence, the possession with the hanging mask, effects and sounds, with the camera
   measured (moves, degrees, peak speed) and the length measured against 12–13 s.
4. **Gacha and preview panel.**
5. **Regression:** Lust, Wrath, Pride, Greed and Gluttony unchanged; Envy new / duplicate / x10; chained with the
   others; respawn, LEAVE, server isolation, phone (ENVY is short, so the title fits easily).
6. **Docs:** `ENVY_AWAKENING_HANDOFF.md`, PROGRESS, README, final report in Indonesian.

Same rules: never publish, no code comments, instances made in Edit, tunables in config, back up before edits, and
don't claim untested things.

## 12. Alternatives (if the owner prefers another direction)

- **The mask:** instead of the echo, he takes off his cracked mask and holds it up between them so the player sees
  their own face through the eye holes; the crack runs through it, and he possesses the player. Stronger horror, but
  the mask moment is close to a face swap and ties less to his perk.
- **The tool:** he snatches an imaginary tool out of the player's hand, mimes the player's repair move better and
  faster, and possesses them. Ties to "steals the trick", but it needs a prop and reads as a mime act.
- **Short version:** he never walks. The player stands in front of him at the end of the row, the echo happens from
  his spot, and he possesses them. About 10 s, cheapest, but less of a scene than the others.

## 13. Phase 0 audit (2026-12-14, Lobby, Edit and Play, read only)

Nothing in the place was changed. The measuring steps made one temporary copy of Envy on the Play client and removed
it in the same session. `ServerStorage.AssetReview` doesn't exist, so nothing was under review when Play ran.

**Studio captures work again.** All 3D captures came out black during the Gluttony work; today's Play captures show
the scene normally, so later phases can check shots by eye again.

### Envy showcase model

- `Workspace.RoleBoard.Showcase.Envy`, R6 with standard Motor6D joints, HipHeight 0, `Animator` present, name display
  off. Only `HumanoidRootPart` is anchored, at (-71.07, 3.04, 86.12), facing +X. Only the Torso has CanCollide on. No
  scripts anywhere in the model.
- His feet are at y 0.04. The colliding floor is at y 0.007 and the snow layer (y 0.47) is visual only, so his feet
  sit in the snow like everyone else's. Standing already, so no lift or drop when the scene starts.
- Three accessories, each a 1-stud Part with a SpecialMesh, joined by a plain `Weld`, none with scripts:

| Accessory | On | Attachment | Notes |
| --- | --- | --- | --- |
| `Accessory (Cracked MaskAccessory)` | Head | `FaceFrontAttachment` | mesh 131586671650359, 0.47 in front of the head centre, 0.1 up |
| `AnimeShortHairAccessory9` | Head | `HairAttachment` | handle 2 × 2 × 2 |
| `Black Left Shoulder Pad` | Left Arm | `LeftShoulderAttachment` | |

- Face decal 8560915 (Stare). `Head.NameTag` BillboardGui: Title "ENVY" 2E8A4C, Tagline "The copycat." A3A19C, 1.7
  above the head.
- Both arms have `RightGripAttachment` / `LeftGripAttachment`; the torso has the waist and body attachments.

### Showcase pose

`ShowcasePose`: 18 keyframes, 7 s loop, priority Action. Sampled in Play from the real track (`134485816146010`):

- **He doesn't look at Pride.** The torso is turned 16–26° and the head 8–50° to the north (to his right), towards
  the open road. Pride is due south of him. The older preview-models handoff says the turn was flipped to face Pride;
  in the live animation it points the other way. Not changed: the showcase animation stays as it is. For the scene
  this helps. The player stands east of him, so the head turn is only 40–50°, an easy, calm move.
- **The arms aren't really crossed.** Both forearms are held forward at chest height, the hands 1.4 in front of the
  torso and apart (left hand 0.3 low and 0.6 in from the left shoulder, right hand 0.4 high and a little out). From
  the front it reads as folded arms. A straight R6 arm can't cross further.
- The right foot taps (it lifts from 0.05 to 0.16 and back). Between 3.6 and 4.7 s the head comes up to 12° and swings
  towards the front, then back.
- The first frame of `EnvyAwakeningTurn` must match this pose exactly.

### Sloth, and why the walk changed

Sloth sits on the floor just south of him (box over his loop: x -71.4 to -68.5, z 81.2 to 85.4, up to y 4.1). His
right arm reaches up to z 85.35 at shoulder height. Tested with a box test (separating axes, real Sloth parts sampled
over his loop, Envy's arms with ±30° walk swing):

| Envy's arms | At his spot (z 86.12) | Along z 86.12 | Along z 87.0 |
| --- | --- | --- | --- |
| Hanging at his sides | 0.47–0.56 into Sloth | into Sloth until x -67.6 | into Sloth until x -68.6 |
| Folded in front | 0.2 into Sloth (the showcase already has them this close) | into Sloth until x -68.6 | **clear all the way, 0.35–0.5 gap** |

So: **he keeps his arms folded through the turn, sidesteps 0.9 north to z 87.0, and walks east with his arms still
folded**, uncrossing them only at `EchoMark`. That suits him anyway: closed, watchful. The marks move to z 87.0 so the
walk is straight.

### Proposed marks (confirmed in Phase 1)

| Mark | Position (floor) | Notes |
| --- | --- | --- |
| `EnvyStart` | his showcase pivot (-71.07, 86.12) | standing |
| `SideMark` | about (-70.6, 87.0) | one sidestep, arms folded |
| `EchoMark` | about (-67.0, 87.0), facing +X | 3 studs in front of the player, `ReferenceScale` |
| `PlayerMark` | about (-64.0, 87.0), facing -X | open snow, 4.5 studs clear of Sloth |

- The walk from `SideMark` to `EchoMark` is about 3.6 studs.
- Your avatar in Play: R15, height scale 0.99, head 5.2 above the feet. Envy's head is at 4.5, so the player looks
  slightly down at him, which suits the scene.
- **Length estimate:** fade in 1 + tapping stop and turn 1.5 + sidestep and walk 2.5 + echo 3.2 + line 1 + possession
  2.2 + title 2.5 ≈ **13.9 s**, against the 12–13 s target. Phase 3 trims the walk and the gaps between gestures.

### The mask and the dissolve

Tested on a copy of him in Play:

- The mask unwelds cleanly: destroy its `Weld`, anchor the handle, and it stays exactly where it was (0 studs moved
  after 0.5 s) with the head already hidden. Its Transparency fades normally. So "the mask goes last" is: unweld and
  anchor the mask, run Gluttony's `fadeAway` / `puff` on the rest, then fade the mask and puff it into the streak.
  `reset` puts the weld back for preview loops.
- `Model:ScaleTo` on the copy works, **0.19 ms per call**, in case Phase 1 needs `ReferenceScale` on him.
- A fresh copy has no playing tracks, so the sequence loads its own (as for the others).

### Floor and cameras

- Raycast grid x -72..-60, z 84..90 (colliding parts only, 91 rays): flat at y 0.007 everywhere. Nothing stands on
  the route.
- **North of him is an open snowy road.** A camera due north sees the whole Sin row end-on behind him, so Phase 1
  angles the shots from the north-east, where the row falls out of frame or far behind. The `Echo` shot needs both of
  them side-on, so it sits north-east and level with their chests.
- The Studio-only preview panel covers the left of every Play capture; the real scene hides it.

### What the shared code already covers

- **Reusable as it is:** `prepare`, `route` with `ReferenceScale`, `walk`, `say` / `unsay`, `heartbeat` / `calm`,
  `chestPulse`, `glint`, `setEmitters`, the title, cleanup, `holdEnd`, `FindAll`, `Hold`, `Release`, `PreviewSets`,
  `CanPlay`.
- **From Gluttony:** `fadeAway` / `unfade` (saved Transparency), `puff` (with `Entry.Burst`), `streak` (the essence
  into the chest), the timed `FadeOut` groups, the sorted events timeline and `reset` for preview loops.
- **New for Envy:** the sidestep (a two-point route: `SideMark`, then `EchoMark`); hanging the mask (unweld, anchor,
  fade last, put back in `reset`); the `Sequences` entry and `EnvyPreviews`; the config entry `CLASSES.Envy` with
  `Stage` "Envy" and `Tag` "RARE CLASS ACQUIRED". The echo delays live in the clips, so no timing code.
- **Preview panel:** the "no scene" row (`OtherSin`, now "PULL x1 NEW ENVY (NO SCENE)") moves to Sloth.
- **The gacha:** nothing class-specific, no change.

### Sounds

- **Reusable, already gated:**
  - Pad: `Pad` (Deep Ticking Bassy Hum 2, 9125674114) at a slightly higher speed for a thinner, cooler bed, or Lust's
    `Drone` (AIR DRONE 02);
  - Stop: one `Step` (snow stomp), soft;
  - Turn and the copy swish: `Rustle` (Cloth Rustle 5), the copy played twice, the second quieter;
  - the dissolve: Gluttony's `Pack` (Cloth Whooshes Soft);
  - `Wisp`, `Beat`, `Pulse`, `Glint`, `Title`.
- **To find and gate in Phase 3:** a dry crumble for the mask (plaster or chalk). Fallback if nothing passes the
  gate: `Shimmer` low and short. A dedicated cool pad is optional.

### Risks for later phases

- **Sloth at the start:** the turn clip must keep the folded arms inside the tested envelope until the sidestep ends.
  Phase 2 checks every frame of `EnvyAwakeningTurn` against Sloth.
- **The echo on a phone:** the gestures must be big enough to read at the `Echo` shot: whole-arm raises and a clear
  head tilt, not finger moves.
- **Mirroring across rigs:** the player clip is R15 or R6 and his is R6, so the copy has to look like the same move on
  different bodies. Phase 2 checks both pairs side by side.
- **Length:** about 13.9 s before trimming.

## 14. Phase 1: stage, cameras, config (2026-12-14, Lobby v437, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeEnvyAwakening` (`ClassAwakeningConfig`).

### Stage

`Workspace.RoleBoard.Awakening.Envy`, built from Gluttony's markers: anchored, invisible, and collision, touch and
query off. Marks sit at y 0.14, so `floorOf` gives y 0.04 on the 0.007 floor.

| Mark | Position | Facing | Notes |
| --- | --- | --- | --- |
| `Stage.EnvyStart` | (-71.07, 86.12) | +X | his showcase pivot, reference only |
| `Stage.SideMark` | (-70.60, 87.00) | +X | the sidestep; the first point of `Path`, not scaled, so it stays clear of Sloth |
| `Stage.EchoMark` | (-67.00, 87.00) | +X | 3.0 in front of the player, `ReferenceScale` 1.159 (your avatar). Scaled down it lands 2.7 in front of a default R15 (1.042) and 2.46 in front of R6 (0.95) |
| `Stage.PlayerMark` | (-64.00, 87.00) | -X | open snow |

`route` already walks Sin pivot → `Path` → `Meet`, so the sidestep needs no new code. Envy grows from scale 1 towards
the player's scale over the whole walk, so at `SideMark` he is about 1.03. Phase 2 re-runs the Sloth test at that
size.

### Cameras (calm from the start)

All five are on the north side of the line between him and the player, and the view turns one way only (yaw 136° →
126° → 87° → 78° → 36°: from looking south-west round to looking east-north-east). The camera never crosses the action
or swings back.

| Shot | Position | Looks at | FOV | Frames |
| --- | --- | --- | --- | --- |
| `Open` (start, cut) | (-66.6, 4.5, 90.4) | (-70.8, 4.25, 86.4) | 40 | his mask and folded arms, close (4.5 studs of height in view). Sloth asleep in the lower right; the Christmas tree behind |
| `Approach` | (-61.0, 5.2, 96.2) | (-67.4, 3.7, 86.8) | 48 | wide (9.9): his start, the sidestep, the walk and the player on the right, all full height |
| `Echo` | (-66.0, 4.0, 96.4) | (-65.5, 3.8, 87.0) | 44 | both side-on at chest height, heads to knees (7.6), his raised hand in frame |
| `Transfer` | (-67.0, 4.3, 94.8) | (-65.3, 4.3, 87.0) | 42 | the player and the hanging mask (6.2) |
| `Final` | (-69.4, 3.3, 90.8) | (-64.2, 4.4, 87.0) | 46 | the player from the front-left, slightly low, the whole head in frame (5.6) |

Moves (config `CLASSES.Envy.Camera`), measured from the markers, all Sine InOut:

| Move | Time | Turn | Peak turn speed | Travel | Peak travel speed |
| --- | --- | --- | --- | --- | --- |
| Open → Approach | 2.2 s | 13° | 9°/s | 8.1 | 5.8 studs/s |
| Approach → Echo | 1.6 s | 38° | 37°/s | 5.1 | 5.1 studs/s |
| Echo → Transfer | 1.5 s | 9° | 10°/s | 1.9 | 2.0 studs/s |
| Transfer → Final | 1.6 s | 42° | 42°/s | 4.8 | 4.7 studs/s |

4 moves, 103° in all (Gluttony 100°), peak 42°/s, every move 1.5 s or longer. After the wide `Approach` the framing
tightens every time (9.9 → 7.6 → 6.2 → 5.6 studs of height), so there's no zoom in and back out.

**How the shots were checked:** in Play, your avatar (R15, 7.1 tall with hair) was anchored on `PlayerMark` facing -X,
and a temporary copy of Envy at your scale (1.159) stood on `EchoMark`. Each shot's key points were projected through
its real FOV on a 16:9 screen and on a phone (844 × 390): heads, feet, his raised hand, the hanging mask, his start
and the sidestep. Everything needed is inside 92 % of the frame on both. Then a raycast from each camera to each
point: nothing blocks any of them except the snow layer over the feet (as in every scene). The copy was deleted and
your avatar released. **Not looked at by eye yet:** Studio's 3D captures went black again after the Phase 0 ones, so
Phase 3 checks the shots on screen with the scene running.

### Config

`ClassAwakeningConfig.CLASSES.Envy`:

- `Sequence = "TheEcho"` (not written yet, so `CanPlay("Envy")` stays false even in Studio, and live keeps skipping
  him), `Assets = "Envy"`, `Showcase = "Envy"`, `Stage = "Envy"`, colour 2E8A4C.
- `Marks`: Player `PlayerMark`, Meet `EchoMark`, Side `SideMark`. `Path = { "SideMark" }`.
- `Copy`: RARE CLASS ACQUIRED / ENVY / THE COPYCAT / NICE TRICK. MINE NOW. `Lines`: the three captions from §4 E.
- `Animations`: all 12 at 0. `Clips`: Turn, Walk, Echo, Fade on him; Wait, Lead, EnvyReaction, Folded on the player
  proxy (R15 and R6).
- `WalkSpeed` 2.2, `WalkTurn` 8, `Mask` "Accessory (Cracked MaskAccessory)", `MaskHold` 0.4 s, `MaskFade` 0.5 s,
  `Burst` "EnvyPuff", and `FadeOut` copied from Gluttony (limbs, torso, head; Phase 3 keeps the mask out of the last
  group).
- `Timing` and `Sounds` follow Gluttony's shape as starting values (steps pitched up, 1.02–1.15, for lighter feet);
  Phase 3 sets them from the clips.
- New empty asset folders `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips / Effects / Audio`.

### Checks

- The config loads. Every mark, path point and camera it names exists. All 12 clips map to an animation slot. The
  showcase model and the mask accessory it names exist.
- Play: `CanPlay` is true for Lust, Wrath, Pride, Greed and Gluttony in Studio, and false for Envy and Sloth. Envy's
  showcase still plays its loop (134485816146010). The marks are invisible, with no collision, touch or query. Console:
  only the usual Studio DataStore messages.
- Nothing posed the real Envy or Sloth; only copies.
