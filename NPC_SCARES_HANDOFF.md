# NPC scares: customers that frighten you without being anomalies

Gameplay place, built 2026-12-15 (Pandu + Claude). Overhaul backlog Phase 2: "NPC jumpscares that are not tied to the
car anomaly (neck stretching, odd behaviour)". NOT saved yet, not published.

## Rule (owner decision 2026-12-15)

**These are scares, not clues.**

- Any customer can do them, normal or anomalous.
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

## When it happens

`NpcScareService` (server) checks every `CHECK_SECONDS` (12 s). For each player it needs all of these:

- `PLAYER_GAP` (150 s) has passed since that player's last NPC scare.
- `HorrorService.Ready(player)` is true: no scare of any kind in the last 70 s, and the shift is past customer 2.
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

## Not tested / open

- The automatic picker in a real shift. It needs customer 2 or later, so it was not reached in the tutorial. Only
  `Force` was used.
- Real customers with their animations and looks (only the `StandIn` template was used). A seated customer on the
  bench is the main case for Neck and Turn.
- How it feels with real walking and turning, and the volume next to the real ambience.
- Multiplayer: by design only the scared player sees it.
