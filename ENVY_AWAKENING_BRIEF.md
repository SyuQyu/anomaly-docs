# Envy awakening: brief (draft 2026-12-14, waiting for the owner's approval)

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — ENVY: THE ECHO
LOBBY CINEMATIC, SIXTH CLASS

Status: written 2026-12-14 by Aizu + Claude. **Not approved yet.** Nothing in Studio has changed for Envy. The owner
approves this brief (or picks an alternative from §12), then Phases 0–6 follow, one at a time.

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

Envy stands at the end of the row with his arms crossed, glaring sideways at Pride and tapping his foot. When the
player binds him, **the tapping stops**. His cracked white mask turns slowly from Pride to the player. He uncrosses
his arms and walks over, never taking his eyes off them.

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
| Showcase pose | `ShowcasePose`, 18 keyframes, 7 s loop. Standing, arms crossed, turned to glare at Pride (`EnvyGlare`), foot tapping |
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

1. The local clone starts from his showcase pose: arms crossed, glaring at Pride, foot tapping.
2. The foot stops mid-tap. A beat of stillness.
3. His head turns slowly from Pride to the player (about 1 s, no snap), then his body follows.
4. He uncrosses his arms.

### C — The approach

1. A short, straight, unhurried walk to the player: shoulders a little forward, hands loose, head level and **locked
   on the player** the whole way.
2. No circling (that was Pride). Scaled to the player (`ReferenceScale`) like the other walks.
3. He stops at about 3 studs, facing the player, a little closer than is comfortable.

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

Proposed shots, all from the **north side** (open floor, nothing behind him but the row of Sins):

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
| `EnvyAwakeningTurn` | R6 | showcase pose → the foot stops → slow head turn → body turns → arms uncross. Markers `Stop`, `Look`, `Turn` |
| `EnvyStalkWalk` | R6 | slow in-place loop, shoulders forward, hands loose, head steady |
| `EnvyEcho` | R6 | three mirrored copies with the delays in §4 D, then the line beat. Markers `Copy1`, `Copy2`, `Copy3`, `Line` |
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
- Proposed start: `PlayerMark` on open snow in front of him, about (-64.5, 0.47, 86.1), facing -X; `EchoMark` about 3
  studs in front of the player. Phase 0 checks the route stays clear of Sloth.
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
