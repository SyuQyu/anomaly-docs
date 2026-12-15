# Gluttony awakening: handoff

CLASS AWAKENING — GLUTTONY: ONE MORE POCKET. The fifth Sin, built on the same system as Lust, Wrath, Pride and Greed
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md)).

Lobby "Mechanic [ANOMALY]" (place 111351856377896), **v467** (burger gift, 2026-12-15), saved in Team Create, **not published** (publishing is the
owner's job). Every measurement, decision and test is in [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md)
(§13 Phase 0 audit to §19 Phase 5). This file is the short map. The Indonesian report is
[GLUTTONY_AWAKENING_FINAL_REPORT_ID.md](GLUTTONY_AWAKENING_FINAL_REPORT_ID.md).

Written 2026-12-14 by Aizu + Claude.

## What it does

When a gacha result is `Kind == "Role"`, `Id == "Gluttony"`, `New == true`, the lobby client plays a local cinematic
after the reveal:

1. Gluttony, seated on the floor against his huge pack with a snack up, freezes, looks you up and down and grins.
2. He wriggles out of his pack (it stays on the floor), pats it, and heaves himself up.
3. He waddles over, pulls a **burger** from his hip, holds it out and presses it into your right hand, then pats his
   own belly twice. Caption: one of "Always room for one more." / "Never leave empty-handed." / "Eat up. You'll
   thank me."
4. He steps back, pats his belly and **possesses you**. He dissolves in orange puffs (limbs, then body, then head and
   hat), and his pack on the floor fades with him. His orange essence streams into your chest and lands on the chest
   pulse.
5. The burger stays in your hand as his gift. You look at it, raise it and take a bite (no chewing sound), then settle
   into a sturdy stance holding it. A glint on the top bun, then
   the title `EPIC CLASS ACQUIRED / GLUTTONY / THE QUARTERMASTER / ALWAYS ROOM FOR ONE MORE.` in E8821E.

Visual only: the server has already granted Gluttony. The scene gives nothing and doesn't equip. Everything lives in a
local `Workspace.ClassAwakening` holder that only the puller's client has. No voices (the owner's rule; choral counts
as voices).

**Owner decision 2026-12-15:** no pouch. He gives you food instead: a Toolbox burger (static mesh, gated in
[ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)). Details in "Burger gift (v467)" below.

**Owner decision during the build:** the first version (v431) had him shrink into the pouch. The owner's rule is that
**every Sin possesses the player**, so v433 changed the ending to the dissolve and essence (brief §17).

## Where things are

| What | Path |
| --- | --- |
| Stage marks | `Workspace.RoleBoard.Awakening.Gluttony.Stage`: GluttonyStart, PackMark, StandMark, PocketMark (`ReferenceScale` 1.159), PlayerMark |
| Cameras | `Workspace.RoleBoard.Awakening.Gluttony.Cameras`: Open, Rise, Pouch, Transfer, Final |
| Config | `ReplicatedStorage.ClassAwakeningAssets.ClassAwakeningConfig.CLASSES.Gluttony` (Sequence `OneMorePocket`) |
| Clips (12 KeyframeSequences) | `ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips` |
| Effects | `Gluttony.Effects`: ChestPulse, Glint, PackTrail, PackPuff, Burger (in use), Pouch (unused since v467) |
| Audio (12) | `Gluttony.Audio`: Pad, Notice, Rustle, Pat, Step, Clip, Beat, Pack, Wisp, Pulse, Glint, Title |
| Scene code | `StarterPlayer.StarterPlayerScripts.LobbyClient.ClassAwakening` (`Sequences.OneMorePocket`, `GluttonyPreviews`, `PreviewSets.OneMorePocket`) |
| Clip authoring | `ServerStorage.ClassAwakeningAuthoring`: `GluttonyClipSpec`, `GluttonyReactionSpec`, `BuildGluttonyClips` (with the shared `PoseBuilder`, `ReactionRig` and, since v467, `LiveClip`) |
| Preview panel rows | `ReplicatedStorage.ClassAwakeningAssets.AwakeningPreviewConfig` |

### Code added to `ClassAwakening`

- **Burger (v467, replaced the pouch):** `pocketAt` (places him so his held-out hand meets yours), `makeFood`,
  `heldIn`, `foodFollow` (welds the burger to a hand and keeps it upright every frame; a 0.25 s slide on the hand-off),
  `foodInHand`, `foodToPlayer`, `foodStop`, `foodAway`, `foodGlint`.
- **Pack:** `leavePack` (unwelds and anchors the pack where it is, in a holder model), `packHome`.
- **Effects:** `streak` (the orange trail), `puff`, `fadeAway` / `unfade` (fades a model and remembers the original
  transparency, so the preview loop can restore it), `claspGlint`.
- **Cues:** `riseCues`, `pocketCues`, `reactionCues`, `packEvents` (the possession timeline).
- **Small shared helpers:** `play`, `holdEnd` (keeps your reaction clip on its last frame between clips). `reset`
  also returns the pouch and pack and calls `unfade`.

### Placement (why he doesn't use `PocketMark` directly)

