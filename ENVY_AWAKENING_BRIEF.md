# Envy awakening: brief (approved 2026-12-14), Phase 0 audit, Phases 1–5

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — ENVY: THE ECHO
LOBBY CINEMATIC, SIXTH CLASS

Status: written 2026-12-14 by Aizu + Claude. The owner approved it unchanged. **Done (Lobby v448, not published):
handoff [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md), Indonesian report
[ENVY_AWAKENING_FINAL_REPORT_ID.md](ENVY_AWAKENING_FINAL_REPORT_ID.md).** Phase 0 audit is in §13, Phase 1
(stage, cameras, config) in §14, Phase 2 (the 12 clips) in §15, Phase 3 (the scene) in §16, Phase 4 (panel) in §17,
Phase 5 (regression and the respawn camera fix) in §18. Phase 2 changed the three gestures so they read
side-on with R6 arms (§4 D), and moved `EchoMark` to 3.5 studs. The audit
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

He stops facing the player and **copies them**. The player leans back and lifts their chin; half a beat later he does
the same, like a mirror. The player raises a hand towards him, palm out; he raises his, a quarter beat late, and the two
hands hang in the air facing each other. On the third gesture there is no delay at all: they lower their hands and
tilt their heads **at the same moment**. He has learned them. He keeps the tilt and says the line, then **possesses the player** like every other Sin. He dissolves in dark green puffs, arms and legs first, then
his body and his head. **The cracked mask goes last:** it hangs in the air for a beat, then turns to green dust and
streams into the player's chest after the rest of him. The player lifts the hand they raised, flexes it, looks at it, and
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
2. The foot stops mid-tap and his folded arms tighten up to chest height. A beat of stillness.
3. His head turns slowly to the player (about 40°, 0.85 s, no snap). His body stays angled until he walks (§15).

### C — The approach

1. One step out to the north-east, about 1 stud, to get clear of Sloth (§13). His body squares up to the player as he
   goes.
2. A short, straight, unhurried walk to the player with his **arms still folded**, shoulders a little forward, head
   level and **locked on the player** the whole way.
3. No circling (that was Pride). Scaled to the player (`ReferenceScale`) like the other walks.
4. He stops 3.5 studs away (at your size), facing the player, and uncrosses his arms.

### D — The echo (the defining moment)

Three gestures. The player leads, he copies as a mirror. Every gesture uses the side nearest the camera (north):
the player's left hand is his right.

1. **Sizing up.** The player leans back a little and lifts their chin. He copies **0.5 s later**.
2. **The hand.** The player raises their left hand towards him, palm out, as if testing a mirror. He raises his right
   **0.25 s later**. The two hands hang facing each other between them.
3. **Hands down, head tilt.** The player lowers the hand and tilts their head, puzzled. He does both **at exactly the
   same time**.

(Changed in Phase 2. The first version had a sideways weight shift, a hand turned over to look at it, and a plain head
tilt. Seen side-on from the `Echo` camera, sideways moves happen in depth and barely read, and an R6 arm can't bend to
bring a hand up to look at. The new gestures are all forward and back or up and down, which read in profile.)

No contact, so this is not a paired reach like Lust's hug or Gluttony's pouch: the clips only need matching timing,
mirrored sides and hands that never meet, checked on the owner's avatar, default R15 and the R6 dummy (§15).

- Fallback if three gestures run long: drop the sizing up and keep the hand and the tilt.

### E — The line

One short caption, no voice, in the same caption style:

- Primary: "Nice trick. Mine now."
- Alternatives: "Do that again." / "I've seen enough."

It should read as quiet and pleased with itself. Not cold like Pride, not angry like Wrath, not warm like Gluttony.

### F — Transfer: he possesses the player

1. He keeps the head tilt, hands at his sides.
2. He **dissolves** in small dark green puffs, the same way the others fade: arms and legs first, then his body,
   then his hair and shoulder pad.
