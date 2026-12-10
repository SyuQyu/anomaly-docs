# Lust Awakening: first-acquisition cinematic (Lobby)

A short, local-only scene that plays when a player gets LUST (internal class ID `Medium`) from the gacha for the first
time. Lust walks over from her showcase spot, hugs the player from behind, whispers, dissolves into purple mist that
enters the player's chest, and then the normal gacha summary shows.

Status: **Phases 1 to 3 of 6 done** (stage, clips, the cinematic controller tested standalone). Not wired into the
gacha yet (Phase 4).
Lobby v372. The clips are **not published**: they play in Studio only (see "Owner action").

## Trigger (strict)

`result.Kind == "Role" and result.Id == "Medium" and result.New == true`, at most once per batch.

- Source: `PlayerDataService.grantPulls` sends `{ Kind, Id, Amount, Rarity, New, Converted }` through
  `PlayerData.Remotes.GachaResult`.
- Ownership is saved on the server before the reveal. The cinematic only shows it: it never grants, never equips and
  adds no data fields.
- In a ×10 with two Lusts, only the first has `New = true` (the second is a duplicate with Class XP).

## Stage (Workspace.RoleBoard.Awakening)

Every marker is an anchored Part, Transparency 1, CanCollide / CanTouch / CanQuery off. Drag them in Studio to
re-stage; the code reads their CFrames.

- **Stage** (floor marks, 1 × 0.2 × 1.6). The bottom face sits on the floor (y 0.04), and the front face (Hinge
  surface) is the facing direction.

  | Marker | Position (x, z) | Purpose |
  |---|---|---|
  | `PlayerMark` | -62.50, 66.00 | Player proxy stands here, facing +X (away from the showcase). |
  | `LustStart` | -70.67, 66.02 | Exactly the showcase pivot of `Showcase.Medium`. |
  | `LustWaypoint01` | -68.20, 65.40 | First bend, keeps clear of Gluttony (z 68.7). |
  | `LustWaypoint02` | -65.60, 65.60 | Second bend. |
  | `LustHugMark` | -63.95, 66.00 | 1.45 studs directly behind the proxy, facing +X. Attribute `ReferenceScale` = 1.16. |
  | `LustPossessionMark` | -63.95, 66.00 | Same spot: she dissolves where she hugs. |

- **Cameras** (0.6 × 0.4 × 1, the look direction is the front face). Each has a `FieldOfView` attribute.

  | Marker | From | Looks at | FOV |
  |---|---|---|---|
  | `Establish` | -54.5, 5.0, 59.5 | -66.5, 3.4, 66.5 | 50 |
  | `Approach` | -56.5, 4.6, 62.0 | -65.5, 3.8, 66.2 | 42 |
  | `Hug` | -58.2, 5.8, 63.2 | -62.9, 5.2, 66.0 | 38 |
  | `Possession` | -58.0, 5.0, 64.5 | -62.6, 4.6, 66.0 | 40 |
  | `Final` | -55.5, 4.8, 63.5 | -62.5, 4.4, 66.0 | 45 |

  The cameras sit on the -Z side, in front of the player, so the player is in the foreground and Lust is visible
  behind their left shoulder (the camera side). In the hug, Lust should lean her head toward the player's left
  shoulder (-Z) to stay on camera.

- The floor (`Map.Garage.Outside`) is flat at y ≈ 0.01. `Workspace.Model.snow.Drop` is an invisible non-colliding
  layer at y 0.47; ignore it. The nearest props are the bench Seat (x -72), the class pad `RoleBoard.Zone` (z 76) and
  the SpawnLocation pad, which starts at x ≈ -58. The route crosses none of them.
- The gacha counter is about 82 studs away, so the scene change needs a short fade.

## Fit test results (Phase 1)

