# NPC walking: no more stop-and-go, and the office door no longer traps customers

Gameplay place, built 2026-12-16 (Pandu + Claude). This is the overhaul backlog Phase 2 item "NPC pathfinding
stiffness". Saved v747, not published.

## Walk and idle clips (2026-12-23, Aizu + Claude, Gameplay v865, not published)

Walk and Idle are no longer Mixamo clips. We generate them, one pair per character, and upload them to group 225192202.

- **Where:** `ServerStorage.NpcMotionAuthoring`
  - `NpcMotionSpec`: the feel. `WALK` / `IDLE` defaults, `STYLES`, and `CAST` (which style each character has).
  - `WalkMotion`, `IdleMotion`: the motion itself. `MotionRig`: skeleton, leg IK, export.
  - `BuildNpcMotion`: `Walk(character)`, `Idle(character)`, `Upload(clip)`, plus two repair helpers: `WithHips` (moves the hips
    pose to the right place) and `Upper` (keeps only the upper body of an act).
- **To change the look:** edit `NpcMotionSpec`, build from a fresh `:Clone()` of the folder (modules are cached), upload,
  then set the new ID on `Animations.Walk` / `.Idle` and `Acts.WalkAlt`. `Walk` also returns the matching `WalkReference`. Set
  that attribute too, or the feet slide.
- **Always upload a new asset.** `UpdateTarget` would change the live game before a publish.
- **Hips rule:** in a clip for these skinned characters the `mixamorig:Hips` pose must sit under a pose named `Body`. Directly
  under the keyframe, the Animator ignores it, and the body stays frozen while the legs move. All old clips had this fault.
- **Position keys** are multiplied by the character's scale: (HipHeight + half the root's height) / 100, about 0.0416.
- **Acts** (Phone, Texting, Talk, Nod, Shrug, Bored, LookAround) are upper body only and play on top of the idle.
- **Staff and VanOwner** use the clips of the character they were made from: Mechanic = `Character_Male_42`, Security =
  `Character_Sheriff_N`, VanOwner = `Character_Male_38`.
- **Speeds** (`CustomerConfig`): `WALK_PACE` 1.1, customers 5 to 7, staff 4.4 to 6.5 studs/s.
- `NpcLifeController` adds its breathing only while someone is seated (the idle breathes by itself), and loads Walk and Idle
  when a character appears (`NpcLifeConfig.PRELOAD`).
- **Belly crawl (2026-12-25, v1013):** `CrawlSpec`, `CrawlMotion` and `BodyMeasure` in the same folder make the crawl under the car, one pair per customer:
  [TIRE_FEET_HANDOFF.md](TIRE_FEET_HANDOFF.md).
- **Monsters (done, v881):** all 21 scare figures plus `Lurker` and `BackLotMonster` had the frozen hips too. They have new
  uploads, and 13 of them a `Stalk` walk. **Replaced again on 2026-12-24** by generated clips:
  [MONSTER_MOTION_HANDOFF.md](MONSTER_MOTION_HANDOFF.md).

## Update 2026-12-23 (Aizu + Claude, Gameplay v855, not published): smoother walking and lifelike motion

- **Walking (`NpcPath`)**
  - `Follow` steers along the path with a limited turn rate (`WALK_TURN_RATE`) and sets the pace through
    `Humanoid.WalkSpeed`: slow start, slower in bends, slow stop.
  - If the path starts more than `WALK_TURN_FIRST` (50) degrees off, the NPC turns on the spot first. This removed a
    2-stud body jump.
  - `Turn(npc, direction)` replaces the old snap at the end of a walk. It waits until the NPC stands still, then turns.
    Never set the root's CFrame while an NPC is walking.
- **Around cars:** `PATH_AGENT.Costs.Vehicle` is infinite. Plain car templates carry a `WalkBlock` for it (see
  [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md)).
- **Chairs:** `seatOn` walks to the front of the chair, turns, then sits. `standUp` puts the NPC `SIT_FORWARD` (2.45) studs in
  front of the seat. Closer than that, the Humanoid stands on the cushion and floats 0.4 studs.
- **Motion layer (client):** `ShopClient.NpcLifeController`, tunables in `Shop.NpcLifeConfig`. It adds to the clips and
  replaces none of them. It handles `Workspace.Customers` and `Workspace.Staff`. Cost about 0.08 ms per frame for one NPC on
  the dev PC.
- **Jumps (client):** `NpcLifeController` blends the body over 0.95 s when an NPC sits, stands up or is moved. A jump after a
  freeze is ignored (`SHIFT_SPARE`, `SHIFT_LAG_FADE`), and so is any jump while the Model has the attribute `Hands`.
- **Drivers (client):** tag `CarDriver` turns on the IK pose (`DriverPoseController`). Attribute `BoardedFrom` starts the
  get-in blend; removing the tag starts the get-out blend.