3. **The mask stays** in the air where his face was for about 0.4 s, then crumbles to green dust.
4. His **green essence streams from where he stood into the player's chest**, the mask's dust last.
5. One short pulse in the chest, exactly as the essence arrives. The player lifts the hand they raised, flexes it,
   looks at it, then folds their arms and shifts their weight to one leg, head a little tilted: **Envy's pose**.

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
| `EnvyAwakeningTurn` | R6 | showcase pose → the foot stops, arms tighten → slow head turn; the body stays angled (it squares up during the walk). Markers `Stop`, `Look`, `Ready` |
| `EnvyStalkWalk` | R6 | slow in-place loop, **arms folded**, shoulders forward, head steady |
| `EnvyEcho` | R6 | arms uncross, then the three mirrored copies with the delays in §4 D, then the line beat. Markers `Uncross`, `Copy1`, `Copy2`, `Copy3`, `Line` |
| `EnvyFade` | R6 | holds the tilt, a small chin lift while he dissolves. Marker `Pulse` |
| `PlayerEnvyWait` R15 / R6 | both | uneasy, glancing at him as he comes closer |
| `PlayerEchoLead` R15 / R6 | both | the three gestures that he copies (sizing up, the hand, hands down with a tilt). Markers `Lead1`, `Lead2`, `Lead3` |
| `PlayerEnvyReaction` R15 / R6 | both | pulse, lifts the left hand, flexes it and looks at it, folds the arms, weight on one leg. Markers `Pulse`, `Flex`, `Settle` |
| `PlayerEnvyIdle` R15 / R6 | both | loop under the title: arms crossed, slow breath, a small head tilt |

12 clips, like the others. The sequence starts `PlayerEchoLead` and `EnvyEcho` on the same frame, so the delays are
in the clips, not in code.

## 7. Stage and props

- Add `Workspace.RoleBoard.Awakening.Envy` with `Stage` (EnvyStart, EchoMark, PlayerMark) and `Cameras` (the shots in
  §5). No `StandMark`: he is already standing.
- Markers anchored, invisible, collision, touch and query off. Stage parts in 2E8A4C.
- `PlayerMark` on open snow at (-64.0, 87.0), facing -X; `EchoMark` 3.5 studs in front of the player at (-67.5, 87.0)
  (moved from 3.0 in Phase 2); a `SideMark` at (-70.6, 87.0) for the step out. Measured in §13 and §15.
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
| `Stage.EchoMark` | (-67.00, 87.00) → **(-67.50, 87.00) in Phase 2** | +X | 3.0, now 3.5, in front of the player, `ReferenceScale` 1.159 (your avatar). Scaled down it lands 3.15 in front of a default R15 (1.042) and 2.87 in front of R6 (0.95) |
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
| `Echo` | (-66.0, 4.0, 96.4) | (-65.5, 3.8, 87.0); (-65.75, 3.8, 87.0) since Phase 2, to stay centred after `EchoMark` moved | 44 | both side-on at chest height, heads to knees (7.6), his raised hand in frame |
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

## 15. Phase 2: the 12 clips (2026-12-14, Lobby v440, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeEnvyClips` (`ClassAwakeningConfig` and the Envy stage).

### Authoring

New in `ServerStorage.ClassAwakeningAuthoring` (same PoseBuilder pipeline as the other Sins):

