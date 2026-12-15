# Gluttony awakening: brief (approved 2026-12-14), Phase 0 audit, Phases 1–5, possession ending

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — GLUTTONY: ONE MORE POCKET
LOBBY CINEMATIC, FIFTH CLASS

Status: written 2026-12-14 by Aizu + Claude. The owner approved it unchanged. Phase 0 audit is in §13, Phase 1 (stage,
cameras, config) in §14, Phase 2 (the 12 clips, the pouch check) in §15, Phase 3 (the scene) in §16. After Phase 3
the owner changed the ending: every Sin possesses the player, so Gluttony no longer shrinks into the pouch. He
dissolves and his essence goes into the player's chest (§17). Phase 4 (gacha and preview panel) is in §18, Phase 5 (regression) in §19. §1 and §4 G below describe the new ending.

This is the fifth class awakening. It reuses everything built for Lust, Wrath, Pride and Greed
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md)):

- the trigger, `FindAll` and chaining;
- the per-class stage and config;
- the View/camera handoff and the player proxy;
- `glide` and `standAt` for getting up, and walk routes scaled to the player (`ReferenceScale`);
- cleanup, the title card, phone scale, the preview panel and the `CanPlay` gate;
- Greed's local prop code (`makeCoin`, `coinTo`, `gripOf`), which the pouch can reuse.

Gluttony needs data, a stage, 12 clips, one pouch prop and one new sequence.

Order of the remaining Sins (one brief, approval and Phases 0–6 each): **Gluttony** (Epic), then Envy and Sloth
(Rare). The owner can change the order.

## 1. The concept

Gluttony sits on the floor with his legs out, leaning back on a backpack nearly as big as he is, a snack halfway to
his mouth. When the player binds him, he **stops mid-bite**, looks the player up and down, and grins: you look like
you could use more room. He gets up with a heave (the huge pack comes up onto his back with him), **waddles over**,
unclips a small orange **pouch** from his tool belt and **clips it onto the player's belt**, then pats it twice:
one more pocket. He steps back, pats his belly, and **possesses the player** like every other Sin: he dissolves in
warm orange puffs (limbs, then body, then head and hat), his pack on the floor dissolves with him, and his orange
essence streams into the player's chest. The pouch stays on the player's hip as his gift, and the player pats it and
settles into a sturdy, contented stance.

It should feel **warm, generous, a little greedy for comfort, and funny in a soft way**.

- Lust came from behind, playful. Wrath came straight at you. Pride circled and judged you. Greed made you an offer.
  Gluttony **kits you out**, like a big uncle who never lets you leave without packing extra.
- The pouch on the hip is the defining moment. It is his perk made physical: one more supply slot.
- It must NOT be gross or mocking: no chewing sounds, no burping, no food stuffed into the player's mouth, no eating
  the player, no jokes about his size.
- It must NOT be a generic power-up: no food rain, no beam, no halo, no screen flash.

It ties to his perk (4 supply slots instead of 3, "Fourth Pocket", "Shelf Feeder"). The pack, the tool belt and the
pouch belong to that. His lore line is "Never leaves with less than they can carry. One more pocket, and every item
still costs the same."

## 2. Existing facts (checked in Studio 2026-12-14, Lobby, Edit and Play, read only)

