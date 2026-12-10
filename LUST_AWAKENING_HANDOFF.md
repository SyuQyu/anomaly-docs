# Lust Awakening: first-acquisition cinematic (Lobby)

A short, local-only scene that plays when a player gets LUST (internal class ID `Medium`) from the gacha for the first
time. Lust walks over from her showcase spot, hugs the player from behind, whispers, dissolves into purple mist that
enters the player's chest, and then the normal gacha summary shows.

Status: **Phases 1 and 2 of 6 done** (stage, markers, the 8 clips and the paired hug test). No gameplay code yet.
Lobby v368. The clips are **not published**: they play in Studio only (see "Owner action").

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
- Audio: whisper 9126213995 (Pro Sound Effects, approved in Gameplay `HorrorSounds.Whisper`) plus a caption. The laugh
  goes in only if a licensed clip passes the asset gate.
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
3. Send the 8 IDs. They go into the Phase 3 config. Verification follows: `GetKeyframeSequenceAsync`,
   `Length > 0`, Play on the real rig.

Until then, Studio plays them through `KeyframeSequenceProvider:RegisterKeyframeSequence` (Studio only). A live
server without IDs must skip the cinematic and show the normal summary.

## Next phases

2. ~~Animations~~ done (above). Publishing is pending (owner).
3. `LobbyClient.ClassAwakening` controller, effect templates in `ReplicatedStorage.ClassAwakeningAssets.Lust`, and a
   config ModuleScript with a registry keyed by class ID.
4. Gacha integration (`Awakening` state).
5. Regression tests.
6. Save and docs.
