# Pride awakening: brief (draft, waiting for the owner)

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — PRIDE: THE APPRAISAL
LOBBY CINEMATIC, THIRD CLASS

Status: written 2026-12-11 by Aizu + Claude. **Not approved yet.** Nothing is built.

This is the third class awakening. It reuses everything built for Lust and Wrath
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md)):
trigger, `FindAll` and chaining, the per-class stage and config, View/camera handoff, player proxy, `glide` and
`standAt` for rising from the bench, walk routes, cleanup, the title card, phone scale, the preview panel and the
`CanPlay` gate. Add Pride as data, a stage, 12 clips and one new sequence.

Order of the remaining Sins (one brief, approval and Phases 0–6 each, like Lust and Wrath): **Pride** (Legendary),
then Greed (Legendary), Gluttony (Epic), Envy and Sloth (Rare). The owner can change the order.

## 1. The concept

Pride is lounging in the middle of the bench like it's a throne, chin up, one arm along the backrest. When the
player binds him, he **looks them over through his monocle** and decides they are worth getting up for. He stands,
straightens his suit, and **walks a slow inspection circle around the player**, hands behind his back, looking them up
and down. He stops in front of them, **lifts their chin with one finger** so they stand up straight, then **takes
off his golden crown and sets it on their head**. He breaks into cyan glints like light off glass. The crown melts
into light and sinks in. The player's posture changes: shoulders back, chin up. A cyan glint flashes in their eye.

It should feel **cold, superior, judging, and in the end approving**.

- Lust came from behind, playful. Wrath came straight at you, intense. Pride **circles you and judges you**, slow and
  unhurried. He never rushes and never looks surprised.
- The crown is the defining moment. He doesn't give it away lightly; it is a verdict: "you pass".
- It must NOT be humiliating for the player: no kneeling, no bowing, no pushing them down, no slap with a glove.
- It must NOT be a generic magic power-up: no beam, no halo, no full-screen flash, no throne appearing.

It ties to his perk (the Inspector: the ORDER CHECK row, the LOWEST gauge line, reads 10 % faster). The monocle,
the inspection circle and the final glint in the eye belong to that.

## 2. Existing facts (checked in Studio 2026-12-11, Lobby, Edit mode)

| What | Value |
| --- | --- |
| Internal ID | `Inspector` (shown as PRIDE, the inspector), Legendary, 1.667 % |
| Showcase model | `Workspace.RoleBoard.Showcase.Inspector`, R6, attribute `Sin = Pride` |
| Where | bench centre, pivot (-71.49, 0.5, 76.13), facing +X, the same height as Wrath's seat |
| Showcase pose | **sitting back** like a throne, chin up, knees apart, arm along the backrest (`PrideThrone`, 14 keyframes) |
| Showcase animation | `81025351603559`, 8 s loop: breathing, head surveys the room. Do not overwrite it |
| Look | "I Am Not Amused" face (decal, not a 3D face), slicked-back black hair, **GoldCrown**, **MonocleAccessory**, black suit and tie |
| Colour | `#3FC8E8` cyan blue (name tag `Title`) |
| Name tag | `Head.NameTag`, 3.4 studs above the head (higher than the others) |
| Neighbours | Greed seat 1 (z 72.08), Wrath seat 4 (z 80.18), Sloth on the floor (z 83.3), Gluttony on the floor (z 68.7), Envy standing at z 86.1 glaring at him |
| Other stages | Lust `RoleBoard.Awakening.Stage` around z 66, Wrath `RoleBoard.Awakening.Wrath` along z 80.2. Leave both as they are |

Pride is **already sitting**, leaning back. His first move is sitting up, then standing. Start from his real seated
showcase pose.

## 3. Trigger (strict)

- `result.Kind == "Role"`, `result.Id == "Inspector"`, `result.New == true`.
- Same rules as Lust and Wrath: after all tokens land, not for duplicates, visual only. No grant, no auto-equip, no
  new data.
- Add `Inspector` to `ClassAwakeningConfig.CLASSES` with all animation IDs at 0, so live keeps skipping it through
  `CanPlay` until the owner publishes.
- **Batches:** already handled by `FindAll`. Pride and Wrath are both Legendary, so in one x10 they play in batch
  order; Lust (Epic) plays after both. No new decision needed.