| What | Value |
| --- | --- |
| Internal ID | `Gluttony` (shown as GLUTTONY, "The quartermaster."), **Epic**, gacha weight 2 (the same odds as Lust) |
| Perk | 4 supply slots instead of 3 (`ExtraSlots = 1`); skills `ExtraCapacity` (primary), `FourthPocket` (a 4th-slot chance upgrade), `ShelfFeeder` (restock a shelf after a retail sale) |
| Showcase model | `Workspace.RoleBoard.Showcase.Gluttony`, R6, attribute `Sin = Gluttony` |
| Where | pivot (-69.87, -1.42, 68.72), facing +X, **on the floor** (snow floor at y 0.47), not on the bench |
| Showcase pose | `ShowcasePose`, 29 keyframes, 7 s loop, Action priority. Sitting on the floor, legs straight out and a little raised (feet at x -67.8), leaning back on his pack. Right hand up in front of his face (snacking, by the look of it), left hand low by his leg |
| Showcase animation | `137627629972168`. Do not overwrite it |
| Look | classic face (decal); **hat** on `HatAttachment`; a huge black **backpack** (`FuwaFuwaBagBlack`, 3.2 × 4 × 4) on `BodyBackAttachment`; a **mechanic's tool belt** on `WaistCenterAttachment`; shirt and pants |
| Colour | `#E8821E` orange (`GachaCounterConfig`) |
| Title tag | Epic, so `EPIC CLASS ACQUIRED` (as Lust's) |
| Name tag | `Head.NameTag` |
| Neighbours | Greed's bench seat 3.4 studs north (z 72.08), Lust's showcase standing 2.7 studs south (-70.67, 66.02), Lust's stage around z 65.4–66 |
| Other stages | Lust `RoleBoard.Awakening.Stage`, Wrath `.Wrath`, Pride `.Pride`, Greed `.Greed`. Leave all four as they are |

**R6 has no knees.** Getting up from sitting on the floor with straight legs can't be a real kneel-and-push. It will
be a rock forward with both hands on the floor while `glide` lifts him and his legs swing down under him, the same
trick as Wrath and Pride getting off the bench, only from lower. Phase 0 checks how that reads.

## 3. Trigger (strict)

- `result.Kind == "Role"`, `result.Id == "Gluttony"`, `result.New == true`.
- Same rules as before: after all tokens land, not for duplicates, visual only. No grant, no auto-equip, no new data.
- Add `Gluttony` to `ClassAwakeningConfig.CLASSES` with all animation IDs at 0, so live keeps skipping it through
  `CanPlay` until the owner publishes.
- **Batches:** already handled by `FindAll`. Gluttony and Lust are both Epic, so they play in batch order, after any
  Legendary (Wrath, Pride, Greed). No new decision needed.
- The preview panel's "no scene" check row moves from Gluttony to a Rare Sin (Envy).

## 4. Scenes (target about 13 s, like Lust)

### A — Transition

Same as before: the token settles, the UI hides, a fade, the background ducks.

- Sound: a warm, slow pad (low and round, no voices). Fallback: Greed's pad at a lower pitch.

### B — Mid-bite

1. The local clone starts from his showcase pose, the hand at his mouth.
2. He freezes mid-bite, then his eyes (head) go to the player.
3. He lowers the hand, holds up one finger ("hang on"), looks the player up and down, and grins.

### C — He gets up

1. Both hands go to the floor, a rock forward, and he heaves up. The pack comes up with him on his back.
2. A small bounce to settle the pack, a hitch of the tool belt.
3. `glide` to a `StandMark` clear of his feet, Lust's showcase and Greed's bench.

### D — The waddle

1. A slow, heavy, contented walk to the player: a little side-to-side rock, the pack swaying, the hands patting the
   belt in time.
2. A short straight path, no circling. Scaled to the player (`ReferenceScale`) like the other walks.

### E — One more pocket (the defining moment)

1. He stops at arm's length, looks at the player's belt and tuts.
2. He unclips a small orange **pouch** from his own tool belt.
3. He **clips it onto the player's right hip**, both hands, a quick tug to check it holds.
4. Two pats on the pouch. The player looks down at it, surprised, and touches it.

Paired authoring, like Lust's hug, Wrath's grab, Pride's chin lift and Greed's handshake: his hands must reach the
player's hip on the owner's avatar, default R15 and the R6 dummy, without passing into the player. A standing R6 arm
reaches about hip height naturally, so this is closer to his rest pose than Greed's handshake was.

- Fallback if the paired check can't make it clean: he holds the pouch out, the player takes it and clips it on
  themselves, and he gives it the two pats.

### F — The line

One short caption, no voice, in the same caption style:

- Primary: "Always room for one more."
- Alternatives: "Never leave empty-handed." / "Pack heavy. You'll thank me."

It should read as warm and pleased with himself. Not cold like Pride, not angry like Wrath, not sly like Greed.

### G — Transfer: he possesses the player

(Changed after Phase 3 at the owner's request: every Sin possesses the player. The first version had him shrink into
the pouch; see §17.)

1. He steps back half a pace and pats his belly once, satisfied.
2. He **dissolves** in small orange puffs, the same way Lust, Wrath, Pride and Greed fade: arms and legs first, then
   his body, then his head and hat. His pack, left on the floor, puffs and fades with him.
3. His **orange essence streams from his body into the player's chest**.
4. One short pulse in the chest, exactly as the essence arrives. The pouch stays on the player's belt. The player
   pats the pouch twice, breathes out, and settles into a sturdy stance, feet apart, a hand resting on the pouch.
5. Last beat: a small orange glint on the pouch's clasp.

Visual direction:

- Orange `#E8821E` as the base, with a little warm white for the glints.
- Low particle counts, short and controlled, in the PS1 low-poly look. The stream stays between him and the pouch.
- No food rain, no beam, no halo, no screen flash, no glowing outline.

### H — Title

1. Hold the player's stance for about 0.5 s.
2. Show the existing title card in `#E8821E`:
   - `EPIC CLASS ACQUIRED`
   - `GLUTTONY`
   - `THE QUARTERMASTER`
   - `ALWAYS ROOM FOR ONE MORE.` (alternative: `NEVER LEAVE EMPTY-HANDED.`)
3. Then cleanup and the normal summary, exactly like the others: `GLUTTONY / EPIC · CLASS · NEW`.

## 5. Camera (calm, from the start)

Greed's first camera made the owner dizzy. Gluttony starts from the limits that fixed it:

- 4 to 5 moves in all, each 1.4 s or longer, no faster than about 60°/s.
- No zoom in and straight back out. No swing to the other side of the action and back.
- The camera holds still while he gets up and while he walks.
- Every shot is checked with the owner's own avatar standing on `PlayerMark` (big hats block shots) and with the
  neighbours in place (Lust's showcase is close on the south side).

Proposed shots: `Open` (mid-bite, close), `Rise` (him getting up and the walk, same side as the pouch shot), `Pouch`
(both of them, the hip in frame), `Transfer` (the player and the pouch), `Final`.

## 6. Animation set

Built with the PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` (new `GluttonyClipSpec`,
`GluttonyReactionSpec`, `BuildGluttonyClips`; reuse `ReactionRig`) into
`ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips`.

| Clip | Rig | Notes |
| --- | --- | --- |
| `GluttonyAwakeningRise` | R6 | showcase pose → freeze mid-bite → finger up → grin → hands to the floor → heave up → pack bounce → belt hitch. Markers `Notice`, `Push`, `Up` |
| `GluttonyWaddleWalk` | R6 | slow in-place loop, side-to-side rock, hands patting the belt |
| `GluttonyPocket` | R6 | stop, look at the belt, unclip the pouch, clip it on, tug, two pats. Markers `Unclip`, `Clip`, `Line`, `Pat` |
| `GluttonyPackAway` | R6 | step back, belly pat, proud hold while he dissolves. Markers `Shrink`, `Pulse` (kept from the shrink version, not used by the scene) |
| `PlayerPocketWait` R15 / R6 | both | a little unsure, glancing at the big pack |
| `PlayerPocketReaction` R15 / R6 | both | looks down at the belt, holds still while he clips it, touches the pouch. Starts at `Unclip` |
| `PlayerGluttonyReaction` R15 / R6 | both | pulse, two pats on the pouch, a breath out, sturdy stance. Markers `Pulse`, `Settle` |
| `PlayerGluttonyIdle` R15 / R6 | both | loop under the title: feet apart, a hand on the pouch, a slow breath |

12 clips, like Lust, Wrath and Greed.

## 7. Stage and props

- Add `Workspace.RoleBoard.Awakening.Gluttony` with `Stage` (GluttonyStart, StandMark, PocketMark, PlayerMark) and
  `Cameras` (the shots in §5).
- Markers anchored, invisible, collision, touch and query off. Stage parts in E8821E.
- Proposed start: `PlayerMark` on open floor in front of him, about (-64.5, 0.47, 68.72), facing -X. Phase 0 checks
  the floor (snow at 0.47) and keeps clear of Lust's showcase and stage.
- **The pouch:** our own small prop (a block body with a flap and a buckle, leather brown with an orange strap,
  about 0.6 × 0.5 × 0.3) made in Edit as a template in `Gluttony.Effects`. No Toolbox asset needed. It starts on
  his tool belt and is welded to the proxy's right hip, on this client only. The hip attachment for R15 and R6 is
  picked in Phase 0.

## 8. Local only (same as before)

- Clone `Showcase.Gluttony` locally and hide the original on this client only.
- The pouch and the shrinking clone exist only in the local holder. The real Gluttony is untouched for everyone else.
- The player proxy clones the player's own avatar; the real character stays at the counter.
- Clean up on respawn, LEAVE, failure and anything else that ends the scene.

## 9. Sound (through the asset gate)

| Cue | Idea |
| --- | --- |
| Pad | warm, slow, low pad, no voices |
| Notice | a short paper rustle as he lowers the snack |
| Rise | a heavy cloth and strap creak as the pack comes up (Pride's `Rustle` as fallback) |
| Step | heavier, softer steps (Greed's `Step` at a lower pitch as fallback) |
| Clip | a belt buckle or clip snap |
| Pat | a soft leather pat (twice) |
| Pack | a soft stuffing whoosh, cloth into a bag |
| Heartbeat | reuse Lust's Beat |
| Pulse | reuse Lust's Pulse |
| Title | the existing reveal boom |

Only Roblox, APM or ProSoundEffects library sounds that load, gated and recorded in `ASSET_SECURITY_REPORT.md`.
Never invent IDs. No voice, no chewing, no burp.

## 10. Preview panel

Add a **GLUTTONY** section to `AwakeningPreviewConfig`:

- Fake pulls: new x1, x10, duplicate, a Gluttony + Lust x10 (both Epic) and a Greed + Gluttony x10 (Legendary
  first).
- The "no scene" check row moves from Gluttony to Envy (Rare).
- Every Gluttony clip and player clip, R15 and R6.

## 11. Phases

0. **Audit:** his model and floor pose (hands, belt, pack), what getting up from the floor looks like on R6, the
   floor and neighbours around the route, the hip reach on R15 and R6, `Model:ScaleTo` on his clone, existing
   sounds.
1. **Stage:** markers, calm cameras (checked with the owner's avatar on the mark), config entry.
2. **Animations:** the 12 clips, with the pouch clip checked numerically on the owner's avatar, default R15 and the
   R6 dummy (hand to hip distance, overlap, faces apart).
3. **Sequence:** the new sequence, the pouch prop and its hand-off, the shrink, effects and sounds, with the camera
   measured (moves, degrees, peak speed).
4. **Gacha and preview panel.**
5. **Regression:** Lust, Wrath, Pride and Greed unchanged; Gluttony new / duplicate / x10; chained with the others;
   respawn, LEAVE, server isolation, phone.
6. **Docs:** `GLUTTONY_AWAKENING_HANDOFF.md`, PROGRESS, README, final report in Indonesian.

Same rules: never publish, no code comments, instances made in Edit, tunables in config, back up before edits, and
don't claim untested things.

## 12. Alternatives (if the owner prefers another direction)

- **The share:** instead of the pouch, he breaks his snack in half and offers the player a piece; the player takes
  it and it turns to orange light in their hand. Warmer and simpler, but it ties less to his perk and puts food in
  the defining moment.
- **Seated:** he never gets up. He waves the player over, clips the pouch on from the floor, and packs himself away
  where he sits. About 10 s, cheapest, and avoids the R6 floor rise, but there's no walk and it's less of a scene
  than the others.

## 13. Phase 0 audit (2026-12-14, Lobby, Edit and Play, read only)

Nothing in the place was changed. The measuring steps made temporary copies (a Gluttony clone, frozen snapshots of
Lust's idle, the preview rigs and a copy of your avatar) on the Play client only and removed them in the same session.

### Gluttony showcase model

- `Workspace.RoleBoard.Showcase.Gluttony`, R6 with standard Motor6D joints, HipHeight 0, `Animator` present, name
  display off. Only `HumanoidRootPart` is anchored, at (-69.87, 1.58, 68.72), facing +X. Only the Torso has CanCollide
  on. No scripts anywhere in the model.
- The pivot is at y -1.42 and the floor at y 0.007, so standing up **lifts** the clone 1.42 (Wrath, Pride and Greed
  drop 0.5 off the bench). `glide` tweens the pivot, so the direction doesn't matter.
- Three accessories, each a Part with a FileMesh, welded to its body part, none with scripts:

| Accessory | On | Attachment | Size | Notes |
| --- | --- | --- | --- | --- |
| `Hat` | Head | `HatAttachment` | 1.5 × 2.0 × 1.5 | |
| `FuwaFuwaBagBlack` | Torso | `BodyBackAttachment` | 3.2 wide × 4.0 tall × 4.0 deep | the pack. Standing, it reaches 3.3 behind him and 1.6 to each side |
| `Mechanic's Tool Belt` | Torso | `WaistCenterAttachment` | 2.4 × 1.2 × 1.3 | sticks out 0.77 in front of his torso centre |

- The face is the classic decal (7076096). `Head.NameTag` is a BillboardGui (Title "GLUTTONY" E8821E, Tagline
  "The quartermaster." A3A19C), 1.7 above the head.
- Both arms have `RightGripAttachment` / `LeftGripAttachment`, so Greed's `gripOf` works for the pouch.

### Showcase pose

`ShowcasePose`: 29 keyframes, 7 s loop, priority Action, Cubic / CubicV2 / Linear easing, no markers. Sampled in Play
(the real track, `137627629972168`):

- sitting on the floor, legs straight out and tilted up 15° (feet at x -67.8), torso leaning **back** 8° on the pack,
  head tilted up 11–14°;
- **the right hand is up beside his face**, at head height, about 0.8 forward and 0.8 to his right (1.15 from the
  mouth). Between 2.1 and 3.6 s it drops to his side by his hip, then comes back up. It reads as holding a snack up,
  not eating it: a straight R6 arm can't reach his own mouth anyway;
- the left hand rests low by his left leg the whole time;
- the head turns a little to his right while the hand is down.

So the brief's "mid-bite" becomes **"the snack halfway up"**: he freezes with the hand up by his face, then lowers
it. The first frame of the rise clip must match this pose exactly.

### The floor and the neighbours

- Raycast grid x -72..-58, z 62..76 (colliding parts only): the floor is flat at y 0.007 everywhere except the bench
  (Greed's bench frame from about z 71). The snow layer (y 0.47) is visual only; everyone's feet sit in it, as in the
  other scenes.
- Boxes over their whole idle loops: Lust's showcase (standing south of him) reaches up to z 68.28 at x -71.86..
  -69.48. Greed's arms reach down to z 69.91. Behind Gluttony that leaves a gap only **1.6 wide**.
- **The pack is the problem.** Standing anywhere near his seat, the pack (3.2 wide, 3.3 deep behind him) runs into
  Lust's showcase (box test over 8 frames of her idle). Moving north runs into Greed and the bench instead. With the
  pack on his back he would have to stand at x -66 or further forward on your avatar (x -65 at the largest size): a
  4–5 stud slide while getting up. The seated pack already touches Lust's box in the showcase as it is today.
- **Without the pack**, standing at **(-68.5, 68.72)** is clear at every player size (0.95, 1.159 and 1.4). That is
  between his hips and his feet, which is where someone sitting with legs out naturally stands up.

**Change to the brief:** he wriggles out of the straps and **leaves the pack on the floor** where it is, gives it a
pat, and gets up. The pack is unwelded and anchored in place on this client only (tested: it stays put). It comes back
at the end: **the pack is the last thing pulled into the pouch**, which makes the "always room for one more" joke land
harder. This also keeps the 4-stud pack out of the walk and the pouch beat.

### The pouch reach

Solved with Gluttony's real R6 joint chain (straight arm, grip 1.58 × scale from the shoulder joint, shoulders at
3.5 × scale) against three real bodies standing on a mark at (-63.5, 68.72) facing -X: **your avatar** (copied in
Play, Gluttony at 1.159), the panel's **R15 rig** (1.042) and **R6 rig** (0.95). Body clearance is a box test of his
torso, head, hat, tool belt, legs and both arms against every part and accessory of the player.

- **On the side of the hip: no.** That is exactly where the player's own hanging arm is, and a straight R6 arm only
  gets down to belt height when it's almost hanging, so he'd be pressed against the player. 0 clean poses on any body.
- **On the front-right of the belt: yes.** The pouch point is found by a raycast onto the player's front surface
  (your avatar wears a coat-like body accessory 0.82 in front of centre, so it goes on the coat). Clean poses:

| Player | Pouch height | Gluttony stands (in front / to the player's right) | His arm | Lean | Heads apart |
| --- | --- | --- | --- | --- | --- |
| Your R15 avatar | 2.48 | 2.1 / 1.7 | 32° forward, 15° in | 0° (10° and 30° also clean) | 2.62 |
| Default R15 | 2.34 | 1.5 / 2.1 | 34° forward | 0° (10° also clean) | 2.61 |
| R6 dummy | 2.25 | 1.6 / 1.9 | 42° forward | 0° (10° also clean) | 2.52 |

- **Two hands don't reach.** His left hand falls 0.8–1.2 short of the pouch. **Change to the brief:** the right hand
  clips it on and tugs; the left hand stays on his own tool belt (where the pouch came from); then two pats with the
  right hand.
- The offset to the player's right is the same as Greed's handshake side, so `PocketMark` works like `DealMark`. Your
  avatar's coat pushes him 0.5 further out than the default rig, so Phase 1–2 decide between a `ReferenceScale` mark
  and placing him from the raycast pouch point at run time.

### The shrink

Tested on a moving copy of him (showcase animation playing):

- `Model:ScaleTo` from 1 to 0.03 in 60 steps: works, **0.14 ms per call**, the hat and tool belt stay welded and
  scale with him (their mesh scales follow), and the animation keeps playing. Down to 0.001 also works.
- The detached pack in its own model: `ScaleTo` works too (0.005 ms per call), mesh scale and part size both follow.
- So the shrink is one `ScaleTo` per frame for about 1 s plus a `PivotTo` toward the pouch: cheap enough for phones.
  The orange-dust fallback isn't needed.

### Proposed marks (confirmed in Phase 1)

| Mark | Position (floor) | Notes |
| --- | --- | --- |
| `GluttonyStart` | his showcase pivot (-69.87, 68.72) | seated |
| `PackMark` | the pack's seated position | reference only; the pack stays there |
| `StandMark` | about (-68.5, 68.72) | clear without the pack at every size |
| `PocketMark` | about 1.5–2.1 in front of the player and 1.7–2.1 to their right, facing +X | `ReferenceScale` or computed from the pouch point |
| `PlayerMark` | about (-63.5, 68.72), facing -X | open floor, 7 studs clear of Lust's showcase |

- The walk from `StandMark` to `PocketMark` is about 3.5 studs: a few slow waddle steps.
- **Length estimate:** fade in 1 + snack and notice 1.5 + getting up 1.5 + walk 2.2 + pouch 3.5 + shrink 2 + title
  3 ≈ **14.7 s**, against the 13 s target and Lust's 13.7. Phase 3 tightens the pouch beat and the walk.

### What the shared code already covers

- **Reusable as it is:** `prepare`, `route` with `ReferenceScale`, `glide` and `standAt` (now upward), `walk`, `say`,
  `heartbeat` / `calm`, `chestPulse`, `glint`, `setEmitters`, the title, cleanup, `FindAll`, `Hold`, `Release`,
  `PreviewSets`, `CanPlay`.
- **From Greed:** `gripOf`, `handOf`, and the coin's template-and-weld pattern (`makeCoin`, `coinTo`) for the pouch;
  `glassBurst` with `Entry.Burst` if the shrink gets a small orange puff.
- **New for Gluttony:** the pouch template in `Gluttony.Effects`; a helper that finds the pouch point on the proxy
  (raycast onto the front-right of the belt) and welds the pouch there; leaving the pack (unweld, anchor); the shrink
  (`ScaleTo` + `PivotTo` toward the pouch, the pack last); the pouch bulge (a quick scale pulse on the pouch);
  `Sequences` entry and `GluttonyPreviews`; the config entry `CLASSES.Gluttony` with `Stage` "Gluttony".
- **Preview panel:** the "no scene" row moves from Gluttony to Envy (Rare).
- **The gacha:** nothing class-specific, no change.

### Sounds

- **Reusable, already gated:**
  - `Lust.Grab` / `Pride.Rustle` (Cloth Rustle 5): wriggling out of the straps and getting up;
  - `Wrath.Grab` (Body Grabs 8): the clip tug;
  - `Greed.Catch` (Keys Handling Small Ring With Metal Clinks Grab 3): a fallback for the buckle;
  - `Lust.Drone` (AIR DRONE 02, APM) and `Pride.Pad` (Deep Ticking Bassy Hum 2): pad fallbacks, slowed;
  - Step (the snow stomp, lower for his weight), Beat, Pulse, Wisp, Shimmer, Title.
- **To find and gate in Phase 3:** a warm Pad; Notice (a short paper or wrapper rustle); Clip (a buckle or clip snap);
  Pat (a soft leather pat); Pack (a soft stuffing whoosh, cloth into a bag).

### Risks for later phases

- **Getting up with no knees:** a rock forward, hands to the floor, and a 1.42 lift while the legs swing down. It has
  to read as a heave, not a float. Phase 2 checks the legs never go through the floor.
- **The pouch on coats and big accessories:** the raycast puts it on the outer surface, but a long coat or a skirt
  can still hide it. The pouch is sized to read at the `Pouch` shot on a phone.
- **His right arm across the player's body:** clean in the box test at 15° inward on your avatar. Phase 2 checks it
  through the whole clip.
- **Length:** about 14.7 s before tightening.

## 14. Phase 1: stage, cameras, config (2026-12-14, Lobby v423, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyAwakening` (`ClassAwakeningConfig`).

### Stage

`Workspace.RoleBoard.Awakening.Gluttony`, built from Greed's markers (anchored, invisible, collision, touch and query
off). Marks sit at y 0.14 like Greed's, so `floorOf` gives y 0.04 on the 0.007 floor.

| Mark | Position | Facing | Notes |
| --- | --- | --- | --- |
| `Stage.GluttonyStart` | (-69.87, 68.72) | +X | his seated pivot |
| `Stage.PackMark` | (-71.13, 68.71) | +X | the pack's centre in his seated pose (sampled from the showcase animation). Reference only: the pack is anchored where it is |
| `Stage.StandMark` | (-68.50, 68.72) | +X | clear without the pack at every size (§13) |
| `Stage.PocketMark` | (-65.60, 67.02) | +X | 2.1 in front of the player and 1.7 to their right, `ReferenceScale` 1.159 (your avatar) |
| `Stage.PlayerMark` | (-63.50, 68.72) | -X | open floor |

`PocketMark` scales with the Sin like Greed's `DealMark`. Scaled down, it lands at 1.9 / 1.5 for a default R15 and
1.7 / 1.4 for R6, which is closer than the clean poses found in §13 (1.5 / 2.1 and 1.6 / 1.9). Phase 2 runs the
paired box test at the scaled spot on all three bodies and, if it isn't clean, places him from the raycast pouch
point at run time instead.

### Cameras (calm from the start)

All five sit on the south side of the line between him and the player and turn one way only (south-east → south →
south-south-west → south-west), so the camera never crosses the action or swings back. The pouch is on the front-right
of the player's belt, which faces the camera from `Pouch` on.

| Shot | Position | Looks at | FOV | Frames |
| --- | --- | --- | --- | --- |
| `Open` (start, cut) | (-64.4, 2.9, 66.2) | (-69.7, 2.0, 69.0) | 38 | him seated, snack hand up, close. The player is out of frame; Lust's showcase is trimmed at the right edge |
| `Rise` | (-60.2, 4.1, 61.0) | (-66.3, 3.0, 68.0) | 46 | the player on the left, him getting up at `StandMark` and his whole walk |
| `Pouch` | (-63.9, 4.0, 60.8) | (-64.5, 3.2, 67.9) | 48 | both in profile, heads and belts in frame |
| `Transfer` | (-64.9, 4.0, 60.8) | (-64.0, 3.2, 68.3) | 42 | the player and the pouch; he's in the foreground while he shrinks |
| `Final` | (-66.7, 2.7, 63.9) | (-63.5, 3.6, 68.6) | 50 | the player from the front-right, slightly low, the whole head and hat in frame |

Moves (config `CLASSES.Gluttony.Camera`), measured from the markers:

| Move | Time | Turn | Peak turn speed | Travel | Peak travel speed |
| --- | --- | --- | --- | --- | --- |
| Open → Rise | 1.8 s | 21° | 19°/s | 6.8 | 5.9 studs/s |
| Rise → Pouch | 1.4 s | 36° | 41°/s | 3.7 | 4.2 studs/s |
| Pouch → Transfer | 1.5 s | 12° | 12°/s | 1.0 | 1.0 studs/s |
| Transfer → Final | 1.6 s | 31° | 31°/s | 3.8 | 3.7 studs/s |

4 moves, 100° in all (Greed's calm version: 139°, peak 60°/s), all Sine InOut and 1.4 s or longer. The framing tightens
steadily (7.9 → 6.4 → 5.8 → 5.4 studs of height in view at the subject, Rise to Final), so there's no zoom in and back out.

**How the shots were checked:** in Edit, with your own avatar (built from your avatar description, R15) standing on
`PlayerMark`, Gluttony's showcase animation stepped to his seated pose, and a standing copy of him at your scale (1.159)
on `StandMark` and `PocketMark`. `screen_capture` crops about 28% off the real frame, so the captures used a wider FOV
to match the real one. Every temporary object was removed. Not yet checked in a real Play run; Phase 3 measures the
moves again in Play with the scene running.

### Config

`ClassAwakeningConfig.CLASSES.Gluttony`:

- `Sequence = "OneMorePocket"` (not written yet, so `CanPlay("Gluttony")` stays false even in Studio, and live keeps
  skipping him), `Assets = "Gluttony"`, `Showcase = "Gluttony"`, `Stage = "Gluttony"`, colour E8821E.
- `Marks`: Player `PlayerMark`, Meet `PocketMark`, Stand `StandMark`, Pack `PackMark`.
- `Copy`: EPIC CLASS ACQUIRED / GLUTTONY / THE QUARTERMASTER / ALWAYS ROOM FOR ONE MORE. `Lines`: the three captions
  from §4 F.
- `Animations`: all 12 at 0. `Clips`: Rise, Walk, Pocket, PackAway on him; Wait, PocketReaction, GluttonyReaction,
  Sturdy on the player proxy (R15 and R6).
- `WalkSpeed` 2.4, `WalkTurn` 8, `RiseMove` 0.8 s (a 1.42 lift instead of the bench drop), `Pack`
  `FuwaFuwaBagBlack`, `Pouch` `Pouch`.
- `Timing` and `Sounds` follow Greed's shape as starting values; Phase 3 sets them from the clips.

### Checks

- The config loads; every mark and camera it names exists; every clip maps to an animation slot (12).
- Play: his showcase still plays its loop (seated, track 137627629972168); `CanPlay` is true for Lust, Wrath, Pride
  and Greed in Studio and false for Gluttony. Console: only the usual Studio DataStore errors.

### A slip, fixed

Stepping his showcase animation in Edit on the real model left his limbs posed in the saved place (the other
showcases are saved in rest pose), and the joints kept a cached pose that re-enabling them brought back. Fixed by
replacing his six Motor6Ds with fresh copies (same names, parts, C0 and C1) and placing each part from its joint. His
pivot and bounding box now match the Phase 0 numbers to four decimals (centre -71.1426, 1.5960, 68.7165; size 4.0000 ×
6.0320 × 4.0946), and the showcase plays normally in Play. Later phases pose copies only, never the real model.

## 15. Phase 2: the 12 clips and the pouch check (2026-12-14, Lobby v427, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyClips` (`ClassAwakeningConfig`).

### Authoring

New in `ServerStorage.ClassAwakeningAuthoring` (same PoseBuilder pipeline as the other Sins):

- `GluttonyClipSpec`: his 4 clips on his own R6 joints. The rise starts from frame 0 of his `ShowcasePose` (the seated
  pose), and `Reach` records the solved pouch pose.
- `GluttonyReactionSpec`: the 4 player clips through `ReactionRig`, built for R15 and R6.
- `BuildGluttonyClips`: builds all 12 into `ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips` (new folder with
  empty `Effects` and `Audio` for Phase 3).

| Clip | Length | Markers | What happens |
| --- | --- | --- | --- |
| `GluttonyAwakeningRise` | 3.95 s | Notice 0.6, Unstrap 2.05, PackPat 2.42, Push 2.6, Up 3.55 | freezes with the snack up, lowers it, "hang on" hand, looks you up and down, grins; rolls his shoulders out of the straps, pats the pack behind him, both hands to the floor, rises (legs swing down while `glide` lifts him), hitches his belt |
| `GluttonyWaddleWalk` | 1.1 s loop | — | slow steps, side-to-side rock, both hands patting the belt in time |
| `GluttonyPocket` | 3.7 s | Unclip 1.0, Clip 1.8, Line 2.45, Pat 2.82, Pat 3.09, Release 3.4 | looks at your belt, tuts, unclips the pouch from his own belt (right hand), holds it by his belly, clips it on, tug, line, two pats, lets go and steps back a little. His left hand stays on his own belt |
| `GluttonyPackAway` | 2.4 s | Shrink 1.05, Pulse 2.1 | half a step back, a belly pat, then a proud hold while he shrinks |
| `PlayerPocketWait` R15/R6 | 3.6 s loop | — | unsure; glances at him and at the big pack |
| `PlayerPocketReaction` R15/R6 | 2.9 s | Clip 0.8, Line 1.45, Touch 2.5 | starts at his `Unclip`; looks down at the belt, lifts the right arm out of his way, looks up at the line, watches the pats, rests a hand on the pouch |
| `PlayerGluttonyReaction` R15/R6 | 2.6 s | Pulse 0.55, Settle 2.35 | the pulse jolt, two pats on the pouch, a breath out, sturdy stance with a hand on the pouch |
| `PlayerGluttonyIdle` R15/R6 | 3.2 s loop | — | under the title: hand on the pouch, slow breath, a small pat |

### Placement: from the pouch, not from `PocketMark`

The scaled `PocketMark` couldn't serve all three bodies: your coat puts the pouch 1.05 in front of you, a plain R15 or
R6 body 0.5. So Phase 3 places him at run time:

1. Raycast the proxy at belt height (R15 `LowerTorso`; R6 torso centre − 0.75), in line with the right leg, from 4 studs
   in front, onto the first surface (coat or body).
2. The pouch sits 0.15 out from that surface. His hand aims 0.45 out (it lands on the pouch's front face).
3. He faces +X like `PocketMark`, his torso placed so the aim point is at `Reach` × his scale in torso space
   (1.035 right, −0.88 down, 0.776 forward), feet on the floor.

These numbers are now in config: `CLASSES.Gluttony.Pocket` (`Reach`, `HandOut` 0.45, `Depth` 0.15, `BeltDropR6`
0.75, `Probe` 4). `PocketMark` stays as the walk target and the reference.

Where he ends up: your avatar 2.39 in front of you and 1.70 to your right; a default R15 1.76 / 1.58; R6 1.69 / 1.48.

### Checks (Studio Play, frozen poses sampled every 0.1 s, temporary copies only)

- **The pouch reach** (his right hand's end to the aim point), clip / pat / pat:

| Body | Clip | Pats | Worst box overlap with the player in the whole clip | Heads apart (closest) |
| --- | --- | --- | --- | --- |
| Your avatar (1.159) | 0.04 | 0.05, 0.04 | 0.18: his hat box against your fedora box | 2.71 |
| Default R15 (1.042) | 0.06 | 0.05, 0.06 | 0.14: his arm on your hip as he winds up a pat | 2.16 |
| R6 dummy (0.95) | 0.11 | 0.11, 0.11 | 0.10: his arm on your torso, same moment | 2.10 |

  The box test uses the bounding boxes of the meshes (your fedora's box includes the antlers), so these are upper
  bounds. The second half of `GluttonyPackAway` (the shrink) was also clean against every body.
- **Getting up:** sampled with `glide` running from `Push` over `RiseMove` (0.8 s, Sine InOut) from his seat to
  `StandMark`. The lowest corner of any limb is −0.02, under the 0.47 snow surface like everyone's feet. The first
  version dipped to −0.18 because the legs swung down ahead of the lift; the swing now finishes after the lift.
- **Walk** (scale 1): leg corners between −0.15 and +0.02 (in the snow). **Pack away:** lowest +0.02.
- **Player feet:** lowest corner 0.01–0.04 across all 4 player clips on all three bodies.
- **The player's hand on the pouch:** R6 arm tip 0.08 from the pouch. R15 hand centre 0.44 (default) and 0.62 (your
  avatar, against the coat). Your coat puts the pouch 0.55 further out than on a plain body, so one pose can't hit
  both exactly. It reads as a hand resting on the pouch (the hand sits on its top and side).
- One look in Play from the `Pouch` camera, your avatar with his hand on an orange stand-in at the clip moment: the
  pouch reads at the front-right of your belt and your right arm is out of his way.

### Changed during the checks

- The first pouch pose leaned 8° in and turned toward you: his beanie ran into your fedora (heads 1.8–2.1 apart).
  Now he stands straight with the arm solved for the reach (29° forward, 17° in) and looks down at a smaller angle.
- Lifting the pouch now brings it to his own belly, and the pat wind-up is smaller with a slight lean back. Before,
  both pushed his arm 0.2–0.6 into a plain body.
- After the release he steps back 0.2 (0.35 in `PackAway`), so your hand doesn't catch his tool belt.

### How the solves were found

- His reach is solved analytically from his R6 joints.
- Your hand pose was solved by playing one-frame test clips through the Animator on your avatar and the default R15.
  Setting the joints by hand gave different answers, about 0.3 studs off, because those rigs use AnimationConstraint
  joints.

### Not done yet

- The pouch prop itself, the welds, the shrink and the pack (Phase 3).
- Measuring the cameras in a running scene (Phase 3).
- Your hand pose on very wide coats or skirts. The raycast puts the pouch on the outside, but the hand may hover in
  front of it.

## 16. Phase 3: the scene (2026-12-14, Lobby v431, not published)

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyScene` (`ClassAwakening`, `ClassAwakeningConfig`).

### What was built

- **`LobbyClient.ClassAwakening`**:
  - `Sequences.OneMorePocket`, the scene itself.
  - `GluttonyPreviews` and `PreviewSets.OneMorePocket`, for the panel's clip rows in Phase 4.
  - **Pouch helpers:** `pouchSpot` / `pocketAt` (the belt raycast and his stand point), `makePouch`, `pouchTo`,
    `pouchInHand`, `pouchOnPlayer` (slides from his hand to your belt in 0.15 s), `pouchAway`.
  - **Pack helpers:** `leavePack` (unwelds and anchors the pack where it is, in a holder model) and `packHome`.
  - **Effects:** `shrinkInto` (`ScaleTo` + `PivotTo` toward the pouch every frame), `streak` (the orange trail),
    `bulge` (pouch scale pulse, glow and puff), `claspGlint`.
  - **Cues:** `riseCues`, `pocketCues`, `reactionCues`, `packEvents`.
  - **Small additions:** `play` and `holdEnd` (holds your clip on its last frame, so you don't drop to rest pose
    between clips). `reset` now also returns the pouch and the pack, for the preview loop.
- **`ClassAwakeningConfig.CLASSES.Gluttony`**:
  - `Timing` set from the clips.
  - `Pocket` gains `Drop` 0.1 and `Slide` 0.15.
  - New `Bulge` (×1.35, 0.12 s up and 0.3 s down) and `Shrink` (to 2%, Sine InOut).
- **`Gluttony.Audio`:** 12 sounds, 4 of them new from ProSoundEffects (Notice, Pat, Clip, Pack). The 4 new ones are
  recorded in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md) as STATIC ASSET. Pad: Greed's pad slowed to 0.8 (the
  only library pad was choral, so it counts as voices).
- **`Gluttony.Effects`:**
  - `ChestPulse`, `Glint`, `PackTrail`, `PackPuff`: orange copies of our Greed templates.
  - `Pouch`: our own 5-part leather pouch with an orange strap, a brass buckle, a `Clasp` attachment and a `Glow` light.
- `GluttonyReactionSpec`: two `Pat` markers on your reaction pats.
- `GluttonyClipSpec`: during the pouch beat his left hand now rests on his hip, not his belly. On his belly, it hid the
  pouch from the `Pouch` camera.

### The scene, in order (times from the scene start, measured in Play)

| Time | What happens |
| --- | --- |
| 0 | Pad in, fade, cut to `Open`; he plays his showcase loop |
| 1.8 | The snack comes down (`Notice`, wrapper rustle) |
| 3.2 | He shrugs out of the straps (`Rustle`). The pack stays on the floor where it is, then he gives it a pat |
| 3.9 | `Push`: the camera moves to `Rise` (1.8 s) and `glide` lifts him onto `StandMark` |
| 5.2 | The waddle (low-pitched snow steps). He grows to your scale on the way to the stand point from the belt raycast |
| 6.6 | `Pocket` starts; the camera moves to `Pouch` (1.4 s) |
| 7.4 | `Unclip`: the pouch appears in his right hand (buckle unclick) and you look down |
| 8.2 | `Clip`: the pouch slides onto the front-right of your belt (buckle click); heartbeat starts |
| ~8.9 | The caption, one of the three lines |
| ~9.2, ~9.5 | Two pats (cloth flap) |
| ~9.8 | `Release`: the camera moves to `Transfer` (1.5 s) |
| 10.9 | He shrinks into the pouch with an orange streak (`Pack` whoosh); half size at 11.4 |
| 11.6 | The pack flies in from the seat and shrinks into the pouch, last |
| 12.4 | The pouch bulges and glows; you start the reaction; an orange glow runs from the pouch to your chest (`Wisp`) |
| 13.0 | Chest pulse (`Pulse`), heartbeat stops; your two pats on the pouch; the camera moves to `Final` (1.6 s) |
| 13.2 | Glint on the pouch clasp |
| 13.7 | Title `EPIC CLASS ACQUIRED / GLUTTONY / THE QUARTERMASTER / ALWAYS ROOM FOR ONE MORE.`, you in the sturdy idle |
| 17.3 | Fade out and cleanup; back to the summary (`GLUTTONY · NEW`) |

**Length:** 17.3 s from setup to cleanup on your avatar, measured the same way as Greed's 16.4 s. That's longer than
the brief's 13 s target: getting up from the floor and the pouch beat each take about a second more than Greed's
bench rise and handshake. A first run was 18.0 s; moving the `Final` camera move and the clasp glint earlier saved
0.7 s.

### Checks (Studio Play, the panel's "PULL x1 NEW GLUTTONY" row, three full runs)

- **The camera** (recorded every frame):
  - 4 moves (`Rise`, `Pouch`, `Transfer`, `Final`), 100.4° in all;
  - peak 41°/s, peak travel 6.0 studs/s (the `Open` → `Rise` pull-back), each move 1.4 s or longer;
  - no zoom in and out, no swing back.
- **His position:** he stopped 2.39 in front of you and 1.70 to your right, as in Phase 2. After the clip his hand is
  0.36 from the pouch centre, which puts it on the pouch's front face.
- **The shrink:** him to 2% in 0.9 s (half size 0.5 s in), the pack to 2% in 0.75 s, both ending inside the pouch.
  He and the pack are hidden at the end.
- **What the captures show:**
  - **Open:** him seated with the snack.
  - **Rise:** standing at `StandMark` with the pack left behind on the floor.
  - **Pouch:** him reaching to the pouch at your belt. With the hip pose, the pouch is visible between you.
  - **Transfer** (a 0.1× and 0.2× preview of the pack-away): the pouch on your belt, him gone, then the pack flying in.
  - **After the reaction:** your hand on the pouch.
- **Console:** no errors from the scene in any run; only the usual Studio DataStore messages.
- **Leaving:** the holder is removed and you're back at the summary; the showcase Gluttony and his pack are untouched
  (all of this happens on a local copy).

### Not checked yet (Phase 4–5)

- The panel's Gluttony clip rows and fake pulls, and the "no scene" row moving to Envy.
- Lust, Wrath, Pride and Greed after the shared-code changes.
- Respawn or LEAVE mid-scene, the real server x10, and phone text.
- A frame-by-frame look at the streak and the bulge. The captures are slower than these effects; only their timing and
  the end state were checked.

## 17. The possession ending (2026-12-14, Lobby v433, not published)

After Phase 3 the owner asked for the same rule as the other four: **every Sin possesses the player**. In v431
Gluttony shrank into the pouch instead. The ending is now a possession; everything before it (the rise, the walk,
the pouch on your belt) is unchanged.

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyPossession` (`ClassAwakening`, `ClassAwakeningConfig`).

### What changed

- **`ClassAwakeningConfig.CLASSES.Gluttony`:**
  - Removed `Bulge` and `Shrink`.
  - Added `Burst = "PackPuff"`, `PackFade` (0.6 s) and `FadeOut` with Greed's three groups (limbs at 1.0, torso at
    1.2, head and accessories at 1.45).
  - `Timing`: removed `ShrinkAt`, `ShrinkTime`, `PackAt`, `PackTime`, `BulgeAt`, `GlowAt`. Added `PatAt` 0.85,
    `PackFadeAt` 1.0, `TrailAt` 1.1, `Gone` 2.0. Changed `TrailRun` to 0.6, `ReactionAt` to 1.15, `FinalAt` to 2.2
    and `ClaspAt` to 2.9.
- **`LobbyClient.ClassAwakening`:**
  - `packEvents` rewritten. He steps back and pats his belly (`Pat`). His limbs, body and head fade in turn, each
    with an orange puff. The pack on the floor puffs and fades (`Pack` sound). The essence streak runs from his torso
    to your chest (`Wisp`), and your reaction's `Pulse` lands as it arrives. Then `Final`, then the clasp glint on
    the pouch.
  - Removed `shrinkInto` and `bulge`. Added `fadeAway`, which saves each part's transparency before fading it, and
    `unfade`, which puts them back and clears the puffs. Also added `puff`. `reset` calls `unfade`, so the preview
    loop starts each run with him and the pack solid.
- **`Gluttony.Effects.Pouch`:** removed the unused `Glow` light and its `BulgeScale` and `GlowBrightness`
  attributes.
- Clips are unchanged. `GluttonyPackAway` already has the step back, the belly pat and a proud hold; the dissolve
  plays over the hold.

### The new ending, in order (times from the scene start, measured in Play)

| Time | What happens |
| --- | --- |
| ~9.8 | `Release`: the camera moves to `Transfer` (1.5 s), as before |
| 9.8–10.7 | He steps back and pats his belly (`Pat`) |
| 10.8 | His arms and legs start to fade with orange puffs; his pack on the floor puffs and fades (`Pack`) |
| 10.9 | The orange essence leaves his torso for your chest (`Wisp`); you start the reaction |
| 11.0 / 11.2 | His body, then his head and hat, fade with puffs |
| 11.4 | The pack is gone |
| 11.5 | The essence reaches your chest: chest pulse (`Pulse`), heartbeat stops. He is fully gone by 11.7 |
| 12.0 | The camera moves to `Final` (1.6 s); your pats on the pouch |
| 12.7 | Glint on the pouch clasp |
| ~13.2 | Title, you in the sturdy idle |
| 16.8 | Fade out and cleanup |

**Length:** 16.8 s (was 17.3 s).

### Checks (Studio Play)

- **Full run** through the panel's "PULL x1 NEW GLUTTONY" row, recorded every frame:
  - Events in the order above. The essence arrives at 11.51 and the chest pulse fires at 11.53.
  - Camera: 4 moves, 100.6° in all, peak 41°/s. No zoom in and out, no swing back.
  - Console: no errors, only the usual Studio DataStore messages.
- **Preview loop** of the pack-away (`Loop = true`, two loops): in each loop his torso goes solid → fading → gone,
  and the pack handle 0 → 1. After `reset` he, his hat and the pack are back at 0 transparency, and the puffs are
  removed. Cancel removes the holder.
- **Not seen yet:** frames of the dissolve. Studio's 3D view rendered black in every capture this session (Edit and
  Play; only the UI showed), so only timing and transparency were checked. The owner should watch one run.

## 18. Phase 4: gacha and preview panel (2026-12-14, Lobby v435, not published)

No gacha or batch code changed. Gluttony goes through the batch system built for Wrath (`FindAll`, `Play` with
`Hold`, `Release`, `GachaScreen.awaken`), like Greed.

Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyGacha` (`AwakeningPreviewConfig`).

### What changed

- **`AwakeningPreviewConfig`:**
  - New constants `GLUTTONY_NEW`, `GLUTTONY_DUPLICATE` and `ENVY_NEW`.
  - Five Gluttony pull rows. The "no scene" row now pulls a new Envy (Rare), because Gluttony has a scene.
  - GLUTTONY CLIPS (4 rows) and GLUTTONY PLAYER CLIPS (8 rows, R15 and R6).
- **`LobbyClient.ClassAwakening`, `pocketCues`:** the `Line` caption now runs only when there is an overlay
  (`if line and scene.Overlay`), the same guard the pack-away uses for `unsay`. Without it, the clip previews of
  the pouch beat logged `attempt to index nil with 'Caption'` (4 console errors; the previews still finished). This
  one-line fix had no separate backup; v433 has the line before it.

| Row | Panel button | Fake result |
| --- | --- | --- |
| `PULL x1  NEW GLUTTONY` | `Pull20` | new Gluttony |
| `PULL x10  NEW GLUTTONY AT #3` | `Pull21` | new Gluttony at #3, a duplicate Envy at #6 |
| `PULL x1  DUPLICATE GLUTTONY` | `Pull22` | duplicate Gluttony |
| `PULL x10  NEW GLUTTONY #2 + LUST #7` | `Pull23` | both Epic |
| `PULL x10  NEW GLUTTONY #2 + GREED #8` | `Pull24` | Greed is Legendary, so it plays first |
| `PULL x1  NEW ENVY (NO SCENE)` | `Pull25` | new Envy |

Clip rows: `GluttonyAwakeningRise`, `GluttonyWaddleWalk`, `GluttonyPocket`, `GluttonyPackAway`; and
`PlayerPocketWait`, `PlayerPocketReaction`, `PlayerGluttonyReaction`, `PlayerGluttonyIdle` for R15 and R6.

### Tests (Studio Play, R15 avatar, panel clicks)

| Test | Result |
| --- | --- |
| Panel | all 6 pull rows and 12 clip rows are built from the config, in order |
| Clip rows (the panel's call, `Preview("Gluttony", key, options)`) | all 12 returned true: the 4 Gluttony clips on your avatar, the R15 player clips on your avatar, the R6 ones on the R6 dummy. Also PocketReaction on the R6 dummy with Partner OFF and PackAway on the R15 dummy with the Front camera. After each: no holder, no pouch, camera Custom |
| x1 new Gluttony | one GluttonyClone scene, 16.7 s; the caption "Always room for one more." appears 8.8 s in; 0 console errors |
| x10 new Gluttony at #3 | one Gluttony scene (16.7 s) after the x10 reveal; summary GLUTTONY / NEW / EPIC · CLASS · NEW at #3, ENVY / +300 XP / RARE · CLASS · DUPLICATE at #6; `Class` empty |
| x1 duplicate Gluttony | no scene; "GLUTTONY  +300 XP  EPIC · CLASS · DUPLICATE" |
| Gluttony #2 + Lust #7 | Gluttony (16.7 s), then Lust (13.8 s). The holder swapped straight from GluttonyClone to LustClone. Summary GLUTTONY NEW at #2, LUST NEW at #7 |
| Gluttony #2 + Greed #8 | Greed first (16.4 s), then Gluttony (16.8 s). Summary GLUTTONY / NEW / EPIC at #2, GREED / NEW / LEGENDARY at #8. Afterwards: no holder, 0 parts hidden, no pouch or pack effects left, and the showcase Gluttony's pack is back on him |
| x1 new Envy | no scene; "ENVY  NEW  RARE · CLASS · NEW" |
| Console | after the fix, 0 errors from the cinematic code (only the usual Studio DataStore messages) |

**Not tested:**

- The fade's darkness at each swap. My recorder didn't find the fade frame by name, so I didn't measure it. The
  batch code is unchanged since Greed's Phase 4, where both swaps were fully black.
- Visuals and sound by ear: Studio's 3D view still renders black in captures.
- Phase 5: Lust, Wrath, Pride and Greed alone, respawn and LEAVE mid-scene, a real server pull, phone text.

## 19. Phase 5: regression (2026-12-14, Studio Play, R15 avatar, Lobby v435)

No changes to the place in this phase.

| Test | Result |
| --- | --- |
| Lust fake x1 | LustClone scene 13.6 s, title LUST 966EA0 (as before) |
| Wrath fake x1 | WrathClone scene 12.5 s, title WRATH D8392E (as before) |
| Pride fake x1 | PrideClone scene 17.2 s, title PRIDE 3FC8E8 (as before) |
| Greed fake x1 | GreedClone scene 16.3 s, title GREED D9A93A (as before) |
| Gluttony new / duplicate / x10 / chained | see §18 |
| Respawn 5.4 s in (the walk) | clean |
| Respawn 9.3 s and 9.8 s in (caption up, pouch on your belt) | clean |
| Respawn 11.5 s in (mid-dissolve: his torso already gone, essence on its way) | clean; no puffs, trail or pouch left |
| Respawn 14.5 s in (title on) | clean; title hidden |
| The server during all four respawn runs | no `ClassAwakening` folder |
| LEAVE right after a full Gluttony scene | clean; your own character visible (0 hidden parts) |
| **Real server x10, batch 1** (admin panel gave 120,000 coins) | rolled **new Greed #4, new Sloth #7, new Gluttony #10**. Greed then Gluttony played back to back (33.3 s in all = 16.4 + 16.8); Sloth has no scene. Server: `ClassOwned_Gluttony` and `ClassOwned_Regular` true, `Class` still empty. The showcase Gluttony is at his normal pivot (-71.14, 1.60, 68.72), 0 transparent parts, his pack on his back, nothing hidden on the client, 0 effects left |
| Real server x10, batch 2 | new Envy #1 and two duplicate Envy; no scene |
| Phone text | measured in the real overlay at the real font sizes, in design pixels (the whole screen scales together, so phones keep the same ratios). `GLUTTONY` 450 in its 464 box: it fits, with the least room of any title so far (PRIDE 274, GREED 294, WRATH 283). `THE QUARTERMASTER` 320 of 464 (THE INSPECTOR 229). `ALWAYS ROOM FOR ONE MORE.` 343 of 464 (Pride's line 323). Longest caption "Pack heavy. You'll thank me." is narrower than Pride's "Chin up. You represent me now." (both wrap in the same 600 box). Not re-run in the Device Simulator |
| Console | 0 errors from the cinematic code; only the usual Studio DataStore messages |

"Clean" means:
- the holder is gone and the camera is back to Custom;
- the fade, caption and title are hidden, and the gacha is closed;
- the HUD is on, the ambience is at 0.100 and walk speed is 16;
- nothing is hidden around the board, and the showcase Gluttony has his pack and NameTag;
- 0 pouch, puff or trail effects remain, and no heartbeat, pad or title sound is playing.

**Not tested:**
- A live server with other players watching. It's visual only on the puller's client, so others should see nothing.
- An R6 player avatar (R6 was only checked on the preview dummy).
- A real phone.
- Visuals and sound by ear and eye. Studio's 3D view rendered black in captures this session.

**Open item:** late in this session the keeper's prompt stopped responding (`Triggered` didn't fire, even standing
5.5 studs away facing him). That was after about a dozen fake pulls from the panel, four mid-scene respawns and a
LEAVE. After a Play restart it opened at once. I didn't find the cause. Respawning mid-scene is something a real
player can do, so check it: respawn during a scene, then walk to the keeper and press E.

**Follow-up (same day): not reproduced.** I watched which prompts were shown (`ProximityPromptService.PromptShown` /
`PromptHidden`) and tried the keeper's prompt after each step of the failing session, in a fresh Play session:

- a fresh start;
- LEAVE;
- a full fake Gluttony pull, then LEAVE;
- a respawn mid-scene;
- `require` of `GachaScreen` from the test tool, and its `Preview` call;
- a full Lust scene;
- the navigation tool walking near the keeper, and its failed "no route" call;
- the admin coin grant;
- two mid-scene respawns in a row;
- three chained pulls without LEAVE.

Each time the prompt was shown and `Triggered` fired. No game code touches prompts (`PromptController` only draws
them; the awakening removes prompts only from its own copy of your avatar). So I think the failure came from the
test session: a dozen recorder threads were left running and several tool-driven module copies were loaded. No
change was made. If a player ever reports the keeper not responding, start with
`ProximityPromptService.PromptShown` on their client.

**Cause found and fixed (Envy Phase 5, Lobby v448):** it was a real bug, not the test session. A respawn with the
gacha (or supply) counter open left the camera on the dead character's Humanoid, which froze the camera and stopped
every prompt from showing. It depended on timing, which is why the follow-up didn't reproduce it. See
[ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md) §18.
