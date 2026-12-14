# Gluttony awakening: brief

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — GLUTTONY: ONE MORE POCKET
LOBBY CINEMATIC, FIFTH CLASS

Status: written 2026-12-14 by Aizu + Claude, **waiting for the owner's approval**. Nothing is built yet.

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
one more pocket. He steps back, pats his belly, and **packs himself away**: he shrinks into the pouch on the
player's hip like the last thing stuffed into a full bag. The pouch bulges once, warm orange light runs up into the
player's chest, and the player pats the pouch and settles into a sturdy, contented stance.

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

### G — Transfer: he packs himself away

1. He steps back half a pace and pats his belly once, satisfied.
2. He **shrinks into the pouch**: his body scales down and draws toward the player's hip in a warm orange stream,
   hat and pack last, like the last thing stuffed into a full bag. (A local `Model:ScaleTo` on the clone; Phase 0
   checks it on his R6 rig and accessories. Fallback: an orange dust fade drawn toward the pouch.)
3. The pouch **bulges once** (a quick scale pulse), glows orange, and the glow runs up into the player's chest.
4. One short pulse in the chest. The player pats the pouch twice, breathes out, and settles into a sturdy stance,
   feet apart, a hand resting on the pouch.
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
| `GluttonyPackAway` | R6 | step back, belly pat, hold while he shrinks. Markers `Shrink`, `Pulse` |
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