## 4. Scenes (target 10–11 s, plus the existing fade in and out)

### A — Transition

Same as before: the token settles, the UI hides, a fade, the background ducks.

- Sound: a low, slow, regal pad swells (instead of Lust's drone and Wrath's rumble). No choir voices.

### B — The appraisal from the throne

1. The local clone starts from his throne pose, mid-breath.
2. His head turns to the player, slow and unimpressed.
3. He raises one hand to his monocle and **leans forward a little to look** (a small glint on the lens, a tiny glass
   "ting").
4. A beat. One eyebrow of a pause. Then he decides: the arm comes off the backrest.

### C — He rises

1. He sits up, plants his feet, and **stands in one smooth, controlled motion**. No push off the knees, no effort.
   That is the contrast with Wrath.
2. He tugs his jacket straight and squares his shoulders.
3. Use `glide` and `standAt` like Wrath, so his legs clear the bench lip.

### D — The inspection circle

1. Hands clasped behind his back, chin up, he walks a **half circle around the player**: past their right side,
   behind them, and round their left side to stop in front.
2. Slow, even steps with hard soles (crisp clicks, not Wrath's heavy boots). His head keeps turning to look the
   player up and down.
3. The player stays still but their head follows him a little, then gives up when he goes behind them (they don't
   dare turn round).
4. Camera: a wide shot as he circles, then an over-the-shoulder from behind the player as he comes round to the
   front.
5. A dedicated in-place R6 walk on a local path, like Lust's waypoints. The circle must keep about 2.3 studs from
   the player and stay clear of the bench, Greed, Wrath and Sloth. Measure it in Phase 0.

### E — The verdict (the defining moment)

1. He stops face to face, a little further than Wrath did (he doesn't crowd; he looks down at them).
2. He lifts the player's chin with the back of one finger. The player straightens a little. No hand through the
   face, no floating finger: if the paired check can't make this clean across avatars, the fallback is a
   no-contact version (he tilts his own chin up and the player copies him).
3. A half-beat. He takes the crown off his own head with both hands and **sets it on the player's head**.
4. The player flinches very slightly, then holds still.

Paired authoring, like Lust's hug and Wrath's grab. The crown has to sit on each avatar's head (it follows the
proxy's head attachment), not float above or sink in.

### F — The line

One short caption, no voice, in the same caption style:

- Primary: "You'll do."
- Alternatives: "Chin up. You represent me now." / "Don't disappoint me."

It should read as dry and superior, with a hint of approval. Not warm.

### G — Transfer

1. He steps back half a pace and gives a small, satisfied nod. Not a bow.
2. His body breaks into **cyan glints**, like light off cut glass: hands and feet first, the head and monocle last.
   The monocle is the last thing to disappear.
3. The crown on the player's head turns to light and sinks into them.
4. One short pulse in the player's chest. The player's posture changes: shoulders back, chest up, chin up.
5. Last beat: a **small cyan glint in the player's eye** (the Inspector's eye).

Visual direction:

- Cyan `#3FC8E8` as the base, with a little pale gold from the crown.
- Low particle counts, short and controlled, in the PS1 low-poly look.
- No beam, no halo, no throne, no screen flash, no glowing outline.

### H — Title

1. Hold the player's proud stance for about 0.5 s.
2. Show the existing title card in `#3FC8E8`:
   - `LEGENDARY CLASS ACQUIRED`
   - `PRIDE`
   - `THE INSPECTOR`
   - `NOTHING ESCAPES YOUR EYE.` (alternative: `WEAR IT WELL.`)
3. Then cleanup and the normal summary, exactly like Lust and Wrath: `PRIDE / LEGENDARY · CLASS · NEW`.

## 5. Animation set

Built with the PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` (new `PrideClipSpec`,
`PrideReactionSpec`, `BuildPrideClips`; reuse `ReactionRig`) into
`ReplicatedStorage.ClassAwakeningAssets.Pride.Clips`.

| Clip | Rig | Notes |
| --- | --- | --- |
| `PrideAwakeningRise` | R6 | throne pose → monocle look → sit up → smooth stand → tug jacket. Markers `Glint`, `Push`, `Up` |
| `PrideInspectWalk` | R6 | slow in-place loop, hands behind back, chin up, head scanning |
| `PrideVerdict` | R6 | stop, chin lift, take the crown off, set it down. Markers `Chin`, `Line`, `Crown` |
| `PrideGlassFade` | R6 | step back, nod, hold. Markers `Shatter`, `Pulse` |
| `PlayerScrutinyWait` R15 / R6 | both | standing stiff, head following to one side then back, a swallow |
| `PlayerChinReaction` R15 / R6 | both | chin lifted, straighten, a tiny flinch as the crown lands |
| `PlayerPrideReaction` R15 / R6 | both | pulse, then shoulders back, chest up, chin up. Markers `Pulse`, `Settle` |
| `PlayerPrideIdle` R15 / R6 | both | loop under the title: tall stance, slow breath, a small collar or cuff adjust |

12 clips, the same as Lust and Wrath.

## 6. Stage

- Add `Workspace.RoleBoard.Awakening.Pride` with `Stage` (PrideStart, StandMark, circle waypoints, VerdictMark,
  PlayerMark) and `Cameras` (Establish, Appraise, Rise, Circle, Verdict, Transfer, Final).
- Markers anchored, invisible, collision, touch and query off. Colours like Wrath's, with stage parts in 3FC8E8.
- Proposed start: PlayerMark in open floor in front of Pride, about (−63.5, 0, 76.1), facing −X. Phase 0 checks the
  floor around it (the Wrath audit only covered z 76–84 in front of the bench).

## 7. Local only (same as before)

- Clone `Showcase.Inspector` locally and hide the original on this client only.
- The crown moves from the clone to the proxy on this client only. The real Pride keeps his crown for everyone else.
- The player proxy clones the player's own avatar; the real character stays at the counter.
- Clean up on respawn, LEAVE, failure and anything else that ends the scene.

## 8. Sound (through the asset gate)

| Cue | Idea |
| --- | --- |
| Pad | low, slow regal pad or organ-like drone under the scene (no voices) |
| Glint | tiny glass "ting" on the monocle |
| Rise | fabric rustle as he stands and tugs his jacket |
| Step | hard-soled dress shoe click, crisper than Wrath's |
| Crown | small metal clink as the crown is set down |
| Shatter | soft glass shimmer as he breaks into glints, short and quiet |
| Heartbeat | reuse Lust's Beat, lighter than Wrath's |
| Pulse | reuse Lust's Pulse |
| Title | the existing reveal boom |

Only Roblox, APM or ProSoundEffects library sounds that load, gated and recorded in `ASSET_SECURITY_REPORT.md`.
Never invent IDs. No voice.

## 9. Preview panel

Add a **PRIDE** section to `AwakeningPreviewConfig`:

- Fake pulls: new x1, x10, duplicate, and a Pride + Wrath x10. The "no scene" check row moves from Pride to Greed.
- Every Pride clip and player clip, R15 and R6.

## 10. Phases

0. **Audit:** Pride model and pose (the crown and monocle attachments), floor around the circle, the crown hand-off
   (which attachment on R15 and R6 heads, hair accessories), existing sounds.
1. **Stage:** markers, cameras, config entry.
2. **Animations:** the 12 clips, with the chin lift and crown placement checked numerically on the owner's avatar,
   default R15 and the R6 dummy.
3. **Sequence:** `Sequences.TheAppraisal`, the crown hand-off, effects and sounds.
4. **Gacha and preview panel.**
5. **Regression:** Lust and Wrath unchanged; Pride new / duplicate / x10; Pride + Wrath; respawn, LEAVE, server
   isolation, phone.
6. **Docs:** `PRIDE_AWAKENING_HANDOFF.md`, PROGRESS, README, final report in Indonesian.

Same rules: never publish, no code comments, instances made in Edit, tunables in config, back up before edits, and
don't claim untested things.

## 11. Alternatives (if the owner prefers another direction)

- **The throne summons:** Pride stays seated and beckons. The player proxy walks to him, and he crowns them from the
  bench. Cheaper (no circle path), but the player walking toward him feels like obeying, and it repeats Wrath's
  "walk across the floor".
- **The mirror:** a tall mirror appears in front of the player. Pride stands behind their reflection, sets the crown
  on the reflection, and the reflection becomes the player. Striking, but it needs a mirror model and a second proxy.

## 12. Phase 0 audit

Not started. It runs once the owner approves this brief.
