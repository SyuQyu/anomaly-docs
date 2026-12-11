# Pride awakening: brief (approved 2026-12-11) and Phase 0 audit

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — PRIDE: THE APPRAISAL
LOBBY CINEMATIC, THIRD CLASS

Status: written 2026-12-11 by Aizu + Claude. The owner approved it unchanged. Phase 0 audit is in §12. Nothing is built
yet.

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

## 12. Phase 0 audit (2026-12-11, Lobby, Edit mode, read only)

Nothing was changed. One measuring step parented a temporary clone of Pride to Workspace and destroyed it in the same
call.

### Pride showcase model

- `Workspace.RoleBoard.Showcase.Inspector`, R6 with Motor6D joints, HipHeight 0, `Animator` present, humanoid name
  display off. Only `HumanoidRootPart` is anchored, at (-71.49, 3.5, 76.13), facing +X.
- The pivot is at y 0.5 and the floor at y 0, so standing up must drop the clone 0.5 (the same as Wrath; `glide`
  already does it).
- Three accessories, all welded to the Head, none with scripts:

| Accessory | Handle | Attachment | Notes |
| --- | --- | --- | --- |
| `GoldCrown` | Part 1 × 0.4 × 1, SpecialMesh 1078075 / texture 1078071 | `HatAttachment` (handle offset y 0.15) | the item that moves to the player |
| `MonocleAccessory` | Part 0.5 × 1.4 × 0.2 | `FaceFrontAttachment` | over his **right** eye (head-local x +0.28, y -0.30, 0.59 in front) |
| `Slicked Back Black Hair Realistic Hairline` | Part 1 × 1 × 1 | `HairAttachment` | |

- The face is a decal ("I Am Not Amused" 7131857), not a 3D face, so face-to-face gaps are measured from the head.
- `Head.NameTag` is a BillboardGui (Title "PRIDE" 3FC8E8, Tagline "The inspector.").
- Throne pose (`ShowcasePose`, 14 keyframes, 8 s loop, no markers), solved to world space at t = 0:
  - torso leaning **back** 8°, head tilted back a further 14° (chin up, about 22° in all);
  - legs level (90°), feet ending at x -69.36, y 2.7;
  - left arm raised back along the backrest, the hand at (-72.02, 3.96, 73.62);
  - right arm resting out over the right thigh, the hand at (-70.32, 3.21, 77.73);
  - the crown at (-71.98, 5.37, 76.13) and the monocle at (-71.15, 4.90, 76.41).
- The idle's head surveys the room: it looks up 9–27° and turns up to 20° each way over 8 s.
- Rising: his arm along the backrest has to come forward first, and he leans **back**, not forward like Wrath, so
  the stand needs its own anticipation (sit up, then lean forward, then stand).

### The bench and the floor

- The cushion's front lip is at x -70.18 (y 1.73) at z 75.0 and 77.2, and the seat's front face is at x -71.59 lower
  down. That is the same bench as Wrath's (lip -70.24), so Wrath's `StandMark` rule works: a stand point around
  x -69.55.
- Raycast grid x -70..-57, z 70..82, every 0.5: the floor is flat at y 0 everywhere. Only invisible,
  non-colliding parts are there:
  - the class pad (`Workspace.Folder.Model.Effect`, x -70..-65, z 73..79.5);
  - the snow drop volume;
  - the `SpawnLocation` at x ≥ -58.
  The proxy has CanTouch off and the real player stays at the counter, so the pad can't open.
- A `CandyCaneTree` model shows up in an overlap box here only because its mesh box is huge (95 × 74 × 62, centred at
  z 100). No ray in the grid hits it.
- Neighbours: Greed at z 72.08 and Wrath at z 80.18 sit with their feet out to x -69.4. Sloth is on the floor at
  z 83.3 and Gluttony at z 68.7.

### The circle route, and what it means for the length

Proposed marks, to be confirmed in Phase 1 (player about 2.4 from Pride while he circles):

| Mark | Position (floor) | Notes |
| --- | --- | --- |
| `PrideStart` | his showcase pivot | seated |
| `StandMark` | (-69.55, 0, 76.13) | feet clear of the lip |
| circle waypoints | radius about 2.4 around the player | right side, back, left side |
| `VerdictMark` | about (-66.8, 0, 76.13), facing +X | in front of the player |
| `PlayerMark` | (-64.5, 0, 76.13), facing -X | open floor, just past the pad |