- **Stiff on purpose:** set the Model attribute `Rigid` to turn breathing, lean and glances off. The WrongBody anomaly uses it.

## What was wrong (measured in Play)

| Problem | Cause | Effect |
| --- | --- | --- |
| **Stop-and-go** | The old code waited for `MoveToFinished` at every waypoint, about every 4 studs, then slept up to 0.1 s before the next `MoveTo`. The Humanoid stops dead when it reaches a `MoveTo` target. | Customers braked about 9 times on a 26-stud walk. Route walks (`Arrive`, `ToWaiting`, `Leave`) also stopped at every route marker. |
| **Trapped by the office door** | Pathfinding ignores the door leaf (`OfficeDoor.Door`, collision group `DoorLeaf`), even when the leaf is open. From the car side, the door swings into the office, and the open leaf lies across the lane along the front wall, which is exactly where the path to the counter turns left. | The customer pushed into the leaf until two 6-second timeouts passed, then retried. Walking from the car to the counter took **38 s** for 26 studs. |

## What it does now

There is a new module, `ServerScriptService.ShopSystem.NpcPath`. It is now the one place that walks customers and
staff. `CustomerService` (`goTo`, the route walks, the walk around a car) and `StaffService.walkPath` call it.
Retail shoppers and the waiting-room helpers go through `CustomerService.GoTo`, so they get it too.

**Smooth walking.** The next `MoveTo` is given when the NPC is within `PASS_RADIUS` (1.75 studs) of the current
waypoint. The NPC never reaches the waypoint and stops, so it keeps walking and cuts corners slightly. Only the last
point waits for `ARRIVE_RADIUS`.

**Stuck detection in about 1 s instead of 12 s.** If the NPC moves less than `STUCK_DISTANCE` in `STUCK_SECONDS`, the
walk returns "stuck". The existing retry (`PATH_RETRIES`) then plans a new route from where the NPC is.

**Going through doors.** `DoorService` now records every swing door it manages. `DoorService.Openings()` returns
each door's centre, which way it faces, its width, how far the leaf reaches when open, and its hinges. When a
planned path crosses a door, `NpcPath` changes the route like this:

1. **Line up.** A point straight in front of the door, so the NPC walks through square instead of clipping the
   frame.
2. **Step through.** A point just past the door.
3. **Go around the open leaf, if needed.** If the rest of the route would pass where the open leaf lies, the NPC
   walks around the leaf's tip and into the space behind it, then continues. If a wall is in the way, it walks
   further straight in instead.

## Measured after the change (Play, StandIn NPC at 7.5 studs/s, `CustomerService.GoTo`)

| Walk | Before | After |
| --- | --- | --- |
| Car to counter, through the office door | 38.4 s, 10 slowdowns, stuck 12.7 s | **4.7–4.9 s, 0 stops** (3 runs) |
| Counter to car | 4.3 s, 9 slowdowns | **3.9 s, 0 stops** (3 runs) |
| Arrival to the waiting area (50 studs) | stopped at each waypoint | **6.6 s, 0 stops** (ideal 6.7 s) |

- No new console errors.
- No temp scripts or attributes were left in Edit.

## Where things are

| What | Where |
| --- | --- |
| Tunables | `CustomerConfig`: `PATH_TICK`, `PASS_RADIUS`, `ARRIVE_RADIUS`, `STUCK_SECONDS`, `STUCK_DISTANCE`, `DOOR_ENTRY`, `DOOR_ALIGN`, `DOOR_CLEAR`, `DOOR_LEAF_CLEAR`, `DOOR_SIDE_SLACK`, `DOOR_RAY_HEIGHT`, `DOOR_WALL_GAP`, `DOOR_DEPTH`, `DOOR_IGNORE`. `STUCK_STEPS` was removed because nothing uses it any more. |
| Walker | `ShopSystem.NpcPath`: `Walk(npc, position, agent)` and `Follow(npc, points)`. Both return `reached` and `stuck`. |
| Door data | `DoorService.Openings()` |
| Backup | `ServerStorage.ScriptBackups.2026-12-16_BeforeNpcPath` (CustomerService, CustomerConfig, DoorService, StaffService) |

## Not tested / open

- **One odd run.** One early test run took a strange route outside the office and got stuck. That was before the
  final door logic. It did not happen again in the 6 runs after that, and the path computed in the same state was
  normal. Our guess is that the player character standing near the door made it swing the other way. Watch for it
  in a real shift.
- **Staff NPCs** use the same code, but only by reading it. A shift was not started, so no staff walked.
- **Not covered.** Anomaly creatures (`AnomalyCatalog`, which already moved without stopping) and cars.
- **Still rough.**
  - An NPC still snaps to face its target at the end of a walk (`face`).
  - Pathfinding does not see the door leaf at all, so a door held open by a player in an unusual direction can
    still cost about 1 s before the stuck retry kicks in.