- **Player proxy:**
  - Built from `character.Archivable = true; character:Clone()` on the client, with the real R15 test avatar.
  - Strip: every `LuaSourceContainer`, Tool, ForceField, Sound, and **BillboardGui/SurfaceGui** (the dev tag
    "Developer" billboard is cloned with the head).
  - Humanoid: display None, health off, `EvaluateStateMachine = false`, `BreakJointsOnDeath = false`.
  - Parts: no collide / touch / query, `LocalTransparencyModifier = 0`. Only the HumanoidRootPart is anchored.
  - Reset every Motor6D `Transform` to identity, or the copy freezes mid-walk.
  - Placement: floor CFrame × (0, HipHeight + HRP.Size.Y / 2, 0).
  - Result: 10 accessories kept, 0 scripts, feet on the floor, about 0.02 s to build.
- **Lust clone:**
  - Clone of `Workspace.RoleBoard.Showcase.Medium` (no scripts in it). Destroy the clone's `Head.NameTag`.
  - Placement: floor CFrame × (0, HRP.Size.Y / 2 + 2 × scale, 0).
  - Her `ShowcaseAnimation` (121342102330127, 8 s) plays on the clone's Animator, so the scene starts from the exact
    showcase pose.
- **Scale (Phase 1 guess, replaced in Phase 2):** `clamp(proxyHeadTop × 0.9 / 5, 1, 1.45)`. The test avatar's head
  top is 5.45, so the scale stayed 1.0
  (Lust head top 5.14). Tall bundle avatars get a larger Lust.
- **Local hide of the original:**
  - Set `LocalTransparencyModifier = 1` on its parts and `NameTag.Enabled = false`, on the acquiring client only.
  - Verified during Play: on the server the model kept LTM 0, the tag stayed on, the pivot was unchanged, and no
    preview folder existed.
  - At runtime, save the previous values and restore them; don't assume 0.

## Decisions (approved 2026-12-10)

- Player rigs: R15 is confirmed in Play. Support R6 too until the owner confirms Game Settings → Avatar.
- Fade: one small black Frame in `GachaScreen`, not `TransitionGui` (that one is the teleport screen used by
  `LobbyClient.DepartureFade`).
- Camera: through a new `GachaCounter` API (marker shots and a cut). No second RenderStep.
- Audio: **none.** The whisper 9126213995 was tried and removed on the owner's request (2026-12-10, "so bad"). The
  whispered line is a caption only.
- **No laugh (decided in Phase 3):** the only licensed-library result was a group of teenage girls giggling with
  stomping. Every single-voice laugh is a user upload with unknown rights, several ripped from anime or games. The
  whisper was reused as a closing `Breath` until both sounds were removed.
- Other players are hidden locally while the scene runs.

## Backups

`ServerStorage.ScriptBackups.2026-12-10_BeforeLustAwakening`: GachaScreen, GachaCounter, SinShowcase,
GachaCounterConfig, SinShowcaseConfig, and `Showcase_Medium` (a full copy of the showcase model).

## Animations (Phase 2)

All 12 clips are KeyframeSequences in `ReplicatedStorage.ClassAwakeningAssets.Lust.Clips`. They are generated from
readable pose tables, so nobody hand-keys them:

- `ServerStorage.ClassAwakeningAuthoring.PoseBuilder`: turns "rotate this joint N degrees about the parent part's
  axes" (X right, Y up, Z back; forward is -Z) into Pose CFrames. It works for Motor6D (R6) and AnimationConstraint
  (new R15) joints. Optional pivot (`HIP` = hip level for the R6 torso lean) and translation.
- `LustClipSpec` and `PlayerReactionSpec`: the poses and timings.
- `BuildLustClips`: rebuilds every clip into the Clips folder.
  - Run it in Edit from a fresh copy (require caches modules):
    `local f = game.ServerStorage.ClassAwakeningAuthoring:Clone(); require(f.BuildLustClips)(); f:Destroy()`.
  - The turn clip's first key is copied live from `Showcase.Medium.ShowcasePose` at t = 0.

