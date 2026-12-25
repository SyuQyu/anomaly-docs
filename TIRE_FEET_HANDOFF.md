# Don't stare: they crawl to you at the tire (customer clue A21, `TireFeet`)

Built 2026-12-25 (Aizu + Claude). Saved Gameplay v1008, the crawl in v1013, "don't stare" in v1022, not published.

## What the player sees

1. The customer's car has a flat tire. The player starts changing it. The camera crouches low, as on every tire job.
2. While the player pumps the jack, feet walk up on the other side of the car. They stop, wait, and turn their toes to the player. The footsteps can be heard. If the player
   is slow, the customer crouches, puts both hands on the floor and looks at the player sideways, then drops and crawls.
3. The player lines up the spare and tightens the nuts. The camera is close to the wheel, so the feet are out of sight.
4. The camera goes low again to put the car down. The customer is just crouching down (or already kneels there, if the player saw them crouch in step 2). The shop gets quiet.
   They drop on the belly, crawl closer arm by arm, drag one leg, duck under the edge of the car and lift their face next to the player.
5. **The player lowers the car in time:** the customer slides back into the dark. No jumpscare. After that everything is normal.
6. **The player keeps looking:** heartbeat, whisper, tilted head, flickering light, a short moment of dark with the face closer after it. Then they jump at the camera with a
   scream, black screen, gone. The job goes on, and they don't come back under this car.
7. In both cases the customer is an anomaly. **Quarantine.**

On a **car lift** step 2 happens while lining up the spare, because the car is only high enough by then.

**Look-alike:** some normal customers have a pair of empty boots standing behind the car. They never move.

**Mechanic:** he refuses both kinds of cars, so somebody has to do the tire by hand.

## Where it lives

| What | Path |
| --- | --- |
| All numbers | `ReplicatedStorage.Shop.TireFeetShared` |
| Flat tire, figure, boots | `ServerScriptService.ShopSystem.TireFeetService` (`Prepare`, `Parked`) |
| The whole scene | `ShopClient.TireFeetController` |
| Hook in the tire job | `RepairWheelController.Attach` (`Open`, `Step`, `Close`) |
| Low camera | `ShopClientConfig.WHEEL_CAMERA` and `WHEEL_CAMERA_LIFT`, the lines with `floor` |
| Where the old tire lies | `VehicleConfig.REMOVED_WHEEL_ALONG` |
| Templates | `ServerStorage.AnomalyTemplates`: `TireFeetFigure`, `EmptyBoots` |
| Crawl clips | `ServerStorage.AnomalyTemplates.CrawlClips.<character>`: `Crawl` (5.6 s, once) and `CrawlWait` (8 s, loop) |
| How the crawl is made | `ServerStorage.NpcMotionAuthoring`: `CrawlSpec` (the feel), `CrawlMotion`, `BodyMeasure` |
| Crouch and jump clips | same folders: `Crouch` (3.6 s, once: stand, kneel at 2.7 s, drop on the belly), `CrouchWait` (7 s, loop), `Lunge` (1.5 s, once) |
| How those are made | `NpcMotionAuthoring`: `StareSpec`, `StareMotion`, and `CheckStare` to measure floor and joints |
| Server side of the jumpscare | `RepairService.onStare`, action `TireFeetShared.STARE_ACTION` |
| Switch on the car | attribute `TireFeet` = name of the figure in `ReplicatedStorage.Shop.TireFeetFigures` |
| Mechanic refuses | attribute `MechanicRefuses` on the car, read by `StaffService` |
| Blackboard line | `BlackboardShared.SIGNS.TireFeet` |

## Rules

- **It is the customer's own body.** The server makes a copy of the customer in `ReplicatedStorage`. Each player's screen clones it only while that player changes the tire,
  and destroys it after.
- **The copy must have the same scale as the customer** (`figure:ScaleTo(source:GetScale())`, before the parts go in). Customer models are scaled to about 0.04. In a model
  with scale 1 the walk animation moves the hips 24 times too far and the feet leave the floor.
