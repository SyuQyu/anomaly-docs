# Gameplay overhaul backlog (staff chat, 2026-12-11)

Source: Jothem Studio `#staff-chat`, notes from Aizu (00:17-01:43) and roro (01:59), reply from Syu (10:09-10:36).
roro's rule: **overhaul the foundation first; events, variety and bug fixes come after it is solid.**
Appdod already narrowed the map (done the night of 2026-12-11).

## Phase 1: foundation (roro's four points, in this order)

| # | Item | Status |
| --- | --- | --- |
| 1 | **Anomaly system.** Every customer can equally be an anomaly; vary how customers arrive. | half done: each story customer rolls `AnomalyConfig.ANOMALY_CHANCE` (0.4), 1-2 per night (`MIN/MAX_PER_SHIFT`). Arrival variety done, saved v715: drive in / stay in the car and honk / towed in (ARRIVAL_VARIETY_HANDOFF.md). Customers now come one at a time (service car or shopper, never both) (saved v704) |
| 2a | **Item sales.** Customer orders at the counter, the PLAYER fetches the item from the stock room and hands it over (customers no longer browse shelves). | done in Studio (saved v704) |
| 2b | **Battery.** Replace the battery minigame with a charging system. | done, saved v704: clamp the charger on (red + then black -), switch on, about 45 s, unclamp (- then +). See BATTERY_MINIGAME_HANDOFF.md |
| 2c | **Scratched cars.** New car variant: scratches, repaired by swiping. | done, saved v711: inspect the paint, rub 3-5 scratches off (mouse / touch / gamepad), Polish compound stock. See SCRATCHED_CARS_HANDOFF.md |
| 3 | **Remove the pointless wandering anomalies.** Make the built-in jumpscares clearer about where they happen. | done: Lurker, Apparition, BackLotWatcher, DoorPeek off via `AnomalyConfig.DIRECTOR.DISABLED` (saved v704); box/bin/generator scares now cue from the object (SCARE_CUES_HANDOFF.md, saved v727) |
| 4 | **Stock room joined to the cashier counter.** The front room (old waiting room, x -137..-105, z 37..51) is the warehouse, next to the office counter. Customers now wait on the workshop bench `Workspace.Garage.Seat` (by the cleaning rack, x -104..-94, z 108). The three `Office.Waiting` chairs sit on its seats and the `ToWaiting` route leads there (2026-12-15, saved v728). | done |

## Phase 2: Aizu's notes

- Build mode: remove from play, keep the code (Aizu 10:21: "build mode apus aja, simpen aja code nya").
  **Done 2026-12-15 (saved v733):** switched off with `DecorationConfig.BUILD_ENABLED = false`; set it to `true`
  to bring build mode back (RETAIL_DECOR_HANDOFF.md, "Build mode switched off").
- Jumpscares feel stiff and not scary; jumpscare sounds are generic.
  **Done 2026-12-16 (saved v745):** the figure lunges in, faces you, twitches and screams in a ghost or monster
  voice. Build-ups end on a riser (SCARE_REWORK_HANDOFF.md).
- NPC jumpscares that are not tied to the car anomaly (neck stretching, odd behaviour).
  **Done 2026-12-15 (saved v740):** Neck / Turn / Behind scares on any customer, seen only by the scared player,
  not clues (NPC_SCARES_HANDOFF.md).
- Replace footsteps.
  **Done 2026-12-15 (saved v734):** per-floor player footsteps (concrete, asphalt, metal, grass) from the Kenney
  CC0 pack replace Roblox's plastic loop (CLEANING_AUDIO_HANDOFF.md, "Per-floor player footsteps").
- Flashlight.
  **Done 2026-12-15 (saved v735):** the carried flashlight is visible again, its beam is brighter (12), and the
  old blackout light no longer stacks with it (PROGRESS.md, 2026-12-15).
- Car and NPC pathfinding is stiff and erratic; a car entering the shop got stuck and then errored.
  **Stuck car fixed 2026-12-15 (saved v729):** a traffic cone (`Workspace.Traffic.Traffic`) at the bay 1 door blocked
  every physics car backing into bay 1, so after ~39 s it gave up and the fallback slid it in. The cone moved to the
  pillar between the bays.
  **NPC stiffness done 2026-12-16 (saved v747):** no stop at every waypoint, and customers walk around the open
  office door leaf instead of being trapped behind it (NPC_PATH_HANDOFF.md).
- Car collision: cars must not pass through NPCs or players. **Done 2026-12-15 (saved v731):** the kinematic mover
  (flat-tyre cars, fallback, delivery and tow trucks) now brakes and waits for a living, standing person in its path,
  and goes on after 20 s. Physics cars already yielded. See PHYSICS_VEHICLE_HANDOFF.md "Cars stop for people".
- Cinematic tutorial at the start.
  **Done 2026-12-16 (saved v749):** each First Night step opens with a short letterboxed camera shot of its target
  (shutter, car, customer, tyre, laptop), skippable with Enter / A / tap (FIRST_NIGHT_TUTORIAL_HANDOFF.md,
  "Cinematic step shots").
- Bug: holding the broom. **Fixed 2026-12-15 (saved v732):** walking swung the arm, so the broom head dipped 1.1 studs
  into the floor and slid sideways. The broom's `RightGrip` is now attached to the HumanoidRootPart at the idle pose,
  so it stays on the floor while walking (CLEANING_AUDIO_HANDOFF.md).
- Car jack: fix the motion and the model.
  **Done 2026-12-15 (saved v736):** the tire-job jack is the red trolley jack; its arm lifts the car, the saddle
  stays on the jack point and the handle pumps (PROGRESS.md, 2026-12-15).
- Diagnosis UI becomes a dynamic tablet.
  **Done 2026-12-15 (saved v738):** on-screen tablet with tabs, a car diagram that lights up the faulty zone,
  OK / CHECK / FAULT chips, bars and fault-code chips (PROGRESS.md, 2026-12-15).
- Each day is a story: day 1 has its own tasks, and the player must serve N customers before the shift can end
  (quota idea: miss the minimum or call anomalies wrong and the night is lost).
  **Done 2026-12-16 (saved v752, lobby v528):** Easy / Medium / Hard modes of 3 / 4 / 5 nights. Each night has a quota,
  strikes and a closing time, and every job type can appear from night 1 (STORY_MODES_HANDOFF.md).
- Gameplay is still monotonous: more events (after Phase 1).

## Later (not now)

- Building-tools plugin (screenshots Appdod forwarded at 15:34-15:37). Syu: after the overhaul.