Since v467 he aims at where your right hand will be, not your belt. `pocketAt` takes your right upper arm's side
offset and adds `Pocket.Hand` (0.22 out, 0.22 below your root, 0.95 ahead), scaled by your root height over
`Pocket.RootHeight`. He stands so his held-out arm (`Pocket.Reach`, arm 70° forward) lands there. Measured in Play on
your R15 avatar: his hand 0.33 from yours at the hand-off, 0.17 a moment later. The old belt raycast is gone.

## The scene (16.8 s, measured in Play on your R15 avatar)

| Time | What happens |
| --- | --- |
| 0 | Pad in, fade, cut to `Open`; his seated showcase loop |
| 1.8 | The snack comes down (`Notice`) |
| 3.2 | Out of the straps (`Rustle`); the pack stays on the floor; a pat on it |
| 3.9 | `Push`: camera to `Rise` (1.8 s); `glide` lifts him onto `StandMark` |
| 5.2 | The waddle (low-pitched steps); he grows to your scale on the way |
| 6.6 | `Pocket`; camera to `Pouch` (1.4 s) |
| 7.4 | `Unclip`: the burger appears in his right hand at his hip (`Notice`, papery); you watch it come up |
| 8.2 | `Clip`: he presses it into your right hand (0.25 s slide, `Rustle`); heartbeat starts |
| 8.8 | Caption |
| ~9.2, ~9.5 | He pats his own belly twice |
| ~9.8 | `Release`: camera to `Transfer` (1.5 s); he steps back and pats his belly |
| 10.8 | Limbs fade with orange puffs; the pack puffs and fades (`Pack`) |
| 10.9 | Essence leaves his torso for your chest (`Wisp`); your reaction starts |
| 11.5 | Chest pulse as the essence arrives; heartbeat stops. He is fully gone by 11.7 |
| 12.0 | Camera to `Final` (1.6 s); you raise the burger |
| 12.4 | `Bite` (no sound) |
| 12.7 | Glint on the top bun |
| ~13.2 | Title; you in the sturdy idle, holding the burger |
| 16.8 | Fade out, cleanup, back to the summary `GLUTTONY / NEW / EPIC · CLASS · NEW` |

**Camera:** 4 moves, 100.6° in all, peak 41°/s. Every move is 1.4 s or longer, with no zoom in and out and no swing
back. It follows the calm rules set after Greed (memory `awakening-cameras-stay-calm`).

## Burger gift (v467, 2026-12-15)

Owner request: no pouch; he gives food from the Toolbox, you hold it and take a bite.

- **Asset:** `Gluttony.Effects.Burger`, a Model with one MeshPart `Body` (Toolbox burger by Hexacade, 10850988173,
  STATIC ASSET in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)), 0.73 × 0.49 × 0.77, non-colliding, massless.
  Scaled with `scene.Scale` like the pouch was.
- **Config** (`CLASSES.Gluttony`): `Food = "Burger"` (was `Pouch`), `FoodHold = { Out = 0.35, Up = 0.1 }` (burger
  centre past the fingertips, in burger sizes), `Pocket = { Reach, Hand, RootHeight, Slide = 0.25 }`. Third caption is
  now "Eat up. You'll thank me.".
- **Clips rebuilt with `LiveClip`** (24 fps bake, per-part lag, breathing overlay) so they move less stiffly:
  `GluttonyPocket` (hip, lift, offer, press, let go, belly pats) and all 8 player clips. Same lengths and the same
  marker times as before, except `PlayerGluttonyReaction`'s two `Pat` markers became one `Bite` at 1.45 s.
  `GluttonyAwakeningRise`, `GluttonyWaddleWalk` and `GluttonyPackAway` are unchanged (still `PoseBuilder`).
- **Upright burger:** a weld alone tipped the burger 80° when his arm rose, so `foodFollow` re-aims the weld each
  frame from the hand's position, facing the holder's front. One connection, in `scene.Connections`, gone on cleanup.
- **Bite pose:** solved with math FK on a default R15 rig (no rig stepping in Edit): right upper arm `{30, 45, -20}`,
  elbow 105-108°. In Play the burger centre was 0.65 from the mouth point at the `Bite` marker (burger half-depth
  about 0.37).
- **Tested in Play (your R15 avatar):** full x1 run with captures of the hand-off and the bite; panel rows Pocket,
  PackAway, Reaction R15/R6, Idle R15 and PocketReaction R6 (burger seen in each, cleaned up after); a respawn while
  you hold the burger (no burger or weld left, lobby normal); console clean.
- **Not tested:** a real R6 player, other avatar sizes, by eye at full speed (only frozen captures), a phone.
- **Camera:** unchanged. During the bite it sits 78° to your right, so your raised arm is in front of part of your
  face; the burger at your mouth is visible.

## Gacha and preview panel

No gacha code changed. Gluttony goes through the batch system (`FindAll`, `Play` with `Hold`, `Release`):

- Legendary Sins (Wrath, Pride, Greed) play first.
- Gluttony and Lust are both Epic, so they play in batch order.