- `EnvyClipSpec`: his 4 clips on his own R6 joints. The turn starts from frame 0 of his `ShowcasePose`.
- `EnvyReactionSpec`: the 4 player clips through `ReactionRig`, built for R15 and R6 (R6 gets its own left-arm angles
  for the raised hand, because an R6 arm can't bend).
- `BuildEnvyClips`: builds all 12 into `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips`.

| Clip | Length | Markers | What happens |
| --- | --- | --- | --- |
| `EnvyAwakeningTurn` | 1.9 s | Stop 0.35, Look 0.75, Ready 1.6 | the foot stops mid-tap and the folded arms tighten to chest height; a beat; the head turns about 40° to the player. The body stays at his showcase angle |
| `EnvyStalkWalk` | 1.0 s loop | — | slow steps, arms folded at the chest, shoulders a little forward, head steady |
| `EnvyEcho` | 4.2 s | Uncross 0.45, Copy1 1.2, Copy2 2.15, Copy3 3.0, Line 3.6 | arms uncross; leans back and lifts his chin; raises his right hand towards you; lowers it and tilts his head; holds for the line |
| `EnvyFade` | 2.4 s | Pulse 2.1 | holds the tilt, a small chin lift while he dissolves |
| `PlayerEnvyWait` R15/R6 | 3.6 s loop | — | uneasy as he comes closer, a small weight shift, eyes on him |
| `PlayerEchoLead` R15/R6 | 4.2 s | Lead1 0.7, Lead2 1.9, Lead3 3.0 | leans back with the chin up; raises the left hand, palm out; lowers it and tilts the head; a small lean away at the end |
| `PlayerEnvyReaction` R15/R6 | 2.6 s | Pulse 0.55, Flex 1.15, Settle 2.35 | the pulse jolt, lifts the left hand and looks at it, flexes it, folds the arms with the weight on one leg and the head tilted |
| `PlayerEnvyIdle` R15/R6 | 3.2 s loop | — | under the title: arms folded, slow breath, a glance |

The sequence starts `PlayerEchoLead` and `EnvyEcho` on the same frame. The delays live in the keys, not in code.

### Checks (Studio Play, clips played through the Animator and frozen every 0.1 s, temporary copies only)

Bodies: **your avatar** (copied in Play, Envy at 1.159), the panel's **R15 rig** (1.042) and **R6 rig** (0.95), each
on `PlayerMark`, with Envy on the scaled `EchoMark`. The overlap test is an oriented-box test of every part and
accessory of his against every part and accessory of yours. Box overlap is an upper bound, because mesh boxes are
bigger than the meshes.

- **The echo is a mirror and lands on time** (measured from the frozen poses):

| Gesture | You | Envy | Delay |
| --- | --- | --- | --- |
| Lean back, chin up | 0.8–1.0 s (chin 19°, lean 7°) | 1.3–1.5 s (chin 18°, lean 6°) | 0.5 s |
| Hand raised | 2.0–2.3 s, your left hand, north side | 2.3–2.5 s, his right hand, north side | 0.25–0.3 s |
| Hands down, head tilt | 3.1–3.3 s, tilt 14° towards the north | 3.1–3.3 s, tilt 14° towards the north | none |

- **Nothing touches.** Closest gap between any part of his and any part of yours, echo and ending:

| Body | Distance between you | Echo | Ending (fade + your reaction) | Heads apart (closest) |
| --- | --- | --- | --- | --- |
| Your avatar | 3.50 | 0.57 (his hand and yours, as they come down) | 0.69 | 3.28 |
| Default R15 | 3.15 | 0.33 (same moment) | 0.48 | 2.95 |
| R6 dummy | 2.87 | 0.24 (the raised hands) | 0.24 | 2.68 |

  With `EchoMark` at 3.0 studs the R6 hands would have met, so the mark moved to 3.5 (§14 table updated).
- **Feet:** Envy's lowest leg corner 0.04 in the echo, 0.07 in the fade, −0.06 in the walk (inside the 0.47 snow
  layer). The player's lowest foot is between −0.01 and 0.04 in all 4 clips on all three bodies.
- **Sloth, at the start:**
  - The live showcase already overlaps Sloth by 0.26 (Envy's left leg against Sloth's right arm, as placed today).
  - The first turn clip squared his body up to the player on the spot, which pushed his folded left forearm 0.49 into
    Sloth's arm.
  - **Changed:** the folded arms are raised to chest height, and the body stays at the showcase angle through the
    turn and squares up during the walk. Now the turn overlaps by 0.18 at most (less than the showcase) and the arms
    are clear.
  - The walk out was simulated with the scene's own walk rules (speed 2.2 × scale, turn rate 8, growing to the
    player's scale), at player scales 0.95, 1.159 and 1.4. The leg-on-arm overlap is 0.12–0.23 on the first 0.1–0.2
    studs and gone after that. Facing the player during the step out is the better choice (0.12–0.13 against
    0.18–0.23), so Phase 3 passes the player as `walk`'s `face` for the first leg.
- **Not looked at by eye:** Studio's 3D captures stayed black in Play, even with the camera pinned by
  `BindToRenderStep`. Everything above is measured.

### How it was built

- `EnvyClipSpec` writes his folded arms as joint angles (right 88° forward / 28° in, left 85° / 28°) instead of
  copying the showcase's raw arm poses, so the turn, walk and echo all share one fold.
