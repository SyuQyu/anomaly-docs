# Sloth awakening: brief (approved 2026-12-15), all phases done

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — SLOTH: THE LONG WATCH
LOBBY CINEMATIC, SEVENTH AND LAST CLASS

Status: written 2026-12-15 by Aizu + Claude. **The owner approved it unchanged.** Facts in §2 were read in Studio
(Edit, read only; his pose was computed from the keyframes, not played on the real model). The Phase 0 audit is in
§13. It decided four things, already written into §5 and §7: his clone is **not scaled** (it would push him into
Envy), your mark is due east of him at (-66.0, 83.32), the cameras stand on the north-east side, and the folders are
named `Sloth` while the config key stays `NightOwl`. Phase 1 (stage, cameras, config) is in §14: it moved
the shots round from the north-east to about 55° north of east, because from the north-east you stand in front of him.
Phase 2 (the 12 clips) is in §15: the almost-rise became a lean forward over his hands, which keeps him inside the
space he already takes between Envy and Wrath. Phase 3 (the scene) is in §16: it runs **16.6 s**, longer than the
11–12 s target, and the caption line "Wake me if it's interesting." was dropped because it was too long to read.
Phase 4 (the preview panel) is in §17: the old "NEW SLOTH (NO SCENE)" row became "NEW BANNER (NO SCENE)".
Phase 5 (regression) is in §18: the other six scenes are unchanged, five mid-scene respawns and LEAVE are clean,
and nothing in the place changed.
Phase 6 wrote the handoff ([SLOTH_AWAKENING_HANDOFF.md](SLOTH_AWAKENING_HANDOFF.md)) and the Indonesian final report
([SLOTH_AWAKENING_FINAL_REPORT_ID.md](SLOTH_AWAKENING_FINAL_REPORT_ID.md)).

This is the seventh and last class awakening. It reuses everything built for the other six
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md),
[GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md), [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md)):

- the trigger, `FindAll` and chaining;
- the per-class stage and config;
- the View/camera handoff and the player proxy;
- cleanup, the title card, phone scale, the preview panel and the `CanPlay` gate;
- the possession code (`puff`, `fadeAway` / `unfade` with one accessory kept, the timed `FadeOut` groups, the essence
  streak into the chest, `chestPulse`, `holdEnd`, `reset` for preview loops), and the respawn camera fix from Envy
  Phase 5.

Sloth needs data, a stage, 12 clips and one new sequence. **No new prop and no walk.** He is the only Sin who never
gets up: that is the joke and the point of the scene. It also avoids the floor get-up that cost Gluttony the most
work.

## 1. The concept

Sloth is asleep on the snow at the end of the row, sitting with his legs out in front of him, head hanging, goggles
on, breathing slowly. Small puffs of cold breath drift up from his hood.

When the player binds him, **nothing happens**. One more breath. Then his head comes up, very slowly, and his goggles
catch the light: he was never really asleep. He looks at the player for a long beat.

He **thinks about getting up**. He plants both hands in the snow, lifts himself an inch... and sinks back down, shoulders
dropping. Not worth it. Instead he lifts two fingers to his goggles, then points them lazily at the player: *I see
you.* The player glances over their shoulder, as if he must mean someone else, then back at him.

He says the line, then **possesses the player** without moving from his spot. He lets his head fall back and goes
back to sleep, and dissolves while he does it: slow grey-blue mist that drifts up like breath on cold air, legs
first, then his body, then his hood and goggles. His essence crosses the gap to the player **slowly**, in a lazy arc,
the slowest stream of all the Sins. It still gets there. It lands in the chest on the pulse.

The player's head droops in one heavy blink and snaps back up. They stretch, arms up, and settle into **his** kind of
stillness: shoulders down, weight back, arms loose, head a little tilted, eyes half-lidded but watching.

It should feel **quiet, dry and a little funny**: the laziest Sin, who turns out to have been watching all along.

- Lust came from behind, playful. Wrath came straight at you. Pride circled and judged you. Greed made you an offer.
  Gluttony kitted you out. Envy copied you. Sloth **doesn't come to you at all**. He doesn't need to.
- The defining moment is the refusal to get up, then the "I see you". It is his perks made physical: Night Vision (the
  dark stops hiding things) and Still Focus (standing still sharpens it). He sees everything and moves for nothing.
- The ending is the payoff: the player gets his stillness. The heavy blink is the one moment of sleep; after it they
  are awake and watching, like him.
- It must NOT be a jump scare: no sudden snap awake, no glowing eyes, no lunge.
- It must NOT be a generic power-up: no night-vision screen filter, no green tint, no beam, no halo, no screen flash.

His lore line is "Moves slow and misses nothing. Worked nights so long the dark stopped hiding things from them."

## 2. Existing facts (checked in Studio 2026-12-15, Lobby, Edit, read only)

| What | Value |
| --- | --- |
| Internal ID | `NightOwl` (shown as SLOTH, "The night owl."), **Rare**, gacha weight 3 (the same odds as Envy) |
| Perk | `NightVision`: night vision 25 % brighter (+5 %/level), visible only to you. Skill 2 `StillFocus` (LV 3): after standing still in the dark for 2 s, night vision gets 6–9.5 % clearer |
| Showcase model | `Workspace.RoleBoard.Showcase.NightOwl`, R6, attribute `Sin = Sloth` |
| Where | root (-70.47, 1.58, 83.32), facing +X like the whole row. Model pivot y −1.42 (the same as Gluttony, the other Sin sitting on the floor) |
| Showcase pose | `ShowcasePose`, 12 keyframes, **10 s loop**, Action, no markers. Computed from the joints: sitting on the snow (torso bottom at 0.46, the snow top is 0.47), **legs straight out in front** (hips at 112°, feet towards +X, to about x −68.9), torso slumped forward 26°, **head hanging** (looking down 56°, tilted 12°), arms limp at his sides with the hands resting on the snow (arm bottoms at 0.50). The torso breathes: at 7 s it lifts 0.07 and slumps 4° less |
| Showcase animation | `71737315792386`. Do not overwrite it |
| Look | `AviatorGoggles` on `FaceCenterAttachment` (over his eyes), `DarkHoodAccessory` on `HatAttachment`, shirt `78627015577021`, pants `17217402448`, face decal `7131308` |
| Colour | `#788C96` slate grey-blue (`GachaCounterConfig`) |
| Title tag | Rare, so `RARE CLASS ACQUIRED`. Role text from his tagline: `THE NIGHT OWL` |
| Name tag | `Head.NameTag` |
| Floor | snow (`Workspace.Model.snow.Drop`), top at y 0.47 under him. Ground at y 0 around it. His seat and legs sit in the snow layer (lowest corner 0.04), like Envy's feet |
| Neighbours | **Envy standing 2.8 studs north** (z 86.12); the live showcase already overlaps by 0.26 (Envy's left leg against Sloth's right arm, measured in Envy Phase 0). **The end of the garage bench (`Map.Garage.Seat`) about 1.9 south** of his centre (bench to z ≈ 81.4); his left arm is at z 81.82, so about 0.4 from it. Wrath sits on that bench at z 80.18. **Open snow in front of him** (east), the side the player will stand on |
| Other stages | Lust `RoleBoard.Awakening.Stage`, Wrath `.Wrath`, Pride `.Pride`, Greed `.Greed`, Gluttony `.Gluttony`, Envy `.Envy`. Leave all six as they are |
| Gacha roles | All seven gacha roles are Sins. After Sloth, the preview panel's "no scene" row has no Sin left (§10) |