Panel rows (Studio only), `Pull20`–`Pull25`:
- x1 new Gluttony;
- x10 with Gluttony at #3;
- duplicate Gluttony;
- Gluttony #2 + Lust #7;
- Gluttony #2 + Greed #8;
- the "no scene" row, which is now a new **Envy** (Rare).

Plus GLUTTONY CLIPS and GLUTTONY PLAYER CLIPS (R15 / R6).

## Tests that passed (details in the brief)

- **Clips** (Phase 2): his hand to the pouch 0.04–0.11; worst box overlap 0.10–0.18 (mesh bounding boxes); heads at
  least 2.10 apart; no limb under the floor on the rise, walk or pack-away; player feet 0.01–0.04.
- **Scene** (Phase 3 and the possession change): every cue in order, and the camera as above. The essence arrives
  0.02 s before the chest pulse.
- **Preview loop:** he and the pack come back solid each loop, and the puffs are cleared.
- **Panel** (Phase 4):
  - All 12 clip rows play and clean up (your avatar, R6 dummy, Partner OFF, Front camera).
  - Every fake pull gives the right scene, order and summary.
  - `Class` stays empty after each one.
- **Regression** (Phase 5):
  - Lust 13.6 s, Wrath 12.5 s, Pride 17.2 s, Greed 16.3 s, all as before.
  - Respawns during the walk, the caption, the dissolve and the title are clean, and so is LEAVE.
  - The server never has the holder.
- **Real server x10:** rolled new Greed #4 + Sloth #7 + Gluttony #10. Greed, then Gluttony, played (33.3 s). The
  server marks Gluttony owned with `Class` empty, and the showcase is untouched.
- **Phone text:** `GLUTTONY` fits its title box (450 of 464 design px, the tightest of the five). The rest fits with
  room.
- **Console:** no errors from the cinematic code. One preview-only caption error was found and fixed in v435.

## Not tested

- **Visuals and sound by eye and ear.** In this session Studio's 3D view rendered black in every capture (only the
  UI showed). Rise, walk and pouch were seen in captures during Phase 3. The dissolve ending, which replaced the
  shrink, has only been checked by timing and transparency data. **The owner should watch one run.**
- A live server with other players watching (it's local only, so they should see nothing).
- A real R6 player (only the R6 preview dummy).
- A real phone, and the Device Simulator.

## Known items for the visual review

- **Length 16.8 s**, against the 13 s target (Lust 13.7, Wrath 12.6, Pride 17.1, Greed 16.4). Getting up from the floor
  and the pouch beat are the long parts. Tighten in config if wanted: `Timing.PushAt`, `WalkAt`, `PocketHold`.
- **`GLUTTONY` in the title** has 14 design px to spare. A wider font or a longer future Sin name would need a smaller
  `TextSize` or `TextScaled` on `Title.Stack.ClassName`.
- **Bigger or smaller avatars:** the hand-off aim scales with root height; the 0.25 s slide hides small gaps.
- `GluttonyPackAway` still has the `Shrink` and `Pulse` markers from the shrink version. The scene doesn't use them.
- **Keeper prompt:** late in Phase 5 the gacha keeper's E prompt stopped responding once. A follow-up couldn't
  reproduce it in 12 tries, and no game code touches prompts (brief §19). If a player reports it, check
  `ProximityPromptService.PromptShown` on their client first.

## Owner actions

1. **Publish the 12 Gluttony clips** (rebuilt in v467, so publish these, not older copies):
   - right-click each KeyframeSequence in `ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips`, then Save to Roblox
     (Jothem Studio group);
   - send the 12 IDs for `ClassAwakeningConfig.CLASSES.Gluttony.Animations`.

   Until then live skips the scene (`CanPlay("Gluttony")` is false while any ID is 0) and the gacha works as normal.
2. The Lust, Wrath, Pride and Greed clips are also still waiting to be published.
3. Watch one Gluttony run in Studio (the panel row `PULL x1  NEW GLUTTONY`) and say if the dissolve and the length
   are right.
4. Publish the place when happy.

## Versions and backups

| Version | Change |
| --- | --- |
| v423 | Phase 1: stage, cameras, config |
| v427 | Phase 2: the 12 clips |
| v431 | Phase 3: the scene (shrink ending) |
| v433 | Possession ending |
| v435 | Phase 4: panel rows; the preview caption fix |
| v467 | Burger gift instead of the pouch; LiveClip rebuild of the hand-off and player clips |

Phases 5 and 6 changed nothing in the place.

Backups in `ServerStorage.ScriptBackups`:
- `2026-12-14_BeforeGluttonyAwakening`;
- `2026-12-14_BeforeGluttonyClips`;
- `2026-12-14_BeforeGluttonyScene`;
- `2026-12-14_BeforeGluttonyPossession`;
- `2026-12-14_BeforeGluttonyGacha`;
- `2026-12-15_BeforeGluttonyBurger` (ClassAwakening, config, the three Gluttony authoring modules, the old 12 clips).

## Next

Envy, then Sloth. Same pipeline and the same calm-camera rules. Every Sin ends by possessing the player. When Envy gets
a scene, move the panel's "no scene" row on to Sloth.
