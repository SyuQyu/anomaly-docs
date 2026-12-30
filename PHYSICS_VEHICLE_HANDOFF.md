# Physics NPC car: prototype handoff

Status on 2026-11-27 (Aizu + Claude), Gameplay place, not published:

- **Saloon customers now physically drive in.** A Saloon customer without a flat tyre arrives in `SaloonPhysics` and
  drives the arrival leg itself (see "Live arrival" below).
- **Bay drive is physical too (2026-11-29):** it backs into its bay and parks nose out (see "Bay leg" below).
- **Still on the old mover:** inspection/repair (car frozen), the drive out of the bay and departure. The physics
  car is "frozen" into one rigid anchored body for those.
- **Estate and Roadster are physics too (2026-11-29):** `EstatePhysics` / `RoadsterPhysics` built with
  `assets/vehicles/physics_convert.lua` (SaloonPhysics as reference). Only flat-tyre customers still use the old
  cars and the old mover.

## Natural driving (2026-12-23, Aizu + Claude, Gameplay v855, not published)

Replaces the older route and speed notes below where they differ.

- **One path for every vehicle.** `PhysicsVehicle.CarPath` plans the line of the rear axle, so a car turns like a car and
  never slides sideways. `VehicleService` tests the car's box along the path (`clearance`) and takes the first shape with no
  hit.

  | Route | Function | Shape |
  | --- | --- | --- |
  | Arrival | `CarPath.Through` | smooth line through the markers |
  | Into a bay | `VehicleService.BayRoute` | forward past the bay, then reverse in (radius 22-27) |
  | Leaving | `VehicleService.ExitRoute` | one turn, or a lane change when the car already faces the road's way |
  | Shopper parking | `VehicleService.ParkRoute` | late lane change that ends in the spot |
  | Shopper leaving the yard | `VehicleService.BackOutRoute` | the way in, reversed |

- **Always use `ExitRoute` / `ParkRoute` for a sideways move.** `Through` makes a tight kink (radius 5-13) at the start or
  end of one.
- **Two followers for the same path:** `PhysicsDriver` (physics cars) and `rail` in `VehicleService` (flat-tyre cars, shopper
  cars, trucks, and any physics car that gets stuck). Both use the same speed plan: slower in bends, soft start, soft stop.
- **People:** `watcher` in `VehicleService` serves both followers. It only looks at the space between the car and its stop
  point (`PEOPLE_PAST_END`), so a player at the counter no longer stops an arriving car 2 studs short.
- **Tunables:** `PhysicsVehicleConfig.PATH` (radii, `MERGE_*`, `LATERAL_ACCEL`, `ACCEL`, `DECEL`) and `.DRIVER`; speeds in
  `ShiftConfig`, `TowConfig`, `RetailCustomerConfig.CAR`, `DeliveryConfig.TRUCK`.
- **New car template checklist:** attachments `DriverWheel` (attribute `Radius`), `DriverCushion` (`Roof`, `HalfWidth`) and
  `DriverFloor` under `Root`, in both the plain and the `Physics` template. The plain one also needs `WalkBlock`: invisible
  part, CanCollide off, **CanQuery on** (pathfinding ignores it otherwise), `PathfindingModifier` label `Vehicle`, and a
  `CarWeld` WeldConstraint to `Root`. Without the weld the car floats 2.4 studs up.
- **Tow truck driver (since v1243):** `VehicleTemplates.TowTruck.Root` has the same three driver attachments and a `DriverSeat`. `TowService` seats
  `StaffTemplates.TowDriver` (`TowConfig.DRIVER`). A new tow truck model needs them too, or it drives empty.

## Flat tyre (2026-12-23, Aizu + Claude, Gameplay v865, not published)

- `VehicleService.SetFlat` swaps the wheel's `Tire` for a clone of `Shop.RepairAssets.FlatTire`: one skinned mesh with 73 bones
  (a rim bone, and 24 each for the tread and both sides).
- **Shape:** `ReplicatedStorage.Shop.FlatTireShape` (server and client). `DROP` 0.32 is how far the rim sinks, `BULGE` 0.19 how
  far the sides push out, `REMOVED_SQUASH` 0.4 how much sag stays when the wheel lies on the floor.
  `VehicleConfig.FLAT_DROP` reads the same `DROP`, so the car leans exactly as far as the tyre sinks.
- **Rolling:** `ShopClient.WheelController` turns the flat like any other wheel and moves the squashed part back to the ground
  every frame. Tunables: `ShopClientConfig.FLAT_RANGE`, `FLAT_DRAG*`. About 0.06 ms per frame, only while the car moves and
  within 130 studs.
- **Mesh:** made by `ServerStorage.FlatTireAuthoring.BuildFlatTire` (2304 vertices, 4464 triangles). Rebuild and upload it
  there if the shape must change. The bones in `FlatTireShape` and in the mesh must match.
- **Not tested:** the nut minigame on it, a towed car with a flat, and every car model.
- **Half flat (v1120):** the car attribute `FlatSquash` (1 = flat, 0 = full) scales the sag for soft tires. Use `VehicleService.SetSquash`. Details: [TIRE_PUMP_HANDOFF.md](TIRE_PUMP_HANDOFF.md).

## Cars stop for people (2026-12-15, Pandu + Claude)

- **Problem (Aizu):** cars drove through NPCs and players.
- **Audit:**
  - Physics legs (arrival, bay, release) were already fine. `CustomerCars` collides with `Default` and `StaffNpc`,
    and `PhysicsDriver`'s scan yields for a body.
  - The old kinematic mover (`VehicleService.DriveAlong` when `ShouldDrive` is false) passed through people. It
    drives flat-tyre cars, any car after `PhysicsFallback`, the delivery truck and the tow truck. While driving, its
    parts are in `DrivingCar`, which collides with nothing.