- An Edit-mode `require` returned the old spec once (modules are cached in the tool's VM). The clips were rebuilt from
  a fresh copy of the authoring folder, which was deleted afterwards. The 12 clips in `Envy.Clips` are the final
  build.

### Not done yet (Phase 3)

- The sequence (`TheEcho`), the step out with `face`, the hanging mask, puffs, the stream, sounds, captions.
- The real length, and the cameras measured with the scene running.
- Seeing the gestures on screen, ideally on a phone, to judge whether the 7° lean and 14° tilt read big enough.

## 16. Phase 3: the scene (2026-12-14, Lobby v443–v444, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeEnvyScene` (`ClassAwakening`, `ClassAwakeningConfig`).

### What was built

- **`Sequences.TheEcho`** in `ClassAwakening`, with the same opening and title as the others.
  - The tapping stops (`Stop`: one last step and a cloth rustle).
  - At `Look` the camera starts its pull-back to `Approach`.
  - At 1.65 s he walks out, facing the player the whole way (`walk`'s `face`).
  - The echo: `EnvyEcho` and `PlayerEchoLead` start on the same frame.
  - The possession timeline, then the title.
- **New helpers:** `cue` (marker hookup), `chestPoint`, `maskHang`, `maskHome`, `maskAway`, `turnCues`, `echoCues`,
  `envyReactionCues`, `echoEvents`.
- **Shared code, two small changes:**
  - `setVisible` / `fadeAway` take an optional accessory to leave visible (the mask);
  - `streak` uses `Entry.Trail` (Gluttony falls back to `PackTrail`).

  `reset` now also puts the mask back.
- **Preview set `TheEcho`** (`EnvyPreviews`): Turn, Walk, Echo/Lead (pair), Fade/EnvyReaction (pair), Wait, Folded.
- **Assets:** `Envy.Effects` (`ChestPulse`, `EnvyTrail`, `EnvyPuff`, `MaskDust`, all green recolours of our own
  templates) and `Envy.Audio`.
  - The new sound is `Mask` (Rust Crumbles 2, ProSoundEffects, gated as **STATIC ASSET**; see the asset report).
  - Everything else is a copy of a gated sound.
- **Config `CLASSES.Envy`:** `Trail`, `MaskDust`, `WalkSpeed` 2.5, and the timing below.

### The possession timeline (seconds after the echo hold ends)

| Time | What |
| --- | --- |
| 0 | `EnvyFade` starts, the camera moves to `Transfer` |
| 0.6 | caption out |
| 1.0 | arms and legs puff and fade, `Dissolve` whoosh |
| 1.1 | first green stream, torso to chest (0.6 s) |
| 1.2 | torso fades |
| 1.44 | **the mask is unwelded and anchored**, so it stays where his face was |
| 1.45 | head, hair and shoulder pad fade; the mask is skipped |
| 1.8 | your `PlayerEnvyReaction` starts |
| 1.85 | the mask crumbles: `MaskDust` burst, `Mask` sound, fade 0.5 s, a second stream from the mask to your chest (0.5 s) |
| 2.35 | the mask stream arrives at the same moment as your `Pulse` marker: chest pulse, heartbeat stops |
| 2.5 | the camera moves to `Final` |
| 3.3 | the arms are folding; then `HoldAfter` 0.5 and the title |

### Checks (Studio Play, your avatar, the panel's "PULL x1 NEW ENVY" row, three full runs)

Times are from the moment the scene's holder appears. The third run had the final camera change.

| Moment | Time |
| --- | --- |
| Cut to `Open` | 0.58 |
| `Approach` pull-back (starts at `Look`) | 1.97–4.12 |
| Walk | 2.85–4.38 (1.5 s) |
| `Echo` move | 4.40–6.00 |
| Caption | 8.01 ("Do that again." came up once, a random pick from the three lines) |
| Possession starts (limbs fade) | 9.76 |
| Mask hangs | 10.17 |
| Chest pulse (as the mask stream lands) | 11.06 |
| Title | 12.52 |
| Scene over | 16.11 |

- **Length: 15.5 s** from the cut in to the cut out (Gluttony 16.8, Lust 13.6). The first run was 16.1 s; the walk
  speed (2.2 → 2.5) and the fold wait (3.65 → 3.3) were trimmed. The rest is the echo itself (4.3 s), which is the
  point of the scene.
- **Camera:**

| Move | Time | Turn | Peak turn | Peak travel |
| --- | --- | --- | --- | --- |
| Open → Approach | 2.15 s | 13° | 10°/s | 6.0 studs/s |
| Approach → Echo | 1.60 s | 36° | 37°/s | 5.2 studs/s |
| Echo → Transfer | 1.44 s | 11° | 11°/s | 2.0 studs/s |
| Transfer → Final | 1.55 s | 42° | 43°/s | 4.8 studs/s |

  4 moves, 102° in all, no cuts except in and out. In the second run the pull-back was cut short by the `Echo` move
  (the walk is only 1.5 s), so it now starts at the `Look` marker and finishes before he arrives.
- **Sloth:** measured on the real clone during the run. At most 0.25 into Sloth over the whole scene, during the turn on
  his spot. That is the live showcase's own overlap (0.26). During the walk it is 0.15 at most, on the first 0.04
  studs only.
- **Previews:** all 8 clip routines ran with no error on your avatar, the R15 rig and the R6 rig (24 runs). The `Fade`
  preview looped twice: each time the mask was welded back on (0.56 from the head centre, as built), every part
  visible again, and the descendant count the same (no leftovers).
- **Cleanup:** after each run the holder is gone and the real Envy is visible again. Console: only the usual Studio
  DataStore messages, no errors.
- **Seen on screen once:** a frame of the echo from the `Echo` camera, frozen at the moment both hands are up. Envy's
  right arm and your left hand point at each other on the camera side and it reads as a mirror. All the other Studio
  captures came out black again (no GUI was covering the screen, so it's Studio's renderer). Everything else above is
  measured.

### Not checked yet (Phases 4–5)

- ~~The panel rows for Envy, and moving the "no scene" row to Sloth (Phase 4).~~ Done in §17.
- Chains with the other Sins, x10, duplicates, respawn, LEAVE, server isolation and phone text (Phase 5).
- Watching the full scene by eye, especially the hanging mask and whether the 7° lean and 14° tilt read on a phone.

## 17. Phase 4: gacha and preview panel (2026-12-14, Lobby v445, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeEnvyGacha` (`AwakeningPreviewConfig`). Only the config changed;
the panel builds its rows from it.

### What changed in `AwakeningPreviewConfig`

- New results `SLOTH_NEW` / `SLOTH_OLD` (role `NightOwl`, Rare). The Envy pulls use Sloth duplicates as filler instead
  of `ENVY_OLD`, so an Envy duplicate never sits next to a new Envy.
- Five Envy pulls after the Gluttony ones:

| Row | Results | Expected |
| --- | --- | --- |
| PULL x1 NEW ENVY | `ENVY_NEW` | Envy's scene |
| PULL x10 NEW ENVY AT #5 | new Envy at #5 | Envy's scene |
| PULL x1 DUPLICATE ENVY | `ENVY_OLD` | no scene, +300 XP card |
| PULL x10 NEW ENVY #2 + GLUTTONY #7 | | Gluttony first (Epic), then Envy (Rare) |
| PULL x10 NEW ENVY #3 + WRATH #8 | | Wrath first (Legendary), then Envy |

- The "no scene" row (`OtherSin`) is now **PULL x1 NEW SLOTH (NO SCENE)**, `SLOTH_NEW`.
- New sections **ENVY CLIPS** (Turn, Walk, Echo, Fade) and **ENVY PLAYER CLIPS** (Wait, Lead, EnvyReaction, Folded,
  each R15 and R6), `Class = "Envy"`.

### Checks (Studio Play, your avatar, every new row clicked in the panel)

| Row | Result |
| --- | --- |
| NEW ENVY x1 | Envy's scene, 16.1 s holder, title ENVY / RARE CLASS ACQUIRED |
| NEW ENVY AT #5 | Envy's scene, then the 10 cards |
| DUPLICATE ENVY | no scene; card "+300 XP" |
| ENVY #2 + GLUTTONY #7 | Gluttony's scene (EPIC), then Envy's straight after, then the cards |
| ENVY #3 + WRATH #8 | Wrath's scene (LEGENDARY), then Envy's, then the cards |
| NEW SLOTH (NO SCENE) | no scene; card SLOTH · NEW |

- The scene was told apart by the clone in the holder (`GluttonyClone`, `WrathClone`, `EnvyClone`) and the title text.
- All 16 clip rows played to "Done": the 4 Envy rows and the 4 player rows on your avatar (R15), the 4 R6 rows on the
  R6 dummy. Clip rows refuse while the gacha screen is open ("Leave the gacha counter first"), as for the other Sins.
- No holder left after the runs; console: only the usual Studio DataStore messages.

### Not checked yet (Phase 5)

- ~~Regression of the other Sins' rows, respawn, LEAVE, server isolation, phone text sizes.~~ Done in §18.

## 18. Phase 5: regression (2026-12-14/15, Studio Play, R15 avatar, Lobby v448)

One fix in shared code (below). Nothing else changed.

| Test | Result |
| --- | --- |
| Lust fake x1 | LustClone, 13.7 s, title LUST 966EA0 (as before) |
| Wrath fake x1 | WrathClone, 12.6 s, title WRATH D8392E (as before) |
| Pride fake x1 | PrideClone, 17.3 s, title PRIDE 3FC8E8 (as before) |
| Greed fake x1 | GreedClone, 16.4 s, title GREED D9A93A (as before) |
| Gluttony fake x1 | GluttonyClone, 16.8 s, title GLUTTONY E8821E (as before) |
| Envy new / duplicate / x10 / chained | see §17 |
| Respawn 3.5 s in (the walk) | clean |
| Respawn 8.6 s in (caption up) | clean |
| Respawn 10.35 s in (the mask hanging in the air) | clean; the showcase mask is still welded to his face |
| Respawn 10.9 s in (the mask crumbling, streams in flight) | clean; no dust, puff or trail left |
| Respawn 13.6 s in (title on) | clean; title hidden |
| The server during the respawn runs | no `ClassAwakening`, no clone, no effects; its Envy mask untouched |
| LEAVE right after a full Envy scene | clean; your own character visible (0 hidden parts) |
| **Real server x10** (admin panel gave 120,000 coins) | batch 1: new Gluttony #7, his scene played. Batch 2: new Sloth, no scene. **Batch 3: new Lust #5, Envy #6, Pride #7: Pride, then Lust, then Envy played back to back** (16.2 + 12.6 + 15.0 s). Server: `ClassOwned_Envy` true, `Class` still empty, 0 scene objects |
| Phone text | measured on the live labels (TextBounds divided by the screen's `Fit` scale, in design pixels). `ENVY` 227 of 464 (LUST 225, GLUTTONY 450). `THE COPYCAT` 199. `NICE TRICK. MINE NOW.` 253. `RARE CLASS ACQUIRED` 225. Widest caption 244 of 600, one line. The shortest title set so far. Not re-run in the Device Simulator |
| Console | 0 errors; only the usual Studio DataStore messages |

"Clean" means: the holder is gone, the camera is Custom and follows your new character, the fade, caption and title
are hidden, the gacha is closed, the HUD is on, the ambience is at 0.100, walk speed is 16, nothing around the board is
hidden, the showcase Envy has his mask (welded, not anchored, opaque) and his NameTag, 0 Envy effects remain and no
heartbeat, pad, title or mask sound is playing.

### Bug found and fixed: the camera stuck on the dead character after a respawn

- **What happened:** after a respawn with the gacha screen open (during a scene or not), the camera stayed where it
  was and the keeper's prompt never showed. A test prompt made next to the character didn't show either.
- **Cause:** `GachaCounter.Finish` put back the `CameraSubject` it saved on entry if it "still had a parent". On a
  respawn that is the old, dead Humanoid: its model still has a parent for a moment. So the camera followed a
  character no longer in the world, and ProximityPrompts (which go by the camera subject) stopped showing.
  `SupplyCounter`'s `finish` had the same lines.
- **Fix:** both now put the saved subject back only if it is still in `Workspace`; otherwise they use the current
  character's Humanoid. Backup `ScriptBackups.2026-12-14_BeforeRespawnCameraFix`.
- **Checked after the fix:** two mid-scene respawns (8.6 s and 10.35 s), each time the subject was the new Humanoid,
  in `Workspace`, camera Custom, following you; then the keeper's prompt opened the gacha with E. A respawn with the
  supply counter's camera active: same result.
- This was also the cause of Gluttony's open item (GLUTTONY_AWAKENING_BRIEF.md §19), which the follow-up there
  couldn't reproduce because it depends on timing.
- **Test-tool note:** the MCP Luau tool puts the camera type back to what it was when the command started. A command
  that starts mid-scene and ends after it leaves the camera Scriptable. Respawn tests were run from background
  threads so no command was open across a scene.

### Not tested

- A live server with other players watching (the scene is only on the puller's client).
- An R6 player avatar (R6 only on the preview dummy).
- A real phone, and the scene by eye and ear: Studio's 3D view rendered black in captures this session.
- The supply counter respawn was checked once, with its camera active; its own screen was still opening.

