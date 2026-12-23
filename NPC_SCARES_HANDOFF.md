# NPC scares: customers that frighten you without being anomalies

Gameplay place, built 2026-12-15 (Pandu + Claude). Overhaul backlog Phase 2: "NPC jumpscares that are not tied to the
car anomaly (neck stretching, odd behaviour)". Saved v740, not published.

## Rule (owner decision 2026-12-15)

**These are scares, not clues.**

- ~~Any customer can do them, normal or anomalous.~~ **Changed 2026-12-23 (owner decision, v905): only anomaly customers and
  anomaly shoppers do them** (`NpcScareShared.ANOMALY_ONLY`).
- They are not recorded as anomaly evidence and do not change the verdict.
- Only the scared player sees them. Everything happens on that player's client, and the real NPC on the server is not
  changed.

## The three scares

| Kind | When | What the player sees and hears |
| --- | --- | --- |
| `Neck` | Customer is still (waiting, queueing, looking at a shelf) | While you are not looking, the neck is already 0.9 studs long and the head faces you. When you look, it stretches to 2.8 studs over 1.5 s with a creak, holds, then snaps back with a bone crack and a small camera shake. A skin-coloured neck piece fills the gap. |
| `Turn` | Same still states | When you look at them, the head turns to follow you at 120°/s, up to 175°, so it goes on past the shoulder when you walk round them. A crack plays past 100°. After 5 s it snaps back with a crack and a light shake. |
| `Behind` | Still or browsing | A copy of the customer stands 2.6 studs behind you, facing you. It stays put while you turn on the spot, and only moves behind you again if you walk away from it. When you see it: sting, bone crack and a camera shake. 0.7 s later it is gone. |

If the player never looks within `LookWait` (15–25 s), the scare is cancelled without a sound.

## Beat rework for Neck and Turn (2026-12-16, saved v754, not published)

Both scares now use the beats from [JUMPSCARE_RESEARCH.md](JUMPSCARE_RESEARCH.md): it moves only while you are not
looking straight at it, freezes when you do, then hits once.

| Beat | What happens | Config (`NpcScareShared.KINDS.Neck` / `.Turn`) |
| --- | --- | --- |
| Creep | It only moves while it is in the edge of your view: between `EdgeDot` (0.35) and `LookDot`. Neck stretches up to `CreepMax` (1.4) at `CreepSpeed` (0.35 studs/s), and the `Stretch` creak plays at `CreakAt`. Turn rotates its head toward you at 30°/s, and the `Turn` creak plays past `CreakAngle` (100°). | `EdgeDot`, `CreepSpeed`, `CreepMax`, `CreakAt`, `CreakAngle` |
| Freeze | When you look straight at it, it stops dead and the ambience ducks to `Duck` (0.1). | `Hold` 0.5-0.8 s, `Duck`, `DuckSeconds` |
| Hit | One fast move with `Snap` and a camera shake. Neck shoots up to `HitRise` (2.8) in 0.1 s. Turn snaps its head the rest of the way to face you in 0.08 s. | `HitRise`, `HitSeconds`, `HitHold` 0.35 s, `Shake` |
| Return | It snaps back to normal and the sound comes back over `Unduck` (2 s). | `SnapSeconds`, `Unduck` |

- If you never look straight at it before `LookWait` runs out, it eases back to normal over `ReturnSeconds`, with no
  hit.
- `Behind` is unchanged.