- **Fix, in the kinematic branch of `DriveAlong` only:**
  - Every `PEOPLE_CHECK_SECONDS` (0.15) it checks a box `PEOPLE_LOOKAHEAD` (3) studs deep in front of the car (behind
    it when reversing). The box is the car's width plus `PEOPLE_SIDE` (0.5) on each side.
  - It reacts to a part whose Model has a living Humanoid that is not sitting and is not inside the car.
  - When one is found, the pace eases to 0 (`PEOPLE_BRAKE_RATE` 8) and the car gets the `WaitingForPeople`
    attribute. The pace comes back once the box is clear.
  - After `PEOPLE_GIVE_UP` (20) s of waiting in one leg, it stops checking and drives on, so a player standing still
    can't stall the shift.
  - The car still doesn't push people physically: a kinematic car that collides would fling them.
- **Files:** `VehicleService` (`peopleShape`, `personIn`) and `VehicleConfig` (`PEOPLE_*`). Backup:
  `ServerStorage.ScriptBackups.2026-12-15_BeforeCarYield`.

### Tested (solo Play, server)

| Case | Result |
| --- | --- |
| Kinematic Estate, player ahead, forward | stopped 2.8 studs short, went on when the player stepped aside, arrived |
| Kinematic Estate, player behind, reverse | stopped 3.6 short, arrived |
| Kinematic Saloon, staff Mechanic NPC ahead (lookahead 5, first run) | stopped 5.4 short, arrived |
| Kinematic Estate, player never moves | waited 20 s, then drove through, arrived in 29 s |
| Physics Saloon, player ahead | `Yielding` → `Blocked` 3.3 short, player pushed 0.00, `Driving` again once clear |

- No errors.
- **Not tested:**
  - delivery and tow trucks with someone in the way;
  - a customer NPC walking;
  - multiplayer;
  - a person approaching from the side mid-turn. The box only looks along the car's current heading.
- **Horn (since 2026-12-30):** a player in the way gets three honks, then the car drives on and throws them aside (`CarHornService`, `Shop.CarHitConfig`). NPCs only make it wait.
- **Lift parts (since 2026-12-30):** everything on the lift stays in the collision group `CarLift`, or cars get stuck when they reverse out.

## Bay 1 blocked by a traffic cone (2026-12-15, Pandu + Claude)

- **Symptom (Aizu):** a car entering the shop got stuck, then jumped in.
- **Cause:** the decor cone `Workspace.Traffic.Traffic` stood at (-80.8, 73.8), 3.5 studs outside bay 1's door.
  - Bay 1's opening is z 59.1–74.8, between the rails at x -84.3.
  - On the last reverse leg, every physics car's scan saw the cone behind it. The car went to `Yielding`, then
    `Blocked`, and after about 39 s the kinematic fallback (`PhysicsFallback`) slid it into the bay.