- **Use a `Weld` with a fixed `C0`** for the body, not a `WeldConstraint`. The offset of a `WeldConstraint` came out wrong on copied figures.
- `RepairWheelController` must not require `TireFeetController`. That makes a loop and the client does not start. `TireFeetController.Start` hooks itself in.
- **Decoys:** 50% of the other flat tire customers get the boots when the clue is on tonight's board, 12% on other nights (`DECOY_TONIGHT`, `DECOY_OTHER`). Never 0.
- No scene and no boots for `Training` customers (tutorial) or guests.
- The slipping jack scare never plays on a car with this clue.
- **The jumpscare does not ask `ScareDirector` for permission**, because the player causes it by staring. It does tell it (`Claim(player, "Loud")`), so 90 calm seconds follow.
  It uses the customer's own body, not the `Visitor()`.
- If a new car or a new lift comes in, look at the jack and lower steps once. Something may stand in front of the low camera.
- **Assets:** the boots mesh and its texture were made with Roblox Studio's own mesh generator. No Toolbox assets and no new sounds: the steps are the shop's own footsteps.

## The crawl

- **One pair of clips per customer.** Arms, belly and hats differ, so each clip is made from the real shape of that body. The hands stay in one spot while the body pulls past.
- **The clip moves the body, the root stands still.** `CrawlHead` on the clip folder says how far in front of the root the head ends, `CrawlStand` how high the root stands.
  `FACE.END` / `FACE.LIFT_END` then say where the head stops, measured from the wheel (minus = towards the player).
- **`TireFeetController` drives the time of the clip by hand** (`TimePosition`), so the same clip runs backwards when the car comes down.
- **The head looks at the camera live** (`NECK`, `AIM_MAX`). Under the edge of the car it ducks (`DIP...`), so hats don't go through the car. Not on a lift.
- **The figure waits under the floor until the clip is on the body** (`BELOW`). Without this it stands upright in front of the camera while the clip loads.
- **Places:** without a lift 4.5 studs from the wheel, clear of the jack at 2.6. On a lift under the raised wheel, clear of the steel bar on the floor.
- **Don't put these clips in a character's `Animations` folder.** Customers, staff and shoppers load every clip in there.
- **A new customer character** has no crawl yet and gets the one of `Character_Male_38` (`CLIPS_FALLBACK`). To make one: clone the `NpcMotionAuthoring` folder, then
  `BodyMeasure.Read(model)`, `CrawlMotion.Plan(rig, facts, CrawlSpec)`, `MotionRig.Compile` of `CrawlMotion.Crawl` (Action, once) and `CrawlMotion.Wait` (Action2, loop),
  `BuildNpcMotion.Upload`. Put both IDs and the two numbers in a folder with the character's name in `CrawlClips`.

## Don't stare

- **All times and strengths are in `TireFeetShared.STARE`.** The parts in order: `Walk`, `Stand`, `Down`, `Hold`, `Drop`, `Crawl`, `Warn`, `Strike`. Want more time before the
  jumpscare? Raise `WARN.SECONDS` or `HOLD`. Step 4 starts the crouch at `LOWER_FROM`, so nobody misses the face.
- **About 11 seconds** from the start of step 4 to the jump, about 19 at step 1.
- **Pressing the button always wins.** The moment the car goes down (`view.lowered`) the figure leaves, also one frame before the jump.
- **On a lift** they only stand and look during step 2. The crouch and the crawl come at the end.
- **Helpers** (`view.helper`) stop at the crawl. Only the player who does the job gets jumped.
- **During the jump** `RepairWheelController.Cover(true)` hides the task panel and blocks the button, `HudCover.Set("Stare", true)` hides the HUD. The HUD must go through `HudCover`:
  `ShiftController` turns `MainHUD` on again if you only switch it off.
- **`FaceUp` and `FaceOut`** on the clip folder say where the middle of the face is. The jump puts that point in front of the camera, so big hats and beards still fit.
- **The camera leans to the face** (`ZOOM`, `LEAN`). Without `LEAN` the zoom pushes the face behind the task panel on phones.
- **Light:** two short dips and one dark moment, no strobe. The jump is lit from below.

## Try it

Admin panel (F2 or ADM), "FORCE ANOMALY CUSTOMER", **Next customer: crawls to you at the tire**. Accept the job, find the flat tire with the gauge and change it. At
the last step don't press anything to get the jumpscare, or lower the car to stay safe. The blackboard only lists the clue on nights that picked it.
