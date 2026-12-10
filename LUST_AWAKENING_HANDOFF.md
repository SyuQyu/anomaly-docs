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

All 8 clips are KeyframeSequences in `ReplicatedStorage.ClassAwakeningAssets.Lust.Clips`. They are generated from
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
| `LustAwakeningTurn` | R6 | 2.20 s | no / Action | Glance 0.85 | Starts exactly on the showcase pose (0.000 difference tested), stops the sway, tilts her head, flicks her hair, lowers her arms. |
| `LustApproachWalk` | R6 | 1.10 s cycle | yes / Movement | — | In-place relaxed walk with hip and shoulder sway, head tilted. About 2.7 × scale studs per second. |
| `LustSurpriseHug` | R6 | 2.60 s | no / Action | Hug 0.62, Whisper 1.25 | Anticipation, then a quick slide to his left (blind side), cheek beside his face, left arm round his side, right hand on his right shoulder. |
| `LustPossessionDissolve` | R6 | 1.90 s | no / Action | Glance 0.5, Dissolve 0.9 | Playful glance to the camera, the hug loosens, she rises with her arms opening (the effects fade her out). |
| `PlayerHugReactionR15` | R15 | 2.60 s | no / Action | — | Startle (shoulders up, elbows bent, chest up), then the head turns toward her and holds. |
| `PlayerPossessionReactionR15` | R15 | 1.90 s | no / Action | Pulse 0.55 | Head back to front, chest jolt at the pulse, shiver, recover to neutral. |
| `PlayerHugReactionR6` | R6 | 2.60 s | no / Action | — | Same, for R6 avatars (no elbows). |
| `PlayerPossessionReactionR6` | R6 | 1.90 s | no / Action | Pulse 0.55 | Same, for R6 avatars. |

Start the player's hug reaction on Lust's `Hug` marker, and the possession reaction together with the dissolve clip.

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

### Owner action: publish the 8 clips

1. In Studio, Explorer → `ReplicatedStorage.ClassAwakeningAssets.Lust.Clips`.
2. For each KeyframeSequence: right-click → **Save to Roblox**, creator **Jothem Studio** group, name = the clip name.
   Publish the KeyframeSequence itself, not an Animation that contains one.
3. Send the 8 IDs. They go into `ClassAwakeningConfig.CLASSES.Medium.Animations` (0 = unpublished). Verification follows: `GetKeyframeSequenceAsync`,
   `Length > 0`, Play on the real rig.

Until then, Studio plays them through `KeyframeSequenceProvider:RegisterKeyframeSequence` (Studio only). A live
server without IDs must skip the cinematic and show the normal summary.

## Cinematic controller (Phase 3)

### Pieces

- **`StarterPlayer.StarterPlayerScripts.LobbyClient.ClassAwakening`** (ModuleScript), client only:
  - `Find(results)` returns `index, classId` for the first result where `Kind == "Role"`, `New == true`, and the ID
    has a registry entry. Only `Medium` is registered, so in practice this is the strict Lust rule.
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
  - No `Audio` folder. The Whisper and Breath sounds were removed; they are kept in
    `ServerStorage.ScriptBackups.2026-12-10_RemovedLustWhisper`.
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

## Next phases

3. ~~Controller~~ done (above).
4. Gacha integration (`Awakening` state).
5. Regression tests.
6. Save and docs.