- **Fix:** no code changed. The cone moved to (-81.2, 79), in front of the pillar between the two bays
  (z 74.8–83.1). Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeConeMove`.
- **Harness:** a temp server Script spawned each template at `CustomerVehicleStop` and set
  `CustomerState = VehicleMovingToBay`. It drove `VehicleService.BayRoute` legs through `DriveAlong` at 9 forward and
  7 reverse, the same as `moveToBay`.

| Run | Before | After |
| --- | --- | --- |
| Bay 1, all 10 templates | 10/10 `Blocked` on leg 3, fallback, 48–52 s | Estate, Roadster, Negotiator, Urban: physical, 24–27 s, 0.17–0.21 off, ≤0.5° |
| Bay 2 | Estate, Roadster, Saloon, Riverside, Kiri: physical, 27–31 s, 0.17–0.19 off | Murphy, Milano: physical, 29 s |

- No script errors in any run.
- The "then errored" part of the report was not reproduced: no error fired during a stuck run.
- **Not tested:**
  - the full customer flow after the move;
  - departure;
  - a player standing in the apron;
  - the remaining 6 templates in bay 1 after the move.
- **Watch out:** anything placed on the apron in front of the bay doors (x -84 to -60) blocks the physics bay legs.
  Build mode's `Blocked.Bays` zone does not cover the apron.

## Wheels, the yard and the supplier truck (2026-12-28, Aizu + Claude)

- **Which wheels turn:** `ShopClient.WheelController` turns every `WheelMotor` on cars in `Workspace.Vehicles` **and** `ShopSetup.RetailCars` (`ShiftShared.RETAIL_CARS_FOLDER`). A car in any other folder does not get turning wheels. A car that moves into the tow truck stays tracked.
- **Being towed:** the car gets the attribute `FrontLifted` (`ShiftShared.LIFTED_ATTRIBUTE`). The front wheels then stand still, the rear wheels turn.
- **Physics car on the hook:** `PhysicsCarService.Tow` keeps the wheels on their `WheelMotor` and only frees the root. Do not go back to `Release` there: the tow truck moves by position, so free wheels feel no speed and drag.
- **`VehicleTemplates.BoxTruck`** has real wheels now (Estate tire and rim, dark disc behind the spokes). They cover the wheels that are part of the truck's body mesh. `Root` is 0.2 high, so its bottom is at the bottom of the wheels.
- **The yard:** `Markers.Retail.Parking.Spot1` has the attribute `Yard`. For such a spot the marker is where the **nose** of the car stops, not its middle (`VehicleService.FrontOf`). The car first moves to the near lane (`Markers.Retail.YardLane`), then swings in with `CAR.YardSwing` (radius, turn, ramp, tail). `ParkRoute(start, spot, car, swing, lane)` joins both parts with `CarPath.Join`. The car leaves with `VehicleService.BackOutRoute` to `Markers.Retail.BackOut` (the way in, reversed). There is only this one spot: the old far `Spot2` on the road is removed, the next shopper waits until `Spot1` is free (`waitForSpot`).
- **Waiting for cars:** a car with the attribute `YieldsToCars` also stops for other vehicles (`YIELD_WIDTH`, `YIELD_GIVE_UP` in `VehicleConfig`). Set on parts customers and the supplier truck. Repair cars do not have it.
- **Keep free:** x -76 to -67, z 30 to 55 (parked car) and the curve from there to the road at z 55 to 112. Also keep x -90 to -67, z 26 to 36 empty: that is the only way behind the garage on this side. Delivery boxes no longer stand there (see "The courier").
- **Engine sound:** `ShopClient.VehicleAudioController` listens to `Workspace.Vehicles` and `ShopSetup.RetailCars`. `RetailCustomerService` switches the engine on and waits `VehicleConfig.ENGINE_START_DELAY` before the car leaves. A vehicle only has sound when its template has an `EngineSound` in `Root` (all of them do, the supplier truck since v1168).

## Headlights (2026-12-28, Aizu + Claude, Gameplay v1187)

- In every template in `ServerStorage.VehicleTemplates` and in `NightEventAssets.StrangerCar`: attachment `HeadLight` with one SpotLight (Brightness 5, Range 60, Angle 75, 3 degrees down) and two `HeadBeam` beams from the lamps. Shadows are on, so the light does not go through walls. One light per car and only while it drives, so phones never see many at once.
- `CarBodyService` switches them: on while the car drives, off when it is parked. Every service that moves a car calls `CarBodyService.SetLights(car, "Drive" | "Reverse" | "Off")`.
- A new car template needs the `HeadLight` attachment with the light and both beams: copy them from another car and move them to its lamps.

## The courier (2026-12-28, Aizu + Claude)

- **Code:** `ShopSystem.DeliveryService` owns the orders and box places, `ShopSystem.CourierService` moves the courier, `ShopClient.CourierPoseController` moves his body, the boxes and the truck door on each player's screen, `Shop.CourierPose` holds the pose math. All numbers are in `Shop.DeliveryConfig.COURIER`.
- **Models:** `ServerStorage.StaffTemplates.Courier` (tag `CarriesBoxes`). The truck's back door is the part `RearDoor` in `VehicleTemplates.BoxTruck.Van`. Without that part or the courier the boxes are placed directly.
- **Box places:** `Markers.Delivery` (inside, 3 piles) and `Markers.DeliveryOutside` (2 piles, used when the bay shutters are closed). The attribute `Stand` on the folder says where he stands, seen from the pile. More markers = more piles.
- **Shutters:** he only walks through when `ShopFrontService.IsFullyOpen("Bays")` is true. `IsOpenNow` is already true while they are still moving, then he gets stuck.
- **Cars:** he is in `Workspace.Staff`, so cars stop for him like for any person.
- **Server and client:** the server only sets attributes and the end position, the client animates in between. On the courier: `Hands` (`DoorUp`, `DoorDown`, `Hold`). On a box: `GlideTo` + `GlideSeconds` while it is lifted or put down, `Rest` while it is carried. On the door: `ShutSize`, `ShutFrame`. A carried box hangs on a `Weld` called `Held`; it does not collide until it stands.
- **Body:** the pose bends exactly as far as the hands need to reach (`CourierPose.Need`). `POSE.Lean` is for high boxes, `POSE.Squat` for low ones, first entry = 1 box, second = 2 boxes. After changing them, check that the head stays outside the box.
- **Never set his `CFrame` after a step.** The client sees it as a jump and the body slides after it.
- **Keep free:** x -122.5 to -113.9, z 52 to 57 (boxes and standing room), and x -84 to -79, z 74 to 84 next to the cone. The left side of the parked truck has no walking path, so he gets out on the road side.
- **If something goes wrong** (no path, courier gone), the boxes that are left are placed inside directly. An order is never lost.

## Doors (2026-12-29, Aizu + Claude, Gameplay v1263)

The Sketchfab cars were cut wrongly at import: door triangles were left in the `Body_*` meshes and body or seat triangles ended up in the doors.
Seven cars have new meshes (`<Car>` and `<Car>Physics` share them). Kiri and Riverside have four new parts, `Door_*_Underbody` (the inside of the door).

Check this for every new car, with all doors open 70 degrees:
- Nothing of the door stays in the doorway, and nothing of the seat, pillar or floor swings with the door.
- The door has closed edges. A single outer sheet looks hollow from behind.
- The front hinge sits at the front edge of the door, just inside the paint. Model space, x is mirrored for the right side: Murphy (-4.2, z -4.38),
  Urban (-3.82, z -4.24), Estate (-3.93, z -4.04), Saloon (-4.04, z -4.48).

When you replace a mesh on a template:
- Put the model in Workspace, destroy the part's `CarWeld`, use `ApplyMesh`, then set `Size` **and** `CFrame` (the centre moves), then make a new
  `CarWeld` from `Hinge` (doors) or `Root` (body) to the part.
- When you move a hinge: set the hinge `CFrame` and `HingeMotor.C0`, redo every `CarWeld` in that door, and keep the world position of `PanelPrompt`.
- Do the same on the `Physics` twin (`Massless = true`, `CollisionGroup = "CustomerCars"`).

## Parking height, freeze and top supports (2026-12-03, Aizu + Claude)

- **Bay height.** Templates have their pivot at tyre contact, but `CustomerVehicleStop` and `Bay1-3CarSpot` are at Y 0.2
  over a floor at 0.0, so `moveToBay`'s snap parked every car 0.2 high. `moveToBay` now calls
  `VehicleService.SettleOnFloor(car)` after `Rebase`: `PhysicsCarService.ResetPose` puts a frozen physics car's wheel
  colliders and knuckles back to their template offsets, then the car and its rest pose drop by the smallest
  wheel-to-floor gap (raycast; lifts, vehicles, customers, characters ignored; `VehicleConfig.SETTLE_*`).
  A car with a flat settles on its real good-tyre bottoms (`SettledOnFlat`) and settles again on its rest pose once the
  flat is fitted and the car is back at level 0. Measured after the fix: all tyres -0.017..+0.005 from the floor.
- **Freeze** zeroes the assembly's velocity (an anchored car kept its last velocity and carried players like a
  conveyor) and switches on `<Car>.TopSupport` (thin massless blocks fitted to hood, windscreen, roof, rear glass,
  trunk); `Release` switches them off, so they never collide while driving.
- **RoadsterPhysics** FR/RL/RR Tire and Rim now have their `PhysWeld` to the Collider (only FL had it).
- **RemoveWheel** resets the wheel Model's pivot to its hub before moving it (the old mover leaves nested Model pivots
  at the spawn point) and lays it on the raycast floor.
- Real shifts: RoadsterPhysics bay legs drove physically with no fallback. Details in PROGRESS.md 2026-12-03.

## Live arrival (2026-11-27)

| Thing | Path |
|---|---|
| Physics Saloon | `ServerStorage.VehicleTemplates.SaloonPhysics` (built from `Saloon` like the Sedan prototype; doors, hood and trunk still swing; RWD profile `Saloon`) |
| Bridge | `ServerScriptService.ShopSystem.PhysicsCarService`: `TemplateFor`, `IsPhysics`, `CanDrive`, `ShouldDrive`, `Freeze`, `Release`, `Drive`, `WheelBottom` |
| Settings | `VehicleConfig.PHYSICS_*` |
| Physics approach path | `Workspace.ShopSetup.Markers.Arrival.PhysicsArrivalPath` 1–5 (new). The old `ArrivalPath` is untouched and still used by the other cars. |
| Backups | `ServerStorage.ScriptBackups.2026-11-27_BeforePhysicsArrival` (VehicleService, VehicleConfig, ShiftService, CarBodyService) |

### How it works

- **Spawn:** `VehicleService.Spawn` uses `PHYSICS_TEMPLATES[template]` when `PHYSICS_ENABLED` and the customer has
  no flat tyre.
  - The car is frozen straight away: wheels and knuckles get a `CarWeld` to `Root`, and `Root` is anchored.
  - So `PivotTo`, `Prepare` and the rest of the spawn code work as before.
- **Arrival:**
  - `ShiftService.serve` uses `PhysicsArrivalPath` for a car that `CanDrive`.
  - `VehicleService.DriveAlong` hands the leg to `PhysicsCarService.Drive` when the car's `CustomerState` is in
    `PHYSICS_DRIVE_STATES` (only `VehicleArriving` today).
  - `Drive` waits `PHYSICS_SETTLE_FRAMES` (2) physics frames, releases the car, and drives it with `PhysicsDriver`.
  - On `Arrived` it freezes the car again where it physically stopped.
- **Fallback:** if a physics leg ends any other way (for example `OffRoute`), the car gets `PhysicsFallback` and
  finishes the same leg with the old mover.
- **Ride height:** the old mover's `groundOffset` uses `PhysicsCarService.WheelBottom` for physics cars, the lowest
  ball-collider bottom.
- **Collision groups:**
  - New `CustomerCars` (physics car parts) and `CarPassThrough`; the two collide with nothing of each other.
  - Two roadside trees (`Workspace.Tree...Mesh_AlpTrees4.MeshPart` at (−9.5, 122) and (−12.8, 216.5)) are now
    `CarPassThrough`. Players still collide with them as before.
  - The driver's obstacle box-cast uses the car's own collision group.

### Problems found and fixed while wiring

1. **Flung at spawn (same frame).**
   - Releasing the car in the same frame it was spawned and moved threw it 200 studs. Two frames' wait is calm
     (tested both ways).
   - Also: `AssemblyMass` reads as infinite right after unanchoring, so the controller now adds up mass and centre of
     mass from the parts.
2. **Tree collision boxes on the road.**
   - Those two trees use CollisionFidelity Box, so an invisible box reaches into the road at z 210–235 and z ≈ 140.
   - Old cars never noticed: their `DrivingCar` group collides with nothing.
   - Fixed with the collision groups above. The trees' shape and their collision with players are unchanged.
3. **Old route too tight for a real car.**
   - The old markers need a 22-stud lane change in about 35 studs, then only 17 straight before the stop.
   - The car crawled at 1–2 studs/s and stopped 3.9° off parallel.
   - The new `PhysicsArrivalPath` drifts toward the stop lane early: it stays 2.4 studs off the chain-link fence at
     x ≈ −67 (z ≥ 152), and leaves 26 studs of straight.
   - Corners are now rounded with the car's real turning radius (`CORNER_RADIUS_SCALE` 1.2 × wheelbase ÷ tan(lock ×
     margin)).
4. **Floating in the bay.**
   - The old mover sized ride height from the bounding box. A rolled ball/tyre's tilted box hangs ~0.6 lower, so
     the car sat 0.56 studs above the floor.
   - Fixed by `WheelBottom`; wheels now 0.00–0.04 off the floor.

### Tested (solo Studio Play)

The test temporarily forced every template to `SaloonPhysics` and the fault to DeadBattery. Both were put back.

- **Arrival** (two identical runs):
  - About 12 s from spawn to stop, top speed 24.6.
  - Stopped 0.16 studs short of `CustomerVehicleStop`, 0.08 sideways, heading 0.45–0.56° off.
  - Peak roll 0.6°, pitch 0.2°.
  - No fallback used, wheels on the road.
- **Full visit:** customer got out, dialogue, job accepted, bay drive into bay 1 (centred, wheels on the floor),
  verified (temporary script), called, paid, released, reversed out, departed, car removed.
- No console errors from these scripts.
- **Not seen again:** one earlier run had a single 12° pitch jolt near (−55, 120). Nothing solid was found there,
  and the next three runs never repeated it.

### Not tested / not done

- A natural random Saloon customer with the normal settings. Only the forced mapping was run; the code path is the
  same.
- Quarantine fade-out on a physics car.
- Declined customers' departure.
- Multiplayer and phones.
- **Wheels don't spin on bay / departure legs:** those legs use the old mover on the frozen car, and the old
  client wheel spinner only knows the Motor6D wheels.
- **Next phases:** add `VehicleMovingToBay` / `VehicleReleased` to `PHYSICS_DRIVE_STATES` once the bay and
  departure paths are made drivable (reverse-out, the turn into bays facing −X). Then convert Estate and Roadster.
  Bay leg done 2026-11-29 (reverse-in, see below); departure still on the old mover.

## Bay leg: reverse-in, nose out (2026-11-29, Syu + Claude)

The physics Saloon now drives itself from `CustomerVehicleStop` into its bay and **backs in**, parking nose out.

### Why reverse in

A forward turn into the bays does not fit (measured):

- The rolling-door rails (`Garage.Rolling.RollingGate.Part`, x −84.3) leave 15.7 studs per bay (bay 1 z 54.2–69.9,
  bay 2 z 78.2–93.9, bay 3 z 102.2–117.9). Body (`MainCollision`) 7.4 × 20.6, 9.3 × 21.9 with mirrors, so the car must
  be straight and centred before it reaches x −84.5.
- The Saloon turns at ~27 studs (driver plan; 23 measured at full lock). From the stop lane (x −70) any forward
  left turn is still angled when it reaches the rails; a 22-stud arc ran wide and hit bay 1's rail.
- The apron is the stop lane x −70, the facade x −84 and a chain-link fence at x −38.2 (and across the lane at
  z ≈ 152).

### The manoeuvre (`PhysicsCarService.BayLegs`)

1. Along the lane (reverse) to the start point if needed: bay 1 none, bay 2 back 24, bay 3 back 48.
2. Forward, turning **right** 68° on a 27-stud arc toward the fence.
3. Reverse on a 27-stud arc that straightens the car to face +X, then straight back into the bay. The car is straight
   10.4 studs before the rails.

Planned offline against every collidable part in the apron and bays (car footprint swept along the path): body gap
3.65 to the rails (2.7 with mirrors), ~2 to the fence, nothing else close. Settings: `VehicleConfig.PHYSICS_BAY_RADIUS`
27, `PHYSICS_BAY_TURN` 68, `PHYSICS_BAY_ARC_STEPS` 8, `PHYSICS_BAY_MIN_MOVE` 0.5.

- `ShiftService.moveToBay`: if `PhysicsCarService.ShouldDrive(car)` (state `VehicleMovingToBay` is now in
  `PHYSICS_DRIVE_STATES`), it drives the legs, snaps to the exact parked pose (spot rotated 180°), sets
  `BayNoseOut`, rebases the repair pose and watches the car as before. Other cars keep the old route.
- `ShiftService.departFrom`: a `BayNoseOut` car drives **forward** out of the bay (old mover, `BAY_SPEED`) instead of
  reversing; then `DeparturePath` as before.
- Everything car-relative (doors, prompts, scan port, jack points, customer exit) needed no change; nothing in the
  bay code assumes the car faces −X.

### Driver fixes this needed (`PhysicsDriver`, `PhysicsVehicleConfig.DRIVER`)

- **Reverse tracking:** reversing used to weave (30 studs: up to 37° off line). Two causes: the steering sign was
  flipped for reverse (pure pursuit about the rear axle needs the same sign both ways), and the lookahead was too
  short for reversing. Removed the flip; new `REVERSE_LOOKAHEAD` 18 (≥ 1.4 × wheelbase). Now a 45-stud reverse ends
  0.00 sideways, 0.0° at 4 and 7 studs/s.
- **Obstacle scan:** aims from the nose toward the path point `noseOffset + LOOKAHEAD_MAX` ahead, and stops looking
  past the end of a stopping route (`reach`). The straight-ahead cast saw the wall beside a turn and the bay's back
  wall and stopped the car `Blocked`.

### Tested (solo Studio Play)

- Each bay, same code path (`BayLegs` + `DriveAlong`): bay 1 24 s, bay 2 28 s, bay 3 32 s; stopped 0.17–0.18 from the
  parked pose, 0.32–0.37° off; the body touched nothing; no fallback.
- Full customer flow (templates temporarily forced to Saloon, fault DeadBattery; restored, ShiftConfig hash-equal to
  the backup): arrival, talk, accept, ride, drive into bay 1 in 24 s nose out, customer climbed out and walked
  away, state `WaitingForInspection`. Screenshot: centred between the bay lines, facing out.
- Departure on that car: forward out of the bay in 10 s, heading unchanged, then `DeparturePath`.
- Arrival re-run after the scan change: 12.0 s, 0.15 short, 0.07 sideways, 0.55°, no fallback.

### Not tested

- Repair, verify, pay and release on a nose-out car in the real flow (the drive out was tested on its own);
  quarantine fade; the car lift upgrade on a nose-out car.
- A player or another customer standing in the apron during the manoeuvre (the scan should yield).
- Multiplayer, phones.
- Backups: `ServerStorage.ScriptBackups.2026-11-29_BeforePhysicsBay` (ShiftService, ShiftConfig, VehicleConfig,
  PhysicsDriver, PhysicsVehicleConfig, PhysicsCarService).

## Earlier status

Prototype stage (before wiring): **one physics car prototype plus an AI driver, tested on an isolated test
track.**

This is the first stage of the "Physics-based autonomous NPC vehicle" master prompt. The user's advice was: get one
sedan right first, then convert the rest. Phases 0–3 are done. Phases 4–8 (live arrival, bays, departure, other
templates, multiplayer) are next, after the user has looked at the prototype.

## Where it lives

| Thing | Path |
|---|---|
| Prototype car | `ServerStorage.PhysicsLab.NPC_PhysicsVehicle_Prototype` |
| Test track + markers | `ServerStorage.PhysicsLab.TestTrack` (parent it to Workspace to test; it sits at x≈380–520, z≈−120–320, away from the shop) |
| Config (all tunables) | `ServerScriptService.PhysicsVehicle.PhysicsVehicleConfig` |
| Car controller | `ServerScriptService.PhysicsVehicle.PhysicsVehicle` |
| AI driver | `ServerScriptService.PhysicsVehicle.PhysicsDriver` |
| Test helpers | `ServerStorage.PhysicsLab.PhysicsLabTests`: `Spawn`, `Reset`, `Route`, `RunRoute(speed)` (returns a one-line report), `Obstacle(size, z, speed)`. Require it from a Server `execute_luau` in Play; it puts the track in Workspace by itself. |

No production script or template was changed for this work, so there are no new backups.

## Phase 0 audit (what the live cars are)

- **Templates:** four in `ServerStorage.VehicleTemplates`: Sedan, Estate, Roadster, Saloon.
  - Sedan: body is 7 UnionOperations, no opening doors.
  - Estate, Roadster, Saloon: imported MeshPart bodies with hinged doors, hood and tailgate (Motor6D `HingeMotor`).
- **Root:** an anchored 1-stud slab named `Root`, non-colliding. Everything is welded to it with WeldConstraints. It
  carries the attachments the repair game uses: `Hub_`, `Jack_`, `Contact_`, `Prompt_`, `Scan`, `Engine`.
- **Wheels:** `Wheels.Wheel<FL|FR|RL|RR>` models (Tire + Rim MeshParts, no collision).
  - `VehicleService.mount` gives each Tire a Motor6D `WheelMotor`; the client `WheelController` spins it for looks.
  - The Sedan also has `Hubs.<key>` brake rotor / stud parts, used when a wheel is taken off.
- **No physical parts:** no HingeConstraint, SpringConstraint or VehicleSeat anywhere. `DriverSeat` is a plain Seat.
- **Movement:** `VehicleService.DriveAlong` unanchors Root, turns on `DriveAlign` / `DriveTurn` and moves their
  targets along a rounded path every Heartbeat. It also puts every part in collision group `DrivingCar` (collides
  with nothing), then re-anchors the car on arrival.
- **Repair code needs an anchored body:**
  - `VehicleService.SetLevel` / `FrameAt` write `Root.CFrame` directly to lift a corner (jack, flat tyre).
  - `SetFlat`, `RemoveWheel` and `FitWheel` re-weld wheels to Root.
  - **So a physics car must be frozen (anchored, wheels welded or anchored) while it sits in a bay for repair.**
- **Routes:** `Workspace.ShopSetup.Markers.Arrival`:
  - `CustomerVehicleSpawn` (−48, 245).
  - `ArrivalPath` 1–3.
  - `CustomerVehicleStop` (−70, 86), facing −Z.
  - `DeparturePath` 1–3.
  - Bays are `Bay1/2/3CarSpot` at x −116, facing −X.
- **Collision groups:** Default, StudioSelectable, Plugin_Unselectable_Group, and DrivingCar (collides with nothing).
- **StreamingEnabled is on.**

## Prototype build

Made from a clone of the `Sedan` template. The body, glass, lights, plates and paint are untouched.

- **Chassis:** `Root`.
  - Unanchored, CustomPhysicalProperties density 3.85 (mass ≈ 600), CanCollide off. The name is kept so the existing
    attachments and code still find it.
  - Its centre of mass is 2.2 studs up, mid-car.
- **`MainCollision`:** an invisible box, 7.4 × 2.2 × 19.4, bottom 1.35 studs up. It is welded to Root, massless, and
  is the only body part that collides.
- **Visual parts:** all massless, no collision, no touch. Seat `Disabled` = true. The old `DriveAlign` / `DriveTurn` /
  `DriveAttachment` were removed.
- **Wheels:** `Wheels.Wheel<key>.Collider` is an invisible **Ball** (radius 1.5), centred **0.5 studs inboard** of the
  visible tyre. Its `Axle` attachment stays at the real hub, so the wheel turns about the same axle.
  - Density 1.38 (≈ 19.5), friction 1.0, elasticity 0 (ElasticityWeight 100).
  - Why a ball (changed 2026-11-27): the first build used flat Cylinders. They tilt with the body, so any lean puts
    the car's weight on each wheel's edge and holds it upright like a box. Roll was 0.3° at a firm sideways load, and
    halving the springs made no difference. A ball keeps one contact point under the hub, so lean comes only from the
    springs.
  - The 0.5 inset keeps the ball's outer edge at curb height level with the tyre's sidewall. Centred on the hub, the
    ball rubbed the parking curb.
  - The original Tire, Rim and the Sedan's `Hubs.<key>` parts are welded to the Collider, so they spin and steer
    with it.
- **Front knuckles:** `Steering.Knuckle_FL/FR`, 0.6-stud parts, mass ≈ 19.
  - The first build used 5-mass knuckles. The steering then wobbled ±10° and the car yawed 6.6° on a straight
    line. At 19 it stays within ±0.5°.
- **Suspension:** `Constraints.Suspension_<key>` is a CylindricalConstraint.
  - Attachment0 `SuspTop_<key>` on the knuckle (front) or Root (rear): X axis up, Y axis = car right,
    InclinationAngle 90. It slides vertically and spins about the axle.
  - Attachment1 is `Axle` on the Collider.
  - Travel −0.9 / +0.7 studs.
  - The angular Motor actuator is the drive and brake.
- **Springs:** `Constraints.Spring_<key>`, a SpringConstraint from `SpringTop_<key>` (2 studs above the hub) to `Axle`.
- **Steering:** `Constraints.Steer_FL/FR`, a HingeConstraint Servo, Root ↔ knuckle, vertical axis, limits ±40°.
- **No-collide:** `NoCollisionConstraint`s between MainCollision and each wheel and knuckle.
- **`Root.BodyLift`:** a VectorForce, world-relative, applied at the centre of mass (see the gravity note below).

### Gravity note (important)

Roblox gravity is 196.2 studs/s². That's about 5.6× real gravity for a car whose wheels are 3 studs across. With full
gravity:

- The suspension is stiff (~3 Hz).
- Braking dive and cornering roll are almost zero, because they scale with acceleration ÷ gravity.
- A 6° ramp needs huge torque. The first version stalled on it.

`BodyGravityScale` (0.35) sets `BodyLift` to cancel 65% of the chassis weight. Wheels and knuckles keep full gravity.
The car then behaves as if gravity were ~69 studs/s²:

- The suspension is ~1.8 Hz.
- Braking dives ~1°, and it squats under acceleration.
- It climbs the test ramp.
- Peak grip is still ~3× the hardest braking.

It is one config value; set it to 1 to switch it off. This is a deliberate trade-off, not ballast.

## Car controller (`PhysicsVehicle`)

- `PhysicsVehicle.new(car)` reads the profile from the car's `PhysicsProfile` attribute (`Sedan`).
  - It sets each spring so the car sits level at the built ride height: stiffness = corner load ÷ `SpringSag`,
    damping = `DampingRatio` × critical, and each front corner carries its own knuckle.
  - Free length = 2 + sag.
- **Inputs:** `SetInput(throttle, brake, steer)`, `SetReverse(on)`, `SetParked(on)`.
  - **Throttle:** the driven wheels' motors aim at top speed with torque = throttle × `DriveTorque` split between
    them. Every driven wheel gets the same torque, so it acts like an open differential.
  - **Lift-off zone:** below `EngineBrakeThrottle` (0.08) the pedal fades engine braking in, from none at 0.08 to
    full at 0. Above it, drive torque ramps up from zero. Without this zone the pedal jumped between drive and full
    engine braking.
  - `DriveAccel()`, `BrakeAccel()` and `CoastAccel()` turn torques into studs/s² using the car's full mass, for the
    driver.
  - **Brake:** all wheels aim at 0 with `BrakeTorque`, 60 % on the front.
  - **Coasting:** engine braking on the driven wheels, light rolling drag on the rest.
  - **Parked:** `ParkTorque` on all four.
- **Drivetrain:** `Drivetrain` is RWD, FWD or AWD (prototype = AWD).
- **Steering:** narrows from 34° to 12° by 36 studs/s, with Ackermann 0.15 (the inside wheel turns more).
- **Readings:** `Speed()`, `WheelSpeed(key)`, `Compression(key)`, `SteerAngle(key)`, `SteerLimit()`.
  - It publishes `PhysicsSpeed`, `PhysicsThrottle`, `PhysicsBrake` and `PhysicsState` attributes every 0.1 s, for
    audio later.
- **Loop:** one shared Heartbeat runs only while some car is driving. A parked car drops off it.
- **Ownership:** `ClaimServer()` calls `Root:SetNetworkOwner(nil)`, which covers the whole constraint-linked
  mechanism.

## AI driver (`PhysicsDriver`)

- **Calls:** `PhysicsDriver.new(vehicle)`, then `:Follow(waypoints, options)` or `:FollowAsync(...)`, and `:Stop()`.
  - Waypoints can be Vector3, CFrame, Parts (optional `Speed` attribute), or `{Position, Speed}`.
  - Options: `speed` (cruise), `reverse`, `stop` (default true), `onDone(result)`.
- **Path:** the corners are rounded (radius 8), then the path is resampled every stud with curvature per sample.
- **Steering (pure pursuit):** from the rear axle toward a point 4–14 studs ahead (grows with speed).
  - Steer angle = atan(wheelbase × 2x / d²), smoothed.
  - Reversing flips the sign.
- **Speed plan:** worked out once per route.
  - Each sample's limit is the lowest of: its waypoint's speed; √(lateral-accel ÷ curvature); the speed at which the
    needed steering angle still fits under the narrowing lock; and 0 at the end when stopping.
  - A backward pass then ramps every limit down ahead of time at `COMFORT_DECEL` (3.5 studs/s²), so the car eases
    into bends, speed changes and the final stop.
  - Obstacles add their own limit while driving.
- **Speed control:**
  - Wanted acceleration = feed-forward from the plan's slope + `SPEED_GAIN` × speed error + an integral for slopes.
  - That becomes a single pedal value (throttle, lift-off zone, or brake) using the car's real torques.
  - The pedal changes at most `PEDAL_RISE` / `PEDAL_FALL` per second.
  - A stop or obstacle that needs more than `STOP_TRIGGER_DECEL` brakes at the needed rate.
- **Target behind the car:** turns at full lock (a U-turn) instead of driving away.
- **Off route:** more than `OFF_ROUTE_DISTANCE` (50) from the path → it brakes, stops and returns `OffRoute`.
- **Obstacles:** a box-cast every 0.2 s, from just inside the nose, forward.
  - The box covers 0.9–2.9 studs above the road and spans the car width.
  - Ramp faces (normal.Y > 0.6) and parts too low to see (curbs, bumps) are ignored.
  - Status goes `Driving` → `Yielding` → `Blocked` after 4 s.
- **Stuck recovery:**
  - Wants to move, isn't moving, and nothing seen: the pedal is pressed up to full over `STUCK_TIME` (2.5 s), then
    held for `STUCK_HOLD` (1.5 s).
  - Then it backs off 4 studs and retries, at most twice, then stays `Blocked` with the brake on.
  - The retry count resets only once the car gets `RECOVER_CLEAR` (6) studs past where it stuck.
- **Arrival:** within 0.35 studs and slower than 0.25 studs/s → parked, `Arrived`.
- **Status:** the car's `DriverStatus` attribute.

## Test results (solo Studio Play, server measurements)

- **TEST 01, static:** settles level (pitch 0.12°, roll 0.16°), every spring within 0.01 studs of rest, holds still.
- **TEST 02 / 07, uneven ground at ~14 studs/s:**
  - Bump: ±2.3° pitch.
  - One-sided 0.5 curb: 3.3° roll, right-side springs +0.33.
  - 2-stud ramp: ±6.6° pitch.
  - Wheels in the air: 0.13 s total across all four wheels.
  - Straight within 0.23°, upright throughout.
  - Parked half on the curb: 2.8° lean, each spring compressed on its own (screenshot taken).
- **TEST 03, steering:**
  - Right input turns right, inside wheel 38° vs outside 28°.
  - Turn radius 23 studs (wheelbase 12.1).
  - Both wheels return to centre (≤ 0.2°).
- **TEST 04 / 05, wheels and acceleration:**
  - Wheels roll at road speed.
  - 0 → 23 studs/s in 2.5 s at 60 % throttle.
  - The nose lifts ~0.9° under acceleration.
- **TEST 06, braking:** 70 % brake from 23 studs/s stops in 14 studs, nose dips ~1°, no snapping.
- **Full test route** (bump, curb, ramp, S-bend, 26-stud U-turn, parallel park beside a curb), 16 studs/s cruise:
  - Arrived in 53 s.
  - 0.35 studs off the line on average, 0.92 at most.
  - It slowed itself to 5.9 studs/s for the U-turn.
  - It stopped **0.05 studs** from the parking target, 0.01 sideways, heading 0.08° off.
  - The first attempt used a 10-stud U-turn, tighter than the car can turn, and it ran off the slab. That was a track
    mistake; the track was fixed.
- **Obstacles:**
  - A wall in the lane at 18 studs/s: stopped 1.9 studs short, `Blocked` after 4 s, drove on once the wall was removed.
  - A 1.2-stud bar: seen, stopped 1.8 short.
  - A 0.8-stud bar: driven over like a curb.
- **Knocked sideways** (8 studs/s shove + spin): 0.36 studs off line, back within 0.6 s, roll ≤ 2.2°.
- **Stuck recovery:** tested in the tuning pass below (steep ramp).
- **Four cars at once:** all arrived; the driver code cost ≈ 0.013 ms per car per frame; physics held 60 Hz in Studio.
- **Owner:** the server (`GetNetworkOwner()` = nil).
- **Not tested:** multiplayer (2 and 4 clients), real phones, how it looks from a player's screen at speed, audio
  hooked to the physics readings, any live customer flow.

## Tuning pass (2026-11-27, later)

The same full route (`PhysicsLabTests.RunRoute(16)`), before → after:

| Measure | Before | After |
|---|---|---|
| Throttle on/off switches per lap | 256 | 10–12 |
| Peak acceleration (0.2 s window) | 26.6 | 8.1 |
| Peak braking from the controller | 55.7 (spiky) | ~5 (final stop 5.1; was 8.0 even after the first rewrite) |
| Straight-line yaw rate | 4.9°/s | 1.1°/s |
| Lean at a steady 20 studs/s² sideways push | 0.3° | 2.25° (0.62° at 5, 1.19° at 10; even and spring-driven) |
| Stop error / heading | 0.17 / 0.08° | 0.16 / 0.00° |
| Line error mean / max | 0.34 / 0.84 | 0.33 / 0.79 |

- The remaining 9–10 studs/s² deceleration spikes are the wheels physically hitting the bump and curb at ~14 studs/s
  with the throttle on, not braking.
- **Steep 3.5-stud ramp it can't climb:** pressed to full throttle, backed off twice, then `Blocked` with the brake on
  (24 s). Before this pass it sat at half throttle saying "Driving".
- **Target behind the car:** U-turn about 46 studs wide, came back to the line and stopped 0.15 short with heading
  0.00°.
- **Obstacles:**
  - Wall at 17.6 studs/s: stopped 2.27 short, `Blocked`, went on once it was cleared.
  - 1.2-stud bar: stopped 2.5 short.
- **Four cars:** 0.015 ms per car per frame, physics 60 Hz in Studio, all arrived upright.
- No console errors from these modules.

## Next steps (phases 4–8, not started)

1. **Arrival:**
   - Give the live spawn → `ArrivalPath` → `CustomerVehicleStop` route to `PhysicsDriver`, with Road / PullOver speeds.
   - On `Arrived`, park, then run the existing `CustomerExiting` flow.
   - Customer cars must stop using collision group `DrivingCar`, or they'll fall through the road.
2. **Bays:**
   - Drive to the bay spot (the bays face −X; a turn-in path like `ShiftService.moveToBay`'s lineup / approach points,
     plus the existing reverse-out).
   - On arrival, **freeze**: anchor Root and the wheel colliders, so the jack / flat / remove / fit code keeps working
     on an anchored body.
   - Unfreeze to leave.
3. **Departure:** `DeparturePath` with the Departure speed, then remove only past the last point.
   Quarantine keeps its fade.
4. **Audio:** feed `PhysicsSpeed` / `PhysicsThrottle` to `VehicleAudioController`; it currently estimates speed from
   position changes.
5. **Other templates:** convert Estate, Roadster and Saloon only after the user approves the Sedan. Their doors are
   Motor6D on the body, which is fine on an unanchored body.
6. **Multiplayer:** test 2 and 4 clients for jitter from server ownership. Check ownership is set again after any
   anchor/unanchor (unanchoring resets it).
