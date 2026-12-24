# Somebody in the parked car (customer clue A15, `StillInCar`)

Built 2026-12-24 (Aizu + Claude). Saved Gameplay v980, not published.

## What the player sees

1. The customer sits down on the bench. When nobody can see the car, a black shape with the customer's own body appears at the wheel. The cabin light goes on.
2. Within 14 studs its head turns slowly to the nearest player.
3. Look at it from the window (about 7 studs, half a second, and it must be facing you): the windows fog up, the seat is empty, one short horn beep, light off.
4. Opening one of the four doors while it sits there does the same.
5. It returns later, again only when nobody can see it, until you decide.

**Look-alike:** a dark hooded coat on the driver's seat of some normal customers. From far away it looks like a person. Up close it is an empty coat. It never moves.

## Where it lives

| What | Path |
| --- | --- |
| All numbers | `ReplicatedStorage.Shop.CarSitterShared` |
| When it comes and goes, coat, light, horn | `ServerScriptService.ShopSystem.CarSitterService` |
| Pose, head turn, "I looked at it", fog on the glass | `ShopClient.CarSitterController` |
| Templates | `ServerStorage.AnomalyTemplates`: `DriverShape`, `DriverCoat`, `CabinLight`, `SitterHorn` |
| Remote | `ReplicatedStorage.Shop.Remotes.CarSitter` (client says "seen", the server checks the distance) |
| Live figures | `Workspace.CarSitters` (not `AnomalyEntities`, other systems scan that one) |
| Where the coat hangs, per car | attribute `CoatRest` on `Root.DriverCushion` of each car in `ServerStorage.VehicleTemplates` |
| Blackboard line | `BlackboardShared.SIGNS.StillInCar` |

`CustomerService` tells it three things: `CarSitterService.Seated`, `Called` (walks to the window) and `Left` (you decided, or the customer is removed).

## Rules

- **Decoys:** 50% of the other customers leave a coat when the clue is on tonight's board, 12% on other nights (`DECOY_TONIGHT`, `DECOY_OTHER`). Never 0.
- The coat gets the same cabin light as the shape. If only one of them had it, the light would give the answer away.
- **A new customer car** needs `DriverWheel`, `DriverCushion`, `DriverFloor` on its `Root` (see `DriverPose`) and a `CoatRest` (Vector3: up in Y, back in Z). Put it on
  the normal and the `Physics` version. Without `DriverCushion` the car simply never gets the shape or the coat.
- The windows that fog are all parts named `..._Glass`.
- No shape and no coat for `Training` customers (tutorial) or dancing guests.
- This is a quiet clue, not a jumpscare, so it does not ask `ScareDirector`.
- The horn is the sound the game already used for customers, only shorter.

## Try it

Admin panel (F2 or ADM), "FORCE ANOMALY CUSTOMER", **Next customer: somebody in the parked car**. Accept the job, let the customer sit, and walk away from the car
(9 studs or more, or look away). The blackboard only lists the clue on nights that picked it, so a forced one may not be on the board.
