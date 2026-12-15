# Sloth awakening: brief (draft for approval)

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — SLOTH: THE LONG WATCH
LOBBY CINEMATIC, SEVENTH AND LAST CLASS

Status: written 2026-12-15 by Aizu + Claude, **waiting for the owner's approval**. Facts in §2 were read in Studio
(Edit, read only; his pose was computed from the keyframes, not played on the real model). Phase 0 will measure the
rest in Play.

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
  above), angled so the row of Sins doesn't line up behind him. Phase 0 picks the side (north-east, as for Envy, or
  south-east).

Proposed shots:

- `Open`: close and low on him asleep, the breath puffs, his goggles.
- `Watch`: wide enough for both of them side-on, for the look, the almost-rise and "I see you" with the player's
  glance.
- `Transfer`: the player, with room for the slow mist and the arc.
- `Final`: the player's front three-quarters for the blink, the stretch and the title.

## 6. Animation set

Built with the PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` (new `SlothClipSpec`,
`SlothReactionSpec`, `BuildSlothClips`; reuse `ReactionRig`) into `ReplicatedStorage.ClassAwakeningAssets.NightOwl.Clips`
(folder name to match the class ID, checked in Phase 0 against how the others resolve `Assets`).

| Clip | Rig | Notes |
| --- | --- | --- |
| `SlothAwakeningLook` | R6 | from frame 0 of his showcase pose: one more breath, then the slow head lift and the long look. Markers `Breath`, `Lift`, `Glint`, `Ready` |
| `SlothNotToday` | R6 | hands plant, arms straighten, the seat lifts about an inch, hold, sink back, shoulders drop. Markers `Plant`, `Up`, `Drop` |
| `SlothSeeYou` | R6 | two fingers to the goggles, point at the player, the hand drops to his knee, then still for the line. Markers `Eyes`, `Point`, `Line` |
| `SlothDrift` | R6 | the head rolls back, he settles; a tiny last breath while he dissolves. Marker `Pulse` |
| `PlayerSlothWait` R15 / R6 | both | standing, a little puzzled, leaning in slightly to see if he's awake |
| `PlayerSeenReaction` R15 / R6 | both | a glance back over the shoulder, then back at him. Marker `Glance` |
| `PlayerSlothReaction` R15 / R6 | both | pulse, heavy blink (head droops and snaps up), a slow stretch with both arms up, settles. Markers `Pulse`, `Blink`, `Stretch`, `Settle` |
| `PlayerSlothIdle` R15 / R6 | both | loop under the title: weight back, arms loose, slow breath, a small head tilt |

12 clips, like the others. No walk loop: neither of them walks.

## 7. Stage and props

- Add `Workspace.RoleBoard.Awakening.NightOwl` (or `.Sloth`; Phase 0 checks how `Stage` is looked up) with marks
  `SlothStart` (his own spot) and `PlayerMark`, and `Cameras` (the shots in §5). No `Meet`, `Path` or `SideMark`: he
  never moves.
- Markers anchored, invisible, collision, touch and query off. Stage parts in 788C96.
- `PlayerMark` on the open snow in front of him, facing -X, at about 4–4.5 studs from his torso (2.5–3 past his feet),
  so the gap is wide enough for the slow arc to read. Phase 0 sets it with the owner's avatar.
- **Scale:** the other Sins grew to the player's size while walking. Sloth doesn't walk, so his clone is scaled once,
  under the opening fade, with his seat kept on the snow. Phase 0 checks `Model:ScaleTo` on the seated clone.
- **No props.** The breath puffs and the mist are small local emitters, made in Edit as templates in
  `NightOwl.Effects` and cloned at run time.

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