**Code**
- `NpcScareController.neck` and `NpcScareController.turn` were rewritten.
- `HorrorController.Duck(level, seconds)` is new: it exposes the scare sound ducking.
- The old `PreRise`, `Rise`, `RiseSeconds`, `TurnSpeed` and `TrackSeconds` were removed.
- Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeNpcScareBeats`.

**Tested** in Play on a temp copy of StarterCharacter (root anchored). It was placed 55° off to the side, then moved in
front of the camera after 5-6 s, and the NpcScare remote was fired from the server.
- **Neck:**
  - The neck crept up about 0.75 studs over 2 s while at the side.
  - When looked at, it froze for 0.65 s, shot up about 1.2 studs in 0.1 s, held for 0.37 s, then snapped back in
    0.12 s.
- **Turn:**
  - The head turned at a steady 30°/s while at the side, up to the 175° limit.
  - When looked at, it froze for about 0.55 s, snapped in 0.08 s, held for about 0.4 s, then returned.
- No new console errors.

**Not tested:**
- A real customer NPC.
- The no-look timeout path.
- How the sounds feel.
- In the Neck test the creep stopped logging at about 0.75 studs instead of reaching 1.4. A wall probably blocked the
  edge raycast; this was not checked.

## When it happens

`NpcScareService` (server) checks every `CHECK_SECONDS` (12 s). For each player it needs all of these:

- `PLAYER_GAP` (150 s) has passed since that player's last NPC scare.
- `HorrorService.Ready(player)` is true: no scare of any kind in the last 70 s, and the shift has its first customer (since v906, was customer 2).
  This keeps them out of the tutorial.
- A `CHANCE` (0.2) roll passes.
- A customer in `Workspace.Customers` is within `RANGE` (34 studs), is alive, is not `TrainingCustomer`, and has not
  scared anyone in the last `NPC_COOLDOWN` (240 s).
- That customer's `State` is allowed for a kind. The kind is then picked by weight: Neck 3, Turn 3, Behind 2.

It then calls `HorrorService.Claim(player)`, so the other scares respect the gap too, and fires the `NpcScare` remote
to that player only.

The client skips the scare when:

- another NPC scare is running,
- the camera is not `Custom` (cutscene, close-up, CCTV), or
- the model is gone.

## Where things are

| What | Where |
| --- | --- |
| Tunables | `ReplicatedStorage.Shop.NpcScareShared` |
| Sounds and neck piece | `ReplicatedStorage.Shop.NpcScare` (`Sounds.Stretch / Snap / Turn / Sting`, `Neck` cylinder) |
| Remote | `ReplicatedStorage.Shop.Remotes.NpcScare` |
| Server picker | `ServerScriptService.ShopSystem.NpcScareService` (started in `ShopServer` right after `HorrorService`). `Force(player, kind, model)` is there for tests and admin tools. |
| Client | `StarterPlayerScripts.ShopClient.NpcScareController` (started by the `ShopClient` loader) |
| Shared gap | `HorrorService.Claim(player)` (new) |
| Camera shake | `HorrorController.Shake(strength, seconds)` (new public wrapper over the existing shake) |

How the client poses the customer:

- The neck and head pose is a client-only change to the Neck joint. With R15 `AnimationConstraint` that is
  `Attachment0.CFrame`, with `Motor6D` it is `C0`.
- The pose is restored exactly at the end.
- **Our own characters (`ServerStorage.NpcCharacters`, the real customers) have no Neck joint.** They are one skinned
  `Body` MeshPart with Mixamo bones, plus invisible welded helper parts. Before 2026-12-17 `jointOf` found no joint
  on them, so Neck and Turn silently did nothing on real customers (only the `StandIn` test rig moved). Now
  `boneJoint` runs first: it turns the `mixamorig:Neck` bone (`Bone.CFrame`) around world up for the head turn, and
  moves the `mixamorig:Head` bone up for the stretch. The skinned mesh stretches by itself, so no neck piece is added.
  Bone names: `NpcScareShared.BONES`. The `Motor6D` / `AnimationConstraint` path stays for R15 rigs.
- `Behind` clones the customer locally. Prompts, sounds, scripts and BillboardGuis are removed, and the parts are
  anchored and non-colliding.

Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeNpcScares` (HorrorService, ShopServer, HorrorController,
ShopClient loader).

## Tested (Play, 2026-12-15)

The test used the `StandIn` customer template, anchored in `Workspace.Customers`, with each scare fired through
`NpcScareService.Force`.

| Scare | Result |
| --- | --- |
| Neck | Pre-pose applied while unseen (rest 0.85 > 1.75). Looking at it stretched it to 3.45 with the head facing the camera (body turned 60°). The neck piece showed. After the snap: back to 0.85 and orientation 0, neck piece removed. |
| Turn | Body facing away. The head turned round until the face showed from the back, then snapped back to orientation 0. |
| Behind | The copy appeared 2.6 studs behind the player. It stayed put (moved 0.00) while the camera turned 180°, was seen (dot 0.94), and was removed 0.7 s later. |
| Cutscene | One Behind fired during a tutorial camera moment was skipped, as intended. |

- All four sounds load (`IsLoaded`).
- No new console errors, and no test objects left behind.

## Tested on our own characters (Play, 2026-12-17)

A real retail shopper (`RetailCustomerService.Spawn`, look `Character_Male_43`, state `WaitingInQueue`) was anchored
11 studs from the camera and each scare was fired through the real `NpcScare` remote.

| Scare | Result |
| --- | --- |
| Neck | In the edge of view the head bone rose 1.38 (`CreepMax` 1.4) and stayed. Looking straight at it: held 0.7 s, shot up to 2.76 above rest, held, snapped back, then reset to rest exactly (0.28). The jacket collar and neck stretch with the mesh. |
| Turn | Body facing away. The neck bone turned 36, 66, 96, 126, 151 degrees over 5 s and the face looked at the camera over the back. When caught it snapped and reset. |

- The white lines around the shopper's collar in the screenshots are the tutorial `ObjectiveHighlight` on the shutter
  panel behind it, not part of the NPC.
- No new console errors. Backup: `ServerStorage.ScriptBackups.2026-12-17_BeforeNpcScareBones`.

## Not tested / open

- The automatic picker in a real shift. It needs customer 2 or later, so it was not reached in the tutorial. Only
  `Force` was used.
- A seated customer on the bench, and a customer while an idle/act animation plays (the bone pose is added under
  the animation, so a big head animation may fight it).
- How it feels with real walking and turning, and the volume next to the real ambience.
- Multiplayer: by design only the scared player sees it.