| Clip | Rig | Length | Loop / priority | Markers | What it does |
|---|---|---|---|---|---|
| `LustAwakeningTurn` | R6 | 2.20 s | no / Action | Glance 0.85 | Starts exactly on the showcase pose, then hip pops left and right, tilts her head, flicks her hair, drops her arms and leans in. |
| `LustApproachWalk` | R6 | 1.10 s cycle | yes / Movement | — | Sneaky forward-leaning creep with bigger strides, hip and shoulder sway, bounce, and the head swaying side to side. About 2.7 × scale studs per second. |
| `LustSurpriseHug` | R6 | 2.60 s | no / Action | Hug 0.62, Whisper 1.25 | Deep crouch to anticipate, then a quick slide to his left (blind side): cheek beside his face, left arm round his side, right hand on his right shoulder. From 1.6 s she nuzzles, rocks and nuzzles again (no static hold). |
| `LustPossessionDissolve` | R6 | 1.90 s | no / Action | Glance 0.5, Dissolve 0.9 | Glance and a wink-nod to the camera, the hug loosens, she arches back, then rises with her arms opening wide (the effects fade her out). |
| `PlayerWaitIdleR15` / `R6` | both | 4.00 s cycle | yes / Action | — | Unaware wait: breathing, weight shift, looks right, down at the counter, then left. Plays from the first frame until the hug. |
| `PlayerHugReactionR15` / `R6` | both | 2.60 s | no / Action | — | Whole-body flinch (knees dip, shoulders up, arms jump out), shock hold, turns about 18° toward her with a slight lean away, hands fidget at his chest, a gulp, trembles, nervous breathing. |
| `PlayerPossessionReactionR15` / `R6` | both | 2.40 s | no / Action | Pulse 0.55, Settle 2.25 | Senses it, then at the pulse arches back with arms flung out and convulses; folds forward clutching his chest, then straightens. |
| `PlayerAwakenedR15` / `R6` | both | 4.60 s | no / Action | — | Looks at his right hand, turns it, clenches a fist, drops it, stands tall with a smirk and a head tilt, and breathes. Runs under the title. |

- **Player track order:**
  - the wait idle from the start;
  - at Lust's `Hug` marker, cross-fade (0.12 s) to the hug reaction;
  - at `ReactionAt`, to the possession reaction;
  - at its `Settle` marker, to the awakened clip (0.25 s).
- **The player is never frozen:** a test run showed his head moving every 0.5 s sample through the whole scene.
- **R15 player clips** now also pose LowerTorso, legs and feet (the knee dip). The legs counter-rotate the hip, so the
  feet stay planted.
- **Hug fit after the change:**
  - Lust's right hand stays 0.62 to 0.77 studs from his shoulder top.
  - The head centres are 1.07 to 1.29 studs apart during the hold, with a minimum of 0.96 at the moment she lands.
    The first version turned his head 31° toward her and got 0.82, so the turn was reduced to about 18°.

### Hug fit (tested in Play with the real R15 avatar)

- **Why no full two-arm wrap:**
  - R6 arms are straight 1-stud blocks and R15 upper arms hang right beside the torso.
  - Every two-arm wrap around the chest passed through the player's torso or upper arms.
  - The approved shape:
    - her left arm (camera side) wraps round his left side to his chest;
    - her right hand rests on top of his right shoulder;
    - her face is beside his, on the camera side.
  - Overlap test: her left arm touches nothing. Her right hand only rests on his shoulder top, and her torso only
    touches his back.
- **Scale:**
  - `s = clamp(restShoulderHeight / 3.82, 0.95, 1.4)`, where `restShoulderHeight` is the R15 rest-pose shoulder
    height above the floor.
  - Compute it from the rig attachments, not from the live pose, which changes with the idle:
    HRP.RootRigAttachment − LowerTorso.RootRigAttachment + LowerTorso.WaistRigAttachment −
    UpperTorso.WaistRigAttachment + UpperTorso.LeftShoulderRigAttachment, plus HipHeight + HRP.Size.Y / 2.
  - Test avatar: 4.43, so s = 1.16.