## 3. Trigger (strict)

- `result.Kind == "Role"`, `result.Id == "NightOwl"`, `result.New == true`.
- Same rules as before: after all tokens land, not for duplicates, visual only. No grant, no auto-equip, no new data.
- Add `NightOwl` to `ClassAwakeningConfig.CLASSES` with all animation IDs at 0, so live keeps skipping it through
  `CanPlay` until the owner publishes.
- **Batches:** already handled by `FindAll`. Sloth is Rare like Envy, so in a batch he plays after any Legendary and
  Epic Sin, and with Envy in batch order. No new decision needed.

## 4. Scenes (target 11–12 s; with no walk it should be the shortest of the seven)

### A — Transition

Same as before: the token settles, the UI hides, a fade, the background ducks.

- Sound: a low, slow, sleepy pad (no voices). Fallback: Gluttony's pad at a lower speed.

### B — Still asleep

1. The local clone starts from his showcase pose: slumped, head hanging, breathing.
2. Two small puffs of cold breath drift up from under his hood, one per breath. Nothing else moves for about a second.
   (Visual only, a tiny local emitter; no breathing or snoring sound, those count as voices.)

### C — He looks

1. His head comes up slowly, about 1.2 s, no snap. His body stays slumped.
2. As his face comes level with the player, a small glint crosses each goggle lens (Gluttony's `Glint`, recoloured).
   He was awake all along.
3. A long, still look at the player (about 0.6 s).

### D — Not getting up (the defining moment)

1. **The almost-rise.** He plants both hands in the snow, straightens his arms and lifts his seat about an inch.
   Holds it for a beat. Then lets it go: he sinks back down and his shoulders drop further than before. Snow crunches
   under his hands, then a soft cloth flop.
2. **"I see you."** He lifts his right hand, two fingers to his goggles, then lazily turns the two fingers to point
   at the player. The hand drops back onto his knee.
3. **The player's reaction**, at the same time: they glance back over their shoulder, as if he must mean someone
   behind them, then look back at him.

Everything here is forward and back or up and down, so it reads from a side-on camera (the lesson from Envy's echo).
His hands stay on his own side; there is no contact and no reach.

- Fallback if it runs long: drop the almost-rise and keep "I see you".

### E — The line

One short caption, no voice, in the same caption style:

- Primary: "Saw you coming."
- Alternatives: "Don't get up." / "Wake me if it's interesting."

It should read as dry and unbothered. Not playful like Lust, not proud like Pride, not sly like Envy.

### F — Transfer: he possesses the player

1. He lets his head roll back and settles, as if going back to sleep. He does not move from his spot.
2. He **dissolves** in slow grey-blue mist that drifts upward, slower than the others' puffs: legs first, then his
   body and arms, then his hood and goggles last.
3. His essence crosses the gap to the player **slowly**, in a lazy, slightly rising arc (about 1.2 s, against 0.6 s for
   the others), and lands in the player's chest.
4. One short pulse in the chest, exactly as the essence arrives.
5. The player's reaction: a heavy blink (the head droops, then snaps back up), a slow stretch with both arms up, then
   they settle into **his** stillness: shoulders down, weight back, arms loose, head a little tilted, half-lidded but
   watching.

Visual direction:

- Slate `#788C96` as the base, with a pale cold white (breath on cold air) for the mist and the breath puffs.
- Low particle counts, slow and soft, in the PS1 low-poly look. The stream stays between him and the player.
- No night-vision filter, no tint, no beam, no halo, no screen flash, no glowing eyes or outline.

### G — Title

1. Hold the player's settled stance for about 0.5 s.
2. Show the existing title card in `#788C96`:
   - `RARE CLASS ACQUIRED`
   - `SLOTH`
   - `THE NIGHT OWL`
   - `SAW YOU COMING.` (alternative: `DON'T GET UP.`)
3. Then cleanup and the normal summary, exactly like the others: `SLOTH / RARE · CLASS · NEW`.

## 5. Camera (calm, from the start)

The same limits as Gluttony and Envy (memory: awakening cameras stay calm):

- 4 to 5 moves in all, each 1.4 s or longer, no faster than about 60°/s.
- No zoom in and straight back out. No swing to the other side of the action and back.
- The camera holds still while he looks up and through the almost-rise.
- Every shot is checked with the owner's own avatar standing on `PlayerMark` (big hats block shots) and with the
  neighbours in place (Envy standing to the north, Wrath on the bench to the south).
- He is low and the player is standing, so the shots sit lower than the others (around his eye line or a little
  above). **Shots from the north-north-east, about 55° from east** (§13, corrected in §14): from due north Envy
  blocks him, from due south Wrath and the bench do, and from the north-east (45°) the player stands in front of him.

Proposed shots:

- `Open`: close and low on him asleep, the breath puffs, his goggles.
- `Watch`: wide enough for both of them side-on, for the look, the almost-rise and "I see you" with the player's
  glance.
- `Transfer`: the player, with room for the slow mist and the arc.
- `Final`: the player's front three-quarters for the blink, the stretch and the title.

## 6. Animation set

Built with the PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` (new `SlothClipSpec`,
`SlothReactionSpec`, `BuildSlothClips`; reuse `ReactionRig`) into `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips`
(`Assets = "Sloth"`; the clone is then named `SlothClone`).

| Clip | Rig | Notes |
| --- | --- | --- |
| `SlothAwakeningLook` | R6 | from frame 0 of his showcase pose: one more breath, then the slow head lift and the long look. Markers `Breath`, `Lift`, `Glint`, `Ready` |
| `SlothNotToday` | R6 | hands plant beside his thighs, he leans forward over them and his seat lifts about an inch, hold, sink back, shoulders drop. Markers `Plant`, `Up`, `Drop` (§15) |
| `SlothSeeYou` | R6 | two fingers to the goggles, point at the player, the hand drops to his knee, then still for the line. Markers `Eyes`, `Point`, `Line` |
| `SlothDrift` | R6 | the head rolls back, he settles; a tiny last breath while he dissolves. Marker `Pulse` |
| `PlayerSlothWait` R15 / R6 | both | standing, a little puzzled, leaning in slightly to see if he's awake |
| `PlayerSeenReaction` R15 / R6 | both | a glance back over the shoulder, then back at him. Marker `Glance` |
| `PlayerSlothReaction` R15 / R6 | both | pulse, heavy blink (head droops and snaps up), a slow stretch with both arms up, settles. Markers `Pulse`, `Blink`, `Stretch`, `Settle` |
| `PlayerSlothIdle` R15 / R6 | both | loop under the title: weight back, arms loose, slow breath, a small head tilt |

12 clips, like the others. No walk loop: neither of them walks.

## 7. Stage and props

- Add `Workspace.RoleBoard.Awakening.Sloth` with `Stage` (`SlothStart`, `PlayerMark`) and `Cameras` (the shots in
  §5). Config: `CLASSES.NightOwl` with `Stage`/`Assets = "Sloth"`, `Showcase = "NightOwl"`,
  `Marks = {Player = "PlayerMark", Meet = "SlothStart"}`, `Path = {}`. `SlothStart` gets **no** `ReferenceScale`, so
  `prepare` puts his clone exactly on his own spot (§13).
- Markers anchored, invisible, collision, touch and query off. Stage parts in 788C96.
- `PlayerMark` at **(-66.0, 83.32)**, facing -X: 4.47 studs from his torso, 2.9 past his feet. The snow layer
  (top y 0.47) doesn't collide; the real floor is y 0.007, so the mark sits at y 0.14 like Envy's (§14).
  Measured with the owner's avatar: 1.61 to Sloth and 1.90 to Envy at the closest (§13).
- **No scale.** The other Sins grew to the player's size while walking. Scaling Sloth's clone to 1.159 would push him
  0.84 into Envy (1.40 at 1.3), so he stays at his showcase size. He never touches the player, so nothing needs to
  match.
- **No props.** The breath puffs and the mist are small local emitters, made in Edit as templates in
  `Sloth.Effects` and cloned at run time.

## 8. Local only (same as before)

- Clone the showcase Sloth locally and hide the original on this client only.
- The dissolving clone and the effects exist only in the local holder. The real Sloth is untouched for everyone else.
- The player proxy clones the player's own avatar; the real character stays at the counter.
- Clean up on respawn, LEAVE, failure and anything else that ends the scene.

## 9. Sound (through the asset gate)

| Cue | Idea |
| --- | --- |
| Pad | low, slow, sleepy pad, no voices |
| Glint | a tiny glassy tick on the goggle lenses (Gluttony's `Glint` as fallback) |
| Snow | the hands pressing into the snow for the almost-rise |
| Settle | a soft cloth flop as he sinks back (Envy's `Rustle` as fallback) |
| Point | a very small cloth swish for the two fingers |
| Mist | a slow, soft air sound for the dissolve (`Dissolve` at a lower speed as fallback) |
| Heartbeat | reuse Lust's Beat |
| Pulse | reuse Lust's Pulse |
| Title | the existing reveal boom |

Only Roblox, APM or ProSoundEffects library sounds that load, gated and recorded in `ASSET_SECURITY_REPORT.md`. Never
invent IDs. **No breathing, snoring, yawning, sighing or humming**: they are voices. No whispering, laughing or choir.

## 10. Preview panel

Add a **SLOTH** section to `AwakeningPreviewConfig`:

- Fake pulls: new x1, x10, duplicate, a Sloth + Envy x10 (both Rare: batch order) and a Sloth + Lust x10 (Epic
  first). The Sloth pulls use Envy duplicates as filler.
- **The "no scene" check row:** every gacha role is a Sin, so it can't move to another class. Proposed: change it to
  "PULL x1 NEW BANNER (NO SCENE)", a new non-role result, which still checks that only new classes start a scene. The
  duplicate rows also cover this, so removing it is the other option.
- Every Sloth clip and player clip, R15 and R6.

## 11. Phases

0. **Audit:** his pose measured in Play (seat height in the snow, hands, head), the goggles and hood, the gap to Envy
   and the bench in every pose, `Model:ScaleTo` on the seated clone, where `PlayerMark` goes with the owner's avatar,
   the camera side, how `Assets` / `Stage` are looked up for an ID (`NightOwl`) that differs from the Sin name, and
   whether `prepare` and `route` need anything for a Sin with no walk.
1. **Stage:** markers, calm cameras (checked with the owner's avatar on the mark), config entry.
2. **Animations:** the 12 clips, checked on the owner's avatar, default R15 and the R6 dummy (the almost-rise clear of
   Envy and the bench, the point aimed at the player, the glance readable from the `Watch` shot).
3. **Sequence:** the new sequence, the slow possession, effects and sounds, with the camera measured (moves, degrees,
   peak speed) and the length measured against 11–12 s.
4. **Gacha and preview panel.**
5. **Regression:** the other six unchanged; Sloth new / duplicate / x10; chained with the others; respawn, LEAVE,
   server isolation, phone (SLOTH is short, so the title fits easily).
6. **Docs:** `SLOTH_AWAKENING_HANDOFF.md`, PROGRESS, README, final report in Indonesian.

Same rules: never publish, no code comments, instances made in Edit, tunables in config, back up before edits, pose
only copies in Edit, and don't claim untested things.

## 12. Alternatives (if the owner prefers another direction)

- **The goggles:** instead of "I see you", he pushes his goggles up onto his forehead with one finger to look at the
  player properly, then lets them drop back. Readable, but it needs the goggles unwelded and moved like Envy's mask,
  and the hood may be in the way.
- **Lights down:** as he looks up, the scene's light dims a little (a local `ColorCorrection`, restored on cleanup),
  and only his goggle glint stays bright: the dark stops hiding things. Moody, but it touches lighting, which no other
  Sin does, and must be undone on every exit path.
- **He beckons:** he crooks a finger to call the player over, the player takes two steps to him, and he possesses them
  up close. Closer to the others, but the player has never walked in a scene before (new walk clips for R15 and R6),
  and it loses the joke that he never comes to you.
- **Shorter:** keep only the head lift, "I see you" and the possession (about 9–10 s).

## 13. Phase 0 audit (2026-12-15, Lobby v448, Edit and Play, read only)

Nothing in the place was changed. Measurement copies (`ZZSlothAudit`, `ZZPlayerAudit`) were made on the Play client
only and deleted; Edit was checked afterwards (no leftovers, Sloth's pivot unchanged). His animation was never played on
the real model in Edit.

### How the scene code finds him

- `prepare` looks up `RoleBoard.Awakening.<Stage>`, `RoleBoard.Showcase.<Showcase>` and the assets folder by name
  from the config entry, so the config key `NightOwl` (the gacha ID) can point at folders named `Sloth`. The clone is
  named `<Assets>Clone`.
- It needs a `Player` mark, a `Meet` mark, every name in `Path` and every camera shot. `Path` can be empty.
- `HugAt` (where the Sin ends up) is the `Meet` mark's offset from the player mark, scaled by
  `scale / ReferenceScale`. With **no `ReferenceScale` on `SlothStart`**, the ratio is 1 and `HugAt` is exactly his
  own spot. So a Sin who never walks needs no code change in `prepare`; the sequence simply doesn't call `walk`.

### His pose, live (Play, the real showcase, 40 samples over the 10 s loop)

- Matches the keyframe computation in §2: seated in the snow (lowest corner 0.04, highest 4.08 with the hood), head at
  (-69.60, 2.73, 83.30) looking down 57° and a little south, goggles at (-69.43, 2.77, 83.28) over his eyes.
- **Goggles and hood:** each is an ordinary accessory (`Handle`, `SpecialMesh`, `AccessoryWeld`), no scripts. Neither
  needs to move in the chosen concept. They fade with the head group.
- **To look at the player** his head has to come up about 80–90° (from 57° down to 20–35° up, depending on the
  player's height: the owner's avatar is 7.2 tall with hat and antlers, the default R15 about 5). Over 1.2 s that is
  about 70°/s at the neck, still slow. Straightening his slumped torso a little as he looks up keeps the neck angle
  natural.

### Neighbours (oriented-box test, his parts against theirs, worst over the loop)

| Neighbour | Gap | Where |
| --- | --- | --- |
| Envy (north) | **−0.26** | Sloth's right arm against Envy's torso/leg box. The same overlap Envy's audit found; it is the live showcase |
| Garage bench frame (south) | **−0.08** | his left arm against `Seat Frames` (a mesh box, so the real mesh probably clears) |
| Bench cushion | 0.07 | |
| Wrath (on the bench) | 0.02 | |

He is wedged in on both sides. **Rule for the clips:** his arms must never move outwards (north or south). The
almost-rise presses the hands down beside his hips or slightly back; "I see you" raises the right hand inwards to his
face, then forward to the player.

### Scaling the clone

| Scale | Cost | Into Envy | Seat |
| --- | --- | --- | --- |
| 1.0 | — | 0.24 | on the snow |
| 1.159 (the owner's avatar) | 0.48 ms | **0.84** | raised 0.46 by the pivot (the pivot is 3 below the root) |
| 1.3 | 0.13 ms | **1.40** | raised 0.74 |

Scaling is cheap but would push him well into Envy, and would need a downward correction to keep his seat on the snow.
**Decision: no scale.** He stays at his showcase size; he never touches the player.

### The player's mark

The snow (`snow.Drop`, top y 0.47) covers everything in front of him. A copy of the owner's avatar (R15, 7.21 tall with
fedora, antlers and skis; its skis/brim reach 1.24 in front of the root) was placed facing him:

| Mark x (z 83.32) | Gap to Sloth | Gap to Envy |
| --- | --- | --- |
| −67.0 | 0.68 | 1.01 |
| −66.5 | 1.18 | 1.46 |
| **−66.0** | **1.61** | **1.90** |
| −65.5 | 2.08 | 2.34 |

**Chosen: (-66.0, 83.32)**, 4.47 from his torso. Room for the slow arc, and the default R15 and the R6 dummy are smaller,
so they get more room.

### Camera side

Sight lines from candidate cameras to 11 points on Sloth and 21 on the player (head to feet), tested against the
boxes of every showcase Sin's parts (the Sins can't be hit by raycasts: `CanQuery` is off) and against the world:

| Camera (player on the chosen mark) | Sloth hidden | Player hidden |
| --- | --- | --- |
| due north (-67.8, 3.9, 94.0) | **4 of 11, by Envy** | 0 |
| due south (-67.8, 3.9, 72.6) | **2 of 11, by Wrath** (and the bench covers his seat) | 0 |
| north-east, low (-60.5, 4.2, 91.5) | 0 | 0 |
| east-north-east (-58.0, 4.2, 89.0) | 0 | 0 |
| north-east, high (-61.0, 8.5, 91.5) | 0 | 0 |
| south-east (-60.5, 4.2, 75.0) | 0 | 0 |
| east-south-east (-58.0, 4.2, 77.5) | 0 | 0 |
| close and low, for `Open` (-65.5, 2.4, 85.5) | 0 | 0 |

From the south-east, Envy stands directly behind both of them in the frame. From the north-east, the bench with Wrath
and Pride are behind them, 13–16 studs away, and the near side is open snow. **Decision: shots from the north-east**,
like Envy's. Framing a 7.2-stud player and a seated Sloth together at FOV 44 needs about 11 studs of distance; the
phone (844 × 390) is wide, so the height is the limit. Phase 1 checks every shot on 16:9 and the phone.

### Sounds and effects to reuse

Already in the game and gated:

| Cue in §9 | Reuse |
| --- | --- |
| Pad | 9125674114 (Pride/Greed/Gluttony/Envy pad), slower, about 0.72 |
| Glint | 9116223893 (Pride/Greed/Gluttony `Glint`) |
| Settle | 9113819837 "Cloth Flap 17" (Gluttony `Pat`) |
| Point | 9113837941 (`Rustle`), quiet |
| Mist | 9113842150 (Gluttony `Pack` / Envy `Dissolve`), slower |
| Heartbeat, Pulse, Wisp, Title | 9125402735, 9125404320, 9125647212, 9125484367 |
| Snow (hands pressing in) | **none yet.** Phase 3 looks for one through the asset gate. Fallback: the shared `Step` (9125965053), quiet |

Effects: the breath puffs and the mist start from Envy's `MaskDust` (a pale haze) and `EnvyPuff`, slowed down and
recoloured; `EnvyTrail` for the slow stream; `ChestPulse`; Gluttony's `Glint` for the goggle lenses. All our own
templates.

### Risks for later phases

- The almost-rise and "I see you" must keep his arms inside his current width (Envy −0.26, bench −0.08).
- The opening clip starts from frame 0 of his showcase loop, but the live loop can be anywhere in its 10 s. The
  breathing difference is small (0.07 studs, 4°); the blend from the idle track hides it, as for the others.
- The player is much taller than him: the look up, the point and the slow arc all go upwards. The `Watch` shot has to
  hold both heads without a tilt that loses his seat.

## 14. Phase 1: stage, cameras, config (2026-12-15, Lobby v450, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeSlothAwakening` (`ClassAwakeningConfig`).

### Stage

`Workspace.RoleBoard.Awakening.Sloth`, copied from Envy's markers: anchored, invisible, and collision, touch and
query off. Colour 788C96. The snow (`Workspace.Model.snow.Drop`, top y 0.47) doesn't collide; the floor under it is y
0.007. So the marks sit at y 0.14 and `floorOf` gives y 0.04, like Envy's. Your avatar stood there with its feet at
0.07.

| Mark | Position | Facing | Notes |
| --- | --- | --- | --- |
| `Stage.SlothStart` | (-70.47, 83.32) | +X | his showcase pivot, reference only, **no `ReferenceScale`** |
| `Stage.PlayerMark` | (-66.00, 83.32) | -X | open snow |

### Cameras

**What changed from Phase 0:** the north-east camera (45° from east) was clear of the other Sins, but you stand in
front of him from there. Your back and arm hid his head and goggles in the capture (the Phase 0 test counted only the
Sins as blockers). A sweep round him counted 216 sample points inside his parts and blocked each sight line by Envy's
and your parts:

| Angle from east | Hidden | By |
| --- | --- | --- |
| 35° | 75 / 216 | you (head, goggles, hood) |
| 45° | 21 / 216 | you 16, Envy 5 |
| **55°** | **6–8 / 216** | **Envy only: his right arm, the part that already sits inside Envy** |
| 62° | 15 / 216 | Envy |
| 80° | 55 / 216 | Envy (torso, head) |

So the two-shots stand about 55° round from east. `Open` is close and low, between you and him, with you behind the
camera; `Final` is in front of you on the left, after he has gone.

| Shot | Position | Looks at | FOV | Frames |
| --- | --- | --- | --- | --- |
| `Open` (start, cut) | (-66.5, 2.0, 86.0) | (-70.0, 1.95, 83.6) | 40 | him asleep, close and low: hood, goggles, slumped body, legs towards the camera. Envy's hip on the left, Wrath and Pride behind. You are out of frame on 16:9 and on a phone |
| `Watch` | (-61.7, 4.0, 92.3) | (-68.0, 3.6, 83.3) | 46 | both side-on, you head to feet, him whole, a clear gap between you; Envy on the left |
| `Transfer` | (-63.0, 4.7, 91.4) | (-67.3, 4.3, 83.3) | 44 | you from the knees up and his head and body, with the gap for the slow arc between |
| `Final` | (-69.4, 4.4, 88.8) | (-66.0, 4.6, 83.3) | 46 | you from the front-left, face and hat in frame, to the waist; a sliver of Envy's hand in the bottom-left corner |

Moves (config `CLASSES.NightOwl.Camera`), all Sine InOut:

| Move | Time | Turn | Peak turn speed | Travel | Peak travel speed |
| --- | --- | --- | --- | --- | --- |
| Open → Watch | 2.2 s | 21° | 15°/s | 8.2 | 5.8 studs/s |
| Watch → Transfer | 1.6 s | 7° | 7°/s | 1.7 | 1.7 studs/s |
| Transfer → Final | 2.0 s | 60° | 47°/s | 6.9 | 5.4 studs/s |

3 moves, 88° in all, peak 47°/s, every move 1.6 s or longer. The view turns one way only (yaw −146° → −125° → −118° →
−58°), and the camera stays on the north side of the line between you and him. `Open` → `Watch` is the one pull back
(a reveal from his close-up to the two of you); after it the framing only tightens. The paths between the shots hit
nothing, and the camera never comes closer than 1.4 studs to a Sin (Envy's arm, at `Final`).

**How the shots were checked:** in Play, your avatar (R15, 7.3 tall with hat, antlers and cat) was anchored on
`PlayerMark` facing -X. Each shot was held on the client camera and captured. Every part centre and top of you and
him was projected through the real FOV on 16:9 and on a phone (844 × 390), and the corners of every part of yours
were checked against `Open` on the phone. Hidden parts were counted as in the table above. **Not checked:** the real
clips (your arm in the captures is your lobby idle; `PlayerSlothWait` will hold it lower), the default R15 and the R6
dummy (both smaller, so they hide less), and the shots with the scene running (Phase 3). The captures show only about
72 % of the real view, so the real frame is a little wider. The showcase name labels (ENVY, SLOTH...) appear in the
captures; the other scenes look the same.

### Config

`ClassAwakeningConfig.CLASSES.NightOwl`:

- `Sequence = "TheLongWatch"`. It isn't written yet, so `CanPlay("NightOwl")` and the gacha trigger both stay false
  and a real Sloth pull keeps showing only the card.
- `Assets = "Sloth"`, `Showcase = "NightOwl"`, `Stage = "Sloth"`, colour 788C96.
- `Marks`: Player `PlayerMark`, Meet `SlothStart`. `Path = {}`.
- `Scale = { PerShoulder = 1 / 3.82, Min = 1, Max = 1 }`: always 1. With no `ReferenceScale`, `HugAt` is his own spot.
- `Copy`: RARE CLASS ACQUIRED / SLOTH / THE NIGHT OWL / SAW YOU COMING. `Lines`: "Saw you coming.", "Don't get
  up.", "Wake me if it's interesting."
- `Animations`: all 12 at 0. `Clips`: Look, NotToday, SeeYou, Drift on him; Wait, Seen, SlothReaction, Settled on the
  player proxy (R15 and R6).
- Effect names for Phase 3: `Breath` "BreathPuff", `Glint` "GoggleGlint", `Trail` "SlothTrail", `Burst` "SlothMist".
  `FadeOut` is slower than Envy's: legs, arms, torso, then head and accessories, each over 0.7 s, starting 0.3 s apart.
- `Timing`, `Pulse`, `GlowOut` and `Sounds` are starting values in Envy's shape, slower; Phase 3 sets them from the
  clips.
- New empty asset folders `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips / Effects / Audio`.

### Checks

- The config loads (7 classes). Every mark and camera it names exists. All 12 clips map to an animation slot. The
  showcase model and the asset folder exist.
- `CanPlay` and the gacha trigger both need `Sequences[entry.Sequence]`, and `TheLongWatch` doesn't exist yet, so
  nothing can start a half-built Sloth scene.
- His and Envy's pivots are unchanged. Nothing posed the real Sloth; the only thing moved was your own Play character.

## 15. Phase 2: the 12 clips (2026-12-15, Lobby v454, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeSlothClips` (`ClassAwakeningConfig` and the Sloth stage).

### Authoring

New in `ServerStorage.ClassAwakeningAuthoring` (same PoseBuilder pipeline as the other Sins):

- `SlothClipSpec`: his 4 clips on his own R6 joints. His showcase pose reads as plain joint angles (body 26° forward,
  head 31° down and 14° to his left, arms 22° forward, legs out flat), and every pose is written from those numbers.
  `body(sit, lift, forward)` sits him up or lifts him **around his seat**: the torso turns about the hip line and moves
  so the seat stays where it is, and the legs turn back by the same angle so they stay flat on the snow. The computed
  asleep pose matches his showcase frame 0 exactly (0.04° on the head, 0 elsewhere), so the first clip starts without a
  jump.
- `SlothReactionSpec`: the 4 player clips through `ReactionRig`, built for R15 and R6.
- `BuildSlothClips`: builds all 12 into `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips`. Always built from a fresh
  copy of the authoring folder (Edit caches modules), deleted afterwards.
- The config needed no change: Phase 1 already named all 12 clips.

| Clip | Length | Markers | What happens |
| --- | --- | --- | --- |
| `SlothAwakeningLook` | 3.4 s | Breath 0.6, Lift 1.1, Glint 2.9, Ready 3.2 | one breath, a small dip, then the head comes up slowly from 61° down to 24° up while he sits up 8° |
| `SlothNotToday` | 2.5 s | Plant 0.45, Up 0.95, Drop 1.6 | hands down beside his thighs; he leans forward over them and his seat lifts 0.13; hold; he sinks back further than before, shoulders down, eyes lower |
| `SlothSeeYou` | 3.0 s | Eyes 0.6, Point 1.25, Line 2.3 | the right hand comes up beside his goggles, then points at you, then drops to his knee; still for the line |
| `SlothDrift` | 2.6 s | Pulse 2.0 | the head rolls back, he settles; a tiny last breath at the pulse |
| `PlayerSlothWait` R15/R6 | 3.6 s loop | — | leaning in and looking down at him, a small head tilt and weight shift |
| `PlayerSeenReaction` R15/R6 | 2.2 s | Glance 0.5 | a look back over your left shoulder (towards the camera side), then back at him, a little thrown |
| `PlayerSlothReaction` R15/R6 | 3.6 s | Pulse 0.55, Blink 1.55, Stretch 2.3, Settle 3.35 | the pulse jolt, a heavy blink (head droops, snaps up), a slow stretch with both arms overhead, then weight back and arms loose |
| `PlayerSlothIdle` R15/R6 | 3.6 s loop | — | under the title: weight back, slow breath, a small head tilt |

### Checks (Studio Play, clips played through the Animator on copies and frozen every 0.05 s)

The real Sloth was never posed; a copy stood on his spot (his original hidden on that client only for the captures).
Bodies for the player clips: **your avatar** (a copy, on `PlayerMark`), the panel's **R15 rig** and **R6 rig**. The
overlap test is the oriented-box test of every part of his against every part of the neighbours. His head is measured
as a 1.2 box, the size of the visible head (the R6 head part is a 2 × 1 × 1 box, much wider than the mesh).

- **He stays inside the space he already takes.** Worst gap over each clip, against his showcase pose:

| | Envy | Wrath | Bench frame | Bench cushion |
| --- | --- | --- | --- | --- |
| His showcase loop (the copy, one moment of the live loop) | −0.32 | −0.06 | −0.08 | 0.07 |
| `SlothAwakeningLook` | −0.27 | −0.06 | −0.08 | 0.07 |
| `SlothNotToday` | −0.26 | −0.04 | −0.08 | 0.07 |
| `SlothSeeYou` | −0.28 | +0.01 | −0.08 | 0.07 |
| `SlothDrift` | −0.25 | +0.01 | −0.08 | 0.07 |

  All of it is his right arm against Envy's leg and his left arm against Wrath's hanging right arm, as in the showcase.
- **What changed to get there** (the first build was worse):
  - Sitting up turns his shoulders back towards both neighbours, so he sits up only 6–8° (not 16°), and his upper body
    shifts 0.1–0.13 forward over the seat while he does (the seat is inside the snow layer, so the slide doesn't show).
  - The first almost-rise planted the hands behind his hips and pushed straight up: −0.31 into Wrath, because his left
    shoulder sits right under Wrath's arm. Now he plants his hands beside his thighs and **leans forward over them** as he
    lifts (like anyone getting up), and his arms stay where they are in the world while his body rises between them.
    That clears both neighbours better than the showcase does.
  - The point was 28° off; now 128° forward and 12° inwards, 0.5° from a point between your chest and a default R15
    chest (3.5° from yours, 3.4° from R15's).
  - The hand to the goggles: a straight R6 arm can't bend to the face, so the hand comes up beside his goggles. The
    arm just touches the side of his head (box gap −0.05), and from the `Watch` camera it covers his face like a hand
    held to the eyes.
- **His head lift is slow.** The first version reached 171°/s: each eased key segment peaks at 3× its average. Now the
  lift is one ease-in (0.4 s), a steady middle (0.9 s) and one ease-out (0.5 s), with the in-between poses placed so the
  speed never jumps: **peak 71°/s** (Phase 0 estimated about 70). The other clips peak at 48, 63 and 41°/s.
- **His gaze lands on you:** at the look, 2° from your avatar's head and 4° from a default R15 head; while pointing,
  2° from both.
- **His seat stays on the snow:** lowest point 0.04 in every frame of all four clips. Never closer than 1.2 to your
  avatar.
- **The player clips, on all three bodies:** feet between −0.03 and 0.04 (on the floor, under the snow layer); at least
  1.5 from Envy and 1.4 from Sloth (Sloth held at his point, the closest pose). The glance turns your face from 112° away
  from the `Watch` camera to 29°, so the camera sees your face as you look back. The stretch puts the hands overhead on
  R15 (0.9 above the head centre on the default rig); R6 arms pivot just under the shoulder top, so on R6 the hands end
  beside the head, the usual R6 look.
- **Looked at by eye** from the `Watch` camera with your avatar on the mark: the look (his goggles and face turned up
  to you, you looking down at him), the lean forward of the almost-rise, the hand at his eyes, the point with your
  glance (your face turned to the camera).

### Not done yet (Phase 3)

- **The point is foreshortened from `Watch`.** It aims at you, almost along the line of sight, so it reads as "his arm
  comes forward" more than a sharp point. Phase 3 judges it with the scene running and may hold the point a little
  longer or move `Watch` a few degrees.
- The almost-rise is small (0.13 lift and the lean). The snow press sound and a little snow puff at the hands should
  sell it.
- Clip lengths add up to about 11.3 s before the possession and the title, so Phase 3 overlaps them (the next clip
  starts during the previous one's hold) to reach the 11–12 s target, or as close as reads well.
- The sequence (`TheLongWatch`), effects, sounds, captions, and the shots measured with the scene running.

## 16. Phase 3: the scene (2026-12-15, Lobby v459, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeSlothScene` (`ClassAwakening`, `ClassAwakeningConfig`).

### What was built

- **`Sequences.TheLongWatch`** in `ClassAwakening`, with the same opening, hiding, ducking, title and cleanup as the
  others.
  1. Cut to `Open` on him asleep; a breath puff.
  2. `SlothAwakeningLook`: another breath puff at `Breath`; his head comes up; at `Glint` the goggles glint (the
     camera is still on the close-up).
  3. Right after the glint the camera pulls back to `Watch` (2.2 s) and reveals you.
  4. `SlothNotToday`: at `Plant` a little snow puff at each hand and the snow thud; at `Drop` a cloth flop and a
     tired breath puff.
  5. `SlothSeeYou`: a soft swish as the hand comes to the goggles; at `Point` your `PlayerSeenReaction` starts (the
     glance over your shoulder) and the heartbeat begins; at `Line` the caption.
  6. The possession timeline below, then the title.
- **New helpers:** `oneShot` (a one-off particle burst that cleans itself up), `breathPuff`, `snowPress`,
  `goggleGlint`, `arc` (the essence along a curve instead of a straight line), `lookCues`, `notTodayCues`,
  `seeYouCues`, `slothReactionCues`, `driftEvents`. **No shared code was changed**; Sloth's code only adds.
- **Preview set `TheLongWatch`** (`SlothPreviews`): Look, NotToday, SeeYou/Seen (pair), Drift/SlothReaction (pair),
  Wait, Settled.
- **Assets:** `Sloth.Effects` (`ChestPulse`, `SlothMist`, `SlothTrail`, `Glint`, `BreathPuff`, `SnowPuff`) and
  `Sloth.Audio` (`Pad`, `Glint`, `Snow`, `Settle`, `Point`, `Dissolve`, `Wisp`, `Beat`, `Pulse`, `Title`). The one new
  sound is `Snow` (Snowball Hit Nylon Jacket 5, ProSoundEffects, **STATIC ASSET**; see the asset report). No breathing
  or other voice sounds: the breath is a visual puff only.
- **Config `CLASSES.NightOwl`:** effect names, `BreathAt` / `GlintAt` offsets, `SnowTop` 0.5, `ArcHeight` 1.4,
  `PuffLife` 2.5, the slower `FadeOut` (legs, arms, torso, head, 0.25 s apart, 0.7 s each) and the timing below.
  `Lines` is now "Saw you coming." and "Don't get up.".

### The possession timeline (seconds after `DriftAt`)

| Time | What |
| --- | --- |
| 0 | `SlothDrift` starts (his head rolls back), the camera moves to `Transfer` |
| 0.6 | caption out |
| 0.9 | legs fade in grey-blue mist, `Dissolve` (slowed) |
| 1.0 | **the arc**: his essence leaves his torso, rises 1.4 above the midpoint and comes down into your chest over 1.2 s, `Wisp` |
| 1.15 / 1.4 / 1.65 | arms, torso, then head with goggles and hood fade, each in mist |
| 1.65 | your `PlayerSlothReaction` starts |
| 2.2 | the arc lands as your `Pulse` marker fires: chest pulse, the heartbeat stops |
| 2.6 / 2.7 | his clip stops; the camera moves to `Final` |
| 3.6 | timeline ends; the title comes in 0.2 s later, just before your stretch |

### Checks (Studio Play, your avatar, the panel's Sloth pull row at the gacha counter)

Times are from the moment the scene's holder appears. Second run, after the trims:

| Moment | Time |
| --- | --- |
| Cut to `Open` | 0.56 |
| Goggle glint | 4.23 |
| `Watch` pull-back | 4.33–6.38 |
| Snow press | 5.19 |
| Point and your glance, heartbeat | 7.95 |
| Caption | 9.10 |
| Mist starts | 10.69 |
| Arc leaves him | 10.79 |
| Chest pulse (arc lands) | 12.00 |
| Title | 13.81 |
| Scene over | 17.18 |

- **Length: 16.6 s** from cut in to cut out. The first run was 17.7 s; the pull-back now starts right after the glint
  and the next clips start a little earlier, but no beat was cut. That is longer than the 11–12 s target: the slow head
  lift (71°/s at most), the almost-rise and the point are each around 2.5–3.4 s. For comparison Envy is 15.5 s and
  Gluttony 16.8 s.
- **The arc lands exactly on the pulse** in both runs (10.79 + 1.2 = 11.99, pulse at 12.00).
- **Camera:**

| Move | Time | Turn | Peak turn |
| --- | --- | --- | --- |
| Open → Watch | 2.05 s (2.2 configured) | 21° | 15°/s |
| Watch → Transfer | 1.24 s of visible motion (1.6 configured) | 7° | 7°/s |
| Transfer → Final | 1.89 s | 60° | 48°/s |

  3 moves, one direction, no cuts except in and out.
- **Previews:** all 8 routines ran on your avatar, the R15 rig and the R6 rig (24 runs), no error, nothing left in the
  workspace afterwards. `Drift` looped twice: every part came back visible after each loop and the mist bursts did not
  pile up.
- **Cleanup:** after the scene the holder is gone, the real Sloth is visible again, no puff, glint, trail or clone is
  left. Console: only the usual Studio DataStore messages.
- **Seen on screen:** the mist dissolving his legs as the arc leaves his torso, and the `Transfer` frame after he has
  gone (preview at quarter speed). Everything else is measured.
- **Caption length:** "Wake me if it's interesting." came up in the second run and was only fully on screen for about
  0.2 s before fading, so it was dropped. The two remaining lines type in 0.5–0.6 s and stay about 1.3 s.

### Not checked yet (Phases 4–5)

- The panel rows for Sloth, and the "no scene" row (it now plays his scene, so Phase 4 renames or replaces it). Done
  in §17.
- Chains with the other Sins, x10, duplicates, respawn, LEAVE, server isolation and phone text (Phase 5).
- Watching the full scene by eye: whether the glint and the snow puff read on a phone, and whether the foreshortened
  point reads from `Watch`.

## 17. Phase 4: gacha and preview panel (2026-12-15, Lobby v460, not published)

Only `ClassAwakeningAssets.AwakeningPreviewConfig` changed. Backup `ScriptBackups.2026-12-15_BeforeSlothGacha`. The
gacha code needed nothing: `FindAll` already finds a new `NightOwl` role, and `CanPlay` passes once
`Sequences.TheLongWatch` exists (Phase 3).

### Rows added

| Row | Result |
|---|---|
| PULL x1  NEW SLOTH | `{ SLOTH_NEW }` |
| PULL x10  NEW SLOTH AT #6 | Sloth at #6, Envy duplicates at #4 and #9 as filler |
| PULL x1  DUPLICATE SLOTH | `{ SLOTH_OLD }` |
| PULL x10  NEW SLOTH #2 + ENVY #7 | both Rare, so they play in batch order: Sloth, then Envy (no Envy duplicate in this one) |
| PULL x10  NEW SLOTH #2 + LUST #7 | Lust is Epic, so Lust plays first although Sloth comes earlier |
| PULL x1  NEW BANNER (NO SCENE) | `{ Kind = "Banner", Id = "Rust", New = true }`, a new result that is not a role |

- The old `OtherSin` row ("PULL x1  NEW SLOTH (NO SCENE)") is gone: every gacha role is a Sin with a scene now, so it
  became the new-banner row (key `NoScene`), as §10 proposed. It still checks that only a new class starts a scene.
- **SLOTH CLIPS:** SlothAwakeningLook, SlothNotToday, SlothSeeYou, SlothDrift (`Class = "NightOwl"`).
- **SLOTH PLAYER CLIPS:** PlayerSlothWait, PlayerSeenReaction, PlayerSlothReaction, PlayerSlothIdle, each R15 and R6.
- A check over the config: every pull row has a result list and every result list has a row (139 rows).

### Checks (Studio Play, your avatar, every row clicked in the real panel)

- **All 12 clip rows** played and finished: "Playing …" then "Done: …" for each, R15 on your avatar and R6 on the R6
  dummy. No warning or error.
- **Pull rows** (times from the click, gacha counter open):

| Row | Scenes started | Finished |
|---|---|---|
| NEW SLOTH x1 | Sloth at 3.0 s | 20.1 s |
| NEW SLOTH AT #6 | Sloth at 5.0 s | 22.1 s |
| DUPLICATE SLOTH | none | 2.1 s |
| NEW SLOTH #2 + ENVY #7 | Sloth at 5.0 s, Envy at 22.1 s | 38.2 s |
| NEW SLOTH #2 + LUST #7 | Lust at 4.9 s, Sloth at 18.7 s | 35.8 s |
| NEW BANNER (NO SCENE) | none; the result card reads "RUST · NEW", "COMMON · BANNER · NEW" | 2.0 s |

- After all six: no clone left in the workspace, console only the usual Studio DataStore messages.
- The three longest labels reach the edge of the torn-paper button art, like the existing x10 rows; the text itself
  fits the button (`TextFits` true on every row). The panel is Studio only.

### Not checked yet (Phase 5)

- The other six Sins' rows again, respawn and LEAVE during the scene, server isolation with two players, phone text.
- Watching the full scene by eye.

## 18. Phase 5: regression (2026-12-15, Studio Play, R15 avatar, Lobby v460, no changes)

Nothing in the place changed in this phase, so there is no new version or backup.

| Test | Result |
| --- | --- |
| Lust fake x1 | LustClone, holder 13.7 s (Envy §18: 13.7) |
| Wrath fake x1 | WrathClone, 12.7 s (12.6) |
| Pride fake x1 | PrideClone, 17.3 s (17.3) |
| Greed fake x1 | GreedClone, 16.4 s (16.4) |
| Gluttony fake x1 | GluttonyClone, 16.9 s (16.8) |
| Envy fake x1 | EnvyClone, 16.1 s, title ENVY #2E8A4C, THE COPYCAT, RARE CLASS ACQUIRED, NICE TRICK. MINE NOW. |
| Sloth fake x1 | SlothClone, 17.2 s, title SLOTH #788C96, THE NIGHT OWL, RARE CLASS ACQUIRED, SAW YOU COMING. |
| Sloth new / duplicate / x10 / chained with Envy and Lust / new banner | see §17 |
| Respawn 2.0 s in (close-up, he looks up) | clean |
| Respawn 5.2 s in (the snow press) | clean |
| Respawn 9.3 s in (caption up) | clean |
| Respawn 11.0 s in (his body fading, the arc in flight) | clean; no mist, trail or puff left |
| Respawn 14.0 s in (title fully on) | clean; title hidden |
| After each respawn | walked back to the keeper and pressed E: the gacha opened every time (the Envy Phase 5 camera fix holds) |
| The server during the 11.0 s run (watched every 0.25 s for 35 s) | no `ClassAwakening` folder, no clone, Sloth's 9 showcase parts unchanged; `ClassOwned_NightOwl` false and `Class` empty (fake pulls grant nothing) |
| LEAVE right after a full Sloth scene | clean; gacha closed, your own character visible (0 hidden parts) |
| Phone text | measured on the live, stylesheet-styled labels (TextBounds divided by the screen's `Fit` scale, in design pixels). The method reproduces Envy's numbers exactly (ENVY 227, LUST 225, GLUTTONY 450, THE COPYCAT 199, NICE TRICK. MINE NOW. 253). Sloth: `SLOTH` 285 of 464, `THE NIGHT OWL` 237, `SAW YOU COMING.` 202, `RARE CLASS ACQUIRED` 225. Captions "Saw you coming." 195 and "Don't get up." 151 of 600, one line each. On a compact screen the title and caption grow by their `TouchScale` (1.7 / 1.6) as a whole, so the ratios stay the same. Not run in the Device Simulator |
| Console | 0 errors from the game; only the usual Studio DataStore messages (the only errors were from my own test logger) |

"Clean" means, compared with a snapshot of the idle lobby taken before the tests: the holder is gone, the camera is
Custom and follows the new character (its Humanoid, in `Workspace`), walk speed 16, the awakening overlay and title are
hidden, the same ScreenGuis are on, the two looping ambience sounds are at 0.100 as before, none of the board's 160
parts or decals changed transparency (Sloth included), no new part on the board, no Sloth-named effect in the
workspace and no Sloth sound playing.

### Not tested

- Two real players: Studio's MCP runs one client. The server check above shows nothing of the scene reaches the
  server, which is what keeps other players out of it.
- A real x10 on the server that rolls a new Sloth (it is random; the fake pulls use the same reveal path).
- An R6 player avatar (R6 only on the preview dummy), a real phone, and the whole scene watched by eye and ear.

