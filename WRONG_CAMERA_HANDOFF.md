# The camera is wrong (customer clue A16, `WrongCamera`)

Built 2026-12-24 (Aizu + Claude). Saved Gameplay v984, not published.

## What the player sees

1. The customer sits down on the bench. The player opens the laptop, then Cameras, then CAM 02, which films the laptop user from behind.
2. After 2 to 4 seconds the camera drifts to the player by itself and zooms in a little. The shop sound gets quiet.
3. The you on the screen turns around slowly, head first, and stares into the lens. The real you never moved.
4. The picture cuts out ("NO SIGNAL") for 1.9 s. No scream. Then all is normal again.
5. It repeats every 22 to 36 s while someone watches CAM 02, until you decide.

**Look-alike:** with some normal customers the camera drifts to you and the picture cuts out too, but you never turn around.

## Where it lives

| What | Path |
| --- | --- |
| All numbers | `ReplicatedStorage.Shop.WrongCameraShared` |
| Which customer has it | `ServerScriptService.ShopSystem.WrongCameraService` |
| The whole scene | `ShopClient.WrongCameraController` |
| Switch | attribute `WrongCamera` on `ReplicatedStorage.Shop.State`: `Turn` (clue), `Drop` (look-alike) or nothing |
| Camera moves, "is he on screen", hide the map | `CCTVController.Track`, `Films`, `Free`, `Clear` |
| Blackboard line | `BlackboardShared.SIGNS.WrongCamera` |

`CustomerService` tells it three things: `WrongCameraService.Seated`, `Called` (walks to the window) and `Left` (you decided, or the customer is removed).

## Rules

- **It uses the player's own avatar.** No copy is made. The joints of your own character are turned on your screen only, so nobody else sees it and nothing is sent.
- It works with the old joints (`Motor6D`) and the new ones (`AnimationConstraint`, the Avatar Joint Upgrade). The turn needs an R15 body.
- Each player gets the scene on their own screen when they watch CAM 02.
- **Decoys:** 50% of the other customers get the look-alike when the clue is on tonight's board, 12% on other nights (`DECOY_TONIGHT`, `DECOY_OTHER`). Never 0.
- **It waits** when the power is out, when another camera scare or anomaly is busy, and when CAM 02 can't see the player.
- No scene for `Training` customers (tutorial) or dancing guests.
- This is a quiet clue, not a jumpscare, so it does not ask `ScareDirector`.
- No new sounds or assets. The cut uses `FeedStatic` and `PowerClunk`, already in the game.
- If the laptop or CAM 02 moves, check that CAM 02 still sees a player who uses the laptop. If it can't, the clue never shows.

## Try it

Admin panel (F2 or ADM), "FORCE ANOMALY CUSTOMER", **Next customer: you turn around on CAM 02**. Accept the job, let the customer sit, open the laptop, Cameras, CAM 02
and wait. The blackboard only lists the clue on nights that picked it, so a forced one may not be on the board.