- **Placement:** the hug offset from `PlayerMark` to `LustHugMark` is multiplied by `s / ReferenceScale`, so bigger
  Lusts stand further back. Pose translations in the clips scale with the model (checked).
- **The player copy's joints are AnimationConstraints**, not Motor6D. Its pose comes only from playing a clip, so
  start the hug-reaction clip (its first key is the rest pose) as soon as the copy is built.

### Owner action: publish the 12 clips

1. In Studio, Explorer → `ReplicatedStorage.ClassAwakeningAssets.Lust.Clips`.
2. For each KeyframeSequence: right-click → **Save to Roblox**, creator **Jothem Studio** group, name = the clip name.
   Publish the KeyframeSequence itself, not an Animation that contains one.
3. Send the 12 IDs. They go into `ClassAwakeningConfig.CLASSES.Medium.Animations` (0 = unpublished). Verification follows: `GetKeyframeSequenceAsync`,
   `Length > 0`, Play on the real rig.

Until then, Studio plays them through `KeyframeSequenceProvider:RegisterKeyframeSequence` (Studio only). A live
server without IDs must skip the cinematic and show the normal summary.

## Cinematic controller (Phase 3)

### Pieces

- **`StarterPlayer.StarterPlayerScripts.LobbyClient.ClassAwakening`** (ModuleScript), client only:
  - `Find(results)` returns `index, classId` for the first result where `Kind == "Role"`, `New == true`, and the ID
    has a registry entry **whose sequence exists** (since 2026-12-11, so the Wrath entry is skipped until its sequence
    is built).
  - **Per-class since 2026-12-11 (Wrath Phase 1, Lust behaviour unchanged):**
    - Each registry entry now has `Marks = { Player, Meet }`, an optional `Stage` (a sub-folder of
      `RoleBoard.Awakening`; Lust has none and keeps using `Awakening.Stage/Cameras`), `ProxyClips` (the clip keys that
      play on the player proxy with the R15/R6 suffix), and `Color` (the title's ClassName colour).
    - `scene.Lust` is now `scene.Sin`, and the clone is named `<Assets>Clone` (still `LustClone`).
    - See [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md).
  - `Play(classId, { Counter = GachaCounter, Gui = gachaScreenGui, Alive = fn, Return = "Reveal" })` yields until
    done and returns `true`, or `false, reason`.
  - `Cancel()` cleans up at once. `IsPlaying()`.
  - Sequences are keyed by the registry's `Sequence` name. Lust uses `PlayfulPossession`. A future Sin adds a registry
    entry plus its own sequence function; nothing in the gacha changes.
- **`ReplicatedStorage.ClassAwakeningAssets.ClassAwakeningConfig`:** fades, ducking, caption and title tweens, and
  the `CLASSES` registry. The `Medium` entry holds the copy, the 3 lines, the animation IDs, clip names, path, scale
  rule, walk speed, every timing, the fade-out order and the camera moves.
- **`ReplicatedStorage.ClassAwakeningAssets.Lust`:**
  - `Effects.PurpleMist`: an Attachment with `Mist` (smoke, Rate 22) and `Motes` (tiny drifting particles,
    Rate 10). It goes on her torso and head.
  - `Effects.SoftTrail`: an invisible Part with a Trail and a small mist. It flies from her head to his chest in
    0.55 s.
  - `Effects.ChestPulse`: a 14-particle burst plus a PointLight, range 6, brightness up to 1.6.
  - `Audio` (Lobby v379): 9 non-voice sound effects from the licensed libraries. IDs and checks are in
    [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md). Volumes are set on each Sound; timings are in
    `CLASSES.Medium.Sounds`.
    - **Where they play:** clones go into the local `Workspace.ClassAwakening` folder, so they are 2D, local only,
      and stop when cleanup deletes the folder. They use the `Interface` group, so the ambience ducking leaves them
      alone.
    - **Preload:** the whole folder preloads in the background during setup.
    - **Cue sheet:**
      - `Open` whoosh at the blackout;
      - `Drone` fades in over 1.6 s and out with the title;
      - `Step` on each walk contact: it reads the walk track's half-cycle with `StepPhase` 0.08 and varies the
        pitch between 1.05 and 1.3;
      - `Grab` and the heartbeat start at the `Hug` marker. The heartbeat is `Beat` twice (the second at 0.7
        volume, 0.24 s later), every 0.95 s, quickening ×0.88 down to 0.55 s. Each beat is cut after 0.45 s.
      - `Shimmer` at MistAt;
      - `Wisp` at TrailAt;
      - `Pulse` at the chest hit, which also stops the heartbeat;
      - `Title` boom with the title card.
    - **Preview:** clip previews also play the steps (Walk), the grab and heartbeat (Hug), and the shimmer, wisp,
      pulse and heartbeat (Dissolve).
    - **Old whisper:** the Whisper and Breath voice sounds stay removed (backup in
      `ServerStorage.ScriptBackups.2026-12-10_RemovedLustWhisper`).
  - Textures are the engine's own `rbxasset://textures/particles/smoke_main.dds`; no Toolbox content.
- **UI in `StarterGui.GachaScreen`:**
  - `AwakeningFade`: a full-screen black Frame, ZIndex 50.
  - `Content.Awakening`:
    - `Caption` (TypeQuote) on a `CaptionShade` plate, both copied from the menu line.
    - `Title`, a CanvasGroup holding a brushed `Plate` and a `Stack` with Tag (TypeDisplay), ClassName (TypeDisplay,
      #966EA0), a rule, Role (TypeTitle) and Line (TypeBody).
- **`GachaCounter` additions**, all through its single existing render step:
  - `Frame(cf, fov, info, sway)`: a quiet fly to any CFrame.
  - `Cut(cf, fov, sway)`: an instant move.
  - `CutTo(markerName)`: an instant move to a counter camera marker.
  - `HideSelf(on)`: forces the real character's local fade to 1 while the camera is at the stage. It resets on unbind.
- **Camera markers re-tuned:** `Hug` (-57.2, 5.6, 64.1) FOV 48 and `Possession` (-57.0, 5.2, 64.9) FOV 44. The
  FOV 38 shot was too tight in Play.

### What `Play` does

1. **Preflight, nothing visible yet:**
   - Check the markers, cameras, overlay and showcase model.
   - Copy the player and Lust, held at LocalTransparencyModifier 1.
   - Load the 6 tracks; each must have `Length > 0` within 4 s.
   - Any failure returns `false` with no visual change.
2. **Black out (0.45 s):**
   - Hide the original Lust, her tag and other players' characters, locally.
   - `HideSelf(true)`.
   - Duck the playing SoundService sounds outside `Interface` to 25 %.
   - Show the copies. The Lust copy starts on the showcase pivot at the original's current idle time.
   - Cut to `Establish`.
3. **Fade in:**
   - The idle cross-fades into the turn (0.6 s).
   - The camera drifts to `Approach` over 3.6 s.
   - At 1.9 s the walk starts. She follows waypoint 01 → 02 → hug spot at 2.7 × scale studs/s, turning smoothly, and
     grows from 1.0 to the hug scale on the way.
4. **Hug:**
   - Camera to `Hug`.
   - The `Hug` marker starts the player's reaction.
   - The `Whisper` marker types one random line (caption only, no sound).
5. **Dissolve (from 2.2 s into the hug):**
   - Camera to `Possession`.
   - Mist on her torso and head at 0.85.
   - Arms fade at 0.9, torso, head and accessories at 1.1, legs at 1.3.
   - The trail leaves her head at 0.95.
   - Chest pulse and the player's jolt at 1.5.
   - Camera to `Final` at 1.95.
6. **Title:** after 0.5 s, fade in for 0.7 s, hold for 1.9 s, fade out for 0.5 s.
7. **Exit:** black out, clean up, `CutTo("Reveal")`, fade in, restore the ambience over 1.2 s.

### Cleanup

Cleanup runs on success, failure, `Cancel()` or `Alive()` turning false, and it is safe to run twice. It:
- stops and destroys the tracks;
- deletes the `Workspace.ClassAwakening` folder;
- restores every saved LocalTransparencyModifier and `Enabled` value;
- un-ducks the sounds and resets the overlay;
- turns `HideSelf` off;
- cuts back to the reveal shot only if the counter camera is still bound.

### Tests (Play, 1 client, standalone; separate GachaCounter and ClassAwakening instances drove the camera)

- **Full run:** `ok = true` in 13.6 to 14.4 s.
  - Afterwards: no folder left, the original Lust visible with her tag on, the fade hidden, the camera at the counter
    reveal shot, the ambience back to 0.1.
- **Screenshots:**
  - the opening shot;
  - the whisper (caption typing in Josefin Italic on the plate);
  - the title (fonts correct; the plate was added after this screenshot);
  - the possession look in a frozen lab (the half-faded Lust and the violet chest pulse).
- **Cancel during the hug:** everything restored in the same frame, the fade came back from black, and `Play`
  returned `false, ClassAwakeningCancelled`.
- **Missing camera marker:** `false, camera Hug` after 0.00 s, with no visual change.
- **`Alive()` turning false mid-scene:** cancelled and cleaned up.
- **Not verified by screenshot:** the mist on her head plus the drifting motes, and the title plate. Studio's 3D view
  captured black for the last few shots. Check these in Phase 4.

## Gacha integration (Phase 4, Lobby v376)

### Flow in `LobbyClient.GachaScreen.reveal`

1. The normal path runs first: Pulling → Revealing, the token toss, the reveal sound (+ RevealBoom for a Sin), and the
   keeper's reveal gesture.
2. **Since 2026-12-11 (Wrath Phase 4)** this step uses `ClassAwakening.FindAll(valid)`, which returns every
   strict new class that has a sequence, rarest first (`RARITY_ORDER`), then by batch position. `awaken` plays
   them one after another: each scene except the last passes `Hold = true`, so the screen stays black between scenes,
   and `ClassAwakening.Release(gui)` fades back in at the end. Details are in
   [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md). The original text follows.
   `ClassAwakening.Find(valid)` looks for a strict new class (`Kind == "Role"`, `New == true`, registered ID; only
   `Medium` is registered). If one is found, `ClassAwakening.CanPlay(id)` is true, and this client has not already
   played that class's awakening:
   - state `Awakening`; PULL x1, PULL x10 and LEAVE are disabled (the wardrobe and odds only open in Idle/Results);
   - wait `ClassAwakeningConfig.START_DELAY` (0.9 s), then stop the keeper's talk and slide the chrome and menu out;
   - `ClassAwakening.Play(id, { Counter, Gui, Return = RETURN_SHOT, Alive = same visit and still Awakening })`.
3. After it, the chrome and menu come back (`menuIn` types the normal result line), the normal summary shows, and the
   state goes to `Results`. The tokens stay on the counter as before and clear on OK or the next pull.

### Guards

- **Once per batch:** x10 checks the whole batch once, so a batch plays at most one cinematic.
- **Once per client session:** after the cinematic starts, `awakened[classId]` is set. A repeated or late result
  for the same class skips it.
- **No result is accepted during `Awakening`:** `onResult` only takes Pulling/Idle/Results.
- **Respawn:** `abort()` calls `ClassAwakening.Cancel()` before closing the counter.
- **Live without published clips:** `CanPlay` returns false outside Studio while any animation ID is 0. The live game
  skips the cinematic and shows the normal summary, with no UI flicker.
- **Nothing is granted or equipped.** The cinematic only reads the result the server already saved.

### Camera abstraction

`ClassAwakening` no longer calls the counter directly. A scene has a `View`:
- `counterView(GachaCounter)` is the real flow.
- `previewView()` is the Studio preview: it uses a Scriptable camera, restores the camera type, CFrame and FOV
  afterwards, and hides the real character with one render step.

## Animation preview panel (Studio only)

The panel lets you watch each clip before tweaking it. It only runs in Studio: its LocalScript returns at once when
`RunService:IsStudio()` is false, and the GUI ships disabled.

- **Pieces:**
  - `StarterGui.AwakeningPreview`: a Panel built from the gacha Summary's paint, title, rule, list and paint
    button, plus the `TypeLink`.
  - `StarterPlayer.StarterPlayerScripts.AwakeningPreview`: a LocalScript that builds the rows from config.
  - `ReplicatedStorage.ClassAwakeningAssets.AwakeningPreviewConfig`: rows, copy, camera distances, speeds, angles
    and the fake pull results.
  - `ReplicatedStorage.ClassAwakeningAssets.PreviewRigs.RigR15 / RigR6`: plain default rigs made with
    `CreateHumanoidModelFromDescription`, with their Animate scripts removed (0 scripts).
- **Full flow (fake result, no grant):**
  - The four buttons are PULL x1 NEW LUST, PULL x10 NEW LUST AT #5, PULL x1 DUPLICATE LUST and PULL x1 NEW WRATH.
  - Each one calls `GachaScreen.Preview(results)`, which opens the counter if it is closed and runs the real `reveal`
    with a client-side fake result.
  - No coins, no server call, no data.
  - The panel hides while the flow runs.
- **Clips:** one button per clip.
  - Lust's clips play on the Lust copy, with your avatar copy as partner.
  - The player clips play on your own avatar copy when the rig matches, otherwise on the dummy.
  - Hug and HugReaction play as a pair, using the real `Hug` marker.
  - Dissolve and PossessionReaction play as a pair, with the reaction at `ReactionAt`.
  - You can't preview single clips while the gacha counter is open.
- **Options:**
  - SPEED: 1x, 0.5x or 0.25x. Clip, walk and camera move speed all scale with it.
  - LOOP: on or off.
  - PARTNER: on or off. Off hides the other actor.
  - CAMERA: Scene (the cinematic markers), Front, Left, Back or Right. The fixed views are computed around
    `PlayerMark`.
  - STOP.
- **API:** `ClassAwakening.Preview(classId, key, options)`, with keys Turn, Walk, Hug, Dissolve, HugReaction and
  PossessionReaction.

### Tests (Play, 1 client; buttons pressed with simulated mouse clicks)

- **All 4 Lust clip buttons:**
  - The tracks ran end to end and held their last frame.
  - The hug reaction started at the Hug marker (0.62).
  - The possession reaction started 0.95 s after the dissolve.
  - Hug scale was 1.16.
- **R6 reaction:** played on the R6 dummy, since the test avatar is R15. PARTNER OFF hid Lust; the Front camera
  stood at +X of PlayerMark.
- **Walk at 0.5x with LOOP on:** restarted 3 times in 14 s.
- **STOP:** no folder left, camera back to Custom, the original Lust and her tag visible, own character visible.
- **Fake x1 new Lust:**
  - Toss, then the cinematic about 4 s later. PULL and LEAVE were disabled the whole time.
  - At about 18 s: chrome and menu back, summary `LUST / EPIC · CLASS · NEW / NEW`, pulls enabled.
- **Fake x10:** exactly 1 cinematic, after all ten tokens landed. The summary kept the server order with Lust at #5.
- **Duplicate Lust and new Wrath:** no cinematic. Normal lines ("Seems you have met this one before.",
  "Interesting...").
- **Respawn 6 s into the cinematic:**
  - Cleaned up: folder gone, camera Custom, gacha closed, original Lust visible, HUD back, ambience back at 0.1.
  - Without the cinematic, respawn also restores Custom.
  - Once, the camera stayed Scriptable after a respawn. This was the MCP test tool, not the game. The console says
    "The execute_luau changed camera type. Resetting from Custom back to Scriptable": when the game restores the
    camera while a monitoring script is running, the tool puts it back.
- **No console errors** from these scripts.
- **Not verified:**
  - anything visual: Studio's 3D view still captures black;
  - a real paid pull with a real server result (the server would need a fresh Lust owner);
  - a second player, phone, gamepad;
  - respawn during the approach and during the possession (only mid-hug was tested).

## Regression (Phase 5, Lobby v380)

Play, 1 client. Coins came from the admin `Coins` action; Studio has no DataStore access, so nothing was saved.

| Test | Result |
|---|---|
| Real paid x10 (server roll) | New Lust at #2 and a duplicate Lust at #6 in the same batch. **1 cinematic** (13.8 s), started after all 10 tokens landed. Summary in server order: #2 `LUST / NEW`, #6 `LUST / +300 XP`. `ClassOwned_Medium` true, selected `Class` still empty (**not equipped**). Coins charged once (the total adds up). |
| Two later real x10s and a real x1 | Duplicate Lust (XP 300 → 600) and Gluttony: **no cinematic**, normal duplicate line. |
| Fake: duplicate Lust / new Wrath / x10 | Tested in Phase 4. No cinematic for the duplicate or Wrath; x10 played once. |
| Respawn during the walk | Clean: no folder, camera Custom, gacha closed, original Lust and tag back, HUD back, ambience 0.1. |
| Respawn during the hug | Clean (Phase 4). |
| Respawn during the possession | Clean, including no stray mist, trail or pulse instances. The black fade frame was left `Visible` at transparency 1 (invisible, clicks still pass through). **Fixed:** it now hides on the fade tween's `Completed`. |
| LEAVE after the cinematic, reopen, pull | LEAVE restores the camera and HUD. Reopen works, a real x1 works, no replay. |
| Isolation (server view during a cinematic) | Server has no `ClassAwakening` folder, Lust is at her pivot with the tag on, the player's real character is not hidden, and no class is selected. All hiding is `LocalTransparencyModifier` on the client. |
| Phone (Device Simulator, iPhone 7 667×375) | Overlay fits the screen. **Found:** at Fit 0.32 the caption was about 8 px and the title's small lines about 6 px. **Fixed:** compact mode now scales the caption and shade 1.6× and the title 1.7× (the same rule as the gacha menu and summary). Re-test: caption about 13 px, title lines about 11 px, ClassName about 49 px, all on screen. |
| Gamepad | Code-checked only: pulls and LEAVE are `Interactable = false` during Awakening, and `focus(PullOne)` runs after it. No gamepad input could be simulated. |
| Console | No errors from these scripts in any run. |

- **Not tested:**
  - **A real second client.** Isolation is checked from the server side only; Studio's multi-client test can't be
    started through the MCP.
  - **Gamepad input.**
  - **Visuals.** The 3D view still captures black, except one phone shot of the results screen, so nobody has seen
    the scene by screenshot. Watch it in Play with the preview panel.
  - **Sound by ear.**
  - **Real published animation IDs.** The owner must publish the 12 clips.

## Next phases

3. ~~Controller~~ done (above).
4. ~~Gacha integration~~ done (above).
5. ~~Regression~~ done (above), with the gaps listed.
6. ~~Save and docs~~ Lobby v380. The final report (Indonesian) is
   [LUST_AWAKENING_FINAL_REPORT_ID.md](LUST_AWAKENING_FINAL_REPORT_ID.md).