- The route stays between z 73.7 and 78.6, at least 4 studs from Greed's and Wrath's feet.
- **Length:** going round the player's right side, behind them, round the left side and back to the front is almost
  a full circle. Even when the walk from the bench joins the circle at the player's right side, it is about **15
  studs**. At Lust's pace (2.7 × scale, about 3.1 studs/s) that is about 5 s of walking, so the whole scene would run
  about **15–16 s** with the fades, against 13.7 s for Lust and 12.5 s for Wrath.
- **Default for Phase 1:** a three-quarter circle. He walks from the bench straight to the player's right side,
  round their back and left side, and makes the verdict from the front-left (about 45°, turning in on his last
  step). That is about 13.5 studs, around 4.3 s. The scene comes to about 14–15 s. I'll also trim the throne
  appraisal to 1.2 s.
- **Path scaling:** `route` uses the waypoints' fixed floor positions. Only the meeting point (`HugAt`) is scaled to
  the player's size. A circle around the player has to scale too, so Phase 1 adds the same `ReferenceScale` scaling
  for waypoints placed around the player.

### The crown hand-off

- Both preview rigs have a `HatAttachment` on the head: R15 (0, 0.59, 0) and R6 (0, 0.60, 0). Players' R15 avatars
  get one from the engine too. The crown can follow the proxy's `HatAttachment` the way Roblox fits accessories.
- **Size:** the clone is scaled to the player (`ScaleTo`), and the crown scales with it. When it moves to the proxy,
  its size has to be set from the proxy's head, otherwise it would sit 1.0–1.3× too large. This is a new helper in
  Phase 3.
- **The player's own hat:** if the avatar wears a hat on `HatAttachment`, the crown would sit inside it. In Phase 3,
  hide the proxy's hat-attachment accessories locally while it wears the crown (only the proxy, never the real
  character). Hair stays.
- **Carrying it:** for the lift, the crown's weld moves from his Head to his Right Arm (the grip offset is authored in
  Phase 2), then to the proxy's head. All three steps happen on the local clone and proxy only.

### What the shared code already covers

- **Reusable as it is:**
  - `prepare`: a per-class stage, `Marks.Player`, `Marks.Meet` and `Marks.Stand`, the clip list from the config, the
    clone and the proxy;
  - `glide` and `standAt`, to rise off the bench like Wrath;
  - `walk` with waypoints, step sounds and the final turn;
  - `say`, `heartbeat` and `calm`, `chestPulse`, `setEmitters`, `setVisible`/`FadeOut` groups, the title, cleanup,
    `FindAll`/`Hold`/`Release`, `PreviewSets`, `CanPlay`.
- **New for Pride:**
  - scaled circle waypoints (above);
  - the crown hand-off and the proxy hat hiding;
  - a glint effect for the monocle and the eye;
  - `Sequences.TheAppraisal` and `PridePreviews`;
  - the config entry `CLASSES.Inspector` with `Stage` "Pride" and `Assets` "Pride".
- **Preview panel:** the "no scene" row `OtherSin` uses `Inspector`. It moves to Greed (`Regular`) when Pride gets a
  scene.
- **The gacha:** `GachaScreen` has nothing class-specific, so it needs no change.

### Sounds

- **Reusable, already gated:**
  - `Lust.Grab` (Cloth Rustle 5), for the jacket tug as he stands;
  - `Lust.Shimmer` (Falling Shimmer 3), for breaking into glints;
  - `Lust.Wisp` (Metallic Shimmering whoosh 12), for the crown turning to light;
  - Beat, Pulse, Title.
- **To find and gate in Phase 3:**
  - Pad: a regal low drone, with no voices;
  - Glint: a small glass "ting";
  - Step: a hard-soled dress shoe on a hard floor;
  - Crown: a small metal clink.
- `Lust.Drone` stays Lust's. It is the fallback pad only if no other pad passes the gate.

### Risks for later phases

- **The chin lift:** a finger under the chin of avatars of different sizes. Measure it like Wrath's grab (palm to
  shoulder), against the owner's avatar, default R15 and the R6 dummy. The no-contact fallback stays ready.
- **The crown on the player's head:** big hair or bulky heads may swallow it. Check it on the same three avatars.
- **Circling behind the player:** the camera has to see him while the player's body is between them. Use a high
  three-quarter wide from the +X side or z ≈ 70, checked in Phase 1.
- **Length:** about 14–15 s with the three-quarter circle. If the owner wants it shorter, the circle can become a pass
  behind the player only.
