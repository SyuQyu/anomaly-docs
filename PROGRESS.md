# Car Repair Shop [ANOMALY]: progress log

Place 111351856377896. Newest first. Plan: [VERTICAL_SLICE_PLAN.md](VERTICAL_SLICE_PLAN.md).

## 2026-12-31 (Aizu + Claude): 10 new customer anomalies for the Double Shift update (saved Gameplay v1357, not published)

Owner rule: you must be able to see the clue within a few seconds, without a tool. Most of these customers look normal, go wrong for a few seconds, then look normal again.

| Code | Id | What you see | Harmless version |
|---|---|---|---|
| A25 | SpiderWalk | walks on hands and feet, belly up | kneels to look under the car |
| A26 | WallClimber | climbs the office wall, hangs head down above the window | rats banging on the roof |
| A27 | BrokenNeck | long neck, head drops onto the shoulder (also at the window) | stretches a stiff neck |
| A28 | LongArms | arms grow down to the floor (also at the window) | lets tired arms hang |
| A29 | FullCar | the same person in every seat, all turn to you together | a family, different people |
| A30 | TheDouble | walks in a second time, both move at the same moment | a real twin who moves on their own |
| A31 | TheGrower | one step taller each time you look away (5 steps) | a tall customer who stays the same |
| A32 | Floater | feet hang 2 studs above the floor (also at the window) | stands on the box `ShopSetup.StepBox` |
| A33 | BackwardsWalker | walks back first, also to the window | takes a few steps back to look at the car |
| A34 | TheShaker | head shakes too fast to see (also at the window) | shakes the head for "no" |

- **How it works:** no uploaded animation. `ShopSystem.BodyClueService` decides when (numbers in `BodyClueConfig`) and sets the tag `BodyClue` plus the attributes `BodyAct` / `BodyLevel`. Each client bends the bones in `ShopClient.BodyClueController` (numbers in `Shop.BodyClueShared`). People in the car: tag `CarPassenger`, `ShopClient.PassengerPose`.
- **Rules for other code:** call `BodyClueService.Settle(customer)` before you move a customer who may be in the middle of an act (it waits until the body is normal again). A car with people in it has the attribute `Passengers`; the ghost passenger and the parked-car sitter skip it. The second person of TheDouble is a model called `Visitor` in `Workspace.Customers`.
- **Harmless versions** only happen with normal car customers (never Training or guests): 50% if one of the ten is on tonight's board, else 15%.
- **Chance:** all ten are Common. Each is on the board in about 18% of nights; together they are about 44% of the board lines.
- **Test:** admin panel "Next customer: ..." has a button for each. For a harmless version set `BodyClueConfig.TEST_HABIT` (for example `"Family"`), then back to nil.

Tested in Play (solo, PC). Real customer flow: SpiderWalk and FullCar as forced customers from arrival on; BrokenNeck, LongArms, TheDouble, TheGrower, WallClimber and BackwardsWalker switched on for a waiting customer; the window call, the counter clue, quarantine and the lever. Harmless: Crate, StepBack, Twin and Family with a real customer. Looked at only as poses on stand-in characters: Floater, TheShaker, Kneel, Stiff, Tired, No. All 23 car templates checked for seats, passengers leave with the car. Galaxy A06 simulator: clue board readable. Cost about 0.08 ms per acting customer per frame on this PC. No errors.
Not tested: two or more real players, a real phone, the sounds by ear (climbing noise, rats), Reduce Motion.
Backup: `ServerStorage.ScriptBackups["2026-12-31_BeforeBodyClues"]`.

## 2026-12-31 (Aizu + Claude): PSX night look, slower and darker locked-out anomaly (saved Gameplay v1350, not published)

Owner feedback on v1346: the anomaly looked "fantasy", not scary, and not smooth. The whole night should feel more PSX.

- **Night look.** `Lighting` has **no `Atmosphere` any more**: it stops the classic fog from working, so please don't add one back. The fog is now `FogStart` 16, `FogEnd` 155, grey-green `FogColor`. Ambient is a bit higher so the garage stays readable; saturation is lower.
- **`Workspace.FogSky`** (5 big parts in the fog colour, 300 studs from the shop) is the sky. Trees become dark shapes and the moon is gone. It must stay near: at 700 studs, low-graphics phones did not draw it and the sky went black. If you change `FogColor`, give these parts the same colour.
- Garage tubes are a sickly green-white, street lamps a dirty orange.
- **Fog event** is thicker than before (`NightEventShared.FOG.IN_END` 78) so it still stands out. **Red sky nights** turn the fog red (`FogSky` attribute `RedFog`) and remove `FogSky` so the red sky shows.
- **Lockdown grade.** `Lighting.LockdownGrade` fades in while the lever alarm or the lockdown is on (`LockdownMoodController`; values are attributes on the effect).
- **Anomaly.** No bounce, every pose slower, shorter neck and arms, soft twitches, smooth head turning (`PossessedConfig.LOOK_RATE`), small sunken eyes, dim light from below. The shutter hands stay under the edge (`GRIP_HIGH`, `GRIP_DROP`).

Tested in Studio: three staged anomaly runs filmed (man and woman), last run with 0 clipping frames and no errors; fog event in and out without jumps; red sky; rain; Galaxy A06 simulator. 60 fps on this PC in both sizes. CCTV checked from the camera positions with the CCTV grade, not through the bought monitor. Not tested: a real phone, multiplayer.
Backups: `2026-12-31_BeforePsxNight` in `ServerStorage.TemplateBackups` (old lighting values, sky, effects) and `ServerStorage.ScriptBackups`. The Lobby place is unchanged.

## 2026-12-31 (Aizu + Claude): the locked-out anomaly turns into something wrong (saved Gameplay v1346, not published)

Before, a quarantined anomaly stood still in front of the office and said random words. Now, once the lever is pulled:

- **It changes** (`ShopClient.PossessedController`, numbers in `ReplicatedStorage.Shop.PossessedConfig`): the head snaps sideways and the eyes go black. Then random poses without a repeat: head tilted too far, neck stretched, one arm reaching in, a lunge over the counter. It looks at every player's own camera. At least 2 poses, also when the doors shut early.
- **It holds the shutter** about 3 s (`ShopFrontService.Gap`: logically shut, held open by some studs), says "DO NOT CLOSE IT." or similar, then the shutter slams. Up to 2 times it lifts the shut shutter a little and looks in.
- **Threats instead of random words**: `LockdownConfig.THREATS`, `GRIP_LINES`, `OPENED_LINE`. Text only, no voice.
- **Removed:** the acts where it vanished or stood behind a player in the office (no pop-ups rule), and the random word lists.
- An innocent customer still only complains, in a normal pose. Before the lever is pulled an anomaly also only knocks.
- **How it works:** no uploaded animation. The server sets the tag `PossessedCustomer` and the attribute `PossessedAct`; each client bends the bones. Eyes sit on the attributes `EyeLeft` / `EyeRight` of the 31 templates in `ServerStorage.NpcCharacters`. **A new customer template needs these two attributes**, or it has no black eyes. Hands and head stay behind the shutter until it is open far enough (`GATE_FROM`). The camera shake is off with Reduce Motion. Sounds are copies of sounds already in the game.
- **Tested in Play (solo, PC):** one real anomaly customer from arrival to the tow truck; stand-in customers for: innocent, player opens the window, player left outside; video check that nothing goes through the wall or the counter. No errors.
- **Not tested:** two or more real players, a real phone.
- Backup: `ScriptBackups["2026-12-31_BeforePossessed"]` (without the one-line addition in `CustomerService`: `Face` in the lockdown kit).

## 2026-12-31 (Aizu + Claude): faster nights, customers in a hurry, a different rule each night (saved Gameplay v1339, not published)

Players said the game is slow and repeats itself. Three changes:

- **Less waiting.**
  - The next customer waits at most 10 s for a dirty shop (`ShiftConfig.CLEAN_HOLD_MAX`, was 180). A dirty shop now halves the tip instead (`NightTwistConfig.DIRTY_TIP`, story only).
  - The next car is made while the old one is still driving off, as soon as it has passed the first departure point (`sendOff` in `ShiftService`; training cars wait for the whole drive).
  - Quarantine: when everybody is in the office the doors shut after 5 s, not 15 (`LockdownConfig.ALL_INSIDE_SECONDS`). The tow truck starts when the doors shut. The all-clear comes when the car has left the lot.
  - Measured solo: payment to next customer about 38 s; quarantine stamp to all-clear 46 s, next car 14 s later.
- **Customers in a hurry** (`HurryService`, numbers in `NightTwistConfig.HURRY`). About 1 in 3 cars, normal and anomaly alike, so it is **not a clue**. Never the first customer of the night, never in the tutorial. The timer starts in the bay and stops when all jobs are checked, so the crew can take its time for the decision.
  - In time: +50% on the repair pay and 15 coins for everybody. Late: -20%, no strike. HUD line `MainHUD.TopRight.Hurry`, two notes on the shift report.
- **Tonight's rule** (`NightTwistService`, `NightTwistConfig`, texts in `NightTwistShared` and `ShiftShared.COPY.Notices.Twist...`). Story only; Easy from night 2, Medium and Hard from night 1; no repeat within a run. Shown as a message, next to the night number and on the rules sheet.
  - Half the lights (+25% pay), Double pay (+1 anomaly), Rush hour (everybody in a hurry, bonus 75%), No scanner (no engine jobs, +25%), Storm (rain and two power cuts, +25%), Clean shop (clean = tip x3, dirty = no tip), Big jobs (+1 job per car, +4 minutes, only for 1 or 2 players).
  - "No scanner" leaves out the clues that need it: `LowMileage`, `SeatBelts`, `OilLeak`. **A new clue that needs the scanner must be added to `SkipClues`.** Lamps that go dark have the tag `TwistLamp`.
- **For tests:** set the attribute `Force` on `NightTwistService` (Studio only), for example "Storm", and remove it afterwards.
- **Tested in Play (solo):** pay in time, late and with 2 jobs; dirty shop; a full quarantine; all 7 rules started and each did what it says; picking rules 400 runs per difficulty without a repeat; tutorial up to the car in the bay; Endless start; HUD on PC and Galaxy A06 size.
- **Bug found and fixed on the way:** `%` in a notice text must be written `%%`, or the notice does not show.
- **Not tested:** two or more real players (closing the doors early needs everybody inside), a real phone, whether the times feel fair.
- Backups: `ScriptBackups["2026-12-31_BeforeFasterNights"]`, `TemplateBackups["2026-12-31_BeforeFasterNights"]`.

## 2026-12-31 (Aizu + Claude): players keep their own avatar in a match (saved Gameplay v1331, not published)

Players asked for their normal avatar. `StarterPlayer.StarterCharacter` gave everybody the same plain body: no clothes, hair or items, although the design was always each player's own avatar (FIRST_PERSON_CAMERA_HANDOFF.md).

- **Moved, not deleted:** `StarterCharacter` is now in `ServerStorage.TemplateBackups["2026-12-31_BeforeOwnAvatar"]`. No script changed. **Pandu:** if it was there on purpose, please tell Aizu.
- **Tested in Play (solo, PC):** an R15 avatar with 10 accessories, first-person view (own body hidden), flashlight, broom with both hands. No errors.
- **Not tested:** very tall, very small or R6 avatars, 4 full avatars on a phone, the car repairs, and other players seeing each other's tools.

## 2026-12-30 (Aizu + Claude): new phone, shop shelves and load scale (saved Gameplay v1329, not published)

- **Our own Blender models**, group model 79169106015612. Source: `art/shopprops/` (`shelf.py`, `scale.py`, `phone.py`, then `bake.py`, `export.py`). The import comes 10 times too big; the front is -Z.
- **Shelves** (`Shop.DecorTemplates`, all 11 with a `Header`): one mesh `Rack` replaces `Frame` + `Boards`. The sign board is part of the mesh, bolted to the posts. `Header` is now an invisible part that only carries the text, 0.06 in front of the board (closer than that, the text vanished from far away).
  - `Base`, the slots, prompts and prices of the shelves are unchanged. `Rack` is as wide as `Base`, so shelves can stand side by side. Collision is a simple box.
- **Load scale** (`ShopSetup.BayScales.Bay1Scale` / `Bay2Scale`): the part is now the invisible screen with the same `Readout`; the housing is its child `Unit`. The canvas is fixed at 800 x 393.
- **Office phone** (`ShopSetup.Office.Phone`): same names (`Base`, `Handset`, `Lamp`), new `Rest` / `Off` attributes. Two cords, `CordRest` and `CordOff`: `PhoneController` shows the one that fits.
- **Tested in Play:** phone resting, ringing, lifted, lamp blinking; the 5 shelves of the shop with goods, price tags and restock prompts; walking paths to every shelf; a player taking goods from a shelf for a shopper; scale with a full number. No errors.
- **Not tested:** a real phone, the new level 2 and 3 shelves in Play (only looked at in Edit), a real incoming call.
- Backup: `TemplateBackups["2026-12-30_BeforeShopProps"]`, script `ScriptBackups["2026-12-30_BeforeShopProps"]`.

## 2026-12-30 (Aizu + Claude): the owner's bug list after playing (saved Gameplay v1326, not published)

- **Anomalies can be released too.** An anomaly with a locked till ("Manifest") used to block RELEASED when all jobs were done. Now the stamp works and says "till locked - no pay": the car leaves, 0 money, 1 strike, own notice (`ReleasedNoPay`). Quarantine is still the right answer.
- **Towed car: the owner asks first.** The tow truck arrives with the car on the hook, the owner climbs out and walks to the talk point. Yes = the truck backs the car into the bay. No = owner, truck and car leave.
  - `TowService`, `TowConfig`, `VehicleService.Carry`, `CustomerService.Arrive`. The way in is picked from several curves (`BAY_RADII`, `BAY_TURNS`); a curve where the TRUCK would touch a wall loses (`CLEAR_*`).
- **Paint polish: no door in the way.** While somebody polishes, the doors of that car close and stay shut (car attribute `Polishing`), then work again.
- **Battery charger** no longer floats through the closed hood. It goes when the engine job is fixed or the car leaves.
- **Feedback "Sending..." forever:** the player gets the answer right after the word filter. Sending to Discord runs in a queue on the server with retries (`FeedbackConfig`: `TRIES`, `BACKOFF`, `QUEUE_MAX`), one last try when the server closes. A server crash can still lose a message.
- **The hired Mechanic (laptop STAFF tab) is gone.** Who already bought it gets $300 back once (`TycoonConfig.MECHANIC_REFUND`). The player CLASS Mechanic is something else and stays.
- **Laptop PARTS cards:** bigger text; shorter status line ("SELLS $12 - BACKROOM 3 - SHELVES 2") so it fits on phones.
- **Puddles, measured on the owner's PC:** 1 reflection = no difference that can be measured, 4 = about 2 ms more graphics work, still 60 fps. Phones only ever get 1. New: they switch off one by one below 40 fps on PC and below 27 fps on phones (`WeatherShared.MIRROR.SLOW_FRAME`).
- **Tested in Play:** tow with yes and no; 2 cars into the bays without touching a wall; release of a locked-till anomaly and a normal customer; doors and polish; charger; one real feedback message plus made-up refusals; laptop on PC and Galaxy A06 size; old save with a mechanic (refund only once); puddles 4 to 0 at about 26 fps. All scripts pass the syntax check.
- **Not tested:** a real phone, two or more real players.
- **New models made in Blender (put in the game later the same day, see above):** office phone, shop shelves (3 sizes, sign bolted to the posts), bay load scale. Source: `art/shopprops/` (`shelf.py`, `scale.py`, `phone.py`, then `bake.py`, `shot.py`).
- Backups: `ScriptBackups["2026-12-30_BeforeBugList"]`, `TemplateBackups["2026-12-30_BeforeBugList"]`.

## 2026-12-30 (Aizu + Claude): in a crew every car has more than one job (saved Gameplay v1320, not published)

- **Why:** the owner played with 4 players and only one had work. A car had one fault, and one person fixes one fault.
- **New rule:** 1 player = 1 job per car (as before), 2 players = 2 jobs, 3 or 4 players = 3 jobs. At most one per place on the car: **Tire** (flat tire), **Engine** (battery or radiator), **Paint** (scratches). Everybody can work at the same time.
  - The crew is counted when the car is made (`CrewList.Players()`, no visitors). Training cars always keep one job.
  - A second job needs its part in stock. Only a flat tire may come without one: then it needs air only.
  - The customer talks about the first fault only. The crew has to find the others.
  - Pay: first job in full, each extra job 60 percent (`JobConfig.EXTRA_PAY`). The car can go when every job is fixed and checked.
- **Each player sees their own job in OBJECTIVE:** player 1 tire, player 2 engine, player 3 paint, then whatever is free. A job somebody works on is skipped. Nothing free: clean, restock, serve a shopper, or WATCH THE SHOP. Nobody is locked out: on these cars all repair prompts stay usable.
- **Service order:** one line per found job (TO DO, CHECK, ticked) and "2 more to find". Others get "Your crew found: dead battery."
- **Mechanic (staff):** takes one free tire or battery job, then the next. Players do the rest meanwhile.
- **Where:** `ReplicatedStorage.Shop.JobShared` (names), `ShopSystem.JobService` (`Plan`, `Found`, `Fixed`, `Checked`, `Pay`), `ShopSystem.JobConfig` (numbers, `FORCE_CREW` for tests, must be `nil`).
  - Car attribute `Jobs` = "FlatTire,Scratched,DeadBattery" only when there is more than one. Then the car also has `TireFound`, `TireFixed`, `TireChecked`, `TireWorker` (same for `Engine`, `Paint`).
  - **Do not write `Diagnosed`, `Repaired`, `Verified` yourself.** Call `JobService`. On these cars they mean: first job found, ALL fixed, ALL checked. Ask for one job with `JobShared.Is(car, slot, state)`.
  - New repair: give its fault a slot in `JobShared.SLOT_OF`, a weight in `JobConfig.EXTRAS`, and its game in `RepairService.GAME_SLOTS`.
- **Also fixed:** the 10 car models without physics (used for flat tires) had no `RadiatorMount`, so a radiator job on them would have been press-and-hold only. The spot is copied from the physics models. A radiator fitted into a car you then hold should now be refunded too (code only, not played).
- **Tested in Play (one real player, crew size forced to 3 and 4):**
  - Three jobs found in mixed order. Paint polish open while the battery job was finished from the server. Tire pumped by hand. Checks, order paper on PC and on the small phone size.
  - Release: $306 (120 + 60 % of 250 + 36 tip). Quarantine: lever, truck, report, polish refunded.
  - Mechanic on the tire while the other jobs were open. Radiator sold out. Objectives of player 1, 2 and 3. Job counts for 1 to 4 players (250 made-up cars each). One solo car stayed as before.
- **Not tested:** two or more real players on one car (a 3-window Studio test needs more memory than this PC had free), a real phone, the whole radiator repair on a flat-tire car, the tutorial car, a full night with a crew (three jobs may take too long: change `PER_CREW`).
- Backup: `ScriptBackups["2026-12-30_BeforeCrewJobs"]`.

## 2026-12-30 (Aizu + Claude): the staring human is the customer now, inside the garage (saved Gameplay v1311, not published)

- **New customer clue A24 `StaringCustomer`.** It replaces the random event `Starer` (the person far outside), which is gone from `AnomalyCatalog`. The person at the road was too far away.
  - After the customer sits down, they get up after 2-5 s, stand about 12 studs from the nearest player and never look away. Head and body follow. No phone, no yawning, slow breathing.
  - Walk away, and they come closer while nobody looks at them (`FOLLOW_AT`, `LOST_SECONDS`). Go into the office and they stand where they can see you.
  - Look back 1.2 s: heartbeat. 4 s: that same customer runs at you, loud close-up with their own face. After it they stand in front of you, then walk back to their place. It can happen again after `CALM` (90 s).
  - It does not count while you are in a repair. Calling them with the bell needs no look at them.
  - The order goes on as usual and they must be **quarantined**.
  - Look-alike: normal customers also come to stand by their car and face you, but they use their phone, look around and sit down again (`CustomerWaitService.watch`, already there).
- **Where:** `ShopSystem.StaringCustomerService`; `CustomerWaitService.run` hands the wait over when `customer.Stares`. `StarerScene` only keeps `Clear`, `Looking` and `RouteTo` (`LockdownService` uses `RouteTo`). Numbers: `ScareConfig.STARER`.
  - Places to stand: `Markers.StareSpots` (8 inside the garage). `Markers.Starer` stays: the lockdown ghosts start there.
  - `ServerStorage.AnomalyTemplates.StareFigures`: one scare figure for each of the 26 customer looks (`Idle`, `Run`, `Jumpscare`). Only the one in use is copied to `Shop.AnomalyCctv.People`. **A new customer look needs a figure here**, or that customer only stares and never runs.
  - New figure attribute `RunLight` (read by `RunnerController`): light share during the run. Men 0.28, women 0.5; `FaceLight` 0.2 / 0.4. Brighter bleaches the faces.
  - Blackboard line in `BlackboardShared.SIGNS`. Admin panel: "Next customer: stares at you in the garage".
- **Tested in Play (one player, PC):** the whole case to the end (accept, stare, run, call, "Not yet", stare again, quarantine, lever: SERVED 1/5, no strike). Two real runs filmed. Following the player to three places and to the office.
  Never looking = no scare. Close-ups of 8 of the 26 looks.
- **Not tested:** two or more players (what the others see when it runs at one player), a real phone, calling the customer in the middle of a run, the run against a closed office door, releasing this customer.
- Backup: `ScriptBackups["2026-12-30_BeforeStaringCustomer"]`.

## 2026-12-30 (Aizu + Claude): the staring figure is a human now, and a monster can sit at the wheel (saved Gameplay v1306, not published)

- (Replaced the same day by clue A24, see above.) **Staring figure (`Starer`) is a person, not a monster.** Four figures in the new folder `Shop.AnomalyCctv.People` (`Character_Male_36`, `Character_Male_37`, `Character_37_Female`, `Character_44_Female`).
  - `StarerScene` never picks the current customer's look or the last person. The rules did not change: stare about 4 s and it runs at you.
  - Each figure has its own `Idle` and `Run`, plus the `Jumpscare` clip of `Killer_09` (men) or `WhiteLady` (women). No new uploads.
  - The scare close-up uses the attributes `FaceTall` 2.1 and `FaceLight` 0.45. Closer than that the face texture turns blurry.
  - `HorrorController.figureOf(name)` looks in `Monsters` first, then `People`. Light and idle speed: `ScareConfig.STARER.LAMP`, `IDLE_RATE`.
- **New customer clue A23 `MonsterDriver`:** the car pulls in with a monster at the wheel, cabin light on, and its head follows you.
  - The driver always stays in the car. Say no ("I'm not available right now", or shut the service window) and it drives away: it counts for tonight.
  - Say yes: the light flickers out, the body turns into a normal person while nobody looks at the car (at the latest when the door opens), and that person must be quarantined as usual.
  - Look-alike: about 1 in 3 normal drivers also arrive with the cabin light on. Never on training cars.
  - `ShopSystem.MonsterDriverService`, numbers and the list of monsters in `MonsterDriverConfig`. Only monsters that fit a car seat are in `FIGURES`. If tonight's visitor is in the list, it is the driver.
  - Shared pieces: `CustomerLooks.Wear`, `CarSitterService.CabinLamp`, attribute `Watches` (reach in studs) read by `DriverPoseController`.
  - Blackboard line in `BlackboardShared.SIGNS`. Admin panel: "Next customer: monster at the wheel".
- **Tested in Play (one player, PC):**
  - Real arrivals: refused (car left, SERVED 1/5) and accepted (light off, normal body on the way to the bay, stepped out).
  - Ten monsters sat in test cars; `Killer_09` (looks human) and `Kuntilanak` (face hidden) were taken off the list.
  - Three of the four people ran and did the close-up; the new framing was checked on `Character_44_Female` and `Character_Male_36`. Light look-alike: 70 of 200 made-up normal drivers.
- **Not tested:** two or more players, a real phone, shutting the window on a monster driver, staring at the car the whole way to the bay, quarantining that customer to the end, all monsters in all car models.
- Backup: `ScriptBackups["2026-12-30_BeforeHumanStarerAndMonsterDriver"]`.

## 2026-12-30 (Aizu + Claude): five player reports fixed: stuck cars, horn, repeated lines, CCTV, phone help (saved Gameplay v1302, not published)

- **Cars stuck on the lift:** the lift's arms and posts blocked the wheels when a car reversed out. All parts of `ServerStorage.LiftTemplate` are now in the collision group **`CarLift`**, which does not touch cars.
  - A car that makes less than 0.75 stud progress in 5 s (nobody in the way) switches to the rail: `PhysicsVehicleConfig.DRIVER.IDLE_TIME`, `IDLE_DISTANCE`. A rail car ignores the `Lifts` folder when it looks for the floor.
  - `RepairService.StopCar` also lowers a jacked car and removes the jack, so a released or quarantined car can always leave.
- **Horn, then hit:** a player who blocks a driving car hears three honks, 1.5 s apart. Still there: the car drives on and throws the player away. No damage, they get up after about 2 s.
  - `ShopSystem.CarHornService`, `ShopClient.CarHitController`, numbers in `Shop.CarHitConfig`, remote `CarHit`, sound `CustomerTemplates.CarHitSound` (audio already in the game). NPCs are never hit: the car waits for them, without a horn.
- **Repeated lines:** a customer never gets one of the last two personalities (`CustomerConfig.ROLE_MEMORY`), and every line list plays its least recently used line first. The recorded `Waiting` lines are used as second greetings.
  A strange customer who repeats a line is still a clue on purpose.
- **CCTV on the floor:** the aim is shared, and it stayed where the last player or a scare left it. Now a camera goes back to its normal view 6 s after nobody watches it, and turns back after following a figure. You can't tilt lower than
  44 degrees down. Cam 01, 02 and 05 look a bit higher (`HomePitch` on the markers in `Markers.CCTV`). Numbers in `CctvShared`.
- **Phone help for repairs:** one line at the top of the screen says what to do with the finger, per step ("DRAG the red clamp onto the + post"). Touch only.
  - `ShopClient.RepairCoach`, plate `StarterGui.ProcedureUI.Coach`, texts in `ProcedureShared.COACH`. A new repair calls `RepairCoach.Show(key)` each step; `RepairController` hides it at the end.
  - The wrong-tool message on touch says "Tap TOOLS to pick it" instead of a key.
  - Touch / gamepad / mouse now comes from `InputHint.Kind()` (`UserInputService.PreferredInput`) in the repairs, CCTV, case folder, pause menu and tutorial. Don't use `GetLastInputType` for this.
- **Tested in Play (one player):**
  - Seven cars in and out, one at a time, bays 1 and 2: all arrived, leaving took 13-14 s (before: up to 67 s). An eighth got into bay 2; its way out was not read.
  - Blocking a car as a player on physics and on the rail, stepping away in time, an NPC in the way. A jacked car comes down.
  - 14 made-up customers in a row. Cam 05, 02 and 01, the tilt and the way back.
  - Galaxy A06 simulator: help for battery charging, polishing (tin and cloth lines), the radiator up to pouring, and the wrong-tool message. The wheel's own help line shows too.
- **Not tested:** a real phone, two or more players, a released car coming off the raised lift, the camera turning back after a scare, the help while taking the charger off, the tire pump on a phone.
- Backups: `ScriptBackups` and `TemplateBackups`, `2026-12-30_BeforePlayerReportFixes`.

## 2026-12-30 (Aizu + Claude): lever timing changed, new models in, feedback goes to Discord (saved Gameplay v1298, not published)

- **Lockdown, new order (owner's description):** Quarantine -> red light, "PULL THE RED LEVER" -> somebody pulls it -> siren and **15 s countdown** -> office window and office door shut by themselves -> **10 s** shut, the anomaly
  haunts -> both **open again** by themselves -> the tow truck takes the car. Nobody has to open anything any more.
  - Nobody pulls within 25 s: the countdown starts by itself, so one player can't hold up the crew.
  - Everybody already inside with window and door shut by hand: the lever is skipped.
  - Only the office window and office door shut. The bay shutters and `BackDoor` stay as they are.
  - Numbers: `LockdownConfig.CALL_SECONDS`, `COUNTDOWN_SECONDS`, `HOLD_SECONDS`. State attribute `Lockdown`: `Call` / `Alarm` / `Hold` / `Tow`. `LockdownLever`: `Arm`, `Throw`, `Seal`, `Reset`.
- **Models:** the Blender lever and feedback box are uploaded (one model, four static meshes, asset 137817837654322, our group) and in the place. The old ones are in `TemplateBackups`.
- **Feedback:** the box opens our own form (`StarterGui.FeedbackGui.Panel`, `ShopClient.FeedbackController`) instead of Roblox's window. The server (`ShopSystem.FeedbackService`) filters the text and sends it to the team's Discord.
  - Limits: 3 to 300 letters, one message per player per 60 s. Texts and limits: `Shop.FeedbackShared`. Look of the Discord message: `ShopSystem.FeedbackConfig`.
  - Bad words: `TextService:FilterStringAsync`. If the filter fails, or only `#` is left, nothing is sent. The chat already used `TextChatService`, which filters by itself.
  - **The webhook link is a secret.** It is only in the server module `ShopSystem.FeedbackWebhook`. Never copy it into this repo, a client script or a log.
  - **Needs "Allow HTTP requests" in the Gameplay place (Experience Settings, Security).** The owner turned it on (30 Dec). Lobby and Gameplay showed different values, so check it in each place. When it is off, the form says "It could not be sent. Try again later."
- **Tested in Studio, one player:** lever pulled (shut after 15.0 s, open after 10.0 s), nobody pulls while standing outside, normal customer held by mistake, one real quarantine with the tow truck (43 s).
  Form on PC (real typing, game keys stay quiet) and on the Galaxy A06 simulator, cooldown, empty, too long and broken texts, content of the Discord message. One real test message sent from Studio through the form: Discord accepted it. No script errors.
- **Not tested:** the word filter (it does nothing in Studio), two or more players, a real phone and its keyboard.
- Backups: `ScriptBackups` and `TemplateBackups` `["2026-12-30_BeforeLeverModelAndFeedbackForm"]`.

## 2026-12-30 (Aizu + Claude): UGC missions count properly (Gameplay v1295 + Lobby v720, published by the owner on 30 Dec)

Fixes the reports from the investigation below. Backups: `ScriptBackups["2026-12-30_BeforeUgcProgressFix"]` in both places.

- **Playtime:** `LeaderboardService` checks every 10 s (was 60 s). Moving 1 stud, turning 10 degrees or using a prompt counts as playing. After 3 minutes without any of these the minutes stop. Left-over seconds carry over to the next night. Numbers: `LeaderboardConfig.PLAYTIME_*` (same file in both places). The playtime leaderboard uses the same count.
- **Antler piece:** the player who presses E gives it to the whole crew (`UgcGoalService.give`). Everybody gets their own next piece. Still one per game.
- **Finished games:** win or lose, both count (owner decision). A last night skipped by an admin still does not count.
- **Admin commands** still switch the leaderboards off for that server, but not the UGC missions. Minutes after a command go to the new save field `Ugc.Minutes`; the mission shows `Playtime + Ugc.Minutes`.
- **Rejoining (owner decision: keep):** a player who is not there when the last night starts gets no game, even if they come back.
- **Progress line:** first note on the shift report: "Free UGC so far: 108 of 120 minutes, 1 of 3 games, 0 of 3 antler pieces." Player attribute `UgcProgress`, needs in `UgcPieceConfig.GOALS`. If you change a `Need` in the Lobby's `UgcConfig.MISSIONS`, change it there too.
- **Lobby texts:** "Win or lose, play until the end" and "One per game, for the whole crew".
- **Tested:** stand-ins with the real code (one spot 59 of 59 min, was 9; AFK 3 of 59; after an admin command; crew of 3 sharing a piece; rejoiner gets nothing). In Play, alone: turning only, minutes after an admin command, 3 lost nights = 1 game, piece pickup, paper line, Lobby mission value 108/120, text fit on PC.
- **Not tested:** two real players, a real phone, the live game.
- **Live check (30 Dec 08:12 to 08:17 UTC, read only):** the new save field `Ugc.Minutes` is in the save of every online Gameplay player found (11 of 11) and of the Lobby player, so both new versions are running. Given-back games: 6 of 33 arrived, 27 waiting for the player's next join. **Not seen yet:** a lost game counted in the live game, nobody had finished one since the restart.
- **Publish:** Gameplay first, then the Lobby right after. The old Lobby drops `Ugc.Minutes`. Old servers keep the old rules until they close.
- **Lost games given back (30 Dec, owner's yes):** 24 players got their missing games (34 in total), one of them also the playtime mission. Sent with `ProfileStore:MessageAsync` as the existing `Ugc` message (`List = "Games"`, `Id = "back-1230-1"` to `"back-1230-3"`), so no save was overwritten and sending twice changes nothing. All 24 checked right after: the messages are in their saves and are used the next time the save loads or auto-saves. 2 of the 26 on the list had finished alone.
- **Found later:** 9 more players with one lost game each, also given back (owner's yes), same message. Names are not in this repo.
- **Seen working live:** two online players received their games and their missions ticked to complete.
- **Stock:** nearly gone (2 of 50 left), so the owner restocked on 30 Dec: 100 in total, 51 left right after. No code change needed: sign and mission window show the new numbers by themselves (checked in Play). Restock = change the quantity on the item's configure page; Roblox takes a fee per extra piece.
- **Reading many saves:** Studio in Edit got stuck after a few hundred reads. A temporary server script in Play read 187 saves in 16 s.

## 2026-12-30 (Aizu + Claude): investigation, UGC mission progress that "does not count" (fixed in the entry above)

Checked the live saves (read only, 923 players, 102 of them with 3 or more nights) and replayed the credit code with stand-in players.

- **1. Lost games give nothing.** `UgcGoalService.GameEnded` only counts a game when the verdict is Won. A crew that plays all nights but fails 3 of them gets 0. In the live saves 38 of the 102 players lost a game, and 17 of those have 0 of 3. One player finished three full games (9 nights) and has 0. The mission title only says "Finish 3 games".
- **2. One admin command switches off credit for the whole server.** `LeaderboardConfig.TAINT_ADMIN` (Item, Perk, Bank, Skip, Clock, Anomaly, NextGuest, Grant ...) sets `tainted` in `LeaderboardService` until the server closes. Playtime and Games then stop for everybody there, without any message. Built for the leaderboards, but `Earned` is also used by the UGC missions. The live saves show this pattern once (3 nights and a win saved, playtime and games frozen), on an account that is on the admin list, so it was probably their own command. Whether normal players in the same server were hit is not proven: Roblox throttled the old save versions before all could be read.
- **3. Missing the start of the last night.** `present` is only filled in `NightStarted`, so a player who disconnects before the last night and rejoins during it gets no game. Seen in the replay, not proven in live data.
- **4. Playtime misses minutes (real bug, reports from players).** `LeaderboardService.noteMovement` looks once per minute and only asks "is the player 3+ studs away from the last spot?". Somebody who works around one place (till, car) and stands near the same spot at each check counts as idle after 3 minutes. Replay with the real code on a fast clock: walking around 57 of 59 min, working around one spot 9 of 59 (worst case). Live example: 3 nights finished in about 50 minutes, 6 minutes counted. The orientation, the time between nights and the last part minute of each night are not counted either.
- **5. Antler pieces work, but the rules are hidden.** All 12 spots tested in Play: reachable, visible, pick-up works. Only the player who presses E gets the piece, not the crew. At most one per game, it appears 3-7 minutes into a night and is removed when the night ends. The hint is one short notice.
- **"Won 3 games but it does not count" (second pass, all 969 saves read, no errors):** exactly one save shows more wins than counted games: 3 different winning endings, 2 counted. It is the admin-list tester from point 2. In that last match playtime, nights, calls and the game all stayed frozen, which fits an admin command (the save does not log which one). All 41 players with 3 or more counted games have the mission ticked. 11 players have 9+ nights and fewer than 3 counted games: this one, and 10 whose saves fit lost games or games they left early.
- **Limit of the scan:** an ending is stored only the first time, so three wins with the same ending look like one. For the low scorers this was checked through the hourly save versions.
- **Wins from before the UGC missions existed do not count** (`Ugc.Games` did not exist yet). One player has such a win (26 Dec).
- **6. No progress is shown during a match**, only in the lobby, so all of this looks like "it did not count".
- **Checked and fine:** saving between places, guests (Ubi has no badge but is not in the game yet), coins, share step.
- **Can look like a bug:** lobby and endless time do not count; missions only update in the lobby and stay hidden until both steps are done.
- **Decided:** lost games count, see the entry above. Still open: giving lost progress back.

## 2026-12-30 (Aizu + Claude): quarantine lockdown with one red lever (saved Gameplay v1294)

**Timing, models and phases changed later the same day, see the top entry.**

Answers the player suggestion "the game waits for the player who stays outside, and the ghost does nothing until then".

- **How it works now:** Quarantine -> siren and turning red light. The red lever between the window and the office door shuts both together. After 18 s they shut by themselves. The anomaly walks up, knocks and talks from the first second.
- **Somebody outside when it shuts:** chased once, then they can still open the office door (it shuts again after 2.5 s). The objective says `GET BACK TO THE OFFICE`. A full catch only happens if `ScareDirector.Take("Loud")` allows it. Otherwise the figure runs up, bang, short dark.
- **Somebody inside opens the door:** still the face scare. **Normal customer held by mistake:** knocks, complains, walks away, no ghost.
- Closing the window and door by hand still works (nothing has to be pulled) once everybody is inside.
- **Where:** `ShopSystem.LockdownService` (rewritten), new `ShopSystem.LockdownLever`, `ShopSystem.LockdownConfig` (all times: `ALARM_SECONDS`, `CHASE_*`, `DOOR_RECLOSE`, `LEVER`), `ShopClient.LockdownBeacon` (light), `ShopClient.ObjectiveState` (countdown), texts in `Shop.ShiftShared`, `StarerScene.RouteTo` exported, model `Workspace.ShopSetup.Office.LockdownLever`. The state attribute `Lockdown` is now `Alarm` / `Hold` / `Tow` (no more `Gather`), and `LockdownEnds` holds the end of the countdown.
- `Office.RulesSheet` moved 0.68 stud to the right to make room (old X in its attribute `OldX`).
- **Models:** the lever in the game is still a simple one made of Parts. New Blender models for the lever and the feedback box are in `art/lockdown/` (`out/sheet.jpg`, `out/LockdownProps.glb`). Uploaded and swapped in later the same day. Keep the names `Handle`, `Beacon`, `Spinner`, `Box.PromptPoint.LeverPrompt` and `FeedbackBox.Body.PromptPoint.FeedbackPrompt`.
- **Tested in Studio, one player:** lever pulled, nobody pulls (shuts at 18 s), player outside (chased, came back in, door shut behind), normal customer, everything already shut, door opened from inside, and one real quarantine from the customer's arrival to the tow truck. No script errors.
- **Not tested:** two or more players, a real phone, the figure's full catch during a lockdown (`Take` said no each time, so only the near miss was seen).
- Backup: `ScriptBackups["2026-12-30_BeforeLockdownLever"]`. New siren sound: ASSET_SECURITY_REPORT.md.

## 2026-12-30 (Aizu + Claude): player suggestions: faster cars, router in the office, feedback box, staring figure (saved Gameplay v1289, not published)

- **Cars are about a third faster.** Arrive 10 s (was about 15), into the bay 16-21 s (was 24-30), drive off 13-14 s (was 20-22). Parts shoppers and the tow truck are faster too.
  Numbers: `ShiftConfig` (`ARRIVE_SPEED`, `BAY_SPEED`, `REVERSE_SPEED`, `DEPART_SPEED`, `GEAR_PAUSE`), `PhysicsVehicleConfig.PATH` and `DRIVER`, `RetailCustomerConfig`, `TowConfig`.
- **Router** `ShopSetup.Router` is now on the office wall beside the laptop. The camera message says "RESET THE ROUTER BY THE LAPTOP" (`NightShared.FEED.HackedDetail`).
- **Feedback box** (own form and Discord since the top entry) `ShopSetup.Front.FeedbackBox`, outside between the office door and the service window. "Give feedback" opens Roblox's own feedback window
  (`SocialService:PromptFeedbackSubmissionAsync`, client `FeedbackController`, `Shop.FeedbackShared`). Answers: Creator Dashboard, Audience > Feedback. Roblox allows one per player per day, and never the owner.
  `StarterGui.FeedbackGui` only frees the mouse while the window is open.
- **Staring figure**, new random event `Starer` (`AnomalyCatalog`, scene in `ShopSystem.StarerScene`, client `StarerController`, numbers `ScareConfig.STARER`):
  - Tonight's visitor stands far away and stares. Look for 1.2 s: heartbeat. Look away: it calms down. Look for 4 s, or walk within 15 studs: silence, then it runs at you at full speed.
  - If `ScareDirector` allows a loud scare it ends in the face jumpscare. If not, it reaches you, bang, short dark, gone. If you are in the office with the door shut it pounds on the door instead.
  - It never appears or disappears in view: it is placed only where nobody is looking, and after 90 s it leaves when nobody is looking.
  - Only while an anomaly customer is there (`AnomalyPresent`, `NotWithNormal`). It is not a quarantine clue. Spots: `Markers.Starer`. Night 1 has it rarely (first-night limits).
  - `RunnerController` got `route.Miss` (runs up and is gone, no camera lock). Test: `ServerStorage.AnomalyDebug:Invoke("Starer", "Stare" | "Miss" | "Strike")` while looking away from the spots.
- **Tested in Studio Play (one player):** all 10 cars arrive, park and leave without drifting; a car at full speed stops 15 studs before a person; shopper parks and leaves; tow truck takes a car from both bays;
  router event from start to reset; feedback box sign and prompt; staring figure: look away, miss, jumpscare, closed door, ignored.
- **Not tested:** the real Roblox feedback window (it does not open in Studio), the staring figure coming by itself in a normal night, two or more players, a real phone.
- Backups: `ScriptBackups["2026-12-30_BeforeFasterCarsRouterFeedback"]` (also the old Router), `ScriptBackups["2026-12-30_BeforeStaringFigure"]`.

**Quarantine lockdown:** done, see the entry above.

## 2026-12-30 (Aizu + Claude): small "YOU GOT IT!" animation after claiming the free UGC (saved Lobby, not published)

- `StarterGui.UgcScreen.Content.Panel.Reward` + `LobbyClient.UgcReward`: the panel goes dark, the antlers spin in with a gold glow and confetti, the title stamps in, then a "Nice!" button closes it.
- It plays only after the player pressed Claim **and** Roblox confirmed that they own the item (`FreeUgcOwned`). If they closed the FREE UGC window while waiting, it opens again to show it.
- Timing, colours, number of confetti pieces and sounds: `UgcConfig.REWARD`. Only sounds that were already in `SoundService.UISounds`. With Reduce Motion on, the result shows at once without movement.
- Tested in Studio with a faked server answer: PC, Galaxy A06, Reduce Motion, window closed early. Not tested with a real claim.
- Backups: `ScriptBackups["2026-12-30_BeforeUgcReward"]`, `TemplateBackups["2026-12-30_BeforeUgcReward_UgcScreen"]`.

## 2026-12-30 (Aizu + Claude): the free UGC can be claimed, with live stock (saved Lobby v716, not published)

- Roblox approved the item: **Rusty Exhaust Antlers**, asset `100304132787088`, free, 50 pieces, 1 per player, only sold inside our game (server prompt only).
- **Claim:** FREE UGC window, stage 3 "Claim". `FreeUgcServer` checks steps and missions (`Ugc.Goals.Complete`), then `ServerScriptService.FreeUgc.UgcPrize` opens the Roblox window.
- **Nothing is saved as "claimed".** The game asks Roblox `PlayerOwnsAssetAsync` after the window and on every join. Only a yes gives `FreeUgcOwned = true`. Window closed, error or sold out = missions stay done, try again.
- **Stock:** `UgcPrize` reads `Remaining` and `TotalQuantity` every 60 s and after a claim, into attributes on `ReplicatedStorage.FreeUgc` (`StockLeft`, `StockTotal`, `StockOpen`).
  Every TextLabel with the tag `UgcStockSign` shows `50/50 LEFT`, later `ALL CLAIMED`. Wording: `UgcConfig.COPY.SignLeft` / `SignGone`. A restock on the Creator Dashboard is picked up by itself.
- The window also shows how many are left. A player who finished everything and has not claimed gets the window on join. The prize picture and name are the real ones.
- The three loose antlers in `Workspace` (touching one put it on for free) are now in `ServerStorage.UgcUploadSources`.
- **Tested in Studio:** real stock read, sign, refusal without missions, Roblox window opens and closing it reports "not taken", screens on PC and Galaxy A06 (finished state faked on the client),
  and `UgcPrize` with stand-in players (14 cases, for example item arrives late, last piece taken by someone else, player leaves, Roblox down, double press).
- **Not tested: a real claim by a real player.** The owner account can't do it, Roblox gave the creator a copy when the item was made. Use another account after publishing.
- Backups: `ScriptBackups["2026-12-30_BeforeUgcClaim"]`, `TemplateBackups["2026-12-30_BeforeUgcClaim_PrizeItem"]`.

## 2026-12-29 (Aizu + Claude): the CREW list scrolls to the last player (saved Lobby, not published)

- Bug: `StarterGui.PlayerListUI.Panel.Body.List` had a `UISizeConstraint` (max 330). It also capped the automatic canvas, so everyone after about the sixth player was unreachable.
  The constraint is gone (`PlayerListClient.fitList` already limits the box by `MaxRows`), scrolling is vertical only and the bar is 5 px.
- **Rule: no `UISizeConstraint` inside a `ScrollingFrame` with `AutomaticCanvasSize`.** No other list in either place has one.
- Tested in Studio Play with 60 rows (59 fake): mouse wheel on PC, finger drag on the Galaxy A06 simulator, tap still opens the profile. Not tested on a real phone.
- Backup: `TemplateBackups["2026-12-29_BeforeCrewScroll_PlayerListUI"]`.

## 2026-12-29 (Aizu + Claude): every overhead tag has a second line with the class name (saved Lobby, not published)

- `LobbyClient.OverheadTags`: under the name every player now shows their class (SLOTH, LUST, MECHANIC...) in the class colour, or NO CLASS in grey.
  Team ranks (DEVELOPER, STAFF...) and the NIGHT OWL pass keep their gold line instead. All players see the same tag.
- Colours: `ReplicatedStorage.UIAssets.OverheadConfig.SUB_INK`. Names come from `ClassConfig.COPY`.
- Tested in Studio Play with one player and all 11 classes, no class, a team rank and the pass. Not tested with a second real player.
- Backup: `ScriptBackups["2026-12-29_BeforeOverheadClassLine"]`.

## 2026-12-29 (Aizu + Claude): new Lobby admin panel, admins can enter a running match (saved Lobby v711 + Gameplay v1284, not published)

- **Publish both places, Gameplay first.** An old Gameplay server kicks a visiting admin with RJ05 and does not list its match.
- **Lobby panel** (`StarterGui.AdminScreen`, `LobbyClient.AdminScreen`): rebuilt in the "new panel" look with tabs MATCHES, GIVE, ITEMS, CLASSES, MESSAGE. The player is picked
  from a list instead of `<` `>`. `AdminClient` is gone; `StarterGui.AdminUI` only holds the ADMIN button. The Gameplay panel is unchanged.
- **Matches:** every Gameplay server writes its match to the MemoryStore sorted map `ANOM_LiveMatches_v1` (host, crew names, mode, night). The Lobby lists them, with a search, and ENTER
  teleports the admin in (`ServerScriptService.Admin.MatchVisitService`).
- **Visitors in Gameplay:** the server checks the admin itself (`Admin.AdminAccess`). A visitor has the player attribute `AdminVisitor` and does not count as crew:
  no vote, coins, records, badges, UGC progress, tutorial or solo time. New rule: **count the crew with `Matchmaking.CrewList.Players()`**, not `Players:GetPlayers()`.
- When the last crew member leaves, the visitor is sent back to the Lobby after 3 s, so an Endless run never plays on without its crew.
- Fixed on the way: the Gameplay crew list never showed banners and the ADMIN tag (`CrewController.dress` was called in the wrong place). Not seen on screen yet, it needs two players.
- `MatchConfig`, `MatchStore` and the new `AdminAccess` are identical in both places (hashes compared).
- **Tested in Studio:** the panel with fake matches on PC and Galaxy A06 (list, search, ENTER, coins +1 and -1, announcement to this server, F2); the join script with stand-in players
  (10 cases: crew, admin, non-admin, wrong match, wrong server, not from the Lobby, empty server, records, crew leaving); a normal solo night still starts.
- **Not tested:** entering a real running match (needs two accounts live), and a non-admin account on the live game.
- Backups: `ScriptBackups["2026-12-29_BeforeAdminPanel"]` and `TemplateBackups["2026-12-29_BeforeAdminPanel_AdminUI"]` (Lobby), `ScriptBackups["2026-12-29_BeforeAdminVisit"]` (Gameplay).

## 2026-12-29 (Aizu + Claude): Lobby display antlers show the new UGC look (saved Lobby v706, not published)

- **Changed:** `Workspace.UgcCorner.Floating.Antlers` has the new antler mesh and texture (same assets as the entry below, 2.5x size). The chain attachments stayed in the same world spots, no script changed.
- **Backup:** `ServerStorage.TemplateBackups["2026-12-29_Antlers_BeforeNewModel"]`.
- **Tested in Play:** they float, and all 6 chains stay on their anchors and point at the antlers.
- **Not changed:** the prize picture in the FREE UGC window (`StarterGui.UgcScreen...Prize.Show.View.Item`) is still the old dark model with the name "Mystery antlers". Waiting for the owner's choice.

## 2026-12-29 (Aizu + Claude): free UGC antlers rebuilt with a real metal texture (saved Lobby v705, not published)

- **What:** the owner's plain grey `Workspace.ExhaustAntlers` was rebuilt in Blender with the same design and size: clean clamps, screws, spark plugs and key, new texture (rusty steel, burnt blue/gold tips).
- **Where:** `Workspace.ExhaustAntlers_fixed.ExhaustAntlers` (Lobby), next to the old one. The old one is unchanged.
- **Setup:** Hat, one mesh with 3,976 triangles (limit 4,000), `SurfaceAppearance` and an empty `TextureID` (Roblox refuses both together). The import turned the model 180 degrees, so `HatAttachment` and `ThumbnailCameraValue` are turned too.
- **Assets (group):** model 88165761237848, mesh 131616685906163, color 96659445856913, normal 109091512068301, roughness 75757326492449, metalness 96763988201656.
- **Tested:** Roblox's `ValidateUGCAccessoryAsync` passes with no issues; worn on the owner's avatar and a plain avatar in Edit mode, same place as the old one.
- **Not tested:** in Play, and the real Marketplace upload (the owner does that).
- **Before publishing the Lobby:** remove both loose antlers from `Workspace` (`ExhaustAntlers` and `ExhaustAntlers_fixed`), or players can pick them up. Ask Aizu first.
- **Open:** the Claim tab stays on "Soon" until the item is approved.
- The Blender source stays on Aizu's PC only, so the UGC can't be copied from this public repo.

## 2026-12-29 (Aizu + Claude): 3D pictures for the passes too (saved Lobby v700 + Gameplay v1280, not published)

- All 8 cards in the PASSES tab show a 3D picture instead of a white logo: class cards (All Classes), coins (2X Coins), XP badge (2X XP), bag (+1 Item Slot), heart with plaster (Second Wind), garage (Workshop Tycoon), owl on a moon (Night Owl), black car with crown (VIP Car).
- Owner said yes to the upload: 8 images under group 225192202. The 7 pass IDs are in `PassConfig.PASSES[*].Icon`, a shared file, identical in both places. All Classes uses `SupplyLookConfig.PASS_ICON`, which is also the fallback for a pass without an icon.
- `PassTemplate`: picture 110 px (was 88) with the same `Hover` as the items. `SupplyCounter` calls `PanelKit.Hover` for pass cards.
- `SupplyCounter.loadPictures`: loads all shop and pass pictures once, in the background, when a player first walks up to the counter. Without it the lower passes stayed empty for up to a few seconds the first time.
- Source: `art/item-pictures/passes_labels.py`, `passes.py` (Blender), `passes.sh` (all 8 at once), then `finish.py`.
- The icons of the passes on the Roblox website are not changed.
- Backups: `ScriptBackups` (both places) and `TemplateBackups` (Lobby), "2026-12-29_BeforePassPictures".
- **Tested:** all 8 cards on PC, hover and mouse leave, small phone (A06), console clean on the phone run. **Not tested:** buying a pass, a real phone, a slow connection (the pictures were already in Studio's cache when the background loading was tested).

## 2026-12-29 (Aizu + Claude): 3D item pictures in the supply shop (saved Lobby v699, not published)

- The 12 items in the shop and inventory now show a picture of the real 3D model (the same models as in the bag) instead of a white logo. Passes keep their logos.
- Pictures, not live 3D: a picture costs a phone no more than the old logo. Uploaded as images under group 225192202, IDs in `SupplyLookConfig.ICONS`. Used by the counter shop, its inventory and `SupplyScreen` (car panel).
- Source: `art/item-pictures/` (`render.py` in Blender with `set=items` and `set=extras`, then `finish.py` for the 256 px file with the white edge). A new item needs a picture made the same way.
- Card templates: icon 98 px (was 70), a little to the left of the badge, with a `Hover` UIScale. Loadout slots: icon 44 px (was 34).
- `PanelKit.Hover(button, icon, motion, look)`: with a mouse the picture grows and tilts a little (`LOOK.Hover`, `HoverTilt`, `HoverInfo`). Off on touch and with Reduce Motion. A tilted picture is still cut off correctly at the edge of the list.
- Backups: `ScriptBackups` and `TemplateBackups`, "2026-12-29_BeforeItemPictures".
- **Tested:** shop (all rows), inventory with items, supply screen layout (opened by hand), hover and mouse leave, small phone (A06) with a tap, passes tab, console clean. **Not tested:** buying an item, a real phone.

## 2026-12-29 (Aizu + Claude): final gacha chances, set per class (saved Gameplay v1279 + Lobby v698, not published)

- Owner decision, this replaces the entry below: Night Owl and Envy **8%** each, Medium and Gluttony **5%** each, Inspector, Regular and Wrath **1%** each. Together 29% per pull (it was about 26% before today).
- To make room: Common 54%, Rare 30%, Epic 12%, Legendary 4%. Legendary still guaranteed within 40 pulls.
- In `GachaConfig.POOL` the weights of Rare, Epic and Legendary are now the real percent: they add up to 30, 12 and 4. Keep it like that when you add a prize. Common still uses simple shares.
- The texts of "Role Gacha x1" and "x10" on Roblox show the same odds.
- **Tested:** 400,000 rolls match, class cards and odds screen show 8 / 8 / 5 / 5 / 1 / 1 / 1, console clean. **Not tested:** a real pull.

## 2026-12-29 (Aizu + Claude): gacha chances again, Epic 8%, Legendary 2.5% (saved Gameplay v1278 + Lobby v697, not published)

- Owner decision: Epic 8% (was 13%), Legendary 2.5% (was 4%). Rare stays 30%, Common takes the rest: 59.5% (was 53%). `GachaConfig.RATES`, identical in both places. Legendary is still guaranteed within 40 pulls.
- An exclusive class is now 14.1% per pull (was 17.1%): Night Owl and Envy 4.6% each, Medium and Gluttony 1.8% each, Inspector, Regular and Wrath 0.4% each.
- **Texts on Roblox corrected (owner's yes):** the descriptions of "Role Gacha x1" (3735713171) and "x10" (3735713219) show these odds now. Change them again whenever `RATES` changes. Until both places are published, the live game still uses its older chances.
- **Tested:** 400,000 rolls (59.5 / 29.9 / 8.1 / 2.5), longest wait for a Legendary 40 pulls, odds screen and prize cards show the new numbers, console clean.
- **Not tested:** a real pull in the game.

## 2026-12-29 (Aizu + Claude): All Classes bundle is on sale (saved Gameplay v1277 + Lobby v696, not published)

- Owner said yes to R$799. Developer product **3755040005** "All Classes", set as `ClassConfig.BUNDLE.Product` in both places. The card is now the first one in the PASSES tab. Players see it after the owner publishes both places.
- **Prices in Studio are about 20% lower than the real ones** for Aizu's account (this product shows 640, 2x Coins 240 instead of 299). Read the real price in the Open Cloud list or the Creator Dashboard. Real class prices: Mechanic 49, Diagnostic 79, Security 79, Clerk 99 (306 together), one pull 39, ten pulls 349.
- **Tested:** the receipt code of both places with a pretend player (all 11 classes, +300 XP only for owned classes, same receipt twice gives nothing extra, player offline waits), the card, OWNED when a player has every class, the odds screen (53 / 30 / 13 / 4). Console clean.
- **Not tested:** a real purchase, and pressing the buy button.
- **Done later the same day (see above):** the texts of the products "Role Gacha x1" and "x10" on Roblox said Rare 70%, Epic 25%, Legendary 5%. The game used Common 53%, Rare 30%, Epic 13%, Legendary 4%.

## 2026-12-29 (Aizu + Claude): real models and icons for the three new items (saved Gameplay v1276 + Lobby v695, not published)

- Owner said yes to the upload. Model 84578889436506 and icons 88907230630282 (fuse), 139210665370591 (wedge), 125879889803290 (camera), all in group 225192202.
- The stand-ins are gone: `HandProps.ItemBag` and `ServerStorage.ItemAssets.DoorWedge` use the Blender meshes. The old shapes are in `TemplateBackups["2026-12-29_BeforeItemMeshes"]`. Icons are set in the Lobby `SupplyLookConfig.ICONS`.
- **Tested in Studio:** open bag with the three items, wedge placed at the back door by using the item, wedge breaking and going away, photo of a normal customer with the weaker flash and smaller size, the three icons in the shop. Both consoles clean.
- **Not tested:** the new bag models on the Galaxy A06, a real phone, buying the new items.
- **Still open:** the "All Classes" product (hidden until the owner says yes to name and price).

## 2026-12-29 (Aizu + Claude): Spare Fuse, Door Wedge, Instant Camera, rarer exclusive classes, class bundle ready (saved Gameplay v1275 + Lobby v694, not published)

Asked by Aizu: three new items, a bundle with every class, exclusive classes a bit rarer in the gacha, the shop panel a bit more to the left, and the item models made in Blender.

| Item | Price | What it does |
| --- | --- | --- |
| Spare Fuse | 50 | Power out? The lights come back at once. Not used up while the power is on |
| Door Wedge | 50 | Put it at the back door or the office door. It holds one attack, then it breaks. One per door |
| Instant Camera | 70 | Photo of a customer within 16 studs. If the customer is wrong, 75% chance the photo shows one real sign. The answer per customer is fixed, a second photo says the same |

- **Gacha:** Common 53 / Rare 30 / Epic 13 / Legendary 4 (was 50 / 30 / 15 / 5). An exclusive class is now 17.1% per pull (was about 26%): Night Owl and Envy 4.6% each, Medium and Gluttony 2.9% each, Inspector, Regular and Wrath 0.7% each. The new items are gacha prizes too, 3 at a time.
- **Class bundle ("All Classes"), built but hidden:** gives all 11 classes, and +300 XP for each class the player already owns. `ClassConfig.BUNDLE.Product = 0` keeps the card hidden. It needs a real developer product, made only after the owner's yes; then set the ID in **both** places.
- **Shop panel:** `StarterGui.CounterScreen.Panel` attributes `Shift` 0.05 (PC) and `SmallShift` 0.012 (screens lower than `SmallHeight` 500), so it does not cover the keeper's face.
- **Wedge in the scares:** the door ram and the monster that runs from the camera both stop at a wedged door. No open door, no power cut, no jumpscare; the monster bangs, the lights flicker, it is gone.
- **Where:** both places `ItemConfig`, `GachaConfig`, `ClassConfig` (identical), `PlayerDataService` (bundle branch, patched separately). Gameplay: `ShopSystem.DoorWedgeConfig` and `DoorWedgeService` (new), `ItemService`, `GeneratorService.Fuse`, `DoorRamService`, `AnomalyDirector`, `ShiftShared`, `ScareConfig.RUNNER.HELD_*`, `ShopClient.InstantPhotoConfig` and `InstantPhotoController` (new), `DoorRamController`, `RunnerController`, `StarterGui.InstantPhotoUI`, `HandProps.PhotoFlash`. Lobby: `SupplyCounter`, `SupplyLookConfig`.
- **Models:** made in Blender (`art/bag/extras.sh`, about 25 s, result `art/bag/out/ItemExtras.glb`), icons in `art/supply-icons`. **Not uploaded yet:** the game still shows stand-ins made of parts and borrowed icons until the owner says yes.
- **Backups:** `ScriptBackups["2026-12-29_BeforeNewItems"]` (both places), `TemplateBackups["2026-12-29_BeforeNewItems_ItemBag"]` (Gameplay).
- **Tested in Studio:** fuse with power on and off; wedge away from a door, on both doors, twice on one door; door ram with and without a wedge; camera chase with a wedge; photo with nobody near, of a normal customer and of a wrong one, also on the Galaxy A06; all 22 signs have a sentence for the photo; the bag with the three items; shop and passes on PC and Galaxy A06; bundle card with a temporary product ID (set back to 0) and what the bundle gives.
- **Not tested:** buying the new items, a real gacha pull with the new chances, a real Robux purchase, two players, a real phone. After the last photo test the flash was made weaker (2.8) and the photo smaller (height 0.6); those two numbers were not looked at again.

## 2026-12-29 (Aizu + Claude): cheaper supplies, every pass has 3 perks (saved Gameplay v1270 + Lobby v691, not published)

Asked by Aizu: the items and passes feel too basic, especially for Robux, and the prices should fit what a shift pays.

- **What a night pays:** about 230 to 250 coins (100 for the shift, about 38 for anomalies, about 80 for coins on the floor if all are found, 25 for the night event). The $ on the shift report is workshop cash, not coins. So items were too expensive: one single-use item cost up to more than a whole night.
- **New item prices (old):** Tire Patch 50 (150), Chip 40 (120), Jump Pack 50 (150), Salt 60 (200), Energy Drink 30 (80), Flare 30 (100), Pocket Watch 60 (250), CCTV Film 40 (180), Lucky Charm 80 (300).
- **Stronger items:** Energy Drink 40% faster for 45 s (was 30%, 20 s), Flare 2 minutes (was 1), Lucky Charm now adds 50% to every coin earned after using it (before only to the 100 shift reward, so it cost 300 and gave 50).
- **Item prizes follow the lower prices:** gacha items come 3 at a time, daily reward Energy Drink and Flare x3. Gacha and class prices are not changed.

| Pass | Perks now |
| --- | --- |
| 2x Coins | all shift coins doubled (night event too), daily reward coins doubled, free Lucky Charm every day |
| 2x XP | level and class XP doubled, whole crew +20% XP, free Diagnostic Chip every day |
| +1 Item Slot | one more slot, supplies 20% cheaper and 40 of each, free Jump Pack every day |
| Second Wind | first wrong hold forgiven, drinks and flares last twice as long, free Salt Pouch every day |
| Workshop Tycoon | +50% customer pay when hosting, holds 25% faster, free Tire Patch every day |
| Night Owl | sports car, chat tag, free Energy Drink and Flare every day |
| VIP Car | 6 seats, whole crew +20% coins, free Pocket Watch every day |

- **Where:** `PlayerData.PassConfig`, `ItemConfig`, `GachaConfig` (identical in both places), `PlayerDataService` (`AddCoins` now also returns the amount really paid, `coinScale`, `crewBonus`), Gameplay `ItemService`, `CoinPickupService`, `NightEventKit`, `ShiftService`, `ShiftShared`, `ClassController`; Lobby `DailyRewards.PassSupplyServer` (new, saves the day per pass in `data.PassGifts`), remote `PassSupplies`, `DailyRewardServer`, `DailyScreen`, `SupplyCounter`, `SupplyScreen`, `SupplyLookConfig`, `CounterScreen.Panel.PassTemplate` + `PassList`.
- **Crew bonuses don't stack:** two VIP owners still give +20%.
- **Also fixed:** the coin messages showed the amount before the bonus, so a 2x Coins owner still read "+10".
- **Backups:** `ScriptBackups["2026-12-29_BeforeShopPasses"]` (both places), `TemplateBackups["2026-12-29_BeforePassCards"]` (Lobby).
- **Tested in Studio:** coins with and without passes (anomaly 25, 60 with 2x + VIP, 90 with the charm; shift 360), one gift per pass per day, buying an item, 20% discount, drink lasts twice as long with Second Wind, daily reward doubled, pass cards on PC and Galaxy A06. Test profile put back.
- **Not tested:** a real Robux purchase, two players (crew bonuses), the 25% faster holds by hand, a new gacha pull, a real phone.
- **Not changed, needs the owner's yes:** Robux prices, and the pass texts and icons on the Roblox site (they still describe the old perks). A lost night still pays the full 100 coins.

## 2026-12-29 (Aizu + Claude): free UGC claim is locked until Roblox approves the item (saved Lobby v688, not published)

Asked by Aizu: the antlers are still in Roblox review, so nobody who finished all tasks should be able to press claim and lose it.

- **Nobody could lose it:** there is no claim in the code yet. The game only saves which missions are done (`Ugc.Goals`, with `Complete` when all are done). Nothing is saved as "claimed".
- **Changed:** for a finished player the Claim tab said "Ready". It now stays grey with "Soon", and the line below says "All missions done and saved! Claiming opens once Roblox approves the antlers." Tapping it only shows that line.
- **Where:** `ReplicatedStorage.FreeUgc.UgcConfig` (`COPY.Soon`, `COPY.InfoComplete`), `LobbyClient.UgcScreen` (`render`). Backup: `ServerStorage.ScriptBackups["2026-12-29_BeforeUgcClaimLock"]`.
- **When the item is approved, the real claim still has to be built.** Rules for it: the server checks `Ugc.Goals.Complete`, opens the Roblox item window, and marks "claimed" only after Roblox confirms that the player owns the item. Window closed, sold out or an error = not claimed, try again.
- **Tested in Studio (finished state set on the client only):** PC and Galaxy A06, tapping Claim changes nothing. **Not tested:** a real account that finished everything.

## 2026-12-29 (Aizu + Claude): 5 extra minutes when playing alone (saved Gameplay v1268, not published)

Asked by Aizu: 20 minutes is tight for one player, so solo gets 25.

- **Rule:** one player in the server when a story night starts = 5 extra minutes, on every night of every difficulty (Easy 1 = 25, Hard 5 = 31). Notice: "Working alone tonight: 5 extra minutes." (`StorySolo`). Endless has no clock, so nothing there.
- **Crew drops to one player during the night:** that player gets the 5 minutes too, once per night. A friend who joins later does not take them away.
- **Where:** `StoryConfig.SOLO_MINUTES`, `ShiftService` (`giveSoloTime`, field `Solo`), `ShiftShared`. Backup: `ServerStorage.ScriptBackups["2026-12-29_BeforeSoloMinutes"]`.
- **Tested in Studio:** solo night 1 and 2 start at 25:00 with the notice. Rules with made-up players: two players = 20, one of two leaves = 25, one of three leaves = 20, leaving after closing or after the report = nothing.
- On night 1 the "Notice to night staff" paper covers the message; the clock still shows 25:00.
- **Not tested:** two real players, a full night by hand.

## 2026-12-29 (Aizu + Claude): more cars until closing, nights 10 minutes shorter (saved Gameplay v1267, not published)

Asked by Aizu: more cars when the goal isn't full, and 20 minutes instead of 30.

- **More cars:** when all planned cars are done and the goal is not full, the night no longer ends at once. Cars keep coming until closing time (each one 35% anomaly, same as after the vote). Notice, once per night: "1 of 5 served. More cars will come until closing time." (`StoryMoreCars`). As soon as the goal is full, the vote opens.
- **Lost nights:** the night is lost if the goal is still not full at closing. If an anomaly already got out, the night is lost anyway, so no extra cars come after the planned ones.
- **Time:** every Easy / Medium / Hard night is 10 minutes shorter: nights 1 are 20 minutes, the longest (Hard 5) is 26. These are the times from before the +2 customers.
- **Watch this:** the scripted solo night of 2026-12-28 needed about 20 minutes for 3 cars + 2 shoppers = 5 served. So goal 5 in 20 minutes is tight solo, and Hard (6 or 7) is tighter. If players lose on time: raise `OpenMinutes` or lower `Quota` in `StoryConfig`.
- **Where:** `ShiftService` (`moreCars`, `customersLeft`, `run`), `StoryConfig`, `ShiftShared`. Backup: `ServerStorage.ScriptBackups["2026-12-29_BeforeMoreCars20Min"]`.
- **Tested in Studio (solo, planned cars cut to 1, cars refused at the door):** extra car arrives, notice, vote when the goal fills up, closing with 1/5 = LOST (quota), anomaly got out = no extra cars, clock 20:00 / 20:00 / 22:00 on Easy. No errors.
- **Not tested:** a full night by hand in 20 minutes, two players, a real phone.

## 2026-12-29 (Aizu + Claude): vote at the end of the night, 2 more customers every night (saved Gameplay v1266, not published)

Asked by Aizu: night 1 was "done" at 3 of 3 served, but it went on and nobody knew why.

- **Why it went on:** paid shoppers count for SERVED too, so the goal could be full while planned cars were still coming.
- **Vote:** as soon as the goal is full and no car is being worked on, everyone gets END THE NIGHT [Y] / KEEP GOING [N] for 25 seconds. The closing clock and the next car wait. More than half decides at once. A tie, or no votes at all, ends the night.
- **Keep going:** cars keep coming until closing time, also past the planned number. Pay and strikes work as before, so the night can still be lost. An END THE NIGHT [V] button (L3 on a controller) stays top right and calls the vote again, 20 seconds after the last one. With a car in the shop that car is finished first (HUD: LAST CAR). A tie or no votes means keep going here.
- **HUD:** SERVED 3/5 turns into GOAL DONE 5/5, then +1, +2. New notice when the goal is reached.
- **+2 customers and +2 quota** on every Easy / Medium / Hard night, and +10 minutes so the time per car stays about the same. Endless has no goal, so nothing changed there.
- **Anomalies:** the planned ones stay within the first cars (`Core` = customers - 2), so nobody ends the night before meeting them just because of the 2 new cars. The 2 new cars are each an anomaly 25% of the time, extra cars after the vote 35%. The night event also stays within `Core`.
- **Where:** rules, times and text `ReplicatedStorage.Shop.NightVoteShared`; server `ShopSystem.NightVoteService` + `ShiftService` (`askCrew`, `vote`, `holdClock`); client `ShopClient.NightVoteController`, `ShopClientConfig.NIGHT_VOTE`; UI `StarterGui.NightVoteUI` and `MainHUD.TopRight.EndNight`; remote `Remotes.NightVote`; numbers `StoryConfig`.
- The wait for a clean shop now stops at closing time too.
- Backup: `ServerStorage.ScriptBackups["2026-12-29_BeforeNightVote"]`.
- **Tested in Studio (solo, served count set by script):** vote after the last planned car, end by key, keep going by key and by tap, extra car after the vote, calling the vote again with a car waiting, no answer, closing by the clock, report NIGHT CLEARED, next night, night event holds the clock, PC and Galaxy A06 size. Vote rules with 3 made-up players: majority, change of mind, one leaves, time runs out.
- **Not tested:** two real players, a controller, a real phone, a full night played by hand with 5 customers (is 30 minutes enough?).
- **Open question (answered, see the entry above):** if all planned cars are done and the goal is NOT full, the night still ends at once as lost, even with time left.

## 2026-12-29 (Aizu + Claude): ANMU portal shows the game picture, name is now "Car Repair Anomaly" (ANMU lobby, saved, not published)

- The tire letters, the E prompt and the "FREE UGC / Earn it in ..." sign say **Car Repair Anomaly**.
- The small 3D shop is gone. `Wheel.Globe` is a ball with Aizu's mechanic picture, readable from the front and the back. It replaces `Glass`, `Shop`, `Room` and `Vortex` of the entry below.
- The broken ring now turns along the rim, so it never crosses the picture. `RING_TILT` and `VORTEX_SPIN` are gone from `CarPortalConfig`.
- Assets: model 120947777776881 version 2, picture 130438878940687, plain white glow mask 80035762729070. The globe is set to metal + rough so the street lantern doesn't put glare on the picture.
- Old wheel: `ServerStorage.TemplateBackups["2026-12-29_BeforePictureGlobe_CarRepairPortal"]`. Scripts: `art/portal` (`pic.py`, `rename.py`, `inner.py`, `glb2.py`).
- Tested in Studio: front walk-in reaches the teleport call, prompt text, phone size. The real jump is still untested.

## 2026-12-29 (Aizu + Claude): horror portal to Car Repair Shop in the ANMU lobby (saved ANMU lobby v521, not published)

This one is in the **ANMU** public lobby (place 86779099589017), not in a Car Repair place. Players walk into it, or hold E, and go to our lobby 111351856377896.

- `Workspace.CarRepairPortal`: a rusty chained tire that burst out of the road, with a glass globe that holds a small 3D repair shop and a dark figure. Looks right from every side. Walk in from the front or the back.
- `Wheel` = the Blender meshes, `Gate` = invisible collision, lamps, fog, prompt and trigger, `Prize` = the chained antlers. Signs: "Our New Game / Walk in to play" and "FREE UGC / Earn it in Car Repair Shop".
- Server: `ServerScriptService.CarRepairPortalService` (3 tries, no double jump, ignores players in a party room, logs one analytics event). Client: `StarterPlayerScripts.CarRepairPortalClient` (lamp flicker, broken ring, hands and antlers pull, only within 90 studs). Tunables: `ReplicatedStorage.CarPortalConfig`.
- Group assets: model 120947777776881; images 95204340354128 (shop), 124163243275637 (room), 111902691976157 (vortex). Blender scripts: [art/portal](art/portal).
- Shop, room and vortex glow because their own picture is also the `EmissiveMaskContent`. The masks from the GLB import arrived broken.
- Tested in Studio: front walk-in, back walk-in and holding E all reach the teleport call; 60 fps with and without the portal; phone size.
- **Not tested:** the real jump. Studio can't travel between two games. Car Repair Shop must be public and ANMU published first. Also not tested: a real phone.

## 2026-12-29 (Aizu + Claude): big DONATE board with the top 3 donors' avatars (saved Lobby v683, not published)

Aizu moved `DonateBoard` to the garage corner by the work lights and asked for the leaderboard size plus three lifelike donor avatars.

- `Workspace.DonateBoard.Board`: 14.1 x 18.9 on the wall, canvas 960 x 1287, bigger rows and buttons. One traffic cone moved aside.
- `DonateBoard.Stage`: three podiums (`Spot1` gold, `Spot2` silver, `Spot3` bronze) with name and amount on the front, one small spotlight without shadows. An empty place says "This could be you".
- `ServerScriptService.Donations.DonorStage` builds the avatars from the donors' own Roblox looks. `DonationService` calls it after each list refresh. It only rebuilds a place when the donor changes, and retries after 30 s if Roblox doesn't answer.
- `StarterPlayerScripts.DonorStageClient` plays the motion on each phone or PC: every donor has an own long idle (relaxed, cold hands, folded arms), a random gesture every 7 to 14 s (wave, salute, bow, cheer), looks at the local player within 22 studs and greets within 16 studs.
- Tunables: `ReplicatedStorage.DonorStage.Config`. Animations: `ReplicatedStorage.DonorStage.Animations` (7, uploaded to the group). Made with Studio's animation generator, then retimed, smoothed and corrected (arms, bow depth, loop seams).
- `CRS_Donor_Wave` and `CRS_Donor_WaveLong` in the group inventory are unused earlier tries. The one in use is `CRS_Donor_WaveSlow`.
- Tested in Studio with pretend donors: fast swaps, two donors, no donors, 60 fps, all seven buttons react to the mouse, phone view, console clean. Not tested: a real donation, a real phone, several players.
- Backups: `ServerStorage.TemplateBackups` and `ServerStorage.ScriptBackups`, both `2026-12-29_BeforeDonorStage`.

## 2026-12-29 (Aizu + Claude): tall leaderboards in the lobby (saved Lobby v676, not published)

Aizu placed a sample part (14.1 wide, 18.9 tall) and asked for all leaderboards in that size.

- `Workspace.Leaderboards`: all five boards are 14.1 x 18.9 in one row along the fence (Nights, Anomalies, Perfect, Cars, Playtime). `BoardGui` canvas is 960 x 1287 and the list is taller: 12 players at once instead of 5. No script changed.
- The boards start 2.2 studs up, so the snow doesn't cover the "You" row.
- `EndingBoard` and `DonateBoard` keep their size. They stand above each other beside the gacha. One candy cane moved to the left end of the row.
- Backup, with the sample part: `ServerStorage.TemplateBackups.2026-12-29_BeforeTallBoards`.
- **Tested in Studio Play:** 50 made-up players, mouse wheel, ALL TIME button, finger swipe on the Galaxy A06 simulator. No errors. **Not tested:** a real phone, the donate buttons in their new place.

## 2026-12-29 (Aizu + Claude): car doors open as one whole door (saved Gameplay v1263, not published)

Aizu: "there is bug the car door". When a door opened, part of it stayed on the car (on Riverside the whole inside of the door), bits of the seat and body swung out with it, and the door was hollow. The car models were cut in the wrong places when they were imported.

- **Fixed cars:** Kiri, Riverside, Murphy, Fairheaven, Urban, Estate, Negotiator (only hollow), in both the normal and the `Physics` template. 87 repaired meshes were uploaded to the Jothem Studio group.
- **Hinges:** the front doors of Murphy, Urban, Estate and Saloon turned around the wrong point. Moved.
- Roadster and Milano were fine. No script changed.
- **Tested in Studio Play:** all four doors of all 16 templates open 70 degrees with every part and close exactly; a real shopper drove an Estate in, got out, got in and left; Kiri in bay 1, open and closed. No errors. **Not tested:** two players, a real phone, a full night.
- Backup: `ServerStorage.TemplateBackups.2026-12-29_BeforeDoorFix`. Details for new cars: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md), "Doors".

## 2026-12-29 (Aizu + Claude): the cheap pop-up scare is gone (saved Gameplay v1260, not published)

Aizu: "suddenly monster/scary creature just pop up then fade out and its have a sound like toy gun which is so bad". That was the ending `Stand`, and "three blinks" and the laptop closing used the same sound (`HorrorSounds.Cut`). No script uses that sound any more.

- **Instead:** a figure walks out from behind a wall or a car, crosses in front of you while the lamps near it die, looks at you, and leaves behind another wall. Walk up to it and it runs away.
- **Three blinks:** it only moves while the lights are out, and you hear its steps in the dark. It ends with it running past you, or with a strike.
- **Closing the laptop** after the camera behind your chair: you hear it behind you. No figure pops up.
- **The big strike:** the screen goes dark for half a second first, the whole face fits on the screen for all 21 figures, and the HUD is hidden.
- How it works, numbers and test hooks: [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md). Backup: `ServerStorage.ScriptBackups.2026-12-29_BeforePasser`.
- **Tested in Studio (one player):** all of the above, no errors. **Not tested:** two players, a real phone.

## 2026-12-29 (Aizu + Claude): studio logo intro when a player joins (saved Lobby v673, not published)

- **What the player sees:** black screen, two lights draw the Jothem Studio logo, it locks in with a glow and a low boom, "JOTHEM STUDIO" slides together, a shine passes, then it fades into the lobby. About 5.5 seconds. Click, tap, A, Space
  or Enter skips it.
- **When:** only on a fresh join of the Lobby. A player who comes back from a night does not see it again.
- **Where:** `ReplicatedFirst.StudioIntro` (LocalScript) with `StudioIntroConfig` (all timings, texts, `ENABLED`, `SHOW_IN_STUDIO`), `StudioIntroTimeline` (the animation) and `StudioIntroGui` (real UI and sounds).
  `ServerScriptService.StudioIntroServer` sets the player attribute `StudioIntroFresh` from the join data.
- **While it plays** the player has the attribute `StudioIntroPlaying` (client only). The free UGC window waits for it: one condition added to `ugcDeps.CanGreet` in `LobbyClient` (backup `ScriptBackups.2026-12-29_BeforeStudioIntro`).
  A new window that opens by itself on join must wait for it too.
- **Loading:** it waits up to 8 s for its pictures (small "LOADING" text after 1.2 s), and stays on the logo until the game has loaded. Pictures are drawn behind the black cover first, because an invisible ImageLabel never reports `IsLoaded`.
- **Reduced motion** (Roblox setting): logo and name only fade in.
- **Images** (uploaded to aizuaray's account): strokes 99224123830105, logo 140731055233248, glow 76825460312611, light 118688754167386. Source and cutting script: `art/studio-intro/`. Sounds are ones the lobby already used (9113840530, 9125484367,
  9116418035).
- **Tested in Studio:** fresh join on PC and Galaxy A06, skip, forced slow loading, reduced motion (forced), returning player (attribute forced), UGC window opens after the intro, no errors.
- **Not tested:** a real return from a night (Studio cannot teleport), a real phone, a published server.
- **Also:** the two UGC try-on avatars (`Workspace.UgcTryOn`) are removed. The loose `Workspace["Exhaust Antlers"]` is still there for the upload; delete it before publishing.

## 2026-12-29 (Aizu + Claude): repairs can use the tires on the shop shelf and in the backroom (saved Gameplay v1246, not published)

A player reported: "We were told to change the tires, and we still have some in stock on the rack, but we can't use them. They even told us to order online instead." That was true. A repair only looked at the parts rack stock (`Workshop.Stock`), which you never see. The tires a player sees stand on the Tire Display, and every shop starts with one.

- **Now:** a repair takes a part from the parts rack first, then the backroom, then a shop shelf. "No part" only shows when there is none in any of the three. A tire a shopper is holding is never taken.
- `EconomyService.Usable(part)` is the number to ask for; `StockOf` is still the parts rack alone. `EconomyService.TakePart(part)` returns `true, "Backroom"` or `true, "Shelf"` when it was not from the rack. `ProductInventoryService` supplies the extra stock through `EconomyService.SetSpare`.
- All checks use it: tire change, mechanic, objective text, "Can't fix it" on the service order, battery, paint, radiator. Only products with a `RepairPart` (tire, battery) can come from a shelf; radiators and polish are not sold in the shop.
- **Texts:** "Used a tire from the shop shelf. Now check its pressure.", "NO TIRES LEFT", and the laptop's PARTS tab shows "IN SHOP STOCK: n" beside "ON RACK: n".
- Backup: `ServerStorage.ScriptBackups.2026-12-29_BeforeSharedParts`.
- **Tested in Studio (one player):** a real tire job with an empty rack and 2 tires on the shelf (one was used, the shelf showed one less), no tires at all (still refuses, "Can't fix it" shows), backroom before shelf, a tire held by a shopper, the hired mechanic, the laptop. No errors.
- **Not tested:** two players, a real phone.

## 2026-12-29 (Aizu + Claude): plates no longer run into "Your call" on the shift report (saved Gameplay v1244, not published)

Aizu sent a screenshot of the shift report: the end of each plate was covered by "Held" / "Released". The plate column was 136 px wide, a plate like `TM 5890 NM` needs up to 178.

- `StarterGui.ShiftReportPaper.Paper`, in both `Columns` and `RowTemplate`: Plate 616 (180 wide), Your call 804 (124), Pay 940 (102). Text sizes are the same. No script changed. Backup: `ServerStorage.ScriptBackups.2026-12-28_BeforeReportColumns`.
- **The row is full now.** A longer plate, car name or call text needs a smaller text size.
- **Tested in Studio** with made-up nights of 4 and 6 cars and the longest names, plates and amounts, on PC and the Galaxy A06 simulator. Not tested: a real phone.

## 2026-12-28 (Aizu + Claude): puddles that mirror the garage, boards you scroll with the mouse, tow truck driver (saved Gameplay v1243, Lobby v666, not published)

Aizu asked for three things: better rain puddles with a planar reflection, bigger leaderboards you use directly without a prompt, and a driver in the tow truck. Backups: `ServerStorage.ScriptBackups.2026-12-28_BeforePuddlesAndTowDriver` (gameplay) and `2026-12-28_BeforeInteractiveBoards` (lobby).

**Puddles (Gameplay)**
- Puddles are flat, irregular pools now. The nearest ones show a real mirrored view: garage front, inside lights, lamp, trees, moon and nearby cars. It moves correctly when you walk.
- **How:** Roblox has no planar reflection. New `ShopClient.PuddleMirror` puts a small 3D scene (`Shop.WeatherAssets.Mirror`) on the water and looks at it with a mirrored camera. `RainController` starts and stops it.
- **Cost:** PC mirrors 4 puddles at once, touch devices 1, and it drops mirrors by itself when frames get slow. On this PC 52 fps with 4 mirrors, 53 without.
- Five puddles always form near the garage doors (`PUDDLE_SPOTS`), the rest stay random. Tunables: `WeatherShared.PUDDLE_*` and `.MIRROR`.
- Shutters and lamps follow the real ones: a power cut makes the reflection dark too.
- **Not mirrored:** players and NPCs. **New building part near the garage?** It only shows in puddles after you add a simple copy to `Mirror.View.Scene` at the same world position.

**Leaderboards (Lobby)**
- The five boards and the Endings board grew from 8 x 5.4 to 8.8 x 6.8 studs. Six rows are visible, up to 50 to scroll, and your own rank stays in a blue row at the bottom.
- All board prompts are gone. Point at a board: mouse wheel or finger drag scrolls, THIS WEEK / ALL TIME are buttons. Works within 45 studs. Each player has their own tab and scroll place.
- New `LobbyClient.LeaderboardWall`. The 15 second auto swap is gone. The Ranks button still opens the big panel.
- The donate board was not changed.
- **Trap:** a part with a clickable SurfaceGui needs `CanQuery = true`, or the mouse goes straight through it. Roblox also does not finger-scroll lists on a SurfaceGui, so `LeaderboardWall` does that itself.

**Tow truck (Gameplay)**
- New `StaffTemplates.TowDriver` sits at the wheel for towing and for bringing a car (`TowService`, name in `TowConfig.DRIVER`). He leaves with the truck.

- **Tested in Studio:** rain start, full rain, lamps off, rain end; PC and Galaxy A06 simulator; both tow trips from start to end; boards with 43 test names: wheel, tabs, drag, end of list, out of reach, Ranks button. No errors.
- **Not tested:** a real phone, two players, real leaderboard data (Studio has no access), a full night.

## 2026-12-28 (Aizu + Claude): shoppers hold the basket in the hand and always park near the shop (saved Gameplay v1233, not published)

Aizu reported two bugs: the basket floats beside the customer's hand, and a customer who only wants to buy a part parks very far away. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeBasketAndParking` (gameplay).

- **Basket, cause:** it hung on the invisible `LeftHand` part. That part is fixed to the body, it does not follow the animated arm.
- **Basket, now:** new `ShopClient.NpcCarryController` poses the arm on the player's screen: hand round the handle, small swing while walking, basket at the hand. Only runs while someone carries something and is in view (`RANGE`, `BEHIND`). Values in `ReplicatedStorage.Shop.NpcCarryConfig`.
- **Tire and battery** floated in front of the chest in the same way. Now a tire hangs on the arm and a battery hangs on a black strap (`NpcCarryConfig.Strap`). First thing in the right hand, second in the left, never more than two.
- Things in the basket no longer stick out through its sides (`BASKET_INNER`, `BASKET_ITEM_SCALE` in `RetailCustomerConfig`).
- The basket is gone when the shopper gets into the car. Before, it stuck out through the door.
- **New product with `Carry = "Hands"`?** Add it to `NpcCarryConfig.KINDS`, or it is not shown in the hand.
- **Parking, cause:** the old far spot on the dark road (`Spot2`, z -36) was used whenever the last shopper's car had not left yet.
- **Parking, now:** `Spot2` is removed (it is in the backup folder as `FarSpot2`). The next shopper only comes when the spot in front of the office is free (`waitForSpot` in `RetailCustomerService`), so it can take up to about half a minute longer.
- **Studio only:** `RetailDebug:Invoke("Carry", { Shopper = id, Product = "EngineOil" })` gives a shopper something to hold.
- **Tested in Studio:** five looks (two women, three men) and the banana cat, standing and walking, basket, tire, battery and both hands full. Reaching for a shelf uses the other hand. Three shoppers in a row through the real spawn loop: all parked in front of the office, each came after the last car had left. No errors.
- **Not tested:** a real sale at the counter, a car customer taking parts from the shelves, two players, a real phone, a full night.

## 2026-12-28 (Aizu + Claude): players can't push NPCs any more (saved Gameplay v1229, not published)

Aizu reported that players can push NPCs and make them bug. Players and NPCs shared the collision group `Default`. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeNpcNoPush` (gameplay).

- **New collision groups:** `Player` and `Npc`. `Player` does not collide with `Npc` or `StaffNpc`. You walk through NPCs.
- **NPCs:** the group is set on the templates themselves (customers, shoppers, courier, anomalies). Mechanic and security keep `StaffNpc`.
- **New NPC template?** Set `CollisionGroup = "Npc"` on its parts, or players can push it again.
- **Players:** new `ShopSystem.PlayerCollisionService`, started first in `ShopServer`. Things in the hand join the group and go back to `Default` when dropped. Name in `CustomerConfig.PLAYER_COLLISION_GROUP`.
- **Tested in Studio:** walked into a customer, mechanic, security, courier and stand-in: pushed 0 studs (old setting: 1.5 to 10.5 studs). A real shopper walked on straight through the player. Walls, doors and parked cars still stop the player. Works after a respawn.
- **Not tested:** two players, a full night. NPCs still collide with each other, as before.
- Lobby: nothing changed, its NPCs are anchored.

## 2026-12-28 (Aizu + Claude): 35 second trailer (no change in the game)

Aizu asked for a 35 second trailer with a hook at the start. It is made from the real game (Gameplay v1218): real map, cars, characters, repairs, clipboard and voice lines. Horror shots were staged in Play with the game's own characters, nothing was saved in the place.

- **File:** on Aizu's PC, `ANMU/trailer_work/CarRepairShop_Trailer_35s.mp4` (1920x1080, 30 fps). Not in this repo because it is big. Scripts and notes to change it are in the same folder.
- **Music** is our own (made with code). Sound effects and voices are the ones in the game.
- **Before posting:** publish the newest Gameplay version, because the trailer shows the new polish, radiator and clipboard.
- **Roblox game page:** Roblox does not allow added voice-overs there, and only very little text. This cut is for YouTube, TikTok and Discord. The game page needs a cut without voice and big words.
- **Not checked by ear:** Claude only measured the sound (level, peaks, voice against music).

## 2026-12-28 (Aizu + Claude): never more than two hands on screen, radiator held properly (saved Gameplay v1218, not published)

Aizu sent three screenshots: three hands at the paint polish, two left hands at the hoses, a wrong grip on the radiator. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeThreeHands` (gameplay).

- **Extra hand:** the job card kept its own left thumb, and a pencil hand flew in for every tick, while the repair already showed two working hands. Now a repair can say `hands = true` in `ProcedureController.SetGame`: the thumb slides off the card and the tick is drawn without the pencil hand. Paint polish and radiator use it. The battery repair has no gloves, so its card keeps the thumb and the pencil.
- The thumb also goes away while you hold a two-handed tool (jack, broom). Not looked at in play yet.
- **Radiator grip:** the hands were turned upside down, fingers outside. Now the palm is outside, the thumb in front and the four fingers behind the side bar (`RadiatorController.poseRadiator`, `-pose.UpVector`).
- **Lift:** almost straight up now (`RadiatorShared.LIFT_*`: 2.45, 0.05, -6, 0.5). Before, it tipped forward and the car's front edge cut through it. Looked at in all ten cars.
- **White glove:** at the first repair of a night the glove could be white for a moment. Its picture is loaded early now (paint polish and radiator).
- **Tested in Studio:** radiator start to end on PC with the old lift (Saloon), then with the new lift: steps 3 to 6 on the Galaxy A06 (Saloon, 6/6), steps 1, 3 and 4 on PC from a fresh start (Riverside). Paint polish on the Galaxy A06: dip, one scratch rubbed away, tick. Battery card on PC. No errors.
- **Not tested:** a real phone, controller, two players, a full night.

## 2026-12-28 (Aizu + Claude): radiator repair is a 3D repair with real hands (saved Gameplay v1214, not published)

Aizu said yes to the plan below ("Yes Build it"): upload the models and build it. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeRadiatorHands` (gameplay).

- **How it plays, from above under the open hood:**
  1. Open the hot cap **slowly**. Too fast = hot steam, "Too fast! Hot steam", part of the turn is lost.
  2. Pull off both hoses, green coolant drips.
  3. Lift the old radiator out with two hands.
  4. Put the new one in, straight above the frame (uses 1 Radiator from the rack). No radiator on the rack = a notice, no close-up.
  5. Push both hoses on.
  6. Hold to pour coolant. At MAX the line turns green and the card says "That is MAX. Let go!". Too much = it spills and you pour a bit again.
- No jack and no wrench for this job any more. Pay, stock and the scan at the end are the same. No scare in it. The mechanic still does it without the close-up.
- **New:** `ReplicatedStorage.Shop.RadiatorShared`, `ShopSystem.RadiatorBayService`, `ShopClient.RadiatorController`, `ServerStorage.RepairTemplates.RadiatorBay`, `ReplicatedStorage.Shop.RadiatorProps`, `ShopClientConfig.RADIATOR`, an Attachment `RadiatorMount` in the Root of all ten car templates, six sounds in `ProcedureUI.Game` (clips the game already had).
- **Changed:** `ProcedureShared` (steps and card notes of Overheating), `ProcedureService`, `RepairShared`, `RepairController`.
- Models: [art/radiator](art/radiator). IDs and rules: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "The radiator repair". In-game picture: [ingame.jpg](art/radiator/ingame.jpg).
- Fixed while testing: step 5 could get stuck with both hoses on (a grab from step 2 was still remembered). The coolant tank stood too low, parts of the engine bay hid the level in most cars; it is 0.4 higher now.

**Tested in Play (solo, Studio, a test car standing in bay 2, real server session):** whole repairs with the mouse on Saloon (twice) and Milano; only the pouring on Riverside (stopped half way with Backspace and continued, the level stays) and Negotiator. Too fast cap, crooked radiator, too much coolant. Galaxy A06 simulator: whole repair on Milano, only the pouring on Roadster and Kiri, the X button on Urban with continue. Scan before and after on Saloon (124 degrees "failed radiator", after the repair 89 degrees, order "Verified"; the scan was sent with the scanner's own remote). Mechanic path on Roadster, direct finish on Estate, empty rack on Milano. Camera, HUD and prompts come back. No errors from this work in the console.
**Looked at only in Edit:** Fairheaven and Murphy.
**Controller:** only with a copy of the script and made-up stick values (whole repair on Negotiator).
**Not tested:** a real phone, a real controller, two players, high ping, a full night with an overheating customer.

## 2026-12-28 (Aizu + Claude): PLAN for a 3D radiator repair (nothing in the game yet, waiting for the owner)

The radiator repair is still six "hold E" steps. Plan with example pictures: `art/radiator/out/show.jpg`. **Nothing was changed in the place and nothing was uploaded.**

- **Six steps, all from above under the open hood:** open the hot cap slowly (steam), pull off both hoses, lift the old radiator out with two hands, put the new one in, push both hoses on, pour coolant to the MAX line.
- **Dropped in the plan:** jack and wrench for this job. Radiator from the rack, pay, stock and the scan at the end stay the same.
- **Models (Blender, `art/radiator/radiator.py`, about 17k triangles in total, only some shown at once):** RadiatorOld, RadiatorNew, HoseLeft, HoseRight, CoolantTank with TankLiquid / TankMarks / TankCap, CoolantJug with JugCap, RadiatorSeat (dark frame). No new gloves: `HandPress` on the cap, `HandPole` and its mirrored copy on hoses, radiator bars and jug handle.
- **Checked on copies of all ten cars (removed again):** four have a deep bay, the others have an engine or a flat plate at about y 1.0 to 1.9. The radiator stands behind the grille and comes up out of the dark frame, so it can fit all of them. The hoses are higher than most closed hoods, so the set must go away before the hood closes, like `StowWhenClosed` on the Roadster battery.
- **Shared kit:** `art/tools/kit.py` `atlas()` now keeps every piece inside the texture and has a `shape` option.
- **Open:** owner's OK to upload the models and build it; sounds for steam and pouring.

## 2026-12-28 (Aizu + Claude): paint polish is a 3D repair with real hands (saved Gameplay v1203, not published)

Aizu: paint polish was the only repair that was still flat UI; plan it in 3D, make the models in Blender, use them. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforePaintHands` (gameplay).

- **How it plays:** the left hand holds a tin, the right hand holds a round pad and follows the mouse or finger.
  - **Dip:** click the tin (or key E, tap, controller A). One dip is enough for about two scratches. A dry pad does nothing: the tin glows and the card says "Pad is dry! Dip it in the tin".
  - **Rub:** a white smear appears and the scratch fades.
  - **Wipe:** the hand changes to a blue cloth by itself. Wipe the smear away, the paint sparkles for a moment, the card ticks.
  - About 5 seconds per scratch, 3-5 scratches per car. Pay, stock and "Check the paint" are the same as before.
- **New:** `ReplicatedStorage.Shop.PaintProps` (`Pad`, `Cloth`, `Tin`), three sounds in `ProcedureUI.Game` (`RubSound`, `WipeSound`, `DipSound`, clips the game already had), `Haze` and `Shine` on `RepairTemplates.ScratchPatch`.
- **Changed:** `PaintPolishController` (new), `PaintShared` (`TOOLS`, `PASTE_FULL`, `Take`), `PaintService` (the server also counts the paste), `ShopClientConfig.PAINT_POLISH`, four notes in `ProcedureShared.CARD.Notes`.
- Models: [art/polish](art/polish) and two new gloves in [art/hands](art/hands). IDs: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md). Details: [SCRATCHED_CARS_HANDOFF.md](SCRATCHED_CARS_HANDOFF.md). In-game picture: [ingame.jpg](art/polish/ingame.jpg).
- Lesson: keep the hand near the work (`ZONE_PAD`). When it could go to the top corner, the arm filled the screen.

**Tested in Play (solo, Studio, a scratched test car standing in bay 2, real server session):** two whole cars with the mouse up to order "Verified", dry pad, dip with the mouse and with E, Backspace, four scratches side by side. Galaxy A06 simulator: dip by tap and rub; the X button shows but was not pressed. The lamp went from 0.45 to 0.38 after the last run. No errors in the console.
**Controller:** only with a copy of the script and made-up stick values (four scratches, two dips, finished).
**Not tested:** a real phone, a real controller, two players, a car with five scratches, a full night with a scratched customer.

## 2026-12-28 (Aizu + Claude): all five leaderboards on real boards in the lobby (saved Lobby v633, not published)

Aizu: put all five leaderboards on real boards on the wall, and make sure the data comes from ProfileStore. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeLeaderboardWall` (lobby).

- **New `Workspace.Leaderboards`** (replaces the single `Workspace.Leaderboard`): five boards, two rows on the back wall. Top: Nights, Anomalies, Perfect. Bottom: Cars, Playtime, and `Workspace.EndingBoard`, which moved to the sixth spot. Same size and look as before, plus icon, player picture and THIS WEEK / ALL TIME.
  - Each board has the tag `LeaderboardWall` and the attribute `Board` = the leaderboard id. The server finds them by tag, so a board can be moved or copied without code.
  - Top 5 per board. All boards switch between THIS WEEK and ALL TIME every 15 seconds. Numbers: `LeaderboardLook.WALL`.
  - Empty list, loading and "didn't load" each have a text. After a failed read the last good list stays.
- **Every board opens its own tab:** the prompts carry the tag `LeaderboardPrompt` and the attribute `Board`; `LeaderboardScreen.Open(id)`.
- **Data:** the score is saved in the player's ProfileStore profile (`profile.Data.Scores`). ProfileStore cannot sort all players, so the ranking uses Roblox's `OrderedDataStore`, filled from that profile.
  - New: when the lobby reads a list, it compares it with the ProfileStore profile of everyone in that server. A wrong or missing score is corrected on the list and in the store (`matchProfiles`).
- **Fix in `LobbyClient.PromptController`:** with several prompts in range the pill showed the last one that appeared. Now it follows the nearest one and doesn't switch while a finger is down.
- Lesson: Roblox's `OnePerButton` can pick the wrong one of two close prompts on a phone. It seems to go by the middle of the screen, which was off on the simulated phone with a notch. Prompts that stand close together use `AlwaysShow`, and their code checks `PromptController.IsCurrent(prompt)` before doing anything.

**Tested in Play (solo, Studio, made-up scores):** all five lists full, one empty, failed reads before and after a good list, both time tabs, the correction from the profile (right names and numbers sent, nothing else). E on PC and a tap on the Galaxy A06 open the right tab on all five; walking past in both directions. Gacha prompt and the supply counter still open. No game errors in the console.
**Not tested:** real saved scores (Studio has no API access, so there the boards say "The list didn't load"), a real phone, a controller, several players.

## 2026-12-28 (Aizu + Claude): lobby HUD has its own setup per device, small CREW list on phones (saved Lobby v628, not published)

Aizu: make the CREW list smaller on mobile, and make it dynamic so every mobile device has its own tidy setup. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeHudSetup` (lobby).

- **New `LobbyClient.HudSetup` + `HudSetupConfig`:** picks a device type from the screen's short side and the input: SmallPhone (< 360), Phone (< 500), Tablet (touch), Desktop. It switches live when the screen or input changes.
  - Each UI object carries its own sizes as attributes: `Phone_<Property>`, `SmallPhone_<Property>`, `Tablet_<Property>` (for example `Phone_Size`, `Phone_TextSize`). SmallPhone uses the Phone value when it has none; without any value the normal PC property stays.
  - Numbers a script needs: `Phone_Attr_<Name>`, read with `HudSetup.Value(item, "<Name>")`.
  - Bound now: `TopbarHud`, `PlayerListUI` (rows too). `PromptHud.Fit.Prompt` and `BottomBar.TouchClear` read values from it. This replaces `PhoneScale`, `PhoneBelow`, `PhoneBottom` and `TouchClearTall`.
- **CREW list:** small phone 182 px wide with 3 rows, phone 200 px with 4 rows, tablet 250 px with up to 6 rows (was 270 px everywhere). It always shows whole rows, the rest scrolls. No title inside the list on touch, the button above says "CREW 5" with the number of players. The tag (ADMIN, NIGHT OWL) is on the second line there, so long names fit.
- **Top row:** coins and CREW are smaller on phones (34-36 px high).
- Phone with a controller or keyboard: the list and the CREW button stay in the phone place.
- Going from PC size to phone size closes the list, and it opens again on the way back unless the player closed it.
- Lesson: at the very start the camera reports a 1 x 1 screen. `READY_ABOVE` ignores that, otherwise a PC counts as a tiny phone.

**Tested in Play (solo, Studio simulators, 7 extra fake rows):** pictures on Galaxy A06, iPhone 16, iPhone 16 Pro Max, Redmi Pad SE, iPad 9 and PC, sizes only on iPhone 7 and Galaxy S25 Ultra; an overlap check between list, prompt, coins, menu and jump button found nothing at the end. Tap on CREW, on a name (profile opens and closes) and on the prompt; Tab and E on PC; PC to phone and back. No game errors in the console.
**Not tested:** a real phone, a real full crew, a real controller.

## 2026-12-28 (Aizu + Claude): tidy lobby HUD on phones (saved Lobby v626, not published)

Aizu: "in mobile device UI looks so messy and not tidy" (screenshot of the lobby on a small phone). Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforePhoneTidy` (lobby).

- **CREW button:** moved from the middle of the right side into the top row beside the coins, same pill. It is now `StarterGui.TopbarHud.CrewToggle` (was `PlayerListUI.Toggle`), touch only. The row is a `UIListLayout`, so a long coin number pushes to the left.
- **CREW list on touch:** opens right under that row and stops above the jump button; more players scroll. Attributes on `PlayerListUI.Panel`: `TouchTop` 8, `TouchRight` 12, `TouchClear` 98. It closes by itself when the input changes to touch. PC keeps the old place and the Tab key.
- **Prompt on phones:** only the key and one short word ("TAP Gacha"), scale 0.8. The second line is only on PC and tablet. Turned away from the NPC, it now waits above the menu, not on top of it: attributes `Bottom` 136, `PhoneBottom` 90 on `PromptHud.Fit.Prompt`.
- **Dark smoke behind the menu:** `BarStrip` and `BarStripBack` now shrink with the menu (`LobbyClient`, `smoke`). Before, they covered the whole bottom of a phone.
- **Tablets:** `BottomBar` attribute `TouchClearTall` 176, so the menu no longer touches the bigger joystick and jump button there.

**Tested in Play (solo, Studio simulators):** Galaxy A06, iPhone 16, iPad 9 and PC pictures; CREW opens and closes by tap (also with 4 fake extra rows), tap on the prompt opens the gacha, Daily / Ranks / Settings / Awards hide the top row, Tab and E on PC, the CREW button hides while the car panel is open. No game errors in the console.
**Not tested:** a real phone, a real full crew, the prompt while turned away on a phone, a controller.

## 2026-12-28 (Aizu + Claude): lobby prompt at the NPC, coin display in the lobby look (saved Lobby v624, not published)

Asked by Aizu with two screenshots: put the prompt at the gacha NPC in the same UI design as the lobby, and the coin display too. Before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeNpcPrompt` (lobby).

- **Prompt:** it was in the bottom left corner in the old brushed look. Now it is a dark rounded panel with a key button, right beside the gacha NPC, and it follows him on the screen. `StarterGui.PromptHud.Fit.Prompt`, `LobbyClient.PromptController`.
  - It is one shared box, so the leaderboard prompt has the new look too and sits at the board.
  - Attribute `Side` on a ProximityPrompt = studs to the right of its attachment (2.6 for the gacha NPC, so his face stays free). Without it the box is centred on the attachment.
  - `LobbyClient`: the code that moved the old corner box around the menu (`placePrompt`) is gone.
- **Coins:** `StarterGui.TopbarHud.Coins` is the same pill as in the shops: 0D0D0D, 2C2C2C edge, yellow coin stack, Builder Sans.
- An `AlwaysOnTop` BillboardGui does not show in Studio captures, that is why the prompt is normal screen UI that follows the NPC.

**Tested in Play (solo, Studio):** E, mouse click and tap (Galaxy A06 simulator) open the gacha, the prompt hides while it is open and comes back, walking away, camera turned away, leaderboard prompt. No game errors in the console.
**Not tested:** a controller, a real phone, Reduce Motion, prompts with a hold time (the lobby has none now).

## 2026-12-28 (Aizu + Claude): shift report as real paper, shorter arms on the broom (saved Gameplay v1197, not published)

Asked by Aizu: "Yes, build it" (the report at the end of the night on the clipboard) and "fix the hand when hold a broom, its really long and look weird and scary". Scripts and the old flat report before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforePaperReport`.

- **Broom and oil kit:** the hands stay close to the body when you look down, so you only see a short piece of sleeve. The broom slants to the side with the brush on the floor. Position only, same gloves.
- **Shift report:** the flat screen is gone. The clipboard comes up in the left hand, the page is filled in with a pen, then the hand stamps CLEARED, LOST or FAILED on it. C = case files, E = next night, also by mouse, tap and controller. Up / Down or the mouse wheel scrolls long notes.
  - Anomalies have a red circle around the name, right calls a green tick, wrong calls a red cross.
  - 5 or more customers: tighter rows, total beside its label, notes run on in one line. More than 6: the rows scroll. "more below" shows when there are more notes.
  - The night ends while you watch the cameras: cameras and laptop close by themselves, then the paper comes up.
- No new uploads. New: `ShopClient.ReportPaper`, `ShopClient.ReportController`, `StarterGui.ShiftReportPaper`, `HandProps.ShiftReport`. Changed: `ShiftController`, `CaseFileController`, `HudCover`, `HandPropView`, `HeldToolView`, `ShopClientConfig`, `ShiftShared`, `ToolShared`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "The shift report".

**Tested in Play (solo, Studio):** a real night end (closed with `ShiftDebug`, once while watching the cameras), E and a tap both start the next night, C and tap open the case folder and it comes back, mouse hover, click and wheel, pause menu on top, reports with 0, 3 and 8 customers (test data), stamps CLEARED, LOST and FAILED with an ending, BACK TO LOBBY text, a dark spot, Galaxy A06 simulator. Broom looking ahead and down, bucket. No game errors in the console.
**Not tested:** a full night played by hand to the report, really going back to the lobby, the endless report, a controller, what happens with two players, a real phone.

## 2026-12-28 (Aizu + Claude): new gloves in the game, hands on the broom and the bucket (saved Gameplay v1191, not published)

Aizu gave the OK for the 4 new gloves. They are uploaded (group 225192202) and in the game. Scripts and old gloves before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeNewGloves`.

- **Clipboard, case folder, job card:** new left hand `HandBoard`, thumb flat on the edge.
- **Scanner close-up:** new left hand `HandDevice`. The pointing hand is 1.2 times bigger, so the two hands fit together.
- **Scanner while walking:** `HandGrip`, all four fingers closed around it.
- **Broom and oil kit:** in your own view you now see them with gloves (`ReplicatedStorage.Shop.CleaningViews`). The broom is held with two hands, stands on the floor and swings with every sweep. Other players still see the real tool.
- The flashlight body hides while the broom is held (both hands are busy), the light stays on.
- Scripts: `HeldToolView`, `CleaningController`, `FlashlightController`, `ShopClientConfig.HELD_VIEW`, `ToolShared`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "Broom and bucket in your own view".

**Tested in Play (solo, Studio):** taking, swapping and putting back broom and kit, looking from straight ahead to straight down, sweep swing with a test task, flashlight with broom and with kit, a real scan of a customer car (pointing at a tab, F2, put away), service order, case folder, job card with test rows, broom / kit / scanner on the Galaxy A06 simulator. No game errors in the console.
**Not tested:** cleaning a real dirt spot from start to end with the new view, what a second player sees, a real phone.

## 2026-12-28 (Aizu + Claude): night bugs fixed, headlights with beams, UI transitions (saved Gameplay v1187, not published)

Asked by Aizu: fix the 9 bugs from the full night, add transitions to the dialogue "and etc", car headlights at night with volumetric light, hands on the broom, better hands on the clipboard and the scanner.
Scripts before this work: `ServerStorage.ScriptBackups.2026-12-28_BeforeNightFixes`.

**Bugs fixed (numbers of the list below)**

1. Dirt on the bench: `ShopSetup.Markers.Maintenance.FrontCorner` moved to (-96, 100), next to the bench.
2. People sliding behind their position: `NpcLifeController.slip`, numbers `NpcLifeConfig.SLIP_*`. Walking offset is now about 0.06 to 0.28 studs (was up to 2.9).
3. Scratches: `PaintService` and `PaintShared` check the whole mark, not only its centre.
4. Names fit the person and do not repeat: `CustomerConfig`, `CustomerLooks`, `CustomerService.lookFor`, `RetailCustomerService.nameFor`, `PhoneService`.
5. The needle on the tire gauge in the hand is its own mesh and glides to the real PSI: `ToolHands.Gauge.GaugeDial` and `GaugeNeedle`, `ToolShared`, `HeldToolView.Point`.
6. The flashlight dims during close-ups: `FlashlightShared.CLOSE`.
7. Report: TOTAL EARNED now includes the cleaning money, names start with a capital letter.
8. Texts: "two headlight bulbs", "4 Oil Filters", "The rubbish from the last job is bagged up".
9. The objective shows SHOP while a shopper waits, and no WAIT right after a job is accepted.

**New**

- Headlights: every car, the tow truck, the box truck and the night visitor's car have lamps, a light on the road and two visible beams. On while driving, off when parked. Details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md), "Headlights".
- Transitions: dialogue box, answer buttons, notices, prompt, gauge box and report fade and slide in and out. Details: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md), "Transitions".

**Not in the game in v1187:** 4 new gloves (clipboard, scanner close-up, scanner in hand, broom and bucket). They came in v1191, see above.

**Tested in Play (solo, Studio):** shopper car, customer car and delivery truck lights on and off, 5 shoppers in a row with fitting names, objective texts, gauge at 14 PSI, flashlight in a close-up, report total with test data ($320 + $30 = $350). No game errors in the console.
**Not tested:** scratches in a live paint job (only on 10 cars in Edit), lights of the tow truck and the night visitor in Play, phone size, two players.

## 2026-12-28 (Aizu + Claude): one full night played, bug list (Gameplay v1181, nothing changed)

Asked by Aizu: play one full night and look for bugs. Easy, night 1, solo in Studio, from opening to the report, then the first seconds of night 2. No script errors from the game. **Nothing is fixed yet.**

**Bugs**

1. **Dirt and water on the waiting bench.** Paper balls lie on the sitting customer and a puddle floats next to the bench. The marker `ShopSetup.Markers.Maintenance.FrontCorner` (-104, 108) is under the bench, so the floor ray hits the seat. The other 4 markers are fine.
2. **Walking people slide behind their own position** for about 0.8 seconds, up to 2.9 studs (5 times this night: courier and 3 customers). A small network catch-up step (0.8 to 1.4 studs) passes the jump check in `NpcLifeController`. The v1181 fix only covers long freezes.
3. **Scratches hang over the wheel arch and the tire.** `PaintService` only checks that the centre of the mark is on the body, but a mark is up to 1.95 studs wide.
4. **Names do not match the person.** A woman was called Yusuf. Names and looks are picked separately, for shoppers and for car customers, so about half are wrong.
5. **The tire gauge in the hand always points at about 33 PSI**, also when the tire has 13.5. The needle is part of the mesh.
6. **The flashlight makes close-ups too bright** (pump gauge, paint polish): part of the picture is white.
7. **Report:** TOTAL EARNED ($478) leaves out the $60 for cleaning, and a shopper's name is printed with a small letter ("yusuf's receipt").
8. **Texts:** "two headlight bulb", "Put 4 Oil Filter on the shelf", and "The old parts from the last job are bagged up" after a job without old parts (battery charge).
9. **Objective:** shows PICK UP THE RUBBISH or WAIT while a shopper stands at the counter, and WAIT for about 3 seconds after a job is accepted.

**To decide (not bugs)**

- The anomaly customer can be the last of the 3 cars (1 in 3). This night it was, and it drove in with about 2 minutes left. A slower player closes night 1 without ever seeing it.
- The clock on screen jumps forward (23:52 to 00:05) when a new car is due.
- After the last quarantine the player waits about 2 minutes (lockdown, then the recovery truck) before the report.

**Worked:** battery, soft tire and paint jobs, scanner, plate check (paper KA 4497 HG, car KA 4487 HG), call to Dispatch, delivery with the courier during the night, power cut and generator, phone, 2 shoppers, guest arrival, quarantine, lockdown, recovery truck, report, case folder, NEXT NIGHT.
**Not tested:** a real phone, two players, controller, sounds by ear, Normal and Hard, the rest of night 2.

## 2026-12-28 (Aizu + Claude): the courier moves like a real person (saved Gameplay v1181, not published)

Asked by Aizu: the boxes floated ahead of his hands, and his head went into the box when he crouched. Details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md), "The courier".

- **Floating boxes:** fixed. When the game froze for a moment, the body of a walking NPC stayed about 2 studs behind for a second. This was in `NpcLifeController`, so it is fixed for customers and staff too.
- **Head in the box:** fixed. He now squats with bent knees and an upright back, and his head stays above or behind the box at every pile height.
- **Truck door:** he bends down, grips the bottom edge and pushes it up. Closing works the same way.
- **Picking up:** he steps to the truck, reaches in, pulls the boxes to his chest, steps back, then turns. Before, the boxes flew into his hands.
- **Carrying:** hands stay on the sides of the box, he leans back a little and looks past two stacked boxes. He walks slightly slower (6.6 instead of 7).
- **Time:** the first 2 boxes are ready about 52 seconds after the order (was 44), every next pair about 33 seconds later (was 30).
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeCourierPolish`.

**Tested** (solo, Studio Play): deliveries of 2, 3 and 6 boxes, piles up to 4 boxes high, 1 and 2 boxes at a time, inside and outside with the shutters closed; 6 forced freezes with the final version while he carried boxes (body and boxes stayed together); a test NPC sitting down, standing up and walking through freezes. No script errors.
**Not tested:** a real phone, two real players, a delivery during a full night, a pile higher than 4 boxes in Play (he cannot reach that high, so his hands stop below the box).

## 2026-12-28 (Aizu + Claude): a courier carries the boxes from the truck to the office (saved Gameplay v1174, not published)

Asked by Aizu: the boxes by the fence were too far away. The truck should open and a courier should bring them near the office. Details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md), "The courier".

- **Delivery:** the truck stops, a man in a green polo gets out, rolls up the back door, lifts up to 2 boxes, walks them in and crouches to put them down. He repeats that until the truck is empty, closes the door and gets back in.
- **Box places:** against the garage wall, left of the office door (3 piles). No longer by the fence.
- **Shutters closed when he arrives:** he leaves the boxes outside, between the two bay doors. If the shutters close while he is inside, he waits until they are fully open (at most 90 seconds).
- **Ordering during a delivery:** the new boxes are added to the same truck.
- **Opening a lower box:** the boxes on top drop down. Boxes also stand on the floor now, before they were half sunk into it.
- **Time:** the first 2 boxes are ready about 44 seconds after the order, every next pair about 30 seconds later. That is longer than before, because he walks.
- **Night event:** the marker `Radio10` moved 2.5 studs, it was where the third pile stands.
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeCourier`.

**Tested** (solo, Studio Play): a real order from the shop screen with 3 boxes; deliveries of 2 to 4 boxes; ordering during a delivery; shutters closed on arrival, closed behind him and closed in front of him; a car driving into bay 1 while he walks (closest 5.3 studs); opening a box with the real prompt. No script errors.
**Not tested:** a car backing out of a bay while he walks, both bays full, the end of a night during a delivery, two real players, a real phone. Nobody has listened to the 4 new sounds yet.

## 2026-12-28 (Aizu + Claude): engine sound for the delivery truck (saved Gameplay v1168, not published)

Asked by Aizu: the delivery truck was the only vehicle without an engine sound.

- **Sound:** same engine sound as the tow truck and the cars. Louder while driving, quiet hum while it unloads the boxes.
- **Leaving:** the truck now fades out in 1.2 seconds at the end of the road, like the parts customers' cars. Before, it was removed at once, which would cut the sound off.
- **Where:** `VehicleTemplates.BoxTruck.Root.EngineSound`, `DeliveryConfig.TRUCK.FadeSeconds`, end of `runTrip` in `DeliveryService`.
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeTruckEngine`.

**Tested** (solo, Studio Play): one full delivery with 3 boxes. The sound plays from arrival to leaving and nothing stays behind. No script errors.
**Not tested:** two real players, a real phone.

## 2026-12-28 (Aizu + Claude): the way behind the garage is free again, engine sound for parts customers (saved Gameplay v1167, not published)

Asked by Aizu: the parked parts customer blocked the way behind the garage, and those cars had no engine sound. Details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md), "Wheels, the yard and the supplier truck".

- **Parking:** the car stands about 9 studs further back, toward bay 1, and 2 studs closer to the road. Long and short cars all stop with the nose on the same line, so there are always about 9 studs between the car and the fence.
- **Delivery boxes** moved out of the way too. They stand in a row against the fence, by the trash (4 places, then stacked).
- **Supplier truck** stops about 4 studs further down the road. The tow truck that brings a car stands at 16 degrees (was 12).
- **Engine sound:** parts customers' cars hum while driving, switch off when parked and start again before they leave. Same sounds as the repair customers' cars.
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeYardWalkway` and `2026-12-28_BeforeShopperEngine`.

**Tested** (solo, Studio Play): the way in and out was calculated for all 10 car models, at least 1.3 studs from the wall and from a car at the repair stop. Four models (Fairheaven, Estate, Riverside, Milano) really drove it with a car at the repair stop and in both bays, without touching anything. Tow in and the supplier truck with 5 boxes next to a parked car. A walking route from the garage front to the back with a car parked and the boxes there. One full visit of a real parts customer with sound (wheels 99 %). No script errors.
**Not tested:** a full night with everything at once, two real players, a real phone.

## 2026-12-28 (Aizu + Claude): all wheels turn, parts customers park next to the garage (saved Gameplay v1165, not published)

Asked by Aizu: some cars drive with wheels that stand still, and customers who only buy parts stop too far away. Details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md), "Wheels, the yard and the supplier truck".

**Wheels.** Every car was measured: how far it drove against how far its wheels turned.

| Vehicle | Before | Now |
| --- | --- | --- |
| Repair customers (10 cars) | fine | fine |
| Parts customers (10 cars) | did not turn | 100 % |
| Supplier truck | had no separate wheels, floated 0.6 studs | new wheels, 100 %, stands on the road |
| Car behind the tow truck | dragged | rear wheels 100 %, the lifted front wheels stand still |
| Tow truck, arrival van, Night Owl car | fine | fine |

**Parking.** Parts customers now park right in front of the office wall, next to bay 1. They drive in from the road, walk in through the garage, and later back out onto the road with reverse lights. Before, they stopped about 60 studs down the road.

**Changed because of that:**
- Delivery boxes now stand by the fence at the corner of the office (4 places, then stacked). Before: in front of the office wall, where the car parks now.
- The supplier truck stops a little closer to the road.
- Parts customers and the supplier truck wait when another car is in their way (up to 30 seconds in one drive).
- The tow truck that brings a car stands at a slight angle, so it does not touch a parked car.

- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeWheelsAndYard` (scripts, markers, old truck).

**Tested** (solo, Studio Play): all 10 car models into the yard and out again, with a car at the repair stop and in both bays. One full visit of a real parts customer (drives in, walks in, walks out, leaves). The supplier truck with 5 boxes next to a parked car. Tow away: one flat-tire car and two normal cars. Tow in, next to a parked car. Repair cars into bay 1 and bay 2 and out. A parts customer who waits for a tow truck. No script errors.
**Not tested:** a full night with everything happening at once, two real players, a real phone.

## 2026-12-28 (Aizu + Claude): the light comes out of the flashlight (saved Gameplay v1160, not published)

Asked by Aizu: the flashlight pointed down and to the right, but the light went to the middle of the screen. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "The flashlight hand".

- **New angle:** the flashlight points to the middle of the screen. The light now leaves straight out of the barrel, it is not turned separately any more. Same glove, same grip.
- **Visible beam:** a soft cone of light starts at the lens. On your own screen it stops just before the wall or car in front of you, so you never see a hard line where it cuts into something.
- **Other players:** their flashlight has a beam and a glowing lens too.
- **With the jack, toolbox, bag or a paper in the hands:** the beam goes away together with the flashlight. The light stays on.
- **Nothing uploaded.** The beam uses the picture that the work lamp in the garage already uses (`901813002`).
- **Where:** `Shaft`, `ShaftStart`, `ShaftEnd` and `LensGlow` in `Shop.HandFlashlight.Handle`, attribute `ViewOffset`, `Shop.FlashlightShared` (`SHAFT`, `GLOW`), `SC.FlashlightController`.
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeTorchBeam` (two scripts and the old flashlight).

**Tested** (solo, Studio Play). PC: a wall at 5, 11 and about 50 studs, with wrench, gauge, jack, toolbox and job card (stand-in car), light on and off, another player's view on a copy of the character. Galaxy A06 simulator: with the wrench, light on by tap. No script errors.
**Not tested:** a real phone (also not the frame rate), a controller, two real players, a full night.

## 2026-12-28 (Aizu + Claude): a hand for the flashlight (saved Gameplay v1159, not published)

Asked by Aizu, built from a photo: left hand, held from above, thumb over the back end, light out on the little finger side. This closes the "Open" point of the entry below. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "The flashlight hand".

- **Your own screen:** the flashlight is held by a gloved left hand and points inward. The light itself still shines exactly where you look.
- **Two left hands never show at once:** the flashlight and its hand go away while you carry the jack, or while something else is in your hands (toolbox, bag, clipboard, case folder, scanner screen, job card). The light stays on.
- **Other players:** they now see the flashlight in the **left** hand, pointing forward. Before, it was in the right hand together with the tool and pointed about 60 degrees to the side.
- **Model:** 1 new glove of our own (`HandTorch`, 3,020 triangles), uploaded to the group with the owner's OK. Source: [art/hands](art/hands).
- **Where:** new folder `Shop.ToolHands.Flashlight`, attributes `ViewOffset` (changed) and `Hold` (new) on `Shop.HandFlashlight`, `Shop.FlashlightShared`, `ShopSystem.FlashlightService`, `SC.FlashlightController`, `SC.HeldToolView` (`Covered`), `SC.JobCardView` (`Shown`).
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-28_BeforeTorchHand` (five scripts, the old `ViewOffset` as an attribute).

**Tested** (solo, Studio Play). PC: alone, with wrench, gauge, scanner and jack, toolbox and bag opened with the real key, job card (with a stand-in car), light on and off, the light on a wall 14 studs away, the left hand on a copy of the character, respawn. Galaxy A06 simulator: with the wrench, light button off and on by tap, toolbox by tap. No script errors.
**Not tested:** clipboard, case folder and scanner screen with the flashlight on (they use the same switch as the toolbox), a full night, a real phone, a controller, two real players.

## 2026-12-27 (Aizu + Claude): new hands for the tools, the bag and the scanner (saved Gameplay v1157, not published)

Asked by Aizu: the left hand beside the bag looked wrong, and the carried tools had no hand at all. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "Hands on the carried tools".

- **Carried tools:** wrench, gauge, scanner and jack are now really held. The jack is heavy, so it takes two hands: right on the handle, left on the red arm. It is 20% bigger on your own screen only.
- **Bag:** the left hand reaches in and holds the lid open. **Toolbox:** the left hand holds the box by its rim. **Scanner screen:** the thumb is on the edge, the fingers behind it.
- **Flashlight with the jack:** both hands are full, so the flashlight body is hidden and the light stays on. It comes back with any other tool.
- **Models:** 5 new gloves of our own (`HandLid`, `HandTray`, `HandFist`, `HandHold`, `HandCradle`), uploaded to the group with the owner's OK. Source: [art/hands](art/hands).
- **Where:** new folder `ReplicatedStorage.Shop.ToolHands`, `SC.HeldToolView`, `SC.BagView`, `SC.FlashlightController`, `Shop.ToolShared`, `ShopClientConfig` (`BAG.HOLD*`, `HELD_VIEW.WARM_WAIT`), `HandLeft` in `HandProps.Toolbox`, `ItemBag` and `CarScanner`, `View` of `ToolModels.Jack`.
- **Old versions:** `ServerStorage.ScriptBackups.2026-12-27_BeforeNewHands` (scripts, the three old hands, the old jack `View` as an attribute).

**Tested** (solo, Studio Play), PC and Galaxy A06 simulator: all four carried tools, toolbox and bag opened with the real key and tap, picking the jack from the toolbox by tap. PC only: jack with the flashlight, the scanner screen (opened by script). No script errors.
**Not tested:** using a real item from the bag with the new hand (the test items were not in the save data), a full night, a real phone, a controller, two players.
**Open:** the flashlight itself still has no hand.

## 2026-12-27 (Aizu + Claude): answer buttons and the open bag or toolbox (saved Gameplay v1154, not published)

Asked by Aizu. The answer buttons of a customer came up behind the open bag, where a click reached the bag and not the button.

- **A customer asks while the bag or toolbox is open:** it goes down by itself, then the buttons show (about half a second). The service order already closes the bag the same way.
- **You open the bag or toolbox while the buttons are up:** the buttons hide and come back when you put it away. While they are hidden, keys 1 to 4 don't answer. If the 60 seconds run out meanwhile, they don't come back and you talk to the customer again.
- **Where:** `SC.DialogueController` (`offer`, `handsBusy`, `OnAsked`), `SC.BagController`, `SC.ToolWheelController`. Old versions: `ServerStorage.ScriptBackups.2026-12-27_BeforeAnswerButtons`.

**Tested** (solo, Studio Play), PC and Galaxy A06 simulator: both cases with bag and toolbox, answering by key and by tap afterwards. PC only: the time running out with the bag open. The question was sent by script. One real shopper at the counter
on PC: bag opened over the real answers, buttons back, answer given. No script errors.
**Not tested:** a real car customer asking while the bag is open, a real phone, a controller, two players.

## 2026-12-27 (Aizu + Claude): radio text no longer covers the bag and the toolbox (saved Gameplay v1153, not published)

Asked by Aizu. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "Where the talk box goes".

- **PC:** while the bag or the toolbox is open, the talk box moves to the free space above the open lid. When you put it away, the box goes back to the bottom.
- **Phone:** there is no space above the lid, so a smaller box (text 12 to 13 px) sits on the front of the bag or toolbox, above the names. A long line in the bag covers the lowest bit of the items, never the names.
- **Also fixed:** a long line sometimes lost its last words, because the automatic text height did not always update. The height is now measured, at every position of the box.
- **Also fixed:** on PC the talk box covered part of the TOOLS button. It now sits just above the buttons.
- **Where:** `SC.DialogueController`, `SC.HandPropView` (`Talk`), `SC.BagView`, `SC.ToolboxView`, `ShopClientConfig` (`HAND_PROPS.TALK`, `DIALOGUE_HELD`, `DIALOGUE_TOOLS_GAP`), a `Talk` frame in `StarterGui.BagUI` and `ToolWheelUI`,
  three marks in `HandProps.ItemBag` and `HandProps.Toolbox`.
- **Old version of the scripts:** `ServerStorage.ScriptBackups.2026-12-27_BeforeTalkRoom`.

**Tested** (solo, Studio Play, radio lines sent by script): PC and Galaxy A06 simulator, bag and toolbox, 1 to 3 lines of text, switching bag / toolbox / closed while the text is on screen. The box beside the service order and above the scanner was
checked by switching those panels on by script, not in a real job. No script errors.
**Not tested:** a real phone, two players, a customer's answer buttons while the bag is open (fixed in v1154, see the entry above).

## 2026-12-27 (Aizu + Claude): the item bag, key T (saved Gameplay v1151, not published)

Part 4 of the plan below, so all four parts are in the game. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "The item bag".

- **HUD:** the row of item boxes is gone. There is one BAG button with the number of items. Without items the button is hidden.
- **T (or tap BAG):** a canvas bag opens in your hands with the items as real things inside. Point at one: the card in the lid says what it does and how many are left. Click uses it, and the hand takes it out of the bag.
- **Phone:** the first tap shows the card, the second tap uses the item. Items cost coins, so one wrong tap must not use one up. A tap on the card does nothing, a tap beside the bag or on X closes it.
- **Controller:** L1 opens, D-pad chooses, A uses, B closes.
- **Keys 5 to 9** still use an item at once, with the bag open or closed.
- **Same as before:** what the items do, prices, how many you can take (3, with class and pass up to 5). The server code was not touched.
- **Uploaded** (Aizu said yes): our own models, "Item Bag" 117862790847357.
- **Where:** new `HandProps.ItemBag`, `StarterGui.BagUI` / `BagLid` / `BagTray`, `MainHUD.BottomRight.Tools.Bag`, `SC.BagController`, `SC.BagView`, `ShopClientConfig.BAG`, `ShiftShared.COPY.Bag`. Changed: `ItemController` (only data and keys now),
  `ToolWheelController`, `ScannerController`, `ShopClient`, `TerminalOverrides`, the controls list. Removed: `MainHUD.BottomRight.Items`.
- **Old version:** `ServerStorage.ScriptBackups.2026-12-27_BeforeItemBag`.

**Tested** (solo, Studio Play, items given by script). PC: mouse, arrow keys, 5 to 9 with the bag open, 1 to 5 items, no items, energy drink, pocket watch, CCTV film, jump pack without a car (message, not used up), T / Q / J / P one after the other.
Galaxy A06 simulator: two taps, X, tap beside the bag, tap on the card, the chip on a real customer car (the scanner opens by itself), then the jump pack on its dead battery. Controller buttons were only sent by script. No script errors.
**Not tested:** two players, a real controller, a real phone, salt on a real lurker, tire patch and flare and lucky charm in use.
**Fixed later the same day:** the radio text box covered the name tags, see the entry above.

## 2026-12-27 (Aizu + Claude): new box style, scanner and job card in the hand (saved Gameplay v1147, not published)

Asked by Aizu, from four screenshots. Plan of four parts, three are in the game. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md) and [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md), "The boxes".

- **1. Boxes:** every panel and button in Gameplay is now a dark grey plate with small round corners, a thin light edge, a dark lip under it and a little grain. Same font and colours as before.
- **2. Scanner:** the diagnostic screen is a real yellow scanner in your hands. The finger presses the caps, F1 / F2 / Backspace still work.
- **3. Job card:** the flat step box and the CONNECT / DISCONNECT box are gone. A small card in the hand shows short steps, the pencil ticks them. Battery, radiator and paint use it.
  A mistake is written on the card in red. Battery: a glowing yellow clamp shows where the real one goes.
- **4. Item bag (key T):** done later the same day, see the entry above.
- **Phone:** the movement stick is hidden during every hands-on repair that uses `BatteryGameKit.HideScreens`, it was drawn on top of the card.
- **Where:** new `HandProps.CarScanner`, `HandProps.JobCard`, `StarterGui.ScannerScreen`, `StarterGui.JobCard`, `SC.ScannerView`, `SC.JobCardView`, `TerminalSkin.BoxSpec` / `BoxSkin`. Changed: `ScannerController`,
  `ProcedureController`, `BatteryChargeController`, `PaintPolishController`, `BatteryGameKit`, `HandPropView`, `DialogueController`, `ShopClientConfig`, `ProcedureShared`, `ShiftShared` (scanner texts).
- **Old versions:** `ServerStorage.ScriptBackups` `2026-12-27_BeforeBoxStyle`, `_BeforeScanner3D`, `_BeforeJobCard`.

**Tested** (solo, Studio Play, endless mode, real customer cars): a full battery job on PC with both mistakes, the scan before and after it, F1, F2, Backspace. All 6 radiator steps, on the Galaxy A06 simulator. Battery by touch on the
simulator up to the first clamp. Paint: one scratch on PC, the whole job (4 scratches) by touch on the simulator. No script errors.
**Not tested:** two players, a real controller, a real phone, the evidence page of the scanner with an anomaly, the talk box above the scanner on PC after its last move.
**Open:** the tire change still has its own flat step box. On the Galaxy A06 a long prompt text can run under the SERVICE ORDER button.

## 2026-12-27 (Aizu + Claude): plate check and calling Dispatch (saved Gameplay v1137, not published)

Approved by Aizu. All details: [PLATE_CHECK_HANDOFF.md](PLATE_CHECK_HANDOFF.md). Old scripts: `ServerStorage.ScriptBackups.2026-12-27_BeforePlateCheck`.

- **Check plate:** a prompt at the front and the back of the car. The pencil writes the plate on the service order, next to the one that should be there.
- **Call Dispatch:** the office phone, once per car, free. Clean, same family name (harmless), never registered, stolen, owner dead, missing. The answer is written on the order.
- **New clue A22 `BadRecord`:** the car is stolen or its owner is dead. After the call the customer freezes and only the head follows you.
- **$30 extra** for plate + scanner + call + the right decision. Shown on the night report.
- **Changed:** the scanner doesn't show the plate any more. The radio line "never registered. Disregard." is gone. A radio line about a missing car now fits what the phone says. The random event with only a wrong
  rear plate is gone, both ends always match.
- **Where:** new `RS.PlateShared`, `SS.PlateCheckService`, `SC.PlateController`, `ServerStorage.PlateCheck`. Changed: `PhoneService`, `DispatchService`, `ShiftService`, `AnomalyDefinitions`, `AnomalyCatalog`,
  `WorkOrderController`, `OrderPencil`, `ObjectiveHighlight`, `ScannerController`, `WorkOrderPaper`, texts in `ShiftShared` and `BlackboardShared`.

**Tested** (solo, Studio Play, PC and Galaxy A06 simulator): all answers, the stare, bonus on a right quarantine and a right release, no bonus on a wrong one, report, case file, board, Night Notice, tutorial car. No script
errors. Some steps were set by script to save time, see the handoff.
**Not tested:** two players, a real controller, a real phone, a real radio line about the car in the shop.
**Open:** two Dispatch answers have no voice yet (see VOICE_LINES_HANDOFF.md).

## 2026-12-27 (Aizu + Claude): clean proximity prompt, key in a ring (saved Gameplay v1130, not published)

Asked by Aizu, from a screenshot of a `[F] Search` prompt. Only the proximity prompt changed. The rest of the HUD looks the same as before.
Rules: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md), "The prompt is different".

- **Prompt:** the key in a round ring with the action next to it, no box. The small second line is gone. While a key is held, the ring fills up in yellow.
- **Phone:** a tapping finger in the ring.
- **Prompt texts:** "Open", "Close", "Take" and "Restock" get the name of the thing behind them, for example "Open service window". A Robux price stays visible.
- **Fixed:** on small phones the prompt lay over the yellow objective line. It now stays below it.
- **Fixed:** the SERVICE ORDER button stayed on screen while the toolbox was open.
- **Changed:** `StarterGui.MainHUD.PromptAnchor.Prompt`, `SC.PromptController`, `ShopClientConfig.PROMPT`, `WorkOrderController` (the button fix), `TerminalSkin` (skips the prompt and
  the paper screens).
- **v1127 had the whole HUD in this style.** Aizu chose the prompt only, so that was put back. A copy is in `ServerStorage.ScriptBackups.2026-12-27_CleanHudEverywhere`.
- **Old version:** `ServerStorage.ScriptBackups.2026-12-27_BeforeCleanHud`.

**Tested** (solo, Studio Play, PC and Galaxy A06 simulator): start of the tutorial and skip, laptop, service window, customer, wheel check, holding a key and a finger, item buttons, light,
service order, toolbox. No script errors. The rest of the HUD was compared with the backup: no differences.
**Not tested:** two players, a real controller (the button picture in the ring), a real phone.

## 2026-12-27 (Aizu + Claude): the pump is read from the real gauge, no dial on the screen (saved Gameplay v1122, not published)

Asked by Aizu. The AIR dial is gone. While pumping, the camera moves in on the round gauge on the wheel, and its needle and green zone tell when to let go. When the tire pops or leaks, the camera moves back so you see the hole.

- **Where:** `SC.TirePumpController`, `ShopClientConfig.TIRE_PUMP` (`GAUGE_CAMERA`, `GAUGE_CAMERA_SMALL`), `StarterGui.ProcedureUI.Game.Air` deleted, `RepairShared.COPY.Pump.Readout` deleted. The hose is a bit thinner where it meets the gauge.
- **Old version:** `ServerStorage.ScriptBackups.2026-12-27_BeforeGaugeCloseUp` (3 scripts and the dial).

**Tested** (solo, Studio Play, PC and Galaxy A06 simulator, five car models): pumping, good, too much, let out, pop, leak. No script errors.
**Not tested:** two players, a real phone, all other car models.

## 2026-12-27 (Aizu + Claude): tire pump game (saved Gameplay v1120, not published)

Second idea from the testers, approved by Aizu. A flat tire is now one of two kinds, about half and half. All details: [TIRE_PUMP_HANDOFF.md](TIRE_PUMP_HANDOFF.md). Old scripts: `ServerStorage.ScriptBackups.2026-12-27_BeforePumpGame` (17 scripts).

- **Soft tire** (12-20 PSI, half sunk, no hole): pump air. Uses no tire, pays $90.
- **Damaged tire** (3-9 PSI, a nail or a cut in the side): change the wheel as before. Uses a tire, pays $120.
- **How it plays:** "Fix tire" on the low wheel opens a close-up. The player looks at the rubber and picks PUMP AIR or CHANGE TIRE. Hold to pump, let go in the green (30-36). Too much: let air out. Over 45 PSI it pops and has to be changed.
- **Same as before:** the tutorial car is always damaged, "don't stare" and the slipping jack only come with the wheel change, no voice line changed. The hired mechanic pumps soft tires and doesn't waste a tire.
- **New:** `RS.TirePumpShared`, `SS.TirePumpService`, `SS.TirePumpConfig`, `SC.TirePumpController`, three models in `ServerStorage.RepairTemplates` (`AirPump`, `TireNail`, `TireCut`), `ProcedureUI.Game.Air`, `AirControls`, `AirStop`.
- **Changed:** `WorkshopService`, `VehicleService`, `ShiftService`, `StaffService`, `CustomerService`, `TireFeetService`, `ProcedureShared`, `RepairShared`, `ShiftShared`, `TycoonConfig`, `ObjectiveState`, `WheelController`, `RepairController`, `ShiftController`, `ShopClientConfig`.
- **Fixed while testing:** the dial could show 36 but still say "too much air" (36.4). The dial and the result now round the same way.

**Tested** (solo, Studio Play, PC and Galaxy A06 simulator): both kinds from start to pay, pop, too much air, pumping a damaged tire, stopping halfway, empty tire rack, held anomaly ($80), mechanic, changing a soft tire on purpose (one tire gone, $90 plus tip), simulated controller buttons. No script errors.
**Not tested:** two players, a real controller or phone, the sounds by ear, a towed car with a soft tire, the nail and the cut on every car model.
**Seen on the way, not changed:** the needle of the torque dial in the battery job doesn't touch its centre.

## 2026-12-27 (Pandu + Claude): both places are saved, and what Roblox marks as published

- **Saved:** Gameplay **v1110** and Lobby **v617**. Pandu asked for a save of both. No new version was made, because nothing had changed since these two.
  All voices are in them, also the two Lobby keepers. The two voice entries of 2026-12-26 that say "not saved as a version yet" are covered by this.
- **Checked before saving:** every script compiles (275 in Gameplay, 88 in the Lobby), no test scripts left, nothing in `AssetReview`.
- **Published:** the version list of Roblox marks Gameplay **v1083** (2026-12-26, 18:53 WIB) and Lobby **v615** (19:03 WIB) as published. Who did it is not written there, and it is not in this log.
  If that is right, players do not have the fixes of v1098 and v1109, the pay for held cars (v1110) or the new grandma yet.
- **Not tested:** the published game itself was not opened.

## 2026-12-27 (Aizu + Claude): Dispatch pays for held cars (saved Gameplay v1110, not published)

First idea from the testers, approved by Aizu. Before, a night with many anomalies paid less than an easy night, and a part used on an anomaly was lost money. Old scripts: `ServerStorage.ScriptBackups.2026-12-27_BeforeHeldPay` (6 scripts).

- **The rule:** every anomaly you hold correctly pays **$80, plus the price of the part you used**. Scratched $80 or $100, flat tire $80 or $115, dead battery $80 (uses no part), overheating $80 or $150.
- **When:** in the nights, all at once at the end of the night, before the staff wages, also when the night is lost. In Endless right after the hold.
- **Not paid:** holding a normal customer (still $0 and a strike), and an anomaly refused at the door (still counts as served). The 25 coins stay.
- **Where:** `TycoonConfig.HELD_PAY` (80) and `TycoonConfig.PARTS[...].Cost`. The $80 goes through `EconomyService.PayMultiplier` like normal pay, the part money doesn't.
  `SS.ShiftService`: `rewardHeld` (called in `settle`), `payHeld`, `payPendingHeld` (in `run`, before `UpgradeService.PayWages`). `ProcedureShared.PartSpent(car)` tells if a part really left the rack.
  The log entry gets `Bounty`, `Part`, `PartPaid` and `Pay` only when the money is paid, so nothing shows during a night.
- **What players see:** a message 2.5 s after the hold (`ShiftConfig.HELD_NOTICE_DELAY`): "Dispatch will pay $115.00 for this car at the end of the night." In Endless: "Dispatch paid $80.00 for the held car."
  The QUARANTINE stamp says "paid if you're right" (was "keep car · no pay"). The report shows the money in the car's row, in TOTAL EARNED and in a note: "1 anomalous vehicle held. Dispatch paid $80.00, plus $35.00 for the tire."
  The case folder shows the payment, or "Pending review" until the night ends. No new voice line.

**Tested** (solo, Studio Play, PC): a flat-tire anomaly with the tire really changed and then held: tire stock 2 to 1, bank $0 until the end of the (lost) night, then $115, with the right row, total and note, and $115 in the case folder.
Endless: a scratched anomaly held without a repair, bank $250 to $330 at once. A normal customer held: $0 and strike 1 of 3. No script errors.
**Set up by script:** the anomaly, the early closing of the night, and the switch to Endless. The message and a report with two held cars on the Galaxy A06 used made-up numbers.
**Not tested:** two players, a night with hired staff (the order pay, then wages is only read in the code), the WorkshopTycoon pass, a radiator or polish used on a held car, "Pending review" in the case folder.
**Couldn't be looked at:** the Studio window was minimized, so the 3D view was grey. The stamp text was checked by its measured size, not by a picture.

## 2026-12-27 (Aizu + Claude): the tester bugs are fixed (saved Gameplay v1109, not published)

All bugs from the tester list in the entry below. The save also holds Pandu's new grandma voice. Old scripts: `ServerStorage.ScriptBackups.2026-12-27_BeforeTesterFixes` (28 scripts). SS = `ShopSystem`, SC = `ShopClient`, RS = `ReplicatedStorage.Shop`.

- **Refusing a customer** (`SS.ShiftService.turnAway`, `ShiftShared.DECLINED`): an anomaly refused at the door is a right call, counts for the night and costs no reputation. A normal customer refused at the door doesn't count and costs 1 reputation, no strike. Both get a message.
  Endless refusals are not counted. The report and the case folder say "Refused" / "TURNED AWAY", not "held".
- **No part, no dead end:**
  - A part you have 0 of can always be bought, also with a full rack (`SS.UpgradeService.buyPart`, `SS.EconomyService.AddPart`). A second one still needs room.
  - The free delivery at the start of a night fills up all four parts to 1 (`TycoonConfig.FREE_DELIVERY`), also with a full rack. Before: only tire and battery.
  - New line on the service order: "Can't fix it, no polish · no pay" (`StarterGui.WorkOrderPaper ... Decide.RefuseButton`, a new instance). It only shows when the car was checked, needs a part and there is none.
    The customer goes home: no pay, no strike, 1 reputation less for a normal customer. It never counts for the night, so an empty rack is not a free way out (`ShiftShared.NO_PART`).
  - New objective NO PART FOR THIS JOB, with what to do.
- **Rack II is only more room.** Tires, batteries and tools can be ordered from the supplier at Rack I (`ProductConfig` `MinRack` 2 to 1). Shoppers only ask for them at Rack I when they are on the shelf (`AskRack` 2). The texts of the rack and the three displays are new.
- **Towed car:** the old wheel is removed before the tow truck takes the car (`VehicleService.ClearRemoved` before `TowService.Tow`).
- **Dispatch:** "Do not answer the next customer." only comes when the next customer really is an anomaly (`SS.ShiftService.NextIsAnomaly`, `RulesShared.DISPATCH.LINES.Warning`, still from night 3).
- **Tutorial cameras** (`SC.TutorialCinema`, `ShopClientConfig.TUTORIAL.CINEMA.SHOTS`): every shot has a camera spot placed by hand. The screen fades to black and cuts, nothing flies through walls. Details in [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md).
  `StarterGui.TutorialCinemaUI.Fade` is a new instance.
- **Opening:** the van drives past the camera, the shots cut instead of flying, and the player looks straight ahead after it (`RS.ArrivalConfig`, `SC.ArrivalController`).
- **The tool spotlight is lighter:** `StarterGui.MainHUD.Spotlight` transparency 0.35 to 0.75. It made the walk to the car almost black.
- **Report:** COMPLETED JOBS no longer counts customers who were sent away. Each note shows its own reputation (before, one note showed the total of the night).
- **Found on the way:** the hired mechanic gave an error on a dead battery, because that job needs no part any more. Fixed in the code.

**Tested** (solo, Studio Play, PC): the opening; the whole tutorial once, and all nine shots in the real flow (the final "open the shop" and "decide" shots in later runs); skip to night 1. In night 1: buying polish with a full rack (a second one was refused) and opening its box, a tire and tools from the supplier at Rack I,
"can't fix it" on a scratched car, an anomaly refused at the door (served 1 of 3), a normal customer refused, a car towed after a wheel change, the report with all of these. Dispatch lines: 0 warnings in 200 before a normal customer, 46 and 70 in 200 before an anomaly.
The new hint and notice on the Galaxy A06. No script errors.
**Set up by script:** the old wheel of the towed car, the empty polish stock, and the kind of anomaly.
**Not tested:** two players, touch and controller in the new shots, the free delivery with a full rack at a real night start, the mechanic on a dead battery, shoppers asking for tires at Rack I, a real radio warning on night 3 (only the line picker was called).

**For the owner to decide:**
- [x] On Easy night 1 and 2 the goal is 3 of 3. One normal customer sent away (also for a missing part) still loses the night. **Decided 2026-12-27 (Aizu): it stays 3 of 3.**
- [ ] The shop still sells car batteries as a repair part, but dead batteries are charged now. Nothing uses the part.
- [ ] The tester ideas in the entry below.

## 2026-12-27 (Pandu + Claude): new grandma voice, Google Gemini "Lumi" (saved Gameplay v1109, not published)

Pandu chose the free Gemini voice **Lumi** for the two grandma customers. All 59 of her lines were recorded again, so the voice stays the same in a whole talk. Everyone else keeps the ElevenLabs voices.

- **Changed:** `Shop.VoiceLines.Female_Grandma` (new sound 95744666697795, Approved) and her rows in `Shop.VoiceClips` (44 to 59). No code was changed.
- **New for her:** "I already paid...", "Why is it closed?...", "That's not my name on the order...", "It has always been..." and every "Name's ..." as one recording. She has no silent lines of her own any more. Grandpa still has some.
- **Tested in Play (solo, PC):** two characters (speeds 0.97 and 1.05): hello, name, complaint, both questions, accept, paying at the counter until she drives off, "later", "I already paid", keeping the car and all three angry lines at the shutter, and the shop closing in front of her.
  Client side: all 59 clips were played one by one, each loaded, was not silent and stopped at its end. By script: all 108 names, also in "That's not my name..." and "It has always been...".
  The payment itself, the finished repair and the decision buttons were filled in by a test script, because only the voice was tested.
- **Not tested:** by ear (a computer checked the words), next to rain and engines, two players, a phone, the body-swap clue with her voice.
- **Before publishing:** Google's terms do not clearly say that free-tier results may be used commercially. See the licence part of [VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md).
- Backups: `ScriptBackups["2026-12-27_BeforeGeminiGrandma"]` and `TemplateBackups["2026-12-27_BeforeGeminiGrandma"]`. Always put both back together.

## 2026-12-27 (Aizu + Claude): tester feedback checked in the game, nothing changed yet (Gameplay v1098)

The testers sent a list. Every point was checked in the code and, where marked (Play), in Studio Play (solo, PC). **Fixed the same day, see the entry above.** The points with a tick are done. SS = `ShopSystem`, SC = `ShopClient`.

**Bugs, confirmed:**
- [x] **Refusing a customer counts against the night** (Play). An anomaly refused at the start gets "RIGHT" in the report, but `Served` stays 0/3 and reputation goes down by 1. Easy nights 1 and 2 need 3 of 3 customers, so one refusal loses the night.
  The blackboard says "turn the car away", so the game punishes its own advice. Place: the `Declined` hook in `SS.ShiftService.serveCar`. The report also says "held in quarantine" for a refused car.
- [x] **No part means the night is stuck** (Play). Only a repaired car can be released, and a waiting customer never leaves. The only way out is quarantine, which is a strike for a normal customer. Three ways to get there:
  - The parts rack is full (8) of other parts: "The rack is full." Parts can't be thrown away, so Rack II ($400) is the only way out.
  - No money: the free delivery at the start of a night gives 1 tire and 1 battery, never polish or a radiator.
  - The free delivery gives nothing when the rack is full.
- [x] **"NEEDS RACK II" is confusing** (Play). The SUPPLIER tab locks tires, batteries and tools, but the PARTS tab sells tires and batteries without it. Three of the five shelves in the shop (tires, batteries, tools) can't be filled before Rack II.
  The Rack II text still says it "adds radiators", which is old.
- [x] **Tutorial cameras** (Play, recorded):
  - Opening: the van drives through the camera (`ArrivalConfig.SHOTS.Leave`). After it the player looks at the floor.
  - "Open the shop": the calendar is in the middle, not the shutter panel. The camera flies back through a wall.
  - "A car's pulling in": the camera flies more than 100 studs in 1 s to a car on the dark road, the picture is almost black.
  - "Check the tires" and "Change the tire": from all 7 player spots tried, the camera ends up in or against the car (calculated). Two of those spots were looked at and both pictures are almost black. `SC.TutorialCinema.solidHit` doesn't see the car body, most likely because its ray starts inside it.
  - The customer and laptop shots get a good position (calculated, not watched in a real run). The order shot was skipped because the car needed 39 s to park and the shot waits 10 s.
- [x] **The old wheel stays with a towed car** (Play). `VehicleService.ClearRemoved` only runs on release. `TowService.attach` welds the old wheel to the truck, so it floats beside the car.
- [x] **Dispatch says "Do not answer the next customer" at random** from night 3 (`RulesShared.DISPATCH.LINES.Direct`), also before a normal customer. The plate warnings were fixed in v1098, so testers on the published version may still have the old ones.
- [ ] Seen on the way: the objective shows RESTOCK for a moment in the tutorial. The "Press ALT" hint is partly behind the orientation card.

**Balance, confirmed:** a contained anomaly pays $0 (`ShiftService.settle`), only 25 coins, and the part is gone.

**Ideas from the testers (not decided):** ~~pay for contained cars~~ (done in v1110), a checklist or a call to Dispatch to check a plate, ~~a pump game for a flat tire and a new wheel only for a damaged one~~ (done in v1120).

## 2026-12-27 (Aizu + Claude): the bugs from the playtest are fixed (saved Gameplay v1098, not published)

All bugs from the list in the entry below. Old scripts: `ServerStorage.ScriptBackups.2026-12-26_BeforePlaytestFixes` (25 scripts). SS = `ShopSystem`, SC = `ShopClient`, RS = `ReplicatedStorage.Shop`.

- **Radio never blames a normal customer** (`SS.DispatchService`). While a normal car customer is there it only says calm lines. With an anomaly's car on the lot it can name that car. Otherwise it names a plate that isn't on the lot.
  Lines come from a shuffled bag, so no line plays twice in a row.
- **Night event can't be skipped** (`SS.NightEventService.Late`, `NightEventConfig.LATE_MARGIN` 1.6). When there may be no time for a later customer, the event comes before the next one instead of waiting.
- **Shift report** (`SC.ShiftController`, `SC.ShopClientConfig.REPORT_LISTS`): no doubles, only the first sentence of a finding, at most 4 per customer (2 with several anomalies), then "N more in the case files". New line "Cleaning and trash: $X".
  The clock is the same as on the HUD. The last lines fell off because an `AutomaticSize` text box stops growing at the height of the screen, so the notes are measured with `GetTextBoundsAsync` now (`Footer.Notes` was 62% wide with `AutomaticSize` Y, it is 76% wide now).
- **Report on phones:** a busy report pushed NEXT NIGHT off the screen of the Galaxy A06. On wide, low screens the notes now stand beside the table (`PaperHolder.Side`, `REPORT_SIDE`). `REPORT_FIT.Floor` went from 0.5 to 0.42.
- **Doors, shutters and the generator work while you carry trash** (`RS.HorrorShared.TRASH.KEEP_PROMPTS`).
- **Lockdown:** standing right behind the closed door counts as inside (`SS.LockdownConfig.OFFICE_DOOR_REACH` 1.7, only toward the door).
- **Repair card** goes away after battery and paint jobs and when the car leaves (`SC.ProcedureController`). Paint says INSPECT THE PAINT.
- **Objective** (`SC.ObjectiveState`): cleaning comes before trash bags and shelves while the next car waits (State attribute `CleanHold`), and no new mess appears then. New FIX THE GENERATOR step. WAIT instead of CALL right after RELEASED.
- **Robux items** (`SS.PerkService`): the prank box is off while someone can be talked to within 9 studs (prompt attribute `HideNearCustomer`). Both perk prompts need a 0.6 s hold, so a tap can't open a purchase.
- **Small:** "one box of spark plugs", "one set of wiper blades" (`RS.ProductConfig` `Spoken`; the voice still uses the old text through `Recorded`), "Sweep up" for water. The scanner closes when a close-up starts. The radio text goes below the scanner,
  or on top of its title bar on a small screen. The [E] prompt stays above the radio text and has a wider right margin (`PromptAnchor.Prompt.Content` padding 8 to 14).

**Tested** (solo, Studio Play, PC, night 1): a whole night with a forced battery job, a forced paint job and a forced anomaly with quarantine and lockdown; radio lines in all three situations (60 to 80 lines each); rubbish through the office door and
the back door; report with a real night and with a made-up very busy night on PC, iPad and Galaxy A06; radio text over the scanner on PC and A06. No script errors.
**Partly tested:** the night event timing only by calling `Late` with numbers, not in a real night 2. The clean-first objective with a test bag. "No new mess" by watching one 100 s hold.
**Not tested:** two players, controller, the wiper blades line in the game, the hold on the Robux prompts up to the real purchase window.

## 2026-12-26 (Aizu + Claude): two full nights played, bug list and ideas (nothing changed in the place)

Easy, night 1 and night 2, solo on PC in Studio Play. Both cleared: 4 car customers, 3 shoppers, 0 strikes, both anomalies held. A script did the walking and lost about 5 minutes per night, so the times below are
longer than for a real player.

**Works well:** 60 fps, no errors from game scripts in the log, money adds up, battery, paint and tire jobs, paper journal, stamps, scanner, phone and saved messages, power cut, lockdown, tow truck, closing time during a lockdown.
Calling the customer before the repair is allowed, and then only QUARANTINE can be stamped.

**Bugs, worst first (all fixed in v1098, see the entry above):**

- [x] **The radio can accuse a normal customer.** From night 2 `DispatchService.randomPlate` reads out the plate of any car on the lot as missing ("Do not approach the driver"), anomaly or not. Trusting it can cost a strike.
  Nothing in the docs says this is a false lead on purpose. Owner decision 2026-12-26: fix it.
- [x] **The night event can be skipped.** `NightEventService.BeginNight` picks customer 2 or a later one at random. In both nights the last car never arrived before closing time, so night 2 had no event.
- [x] **Shift report too long.** `AnomalyDirector` `Kit.Finding` adds a line at every escalation without checking for doubles: 13 entries for one customer, only 7 different. The last lines fall off the report.
- [x] **No door works while you carry trash** (`HorrorController.focusTrash` sets every other prompt to 0). You have to walk around. With bays and doors shut a player could be locked in: read in the code, not tested.
- [x] **Lockdown says GET INSIDE THE OFFICE while you stand inside,** right behind the closed door. `Markers.Areas.Office` ends at z 50, the door is at z 51.75.
- [x] **The repair card stays on screen** after battery and paint jobs, over the paper and even after the car left. `ProcedureController` ignores `PromptHidden` while the mini-game runs. Tires are fine. Paint also says SCAN TO CHECK.
- [x] **Wrong objective while the next customer waits for a clean shop:** the notice says clean up, the objective says RESTOCK (`ObjectiveState.Resolve` puts Restock before Clean). The hold can last 180 s (`CLEAN_HOLD_MAX`), and new
  mess can appear during it.
- [x] **Robux items sit where you press E for the customer:** "Scare Everyone R$49" is the prompt you see at the counter.
- [x] Small: "one spark plugs (4)" (also recorded as a voice line), "Mop up" needs the broom, "Unclamp the charger" is wider than its box, the objective says CALL for about 3 s after RELEASED, the scanner window stays open during a
  repair, the radio text covers buttons, the power cut has a notice but no objective, cleaning money is not in the report, the clock on the report says 00:50 while the HUD says 00:12.

**Repeats:** 4 car customers used 2 greetings (one greeting per personality), the radio has 4 calm lines and said one of them 5 times. New lines need a recording ([VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md)).

**Ideas (not decided):** tick on the paper what looks wrong and get paid for every right tick; something at the trash bins at night; a fifth repair job (broken headlight); more greetings and radio lines.

**Not tested:** night 3, the night events, overheating, a wrong decision, phone, controller, two players. Nobody listened to the sound.

## 2026-12-26 (Pandu + Claude): voices fit the character, Damos is the owner, guests speak (not saved as a version yet, not published)

- **Every character sounds like they look.** Old customers have a real grandma or grandpa voice with their own words, young ones a young voice. Two people with the same voice differ in pitch and pace.
  One row for each of the 26 characters in `VoiceConfig.LOOKS`.
- **Damos speaks the owner's opening speech** on the first night, during the van scene. Subtitles run along, skipping the tutorial stops it.
- **Guests speak:** Bang Windah and Banana Cat (and Ubi, once that guest is in the game). Stock voices, not imitations. MrBeast and IShowSpeed are still silent.
- **Old customers only come by car,** not as walk-in shoppers (`CustomerConfig.NOT_SHOPPERS`): there is no old shopper voice.
- **Fixed on the way:** a guest could say a car problem that was not recorded, so you only got the text.
- **The two rejected men's voices** (`Male_Tired`, `Male_Curt`) were uploaded once more and rejected again, without a reason. Do not try a third time. The group owner can appeal.
- **Adding a character?** Give it a row in `VoiceConfig.LOOKS`.
- **Changed scripts:** `VoiceClips`, `VoiceBook`, `VoiceShared`, `VoiceConfig`, `VoiceService`, `CustomerConfig`, `CustomerLooks`, `CustomerService`, `RetailCustomerService`, `RetailAnomalyCatalog`, `PhoneService`,
  `GuestConfig`, `GuestService`, `DispatchService`, `TutorialConfig`, `TutorialService`. Four new sounds in `Shop.VoiceLines`.
- **Tested in Play (solo, PC):** the hello of all 26 characters, whole talks with a grandma, a grandpa, Bang Windah and Banana Cat, a shopper, a phone call, the opening speech. All 275 scripts compile, no errors from the new code.
- **Not tested:** nobody has listened to all of it, old customers at the counter or locked out, two players, a real phone. A few lines of the old customers are text only (ElevenLabs credits are used up).
- Backup: `ScriptBackups.2026-12-26_BeforeVoicePerCharacter` and `2026-12-26_BeforeOpeningAndGuestVoices`. Details: [VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md).

## 2026-12-26 (Pandu + Claude): everybody speaks now, in the Lobby too (not saved as a version yet, not published)

- **New voices for everything:** 883 clips in Gameplay and 12 in the Lobby, recorded on a paid ElevenLabs plan, so they may be used in the published game. The free-plan test voices from earlier today are out.
- **New in Gameplay:** walk-in shoppers say their order, the phone caller speaks, the owner speaks in the tutorial, the voice at the back door, the whispers on the cameras, the escaped customer in the ending.
- **Customers say their name** and the extra oil sentence. The radio spells the plate of a missing car letter by letter.
- **New in the Lobby:** the supply keeper and the gacha keeper talk. The typing sound is silent while they do.
- **How:** a sentence is looked up in `VoiceBook`. If it is not recorded as a whole, it is built from recorded pieces. One `Sound` per voice instead of one per line.
- **Changed scripts:** `VoiceService`, `VoiceConfig`, `CustomerService`, `HorrorService.Complaint`, `RetailCustomerService.say`, `RetailAnomalyCatalog`, `TutorialService.say`, `DispatchService`, `PhoneService`,
  `NightEventKit.Voice`, `NightEvents.Knock`, `EndingSequenceService`, `CCTVController`, `DialogueController`, `ShopClientConfig`. Lobby: `GachaScreen`, `SupplyCounter`, new `KeeperVoice`.
- **Moderation rejected two voices** (`Male_Tired`, `Male_Curt`), probably by mistake. They are not used, so men are Chatty or Nervous for now. The group owner can appeal.
- **If you change a text** that somebody says, or add a name, product or fault: it is silent until it is recorded for every voice that says it. See the handoff.
- **Tested in Play (solo, PC):** tutorial line, a real customer, a phone call, the knock event, a shopper's order, plates, both Lobby keepers. A script checked 8349 sentences. All scripts compile in both places.
- **Not tested:** nobody has listened to all of it, loudness next to rain and engines, two players, a real phone, a full night, the locked-in event, the ending with the escaped customer.
- Backup: Gameplay `ScriptBackups.2026-12-26_BeforePaidVoices`, Lobby `ScriptBackups.2026-12-26_BeforeKeeperVoices`. Details: [VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md).

## 2026-12-26 (Pandu + Claude): customers, the radio and the owner really speak (saved Gameplay v1080, not published)

- **You hear a car customer from hello to goodbye:** greeting, what is wrong with the car, both answers to your questions, yes or no, "Is it done?", paying at the counter, and the line when you keep the car.
- **Four voices do all the talking for now:** men are Tired or Nervous, women are Chatty or Curt. The other four personalities only have three lines, so car customers do not get them until they are recorded.
  A normal customer and an anomaly use the same recordings, so a voice never gives anything away.
- **The radio speaks too:** every report of the night events, the police warning, the weather, the guest reports and the calm lines. Switching the radio off cuts it in the middle of the sentence.
- **The owner speaks** at the start of each night and in the endings.
- **The radio waits its turn.** Its random lines wait until a customer is done talking (`VoiceConfig.TALK_HOLD`). Before this, both could talk at the same time. Reports about a night event do not wait.
- **Fewer uploads:** all lines of one voice are in one sound file, and each template plays its own part of it (`PlaybackRegion`). 144 lines, 34 uploads. All approved by moderation.
- **Test voices only** (replaced the same day, see above). ElevenLabs free plan: not for commercial use, credit needed. The game sells Robux items, so record them again on a paid plan before publishing.
- **Tested in Play (solo, PC):** the training customer, a real "yes" customer and a real "no" customer from start to end, every counter line in all four voices, the oil sentence, the repeated sentence, the police
  warning, radio off in the middle, an owner line in an ending. Every recording started and stopped at the right place. All 272 scripts compile, no errors from the new code.
- **Not tested:** nobody has listened to the new recordings yet. A computer recognised only about half of the sentences for sure. Also open: loudness next to rain and engines, two players, a real phone, a full night.
- **Still text only:** walk-in shoppers, the tutorial lines of the owner, phone calls, camera whispers, names and plates, and the two shopkeepers in the Lobby.
- **Saving:** the finished version is v1080. v1076 and v1078 were saved while this was being built, so they can hold an unfinished part of it. Do not go back to those two for the voices.
- Backup: `ScriptBackups.2026-12-26_BeforeRobloxVoices` (and `2026-12-26_BeforeVoices` from before the first voices). Details: [VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md).

## 2026-12-26 (Aizu + Claude): the Night Notice fits on small phones (saved Gameplay v1078, not published)

- **The bug:** on a small phone the START SHIFT / CLOSE button of the Night Notice was below the screen. The notice opens by itself at the start of a shift, so a phone player could get stuck there.
- **Now:** on a screen lower than 480 px the notice is wide and short: no letterhead, the rules use the full width, and "- The owner" stands beside the button. The whole notice and the button are on the screen.
  PC and tablets look the same as before.
- The button on a phone says START SHIFT. Before the first touch it said "START SHIFT [ENTER]".
- Where: `ShopClient.BriefingController` (`layout`), `ShopClientConfig.BRIEFING_SHORT`, `StarterGui.BriefingUI.Dim.Sheet` (`Actions.Signature` is new, paper and button row follow the width of the sheet).
- **Tested in Play:** Galaxy A06 (text 14 px, tapped START SHIFT and CLOSE), iPhone 7 (13 px), iPhone 16 Pro (15 px), iPad 9 and PC (Enter). All in the simulator. For the test of "opens by itself" the start of
  the shift was faked on the client.
- **Not tested:** a real phone, a real controller.
- Backup: `ScriptBackups.2026-12-26_BeforeNoticeFit` and `TemplateBackups.2026-12-26_BeforeNoticeFit`.

## 2026-12-26 (Aizu + Claude): the case files are a real folder in your hands (saved Gameplay v1076, not published)

- **Step 4, the last step of the paper journal and toolbox plan.** The flat case file screen is gone.
- **What you see:** a brown cardboard folder comes up with CASE FILES on the front. The left hand opens the cover. Left is an index card with all cases, right are three sheets with coloured tabs:
  EVIDENCE (red), RECORDS (blue) and NOTES (yellow lined paper).
- **Changing page:** the hand points at the tab, pulls that sheet out and puts it on top. For another case the whole stack is swapped. More than 7 cases: the list scrolls along.
- **The photo shows the real car now**, clipped to the sheet: the same model and colour as the car you held (it was always the same sedan before).
- **Controls are the same:** open it from the menu or from the shift report. Q / E page, Up / Down case, Backspace away. New: click a tab or a case, mouse wheel, click beside the folder to put it away.
  Phone: tap a tab or a case, X or a tap beside it closes. The joystick is hidden while the folder is up.
- **Fixed on the way:** the SERVICE ORDER [J] button hides while the case files, the menu, the cameras or another full screen is up. It did nothing there anyway.
- The folder is our own model, made with the Blender scripts in [art/folder](art/folder). Uploaded to group 225192202 as model 138085218571135. No Toolbox assets, no new sounds.
- **Tested in Play (solo, PC):** a real shift with a real customer: took the job, called them to the counter, stamped QUARANTINE, and the case was in the folder with the right car, colour and texts. With
  test cases: 0, 1, 2, 4 and 10 cases, a new case while the folder is open, the end of the shift with the three longest findings, all keys, mouse, wheel, click beside it, a camera shot starting, respawn, the folder
  while the stamp choice is up (the paper comes back after), a dark spot. 60 frames per second. Galaxy A06 simulator: open, tabs, case, X. Smallest text there is about 11 px. No errors from the new code.
- **Not tested:** a real phone, a real controller, two players, the Reduce Motion setting.
- **Found, fixed in v1078:** on a small phone (Galaxy A06 simulator) the button that closes the Night Notice is below the screen. The notice opens by itself at the start of a shift, so a phone player could get
  stuck there. `BriefingUI` is 414 px high there, the screen 338.
- Backup: `ScriptBackups.2026-12-26_BeforeCaseFolder` and `TemplateBackups.2026-12-26_BeforeCaseFolder`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md).

## 2026-12-26 (Aizu + Claude): new tool models and a new toolbox that everybody recognises (saved Gameplay v1065, not published)

- **Why:** the owner said the old tools were hard to recognise for normal players. Every tool is now the version people know from real life, with big shapes and bright colours.
  - **Tire gauge:** a round red dial with numbers, a hose and "PSI / TIRE" on it.
  - **Scanner:** a yellow handheld with a car on the screen, buttons and a plug on a cable.
  - **Jack:** a red floor jack with wheels and a long handle, "2 TON" on the side.
  - **Wrench:** a silver open-end wrench. For the wheel nuts you now see a bent wheel wrench with a red grip instead of the electric impact driver.
  - **Broom:** wooden stick with yellow bristles. **Oil kit:** a blue bucket with a spray bottle, a brush and a glove, "OIL CLEANER" on the front.
- **Toolbox:** a red metal box with two latches. The lid folds up at the back like a real one, the tools stand up behind each other's names, and the names are on the front. The broom or oil kit has its
  own place on the right now (it was in the lid).
- **Changed everywhere:** in your hand, in other players' hands, in the box, the small icon on the TOOLS button, the cleaning rack, under the car and in the wheel mini-game.
- **Fixed on the way:** the jack under the car never made a sound (now you hear pumping, the clunk and the lowering). Other players saw your tool upside down. The bucket hung sideways. If you changed from the
  jack to the wrench in the middle of a tire job, a huge wrench hung in the corner of the screen. On phones the tool in your hand was behind the TOOLS button, now it is beside it.
- The text in the wheel mini-game says "THE WHEEL WRENCH IS ON THE NUT" (it said impact driver).
- The models are our own, made with Blender scripts in [art/tools](art/tools). Uploaded to group 225192202 as model 124250128796444. No Toolbox assets, no new sounds.
- **Tested in Play (solo, PC, tutorial):** take, swap and put back every tool, keys 1 to 4, broom and oil kit in the box, a whole tire change (gauge, scanner, jack, line up, nuts, lower), sweeping a mess,
  pouring and scrubbing an oil spill, tools seen from outside, dark spots. 60 frames per second with the box open. Galaxy A06 simulator: open, take, swap, X, all four tools in the hand. No errors from the game.
- **Not tested:** a real phone, a real controller, two players, the car lift, the last "bag it" step of the oil spill.
- Known: the needle on the gauge in your hand is part of the picture and always points at about 33. The real pressure is in the panel, as before.
- Backup: `ScriptBackups.2026-12-26_BeforeNewTools` and `TemplateBackups.2026-12-26_BeforeNewTools`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md).

## 2026-12-26 (Pandu + Claude): the shop stays calm while a normal customer is there (saved Gameplay v1057, not published)

Aizu's rule: everything weird belongs to the anomaly, so players don't have to guess. A ghostly thing next to a normal customer made people quarantine the wrong person.

- **While a normal car customer is there, nothing weird happens.** It starts when the car drives onto the lot and ends when the customer is decided and leaves.
  - Held back: footsteps with nobody there, tools and equipment that move, the voice from the laptop, the recording of a car that has not come yet, the figures in the room (watcher,
    three blinks, window peek, the loud scares) and the odd things at the shelves and the till (stock that vanishes, wrong labels, a till that rings by itself).
  - **Still for everybody:** power failure, ceiling drip (without the moan), the false noise and the rat. Those are ordinary bad luck.
- **With an anomaly customer or an empty lot all of it can happen**, so the horror stays between cars.
- **What was already running stops** when a normal customer arrives: the event ends, a watcher disappears, the handprint fades.
- The jack can still slip with a normal customer, but no figure follows.
- Not changed: night events, the harmless look-alikes of the clues, and walk-in shoppers (they come without a car, so this rule does not cover them).
- **Tested in Play (solo, PC):** every random event checked against the rule with an empty lot, a normal customer (car arriving, waiting, declined, gone) and an anomaly customer, in both
  orders. Four running events ended by themselves when the normal customer came. A watcher that stands for 14 s is gone at once. All 267 scripts compile, no errors from the new code.
- **Not tested:** two players, Endless mode, a real phone, a full night from start to finish, a repair on a normal car up to the report, a night event with the new rule.
- **Expect fewer scares.** Most customers are normal. If only normal ones are left in the last quarter of the night, the loud scare may not come. Numbers are in `ScareConfig`.
- Backup: `ScriptBackups.2026-12-26_BeforeNormalCalm`. Details: [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md).

## 2026-12-26 (Aizu + Claude): Q opens a real metal toolbox (saved Gameplay v1053, not published)

- **Step 3 of the paper journal and toolbox plan.** Step 4 (the case file as a real folder) waits until the owner tried this.
- **The round tool wheel is gone.** Hold Q and a red metal toolbox comes up in your hands. The lid opens, every tool lies in its own cut-out. Point at one: the finger goes there, the tool
  lifts up, its label lights up and the card in the lid shows the name. Let go of Q and the hand takes it out.
- **The tool you hold is missing from the box**, so you can see what you have. Point at the empty place and let go to put it back. Pick another one and the old tool drops back in first.
- **The broom and the oil kit** are in the lid, under the straps. If you carry none, the straps are empty.
- **Keys 1 to 4 are as fast as before.** A short press on Q without pointing changes nothing.
- **Phone:** tap TOOLS, then tap a tool. The X or a tap beside the box closes it. Labels show no key numbers there.
- The box has a small lamp in the lid, so you can use it in a dark room.
- Two new glove poses (pointing and grabbing) in the same gloves model, version 5. The box is built from normal parts. Two new sounds (a metal mailbox opening and closing) from the Roblox library, see
  [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md). They were picked by measuring, so somebody should listen to them.
- **Tested in Play (solo, PC, tutorial):** take, swap, put back, broom and oil kit, 1 to 4 while the box is open, Q again while it closes, a short press, a quick flick, the TOOLS button, the paper up while
  Q is pressed and the other way around, the stamp choice (Q does nothing there), a repair game starting, a camera shot starting, respawn, walking into a wall, full darkness.
  About 60 frames per second. Galaxy A06 simulator: open, take, put back, X, tap outside. The paper, the pencil and the stamp still work. No errors from the game.
- **Not tested:** a real phone, a real controller, two players, the Reduce Motion setting, a full night with it.
- Backup: `ScriptBackups.2026-12-26_BeforeToolbox` (with the old wheel UI). Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md).

## 2026-12-25 (Aizu + Claude): the pencil writes and you press a real stamp (saved Gameplay v1040, not published)

- **Step 2 of the paper journal.** Step 3 is the toolbox on Q, after the owner tried this.
- **Pencil:** open the order (J) and the right hand draws an X in each new box, writes the pressure behind it, and writes what you found. Every mark is drawn once. If the paper is
  already open when something changes, the hand writes it right away. Close the paper early and everything is filled in at once, so nobody has to wait.
- **Stamp:** at the counter the pencil goes away and the hand comes back with a stamp. Point at RELEASED or QUARANTINE and the stamp turns green or red. Click, and the hand slams it
  down: the board shakes and the ink stays on the paper. "Not yet" and a locked Release work as before.
- The choice is sent about 1.2 seconds after the click (it was 0.35), so you can see the ink before the paper goes down. If the paper is interrupted in that time, the choice is still sent.
- **Fixed on the way:** the first time you opened the paper, the board and gloves showed up a moment after the sheet. The glove also got blurry close to the camera (near blur of
  `Lighting.DepthOfField`). That near blur is now off while the paper is up and comes back after.
- One new glove (a fist) in the same gloves model, version 4. The stamp is built from normal parts. One new sound for the pencil: 9113781512, a chalk recording from the Roblox library,
  see [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md). It was picked by measuring, so somebody should listen to it.
- **Tested in Play (solo, PC, test order):** marks when opening and while open, findings, closing in the middle of writing, a new order while open, a repair that is taken back,
  Release, Quarantine, "Not yet", locked Release, the server closing the choice in the middle of the press, J twice during the choice. About 60 frames per second.
  Galaxy A06 simulator: writing and Release by touch. No errors from the game.
- **Not tested:** a real phone, a real controller, two players, the Reduce Motion setting, a real night with a real customer. Quarantine by touch was not tapped again.
- Backup: `ScriptBackups.2026-12-25_BeforePencilAndStamp`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md).

## 2026-12-25 (Aizu + Claude): new gloves and a paper that moves (saved Gameplay v1034, not published)

- **The owner asked for two changes** to the clipboard: better hands, and more movement in the paper. Size and brightness stay the same.
- **New hands:** real work gloves with separate fingers. The left thumb lies on the page, the right hand holds the pencil between thumb and finger. Leather palm, knitted back,
  stitched patches, blue sleeve. The old left hand was a stump with one thumb, the old right hand looked like a mitten.
- **The paper moves:** the page hangs from the clip. It lifts when you turn, flutters when you walk, flaps once when it arrives and then lies flat again. The bottom edge bends up a
  little, and there is a second sheet under it. The board swings a bit more, and the pencil hand follows a moment later.
- Players who turned on Reduce Motion get a quarter of this movement.
- The gloves and the pencil are our own models, made with Blender scripts in [art/hands](art/hands). Uploaded to group 225192202 as model 106184572935823. No Toolbox assets, no new sounds.
- The pencil is now its own part, ready for step 2 (it draws the check marks).
- **Tested in Play (solo, PC, test order):** lift, put away, turn, walk, up to a wall, in the dark, Release stamp by mouse. The page never covers the clip. Steady 60 frames per second.
  Galaxy A06 simulator: open, turn, X to close, every text fits. No errors from the game.
- **Not tested:** a real phone, a real controller, two players, the Reduce Motion setting (Studio can't switch it on from a script).
- Backup: `ScriptBackups.2026-12-25_BeforeNewHands`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md).

## 2026-12-25 (Aizu + Claude): the service order is now a real clipboard in your hands (saved Gameplay v1029, not published)

- **The owner's idea** (two screenshots): no popup for the journal, but real paper you hold. The tool wheel becomes a real toolbox later.
- **What you see:** press J and two gloved hands lift a clipboard. The left hand holds it, the right hand has a pencil. The text, the stamps and the "Not yet" line are printed on
  the paper. It moves a little when you turn and walk, and it gets darker in a dark shop. J puts it away.
- **This is step 1 of 4.** Same text as before. Next: 2. the pencil draws the check marks and a real stamp. 3. the toolbox on Q. 4. later: the case file as a real folder.
- **Your hands are busy:** the HUD, the aiming dot and the held tool hide while you read. Q, a number key, the scanner, a menu, a camera shot or a scare puts the paper away. In the
  middle of Release / Quarantine it comes back after the interruption.
- **Tutorial:** the next camera shot now waits until the player puts the order away. Without that it cut the paper off right after J.
- **Phones:** the paper is closer and sits to the right, so the thumbstick stays free. X closes it. Talking shows beside the paper.
- The gloves, pencil and clipboard were made with Roblox Studio's own mesh generator (group 225192202). No Toolbox assets, no new sounds.
- **Tested in Play (solo, PC):** the tutorial's real customer up to reading the order and 15 seconds of reading. With a test order: every stamp by mouse, controller selection moving on the
  paper, a locked Release, long names and texts, against a wall, in the dark, with the flashlight, Q, tool key, pause menu, scanner window, camera shot, respawn.
  Galaxy A06 simulator: open, read, talk, Quarantine by touch. No errors from the game.
- **Not tested:** a real phone, a real controller, two players, a whole night from the first car to the stamp with the new paper.
- Seen, not changed: the tutorial's "check the tires" camera shot was almost black in both runs.
- Backup: `ScriptBackups.2026-12-25_BeforePaperJournal`. Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md).

## 2026-12-25 (Aizu + Claude): tire clue is now "don't stare": walk, crouch, crawl, jumpscare (saved Gameplay v1022, not published)

- **The owner's idea:** the customer walks up, crouches, then crawls to you. Look too long and they jumpscare you. Look away in time and nothing happens. Both ways it is
  still an anomaly, so quarantine is still the right choice.
- **How it plays:** at step 1 (jack) they walk up on the other side, stop and turn to you. If you do nothing they crouch, put their hands down and look at you sideways, then
  drop and crawl. At step 4 (lower the car) they are already bending down when the camera gets there, so fast players see the face too.
- **Warning first:** heartbeat, whisper, the head tilts, the light flickers and goes out for a moment. When it comes back they are closer. Then they jump at your face.
- **Staying safe:** go on with the job. Finish pumping, or lower the car, and they slide back into the dark. From the start of step 4 you have about 11 seconds.
- **Once per car:** after the jumpscare the customer is gone from under that car and the job goes on as normal.
- A teammate who only helps with the tire sees the crawl but never gets the jumpscare. No jumpscare in the tutorial.
- The jumpscare counts as a loud scare for `ScareDirector`: that player gets 90 calm seconds after it. It is not blocked by the calm time itself, because the player causes it.
- **78 new clips** (`Crouch`, `CrouchWait`, `Lunge` for each of the 26 customers), uploaded to group 225192202, in `ServerStorage.AnomalyTemplates.CrawlClips`.
  No new sounds and no Toolbox assets.
- The camera slowly zooms in and turns toward the face. This also keeps the face out from behind the task panel on phones.
- New text: blackboard line, the explanation in the case file, and the admin button (now "Next customer: crawls to you at the tire").
- **Tested in Play (solo, PC):** one real customer ordered with the admin button: pressure check, jack, nuts, stared until the jumpscare, lowered the car, checked the tire,
  quarantined (counted as right: +25 coins, no strike). Test cars: 13 bodies, 6 car types, one lift, both sides. Lowering at 7 different moments, also just before the jump:
  never a jumpscare. Closing the panel in the middle of the jumpscare, the helper view, coming back to the same car. All 26 bodies measured: nothing sinks into the floor,
  no twisted joints. One phone size in Studio's simulator. No errors from the game.
- **Not tested:** two real players, a real phone, a live server, a real customer on the lift (only the test lift). Nobody has judged the sounds by ear yet.
- **Also in this save:** whatever Pandu had open in the shared place.
- Backup: `ScriptBackups.2026-12-25_BeforeStare`.

## 2026-12-25 (Aizu + Claude): the figure under the car now crawls (saved Gameplay v1013, not published)

- **Why:** in v1008 the customer's body lay on its side in a normal standing pose. It looked like a doll. The owner asked for a crawl animation.
- **What you see now:** when you look low to put the car down, the customer lies on the belly far under the car and looks at you. They pull themselves closer arm by arm and
  drag one leg, wait a moment, then do two quick pulls. They duck to fit under the edge of the car and slowly lift their face next to you, with one hand reaching out.
  Then they stay there, breathe and tilt their head. When the car comes down they slide back into the dark, still looking at you.
- **52 new clips** (`Crawl` and `CrawlWait` for each of the 26 customers), made for each body and uploaded to group 225192202. They are in
  `ServerStorage.AnomalyTemplates.CrawlClips`, not in the `Animations` folder of the characters, because every customer loads everything in that folder.
- **Sound:** a soft hand on the floor and a short drag with each pull. Only sounds the shop already had.
- The figure stays hidden until its crawl clip is loaded, so nobody sees it standing up for a moment.
- Feet, empty boots, odds, the blackboard line and the mechanic did not change.
- **Tested in Play (solo, PC):** one real customer ordered with the admin button, played by hand from the pressure check to Repaired with the jack. Test cars: 12 bodies,
  6 car types without a lift and one next to a lift, both sides. Space at once, in the middle and at the end of the crawl, and stopping the job. All 26 bodies checked by
  measuring that nothing sinks into the floor. One phone size in Studio's simulator. No errors from the game.
- **Not tested:** a real customer on the lift with the new crawl (only the test lift), co-op, a real phone, a live server. Nobody has judged the crawl sounds by ear yet.
- **Also in this save:** whatever Pandu had open in the shared place.
- Backup: `ScriptBackups.2026-12-25_BeforeFloorCrawl`.

## 2026-12-25 (Aizu + Claude): new customer clue "feet, then a face" at the tire (saved Gameplay v1008, not published)

- **Last of four new clues** the owner approved. All four are built now.
- **How it plays:** you jack up the car to change a tire. On the other side, under the car, feet walk by, stop, and turn their toes to you. While you line up the spare and
  tighten the nuts you look away. When you look low again to put the car down, that customer's face lies on the floor and looks at you. No scream. It slides away when the
  car comes down. Quarantine.
- **Harmless look-alike:** some normal customers leave a pair of empty boots behind the car. They never move. They are only put down or taken away when nobody is looking.
- **The mechanic says no:** he won't change the tire on these cars ("I'm not getting down next to that car. You change the tire."). He also refuses the cars with empty
  boots, so his refusal alone proves nothing.
- A customer with this clue always comes with a flat tire.
- **Changed for every tire job:** the camera now crouches low while you jack up and lower the car, so it gives nothing away. The old tire is laid on the other side of the
  wheel, because it blocked that low view (`VehicleConfig.REMOVED_WHEEL_ALONG`, 3.6 to -3.4).
- **On the car lift** the feet come while you line up the spare, because the car is high by then. The camera looks past the steel post of the lift.
- New clue `TireFeet` (A21) in `AnomalyDefinitions`, with its line on the blackboard. Details: [TIRE_FEET_HANDOFF.md](TIRE_FEET_HANDOFF.md).
- **Admin panel:** new button "Next customer: feet, then a face, at the tire".
- **Tested in Play (solo, PC):** three real customers ordered with the admin button and played by hand: jack to Repaired, jack to Quarantine, and on the car lift with a
  stop halfway and a second start. Feet, turn, footsteps, face, and the normal camera afterwards. The mechanic's refusal and his line. The 10 customer cars in both bays
  without a lift; 5 cars next to a lift, the rest only by measuring. Empty boots appear, stay while you look, go when you turn away. Blackboard text fits. One phone size in Studio's simulator.
  No errors from the game.
- **Not tested:** co-op, a real phone, a live server, the empty boots on a real normal customer (only on test cars, their odds were measured apart), Release, endless mode,
  the whole tutorial with the new camera (the clue is blocked there; the camera was looked at on a test car). Nobody has judged the footsteps by ear yet.
- **Also in this save:** whatever Pandu had open in the shared place.
- Backup: `ScriptBackups.2026-12-25_BeforeUnderFeet`.

## 2026-12-25 (Pandu + Claude): four more night events and four new customer clues (saved Gameplay v997, not published)

Aizu asked for more events and more anomalies, so there is more variety.

- **Night events, 6 to 10.** Still one per night from night 2, no repeats in a run. Details: [NIGHT_EVENTS_HANDOFF.md](NIGHT_EVENTS_HANDOFF.md).
  - **Box nobody ordered:** a knocking box stands in the shop. Carry it to the trash in 80 s and don't stop walking while you hold it.
  - **Someone else's radio:** a radio plays somewhere. Find it by ear and switch it off, three times, each time faster.
  - **Pale light:** a light without a lamp shows up. Turn your back until it goes out, seven times. The second long look is lost.
  - **Something at the doors:** everything shuts and something tries the doors one by one. Stand at the door it is on.
- **Customer clues, four new (A17 to A20).** Details: [CAR_CLUES_HANDOFF.md](CAR_CLUES_HANDOFF.md).
  - **Writing on the glass:** backwards letters appear on the inside of the window while you stand next to the car. Harmless: "WASH ME" in the dust.
  - **Seat belts:** the scanner counts fastened belts in an empty car, one more with every scan. Harmless: "SENSOR FAULT".
  - **Signed with a crew name:** the new "Signed by" line on the service order shows a player's name. Harmless: only initials.
  - **Plates in the trunk:** a pile of plates from other cars, some from cars you served earlier. Harmless: one plate with the car's own number.
- **Service order:** new line "Signed by" for every customer. The values in that block went from size 15 to 17 so phones can read them.
- **Fixed on the way:** a carried item (the box, but also the ones from `MaintenanceService`) fell through the floor when the player who held it died. `HorrorService` now puts it
  back at the moment of death, not only at the respawn.
- **Admin panel:** four new "Next customer" buttons. The four events show up under NIGHT EVENT by themselves.
- **Tested in Play (solo, PC):** all four events won and lost. Box: standing still, and time up after its holder died. Radio: time up. Pale light: a warning, then the second
  long look. Doors: two missed, and opening the service window while something was on it. The stranger car again, because its "who
  sees it" code moved to the kit. One real customer with the glass writing. The scanner row (1, then 2 belts), the trunk plates and the look-alikes on that same car, the
  signature by calling the code. Galaxy A06 simulator: box event HUD and the service order. All 261 scripts compile, no errors from the new code.
- **Not tested:** two doors at once (needs two players), co-op, a real phone, the sounds by ear, a whole customer up to the report with one
  of the new clues, one of the four events as the natural event of a night (they were started by hand), opening the trunk during a normal job, the glass and trunk positions in the other nine cars during Play.
- Backups: `ScriptBackups.2026-12-25_BeforeMoreVariety`, `TemplateBackups["WorkOrderUI_2026-12-25_BeforeMoreVariety"]`.

## 2026-12-24 (Aizu + Claude): new customer clue "the camera is wrong" (saved Gameplay v984, not published)

- **Third of four new clues** the owner approved. Still to build: feet, then a face.
- **How it plays:** open the cameras on the laptop and watch CAM 02 for 2 to 4 seconds. The camera drifts to you by itself, from behind. The you on the screen slowly turns
  around and stares into the lens. No scream: the picture just cuts out for 1.9 s, then everything is normal. Quarantine that customer.
- **It comes back** 22 to 36 s later while you keep watching CAM 02, so nobody loses by missing it the first time.
- **Harmless look-alike:** with some normal customers the camera also drifts to you and the picture also cuts out, but you never turn around.
- **It waits** while the power is out (too dark to see the turn), while another camera scare or anomaly is playing, and when CAM 02 can't see you.
- **Phones:** the site map hides during the scene when it would cover you, and comes back after it.
- New clue `WrongCamera` (A16) in `AnomalyDefinitions`, with its line on the blackboard. Details: [WRONG_CAMERA_HANDOFF.md](WRONG_CAMERA_HANDOFF.md).
- **Admin panel:** new button "Next customer: you turn around on CAM 02".
- **Tested in Play (solo, PC):** one real customer ordered with the admin button, from accepting the job to Quarantine (the clue switches off right then). Smooth turn and a stare
  straight into the lens (measured), repeat, switching camera or leaving the laptop mid-turn (body, zoom and map go back to normal), look-alike, night vision, power out,
  standing at the side of the desk, the owner's own avatar, blackboard text fits. One phone size checked in Studio's simulator. No errors from the game.
- **Not tested:** co-op, a real phone, a live server, the look-alike on a real normal customer (its odds and the picture were tested apart), Release, endless mode, R6 avatars.
  Nobody has judged the sound of the picture cut by ear yet.
- **Also in this save:** whatever Pandu had open in the shared place.
- Backup: `ScriptBackups.2026-12-24_BeforeWrongCamera`.

## 2026-12-24 (Aizu + Claude): new customer clue "somebody in the parked car" (saved Gameplay v980, not published)

- **Second of four new clues** the owner approved. Still to build: the camera shows you, feet then a face.
- **How it plays:** the customer sits on the bench, but a black shape with the same body sits at the wheel of their parked car. Come close and its head turns
  slowly until it stares at you. Look through the window: the glass fogs up, the seat is empty, and 1.7 s later the horn beeps once, short. Quarantine.
- **It comes back** 28 to 50 s later when nobody is looking (9 to 15 s once the customer is at the window), so nobody loses by missing it the first time.
- **Harmless look-alike:** some normal customers leave a dark hooded coat on the driver's seat. It never moves and never disappears. The cabin light is on for both.
- **Doors:** opening a door while it sits there also makes it vanish. A door that was already open does not stop it from coming.
- New clue `StillInCar` (A15) in `AnomalyDefinitions`, with its line on the blackboard. Details: [CAR_SITTER_HANDOFF.md](CAR_SITTER_HANDOFF.md).
- **`AnomalyCatalog`:** `PassengerShadow` no longer starts on a car that has this clue, so two figures never share one car.
- **Admin panel:** new button "Next customer: somebody in the parked car".
- **Tested in Play (solo, PC):** three real customers, one of them ordered with the admin button. It appears unseen, turns its head, fog, empty seat, beep, comes back, door
  opened with a real click, gone after Quarantine, blackboard text fits. Shape and coat looked at in all 10 customer cars. No errors from the game.
- **Not tested:** co-op, phones, a live server, the coat on a real normal customer (only on test cars), the tutorial and guests (blocked in code), Release and
  driving away, endless mode. Nobody has judged the horn by ear yet.
- **Also in this save:** whatever Pandu had open in the shared place.
- Backup: `ScriptBackups.2026-12-24_BeforeStillInCar`.

## 2026-12-24 (Pandu + Claude): six night events, same screen effect in the lobby, camera numbers fixed (saved Gameplay v979, Lobby v609, not published)

- **Night events (Gameplay):** one short situation per story night from night 2: fog, stranger car, lights out, inspection, a knock at the back door, a false
  call. Each has a warning, one rule and an end. Losing never gives a strike, keeping to the rule pays 25 coins. Admin panel section "NIGHT EVENT (BEFORE THE
  NEXT CUSTOMER)". Details: [NIGHT_EVENTS_HANDOFF.md](NIGHT_EVENTS_HANDOFF.md).
- **Camera numbers were wrong (Gameplay):** the screen said CAM 04 to CAM 08 while every text says CAM 03 or "camera 3". The labels are now CAM 01 to CAM 05, the
  same as the marker names `Cam01` to `Cam05`: 01 shelves / back door, 02 cashier, 03 front lot, 04 shop floor, 05 back lot.
- **Things nobody could see on camera:**
  - `PassengerShadow` (OnlyOnCamera) and `FutureFootage` used `Cam01`, which looks at the shelves. Now `Cam03`.
  - `UnregisteredCustomer` used `Cam07`, which does not exist any more. Now `Cam04`.
  - The tutorial's camera figure stood in the waiting room, out of view of every camera. Now in the front lot (`-67, 3.2, 85`).
- **"Ring the bell" (Gameplay):** the bell on the counter was removed long ago. The tutorial and the HUD now say to call the customer in the waiting room.
- **SKIP TUTORIAL on phones:** shorter text ("SKIP 0/1", "CANCEL 0/1") and a narrower button, it ran into the objective title.
- **Inspect texts:** removed two entries in `ShopDetailsShared` for things that are gone (coffee cup, office chair).
- **Lobby, screen effect:** the same tape look as Gameplay (`StarterGui.PSXScreenEffect`, `LobbyClient.ScreenEffectController` + `ScreenEffectConfig`). The old dots are gone.
  Panels are drawn above the effect, `Lighting.ColorCorrection.Brightness` is 0.05.
- **Lobby, fixes:** button fonts follow the TypeSheet again, wardrobe layout and ODDS panel on phones, the CREW button.
- **Purchases (both places):** a receipt only counts as saved when the stored data really contains that purchase ID (`PlayerDataService`).
- **Tested in Play (solo, Studio):**
  - Tutorial from start to end (the inspect, repair and verify steps were ticked off by a test script, not by hand), a winning run of three nights (ending "CLEAN BOOKS"), a losing run on the Galaxy A06 ("TAKEN"), a run on the iPhone 17 Pro
    ("STILL STANDING").
  - All six events, won and lost. The stranger car also through the real path: forced, waited for the shopper to leave, watched on CAM 03, won.
  - The three moved camera anomalies, each seen on its camera. The figure in the back seat is faint, you have to zoom in.
  - Lobby on PC, Galaxy A06 and iPhone 17 Pro: gacha, wardrobe, class, supplies, car panel, start, rejoin.
  - Data: loading broken data (481 tries in the lobby, 441 in Gameplay, no error) and 30 ProfileStore checks in Play with mock storage.
  - All scripts compile (272 Gameplay, 114 Lobby).
- **Not tested:** real phone, co-op, sounds by ear, endless mode, real DataStore saves (Studio has no API access), the phone call clue together with a night event.
- **Known, not changed:** the admin button "Skip current customer" really ends the night after the current customer. Shelves D1, D2 and D5 are hard to see on any camera.
- **State:** everything above is in Gameplay v979 and Lobby v609. Earlier parts of the night events were already in Aizu's saves v966 and v975.
- **Also in Gameplay v979:** whatever Aizu had open in the shared place (backup `BeforeStillInCar`, folder `Workspace.CarSitters`). I did not test that part.
- Backups: `ScriptBackups` / `TemplateBackups`, names starting with `2026-12-24_Before`: `NightEvents`, `SkipPhone`, `CamLabels`, `ReceiptCheck`, and in the lobby `VhsLook`,
  `WardrobePhone`, `ReceiptCheck`.

## 2026-12-24 (Aizu + Claude): new customer clue "the wrong caller", the shop has a phone (saved Gameplay v975, not published)

- **First of four new clues** the owner approved. The other three (somebody in the driver's seat, the camera shows you, feet then a face) are not built yet.
- **How it plays:** an old phone on the service counter rings while a customer waits. The caller says a name and that they are running late. If it is the
  name on the work order, the one in your shop is not that person: quarantine. From that moment the fake sits or stands dead still and only its head follows you.
- **A ringing phone proves nothing by itself.** Normal customers get calls too, always from somebody with a different first and last name.
- **Nobody loses by being busy:** a missed call is saved, a red light on the phone blinks and the message can be played (and replayed) until you decide.
- New clue `WrongCaller` (A14) in `AnomalyDefinitions`, with its line on the blackboard. Details: [PHONE_CALL_HANDOFF.md](PHONE_CALL_HANDOFF.md).
- **Admin panel:** new button "Next customer: same name on the phone". `ShiftService.ForceNextAnomaly(id)` now takes an optional clue id.
- **Tested in Play (solo, PC):** five customers in three play sessions. Matching call answered, matching call missed and played later, call that rings because the
  customer is called to the window first, "Not yet" and back to the seat (stays frozen), a call with another name (nothing happens), message gone after the
  decision, quarantine counted as correct, blackboard text fits. No errors from the game.
- **Not tested:** co-op, phones, a live server, the tutorial (blocked in code by `Training`), endless mode. Nobody has judged the sounds by ear yet.
- **Also in this save:** whatever Pandu had open in the shared place. All 269 scripts compile.
- Backup: `ScriptBackups.2026-12-24_BeforePhoneCall`.

## 2026-12-24 (Aizu + Claude): every animation checked, all are uploaded (nothing changed in the places)

- **Question:** are all new and remade animations on Roblox, with their IDs in the game? **Yes, nothing had to be uploaded.**
- **Gameplay (v966):** 723 different IDs in `Animation` objects, none empty. 720 belong to the group. The other 3 are standard Roblox clips on
  `CustomerTemplates.StandIn`. Loaded in Play on the server: 7 of ours failed once with HTTP 502 from Roblox, and all 7 downloaded fine on a retry.
- **Lobby:** 104 local clips with an `AssetId` (7 sins, showcase poses, gacha and supply keepers). Each uploaded clip matches the local one (keyframes,
  length, poses, loop, priority), and every ID is used by the game. The 2 matchmaking animations also belong to the group.
- Clips without an `AssetId` (`RBX_ANIMSAVES`, `AnimSaves`, `RBX_ASSISTANT_ANIMGEN`, `SinShowcaseBlocking`) are work files. The game does not play them.
- README: the seven sins no longer say "clips not published yet".
- **Not checked:** a live server. Players see the new animations only after the owner publishes both places.

## 2026-12-24 (Aizu + Claude): the generator chase works again (saved Gameplay v966, not published)

- **Why:** owner decision. The chase did nothing because `Lurker` is switched off since v704.
- **Only the generator calls it.** New list `AnomalyConfig.DIRECTOR.ON_CALL`: an event that is in `DISABLED` and also in `ON_CALL` never starts by itself
  and not in the angry-customer steps. It only starts through `AnomalyDirector.Force`. The admin panel can force it too. `Apparition`,
  `BackLotWatcher` and `DoorPeek` stay fully off.
- **When:** 30% the first time somebody holds "Repair generator" after it broke (`GeneratorConfig.CHASE_CHANCE`). It counts as a medium scare
  (`CHASE_BUDGET`), so it asks `ScareDirector` first. Never in the tutorial, before customer 1, during a night event or in the quiet time after a loud
  scare. If the chase can't start, the normal generator scare from v951 is still tried.
- **What happens:** about 6 s later it appears far away, roars for 2 s and runs at 13 studs/s (a player walks about 16). It grabs at 3.4 studs, can be shoved
  away, and gives up 50 s after the start.
- **Better on the way:**
  - It ran in jerks (13 down to 4 studs/s). Now it is a steady 13: the path is planned in the background and it aims further ahead.
  - The roar had no sound, and its only sound was a looping plastic footstep. Now it has `Roar` and `Step` in `Lurker.HumanoidRootPart`, copies of
    `HorrorSounds.MonsterScream2` and `Impact4`. No new audio IDs. The steps follow the attributes `RushStep` / `CreepStep`.
  - The face that grabs you is the monster that chased you (`LURKER_FIGURE`), not tonight's visitor.
- **Exception to the visitor rule:** this chase is always `Lurker`, because only that body has the run, the roar and the stumble for it.
- **Tested in Play (solo, PC):** three chases started by holding the prompt with the generator broken. Night and customer number were set by hand. One
  was followed from start to grab with the final version. 12 repairs before customer 1 and 14 during a night event (set by hand): no chase. Every footstep is
  heard. Repelled by setting the attribute: it stumbles 2.5 s and is gone.
- **Not tested:** a full night, a real shove with the tool, the exact 30%, co-op, phones, and nobody has judged the loudness by ear yet.
- **Also in this save:** Pandu's work on night events that was open in the shared place. All 266 scripts compile.
- Backup: `ScriptBackups.2026-12-24_BeforeGeneratorChase`.

## 2026-12-24 (Pandu + Claude): tape look back on the screen, without the dots (saved Gameplay v958, not published)

- **Why:** after the dots were hidden (v955, entry below) the picture looked like it had no effect at all. This adds a light tape look.
- **New in `StarterGui.PSXScreenEffect`** (both cloned from images the game already had, nothing uploaded):
  - `Grain`: the `HorrorGui.Static` image at transparency 0.7. It jumps to a random offset 12 times a second.
  - `Bezel`: the rounded tube edge of the CCTV screen, transparency 0.1.
- **`Lighting`:** `Bloom` 1.2 / 32 / 1.8 (was 1 / 24 / 2), `ColorCorrection` saturation -0.3 (was -0.15), brightness 0.05 (was 0.06).
- **Code:** `Shop.ScreenEffectConfig` and `ShopClient.ScreenEffectController` move the grain.
- **Reduce Motion:** the lobby setting now stops the grain in Gameplay. `PlayerDataConfig` in Gameplay got `ReduceMotion` (same default and range as
  the lobby). Nothing else in Gameplay reads it yet.
- **Jumpscares:** `HorrorController.hideHud` turned off every ScreenGui, so the picture went clean during a scare. It now skips `PSXScreenEffect`.
- **Tried and left out:** `BlurEffect` size 2 and 3. On low graphics quality bright paper bleeds into its own text (Employee Rules sheet).
- **Tested in Play:** grain moves (34 steps in 3 s), stops and starts again with the setting, effect stays on through the Face scare, chalkboard and
  Employee Rules readable, final look on PC and Galaxy A06 simulator. iPhone 17 Pro was checked with an earlier, slightly different mix. The camera
  screen was only checked for its look (UI and grade switched on by hand). No new errors.
- **Not tested:** a real phone (look and frame rate), the endings, Reduce Motion carried over by a real teleport from the lobby.
- **Lobby:** still has the old dots. Not changed.
- **Backup:** `TemplateBackups` and `ScriptBackups`, folder `2026-12-24_BeforeVhsLook`.

## 2026-12-24 (Pandu + Claude): softer screen effect, no more dots over the picture (saved Gameplay v955, not published)

- **Report:** the VHS effect during a shift is too much. We compared it with four Chilla's Art games on YouTube (The Closing Shift, The Convenience
  Store, Stigmatized Property, Night Security). None of them has a dot or line pattern in normal play. Their look comes from a slightly soft
  picture, dark screen edges, glowing lamps, faded colours and a little colour bleed.
- **Ours was one image:** `StarterGui.PSXScreenEffect.DitherOverlay`, hard dots over the whole screen at transparency 0.15.
- **Changed:**
  - `DitherOverlay` is hidden (`Visible = false`), not deleted.
  - New `VignetteX` and `VignetteY` in `PSXScreenEffect`: two frames with a gradient that darken the edges, under the HUD.
  - `PSXScreenEffect.ScreenInsets` is `None`, so the dark edges reach the real screen edge on phones with a notch.
  - `Lighting.ColorCorrection.Brightness` 0 to 0.06. The dots also made black areas greyer, this keeps the workshop as bright as before.
- **Measured** on the same workshop view: difference between neighbouring pixels 8.3 to 1.7, average brightness 40 to 42 (of 255).
- **Side effect:** outside at night the fence and the trees can be seen now. The dots used to hide them.
- **Tested in Play:** PC, Galaxy A06 and iPhone 17 Pro simulators, inside and outside. The camera screen was only checked for its look (UI and
  grade switched on by hand). No new errors.
- **Not tested:** a real phone, the endings.
- **Tried and left out:** a `BlurEffect` of size 2. It is hardly visible and makes small parts harder to inspect. Roblox has no colour bleed effect.
- **Lobby:** still has the old dots (same image, 0.15). Not changed.
- **Backup:** `TemplateBackups.2026-12-24_BeforeSoftScreen` (PSXScreenEffect, ColorCorrection).

## 2026-12-24 (Pandu + Claude): volume settings work in a shift, MENU button back on phones (saved Gameplay v955, not published)

- **Volume settings (bug):** the three volume sliders in the lobby Settings (Ambience, Sound Effects, Interface & Scenes) were saved, but no Gameplay
  script read them. They now work during a shift, with the same formula as the lobby (value / default), so the default sound is unchanged.
  - New `ShopClient.SoundMix` and `ReplicatedStorage.Shop.SoundMixConfig`. `SoundService` has three parent groups: `AmbienceBus`, `EffectsBus`,
    `InterfaceBus`. The old seven groups sit under them. 115 sounds without a group got one.
  - Rules for new sounds: [CLEANING_AUDIO_HANDOFF.md](CLEANING_AUDIO_HANDOFF.md), "Volume settings".
  - `PlayerDataConfig` (Gameplay) knows `UiVolume` now, like the lobby one.
- **MENU and PLAYERS buttons on phones (bug):** `MainHUD.TopRight.Buttons.MenuButton` was switched off in Studio and no script turned it on, so phone
  players couldn't open the pause menu: no Leave Shift, Night Notice, Controls or Case Files. PLAYERS didn't show in the phone simulator either.
  Both now show whenever `InputHint.IsTouch()` is true. PC is unchanged.
- **Keyboard keys on touch:** gone from the dialogue choices, the Controls list (own touch list, `COPY.Menu.ControlsTouch`), the crew list, the restock
  panel and the build mode buttons.
- **Controls list on PC:** added Tool wheel `Q`, items `5 - 9` and cursor `ALT`. The CCTV row is gone, because the prompt at the desk shows its own key.
- Long dialogue answers have 6 px of space above and below.
- **Tested in Play:** PC and Galaxy A06 simulator. Menu, Controls, the Leave Shift question, crew list and a dialogue answer by tap. Volumes at
  0, 0.2, 0.25, 0.4 and 1. A Face scare still turns the background down and back up while the setting stays put. No new errors.
- **Not tested:** by ear, a real phone, co-op, build mode (it is switched off), and a changed value carried over from the lobby by teleport.
- **Still open:** Reduce Motion from the lobby only stops the screen grain in Gameplay (entry above). The pause menu has no volume sliders of its own. `CameraSensitivity` is saved,
  but it has no row in the lobby and nothing reads it.
- Backups: `ScriptBackups.2026-12-24_BeforeSettings`, `TemplateBackups.2026-12-24_BeforeSettings`.

## 2026-12-24 (Pandu + Claude): plan for night events (docs only, nothing built)

- **New document:** [NIGHT_EVENTS_PLAN.md](NIGHT_EVENTS_PLAN.md). From night 2 on, one short event per night with a warning, one simple rule and an end.
- **Four ideas:** the fog, the stranger car, lights out ("The Quiet Minute" from the jumpscare plan) and the inspection. Recommended first: the fog
  and the stranger car.
- It also lists what the game already has for this, eight things to solve first, and four decisions for the owner.
- **Waiting for the owner's pick.** No script or instance in Studio was changed.

## 2026-12-24 (Pandu + Claude): both places saved: Gameplay v951, Lobby v601 (not published)

- **Everything from 2026-12-24 is now saved**, also the entries below that still say "not saved": the winning run and mouse fix, the guests with their
  dances, songs and badges, the Achievements screen, the player profile, the Night Owl car and the four small fixes.
- **Checked before saving:** all scripts compile (Gameplay 229, Lobby 82), no test scripts left, `ServerStorage.AssetReview` is empty.
- `PlayerDataConfig` still differs between the places. That is known: [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md).

## 2026-12-24 (Pandu + Claude): four small fixes (saved Gameplay v951, Lobby v601, not published)

- **The car customer comes sooner.** The next car waited until the last shopper had driven away. Now it only waits until the shopper has finished at the
  counter (`RetailCustomerService.WaitUntilEmpty` skips shoppers with `Leaving`). Same test before and after: 19 s of waiting is now 1 s. The rule "a
  service car or a shopper at the counter, never both" still holds.
- **The generator scare works again.** `Lurker` is switched off, so its chase did nothing and used up that generator's one scare. Now the normal generator
  scare plays instead (`GeneratorService.onHoldBegan`). The chance per broken generator goes from 35% to 65%, still limited by `ScareDirector`. `Lurker`
  stays off. If the team turns it back on, the chase returns by itself.
- **Slot text (lobby):** "Pick up to N items" now shows the player's real number (3, 4 or 5). `ItemConfig` is identical in both places.
- **No keyboard keys on phones:** `[Q]`, `[F]`, `[J]`, `[K]`, `[V]` and the item numbers are hidden on touch, the ALT hint does not show, and the tutorial says
  "Tap TOOLS, pick the gauge". On PC nothing changes. How it works: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md), "Keys on touch".
- **Tested in Play:** shopper and service car in one night (closest 83 studs, no overlap), 19 generator repairs with the E key, with the night's scare
  limit lifted for the test (the old chase roll now asks for a scare 8 out of 8 times), the hints on the Galaxy A06 simulator, switching phone/PC four times, the lobby inventory with 4 slots.
- **Not tested:** a real phone, a live server, co-op, the lobby panel opened with 3 or 5 slots (only the text was checked).
- Backups: `ScriptBackups.2026-12-24_BeforeSmallFixes` (both places) and `TemplateBackups.2026-12-24_MainHUD_BeforeSmallFixes`.

## 2026-12-24 (Pandu + Claude): every guest has their own song (Gameplay, not saved, not published)

- **Songs from the Roblox audio store:** MrBeast has the official "MrBeast Theme Song (CG5 Remix)". Bang Windah has "Pargoy Cenat Cenut", IShowSpeed
  "¡SIUUU!" and Banana Cat "Hapi Cat". The last three replace the songs Pandu picked, which are not in the store.
- **Where:** `ServerStorage.NpcCharacters.Guest_*.HumanoidRootPart.PartyMusic` (song, volume, loop range). No script changed.
- **Tested in Play (stand-ins):** all four play while dancing, stop when talked to, play in the finale, and repeat in time.
- **Not tested:** nobody has listened to them or checked the lyrics yet. Also a real customer with the new songs, a phone, a live server.
- Ids, loop ranges and how to change a song: [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md), "Songs". Checks:
  [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), "Guest songs".
- Backup: `ScriptBackups.2026-12-24_BeforeGuestMusic`.

## 2026-12-24 (Pandu + Claude): badges for IShowSpeed and Banana Cat (both places not saved, not published)

- **New badges (free, approved by Pandu, live on Roblox):** Met IShowSpeed `1496229862745500` and Met Banana Cat `153171553881511`. The icons are our own
  screenshots (`art/gamepass/badge_met_*.png`).
- **Gameplay:** the ids are in `ShopSystem.GuestConfig`. Meeting the guest gives the badge and the notice "Achievement unlocked: you met ...!".
- **Lobby:** two new lines in `ReplicatedStorage.AchievementConfig`, so the Awards screen and the profile show 9 achievements.
- **Profile medals are smaller:** 48 instead of 58, 5 per row, because 9 did not fit. Room for 10: [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md), "Medals".
- **Tested in Play:** both badges awarded by the game code (finale on stand-ins); Awards and profile on PC and Galaxy A06 size.
- **Not tested:** a badge from a live server, a real phone.
- The badges only reach players after both places are published.
- Backup: `ScriptBackups.2026-12-24_BeforeGuestBadges` (both places).

## 2026-12-24 (Pandu + Claude): two more dancing guests, IShowSpeed and Banana Cat (Gameplay, not saved, not published)

- **New guests:** `Speed` (IShowSpeed) and `BananaCat` (Banana Cat), from models the owner supplied. Each has its own dance, idle, walk, lines and radio text.
  Like the other guests they are not anomalies. Ids, tests and the rights note: [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md).
- **Banana Cat is small** (4.5 studs), so it has its own waddle and sits on the bench with its legs out.
- **Where:** `NpcCharacters.Guest_Speed` and `Guest_BananaCat`, `ShopSystem.GuestConfig`, and in `NpcMotionAuthoring`: `DanceSpec`, `NpcMotionSpec`,
  `BuildNpcMotion.Sit` and the new module `SitMotion`.
- **No badges yet** at this point (`Badge = 0`). They came later the same day, see the entry above.
- **Tested in Play:** both arrive, dance, talk, sit and do the finale (on stand-ins). Banana Cat also drove into the bay and walked to the waiting room.
- **Not tested:** the finale after a real release, IShowSpeed driving into the bay, co-op, Endless, phones, a live server.
- Assets inspected: [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), "Guest characters".
- Backups: `ScriptBackups.2026-12-24_BeforeGuestSpeed` and `2026-12-24_BeforeGuestBananaCat`.

## 2026-12-24 (Pandu + Claude): new design for the player profile (lobby, not saved, not published)

- **Why:** Pandu did not like the first design. The new one is based on references from Dribbble and YouTube, named in the handoff.
- **New look:** the player's character in 3D in the middle (drag to turn), a glow in their class colour, level and achievement medals on the left, a ring
  with the share of right calls and seven stats on the right. Details: [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md).
- **Where:** `StarterGui.ProfileScreen`, `LobbyClient.ProfileScreen`, new `LobbyClient.AvatarStage`, `NamePlate.Accent`, `ReplicatedStorage.ProfileConfig`.
  Saved data did not change.
- **New image:** glow `128011698655271`, drawn by us.
- **Tested in Play:** PC and Galaxy A06 size: open, close, drag, medals, long names, big numbers, two class colours, a player without a character.
- **Not tested:** another player's profile (needs two players), a real phone, a gamepad, a live server.
- Backup: `ScriptBackups.2026-12-24_BeforeProfileV2` (lobby).

## 2026-12-24 (Pandu + Claude): player profile in the lobby, Night Owl is a sports car now (both places not saved, not published)

- **Profile:** click a name in the CREW list to see that player's stats, level and achievements. How it works and how to add a stat:
  [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md).
- **New saved data (both places):** `Calls` with right and wrong calls. Everybody starts at 0.
- **Night Owl pass:** the host's van becomes a blue sports car with gold rims and a NIGHT OWL plate, in the lobby and in the Gameplay arrival. It was only
  a paint job before. The attribute `NightOwlPaint` is gone. Details: [GAME_PASSES_HANDOFF.md](GAME_PASSES_HANDOFF.md), "Night Owl car".
- **Asset:** the car is our group's own upload `85429185513685`, inspected: [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md).
- **Tested in Play:** profile on PC and Galaxy A06 size; car in the lobby (host, leave, pass on and off) and in the arrival with and without the pass;
  the call counter in all four cases.
- **Not tested:** two players (another player's profile, a host with the pass and a crew without it), a real phone, a gamepad, a live server.
- **Open:** the text of the Night Owl pass on the Roblox site may still describe the paint job. Changing it needs the owner's yes.
- Backup: `ScriptBackups.2026-12-24_BeforeProfile` (both places).

## 2026-12-24 (Pandu + Claude): guests are Bang Windah and MrBeast now, with their own bodies (both places not saved, not published)

- **Owner decision (Pandu):** use the two supplied character models and the real names. The likeness, copyright and moderation risk is known and accepted
  by the owner. Reason, ids and how to go back: [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md).
- **Gameplay:** new bodies in `NpcCharacters.Guest_Streamer` and `Guest_BigSpender`, re-rigged to our bones. Dance, idle and walk clips rebuilt for them and
  uploaded. New names in `GuestConfig`.
- **Badges (already live on Roblox):** renamed to "Met Bang Windah" and "Met MrBeast", with new icons. Same ids.
- **Lobby:** `AchievementConfig` has the new names and icons.
- **Tested in Play:** both guests as customers, dance, talk, names; `Streamer` also parking, sitting and dancing inside. Both badges were really awarded.
  The lobby screen on PC.
- **Good to know:** a Play test in Studio gives the real badge to the account that is logged in.
- **Not tested:** the finale after a real release, `BigSpender` waiting inside, a quarantined guest, Endless, co-op, phones, a live server.
- Backup: `ScriptBackups.2026-12-24_BeforeGuestModels` (Gameplay).

## 2026-12-24 (Pandu + Claude): Achievements screen in the lobby, two guest badges (both places not saved, not published)

- **Two new free badges** (owner's yes): "Met Bang Nitro" `2041460329136668` and "Met Mister Jackpot" `319555524931412`. Both are enabled, and
  their ids are in `GuestConfig` (Gameplay).
- **New in the lobby:** an **Awards** button in the bottom bar opens the **Achievements** screen: 7 cards (2 guests, 5 endings), a count and a
  progress bar. A locked card shows "? ? ?" and a hint. Details and how to add one: [ACHIEVEMENTS_HANDOFF.md](ACHIEVEMENTS_HANDOFF.md).
- **No change to saved data:** the screen reads the `Endings` attribute and the player's Roblox badges.
- **Changed in the lobby:** the bar and its smoke strips are 108 px wider. Quick Play, Find a Car and Rejoin moved one place to the right.
- **Tested in Play:** PC and Galaxy A06 size, open and close, respawn, badges that fail to load, endings that unlock while the screen is open.
- **Not tested:** a guest badge awarded by a live server, a real phone, a gamepad.
- Backup in the lobby: `ScriptBackups.2026-12-24_BeforeAchievements`.

## 2026-12-24 (Pandu + Claude): guest party: new dances, music, confetti, achievement notice (not saved, not published)

- **Guests are no longer silent.** Both dances are uploaded and set, so **guests show up for players as soon as this place is published**
  (60% of story nights, 12% per Endless customer).
- **New dances** (12 s, 120 BPM, our own key poses): `LiveShow` for Bang Nitro, `Jackpot` for Mister Jackpot. They replace `Chop` and `Straddle`.
- **Party:** music while a guest dances outside and in the finale. The finale is now 8 s (was 5) and has confetti.
- **Achievement:** every player within 45 studs of a dancing guest gets a notice, not only the one who talks. The badges were
  made later the same day, see the entry above.
- **Not installed at this point:** two character models the owner supplied (installed later the same day, see above). Details, tests and open points:
  [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md).
- **Not tested:** the badge award, the finale after a real release, a quarantined guest, Endless, co-op, phones.
- Backup: `ScriptBackups.2026-12-24_BeforeGuestParty`.

## 2026-12-24 (Pandu + Claude): full winning run, mouse fix on the shift report, dancing guests (not saved, not published)

- **Winning run on Gameplay v928, story Easy:** nights 1 to 3 cleared (3/3, 3/3, 4/4 customers), 0 strikes, ending OFF AIR. A test bot did the
  talking, the repairs and the decisions, so the repair minigames were not played by hand.
- **Fixed: the mouse stayed locked on the shift report**, so NEXT NIGHT could not be clicked. Seen on nights 1 and 2. The first person
  cursor now shows whenever a menu needs the mouse (`FirstPersonCameraController`). Tested with the fix: the mouse moves, the click starts night 2,
  and the camera locks the mouse again. Why the engine ignored the Modal button there is not known.
- **New: special guests** who drive in, dance and are not anomalies (idea from the staff thread "event2 unik untuk bengkel"). Details, tests
  and what is missing: [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md). Silent until the dances are uploaded.
- **Admin:** new button "Next customer is a dancing guest". It voids the leaderboards. `LeaderboardConfig` changed in **both places**.
- **Found, not changed (Aizu):** two rat textures do not load: `74417256119607` (ScareRatFace) and `87673577538445` (ScareRat).
- **Not tested:** Medium and Hard, co-op, phones, the endings TAKEN, STILL STANDING and CLEAN BOOKS, saving to the leaderboards.
- Backup in both places: `ScriptBackups.2026-12-24_BeforeGuests`.

## 2026-12-24 (Aizu + Claude): louder rat, new motion for every monster, terminal look for the whole Gameplay UI (saved Gameplay v928, not published)

- **Rat:** the bin rat is 50% on every bag you throw in (the first one was always sure before). The bang is much louder and has more
  layers, with a stronger shake. `ScareConfig.RAT`, `ScareService.Bin`, `ScareController`. Tested with a forced rat. Not tested: the 50% in a
  real shift, phones, co-op.
- **Monsters:** all 21 scare figures have new idle, stalk, walk, run, hit and jumpscare clips. `Lurker` and `BackLotMonster` too, although
  both are switched off. Details and tests: [MONSTER_MOTION_HANDOFF.md](MONSTER_MOTION_HANDOFF.md).
- **UI:** all 25 Gameplay screens now look like an old security monitor (owner decision, from screenshots). The lobby is unchanged. Details, phone rules
  and tests: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md).
- **Fixed on the way:** service order lines for jobs without a tire ("Replace  tire"), cut-off tire names, piled-up repair screen on small phones, tiny
  laptop text on phones, talk box under the camera map, film bars that stopped beside the notch.
- **Found, not changed:** the generator chase does nothing, because `Lurker` is off since v704.
- Backups: `ScriptBackups.2026-12-23_BeforeLoudRat`, `2026-12-24_BeforeMonsterMotion`, `2026-12-24_BeforeLurkerMotion`, `2026-12-24_BeforeTerminalUI`.

## 2026-12-23 (Aizu + Claude): night 1 has only a small chance to be scary (saved Gameplay v907, not published)

- **Why:** owner decision, after scares could start with the first customer (v906).
- **Numbers:** `ScareConfig.FIRST_NIGHT`, story night 1 on every difficulty:
  - `LOUD_CHANCE` 0.15: chance that the night has a loud scare at all (later nights always allow one).
  - `COUNT`: medium 0 to 1 (later 3 to 4), quiet 2 to 4 (later 8 to 12).
  - `EVENT_CHANCE` 0.4: random events and camera figures start 40% as often.
- **Not changed:** clues of the anomaly customer (wrong plate, strange dialogue and so on), the rat, the scare after a wrong release, the
  lockdown. Endless mode has no soft night.
- **Where:** `ScareDirector` (`newBook`, `FirstNight`), `AnomalyDirector.Trigger`.
- **Tested in Play:** 200 simulated nights each: loud possible on 31 of 200 first nights, 200 of 200 on nights 2 and 3. Random events 105
  against 263 of 400. Clues 31 against 33 of 60. No script errors.
- **Not tested:** a full night 1, co-op, phones.
- Backup: `ScriptBackups.2026-12-23_BeforeSoftFirstNight`.

## 2026-12-23 (Aizu + Claude): scares and anomalies can start with the first customer (saved Gameplay v906, not published)

- **Why:** owner decision: make it random. The calm first customer meant no loud camera scare on nights where customer 1 is the anomaly.
- **Scares:** `ScareConfig.MIN_CUSTOMER` is 1 for Medium and Loud (was 2). Before customer 1 and in the tutorial it stays calm.
- **Anomalies:** `AnomalyConfig.DIRECTOR.CALM_FIRST_CUSTOMER = false` switches off every `MinCustomer` (ceiling drip, power failure, false
  alarm, dead feed, laptop voice). Set it to true to get the old night 1 back.
- **Which loud scare:** `ScareDirector` picks the door ram or the lunge / camera stare at random each night. They used to take turns.
- Figures and neck scares still need an anomaly customer (v905).
- **Tested in Play:** 60 simulated nights (ram 28, lunge 32), loud and medium allowed at customer 1, blocked in the tutorial and before
  customer 1, all night 1 anomalies possible at customer 1, no figures with a normal customer 1. No script errors.
- **Not tested:** a full night, co-op, phones, how scary the first minutes feel for a new player.
- Backup: `ScriptBackups.2026-12-23_BeforeRandomFirstCustomer`.

## 2026-12-23 (Aizu + Claude): camera figures and neck scares only with an anomaly customer (saved Gameplay v905, not published)

- **Why:** they could happen while a normal customer was there, so a player could hold the wrong car. Owner decision.
- **Camera figures:** `UnknownFigure` (the stare, the run, closer every time), `BehindYou`, `CameraFace`, `DeadFeed`, `UnregisteredCustomer`,
  `InvisibleShopper` and `FuturePurchase` have `Requires.AnomalyPresent`. The door ram checks the same.
- **What counts:** the car customer is an anomaly and nobody has decided about the car yet. With no car there, an anomaly shopper in the
  shop counts. A figure that is still on a camera when a normal customer arrives is removed.
- **Neck scares:** only the anomaly itself does them (`NpcScareShared.ANOMALY_ONLY`). This replaces the rule of 2026-12-15.
- **Report:** what the figures leave behind is now listed under that customer, not under "not tied to any customer".
- **Found on the way:** a moved tool and a moved piece of equipment stay active for 10 minutes and filled both event slots
  (`MAX_SUBTLE`), so nothing else could start. Figures now ignore events of `LASTING_SECONDS` (300) or more. Other events still
  have the old limit.
- **Where:** `AnomalyDirector` (`AnomalyPresent`, `IsAnomaly`, `SetCustomerIndex`, `countActive`), both catalogs, `DoorRamService`,
  `NpcScareService`, `NpcScareShared`, `AnomalyConfig`.
- **Tested in Play:** the rule with simulated customers (0 figures in 570 camera checks without an anomaly, 223 in 390 with one), neck
  scares and ram the same way, and one real shift: none with an empty shop or normal shoppers, one 21 s after the anomaly car came.
- **Not tested:** a normal car customer in a real shift (only simulated), a full night, co-op, phones.
- **Still random:** scares in the room that show a figure (door, box, bin, window, watcher, three blinks, endings).
- **Side effect:** loud scares start from customer 2. If the anomaly is customer 1, that night has no door ram and the stare ends quietly.
- Backup: `ScriptBackups.2026-12-23_BeforeAnomalyFigures`.

## 2026-12-23 (Aizu + Claude): camera stare: no more zaps, much faster run, face right at the screen (saved Gameplay v903, not published)

- **Why:** the owner said the zap repeated too often and sounded bad, the run was not fast enough and the face not close enough.
- **Sound:** the picture jumps are static and a low hit only. The electric sound plays once, when the camera dies: a metal and glass
  smash with a slow, deep crackle (new `ScareSounds.LensSmash` and `LensBurnout`). `HorrorSounds.FeedCut` is now 0.3 s of static.
  The generator power cut keeps its zap, the owner approved that one.
- **Run:** 42 studs per second (was 24), about 1.7 s from the first step to the hit (was about 3.3 s).
- **Face:** every figure in `AnomalyCctv.Monsters` now stores where its face is (attributes `Face`, `FaceBone`, `FaceTall`, `FaceClear`,
  `FaceLight`). The jumpscare centers that point, turns it straight to the player and keeps pushing in until it fills the screen. The
  old way used the Head bone and one fixed distance, so tall figures clipped and Pocong or Tuyul showed only their forehead. The face
  on the camera picture uses the same.
- **Glitch effect:** its grey filter made dark faces black. It is now a short burst at the impact, then the face stays clear.
- **Where:** `ScareStage` (`FaceAt`, `FaceGap`), `RunnerController`, `LensController`, `ScareConfig.RUNNER`, `LENS` and `STAGE`.
- **Tested in Play (solo):** pictures of the run's face with all 21 figures, the full scene twice (Killer_08), the stare without a run
  (KuntilanakMerah), clean-up. Loudness: steps 32% to about 65%, the hit peaks at 89 to 93%. No script errors.
- **Not tested:** phones, co-op, a full night, the random 55% roll. Tikbalang was moved a bit further back after its last picture. Sounds
  were chosen by description and measurement, the owner has not heard them yet.
- Backup: `ScriptBackups.2026-12-23_BeforeChaseFast`.

## 2026-12-23 (Pandu + Claude): full run tested on Easy, ending car fixed (saved Gameplay v904, not published)

**Tested in Studio Play, solo, Easy, with a bot that pressed the real prompts, dialogue and buttons.** The repair itself was
skipped: the order was set to Verified by script.

- **Win run:** nights 1 to 3 cleared, 10 cars, all calls right, NEXT NIGHT button, 4 lockdowns, radio switched off after Dispatch
  said the player's name: ending OFF AIR. This run was on the build before v855.
- **Strike-out:** two normal cars held on night 1: NIGHT 1 LOST, "too many wrong calls", failed nights 1/3. The tutorial skip
  with K also works. Same older build.
- **Quota miss (v897):** closing time forced with `ShiftDebug` "Close" and 0 served: "QUOTA MISSED 0/3" on nights 1 and 2, light and
  sky damage named in the report.
- **Bad ending (v897):** anomaly released on night 3: IT GOT OUT, ending 3 of 5, failed nights 3/3.
- An anomaly that locks the till (Silent Payment) can't be released, only held. That is how it was built.

**Bug fixed:** in the IT GOT OUT scene the released car never appeared. The scene looked for a template called "Navy Saloon" (the
display name). The log entry now also keeps `Template`, and `EndingSequenceService` uses it. Played again with a Navy Saloon: the
car is created and there is no warning. The car was confirmed by script, not seen in a picture.
- Changed: `ShiftService` (`settle`), `EndingSequenceService` (`spawnCar`).
- Backup: `ScriptBackups.2026-12-23_BeforeEndingCarTemplate`.

**For Aizu:** in one Play session the textures of `Shop.ScareRat` and `Shop.ScareRatFace` (`87673577538445`, `74417256119607`)
failed to load with "No asset content representation found". They did not fail in the next session. Please check them.

- **Not tested:** the real repair minigames in a full run, a win on v897, Medium, Hard, co-op, phones, the TAKEN, STILL STANDING
  and CLEAN BOOKS endings, saving of leaderboards and badges (Studio has no DataStore access).

## 2026-12-23 (Aizu + Claude): camera stare gets new sounds and a run-at-you ending (saved Gameplay v897, not published)

- **Why:** the owner said the sound when the figure jumps closer was like a toy gun, and asked for an ending where it runs in from
  far away with loud footsteps after the camera breaks.
- **Cause of the bad sound:** `HorrorSounds.Cut` is a cartoon "Power Down, losing a life" effect. The jumps now use radio static, an
  electric zap and a low hit, stronger each time, over a static bed that grows. The camera dies with static, a zap and a breaker
  clunk. All files were already in the game.
- **New ending ("chase"):** the camera dies, the laptop closes by itself, silence. Then heavy steps start at the far end of the
  garage and get louder. The office door slams open, the view snaps to it, it sprints in and screams in the player's face. Black,
  and it is gone.
- It happens on 55% of the loud endings (`LENS.CHASE.CHANCE`), so still at most once a night. Never during the lockdown.
- **Where:** new `ShopClient.RunnerController` (the run) and `ShopClient.ScareStage` (helpers shared with `LensController`), numbers in
  `ScareConfig.RUNNER`, `LENS.CHASE` and `STAGE`, route and door in `AnomalyDirector`. New sounds `ScareSounds.FeedStatic` and
  `HorrorSounds.FeedCut` (the CCTV pop-up kind uses it too).
- **Admin panel:** Jumpscare, "Cctv Chase". "Cctv Stare" plays the scene without the run.
- **Tested in Play (solo):** a killer, a ghost and a floating head, door closed and open, a player who walks out into the garage, dying
  during the run, switching away in time, the stare without a run, clean-up. Loudness: steps grow from 37% to about 60%, the hit peaks
  at 87%. No script errors.
- **Not tested:** the random 55% roll, phones, co-op, a full night. The owner has not heard it yet.
- **The repeating wind the owner heard** is the shop's own ambience loop (`SoundService`, "Interior Wind", 36 s). It starts again on
  every Play, and every scare fades it out and back in. Not changed.
- **Left as it is:** the three blinks and the "closer" blackout still use `Cut`.
- Backup: `ScriptBackups.2026-12-23_BeforeLensChase`.

## 2026-12-23 (Aizu + Claude): the camera stare rebuilt as an anomaly scene (saved Gameplay v893, not published)

- **Why:** the owner found the old camera face cheap: it only popped up. The new recipe is cause, warning, way out, real place,
  result, and only an anomaly can start one.
- **Now:** a figure stands far away on a camera with its back to you. Keep watching (3.2 s) and it turns its head to the
  camera. The picture breaks up and it walks closer. Then the view is empty, a hand covers the lens, slides off, and its face
  is right there. It screams and hits the camera, and that camera shows NO SIGNAL for 45 s.
- **Way out:** switch camera or close the monitor before the hand. It is gone when you come back.
- If the night's loud scare is already used, the ending is quiet: hand and face, no scream.
- **Where:** new `ShopClient.LensController`, numbers in `ScareConfig.LENS`, server part in `AnomalyDirector`. Details:
  [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md), "Camera stare".
- **Changed on the way:** the figure spots of every camera (old ones were out of view after the cameras moved), and
  `CameraFace` lost its "Lens" variant; only "Doorway" is left.
- **Admin panel:** Jumpscare, "Cctv Stare" now plays this scene on the camera you are watching.
- **Tested in Play (solo):** loud and quiet ending, all five cameras, a figure without hands, switching away in time, camera
  recovery, clean-up, loudness (scream peaks at 56 to 85% of the maximum). No script errors.
- **Not tested:** phones, co-op, a full night. The owner has not played it yet.
- **Next, if the owner likes it:** the same recipe for the box, door, generator and under the car.
- Backup: `ScriptBackups.2026-12-23_BeforeLensStare`.

## 2026-12-23 (Aizu + Claude): new power cut sound (saved Gameplay v885, not published)

- **Why:** the owner heard a failing car engine. The old file really was "Car startup fail", a placeholder, and every blackout
  used it.
- **Now:** a short electric zap, a heavy breaker clunk, then an electric hum that sinks to silence. Used in the door ram and in
  every normal blackout.
- **Where:** new `ShopClient.PowerCutController`, numbers in `ScareConfig.POWER_CUT`, sounds `PowerZap`, `PowerClunk`, `PowerHum`
  in `Shop.ScareSounds`. `GeneratorService` no longer plays `FailSound`; that Sound is still on the generator, unused.
- In the ram, the scream and footsteps come about 1 s later so the power cut can be heard.
- **Tested in Play (solo):** a normal blackout and a full ram, measured on the PC's output; no errors.
- **Not tested:** phones, co-op.
- **Open:** the warning before a generator jumpscare (`HorrorCues.GenSputter`) still uses the old car sound.
- Backup: `ScriptBackups.2026-12-23_BeforePowerCut`.

## 2026-12-23 (Aizu + Claude): door ram much louder (saved Gameplay v883, not published)

Owner after hearing it: "good but make it more loud, really loud, and scary".

- **Why it was quiet:** the shared `Horror` channel has a compressor that pushes loud peaks down, the bang faded with distance,
  and the two metal hits start with 0.45 s of silence, so the heavy part came after the hit.
- **Now:** the ram has its own channel, `SoundService.Slam`. Each bang is built from 3 to 6 sounds that land together. All
  sounds were already in the game.
- **Loudness of the three bangs, share of the maximum:** 6 / 9 / 11% before, 59 / 68 / 97% now (measured on the PC's output).
- **New:** a scream during the sprint, a rising sound that ends exactly on the last hit, a scream from the open door in the
  dark, heavier footsteps, a harder knock on the office door.
- **Fixed:** the power cut had no sound, because the `Mechanical` channel is muted during the ram.
- **Tested in Play (solo):** three full runs with a monster and a ghost voice, measured; channels back to normal; no errors.
- **Not tested:** phone speakers, co-op, how it sounds inside the shop when you are not at the laptop.
- Backup: `ScriptBackups.2026-12-23_BeforeLouderRam`.

## 2026-12-23 (Aizu + Claude): jumpscare package one, door ram on the cameras, rat at the trash (saved Gameplay v881, not published)

Details, rules and test commands: [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md).

**New scares**
- **Door ram:** while you watch the cameras, tonight's visitor walks into the back lot, stares, sprints and hits the back door
  three times. The last bang throws the door open and the power goes out. Then something runs through the dark to the office.
- **Rat:** throwing out trash can wake a rat that leaps at your face. Later, rats can also run out from under a bag.
- **One step too many**, **Three blinks** and **Closer every time you check**, from the plan.

**How scares work now**
- One visitor per night: every scare that night uses the same figure.
- A limit per night: many quiet scares, a few medium ones, one loud one, then 90 s of calm.
- Four endings (lunge, nothing, too late, just stands there), never the same twice in a row.

**Repairs on the way**
- All 21 figures plus `Lurker` and `BackLotMonster` had frozen hips. New clips uploaded, 13 of them also got a stalk walk.
- Lamp tubes kept glowing during a power cut; they go dark now.
- Krasue and Manananggal hover in standing scares instead of lying on the floor.

- **Tested in Play (solo):** every scare and ending above, by picture or log; the tutorial blocks them; cleanup; no script errors.
- **Not tested:** how it **sounds** (nobody has listened yet), co-op, phones, a full night, Endless, the last night of Hard.
- Backup: `ScriptBackups.2026-12-23_BeforeScarePackage1`.

## 2026-12-23 (Aizu + Claude): new NPC walk and idle, rolling flat tyre, jumpscare plan (saved Gameplay v865, not published)

**Walk and idle** (details: [NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md))
- All 28 characters, the mechanic, security and the van owner have a new walk and idle, made by our own generator with a
  style per person (relaxed, brisk, upright, tired, soft, heavy). Uploaded to the group and connected.
- Found on the way: the hips of the old clips never moved in the game, because the hips pose was saved in the wrong place.
  That caused much of the stiffness. The run clip is repaired too.
- Phone, texting, talking and similar acts now move only the upper body, so the feet stay on the floor.
- Walking is a little slower: customers 5 to 7 studs/s (was 6.5 to 8), staff 4.4 to 6.5 (was 5.5 to 6.5).
- The skeleton of `Character_Male_38` had four wrong leg bones; repaired.
- Walk and idle now load as soon as a character appears.

**Flat tyre** (details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md))
- The flat wheel rolls with the other wheels. The rubber stays squashed at the ground while the rim and tread turn through it.
- New tyre model with a real sag, bulging sides and thin tread grooves. A removed flat keeps its shape.

**Jumpscares:** ideas and a build order are in [JUMPSCARE_PLAN.md](JUMPSCARE_PLAN.md). Nothing from it is built.

- **Tested in Play (solo):** 9 characters and staff walking on the road and standing (planted foot stays on the floor), a
  shopper coming in to the counter, the tutorial customer driving in on the flat, getting out, walking and waiting, the
  phone act, sitting, taking the flat off and fitting a new wheel by script, and the Neck and Turn scares on the new idle. No
  new console errors. Tyre bending costs about 0.06 ms per frame on the dev PC.
- **Not tested:** the nut minigame on the new flat, a towed car with a flat, the flat on every car model, staff hired in a
  real shift, a full night, phones, co-op.
- Backups: `ScriptBackups.2026-12-23_BeforeNewWalkIdle` (old animation IDs in the `Ids_*` values) and
  `ScriptBackups.2026-12-23_BeforeFlatTire`.

## 2026-12-23 (Aizu + Claude): doors, driver pose, natural NPC motion and natural driving (saved Gameplay v855, not published)

Owner's three bugs, checked in the place before the change (none was fixed yet), plus smoother NPCs and cars.

**The three bugs**
- **Double door opened two ways:** each leaf picked its own side. `DoorService` now picks one `door.Side` per door
  (`DoorConfig.SIDE_LOCK`), so both leaves swing the same way.
- **Feet under the car / driver on the wrong side / hands in the air:** every car template now has three attachments under
  `Root`: `DriverWheel`, `DriverCushion`, `DriverFloor`. The driver sits at the real wheel, and the client bends arms and
  legs with IK (`Shop.DriverPose`, `ShopClient.DriverPoseController`): both hands hold the wheel and turn with it, feet stay
  on the floor inside the car.

**NPC motion** (details: [NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md))
- New `ShopClient.NpcLifeController`: lean, head leading into turns, glances at the player, breathing, and blended getting
  in / out / sitting / standing. NPCs turn before they walk and follow a rounded path.
- NPCs no longer walk through a parked flat-tyre or shopper car (new `WalkBlock` part in the 10 non-physics templates).

**Cars** (details: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md))
- All cars and trucks drive one planned curve (`PhysicsVehicle.CarPath`) that is checked against walls first. Bay: pull
  forward, then reverse in. Lane change for leaving and for shopper parking.
- Speeds: road 15, bay 6.5, reverse 5, leaving 14, tow and supplier trucks 13 (studs/s). They speed up, brake and slow down
  for bends.
- A car stops for a person only when that person is in the space it will really drive through.

- Backup: `ScriptBackups.2026-12-23_BeforeNaturalDriving` (`RetailCustomerConfig` in it is the edited one; old values: Speed
  26, ParkSpeed 9, LeaveSpeed 18, DriveTimeout 45. Old `DeliveryConfig.TRUCK.Speed`: 20).
- Tested in Studio Play, solo: 20 bay runs (2 bays, all parked within 0.2 studs, no fallback); full visits with Drive, flat
  tyre and StaysIn arrivals; Towed arrival; declined customer; shopper by car, in and out; supplier truck; player standing in
  front of a leaving car. In the last full visits, no NPC body jumped more than 0.4 studs between two frames.
- Not tested: a real phone, multiplayer, `TowService.Tow` (the truck that takes a quarantined car away), two shopper cars at
  once, staff walking with the new motion layer. Estate's wheel position is an estimate.

## 2026-12-23 (Aizu + Claude): panel pattern is the original waves at a third of the contrast (saved Lobby v584 + Gameplay v835, not published)

- The owner compared the options and chose the original line waves (`104751091160115`) at 4% white, not the soft waves of
  v583 / v834 (entry below). All 16 Lobby and 14 Gameplay panels: tile 192 x 96, `UIGradient` transparency 1 at the top,
  0.986 at 35%, 0.96 at the bottom.
- `WaveSoft` (`93525445412324`) is no longer used; its art stays in `art/ui-patterns` as a spare.
- Tested in Studio Play: Leaderboard (desktop), order card (desktop and Galaxy A06). Not looked at: the other panels, a real
  phone.

## 2026-12-23 (Aizu + Claude): calmer panel pattern in both places (saved Lobby v583 + Gameplay v834, not published)

- Owner: the wave pattern had too much contrast and made them dizzy. The old tile drew five thin rings per wave, so every
  panel was full of close, even lines.
- New tile `rbxassetid://93525445412324` (`art/ui-patterns/WaveSoft.png`, script `make_wavesoft.py`): the same waves as big
  soft shadows, no lines. At most 4% white at the bottom of a panel (was 12-15%).
- Changed all 16 Lobby panels (both world leaderboards included) and 14 Gameplay panels: `Image`, `TileSize` 256 x 128
  (Gacha 192 x 96) and the fade of the `UIGradient`. No script change.
- Backup: the old pattern of every panel is in `ScriptBackups.2026-12-23_BeforeWaveSoft` in each place.
- Tested in Studio Play: order card, radio line (desktop and Galaxy A06), Daily, Leaderboard, Settings, Gacha panel. The last
  small step (5.5% to 4%) was seen on Leaderboard and Settings only. Not looked at: the other panels, a real phone.
- The fine dots over the whole screen are a different thing (`PSXScreenEffect.DitherOverlay`). Not changed.

## 2026-12-23 (Aizu + Claude): radio line no longer covers the order card on phones (saved Gameplay v833, not published)

- While the order card is open on a phone, the dialogue box sits in the free space left of the card. It goes back to the
  bottom centre when the card closes. `DialogueController`, tunables in `ShopClientConfig.DIALOGUE_SIDE`.
- When the line has answer buttons, it stays in the centre, over the card, so the buttons keep their size.
- Backup: `ScriptBackups.2026-12-23_BeforeDialogueSide`.
- Tested in Studio Play with test data: Galaxy A06 (open, answers), iPhone 17 Pro (open, closed again), desktop (as
  before). The gauge at its new 0.66 size no longer touches TOOLS, but a line can cover its lower half. Not tested: a real
  phone, the "Read the order" tutorial step (there the box can cover the step list for a moment).

## 2026-12-23 (Aizu + Claude): bigger HUD text on phones (saved Gameplay v832, not published)

- HUD text on the Galaxy A06 went from about 8 px to about 12 px. `ShopClientConfig.HUD_MIN_SCALE` 0.55 -> 0.76, and the
  14/15 labels in `StarterGui.MainHUD` are now 16 (also on desktop). BUILD and item buttons are a bit wider.
- To make it fit: 4 tutorial rows on touch instead of 6 (`TOUCH_STEP_ROWS`), the skip button lines up with the top of
  the clock box, and the radio line moves up only when BUILD takes its place (`DIALOGUE_PHONE`, `DialogueController`).
  The tire gauge has its own floor (`GAUGE_MIN_SCALE`), and the prompt's touch-safe area stays the old size
  (`TOUCH_SAFE_MIN_SCALE`, `PromptController`).
- Backup: `ScriptBackups.2026-12-23_BeforePhoneHud`.
- Tested in Studio Play: Galaxy A06 simulator (tutorial, shift HUD, prompt, items + BUILD, radio, four dialogue choices,
  gauge at its earlier 0.76 size, order card), iPhone 17 Pro simulator (tutorial only), desktop. Items, BUILD, order and
  dialogue used test data. Not tested: a real phone.

## 2026-12-23 (Aizu + Claude): five leaderboards, and the Gameplay UI in the lobby look (saved Lobby v579 + Gameplay v829, not published)

**Publish both places together.** Lobby reads what Gameplay writes.

**Leaderboards** (details: [LEADERBOARD_PLAN.md](LEADERBOARD_PLAN.md)): Nights Survived, Anomalies Caught, Perfect Runs,
Cars Fixed, Playtime, each this week and all time.
- Gameplay: new `ShopSystem.LeaderboardService`; small changes in `ShiftService`, `Admin.AdminServer`, `PlayerDataService`.
- Lobby: `StarterGui.LeaderboardScreen`, a Ranks button in the bottom bar, and the wall board (`EndlessBoard` is now
  `Workspace.Leaderboard`, press E).
- The wall boards were too dark to read, so `LightInfluence` went from 0.55 to 0.25 on this board **and on `EndingBoard`**.

**Gameplay UI:** every screen now uses the lobby panel look (dark rounded panels, wave pattern, Builder Sans, 3D
buttons): HUD, tutorial, order card, decision, briefing, shift report, case files, pause, crew, restock, build mode,
repair and procedure cards, scanner, gauge, CCTV, tool wheel, dialogue, admin, laptop shop, wait tags, shelf tags.
- Colours and fonts: `Shop.UITheme`, `ShopClientConfig`, `PaintUI`, `PaintUIConfig`. Controllers touched: `CaseFile`,
  `Pause`, `CCTV`, `Restock`, `Decision`, `Prompt`, `WorkOrder`, `Shift`, plus `TutorialGuide`.
- Fixed on the way: on a Galaxy A06 the NEXT NIGHT button and the order card's X were partly off the screen; the
  "SERVED / STRIKES" line was hard to read on bright walls.
- Backups: `ScriptBackups.2026-12-23_BeforeLeaderboards` (both places) and `2026-12-23_BeforeLobbyLook` (Gameplay, with
  all old StarterGui screens).

**Tested in Studio**
- Score rules with a test script; leaderboard panel with fake rows on desktop and the Galaxy A06 simulator.
- Gameplay Play on desktop: tutorial HUD and skip, HUD, radio line, tool wheel, crew, pause, night notice, laptop and
  shop, CCTV and map, restock, shopper dialogue, shift report, case files. On the A06 simulator: HUD, order, decision,
  report. Order, decision, report and case files used fake data on the client.
- Only looked at in Edit, not used in Play: repair, procedure, scanner, gauge, build mode, crew vote, admin.

**Not tested:** real DataStore reads and writes, co-op, a real phone, the iPhone simulator, a full night from start to
end, endings, the leaderboard's row list on a phone.

**Open items**
- Done in v832 (entry above): HUD text on the Galaxy A06 was small (about 8 px).
- Done in v833 (entry above): on small phones the radio line could cover the order card.
- If a Studio window shows an empty grey world, that window is broken, not the place: open the place in a new window.

## 2026-12-22 (Aizu + Claude): leaderboard plan written (docs only, nothing built)

- [LEADERBOARD_PLAN.md](LEADERBOARD_PLAN.md): Nights survived and Anomalies caught from the story nights, weekly and all
  time, build order, open decisions.
- Owner: Endless mode is not made yet, so the plan does not use it. The `EndlessBoard` on the wall would become the story
  leaderboard; `EndingBoard` stays.
- For when Endless is made: its board says "NIGHTS" but the code saves cars served in one run.

## 2026-12-22 (Aizu + Claude): Sin labels and reveal card on a dark background (saved Lobby v575, not published)

- Owner wants the background of Sin UI dark, not coloured. Name tags: `Face` is 151515, the Sin colour is only on the name
  and the thin `Edge` under the plate. Reveal card: the coloured `Glow` is gone (also from `ClassAwakeningConfig.TINT`);
  the colour stays on the pill, the short rule and the edge.
- Tested: tags in the Edit view, Envy pull in Studio Play on desktop. The phone layout did not change and was not re-run.

## 2026-12-22 (Aizu + Claude): Sin UI restyled, supplies NPC dressed, both counter NPCs re-animated (saved Lobby v574, not published)

- **Sin name tags** (`Workspace.RoleBoard.Showcase.<Model>.Head.NameTag`): colour card per Sin (`Edge` + `Face` gradient),
  Builder Sans, white text with black outline. Size is now mostly in studs, so tags do not pile up from far away.
- **Class reveal card** (`StarterGui.GachaScreen.Content.Awakening`): dark rounded panel with the wave `Pattern`, a tint
  in the Sin's colour, a pill tag, white name. The caption uses the rounded dark plate. `ClassAwakening` changes: one
  `revealTitle` (fade + short slide, off with Reduce Motion), `tint`, name tags and the coin/LEAVE chrome hidden during
  the scene, and on phones the card sits at the left edge. Tunables in `ClassAwakeningConfig`: `TINT`, `TITLE_SLIDE`,
  `TITLE_SLIDE_IN`, `HIDE`, `HIDE_TAGS`, `COMPACT_EDGE`.
- **Supplies NPC** (`Workspace.SupplyBoard.SupplyKeeper`): old parts clerk with work shirt and leather apron, jeans, flat
  cap, grey beard, round glasses, raised-brow face. See ASSET_SECURITY_REPORT.md.
- **Animations:** 12 new clips. Each NPC now has its own Greet / Talk / Bye (they shared one set before). Uploaded as new
  group assets; IDs in `SupplyCounterConfig.ANIMATIONS`, `GachaCounterConfig.ANIMATIONS`, `GachaKeeper.IdleAnimation`,
  and in `AssetId` / `PreviousAssetId` on each KeyframeSequence. Source: `ServerStorage.ClassAwakeningAuthoring`
  `KeeperClipSpec` (poses) and `BuildKeepers` (`Clips("Supply")` / `Clips("Gacha")`; needs a fresh `:Clone()`).
- `SupplyCounter` / `GachaCounter`: starting a clip now fades out any other clip of the same priority, because the longer
  clips would otherwise blend (TenPull with Reveal).
- Backup: `ScriptBackups.2026-12-22_BeforeSinUIAndKeepers`.
- Tested in Studio Play: all 12 IDs load with the right length, loop and priority; supplies visit (greet, talk, point,
  bye); full pulls for all 7 Sins on desktop; Gluttony x1 and x10 on the Galaxy A06 simulator (text 12 px or more).
- Not tested: a real phone, a live server, Reduce Motion on, an R6 avatar.

## 2026-12-22 (Claude): All Sin animations remastered and re-uploaded (saved Lobby v567, not published)

- All 85 awakening clips plus the 7 RoleBoard showcase idles were rebuilt to move less stiffly. Key poses, clip
  lengths, markers and hand contacts are the same, so camera, sound and effect timing did not change. What is new:
  curved motion instead of stop-start keys, overlap (head, arms and torso no longer hit a pose on the same frame),
  breathing and weight shift in holds, new walk cycles with planted feet and leg lift, soft knees on R15 players.
- Uploaded as 92 NEW group assets (`CRS_<Sin>_<Clip>_v2`), so the published game keeps the old ones until the next
  publish. IDs are in `ClassAwakeningConfig.CLASSES[*].Animations`, in `AssetId` on each sequence (old ID in
  `PreviousAssetId`) and in each `RoleBoard.Showcase.<Model>.ShowcaseAnimation`.
- Source: `ServerStorage.ClassAwakeningAuthoring` modules `Lifelike` (engine), `LifelikeWalk`, `LifelikeSpec` (tuning
  per Sin), `BuildLifelike`, and folder `SinShowcaseBlocking` (original showcase poses).
- Backup: `ScriptBackups.2026-12-22_BeforeSinRemaster` (config, all old clips, showcase poses, authoring).
- Tested in Play: all 85 clip IDs load with the right length, loop and priority; the 7 showcases play their new IDs;
  one full gacha pull per Sin finished with no script errors (own R15 avatar).
- Not tested: a full scene with an R6 avatar (R6 clips load, and a sample was checked as rendered poses), a real phone,
  a live server.

## 2026-12-21 (Claude): Sin awakening animations uploaded (saved Lobby v561, not published)

- All 85 KeyframeSequences in `ReplicatedStorage.ClassAwakeningAssets.<Sin>.Clips` (Lust, Wrath, Pride, Greed,
  Gluttony, Envy, Sloth; NPC clips plus the player R15/R6 clips) were uploaded as Animation assets owned by the game's
  group (225192202), named `CRS_<Sin>_<Clip>`. Before this they only played in Studio.
- The IDs were written into `ClassAwakeningConfig.CLASSES[*].Animations` (no zeros left) and stored as an `AssetId`
  attribute on each sequence. Backup: `ScriptBackups.2026-12-21_BeforeAwakeningAnimIds`.
- Tested in Play: all 85 IDs load on the client with Length > 0, no new console errors. A full awakening scene was
  not replayed, and nothing was checked in a live server yet.

## 2026-12-20 (Pandu + Claude): Lobby ENDINGS + Endless Night boards moved to the new panel look (saved Lobby v558, not published)

- `Workspace.EndingBoard.Board.BoardGui` rebuilt in the lobby "new panel" family: `Panel` (151515, corner 20, 2C2C2C
  edge, `Pattern` cloned from Daily), Builder Sans, white title with black outline, `Count` "2/5", grey subtitle,
  gold progress `Track.Fill`, raised rows (242424) with a number disc and a green FOUND / grey LOCKED pill, "i" info
  line cloned from Daily. PixelsPerStud 60 -> 120. A `TypeLink` and the Panel* tags are on it.
- Row colours live on `RowTemplate` attributes (`FoundColor`, `FoundDisc`, `LockedTransparency`); wording in
  `ReplicatedStorage.EndingBoardConfig.COPY` (titles now title case). `EndingBoardClient` updated for the new pieces.
- Backups: `TemplateBackups.2026-12-20_BeforeEndingBoardPanel`, `ScriptBackups.2026-12-20_BeforeEndingBoardPanel`.
- Tested in Play with `Endings = CleanBooks,OffAir`: 2/5, bar 40%, both rows found, others locked; no new console
  errors.
- Same pass for `Workspace.EndlessBoard`: its `BoardGui` now holds the same `Panel` (cloned from the ENDINGS board,
  without Count/Track). Rows: rank disc (top 3 orange via `TopColor`), player name, "%d NIGHTS" pill; `Empty` and the
  info line come from `ServerScriptService.EndlessBoard.EndlessBoardConfig.COPY`. `EndlessBoardService` now renders
  into `BoardGui.Panel` (`Disc.Rank`, `PlayerName`, `Tag.Score`) and no longer uses PaintUI. Tested with 5 fake rows
  and with the empty list; Studio can't read the real OrderedDataStore, so live data is untested.

## 2026-12-20 (Pandu + Claude): five ending badges created and wired (saved Gameplay v817, not published)

- Created through Open Cloud `POST /legacy-badges/v1/universes/10777476810/badges` with `expectedCost=0` (free daily quota, no Robux spent). Awarder is the root place 111351856377896, so any place in the universe can award them.
- Ids (now in `StoryConfig.ENDING_BADGES`): CleanBooks 3535020283331750, StillStanding 3356488590052634, ItGotOut 2637051806582681, Taken 1071268284996922, OffAir 2731273205118255. All five read back as enabled through `BadgeService:GetBadgeInfoAsync`.
- Icons: `art/ending-badges/*.png` in the project folder (own game screenshots, cropped and graded; no generated art). Icons may sit in moderation for a while before they show.
- `ShiftService` awards the badge for `shift.Ending` to every player at the end of a story run. Actually earning one in a real run was NOT tested.

## 2026-12-20 (Pandu + Claude): clock runs in the tutorial, BOSCH logo removed, quota counts only right calls, secret ending OFF AIR, Lobby ending board, ending records (saved Gameplay v816 + Lobby v556, not published)

- **Clock (SYU report, stuck at 23:40):** `ShiftShared.ClockMinutes(state, fallback)` reads the same anchor as the wall clock. `ShopClient.ShiftController` writes the HUD clock through `renderClock()` (also every `STORY_TICK`), `LaptopController.clockText` uses it too. Tested in Play: the tutorial HUD went 23:40 -> 23:41 after 62 s.
- **BOSCH logo (SYU report):** the real-brand decal `123109793` on the battery retail model is gone. Model renamed `...Battery.Visual.Meshes.Battery`, label is a SurfaceGui `Brand` with fictional "IRONCELL 12V . 60Ah" (Special Elite, dark ink). Backup `TemplateBackups.2026-12-20_BeforeBoschRemoval`. Lobby had no BOSCH.
- **Quota:** story nights now count a car toward SERVED only when the call was right (`ShiftService` serve path). A wrong call still gives the strike and does not count. Shop sales still count. `StoryStrike` / `StoryStrikeLast` copy now says "It won't count toward the quota."
- **Secret ending OFF AIR:** on the final story night the rules sheet always shows rule 6 swapped ("If the radio says your name, turn it off.", `RulesShared.SECRET.Rule`), and Dispatch always says a player's name once (retries while the radio is off). Turning the radio off within `RulesShared.SECRET.Window` (20 s) of every name call that night, and surviving the run (`VERDICT.Won`), replaces CleanBooks/StillStanding with `OffAir`. Copy in `StoryConfig.COPY.Endings.OffAir`, `ENDING_ORDER` has 5 now, `StoryConfig.SECRET_ENDING`. Code: `DispatchService.Begin(night, final)`, `RadioSwitched`, `Obeyed`; `WaitingRoomService` radio prompt calls `RadioSwitched`; `RulesService.Show(night, final)`. Tested with a temp server script in Play: Note6 shown, forced name line at 44 s, radio off -> `Obeyed() == true`. A full 3-night run to the secret ending was NOT played.
- **Ending records (both places):** `PlayerDataConfig.TEMPLATE.Endings = {}` (key -> first unlock os.time), `ENDINGS_ATTRIBUTE/ENDINGS_MAX/ENDING_KEY_MAX`. Both `PlayerDataService.sanitize` keep it, `render` publishes player attribute `Endings` (sorted, comma list). Gameplay `PlayerDataService.RecordEnding(player, key)`; `ShiftService` records `shift.Ending` for every player at the end of a story run and awards `StoryConfig.ENDING_BADGES[key]` through BadgeService (all ids are 0 until the badges exist). Tested: `RecordEnding(player, "OffAir")` -> attribute `OffAir`.
- **Lobby ending board:** `Workspace.EndingBoard` (clone of EndlessBoard, 10 studs left of it), rows `Number/Label/Status`, attributes `FoundColor`, `LockedTransparency`. Copy + order in `ReplicatedStorage.EndingBoardConfig` (keys must match Gameplay `StoryConfig.ENDING_ORDER`). Client `StarterPlayerScripts.EndingBoardClient` fills it per player from the `Endings` attribute. Tested in Play: "FOUND 2 OF 5", locked rows show "? ? ?".
- **Badges: created later the same day (see the entry above).** Before that: Icons are ready in `art/ending-badges/*.png` (game screenshots, graded, no generated art). Creating through Open Cloud (`POST /legacy-badges/v1/universes/10777476810/badges`, expectedCost 0 so nothing is charged) was refused because that folder is not shared with the Studio Assistant (Local file access). After the badges exist, put their ids in `StoryConfig.ENDING_BADGES`.
- Backups: `ScriptBackups.2026-12-20_BeforeHudClock`, `_BeforeQuotaCorrectOnly`, `_BeforeSecretEnding`, `_BeforeEndingRecord` (Gameplay), `_BeforeEndingBoard` (Lobby).

## 2026-12-20 (Pandu + Claude): bad endings revised after frame-by-frame research; admin force-anomaly customer; appdod admin (saved Gameplay v813 + Lobby v555, not published)

- **Research:** contact sheets (a frame every 0.6-10 s) of the endings of Scary Shawarma Kiosk: the ANOMALY, That's
  Not My Neighbor (campaign) and Iron Lung. Shared pattern: the camera stays the player's eyes; the threat is held
  still for 3-5 s instead of cut every 2 s; 1-3 s of silent black before the hit; only part of the threat is shown
  (eyes, hands, one eye on a screen); a short red frame, a hard cut to black, then one cold line of text about the
  consequence; a grey, quiet aftermath. Our first version cut between too many cinematic angles.
- **TAKEN (20 s):** owner radio line -> one held CCTV shot (CAM 04 NORTH ROAD), the figure standing still in the fog
  -> static burst, same shot, the road is empty -> 2 s of black, one bang -> the shutter rises on its legs in fog ->
  red frame and a POV from the floor looking up at it for 3 s -> black -> card: "Night 3. / The shop was found open
  at 6 AM. / The night shift was never seen again."
- **IT GOT OUT (20 s):** the escaped customer speaks on the dialogue line under their own name ("Thanks for letting
  me go. I'll be back for the others.") -> CCTV: their car flashes its lights -> held shot of the car in the bay mouth
  through fog, lamps strobe, horn, doors shut -> black -> grey CCTV (CAM 01 FRONT ROAD 06:12) of the car leaving in
  the rain -> card: "{Plate} was seen on the south road the next night. / Nobody was in the driver's seat."
- **What changed:** `EndingConfig` (new timelines; shot flags `Red`, `Grade`, `Card`; radio `Speaker = "Escaped"`;
  `GRADE`), `StoryConfig.COPY.Endings.*.Card`, new ItGotOut line and `Cams.Road`. `EndingSequenceService` sends the
  released car's `Plate` in `State.EndingSequence` and uses the escaped customer's name as speaker.
  `EndingSequenceController` shows the red frame (`EndingGui.Red`, duration attribute `Seconds`), the card
  (`EndingGui.Black.Card`) and the grade (`Lighting.EndingGrade`, ColorCorrection, off by default), and resets them.
  New markers `FigOver`, `TakenFloor`; `CarAway` and `ItWide` moved closer. `TakenWide`, `ItBayLook` no longer used.
- **Admin panel (Gameplay):** new section FORCE ANOMALY CUSTOMER -> "Next customer is an anomaly"
  (`ShiftService.ForceNextAnomaly()`, consumed right before the next `serve`, normal and endless). Refuses with
  "No night is running." outside a shift. The old section is renamed FORCE ANOMALY EVENT (NOW) (Director events,
  unchanged).
- **Admins:** `AdminConfig.USER_IDS` (by UserId, names can change) + check in `AdminServer.isAdmin`, in BOTH places.
  appdod = 417560272 added.
- **Tested in Play:** both endings called directly, frames checked at every beat (CCTV hold, empty road, shutter
  legs, floor POV, cards with plate filled, customer voice, grey CCTV car leaving). Force anomaly: plan was index 2
  only, button made customer 1 anomalous (hook on `AnomalyService.Pick`). Catalog shows the new section.
  Not tested: appdod actually joining (only Studio admin bypass was exercised), Lobby panel in Play, two players.
- Known: the `ADM` toggle stays visible during the ending cinematic for admins.
- Backups: `ScriptBackups.2026-12-20_BeforeEndingRevision`, `TemplateBackups.2026-12-20_BeforeEndingRevision_EndingGui`,
  `ScriptBackups.2026-12-20_BeforeAdminForceAnomaly` (Gameplay), `ScriptBackups.2026-12-20_BeforeAdminAppdod` (Lobby).

## 2026-12-20 (Pandu + Claude): bad-ending sequences for TAKEN and IT GOT OUT (saved in Gameplay v813, not published)

- **Why:** stage 1 only named the ending. A bad ending that cuts straight to the report feels cheap; the research
  (Scary Shawarma Kiosk, FNAF, Iron Lung, Fears to Fathom) points to showing the *result*, an escalating visible threat
  seen in partial glimpses, and a clear cause. No gore.
- **TAKEN (21 s):** owner on the radio ("That's three nights...") -> the bay lamps die one by one, west to east, each with
  a thump -> CCTV cuts (CAM 04 NORTH ROAD, CAM 03 YARD, CAM 02 BAY DOORS) with the figure closer on every cut -> the
  bay shutter rises and fog rolls in under it around its legs -> black -> the lamps come back on over an empty bay
  while the figure walks away up the north road.
- **IT GOT OUT (20 s):** owner ("Wait. Which one did you just let out?") -> CCTV CAM 01 FRONT ROAD: the released
  customer's own car (same model, plate and colour, from the night log) flashes its headlights at the camera -> cut:
  it is now standing in the bay mouth, headlights through fog -> garage lamps strobe, bay cars flash, horns -> the
  bay doors close on it -> lights die, engine -> black -> its tail lights disappear into fog down the south road.
- **Ownership:** `ServerScriptService.ShopSystem.EndingSequenceService` owns the whole timeline (bays, lamps, figure,
  escaped car, fog, freezing players) and is called from `ShiftService` only on the third lost night, in place of the
  old `SCARS.RevealSeconds` wait. It publishes `State.EndingSequence = {Kind, Start}`;
  `ShopClient.EndingSequenceController` follows it with a scripted camera, CCTV/letterbox/black overlays and sounds,
  hides MainHUD and the crosshair, and restores everything at the end.
- **Data:** timings, shots and markers in `ReplicatedStorage.Shop.EndingConfig`; wording in
  `StoryConfig.COPY.Endings[...].Lines/Cams`. Preplaced in Studio: `StarterGui.EndingGui` (CCTV frame, bars, black,
  sounds reusing ids already in the place), `Workspace.ShopSetup.Markers.Ending` (camera and actor markers),
  `Workspace.ShopSetup.EndingFx` (BayFog, RoadFog, SouthFog emitters, off by default, engine smoke texture), garage
  lamps tagged `GarageLamp`, empty `Workspace.EndingCars`.
- The old scar-3 figure camera shot is off (`SCARS.Shot.Enabled = false`); the TAKEN sequence replaces it.
- **Tested in Play:** TAKEN through the real path (Fail x3 -> report says TAKEN), and both sequences called directly
  with the camera, overlays, fog, car lights, doors and figure checked frame by frame. No new console errors.
  Not tested: two players at once, and a real released anomaly on the third night (simulated with a fake log entry).
- Backups: `ScriptBackups.2026-12-20_BeforeEndingSequences`.

## 2026-12-20 (Pandu + Claude): story endings, stage 1 (saved in Gameplay v813, not published)

- **Why:** the run only ended as SHIFT COMPLETE or NIGHT FAILED, so a perfect run and a run that barely survived looked
  the same. Other anomaly games (Scary Shawarma Kiosk, No I'm Not a Human, That's Not My Neighbor) give a perfect, a
  "survived but wrong", a bad and secret endings, one per run, and players replay to collect them.
- **Four endings**, decided once on the server when the final verdict is Won or Failed
  (`StoryConfig.EndingFor(verdict, fails, strikes, reason)`, order in `StoryConfig.ENDING_ORDER`):

  | Ending | When |
  |---|---|
  | CLEAN BOOKS | every night survived, 0 failed nights and 0 strikes over the whole run |
  | STILL STANDING | every night survived, but at least one failed night or one strike |
  | IT GOT OUT | third failed night, and that night was lost to a released anomaly |
  | TAKEN | third failed night for any other reason |

- `ShiftService` keeps `storyStrikes` (all strikes this run, beside `storyFails`) and writes `shift.RunStrikes` and
  `shift.Ending`. After the scar step it plays the ending's line on the owner's radio (`DialogueRemote`).
- Wording lives in `StoryConfig.COPY.Endings` (Title, Note, Radio) and `Report.EndingNote` ("ENDING %d OF %d").
  `ShiftController` puts the title on the existing report paper and the note plus "ENDING n OF 4" at the top of the
  shift notes. No new UI.
- **Tested:** `EndingFor` on 7 cases (both Won cases, both Failed reasons, Lost and Passed give nil). In Play,
  through the `ShiftDebug` bindable: Fail, Skip, Skip gave STILL STANDING (ending 2 of 4, radio line shown), and Fail,
  Fail, Fail gave TAKEN after the figure (ending 4 of 4). CLEAN BOOKS and IT GOT OUT were checked by the pure function
  only. No new console errors.
- **Test note:** a shift started from a temporary Script dies when that Script is destroyed. Keep `ZZSkip` alive until
  the run is over.
- **Not done (stage 2):** a scarier sequence per bad ending, ending badges (need creating on the account), an ending
  board in the lobby.
- **Backup:** `ScriptBackups.2026-12-20_BeforeEndings` (StoryConfig, ShiftService, ShiftController).

## 2026-12-20 (Pandu + Claude): tighter strike limits and a last-strike warning (saved in Gameplay v813, not published)

- **Why:** Easy night 1 had 3 cars and 3 strikes, so a night was only lost by getting every car wrong. Releasing an
  anomaly already loses the night on its own, so strikes only mattered for quarantining normal cars. Compared with
  other anomaly games (Scary Shawarma Kiosk about 5 mistakes over many customers, Papers, Please 2 free citations a day)
  the limit was effectively off.
- **New limits** (`StoryConfig.DIFFICULTIES`, the third `night()` argument):
  - Easy 2 / 2 / 1.
  - Medium 2 / 2 / 1 / 1.
  - Hard 1 on every night.
  - Customers, quota, anomaly counts and open minutes are unchanged.
- **Warning:** when a strike leaves exactly one to go, the notice is now `StoryStrikeLast` ("Wrong call. One more and
  the night is lost.") in `ShiftShared.COPY.Notices`. Other strikes keep `StoryStrike`. With a limit of 1 there is no
  warning: the first wrong call ends the night.
- **Report reason:** `ShiftService.run` now checks `Escaped` before `Failed`, so a night that ends on a released anomaly
  says AN ANOMALY GOT OUT instead of the strikes reason, even when that release also hit the strike limit.
- **Quota not changed:** it still counts every decision plus retail sales, so it is easy to fill. Left for later.
- **Tested in Play:** HUD showed `STRIKES 0/2` on Easy night 1, and firing `StoryStrikeLast` on `RepairNotice` showed the
  new line on screen. No new console errors. A real wrong call was not played through (it needs a full repair and
  decision), so the strike-to-fail path itself is unchanged code, checked by reading only.
- **Backup:** `ScriptBackups.2026-12-20_BeforeStrikeLimits` (StoryConfig, ShiftShared, ShiftService).

## 2026-12-20 (Pandu + Claude): diagonal line across the screen fixed (Gameplay and Lobby), first lost night = flickering light (Gameplay), unsaved, not published

- **Report:** mos in #staff-chat (17 Dec): a diagonal line splits the screen, one side darker. It shows most in
  dark areas, and it moves when the window size changes.
- **Cause:** `StarterGui.PSXScreenEffect.DitherOverlay`, the full-screen dither image tiled at 6 x 6 px
  (`rbxassetid://137157217198264`, `Pixelated`). The image's own size does not divide 6, so many screen pixels land
  exactly between two texels. The overlay is drawn as two triangles, and each rounds those ties its own way, so the
  pattern shifts half a step along the triangles' shared diagonal. Turning every ScreenGui off removed the line,
  turning only `PSXScreenEffect` back on brought it back.
- **Fix:** `TileSize` 6 to 8 px in both places (4 also worked, 8 keeps the grain closest to the old look). No script
  sets it at runtime.
- **Tested:** Gameplay in Play at 1422 and 1526 px wide, outside in the dark and inside the shop: no line. The Lobby
  copy got the same change but was not played.
- **Backups:** `ServerStorage.TemplateBackups.2026-12-20_BeforeDitherTile` in both places.
- **First lost night is now one slowly flickering light** (Appdod's revised list in #staff-chat, 17 Dec: 1st fail
  = one light blinking, not fast; 2nd = red sky, not too red; 3rd = big figure in the woods):
  - `StoryConfig.SCARS.Flicker`: level 1, tag `ScarFlickerLamp`, on 2.5-6 s, off 0.35-0.9 s, 1-2 blinks, 0.18 s fade,
    dimmed to 6 %, Neon parts go `SmoothPlastic` while off.
  - The lamp is tagged in Studio (`Workspace.Garage.Lamp` child over the west bay at x -123, z 68). Move the tag to
    flicker a different lamp.
  - `StoryScarController` (client) runs the flicker with a token, so it stops cleanly if the level drops.
  - The wreck model is no longer placed: `SCARS.DamageLevel = 0`. Set it to 1 to bring `StoryScars.Damage` back.
  - Copy: report line `ONE OF THE LIGHTS WON'T STAY ON`, notice `One of the lights won't stay on.`
  - Tested in Play: `StoryScarService.Apply(1)` gave on/off cycles of about 4-5 s with 0.5-0.7 s dark, the bay
    under it visibly darker. `Apply(2)` and `Apply(3)` still turned on the red grade and the figure, the lamp kept
    flickering, and no wreck was placed. No new console errors.
  - Backup: `ScriptBackups.2026-12-20_BeforeScarFlicker`.

## 2026-12-19 (Jothem Studio + Antigravity): Gacha Summary and Wardrobe restyled to Lobby new panel family (Lobby, unsaved, not published)

- **Why:** `GachaScreen.Content.Summary` ("YOUR PULL" / "YOUR PULLS") and `GachaScreen.Content.Wardrobe` ("COSMETICS") were still using the old brushed dark frame (`97262305096663`), white brush buttons (`99070951188211`), brush rule (`84231794556403`), and grain swatch tile (`99310308346139`).
- **Backup:** `ServerStorage.ScriptBackups.2026-12-19_BeforeSummaryWardrobeRestyle` (copies of `Summary` and `Wardrobe` before edit).
- **Summary (`StarterGui.GachaScreen.Content.Summary`):**
  - Replaced `Paint` with `#141414` (`0.04` transparency) rounded panel (`UICorner` 20, `UIStroke` `#2E2E2E` 3 px) and a cloned `Shop.Pattern` wave-scale background (`104751091160115`, `ZIndex` 0).
  - Replaced `BackButton` (`OK`) brush image with a cloned `TopRight.LeaveButton.Look` 3D button in `PullOne` blue (`Edge` `#1D4DA6`, `Face` `#3D86F2`), centered white outlined label (`Outline` `#000000` 2 px). Keeps `PaintButton` tag and `Motion`.
  - Replaced `Rule` brush image with a flat 2 px `#2C2C2C` bar matching `Odds.Rule`.
  - Restyled `RowTemplate` from `Paint` to `#232323` rounded cards (`UICorner` 12, `UIStroke` `#050505` 2 px, height 48), updated `BaseHeight` = 108 and `RowStep` = 54, added 2 px `UIPadding` inside `List` so strokes are not clipped, matched `Shop.Grid` scrollbar (5 px, `#8A8A8A`, 0.3 transparency), white `ItemName`, `#A9A9A9` `Sub`, outlined gold `#F2B33D` `Tag`.
- **Wardrobe (`StarterGui.GachaScreen.Content.Wardrobe`):**
  - Added decorative `Panel` frame (`764 x 756`, `#141414`, `UICorner` 20, `UIStroke` `#2E2E2E` 3 px, `Pattern` wave-scale, flat 2 px `#2C2C2C` `Rule`) behind the existing direct children so `LobbyClient.GachaScreen` needs zero script changes.
  - Replaced `CloseButton` brush image with a cloned `TopRight.LeaveButton.Look` 3D button (`Edge` `#262626`, `Face` `#4A4A4A`), centered white outlined label.
  - Cleared `GrainTile` from `SwatchTemplate` (`Image = ""`), `#232323` background, `UICorner` 10, outlined white `ItemName` and `#E0E0E0` `State`.
- **No script changes:** all names, tags, and attributes expected by `LobbyClient.GachaScreen` were preserved.
- **Tested:** in Studio Play (solo), visually verified `Summary` (3 sample rows alongside `Shop` and `TopRight`) and `Wardrobe` with screen captures before and after. No new console errors.
- **Not tested:** live pull flow through `GachaPull` / `GachaResult`, phone simulator sizes (Galaxy A06 / iPhone), and live multiplayer server.
- **Other old-style assets spotted (unchanged):** `TopbarHud.Coins.Ink`, `PromptHud.BottomLeft.Prompt.Body.Frame`, `GachaScreen.Content.Awakening.{CaptionShade,Title.Plate}`, hidden `Mark` images in `Odds` and `RoleScreen`, dev-only `AdminUI` and `AwakeningPreview`, and intentional `LobbyHud.BottomBar` / `PlayerListUI.Panel.RowTemplate.Banner`.

## 2026-12-17 (Pandu + Claude): prank scare, board, shelves, doors, shut bays, CCTV, shared laptop, scare aftermath, jack slip (Gameplay, saved v792, not published), double (Gameplay, saved v793), then footsteps, impact driver, driver side, shopper cars, escaped fail (unsaved)

- **Prank / Scare Everyone perk** (`HorrorShared.KINDS.Prank`, `HorrorController.Play`):
  - **Old problem:** 1.5-3.5 s of light flicker telegraphed it. Then the figure stood 5 studs away in a lit
    room for about 1 s, so it read as an NPC.
  - **New sequence:**
    - Instant black (`Dark = 0.45`, HUD hidden, audio ducked).
    - The lights come back with the figure already at `From = 3.4`.
    - A 0.09 s lunge to `Distance = 1.9`, with `HitHold = 0.6`, `Fast = true` (no slow approach), Static 0.35,
      Shake 2.2 and Punch 20.
  - **Distance fix:** a first try at Distance 1.2 put the face 0.75 studs from the camera (`LUNGE.OVERSHOOT`
    0.45). That is inside the head, so the screen went black.
  - **New spec fields:** `Dark`, `Fast` and `HitHold`.
  - **Tested:** video capture in Play; Pocong's face is clear for about 0.5 s, then a blackout.
- **Anomaly board** (`Workspace.Garage.Papan...AnomalyBoard.Slate`):
  - New `Outside` label: "Seen it from outside? Shut the bay and turn the car away."
    (`BlackboardShared.COPY.Outside`, set by `BlackboardService.setText`).
  - Signs area, row size (44) and list padding (6) were tightened so 4 signs fit.
  - **Tested:** in Play with 4 rows, no overlap.
- **Shelves to the walls:**
  - `ShopSetup.Markers.Retail.StartLayout` markers 4 (TireDisplay) and 5 (BatteryStand) moved from mid-floor to
    the north wall (-126.4, 49.5) and (-118.4, 49.5), facing in.
  - Old spots are kept as `Was3` / `Was4`, so `DecorationService.relocate` moves existing saves too.
  - **Tested:** in Play; the aisle between the two shelf rows is clear.
- **Door E prompt follows the door:**
  - `LockPoint` (with `LockPrompt`) was moved off `LockAnchor` onto the swinging `Door` leaf, 0.7 stud from its
    free edge, for OfficeDoor and BackDoor.
  - BackDoor prompt `MaxActivationDistance` raised from 6 to 9, because the double door is wide.
  - **Tested:** OfficeDoor opened through a temporary Script calling `DoorService.SetOpen`. The prompt rode the
    leaf to the handle ("E Close Door").
  - **Not tested:** pressing E. The MCP's synthetic E key and `InputHoldBegin` do not trigger ProximityPrompts.
  - **Open item:** Pandu reported the back door not opening in a live server. No script locks it in Studio; the
    screenshot was taken about 12 studs away, beyond the old 6-stud range. Re-check after the owner publishes.
- **Customer leaves when the bays stay shut** (`CustomerService.shutGrace`, `CustomerConfig.SHUT_*`):
  - **Old behaviour:** the customer declined the instant the shop closed in front of them.
  - **Grace:** they now wait `SHUT_GRACE` (7 s) and say a `SHUT_WAIT_LINES` line, then leave with the existing
    angry `SHUT_OUT_LINES`.
  - **Anomalous customers:** they first knock 3 times (`LockdownSounds.Knock` on their root), then whisper.
  - **Reopening** during the grace cancels it (`ShutToken`).
  - **Tested:** in Play with a normal customer. Bays closed at 35.5 s and JobDeclined at 42.5 s, then the
    customer left.
  - **Not tested:** the anomalous knock path and the reopen-cancel path.
- **CCTV shows your own character** (`CCTVController`):
  - While viewing (outside replay), the step sets the local character's `LocalTransparencyModifier` to 0.
    First person had left it hidden.
  - **Tested:** in Play on CAM 04, the character is visible. After closing, first person hides it again (LTM 1).
- **Laptop + CCTV for several players at once** (`LaptopService`, `LaptopController`, `ShiftShared.LaptopUserAttribute`):
  - **Old behaviour:** the office laptop had one user (`LaptopUser` = UserId). Its prompt was disabled while
    someone used it, so only one player could watch the cameras from it.
  - **Now:** each user gets their own attribute `LaptopUser<UserId>` (a `-` becomes `_` for Studio test ids).
    The prompt stays on for everyone, and the client hides it locally while that player has the laptop open.
    The screen glow is on while anyone is using it.
  - **Tested:** in Play, a copy of the service claimed the laptop for the real player and a fake second player.
    Both attributes were set and the prompt stayed enabled. Releasing the fake player kept the real one.
  - **Not tested:** two real clients, and the open/close path through E (the MCP cannot press prompts).
- **Scares: aftermath and the Watcher** (`HorrorShared.AFTER` / `WATCHER`, `HorrorController.aftermath` /
  `watcher`, `HorrorService.Watch`):
  - **Why:** Pandu said the scares were still not tense enough. Research (Valve's L4D pacing talk, Frictional's
    "9 lessons", Game Developer articles on scares, startle research) said the same thing twice: the dread before
    and after a scare matters more than the hit, and fake-outs should outnumber real scares.
  - **Aftermath:** every lunge scare now ends with a looping heartbeat (7 s, then a 4 s fade) and the ambience
    returns over 7 s instead of 2.
    - Half the time (`LINGER_CHANCE` 0.5), the same figure is still standing 9-14 studs ahead as the screen
      fades back in.
    - After 2.4 s the nearby lights flicker and it is gone.
    - Payoff (`Behind`) scares skip this.
  - **Watcher (new fake-out, client only):** a figure stands still and silent out of the player's view, 110-170°
    from where they look and 10-18 studs away. If a teammate is 6-45 studs away, it stands right behind that
    teammate instead, and only this player sees it.
    - It vanishes with a whisper and a light flicker once looked at for 0.3 s, when the player gets within
      5 studs, or after 14 s. It never attacks.
    - **Timing:** the server rolls every 20 s per player (15 %). It needs `HorrorService.Ready` and at least
      150 s since that player's last Watcher, and never fires in the tutorial or after the shift ends.
  - **Variety:** the server no longer picks the same monster twice in a row.
  - **Tested:** in Play.
    - A Watcher (Pocong, Jiangshi, Tuyul) appeared behind the player, stayed visible at the edge of view and
      vanished when looked at directly.
    - Of 3 Face scares, 2 left a lingering figure (Killer_08 at 10.8 studs for about 2.4 s; Manananggal captured
      on screen), and the heartbeat played.
    - No new console errors.
  - **Not tested:** the co-op version behind a teammate (needs two clients), and the random server timing.
    Video capture failed because drive C: is full.
- **Jack slip scare** (`RepairService.jackSlip`, `HorrorShared.JACK`, kind `HorrorShared.KINDS.Jack`,
  `HorrorService.Creep`, `HorrorController.creep`):
  - **Trigger:** the jack reaches full height in the tire job and the stage turns to Align. With a 50 % chance
    (only when `HorrorService.Ready` allows it, never on `Training` cars or hoists), 3-7 s later the jack slips.
    It slips while the player is busy lining up the spare or tightening nuts.
  - **The slip:** 3-5 ratchet clicks (`PumpSound`), each closer together (0.75 to 0.3 s).
    - Each click drops the lift 0.12 of its range. The car corner visibly sinks, and other players see it too.
    - The player's ambience is ducked to near silence (`Creep`) for the whole slip plus 0.9-1.6 s of quiet.
  - **The ending:**
    - 45 %: the `Jack` scare. The figure stares from below eye level (`Rise` 1.4) at 3.2 studs for 0.5 s with a
      whisper, then lunges to 1.4 studs.
    - 55 %: a fake-out with nothing there.
    - Either way the jack "catches" with `ClunkSound` and the car goes back up.
    - If the player lowers the car or leaves the job meanwhile, the slip stops. The car is restored only if
      nothing else moved the lift.
  - **Counts as a scare:** it calls `HorrorService.Claim`, so the 70 s gap between scares applies.
  - **Tested:** in Play with test values (chance 1, scare 1, `MIN_CUSTOMER` 0), now restored. A spawned Sedan,
    6 pumps through the action remote: the car sank, Manananggal / Killer_10 appeared 3.3-3.6 s after the jack
    was full, and the car went back up.
    - The minigame UI came back and the session continued.
    - No new console errors (the one `AssistantCommand` error was my own probe).
  - **Not tested:** the fake-out branch on screen, and real customer cars.
- **Double scare (fake teammate), saved v793** (`HorrorShared.DOUBLE`, `HorrorService.Double`,
  `HorrorController.double`):
  - **Trigger:** the Watcher loop. When its roll passes, 40 % of the time it sends a Double instead of a Watcher,
    with the same gap (150 s) and `Ready` check.
  - **Who it copies:** the teammate farthest away, if anyone is more than 30 studs off. So the real friend is
    across the shop while "they" stand near you. Solo, or nobody far, it copies your own avatar.
  - **What happens:** a client-only copy (scripts, tools, sounds and the name tag removed, anchored, not
    queryable) stands still 14-22 studs away, 20-45 degrees off where you look, with its back to you.
    - Look straight at it for 0.35 s, then look away: it moves about halfway to you (at least 5.5 studs away) and
      now faces you.
    - Look at it again for 0.35 s, or walk within 3.5 studs: lights flicker, `Sting` plays, it is gone.
    - Never noticed: it disappears quietly after 18 s (10 s after it turned).
  - **Tested in Play (solo, own avatar):** it spawned 15.9 and 19.3 studs away with its back turned. After a look
    and a look away it was at 8.9 / 6.5 studs facing the camera, and it vanished on the next look. No console
    errors. The camera was driven with `Scriptable` for the test.
  - **Not tested:** with two real clients (copying a far teammate), and through the natural loop roll.
- **Unsaved batch after v793** (Gameplay, not saved yet, not published):
  - **Footsteps quieter, with falloff** (`ReplicatedStorage.Shop.FootstepSounds`): Volume Concrete 0.55 to 0.35,
    Grass 0.5 to 0.32, Metal 0.3 to 0.2. RollOffMin 6 to 2.5, RollOffMax 45 to 26. Checked on a character in Play.
  - **CCTV camera model no longer splits when it swivels** (`Markers.CCTV` `Pivot` attribute): Cam01
    (-86.605, 15.634, 104.000) to (-86.976, 17.083, 100.363), Cam03 (-82.645, 18.634, 62.000) to
    (-82.591, 18.372, 54.859). The pivot is now on the mount, so housing and neck turn together.
  - **Shelf copy:** "level 2 but can't buy" was not a bug. The item needs Parts Rack II (terminal upgrade, $400),
    which is separate from the shelf level. A locked row now says `BUY PARTS RACK II TO UNLOCK`
    (`DecorationConfig.UPGRADE_COPY.Locked`, `RestockController`).
  - **Wheel nuts: impact driver instead of circling the mouse** (`RepairWheelController`, `RepairShared`,
    `ShopClientConfig.NUT_DRIVE_SPEED` 11 / `NUT_DRIVE_SPIN` 3): hold click, Space, A/R2 or the screen to tighten
    the marked nut, about 1.2 s per nut. Client only, the server slip limit (17) is untouched. Tested in Play with
    Space and the mouse, the stage moved on to "Lower", no errors.
  - **Anomaly board moved into the office corner by the pillar** (`Workspace.Garage.Papan`), back to the north
    wall, facing +Z. Old pivot (-109.878, 3.398, 39.80). Board text checked in Play.
  - **Driver on the left in seven cars:** Kiri, Riverside, Fairheaven, Negotiator, Murphy, Milano, Urban (and
    their `Physics` twins) had the wheel on the left but the seat on the right. `DriverSeat` mirrored to -X,
    `DriverDoor` = `Door_FrontLeft`. Estate and Roadster were already left, Saloon is right-hand drive (wheel on
    the right) and stays right. In Play, `CustomerService.DoorOf` now gives the left door for those cars.
  - **Battery no longer pokes through the hood** (`Root.BatteryMount`): Roadster lowered 0.69, Kiri 0.71,
    Milano 0.30 (with their `Physics` twins). The bay clears the hood by at least 0.08 now. Not checked in a
    real battery job.
  - **Shoppers come by car** (`RetailCustomerService`, `RetailCustomerConfig.CAR`):
    - Preplaced: `Markers.Retail.Parking` (Spot1 at z -10, Spot2 at z -36, west road shoulder, x -61),
      `Markers.Retail.CarIn` / `CarOut` routes, and the `Workspace.ShopSetup.RetailCars` folder.
    - Flow: a random static car spawns up the road, the shopper sits as driver, drives in, parks, steps out of
      the driver door, then shops as before. On leaving they walk back to the car, get in, pull out south, fade.
    - Falls back to the old walk-in when both spots are taken or the car can't be seated.
    - New: `PhysicsCarService.TemplateFor` returns nil for `spec.Static`, `VehicleService.Spawn` takes
      `spec.Folder`, `CustomerService.SeatDriver / StepOut / DoorOf`.
    - Tested in Play: arrival, parking, walk-in, a shopper leaving after not being served (130 s), and a
      no-budget shopper leaving at once. Not seen on screen (the parking spots are dark at night).
  - **A released anomaly now counts as a failed night** (`ShiftService.run`, `StoryConfig.REASON.Escaped`, report
    line `AN ANOMALY GOT OUT`). Before, a release only added a strike, so night 1 with quota met got no scar.
    Compile-checked only, not played to the end of a night.
- **Backups:** under `ScriptBackups` and `TemplateBackups`:
  - `2026-12-17_BeforePrankScare`
  - `BeforeBoardOutside`
  - `BeforeShelvesToWall`
  - `BeforeDoorPromptOnLeaf`
  - `BeforeShutGrace`
  - `BeforeCctvSelfVisible`
  - `BeforeLaptopShared`
  - `BeforeScareAftermath`
  - `BeforeJackSlip`
  - `BeforeDouble`
  - `BeforeCctvPivot`
  - `BeforeShelfLockCopy`
  - `BeforeImpactDriver`
  - `BeforeDriverSide`
  - `BeforeBatteryMountDrop`
  - `BeforeEscapedFails`
  - `BeforeRetailCars`

## 2026-12-17 (Pandu + Claude): jumpscare sound mix rebuilt (Gameplay, saved v778, not published)

- **Why:** each scare clip's loudness was measured in Play (`AudioPlayer` into `AudioAnalyzer`, frame by frame).
  - **Voice clips:** the monster voices were nearly silent for the first 0.6 s (RMS 0.00-0.06) and peaked at
    1.5 s, after the lunge, the blackout and the voice fade-out, so players never heard them. The ghost voices
    GhostScream1 and 2 peaked at 0.7 s and 1.5 s.
  - **Impacts:** Impact2 peaked at 1.16 s, and Impact2 and 3 had 7 s orchestral tails.
- **New layering** follows the usual stinger recipe: a sharp hit, a sub boom and a distorted scream, all landing
  within about 0.2 s of the lunge.
  - `HorrorShared.POOLS.Impact` = Impact1, Impact4, Stab1, Stab3, Stab4.
  - New `POOLS.Sub` = Sub2, Sub3, Boom.
  - `GhostVoice` = Shriek1-3 + GhostScream3.
  - `MonsterVoice` = Growl1-3: the same creature screeches pitched down to about 0.7, with heavier distortion.
  - Every lunge kind's `Layers` is now `{ "Voice", "Sub" }`, and Prank's is `{ "Impact", "Sub" }`.
- **Templates:** new Sound templates in `ReplicatedStorage.Shop.HorrorSounds`. The effects are preplaced children:
  - Shriek: `DistortionSoundEffect` + `EqualizerSoundEffect`.
  - Growl: the same pair with heavier distortion and more low end.
  - Sub: an EQ that keeps only the low end.
- **Attributes on templates:** `Jitter` (random ± playback speed, so repeats don't sound identical) and `Start`
  (start offset). PrankScream now starts at 1.1 s, Growl1 at 0.15 s and Growl2 at 0.25 s, so their peak lands on
  the hit.
- **Mix bus:** `SoundService.Horror` got a `HitCompressor` (`CompressorSoundEffect`, -14 dB, 4:1, 3 ms attack) so the
  stacked layers stay punchy without clipping.
- **HorrorController:**
  - `playClone` applies `Jitter` and uses `Start` as its default offset.
  - `opening()` plays the main sound and every layer through `playClone` (cloned, so template effects apply),
    instead of `PlayLocalSound`.
- **Approved by ear** (Pandu) from ffmpeg previews of the mix.
- **Tested in Play** by firing the Horror remote directly and logging every Sound added to SoundService with its
  `PlaybackLoudness`:
  - **Face / Kuntilanak:** Impact4, Shriek3 and Sub3 started together and peaked at 0.16-0.20 s.
  - **Grab / Monster_06:** Impact1, Growl2 and Sub2; the growl peaked at 0.57 s before Growl2 got its `Start`
    offset.
  - **Prank:** PrankScream, Stab4 and Sub2.
  - No console errors.
  - **Not tested:** the effect settings after the final `Start` tweak, and anyone listening by ear.
- Backups: `ScriptBackups.2026-12-17_BeforeJumpscareMix` (HorrorController, HorrorShared),
  `TemplateBackups.2026-12-17_BeforeJumpscareMix` (HorrorSounds folder + Horror SoundGroup). Old clips are still
  in the folder, only removed from the pools. Assets are in ASSET_SECURITY_REPORT.md, "Jumpscare audio mix".

## 2026-12-17 (Pandu + Claude): figure reveal shot, board rule line, door jumpscare (Gameplay, saved v776, not published)

- **3rd-fail figure shot:** `StoryScarService.Apply` now writes `ReplicatedStorage.Shop.State` attribute `ScarLevel`.
  New `ShopClient.StoryScarController` (started from `ShopClient`) plays a 6 s low push-in on `Workspace.Figure`
  when the level rises to 3. It sets `CameraType = Scriptable` through `BindToRenderStep` (priority Last), hides the HUD
  with `HudCover`, and restores the saved camera type afterwards. Tunables are in `StoryConfig.SCARS.Shot`, and
  `RevealSeconds` is now 7. Tested in Play through 3 real failed nights: the shot played, the camera returned to
  Custom, and the report came after. The night only closes once the last shopper leaves, which took about 50 s in that test.
- **Anomaly board rule:** a new `Rule` TextLabel on `Garage.Papan.ChalkSurface.AnomalyBoard.Slate`, cloned from
  Footer (same font) and placed above it; the `Signs` list is 46 px shorter. `BlackboardShared.COPY.Rule` = "Ghosts
  and anything not on this board are NOT anomalies." and is shown only while signs are up. Checked in an Edit capture
  with 4 signs and in Play. Story shows 4 signs and fits. Endless shows 6, which already overflowed before this change.
- **Door jumpscare:** `HorrorService` subscribes to `DoorService.OnToggled`. This fires only on a player's E press.
  When a player opens a door outside the tutorial, it waits `HorrorShared.DOOR.DELAY` (0.3 s) and then calls
  `HorrorService.Opportunity(player, "Door", door, <random ghost>)`. That means a 25 % chance (`OPPORTUNITY.Door`),
  at most one scare per 70 s per player (`MIN_GAP`), and only from the 2nd customer on (`MIN_CUSTOMER`).
  `Opportunity` gained an optional `monsterName`. New `KINDS.Door`: the ghost stands in the doorway about 4 studs
  away for 0.45 s, then lunges to 1.3 studs with the usual impact, voice, shake, glitch and blackout. The client
  needed no change (`HorrorController.Play`). Tested in Play by pressing E on OfficeDoor with chance and
  MIN_CUSTOMER temporarily at 1 and 0, now restored to 0.25 and 2: PocongGrey popped in the doorway and lunged.
- Backups in `ServerStorage.ScriptBackups`: `2026-12-17_BeforeScarShot`, `2026-12-17_BeforeBoardRule`,
  `2026-12-17_BeforeDoorScare`. The board backup is in `TemplateBackups.2026-12-17_BeforeBoardRule`.
- Debug note: `ShiftDebug:Invoke("Fail")` has to be called after the night's shop is open. Earlier the open
  overwrites `CloseAt`.

## 2026-12-17 (Pandu + Claude): failed nights leave scars instead of ending the run (Gameplay, saved v776, not published)

Pandu's rule: a failed night no longer ends the story. Each failed night counts one fail and leaves a mark that stays
for the rest of the run. 1st fail: the shop gets wrecked. 2nd fail: a dark red sky (not too red). 3rd fail: a giant
figure stands in the forest behind the shop, and that is the game over.

- **Verdicts** (`ReplicatedStorage.Shop.StoryConfig.VERDICT`): new `Lost` = night failed (quota missed or strikes) but
  the run goes on. `Failed` (final, BACK TO LOBBY) now only happens on the 3rd failed night (`SCARS.Max = 3`).
  Clearing the last night with fewer than 3 fails is `Won`, even if that last night was itself lost (the report then
  shows the quota line and the fail count). `NewShiftRemote` now also starts the next night after `Lost`.
- **Owner:** `ShiftService` keeps `storyFails` (module level, like `shiftNumber`, so it lasts for the server's run) and
  publishes `shift.Fails` / `shift.MaxFails`. After the night's verdict it calls `StoryScarService.Apply(storyFails)`
  and fires notice `StoryScar1..3`; on the 3rd it waits `SCARS.RevealSeconds` (6) before the report.
- **New `ServerScriptService.ShopSystem.StoryScarService`:** `Apply(level)` only ever goes up. Level 1 clones
  `ServerStorage.StoryScars.Damage`; level 2 swaps the Lighting Sky for `StoryScars.RedSky`, enables
  `Lighting.StoryRedGrade` and tweens the Atmosphere to the `Red*` attributes stored on it (all tunable in Studio);
  level 3 clones `StoryScars.Figure` and loops its Idle at half speed.
- **Templates** (`ServerStorage.StoryScars`): `Damage` = 2 trash/paper piles, a pile of fallen planks in bay 1,
  boards nailed over the back wall, 3 clones of our `CleaningAssets.Debris` (no Mess tags, so they don't block
  customers). `Figure` = our `Character_Monster_08` scaled x4 (about 45 studs), at (-122, 0, 168) facing the back
  door, with 2 dim red PointLights (`FrontGlow`, `BackGlow`) because unlit it is invisible at night. `RedSky` =
  Creator Store skybox "Third Trumpet" (static, see ASSET_SECURITY_REPORT).
- **Copy:** `StoryConfig.COPY.Report.Lost / FailsNote / ScarNotes`, `ShiftShared` notices `StoryLost`, `StoryScar1..3`.
  `ShopClient.ShiftController` shows "NIGHT n LOST", NEXT NIGHT, and the reason + scar + "FAILED NIGHTS x/3" notes.
- **Studio debug:** `ServerStorage.ShiftDebug:Invoke("Fail")` (story only: zero served and close now) and
  `Invoke("Scar")` (next scar level).
- **Tested in Play (Easy, 3 nights):** night 1 fail → Lost, 1/3, Damage placed, NEXT NIGHT started night 2 with the
  damage still there; night 2 fail → Lost, 2/3, grade + atmosphere on; night 3 fail → NIGHT FAILED, 3/3, figure
  placed with 1 animation track, BACK TO LOBBY. The red sky and lit figure were checked in Studio captures in a
  second run via `Scar`. Not tested: a strike-based loss, Medium/Hard, winning with 1-2 fails, BACK TO LOBBY teleport.
- **Open:** on the 3rd fail the report covers the screen about 6 s after the figure appears, and a player inside the
  shop may not be looking at the forest. A short camera shot of the figure before the report would fix that.
- Backups: `ServerStorage.ScriptBackups.2026-12-17_BeforeStoryScars` (ShiftService, ShiftController, StoryConfig,
  ShiftShared). StoryConfig exists only in Gameplay (not a contract module).

## 2026-12-17 (Pandu + Claude): shop layout, doors, lowering without the jack, retail counts as served (Gameplay, saved v776, not published)

Pandu's screenshots came partly from the LIVE game, which still runs the pre-story build (HUD "NIGHT SHIFT 01 / JOB
1/3"). The old waiting chairs in the store room and the floating screwdriver there only go away when the owner
publishes. Everything below is in Studio only and unsaved.

- **Store room:** `Warehouse.BoxRackB` deleted (decorative Creator Store shelf, nothing referenced it). `BoxRackA`
  moved to the north-west corner (x -136.7..-130.1, z 48.45..50.65), inside the existing FrontLane build block.
  Backups: `ServerStorage.TemplateBackups.2026-12-17_BeforeRackCorner`.
- **Night detail spots:** `ShopSetup.NightDetails.Spots` re-seated by raycast on real surfaces. Wrench1 and
  CoffeeCup2 were floating where no counter exists; they now sit on the front counter. CoffeeCup1/3 and Wrench2/3 were
  sunk; they now sit on the desk/floor.
- **Wall clock:** `Office.WaitingProps.WallClock` moved above the red bench in the waiting room so the ShopReacts
  sign ("clock runs backwards") can be seen again.
- **Head anomalies on our skinned NPCs:** new `ShopSystem.CustomerNeck` (find `mixamorig:Neck`, turn it on an axis).
  `AnomalyDefinitions` WrongBody stare and `NightSignService` HeadTilt use it when the customer has a `Body` with
  bones; the old `NeckRigAttachment` path stays for R15 rigs. Tested in Play on two `Character_Male_43` clones: the
  head follows the player, and the tilt shows. Backup `ScriptBackups.2026-12-17_BeforeNeckBoneAnomalies`.
- **Doors:** no more lock/unlock. Press E to open, E to close (`DoorService` rewritten, `DoorConfig` cleaned). A door
  opened with E stays open; NPCs still open and auto-close doors as before; players no longer auto-open doors by
  walking into them. API: `IsLocked/SetLocked` are gone, now `IsOpen/SetOpen`. `LockdownService` asks the crew to
  CLOSE the office door, forces it shut when time runs out, and counts opening it during the siege.
  `AnomalyCatalog` door peek skips open doors. Prompt hold 0. Copy updated in `ShiftShared` (DoorOpen/DoorClose, lock
  wording). Tested in Play: E opens and it stays open, E closes, standing in the doorway does not reopen it.
  Lockdown itself was not run. Backup `ScriptBackups.2026-12-17_BeforeDoorPress`.
- **Lowering the car:** step 4/4 of the tire change and the last step of the radiator job no longer need the jack in
  hand (`ToolShared.STAGE_TOOLS.Lower` removed, `RepairService.onLower` has no tool check, `ProcedureShared` radiator
  step has no Tool so it shows HANDS). Not tested by playing the minigame.
- **Retail counts as served:** in story mode, a paid retail sale adds 1 to `Served` (`RetailCustomerService.
  finishPaid`), so selling goods counts toward the night quota. Endless is unchanged (its Served is the leaderboard
  score). Not tested with a real sale. Backup for both: `ScriptBackups.2026-12-17_BeforeLowerNoJack`.
- **Studio-only debug:** `ShiftDebug:Invoke("Close")` sets closing time to now.
- **Story-flow "bug" from 12-16 was a test artifact:** the temp Script that called `TutorialService.AdminSkip()` was
  destroyed after 4 s, and Roblox kills every thread a destroyed script started, including the night loop. **When
  testing, never Destroy the script that called AdminSkip until Play stops.** With that fixed, the first customer
  arrives 8 s after opening.
- **Not tested yet:** NPCs walking into cars, NPCs sitting on the bench, a full night end (quota miss, strike loss,
  last-night win, BACK TO LOBBY).
- **Anomaly research:** a list of 18 new anomaly ideas with sources is in the chat report. Top picks: VINMismatch,
  ColdEngine, InsideHandprints, CreepingCar, TrunkKnock, BuckledSeats. The research also says normal cars should
  sometimes have harmless oddities, so a strange detail does not always mean quarantine. Nothing built yet.
- **Requested, not started:** a new fail system where each failed night counts 1 failure. 1st: the shop gets messy.
  2nd: a dim red sky. 3rd: a huge figure appears in the forest behind the shop.

## 2026-12-17 (Pandu + Claude): Neck and Turn scares now work on our own customers (Gameplay, saved v759, not published)

- Pandu saw the default Roblox block NPC in the scare screenshots. That was the `StandIn` test rig used for the
  2026-12-15 test; real customers already use our `NpcCharacters`. But on our characters (one skinned mesh with
  Mixamo bones, no Neck joint) Neck and Turn did nothing at all.
- `NpcScareController` now moves the `mixamorig:Neck` / `mixamorig:Head` bones (`boneJoint`), and the mesh stretches
  by itself. New `NpcScareShared.BONES`. Details: NPC_SCARES_HANDOFF.md.
- Tested in Play on a real shopper (`Character_Male_43`): Neck creep, freeze, hit and reset; Turn creep to 151° and
  snap. Not tested: seated customer, a customer mid-animation, the automatic picker in a real shift.

## 2026-12-17 (Claude): UI sounds on every lobby button (lobby v543, not published)

- 34 lobby buttons had no sound: Counter menu/shop, Supply, Gacha shop, Daily, Settings, crew toggle, close
  buttons, admin panel. They now play the existing Hover/Click clips through tag `UISound`.
  Wardrobe swatches and the Odds button play their own click/deny in code, so they have `Sound = "None"`.
- Daily and Settings panels and the Gacha wardrobe now play the Open sound (tag `PaintPanel`).
- `UISound` now finds the panel's LayerCollector, so the 3D Supply panel (SurfaceGui) keeps its Open sound.
- Tested in Play: hover + click on the Counter menu and tabs; Open on Settings, Daily and Supply. No new audio.
  Backup: `ScriptBackups.2026-12-17_BeforeUISoundPass`. Gameplay place UIs were not touched.

## 2026-12-16 (Pandu + Claude): re-check pass, store models instead of hand-built props (Gameplay v758)

- **Props swapped to Creator Store meshes** (security gate in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md),
  "Retail products and the wrench tool"). Base parts, attributes and the `Visual` layout are kept, and the front is
  still local -Z:
  - `RetailAssets.Products.Tire`, `Battery`, `WrenchSet` (5 mesh wrenches in the red tray), `ScrewdriverSet`
    (4 mesh screwdrivers on the blue card), `PressureGauge` (mesh dial in the card blister).
  - `Shop.ToolModels.Wrench` (held in first person) and `Workspace.ShopSetup.NightDetails.Wrench`: a MeshPart
    `WrenchMesh` (1.72 studs, welded to the invisible `Handle`, so `View`/`Grip` are unchanged).
  - Backups: `ServerStorage.TemplateBackups.2026-12-16_BeforePropAudit`.
- **Not replaced:** `RepairTemplates.CarJack` (animated, both jack candidates rejected) and `RepairAssets.Wrench`
  (minigame socket wrench, restored).
- **Moved, not deleted:** a T-posing `Workspace.Character_Male_36` standing in the office, a stray copy of
  `ServerStorage.NpcCharacters.Character_Male_36`. Now in `ServerStorage.AuditMoved_2026-12-16` (attribute
  `MovedFrom`). Delete it if nobody misses it.
- **Checked, OK:** all 21 `AnomalyCctv.Monsters` are real meshes; every scare and NPC-scare sound name resolves.
- **Tested in Play:** the wrench in hand (key 4), and Tire / Battery / WrenchSet / ScrewdriverSet / PressureGauge
  cloned onto their shelf slots (D2, D3, D5) for screenshots. Restock through the real service was not run.
- **Open:** the story HUD top-right text is hard to read over the signage behind it; the clock stayed 23:40 for the
  whole tutorial (not investigated); the Bosch decal is a real brand.

## 2026-12-16 (Claude): shop panels in real 3D (lobby v540, not published)

- Counter shop and Supply panels now sit on a 3D plane in front of the camera: they turn toward the mouse
  (12 degrees side to side, 9 up and down) with perspective, and swing out toward the player when they open.
- Fixed: after scrolling the shop list, SHOP/PASSES tabs could not be clicked (v537 2D rotation bug).
- The v537 CanvasGroups and `GridClip` are gone; grids are back at `panel.Grid`.
- Tested in Play on PC: tilt, entrance, wheel scroll, tab switch both ways after scrolling. A06 sim: entrance only,
  flat at rest, same size. Not tested: taps on a real phone, gamepad. Backup: `ScriptBackups.2026-12-16_BeforePanel3D`.

## 2026-12-16 (Claude): shop panels tilt toward the mouse (lobby v537, not published)

- Counter shop and Supply panels tilt up to 2.5 degrees toward the mouse; the pattern moves the other way for depth.
  Phones and gamepads stay flat. PC panels are 10% smaller (`MaxScale` 0.9).
- Panels are now CanvasGroups; grids moved to `Panel.GridClip.Grid` (rotation breaks ScrollingFrame clipping).
- Tested in Play on PC (tilt, clipping, tab click while tilted, close resets) and on the A06 sim (no tilt, same size).
  Backup: `ScriptBackups.2026-12-16_BeforePanelTilt`.

## 2026-12-16 (Pandu + Claude): delayed payoff for a wrong release (Gameplay, saved v755, not published)

- If you released an anomaly car during a story night, the figure is standing behind you at the end of the night.
  Turn round (or wait 9 s) and it lunges. A notice then says the customer's car came back.
- New: `HorrorShared.KINDS.Payoff` + `PAYOFF`, `HorrorController.behindStage`, `ShiftService` (`shift.Escaped`),
  `ShiftConfig.PAYOFF_*`, notice `StoryEscaped`. Details: STORY_MODES_HANDOFF.md "Delayed payoff".
- The client scare was tested in Play. The server trigger (a real wrong release) was not tested.

## 2026-12-16 (Pandu + Claude): NPC Neck and Turn scares re-timed like the lunge (Gameplay, saved v754, not published)

- Neck and Turn now creep only while you see them from the corner of your eye. When you look straight at one it
  freezes, then hits once (neck shoots up, or the head snaps to face you), then returns. The ambience ducks during the
  freeze.
- Tunables in `NpcScareShared.KINDS`. New `HorrorController.Duck`. Details: NPC_SCARES_HANDOFF.md "Beat rework".
- Tested both on a temp character in Play (timings measured each frame). Not tested on a real customer.

## 2026-12-16 (Aizu + Claude): small text made bigger on every lobby screen (Lobby, saved v535, not published)

- Measured real on-screen text size (TextSize x UIScales) on the Galaxy A06 sim for every lobby screen, then raised
  the small ones: car panel captions and VIP tags, crew list, Settings (details 27, tabs 27, rows 124 tall), Daily
  (reward names 34, claim tag 32, caption 34, info 34), Supply Shop (titles 26, owned 24, loadout hint/slots 24-25),
  counter shop (tabs 26, owned 24), Gacha (Odds rows 21-22, pull/wardrobe labels 26-28, menu line 26).
- Gacha shop on phones was about 7-9 px: the card grid now zooms to 2 columns there (`SHOP.PhoneGridZoom` 1.5,
  small `GachaScreen.fit` edit), so card text is now about 11-16 px. PC keeps 3 columns.
- A06 after the change: everything 12 px or more except the Supply TAKE label, Gacha tags and pull labels (10-11 px,
  limited by card and button size). Checked visually on A06 (Gacha, Daily, Supply) and PC (Gacha). No errors.
- Backup: `ScriptBackups.2026-12-16_BeforeTextSizePass` (all changed GUIs, GachaScreen, GachaCounterConfig).

## 2026-12-16 (Pandu + Claude): jumpscare lunge re-timed from the research (Gameplay, saved v753, not published)

- `HorrorController` lunge now runs tell (static stutters, sound duck), slow approach, still hold, then one short hit,
  black and a slow return. The figure twitches twice instead of the whole time; 20% of scares keep the old fast rush.
- Tunables in `HorrorShared.LUNGE`. Details and measured timings: SCARE_REWORK_HANDOFF.md "Beat rework".
- Tested with a fired `Face` scare in Play (timings sampled per frame, screenshot of the hold). Other kinds untested.

## 2026-12-16 (Aizu + Claude): bigger small text on the Class screen (Lobby, saved v532, not published)

- Owner asked for the small text to be easier to read on every device. On the 1600x900 canvas the screen sits at
  about 0.65 scale on PC and phone, so small text is now 18-24 (was 12-19); phone `Phone_TextSize` raised to 17-20.
- Boxes moved to fit: Levels panel (hint, rule, XP bar, list; height 272), Detail lore box 100 tall (phone 98), bonus,
  skills list and `StateText` Y attributes, `SinHeight` 466 / `ShopHeight` 316. Card name max text size 11 -> 15.
- Checked on PC and the Galaxy A06 sim (Shop and Exclusive tabs): no overlap, no errors.
- Backup: `ScriptBackups.2026-12-16_BeforeClassTextSize`.

## 2026-12-16 (Pandu + Claude): jumpscare research, frame by frame (docs only)

- Studied the jumpscares of That's Not My Neighbor, Doors, I'm on Observation Duty and Shinkansen 0, stepping through
  YouTube videos frame by frame in the browser (nothing downloaded). Also read dev talks and articles on jumpscare
  design.
- Findings, timings and recommendations for our scares: [JUMPSCARE_RESEARCH.md](JUMPSCARE_RESEARCH.md). Nothing in the
  game changed.
- Also on 2026-12-16: the lobby-to-gameplay teleport was tested with Medium in Studio. The match arrived with
  `Mode = Medium`, and night 1 of 4 started with Medium's numbers.

## 2026-12-16 (Aizu + Claude): rest of the lobby UI moved to the new panel look (Lobby, saved v530, not published)

- Restyled in place (layouts and logic kept): HUD car panel (START / GET OUT / mode / privacy / room size), Rejoin,
  server list (red X close), toast, VIP prompt, top timer text, Class screen, crew list panel, Gacha Odds, Gacha
  coins + LEAVE, and the dealer line plate on the gacha and supply counters.
- Small script edits only:
  - `LobbyClient.fitOne`: a top/left-anchored panel now fits the space below/right of its own position, so the car
    panel no longer runs off the bottom on phones.
  - `RoleScreen`: Action button face/edge colours per state; ring stroke follows the ring colour.
  - `GachaScreen.setLeave`: also fades the new `Look` CanvasGroup.
- New rounded 9-slice panel image: `art/panel-slice/` (uploaded as 135616909607116).
- Tested in Studio, PC and Galaxy A06 sim: car panel (host view, wide phone layout), VIP prompt, toast, list + X,
  Rejoin, Class (Buy then Wear colour), Odds, counter menu + LEAVE. No errors.
- Not tested: server-side actions (Studio API access off), real phone, gamepad, iPhone sim.
- Backups: `ScriptBackups.2026-12-16_BeforeHudPanels`, `_BeforeClassRestyle`, `_BeforeOddsAndLine`.

## 2026-12-16 (Pandu + Claude): Easy / Medium / Hard story nights with quota and game over (Lobby + Gameplay, saved Gameplay v752 + Lobby v528, not published)

- Lobby car modes are now Easy (3 nights), Medium (4), Hard (5) and Endless. `MatchConfig.MODES` was changed in both
  places, and the hash matches (2028148158). The labels are in `LobbyCopy.Hud.Modes`.
- New `ReplicatedStorage.Shop.StoryConfig` holds the per-night numbers: customers, quota, strikes allowed, anomaly
  count and minutes open. It also holds fault weights per difficulty and all story wording.
- `ShiftService`: a wrong call is a strike, and reaching the limit loses the night. Closing time stops new customers.
  Serving under quota loses the night. The last night cleared counts as a win. NEXT NIGHT is refused after a loss or a win.
- `ShiftController` changes:
  - HUD: `EASY · NIGHT 1/3` and `SERVED x/q · STRIKES s/m · mm:ss LEFT`.
  - Report title: NIGHT n CLEARED, NIGHT FAILED or SHIFT COMPLETE.
  - The button reads BACK TO LOBBY after a loss or a win, and fires `Matchmaking.Remotes.ReturnToLobby`.
- All jobs from night 1: radiators need no rack upgrade, there is start stock of 2, Rack I holds 8, and retail opens on night 1.
- Tested in solo Studio:
  - night 1 start numbers, HUD countdown, Passed report, NEXT NIGHT into night 2, the Failed report layout, and lobby
    mode cycling.
  - Not tested: the lobby-to-gameplay teleport (needs both places saved), a real strike or quota loss, the ending, and co-op.
- Details: [STORY_MODES_HANDOFF.md](STORY_MODES_HANDOFF.md).

## 2026-12-16 (Pandu + Claude): cinematic shot at the start of each tutorial step (Gameplay, saved v749, not published)

- Phase 2 item: cinematic tutorial. Owner's pick: a short camera shot per step, not a long tour.
- New client module `ShopClient.TutorialCinema` and preplaced `StarterGui.TutorialCinemaUI` (letterbox bars and a SKIP
  button). When `State.TutorialStep` changes, a trainee's camera flies to that step's target, holds, and flies back.
  The HUD is hidden and movement is off during the shot. Skip with Enter, A or tap.
- Tunables in `ShopClientConfig.TUTORIAL.CINEMA`, text in `TutorialConfig.COPY.Cinema`. Server untouched.
- Framing tries 8 angles and keeps the first one where the camera is not inside a wall and can see the target.
- Tested solo: Open, Wait and Talk shots played and the camera came back to the exact start. Enter skipped the Talk
  shot (1.3 s instead of 4.4 s). No errors. Not tested: later steps in a real run, touch/gamepad, co-op.
- Details: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md), "Cinematic step shots".
- Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeTutorialCinema`.

## 2026-12-16 (Pandu + Claude): NPCs walk smoothly and no longer get trapped by the office door (Gameplay, saved v747, not published)

- Phase 2 item: NPC pathfinding stiffness.
- **Causes found in Play:**
  - Customers stopped at every waypoint, about every 4 studs, because the code waited for `MoveToFinished`.
  - Pathfinding ignores the office door leaf. When the door swings into the office, the open leaf blocks the lane
    to the counter, so walking from the car to the counter took 38 s.
- **Fix:** a new `ShopSystem.NpcPath`, used by `CustomerService` and `StaffService`.
  - It gives the next waypoint before the NPC arrives, so there are no stops.
  - It treats an NPC as stuck after 1 s instead of 12 s.
  - It lines NPCs up with a door and walks them around the open leaf. The door data comes from the new
    `DoorService.Openings()`.
- **Measured:** car to counter 38.4 s → 4.8 s, counter to car 4.3 s → 3.9 s, both with 0 stops over 3 runs each.
  Arrival to the waiting area: 6.6 s against an ideal of 6.7 s.
- **Not tested:** staff walking (no shift was started), a real shift, phones.
- Details: [NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md).

## 2026-12-16 (Pandu + Claude): jumpscares reworked so they are less stiff, with new sounds (Gameplay, saved v745, not published)

- Phase 2 item: Aizu's note "jumpscares feel stiff and not scary; sounds are generic".
- **What was wrong.** In Play, the figure popped in 2.4 studs away and stayed glued to the camera. Its face often did
  not show. Every kind played the same `Sting` + `Boom`. The horror sounds were never preloaded.
- **Movement now** (`HorrorController.popMonster`):
  - The figure lunges in from about 5.5 studs, off to one side, overshoots and settles back.
  - It pitches toward the camera, twitches its head, and follows the camera with a little lag.
  - In 40% of `Face` scares it first stands still and silent for 0.5 s while a whisper plays, then lunges.
- **Sound now:**
  - A random `Impact` hit plus a voice that suits the figure: `GhostVoice` for ghosts, `MonsterVoice` for monsters.
  - The voice fades out when the figure goes. Then an `After` breath plays.
  - Box, Bin and Generator get a reverse `Rise` that ends exactly on the hit.
  - All horror sounds are now preloaded.
- 17 new sounds, all from the licensed libraries (APM "Horror Tools" and Pro Sound Effects). See
  ASSET_SECURITY_REPORT.md.
- **Tested:** Play with a temp Script, Grab / Face / Box / Under, frame-by-frame lunge log, video, no leftovers, no
  new errors.
- **Not tested:** listening on headphones and the volume balance, scares reached through real gameplay, phones.
- Details: [SCARE_REWORK_HANDOFF.md](SCARE_REWORK_HANDOFF.md).

## 2026-12-16 (Aizu + Claude): Settings, Supply Shop and the supply counter moved to the new panel look (Lobby, saved v516-v521, not published)

Owner: remake Settings from a reference screenshot, then move every lobby UI to the same new look so it is
consistent, Supplies similar to the Gacha shop. Done this round: Settings, Supply Shop, the supply counter (menu +
panel), lobby fonts, bottom bar. Not done yet: see "Still old" below.

- **Settings** (`StarterGui.SettingsScreen`, `LobbyClient.SettingsScreen`, `SettingsConfig`): dark panel 880 x 560,
  header "SETTINGS / AUDIO" with our gear icon, red X, tabs in a left column (icon over label, gold outline when
  open), rows as dark rounded cards (Title Case title + grey line). Sliders are blue, on/off settings are blue pill
  toggles, Awakening Scenes is a "Play / Skip" pill dropdown. Info line per tab at the bottom. The paper/stamp/hazard
  look and the separate PhonePanel are gone; one panel fits phones through `PanelFit`. Not used from the reference:
  its extra tabs and graphics/pet/crowd settings (the game has no such options).
- **Supply Shop** (`StarterGui.SupplyScreen`, `LobbyClient.SupplyScreen`): 900 x 600 panel, 3-column grid of item
  cards like the Gacha cards (group colour gradient: Repair blue, Survival orange, Info purple, Booster gold), item
  icon, owned "x2" pill, grey TAKE (gold TAKEN) and green coin BUY 3D buttons; tapping a card also takes/leaves it.
  "TAKING 1/3" side panel with numbered slots, coins pill in the header, item detail in the info line on hover/tap.
  No longer uses `PhoneLayout`.
- **Supply counter** (`StarterGui.CounterScreen`, `LobbyClient.SupplyCounter`): the dealer's SHOP / LEAVE /
  INVENTORY buttons are 3D buttons (CanvasGroups, fade with `GroupTransparency`). The shop panel moved out of
  `Content` to `CounterScreen.Panel` (760 x 520, own `Fit` scale, slides in from the right): BACK button, coins,
  SHOP / PASSES pill tabs, 4-column card grid (items: green coin price; passes: green "R$ n" or grey OWNED;
  inventory: TAKE/TAKEN), status and hints in the info line. Dealer, camera, door and data logic unchanged.
- **Item icons:** 7 new white line icons drawn by us (`art/supply-icons/`, script `make_supply_icons.py`):
  TirePatch 99518508894594, DiagnosticChip 121451999524980, JumpPack 131084810664483, SaltPouch 99316412301554,
  PocketWatch 78193619982627, CctvFilm 119969010090881, LuckyCharm 110380456125629 (Energy Drink and Flare reuse the
  Daily icons). Passes use the ticket icon for now.
- **Shared:** `LobbyClient.PanelFit` (Daily now uses it too), `LobbyClient.PanelKit`, `PlayerData.SupplyLookConfig`
  (lobby only; `ItemConfig` untouched because it must stay identical to Gameplay), new `TypeSheet` tokens/rules.
- **Fonts:** `TypeSheet` tokens switched to Builder Sans, so every tagged lobby label changes at once. Bottom bar
  labels (Settings, Daily, Shop, Quick Play, Find a Car) are Builder Sans Bold, white with a black outline, like the
  reference.
- **Tested in Studio Play:** PC 1621 x 684 and Galaxy A06 simulator for Settings (tabs, slider drag, dropdown, toggle,
  X), Supply Shop (cards, TAKE on an item you don't own shows "Buy one first."), counter (enter, SHOP, PASSES, BACK,
  INVENTORY, BACK, LEAVE: HUD and camera restored). No script errors. Studio had API access off in this session, so
  player data didn't load: saving a setting, buying and taking could not be checked against the server (the UI
  showed the change and then rolled back as designed). Not checked: iPhone simulator, a real phone, gamepad.
- **Backups:** `ServerStorage.ScriptBackups.2026-12-16_BeforeSettingsRemake`, `..._BeforeSupplyCards`.
- **Still old (next):** HUD car panel / rejoin / server list / toast / VIP prompt, Class (RoleScreen), crew list,
  announcement banner, the Gacha odds list, the dealer's line plate. Pass cards could get their own icons.

## 2026-12-16 (Aizu + Claude): Wave pattern on the Daily and Gacha panels (Lobby, saved v513, not published)

- Owner's idea: a pattern on the black panels so they aren't plain. New tileable wave-scale texture drawn by us
  (`art/ui-patterns/WaveScale.png`, 128 x 64, white lines on transparent; script `make_wavescale.py`), uploaded as
  `rbxassetid://104751091160115`.
- `Pattern` ImageLabel (Tile, ZIndex 0, rounded like the panel) behind `DailyScreen.Content.Panel` (tile 192 x 96)
  and `GachaScreen.Content.Shop` (128 x 64). A UIGradient fades it: invisible at the top, about 12-15% white at the
  bottom. One image per panel, no script change.
- Checked in Studio Play on PC (Daily and Gacha). Not checked on the phone simulators (image only).

## 2026-12-16 (Aizu + Claude): Daily Reward and Gacha panel use the reference font (Lobby, saved v512, not published)

- Owner: the font should follow the reference too. All Daily text and the Gacha side panel now use Builder Sans
  (Roblox's own font) instead of Fredoka One: ExtraBold for big numbers and headings, Bold for labels, Medium for
  small grey captions and the info line.
- Casing follows the reference: reward names in Title Case ("100 Coins", "Energy Drink x1", "Free Gacha Pull"),
  Gacha buttons "Pull x1" / "Pull x10" / "Free Pull". Gacha button and header text has no outline, like the
  reference; card % and Daily text keep the black outline.
- Checked in Studio Play on PC (Daily, Gacha panel + result). Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeBuilderSans`.

## 2026-12-16 (Aizu + Claude): Daily Reward and Gacha remade from the owner's reference screenshots (Lobby, saved v510, not published)

- Daily Reward (`StarterGui.DailyScreen`, `LobbyClient.DailyScreen`, `DailyRewardConfig.COPY/LOOK`):
  - Dark rounded panel "DAILY REWARD" with a red X. Day 1-6 in a 3 x 2 grid, Day 7 (free gacha pull) as a big card
    on the right. Cards are colour gradients by reward kind (coins blue, supplies purple, pull gold), white
    FredokaOne text with black outline, existing white icons with a drop shadow.
  - Today's card is the claim button: white outline, gentle pulse, green "TAP TO CLAIM" tag. Claimed days are
    dimmed with a tilted "CLAIMED" stamp (stamp punches in on claim). Big countdown under the grid ("CLAIM BEFORE
    IT RESETS" / "NEXT REWARD IN") and one info line about the streak.
  - Not used from the reference: Daily/Session/Achievement sidebar, Loyalty Point bar, Restore Streak (no such
    systems), the reference's item art. The paper "Jothem Auto Repair" skin and the separate PhonePanel are gone;
    one 1200 x 820 layout scales to every screen. On phones it uses the space beside Roblox's top-bar buttons
    (`GuiService.TopbarInset.Min.X`) instead of staying below the bar, which makes it about 25% bigger on the A06.
  - Server, streak rules and the claim remote are unchanged.
- Gacha (`StarterGui.GachaScreen.Content.Shop`, `LobbyClient.GachaScreen`, `GachaCounterConfig.SHOP` + new COPY):
  - New left side panel: pity box ("LEGENDARY GUARANTEED IN 40 PULLS") with an ODDS button, a scrolling grid of
    3D-style cards, PULL x1 (blue) and PULL x10 (grey) with coin price, and WARDROBE. The old ODDS / WARDROBE top
    buttons and the bottom pull menu were removed; the dealer's dialogue line stays at the bottom, centred in the
    space right of the panel.
  - Cards: the 7 classes, each with its own live 3D model (`UIAssets.ClassPreviewModels` in a ViewportFrame, head
    and shoulders), % chance and rarity tag; then one card each for Coins, Supplies, Banners and Name Styles with
    their summed %. All cards add up to 100%. Tapping any card or ODDS opens the full per-item odds list.
  - Motion: panel slides in from the left with a small bounce, cards pop in one after another, class models do one
    turn, buttons rise in, Legendary cards get a slow shine; buttons press down into their edge. Reduce Motion
    setting turns it into a plain appear. Panel slides out for the awakening cinematic and on LEAVE.
  - Keys: `ReplicatedStorage.Inputs.GachaContext` (InputContext, priority 2000, sink) with PullOne (E / ButtonX) and
    PullTen (R / ButtonY), enabled only while the gacha is open. Key chips on the buttons show only for
    keyboard + mouse (`PreferredInput`).
  - Not used from the reference: refresh timer / instant refresh (our pool doesn't rotate), auto roll, the
    "use ticket" toggle (daily free pulls are still used automatically by PULL x1), Robux token shop, pet art.
  - Pull, reveal, pity, awakening and server logic are unchanged.
- Tested in Studio Play: PC 1222 x 684, iPhone 13 Pro Max and Galaxy A06 simulators. Daily open, claim (stamp),
  close; Gacha open through the Studio AwakeningPreview, slide / pop / spin measured, odds list, result summary,
  E key (pull attempted, "not enough coins"), LEAVE (panel hidden, input context off). No script errors.
- Not tested: a real phone; a real paid pull with enough coins (only the preview pull); gamepad; Daily on day 7 and
  a missed-day reset with the new look.
- Note: a Camera inside a ViewportFrame in StarterGui does not reach the client copy, so the card camera is created
  in code (same as the Class screen).
- Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeDailyGachaRemake` (DailyScreen, GachaScreen,
  DailyRewardConfig, GachaConfig, GachaCounterConfig modules and both ScreenGuis).

## 2026-12-16 (Aizu + Claude): Phone layouts for Class, Supply and Counter, phone fixes for Gacha and the HUD (Lobby, saved v503, not published)

- Owner asked for all four screens. On a phone these were the 1600 x 900 desktop canvas shrunk to about 0.37, so
  text rendered at 4.5-7 px.
- New `LobbyClient.PhoneLayout` (+ `PhoneLayoutConfig`). A screen calls `layout:Fit()` instead of `ScreenFit`. When
  the desktop canvas would fall below `PHONE_BELOW` (0.5), every descendant of the ScreenGui with attributes
  `Phone_<Property>` gets those values (the desktop value is saved once as `Desk_<Property>` at runtime and restored
  when the screen is big again). `Phone_Attr_<Name>` overrides an attribute the screen code reads through
  `layout:Value(item, name)`; `layout:Home(item, "Position")` gives the mode's resting position for slide tweens.
  The layouts are data on the instances, so they can be tuned in Studio without code.
- Class (`RoleScreen`), Supply (`SupplyScreen`), Counter (`CounterScreen`): phone canvas 920 x 380.
  - Class: avatar column, cards + BUY / Robux in the middle, class detail on the right (lore, bonus, or the scrolling
    skill list for sin classes; skill tags drop under the skill name). "Current class" and "Next level" blocks are
    hidden on phones. Backdrop darker on phones (`Phone_BackgroundTransparency` 0.08).
  - Supply: scrolling item rows (name, 2-line detail, count, BUY, TAKE) and the loadout list + status on the right.
  - Counter: bigger SHOP / LEAVE / INVENTORY menu and a 500 x 364 shop / inventory panel; the panel slide now uses
    the mode's home position.
- Gacha already had a compact mode (TouchScale). Bug fixed: the result summary used the top bar's live position,
  which is off screen while the chrome slides, so on phones "YOUR PULL" landed under Roblox's top bar, covered
  LEAVE and its OK could not be tapped. It now uses the top bar's home position.
- While Class, Gacha, Supply, Counter, Daily or Settings is open: touch thumbstick/jump are hidden and
  `PlayerListUI`, `AdminUI`, `PromptHud` are hidden (`PhoneLayoutConfig.MENU_HIDE_GUIS`), then restored.
- Crew list (`PlayerListUI`) starts closed on touch devices (attribute `Panel.TouchStartsClosed`); the CREW button
  opens it. It used to cover the car panel's GET OUT and room-size buttons on phones.
- Tested in Studio Play, iPhone 13 Pro Max simulator (scale 0.87) and Galaxy A06 (0.65): Class (both tabs, sin skill
  list), Supply list + loadout, Counter menu + shop panel, Gacha result, OK, pull menu, LEAVE; overlays and touch
  controls hidden and restored; PC 1222 x 684 Class identical to before. Smallest phone text: 14 (card state, Gacha
  tag lines) = 9.1 px on A06, 12.2 px on iPhone; most text 16+.
- Not tested: a real phone; buying / equipping from the phone layouts (only layout and navigation); rotating the
  phone while a screen is open; Counter and Supply on PC after this change (same mechanism as Class).
- Studio note: in the device simulator, scripted clicks land about the safe-area inset (47 px on iPhone) to the left
  of the target; click by coordinates + inset when a button is narrow.
- Backups: `ServerStorage.ScriptBackups.2026-12-16_BeforePhoneLayouts` (four screen modules, four ScreenGuis,
  PlayerListClient), LobbyClient in `2026-12-16_BeforeTextLock`.

## 2026-12-16 (Aizu + Claude): Lobby text no longer grows past its boxes on phones (Lobby, saved v500, not published)

- Owner tested on an iPhone 14 Pro Max: HUD labels ran into each other ("SettingsDaily", "Quick PlayFind a Car"),
  crew rows overlapped, and the Class screen text spilled over every box.
- Cause: Roblox's **Text Size** setting (`GuiService.PreferredTextSize`, Larger / Largest) enlarges every
  non-`TextScaled` text while frames, images and UIScale stay the same, so fixed layouts overflow. The text was about
  1.3-1.5x larger relative to the icons in the owner's screenshots. Scripts cannot set this property, and Studio's
  in-game Text Size control did not respond, so it was reproduced by scaling every TextSize by 1.35 on an
  iPhone 13 Pro Max simulator (closest device to the 14 Pro Max).
- Fix: new `ReplicatedStorage.TextLock` (started first in `LobbyClient`). It clones its child template
  `UITextSizeConstraint` "TextLock" into every TextLabel / TextButton / TextBox under PlayerGui (skips `TextScaled`,
  items that already have their own constraint, and items with attribute `TextFree = true`) and keeps
  `MaxTextSize = ceil(TextSize x product of ancestor UIScales x GROW)`. The cap is measured in rendered pixels after
  UIScale (measured: TextSize 40 under UIScale 0.5 is capped by Max 10, not by Max 20), so the module re-locks when a
  UIScale's Scale or a label's TextSize changes (batched with `task.defer`). Tunables in `TextLock.TextLockConfig`
  (`GROW` 1 = no growth past the design size).
- Effect: the design size is the ceiling, whatever the player's Text Size. The setting no longer makes lobby text
  bigger (trade-off: accessibility growth is off in fixed layouts; set `TextFree` on a label whose box can grow).
- Tested in Studio Play on the iPhone 13 Pro Max simulator: 782 of 782 text items locked with the expected cap,
  layout at default Text Size unchanged, no errors. Backup `ServerStorage.ScriptBackups.2026-12-16_BeforeTextLock`.
- Not tested: a real phone with Text Size at Larger / Largest (needs a publish by the owner). Gameplay place not
  changed (it likely has the same problem). World BillboardGui / SurfaceGui text is not covered.
- Still open, found while measuring: on a phone the Class, Gacha, Supply and Counter screens are the 1600 x 900
  desktop canvas shrunk to about 0.37-0.41, so their text renders at 4.5-7 px (Daily and Settings have phone panels
  and stay at 13.7 px or more). They need phone layouts like Daily and Settings.

## 2026-12-16 (Aizu + Claude): Settings as a printed workshop control sheet (Lobby, saved v498, not published)

- Owner reference + "Settings editorial redesign" prompt. `StarterGui.SettingsScreen` now uses the Daily Rewards
  "Weekly Allowance" print family: paper `C5BEA8`, ink `24221D`, one rust accent `B4472C`, Montserrat only, flat 2D.
  The v491 dark scratched Settings look is superseded.
- Desktop `Content.Panel` (1400 x 720): `Edge` (ink 4 px), `Grain`, `InnerRule`, `Identity` + `IdentityRule`, `Title`
  (ExtraBold 92), spaced `Subtitle`, rust oval `Stamp` with `Ring`, `CloseButton` (ink fill, light inner line,
  "CLOSE [ESC]"), `HeaderHazard`, dark `Sheet` (tab band + `TabRule` + `List`), `FooterRule`, `FooterLeft`
  ("J O T H E M   S T U D I O"), `FooterHazard`, `FooterRight` ("G O O D   W O R K .").
- Templates: `TabTemplate` (`Inner` list with `Icon` + `Label`, `Divider`), `RowTemplate` 110 tall (`Tile` with
  `Icon`, uppercase `Title`, wrapping `Detail`, right `Control`), `CheckTemplate` (paper box, rust `Check` image),
  `ChoiceTemplate` (rust when picked), `SliderTemplate` (rust fill, cream thumb, SemiBold percent).
- New `PhonePanel` (900 x 340, own `Fit`) for screens where the desktop canvas would drop below 0.5 scale: header,
  CLOSE, hazard, tab band, scrolling list with 80-tall rows. Same row/control code builds both.
- Our own icons (PIL, `art/settings-sheet/make_settings_icons.py`): Speaker 81074998399957, Monitor 86209075662257,
  Gamepad 129731405028276, Wind 128786632512479, Sliders 82529420683826, Motion 139141429649508,
  Eye 131346257064511, Calendar 83020911073367, Check 105166162388893.
- `SettingsConfig`: icons per tab/row, new copy (prompt text; Reduce motion says "Fewer animations in menus and
  panels." because it does not touch camera sway), `CONFIRM_SECONDS` 1.5, `LOOK.Icons`, `LOOK.CloseKeys`
  (Escape, ButtonB), `LOOK.Phone`; `Number` and the dark-skin colours removed. Saved keys and remote unchanged.
- `LobbyClient.SettingsScreen`: builds both panels, Esc / ButtonB closes, CLOSE label follows
  `UserInputService.PreferredInput`, phone fit, and a save that the server never confirms rolls back to the saved
  attribute after 1.5 s. Server, `PlayerDataConfig`, `PlayerDataService`, PaintUI, DailyScreen untouched.
  Backup `ServerStorage.ScriptBackups.2026-12-15_BeforeSettingsEditorialRedesign`.
- Tested in Studio Play, PC 1222 x 684: all three tabs; Ambience slider 0 / 50 / 100% (saved, `Ambience` group
  0 / 1 / 2); PLAY/SKIP saved on the server; Daily pop-up off/on saved; Reduce Motion on (hover stays 1.0) and off
  (hover 1.05); Esc closes; no script errors. Galaxy A06 (705 x 338) simulator: phone panel shown, scale 0.76, all text
  13.7 px or more, CLOSE and tabs 45.7 px tall, Audio and Gameplay tabs look right.
- Not tested: taps on phone controls (the simulator's scripted clicks miss them, so only the tab switch was done);
  iPhone; real phone; the rollback path (no rejected save produced); gamepad; respawn with Settings open; Sound
  effects and Interface at each step; awakening SKIP and the Daily pop-up flow end to end after this change.
- Known: Esc also opens Roblox's own menu (engine-reserved key), so one Esc closes Settings and opens that menu.

## 2026-12-15 (Pandu + Claude): NPC scares, not tied to anomalies (Gameplay, saved v740, not published)

- Phase 2, Aizu's "NPC jumpscares that are not tied to the car anomaly". The owner decided they are scares only, not
  clues: any customer can do them, and only the scared player sees them.
- There are three: `Neck` (the neck stretches when you look), `Turn` (the head follows you past the shoulder) and
  `Behind` (a copy of the customer stands behind you until you turn).
- New:
  - `NpcScareShared`
  - `NpcScare` assets folder and remote
  - `NpcScareService` (server picker, every 12 s, 20% chance, 150 s per-player gap, 240 s per-NPC cooldown,
    `HorrorService.Ready` gate)
  - `NpcScareController` (client)
- Small additions: `HorrorService.Claim` and `HorrorController.Shake`.
- Three ProSoundEffects audio ids. See ASSET_SECURITY_REPORT.md.
- All three were tested in Play with `Force` on the StandIn template. The automatic picker in a real shift, real
  customers and the feel are not tested.
- Details: [NPC_SCARES_HANDOFF.md](NPC_SCARES_HANDOFF.md).

## 2026-12-15 (Aizu + Claude): Daily Rewards phone layout (Lobby, saved v495, not published)

- New `StarterGui.DailyScreen.PhonePanel` (860 x 330 design, own `Fit` UIScale sized to the screen): today's reward as one large card, seven small day markers, full-width CLAIM REWARD, countdown, CLOSE. Shown instead of the desktop register when `Content.Fit.Scale < 0.5`.
- `LobbyClient.DailyScreen`: renders both layouts, claim animation runs on whichever is visible; `DailyRewardConfig`: `LOOK.Phone.Margin`, `COPY.PhoneToday` / `COPY.Mark`; the v494 compact text table was removed.
- Tested (Device Simulator, Galaxy A06 705 x 338): opens, claimable / claimed / Day 7 states render, claim works, text 15-36 px, CLAIM 55 px tall. Identity / record / bonus text and CLOSE height were raised after that run (computed 13.4 px and 46 px, not re-measured). Desktop checked unchanged. Not verified: iPhone 17 Pro (simulator clicks did not reach the buttons, so the screen was never opened there), real phone.
- Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeDailyPhoneLayout`.

## 2026-12-15 (Aizu + Claude): Daily Rewards redesigned as the Weekly Allowance register (Lobby, saved v494, not published)

- Flat 2D printed-form look for `StarterGui.DailyScreen` only: paper panel, ink rules, JOTHEM AUTO REPAIR / WEEKLY ALLOWANCE header, RECORD NO. 01/07 (from `DailyDay`, no server change), seven connected register columns with our own line-art icons, rust TODAY state, CLAIMED strip, WEEKLY BONUS on Day 7, flat rust CLAIM REWARD, NEXT RESET countdown, paper note and hazard strip.
- Changed: DailyScreen instances, `LobbyClient.DailyScreen` (render, icons, strip slide, Reduce Motion gate, compact text), `DailyRewardConfig` COPY/LOOK (reward table and rules untouched). Settings, BottomBar, TypeSheet, PaintUI and server code untouched.
- Tested with `TestOffsetSeconds`: Day 1-7 grants, duplicate refused, missed day restart, Day 7 free pull, cycle restart, states and animation. Galaxy A06 Device Simulator: fits, but text is small and CLAIM/CLOSE are under 44 px (height-limited, see brief). Not tested: Reduce Motion path, gamepad, respawn with screen open, live server.
- Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeDailyRewardsEditorialRedesign`. Brief: "Latest visual revision".

## 2026-12-15 (Pandu + Claude): the diagnosis scanner is now a tablet (Gameplay, saved v738, not published)

- Phase 2, Aizu's "Diagnosis UI becomes a dynamic tablet". The owner picked an on-screen tablet (not a 3D one held
  in the hand), so it stays readable on phones.
- **Template:** `StarterGui.DiagnosticUI.Scanner` was rebuilt as a tablet (800 x 480). The name is the same, so
  `PROCEDURE_BLOCKERS` and the hide lists still work.
  - It keeps the old look: brush frame, grain, Special Elite / Josefin Sans, and the RESCAN / BACK paint buttons.
  - `Screen.Header`: brand, then the vehicle and plate, then a link lamp (amber while scanning, green when done) and the
    battery icon.
  - `Screen.Tabs`: `TabTemplate` is cloned once per page (STATUS / VEHICLE / EVIDENCE; EVIDENCE only when the scan has
    evidence). Tap or click a tab, or press F2 / Y to cycle as before. `TabKey` shows the key.
  - `Body.StatusPage`:
    - `Car.Diagram` is a top-down car whose `Engine` and `Battery` zones light up with the worst state of their
      systems. A non-OK zone pulses. A sweep line runs over the car while it scans.
    - `Systems.SystemTemplate` gives one row per system: name, value, a bar for numbers (battery V, engine °C) and an
      OK / CHECK / FAULT chip.
    - `Codes.List.CodeTemplate` gives one red chip per fault code, or NONE.
  - `Body.ListPage` holds the old line rows for VEHICLE and EVIDENCE.
  - `Screen.Footer` holds the scan status, the progress bar and the buttons.
- **Server (`WorkshopService`):** `readings()` now also sends `States`, worked out by the new `systemStates(car)`:
  - Battery: at or below `BAD_BATTERY_MAX` is FAULT, below the new `RepairConfig.SCAN_BATTERY_WARN` (12.2) is CHECK.
  - Engine: at or above `BAD_ENGINE_TEMP_MIN` is FAULT, at or above `GOOD_ENGINE_TEMP` is CHECK.
  - Oil and electrical: anything other than `ShiftConfig.OIL_NORMAL` / `ELECTRICAL_NORMAL` is CHECK. So "LOW
    VOLTAGE" and the anomaly's "ACTIVE  NO SOURCE" show amber.
  - The thresholds stay on the server. The client only colours what it is sent.
- **Client:** `ScannerController` was rewritten for the tablet. Behaviour is the same: scan timing (`SCAN_SECONDS`
  x ReadTime), keys, distance auto-close and the rescan remote.
  - New `ShopClientConfig` keys: `SCAN_SYSTEMS` (rows, zones, bar ranges), `SCAN_RECORD_STATES`, `SCAN_STATE_COLORS`
    (7BC47F / C19B53 / C2493F), `SCAN_STATE_RANK`, `SCAN_TAB_ACTIVE`, `SCAN_BAR_SECONDS`, `SCAN_SWEEPS`, `SCAN_PULSE_*`,
    `SCAN_TOP_RESERVE` (78) and `SCAN_RESERVE_MIN_SCALE` (0.8).
  - The tablet sits below the objective banner. On short screens (phones) it gives that space up and fills the
    height instead.
  - The ORDER CHECK row (Hint class) is now a row with a chip: match is OK, plate or mileage off is CHECK, both off is
    FAULT.
- **Copy (`ShiftShared.COPY.Scanner`):** `Tabs`, `States`, `Header`.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-15_BeforeDiagnosticTablet` (old DiagnosticUI, ScannerController,
  ShopClientConfig, ShiftShared, WorkshopService, RepairConfig).
- **Tested:**
  - `systemStates` on mock cars: healthy, dead battery, charging, overheat, cooling, the anomaly, and empty.
  - In Play, with a spawned Sedan and `ScanResult` fired from a temp Script:
    - Rows appear one by one, bars fill, and the zones go red and pulse (battery case and overheat case).
    - The fault code chip shows. F2 cycles STATUS > VEHICLE > EVIDENCE. Backspace closes. No errors.
  - iPhone XR landscape preview: scale 0.81, readable.
- **Not tested:**
  - A real scan through the prompt with a real order (the server path was run in parts, not end to end).
  - Tapping tabs on a real phone.
  - Gamepad.
  - On phones the tablet may still cover the objective banner, the same as the old scanner did.

## 2026-12-15 (Pandu + Claude): tire-job car jack is now a trolley jack that pumps and lifts (Gameplay, saved v736, not published)

- Phase 2, Aizu's "Car jack: fix the motion and the model". The jack placed under the car for a tire job was an
  8-Part red block scissor jack. It was tiny and looked unlike the held jack. The user's own jack mesh is a single
  piece, so it cannot move; the owner picked the red trolley jack instead.
- **Model:** `ServerStorage.RepairTemplates.CarJack` is now built from the parts of the decor trolley jack
  `ReplicatedStorage.Shop.DecorTemplates.HydraulicJack` (already a STATIC ASSET in the asset report). No new asset.
  - Scaled 0.7. All 58 parts are anchored, non-colliding, non-query, non-touch and massless.
  - Four sub-models: `Body` (static), `Arm` (rotates), `SaddleSet` (stays level, follows the arm tip) and `Handle`
    (pumps). The main saddle plate is `SaddleSet.Saddle` and holds the old four sounds.
  - Geometry is stored as attributes on the template: `ArmPivot`, `Tip`, `SaddleTop` and `HandlePivot`, all in the
    jack's own frame (X toward the car, origin on the floor under the arm pivot).
- **RepairService:**
  - `poseJack` was rewritten. The arm angle comes from the jack point's height, and the whole jack slides so the
    saddle always stays under the jack point, which makes it roll in a little as it rises.
  - The jack stands out from the side of the car.
  - `onPump` stamps `lift.pumpAt`, and the handle dips `JACK_PUMP_ANGLE` (30°) and comes back over
    `JACK_PUMP_SECONDS` (0.3).
  - New `jackShape` reads the template once per lift.
  - Lifts with a hoist (bay lift) are unchanged.
- **RepairConfig:** new `JACK_PUMP_ANGLE = 30`, `JACK_PUMP_SECONDS = 0.3`, `JACK_ARM_MIN = -4` and
  `JACK_ARM_MAX = 70`.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-15_BeforeTrolleyJack` (old CarJack, RepairService, RepairConfig).
- **Tested in Play** (a Sedan spawned on the floor and `RepairService.PlayWheel` called from a temp Script):
  - The jack appears under `Jack_FL`, facing out from the car.
  - The cup rim meets the jack point at rest and after 3 and 6 pumps.
  - The car lifts and the wheel comes off at pump 6 (step 2 opens).
  - The handle dips to 30° on each pump and returns to 0.
  - Backspace on step 2 keeps the car up with the jack under it (same as before).
  - FR works on the other side. No errors.
- **Not tested:**
  - The full job through the nuts and lowering, and the jack clearing after it.
  - How smooth it looks to another player's client. The car and jack are still moved by the server each frame,
    as before.
  - Phone.

## 2026-12-15 (Aizu + Claude): workshop details on Daily Rewards and Settings (Lobby, saved v491, not published)

- Settings row tiles: amber numbers 01/02/03 counted per tab (SettingsScreen builds them from `SettingsConfig.COPY.Number`); the `Mark` letters were removed from `SettingsConfig.ROWS`.
- CLOSE on both screens is now an outline with no fill. Rust accents replace the bright red (instances plus `DailyRewardConfig.LOOK` Accent/FadedAccent/ClaimInk and `SettingsConfig.LOOK` TabOpen/ChoicePicked). Blueprint corner brackets added to both borders.
- Tested in a PC playtest: Settings Audio tab and Daily Rewards both shown. Not tested: phone, claimed state.
- Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeWorkshopPanels`.

## 2026-12-15 (Pandu + Claude): carried flashlight visible and brighter, blackout light removed (Gameplay, saved v735, not published)

- Phase 2, Aizu's "Flashlight". A check in Play found three problems with the F flashlight from 2026-12-09:
  - Both parts of `ReplicatedStorage.Shop.HandFlashlight` were at Transparency 1, so nothing showed in the hand.
    No script sets this; it was changed by hand at some point and not recorded.
  - The `Beam` SpotLight at brightness 4 made almost no difference inside the lit shop.
  - HorrorController's old blackout light (`Shop.Flashlight`) still turned on with the generator off and stacked
    with this one (open item from 2026-12-09).
- **Changed:**
  - `HandFlashlight` Handle and Lens: Transparency 0.
  - `Beam`: brightness 12, angle 45 (was 4 and 55). Range 48 and shadows unchanged.
  - `ShopClient.HorrorController`: removed `stepFlashlight`, `setFlashlight`, `watchPower` and their two
    variables, and the `task.spawn(watchPower)` call. The blackout no longer adds its own light; players use F.
  - Not removed: the unused template `ReplicatedStorage.Shop.Flashlight` and the `FLASHLIGHT` / `FLASHLIGHT_STEP`
    keys in `GeneratorShared`. Nothing references them now.
  - Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeFlashlightFix` (HorrorController, HandFlashlight).
- **Tested in Play (solo):**
  - F shows the flashlight lower-left in first person, and its beam lights a clear spot on the door.
  - The hand copy on the character stays hidden in first person (LocalTransparencyModifier 1).
  - With the generator's `Running` attribute set to false, the camera holds only `HandFlashlight` (no old light).
  - No new errors.
- **Not tested:** third person / other players seeing the visible model, phone.

## 2026-12-15 (Aizu + Claude): Daily Rewards and Settings on a dark scratched panel (Lobby, saved v489, not published)

- Owner reference: dark scratched surface, thin light inset border, one rule line. Both `StarterGui.DailyScreen` and `StarterGui.SettingsScreen` panels: background `121211`, grain `99310308346139` (`BDBDB8`, 0.74), new `Border` frame (UIStroke) and `Rule` frame; smoke layers and the gradient removed.
- Text and cards switched to light-on-dark (cards/rows/tabs `2A2A27`, text `E6E3DC`); CLOSE is now a light plate. `DailyRewardConfig.LOOK` and `SettingsConfig.LOOK` colours updated to match. Details in UI_DESIGN_SYSTEM "Exception: Daily Rewards and Settings".
- Tested in a PC playtest: Daily opens and reads clearly (today card red outline, BIG DAY red), Settings Audio sliders and Display checkbox look right. Not tested: claimed state after a claim, phone.
- Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeDarkPanels`.

## 2026-12-15 (Aizu + Claude): drifting darker bar smoke, Awakening Preview close button (Lobby, not published)

- Bar smoke: second layer `StarterGui.LobbyHud.BarStripBack` (same image 137941323908348, 840x140, ZIndex 0) under `BarStrip` makes it darker. New `LobbyClient.BarSmoke` (started from LobbyClient) tweens both layers sideways forever (Sine, reverses); values in `ReplicatedStorage.Matchmaking.BarSmokeConfig` (`LAYERS[name] = {Drift, Time}`).
- Awakening Preview (Studio-only tool): `Panel.CloseButton` (X just right of the panel) hides it; `AwakeningPreview.OpenButton` (paint button, left middle) brings it back. A fake pull now restores the panel only if it was open.
- Tested in a PC playtest: smoke offsets move, X closes, the tab reopens. Not tested: phone.
- Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforePreviewClose`.

## 2026-12-15 (Pandu + Claude): per-floor player footsteps (Gameplay, saved v734, not published)

- Phase 2, Aizu's "replace footsteps".
- **Sounds:** Roblox's plastic footstep loop is muted and replaced by one-shot steps that depend on the floor
  (concrete, asphalt, metal, grass).
  - They come from Kenney "Impact Sounds" (CC0), downloaded with the owner's OK.
  - The 13 sounds are uploaded to group 225192202 and all were Approved.
  - Toolbox footsteps were all rips from other games, so they were rejected. The licensed libraries had none.
- **New:**
  - `ReplicatedStorage.Shop.FootstepSounds` (templates).
  - `FootstepConfig` (material map, stride 4.6, jitter).
  - `ShopClient.FootstepController`, started from `ShopClient`.
  - Backup: `ScriptBackups.2026-12-15_BeforeFootsteps`.
- **Tested in Play:**
  - All 13 load, and the default loop stays muted.
  - Concrete steps every 0.28 s and stop when you stop.
  - Asphalt pitches lower, grass and metal are picked correctly.
  - Respawn is clean. No new errors.
- **Not tested:** by ear, two players, phone.
- Details: CLEANING_AUDIO_HANDOFF.md, "Per-floor player footsteps". Credits: CREDITS.md.

## 2026-12-15 (Aizu + Claude): lobby icon bar sits on dark smoke (Lobby, saved v486, not published)

- `StarterGui.LobbyHud.BarStrip` (ImageLabel, 780x150, bottom centre, ZIndex 1 behind `BottomBar` ZIndex 2) now shows our own smoke image `137941323908348`, made by `art/lobby-icons/make_smoke.py` (`SmokeStrip.png`). The black brush strip is gone; `BottomBar` itself has ImageTransparency 1.
- Tried and dropped the same day: full-screen haze (`BottomSmoke`) and brush + halo (`BarHaze`); both kept in `ServerStorage.ScriptBackups.2026-12-15_BeforeSmokeFloor` / `_BeforeSmokeStrip`.
- Tested: PC playtest, icons and labels readable on snow and dark floor. Not tested: phone.

## 2026-12-15 (Pandu + Claude): build mode switched off, code kept (Gameplay, saved v733, not published)

- Phase 2, Aizu's "build mode apus aja, simpen aja code nya".
- One switch: `DecorationConfig.BUILD_ENABLED = false`.
  - It hides the HUD BUILD button and unbinds B and D-pad Up.
  - It drops the DECOR tab from the laptop shop.
  - The server refuses decor purchases and every `DecorAction` except Cancel.
- The code, the UI and placed furniture stay. Set the switch to `true` to bring build mode back.
- Backup: `ScriptBackups.2026-12-15_BeforeBuildOff`.
- Tested in Play: no BUILD button, B does nothing, the laptop shows 6 tabs without DECOR, the remote refuses
  Place and Store, and the 5 placed furniture models still load. No new errors.
- Not tested: gamepad, phone.
- Details: RETAIL_DECOR_HANDOFF.md, "Build mode switched off".

## 2026-12-15 (Pandu + Claude): broom no longer sinks into the floor while walking (Gameplay, saved v732, not published)

- Phase 2, Aizu's "bug: holding the broom".
- Walking swung the right arm, so the held broom's head dipped 1.1 studs into the floor and slid sideways.
- Fix in `MaintenanceService` (new `holdBroom`) and `MaintenanceConfig.BROOM_HOLD`:
  - On equip, the broom's `RightGrip` is re-attached to the HumanoidRootPart at the idle pose.
  - The sweep swing (a `Tool.Grip` tween) still works.
  - Backup: `ScriptBackups.2026-12-15_BeforeBroomHold`.
- Tested in Play:
  - Walking and strafing keep the head at y 0.26–0.27 (it was down to -1.11).
  - Re-equip works from both the server and the client.
  - The swing still moves the broom.
  - No errors.
- Not tested: other players' view, very different avatar sizes, jumping.
- Details: CLEANING_AUDIO_HANDOFF.md, "Broom held steady while walking".

## 2026-12-15 (Pandu + Claude): cars stop for people (Gameplay, saved v731, not published)

- Phase 2, Aizu's note "cars must not pass through NPCs or players".
- Physics cars already yielded. The old kinematic mover did not: it drives flat-tyre cars, fallback cars, and the
  delivery and tow trucks, and collides with nothing.
- `VehicleService.DriveAlong`'s kinematic branch now brakes for a living, standing Humanoid within 3 studs in front
  of the car (behind it when reversing) and waits until the way is clear.
  - After 20 s of waiting it gives up and drives on.
  - The car carries the `WaitingForPeople` attribute while it waits.
  - Tunables are `VehicleConfig.PEOPLE_*`. Backup: `ScriptBackups.2026-12-15_BeforeCarYield`.
- Tested in Play:
  - Player ahead stopped the car 2.8 studs short; player behind (reverse) 3.6 short. The car went on when the
    player stepped aside.
  - A staff NPC stopped it too.
  - With the player never moving, it gave up at 20 s.
  - A physics car stopped 3.3 short without pushing the player.
  - No errors.
- Not tested: the trucks, walking customers, multiplayer, and people coming from the side in a turn.
- Details: PHYSICS_VEHICLE_HANDOFF.md, "Cars stop for people".

## 2026-12-15 (Pandu + Claude): car stuck entering bay 1 fixed (Gameplay, saved v729, not published)

- Phase 2, Aizu's note "a car entering the shop got stuck and then errored".
- **Cause:** a decor traffic cone (`Workspace.Traffic.Traffic`) stood in front of bay 1's door. Every physics car
  backing into bay 1 saw it and stopped as `Blocked`. After about 39 s the kinematic fallback slid the car in.
  - Bay 1 before the fix: 10/10 templates fell back.
  - Bay 2 was fine.
- **Fix:** the cone moved to (-81.2, 79), the pillar between the bays. No script changed. Backup:
  `ScriptBackups.2026-12-15_BeforeConeMove`.
- **Tested in Play** with the same `BayRoute` + `DriveAlong` code:
  - Bay 1: Estate, Roadster, Negotiator and Urban parked physically in 24–27 s, 0.17–0.21 studs off.
  - Bay 2: Murphy and Milano parked physically.
  - No fallback and no errors.
- **Not tested:** the full customer flow, departure, and the other 6 templates in bay 1.
- No error was reproduced for the "then errored" part.
- Details: PHYSICS_VEHICLE_HANDOFF.md, "Bay 1 blocked by a traffic cone".

## 2026-12-15 (Pandu + Claude): customers wait in the workshop (Gameplay, saved v728, not published)

- Backlog item 4. The front room became the stock room, but customers still sat there on invisible seats.
- Customers who leave their car now sit on the existing workshop bench `Workspace.Garage.Seat`, in the corner by the
  cleaning rack (x -104..-94, z 108). They face the bays and are seen by CCTV Cam01 and Cam05.
- No script changed.
  - `ShopSetup.Office.Waiting` Chair1–3 now sit exactly on the bench's left three seats, keeping their tags,
    attributes and prompts. The Model's WorldPivot moved with them.
  - `Markers.CustomerRoutes.ToWaiting` 1–3 now run from the open floor to the front of the bench:
    (-106, 100), (-101.5, 104), (-100.7, 105.6).
- The bench's own four Seats (Disabled, untagged) are left as they were. Three of them overlap our chairs.
- Backup: `ServerStorage.ScriptBackups.2026-12-15_BeforeWaitingSpot` (the old Waiting model and route).
- The scare cue work below was saved as v727.
- Tested in Play: a customer was accepted at the window, rode to the bay and walked to the bench. They sat on Chair1
  40 s after accepting, and "Call to the window" was offered. Pathfinding to the bench works from both bays. No new
  errors.
- Not tested: "Call to the window" and the walk back to the bench, three customers at once, and build-mode
  reachability with decorations.
- Not changed:
  - The radio is still at the office counter.
  - The wall clock and the `WaitingRoom` area label are still in the stock room.

## 2026-12-15 (Pandu + Claude): scare cues, jumpscares warn from their object (Gameplay, NOT saved, not published)

- Backlog item 3, second half.
- The box, bin and generator scares now build up from the object itself, instead of the room-wide Warn sound and
  flicker.
  - A 3D cue plays at the object: `BoxKnock`, `BinRattle` or `GenSputter`, from the new
    `ReplicatedStorage.Shop.HorrorCues`.
  - The object shakes, and only lights within 16 studs flicker.
  - The build-up lasts 1.4–2.2 s.
- Changed: `HorrorShared` (`CUE`, `Build`), `HorrorService` (`Scare`/`Opportunity` take a source), `HorrorController`
  (`cue`), `DeliveryService`, `GeneratorService`. Backups: `ScriptBackups.2026-12-15_BeforeScareCues`.
- New audio, all STATIC ASSET: Apartment Bumps 1 (9113134439) and Metal Drum Drag 5 (9116624884), both
  ProSoundEffects. The generator cue reuses its FailSound id.
- Tested in Play: bin, generator and box scares fired from the server. Sound at the object, shake, figure 1.5–2 s
  later, everything restored, no errors.
- Not tested: the real triggers during a shift, loudness by ear, multiplayer.
- Details: [SCARE_CUES_HANDOFF.md](SCARE_CUES_HANDOFF.md).

## 2026-12-15 (Aizu + Claude): tighter icon bar, Shop button teleports to the supply counter, Lobby v482

- Icon row packed tight like the owner's reference: buttons 108 wide with no gap, 84 px icons, labels Special
  Elite 17. Order: Settings, Daily, Shop, Quick Play, Find a Car (Rejoin when offered).
- New **Shop** button (basket icon 116454549035322, drawn by `art/lobby-icons/make_icons.py`). Pressing it fades the
  screen briefly and teleports the player to the front of the supply counter, facing it. Walking onto the pad opens
  the counter as before.
  - Marker `Workspace.SupplyBoard.ShopArrival` (invisible, tag `LobbyDestination`, attribute `Destination = "Shop"`),
    placed just outside `SupplyBoard.Zone.Trigger` so the counter doesn't auto-open on arrival.
  - `ReplicatedStorage.LobbyTravel` (`LobbyTravelConfig`, RemoteFunction `Travel`); server
    `ServerScriptService.LobbyTravel.LobbyTravelServer` checks the id, a 2 s cooldown, alive character, not in a car
    (`LobbyCar`), then `PivotTo` with a small random spread. Client `LobbyClient.LobbyTravel` (fade on
    `TransitionGui.Black`, camera turned to face the counter); blocked while any lobby screen is open.
  - New destinations: add another tagged marker and a `BUTTONS` entry in the config.
- Tested in Studio Play: Shop teleports in front of the counter, the counter opens when walking in, cooldown and a bad
  argument are refused. Not tested: two players arriving at once, refusal while in a car room, phone. Not published.

## 2026-12-15 (Aizu + Claude): lobby bottom bar is now an icon row, Lobby v481

- Owner asked for the bottom bar to look like their reference: white hand-drawn icons with a typewriter label under
  each, on a black brush strip. `LobbyHud.BottomBar` is now an `ImageLabel` (black brush `99070951188211`) holding
  icon buttons in this order: Settings, Daily, Quick Play, Find a Car, and Rejoin when a shift is waiting.
- Daily and Settings moved here from the top bar; `TopbarHud.Actions` is gone (the coins stay). The red dot on Daily
  still shows when a reward is waiting.
- Icons are our own art, drawn by script: [art/lobby-icons](art/lobby-icons) (`make_icons.py`), uploaded as images
  118847697019182 (Settings), 72737770096597 (Daily), 91125871979879 (Quick Play), 70526432971697 (Find a Car),
  111525976421853 (Rejoin). The reference game's icons were not copied.
- Labels: Special Elite 20, `EDEAE3`, title case (`LobbyCopy.Hud` and the two configs changed; rejoin reads
  "Rejoin m:ss"). Code: `DailyScreen` / `SettingsScreen` now find their button in `LobbyHud.BottomBar`.
- Tested in Studio Play: row shows, labels fit, Daily and Settings open their screens, Find a Car opens the car
  list. Quick Play and Rejoin were not clicked (they start matchmaking). Not checked on a phone. Backup:
  `ScriptBackups.2026-12-15_BeforeIconBar`. Not published.

## 2026-12-15 (Aizu + Claude): scratch pattern removed from Daily Rewards and Settings, Lobby v479

- Owner preferred it without scratches. All four `Scuff` overlays (both panels, day card template, CLAIM button)
  deleted; the black smoke stays. Checked in Studio Play. Not published.

## 2026-12-15 (Aizu + Claude): smoke and dirt on Daily Rewards and Settings, Lobby v478

- Owner wanted the white panels less plain: dirty, with black smoke. Both panels now have black smoke rising from
  the bottom, a fainter band along the top, and scratch/scuff marks (also on the day cards and the CLAIM button).
  The countdown turned light to stay readable on the smoke.
- Two Creator Store images (smoke 77913340854192, scuffs 128917415075592) went through the asset gate as STATIC
  ASSET; two more candidates were opaque and not used. All review copies deleted.
  [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), tokens in [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md).
- Checked in Studio Play: both screens, text readable, console clean apart from the usual Studio DataStore
  warnings. Not checked on a phone. Not published.

## 2026-12-15 (Aizu + Claude): Daily Rewards and Settings built, in the reference look, Lobby v476

- Built both lobby screens from the brief: `ClaimDaily` server flow, 7-day streak (missed day restarts), day 7 free
  pull credit used by the gacha, `Setting_*` keys applied (three volume groups, Reduce Motion, awakening PLAY/SKIP,
  daily pop-up), HUD buttons DAILY (red dot) and SETTINGS in `TopbarHud.Actions`.
- First pass was skinned in the lobby's dark paint style. Owner: copy the screenshot, design and font. Rebuilt in the
  reference look: light smoky panel, Montserrat, black CLOSE, red CLAIM, grey cards with dark CLAIMED strips, red
  outline on today; Settings in the same skin. Rule exception written in [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md).
- Details, tests and gaps: [DAILY_REWARDS_AND_SETTINGS_BRIEF.md](DAILY_REWARDS_AND_SETTINGS_BRIEF.md) "As built".
- Tested in Studio Play: all 7 days, resets, free pull, every setting, a real claim after the reskin; console clean
  apart from the usual Studio DataStore warnings.
- **Open:** copy `PlayerDataConfig` + `PlayerDataService` to the Gameplay place (WAJIB IDENTIK); phone check in Device
  Simulator; real midnight rollover; live server. Not published.

## 2026-12-15 (Aizu + Claude): brief for Daily Rewards and Settings (lobby), nothing built

- New [DAILY_REWARDS_AND_SETTINGS_BRIEF.md](DAILY_REWARDS_AND_SETTINGS_BRIEF.md), from two reference screenshots the
  owner sent: a 7-day login calendar with one CLAIM button, and a tabbed settings list (icon, title, description,
  checkbox / choice / slider). Both in one light paper skin with a red accent, sizes on the 1600 × 900 lobby canvas,
  buttons per the new Paint button rule.
- Found while auditing: no daily reward code exists; `Settings` (`MusicVolume`, `SfxVolume`, `CameraSensitivity`) is
  saved and mirrored as `Setting_*` attributes, but nothing applies it yet. Only one SoundGroup (`Interface`) exists.
- The profile changes touch `PlayerDataConfig` and `PlayerDataService`, which must stay identical in both places.
- **Owner:** answer decisions D1–D7 in the brief (skin, title font, centred CLAIM, pop-up before the tutorial,
  reward table and free pull, missed-day rule, settings list). Button restyle stays lobby only for now.

## 2026-12-15 (Aizu + Claude): every lobby button matches the RESUME reference, Lobby v469

- Owner asked for one consistent button style like their RESUME reference (dark bold text on a light brush, left,
  balanced margin). All 36 lobby paint buttons now use Josefin Sans Bold, uppercase without letter spacing, aligned
  left with a margin of 0.45 × height, in fixed size tiers (Hero 92, Large 84, Medium 60, Small 50, Compact 42, List
  40, Chip). Table and rules: [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md) "Paint button rule"; CLAUDE.md font rule
  updated (Special Elite is no longer used on button labels).
- Code: new `PaintUI.Button(text)`; button labels in `GachaScreen`, `SupplyScreen`, `SupplyCounter` and `RoleScreen`
  use it instead of `PaintUI.Spaced`. Headers keep the spacing.
- Screens: GachaScreen (top-right, PULL buttons, summary, cosmetics CLOSE), RoleScreen (LEAVE, BUY, R$), SupplyScreen,
  CounterScreen (menu, back, tabs, rows), LobbyHud (bottom bar, car panel, server list, rejoin, VIP prompt),
  AwakeningPreview rows. Backup `ScriptBackups.2026-12-15_BeforePaintButtonStyle`.
- Tested in Play (Studio window): gacha counter, cosmetics, class screen, car panel, bottom bar, server list; console
  clean. The supply counter was only checked by opening its screen directly (its prompt was off in this test), so its
  shop rows weren't populated.
- Not tested: a phone or the Device Simulator (the compact layouts scale these buttons), the Gameplay place (not
  changed; its buttons still use the old style).

## 2026-12-15 (Aizu + Claude): Gluttony gives a burger instead of a pouch; Envy clips loosened, Lobby v467

- **Gluttony (v467):** no more pouch. He pulls a Toolbox burger (`Gluttony.Effects.Burger`, Hexacade 10850988173,
  STATIC ASSET in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)) from his hip and presses it into your right
  hand, then pats his own belly. After the possession you raise it and take a bite (marker `Bite`, no chewing sound)
  and hold it under the title. `ClassAwakening`: pouch functions replaced by food functions; `pocketAt` aims at your
  hand. Config `CLASSES.Gluttony`: `Food`, `FoodHold`, new `Pocket` fields, third caption "Eat up. You'll thank me."
  `GluttonyPocket` and all 8 player clips rebuilt with `LiveClip`. Backup `2026-12-15_BeforeGluttonyBurger`.
- **Envy (v463):** owner said the animation was stiff. New authoring module `ClassAwakeningAuthoring.LiveClip`
  (24 fps bake, per-part lag, breathing overlay, procedural walk). All 12 Envy clips rebuilt, same lengths and markers.
  Backup `2026-12-15_BeforeEnvyLoosen`.
- **Tested in Play:** Gluttony x1 full run (hands 0.17–0.33 apart at the hand-off, burger 0.65 from the mouth point at
  the bite, frozen captures of both), six Gluttony clip rows, respawn while holding the burger, console clean. Envy x1
  full run 16.1 s, no errors; clip checks in [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md).
- **Not tested:** watching either scene by eye at full speed, a real R6 player, other avatar sizes, a phone.
- **Owner:** the clips to publish for Envy and Gluttony are these rebuilt ones. Docs:
  [GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md) "Burger gift",
  [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md) "Looser clips", Indonesian reports §16.

## 2026-12-15 (Aizu + Claude): Sloth awakening done (Phase 6: handoff and final report), Lobby v460

- New [SLOTH_AWAKENING_HANDOFF.md](SLOTH_AWAKENING_HANDOFF.md) (the short map: what it does, paths, timeline, tests,
  owner actions) and [SLOTH_AWAKENING_FINAL_REPORT_ID.md](SLOTH_AWAKENING_FINAL_REPORT_ID.md) (Indonesian). README item 26.
- Nothing in the place changed. All seven Sins now have an awakening.
- **Owner:** publish the 12 Sloth clips (`ClassAwakeningAssets.Sloth.Clips`, Save to Roblox, send the IDs for
  `CLASSES.NightOwl.Animations`) along with the other six Sins' clips, watch one Sloth run (panel row
  `PULL x1  NEW SLOTH`), then publish the place. Until the IDs are in, live skips the scene and the gacha works as normal.

## 2026-12-15 (Aizu + Claude): Sloth awakening Phase 5 (regression), Lobby v460, no changes

- The other six scenes play as before from their panel rows (lengths within 0.1 s of Envy's Phase 5 numbers); Sloth's
  title reads SLOTH / THE NIGHT OWL in 788C96.
- Respawns 2.0, 5.2, 9.3, 11.0 and 14.0 s into Sloth's scene: all clean against a snapshot of the idle lobby, and the
  keeper's E reopened the gacha each time. LEAVE right after a full scene: clean.
- The server never sees the scene (no holder, no clone, Sloth's showcase unchanged during it).
- Phone text: SLOTH 285 of 464 design px, captions 195 and 151 of 600, measured the same way as Envy (the method
  reproduces Envy's numbers).
- Not tested: two real players, a real server roll of a new Sloth, an R6 player avatar, a real phone, watching by eye.
  Details: [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) §18. Next: Phase 6 (handoff and final report).

## 2026-12-15 (Aizu + Claude): Sloth awakening Phase 4 (preview panel), Lobby v460

- `AwakeningPreviewConfig`: five Sloth pull rows (new x1, new x10 at #6, duplicate, Sloth + Envy, Sloth + Lust), a
  SLOTH CLIPS section and a SLOTH PLAYER CLIPS section (R15 and R6). Backup `ScriptBackups.2026-12-15_BeforeSlothGacha`.
- The old "PULL x1  NEW SLOTH (NO SCENE)" row now plays his scene, so it became "PULL x1  NEW BANNER (NO SCENE)": a
  new Rust banner, which must not start a scene.
- Tested in Play by clicking every new row: all 12 clips finish; x1 and x10 play Sloth; the duplicate and the banner
  play nothing; Sloth + Envy plays Sloth then Envy; Sloth + Lust plays Lust first. Nothing left behind, console clean.
- Details: [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) §17. Next: Phase 5 (regression). Not published.

## 2026-12-15 (Aizu + Claude): Sloth awakening Phase 3 (the scene), Lobby v459

- New `Sequences.TheLongWatch` and `SlothPreviews` in `LobbyClient.ClassAwakening`, plus helpers (`arc`, breath and
  snow puffs, the goggle glint, cues). No shared code changed. Backup `ScriptBackups.2026-12-15_BeforeSlothScene`.
- New `ClassAwakeningAssets.Sloth.Effects` (mist, arc trail, chest pulse, glint, breath puff, snow puff) and
  `Sloth.Audio` (all reused gated sounds plus one new one, `Snow`: Snowball Hit Nylon Jacket 5, ProSoundEffects,
  STATIC ASSET, recorded in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)). Config timing in `CLASSES.NightOwl`.
- Tested in Play with your avatar from the gacha counter (two full runs): **16.6 s** cut in to cut out (Envy 15.5,
  Gluttony 16.8; the brief's target was 11–12); the arc lands exactly on the chest pulse; 3 camera moves, peak 48°/s;
  cleanup clean; console clean. All 8 previews on your avatar, R15 and R6 (24 runs) passed; the looping preview
  resets cleanly. The long caption line was dropped (only 0.2 s readable).
- Not tested: phone, chains, respawn, LEAVE (Phase 5); the whole scene watched by eye. The panel's "NEW SLOTH (NO
  SCENE)" row now plays his scene, so Phase 4 changes it. Details in
  [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) §16.
- Next: Phase 4 (gacha and preview panel).

## 2026-12-15 (Aizu + Claude): Sloth awakening Phase 2 (the 12 clips), Lobby v454

- New `ServerStorage.ClassAwakeningAuthoring.SlothClipSpec`, `SlothReactionSpec`, `BuildSlothClips`; the 12 clips are
  in `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips` (his 4 on R6, the player's 4 for R15 and R6). Backup
  `ScriptBackups.2026-12-15_BeforeSlothClips`.
- He sits up and lifts around his seat, so it never leaves the snow. The almost-rise became a lean forward over his
  hands: planting behind his hips and pushing straight up went 0.31 into Wrath.
- Tested in Play on copies (clips frozen every 0.05 s): every clip stays inside his showcase's own overlap with Envy
  (−0.25 to −0.28, showcase −0.32) and Wrath (−0.06 or better); head lift peak 71°/s (the first build was 171°/s);
  gaze 2° from your head; the point 3.5° from your chest; your glance turns your face to the `Watch` camera. Player clips
  on your avatar, default R15 and R6: feet on the floor, ≥ 1.5 from Envy, ≥ 1.4 from Sloth. Four key poses looked at by
  eye from `Watch`.
- Not tested: the clips in the running scene. The point is foreshortened from `Watch`; Phase 3 judges it.
  Details in [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) §15.
- Next: Phase 3 (the scene, effects, sounds).

## 2026-12-15 (Aizu + Claude): Sloth awakening Phase 1 (stage, cameras, config), Lobby v450

- New `Workspace.RoleBoard.Awakening.Sloth`: `Stage.SlothStart` (his pivot, no `ReferenceScale`) and
  `Stage.PlayerMark` (-66.0, 83.32) facing him, at y 0.14 like Envy's (the snow layer doesn't collide; the floor is
  0.007). `Cameras`: `Open`, `Watch`, `Transfer`, `Final`.
- Cameras moved from the north-east to about 55° from east: from the north-east your avatar stood in front of him (a
  sweep of 216 points on him: 21 hidden at 45°, 6–8 at 55°, all by Envy on the arm that already sits in Envy). 3 moves,
  88°, peak 47°/s, each 1.6 s or longer, one direction only. Positions, framing and numbers in
  [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) §14.
- New `ClassAwakeningConfig.CLASSES.NightOwl` (Sequence `TheLongWatch`, not written yet, so `CanPlay` stays false and
  real pulls still show only the card), scale fixed at 1, the 12 clip slots at 0. New empty
  `ClassAwakeningAssets.Sloth.Clips / Effects / Audio`. Backup `ScriptBackups.2026-12-15_BeforeSlothAwakening`.
- Tested in Play with the owner's avatar on the mark: every shot captured and projected on 16:9 and a phone; config
  loads; names resolve; showcase pivots unchanged. Not tested: the shots with the real clips, the default R15 and R6
  bodies, the running scene (Phase 3).
- Next: Phase 2 (the 12 clips).

## 2026-12-15 (Aizu + Claude): Sloth awakening approved, Phase 0 audit (read only)

- The owner approved [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md) unchanged. Audit in §13; nothing changed in
  the place (measurement copies were Play-only and deleted).
- No code change needed for a Sin who never walks: with no `ReferenceScale` on his `Meet` mark, `prepare` keeps his
  clone on his own spot. Config key `NightOwl`, folders named `Sloth`.
- He is wedged in: −0.26 into Envy (north), −0.08 into the bench frame's box (south), 0.02 from Wrath. His clips must
  never move his arms outwards. Scaling his clone to the player (1.159) would put him 0.84 into Envy, so **no scale**.
- Player mark (-66.0, 83.32): 1.61 to Sloth and 1.90 to Envy with the owner's avatar. Cameras from the **north-east**:
  due north Envy hides him (4 of 11 points), due south Wrath does; north-east hides nothing.
- Sounds: everything reused except a snow press, which Phase 3 looks for through the asset gate.
- Next: Phase 1 (stage, cameras, config).

## 2026-12-15 (Aizu + Claude): Sloth awakening brief (draft, waiting for approval)

- New [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md): SLOTH "The Long Watch", the seventh and last Sin. He never
  gets up: he wakes slowly, almost rises and gives up, points two fingers from his goggles to you ("I see you"), then
  dissolves where he sits and his essence drifts slowly across into your chest. You blink, stretch and settle into his
  stillness. Target 11–12 s, no walk, no prop.
- Facts read in Studio (Edit, read only; his pose computed from the keyframes, not played on the real model): ID
  `NightOwl`, Rare, R6, sitting on the snow with his legs out and head hanging (10 s loop), Envy 2.8 north, the
  garage bench end about 1.9 south, open snow in front.
- Open question for the owner: all seven gacha roles are Sins, so the panel's "no scene" row would become a new
  banner (or be removed).
- Nothing changed in the place. Next: the owner's approval, then Phase 0.

## 2026-12-15 (Aizu + Claude): Envy awakening Phase 6, docs (done; Lobby v448, not published)

- New [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md) (the short map: what it does, paths, the scene timeline,
  tests, owner actions) and [ENVY_AWAKENING_FINAL_REPORT_ID.md](ENVY_AWAKENING_FINAL_REPORT_ID.md) (Indonesian final
  report). README item 25; the brief's header points to both.
- Nothing changed in the place.
- Owner actions: publish the 12 clips in `ClassAwakeningAssets.Envy.Clips` and send the IDs for
  `CLASSES.Envy.Animations`; watch one run (panel row `PULL x1  NEW ENVY`); publish the place (it also ships the
  respawn camera fix).
- Next: Sloth, the last Sin.

## 2026-12-15 (Aizu + Claude): Envy awakening Phase 5, regression, and a respawn camera fix (Lobby v448, not published)

- **Fix in shared code:** `LobbyClient.GachaCounter` (`Finish`) and `LobbyClient.SupplyCounter` (`finish`). A respawn
  with either counter open left the camera on the dead character's Humanoid: the camera froze and no prompt showed
  any more (keepers included). Now the saved `CameraSubject` is restored only if it is still in `Workspace`, else the
  new Humanoid. Backup `ScriptBackups.2026-12-14_BeforeRespawnCameraFix`. This explains Gluttony's "keeper stopped
  responding" open item. GACHA_COUNTER_HANDOFF.md updated.
- Regression in Play: the other five Sins' fake pulls play as before (lengths within 0.1 s, same title colours); five
  mid-Envy-scene respawns (walk, caption, mask hanging, mask crumbling, title) are clean, the server untouched; LEAVE
  after a full scene is clean.
- Real server x10 (admin coins): one batch rolled new Lust, Envy and Pride, which played Pride, Lust, Envy back to
  back; `ClassOwned_Envy` true, `Class` unchanged.
- Envy title text fits with the most room of any Sin so far (ENVY 227 of 464 design px).
- Not tested: other players watching, an R6 avatar, a real phone, the scene by eye. Details: ENVY_AWAKENING_BRIEF.md §18.
- Next: Phase 6 (handoff and Indonesian report).

## 2026-12-15 (Pandu + Claude): arrival variety, tow-ins and drivers who stay in the car (Gameplay, saved v715, not published)

- Scratched cars were saved first as Gameplay v711.
- New: each story customer arrives in one of three ways, `Drive`, `StaysIn` or `Towed`.
  - `StaysIn`: the car honks, and you talk to the driver through the window.
  - `Towed`: the existing `TowTruck` brings the car in and drops it.
  - Weights are in `ShiftConfig.ARRIVALS`; anomalies lean slightly towards the new two. Towed is only for FlatTire,
    DeadBattery and Overheating.
- Changed: `ShiftService`, `TowService` (+`Deliver`), `CustomerService`, `ShiftConfig`, `TowConfig`, `CustomerConfig`.
  New sound `ServerStorage.CustomerTemplates.DriverHorn` (ProSoundEffects 9114402205).
- Backups: `ScriptBackups.2026-12-15_BeforeArrivalVariety`.
- Play-tested:
  - StaysIn accepted, and StaysIn declined.
  - Towed FlatTire accepted. This found one bug, the truck sinking 2 studs when it parked, which is now fixed.
- Not tested: anomalous customers in the new arrivals, multiplayer, phones, other car models.
- Details: [ARRIVAL_VARIETY_HANDOFF.md](ARRIVAL_VARIETY_HANDOFF.md).

## 2026-12-14 (Aizu + Claude): Envy awakening Phase 4, gacha and preview panel (Lobby v445, not published)

- `AwakeningPreviewConfig` only (backup `ScriptBackups.2026-12-14_BeforeEnvyGacha`): five Envy pull rows (x1, x10 at
  #5, duplicate, Envy + Gluttony, Envy + Wrath), ENVY CLIPS and ENVY PLAYER CLIPS sections (16 rows), and the
  "no scene" row moved to Sloth (`NightOwl`).
- Tested in Play by clicking every new row: x1 and x10 play Envy's scene; the duplicate and Sloth rows show only the
  card; Gluttony (Epic) and Wrath (Legendary) play before Envy; all 16 clip rows finish on your avatar and the R6 dummy.
  No errors, no leftovers.
- Next: Phase 5 (regression), then Phase 6 (handoff and Indonesian report).

## 2026-12-14 (Aizu + Claude): Envy awakening Phase 3, the scene (Lobby v443–v444, not published)

- New `Sequences.TheEcho` in `ClassAwakening`, with helpers for the mask, the cues and the possession timeline, plus a
  `TheEcho` preview set. Backup `ScriptBackups.2026-12-14_BeforeEnvyScene`.
- Shared changes: `setVisible`/`fadeAway` can skip one accessory; `streak` uses `Entry.Trail` (Gluttony unchanged);
  `reset` puts the mask back.
- New `Envy.Effects` (green recolours of our own templates) and `Envy.Audio`. One new sound, `Mask` = Rust Crumbles 2
  (ProSoundEffects 9118760378), gated as STATIC ASSET and recorded in ASSET_SECURITY_REPORT.md.
- Tested in Play: three full runs from the panel's Envy row, all 8 previews on 3 rigs, preview loops.
  - Length 15.5 s. Camera: 4 moves, 102°, peak 43°/s.
  - The mask hangs, crumbles and its stream lands exactly on the chest pulse.
  - Sloth overlap no worse than the live showcase.
  - The mask is restored on loops; no errors.
- One real frame seen (the mirrored hands); other captures still render black.
- Next: Phase 4 (panel rows; the "no scene" row moves to Sloth).

## 2026-12-14 (Aizu + Claude): Envy awakening Phase 2, the 12 clips (Lobby v440, not published)

- New in `ServerStorage.ClassAwakeningAuthoring`: `EnvyClipSpec`, `EnvyReactionSpec`, `BuildEnvyClips`. 12 clips built
  into `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips`. Backup `ScriptBackups.2026-12-14_BeforeEnvyClips`.
- **Gestures changed** so they read from the side-on `Echo` camera with R6 arms. The player leans back with the chin
  up, raises their left hand palm out, then lowers it with a head tilt. Envy copies 0.5 s late, then 0.25 s late,
  then in sync, on the same (camera) side. Brief §1, §4 and §6 are updated.
- `EchoMark` moved from 3.0 to 3.5 studs (-67.5, 87.0); the `Echo` camera re-aimed to match.
- Tested in Play (clips frozen every 0.1 s on temporary copies; your avatar, the default R15 and the R6 rig):
  - the delays measured 0.5 / 0.25–0.3 / 0 s;
  - no part touches: closest 0.57 / 0.33 / 0.24, heads ≥ 2.68 apart;
  - feet on the floor.
- **Sloth:** the first turn pushed his arm 0.49 into Sloth. The arms now fold higher and the body squares up during
  the walk instead. The turn overlaps by 0.18 at most and the walk start by 0.12–0.23, for under 0.2 studs. The live
  showcase already overlaps Sloth by 0.26.
- Not seen by eye: 3D captures still render black in Play.
- Next: Phase 3 (the sequence).

## 2026-12-14 (Aizu + Claude): Envy awakening Phase 1, stage, cameras, config (Lobby v437, not published)

- Backup `ServerStorage.ScriptBackups.2026-12-14_BeforeEnvyAwakening`.
- New stage `Workspace.RoleBoard.Awakening.Envy`:
  - marks: `EnvyStart`, `SideMark` (-70.6, 87.0), `EchoMark` (-67.0, 87.0, `ReferenceScale` 1.159) and `PlayerMark`
    (-64.0, 87.0);
  - five cameras on the north side, turning one way: 4 moves, 103°, peak 42°/s, each move 1.5 s or longer, framing
    tightening after the wide shot.
- New `ClassAwakeningConfig.CLASSES.Envy`:
  - `Sequence` "TheEcho" (not written yet, so live and Studio both skip him);
  - Rare title copy, 12 animation slots at 0, `Path = { "SideMark" }`, mask settings.
- New empty `ClassAwakeningAssets.Envy` folders (`Clips`, `Effects`, `Audio`).
- Tested in Play:
  - shot framing by projecting heads, feet, hands and the mask through each camera's real FOV on 16:9 and on a
    phone, with your avatar on the mark and a temporary Envy copy (deleted);
  - raycasts: no blockers;
  - `CanPlay` true for the five finished Sins and false for Envy and Sloth;
  - Envy's showcase still loops; console clean apart from DataStore messages.
- Not checked: the shots by eye. Studio 3D captures went black again, so this waits for Phase 3.
- Details: [ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md) §14.

## 2026-12-14 (Aizu + Claude): Envy awakening, brief approved, Phase 0 audit (Lobby, read only, nothing changed)

- The owner approved [ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md) unchanged. The Phase 0 audit is in its §13.
- Found in Play:
  - his showcase pose looks **north**, away from Pride, which is the opposite of what the older handoff says;
  - the "crossed" arms are forearms held forward;
  - his hanging arms would go 0.5 into Sloth's arm.
- Brief updated to match. He keeps his arms folded, sidesteps 0.9 north and walks along z 87.0 (clear by 0.35–0.5),
  and uncrosses his arms only at `EchoMark`. Proposed marks: `SideMark` (-70.6, 87.0), `EchoMark` (-67.0, 87.0),
  `PlayerMark` (-64.0, 87.0).
- Tested on a temporary client copy, removed afterwards:
  - the mask unwelds and stays put when anchored, and its Transparency fades;
  - `ScaleTo` takes 0.19 ms per call.
- Floor flat at 0.007, north side open. Gated sounds to reuse are listed. Still needed: a mask crumble. Length estimate
  13.9 s, against a 12–13 s target.
- Studio 3D captures render normally again in Play.
- Next: Phase 1 (stage, cameras, config).

## 2026-12-14 (Aizu + Claude): Envy awakening brief written (docs only, waiting for the owner's approval)

- New [ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md): the sixth class awakening, ENVY "The Echo". He stops
  tapping his foot at Pride, walks to the player, copies three of their gestures (0.5 s late, 0.25 s late, then in
  sync), says "Nice trick. Mine now.", and possesses the player; his cracked mask hangs in the air a beat and goes
  last. The player ends in his arms-crossed pose. Target 12–13 s, Rare title card, 12 clips, no new prop.
- Facts checked in Studio (Edit, read only): the showcase model, pose, accessories, perk data, floor (snow at 0.47)
  and neighbours (Sloth 2.8 studs south, open floor north). Nothing in Studio was changed.
- README item 22 now points to the brief. Next step: the owner approves the brief (or an alternative in §12), then
  Phase 0.

## 2026-12-14 (Pandu + Claude): scratched cars, the paint polish job (Gameplay, saved v711 on 2026-12-15, not published)

- New fault `Scratched` (weight 3, rack 1). The car comes in with 3-5 scratches on one side. The player
  **Inspects the paint** (prompt at that side), **polishes** each scratch off in a close-up (hold and rub, mouse /
  finger / gamepad) using 1 **Polish compound** (new part, $20, 2 in starting stock), then **checks the paint** again.
  Pay 110.
- New: `ReplicatedStorage.Shop.PaintShared`, `ShopSystem.PaintService`, `ShopClient.PaintPolishController`, templates
  `ServerStorage.RepairTemplates.ScratchPatch` / `PaintSpot`.
- Edited: ProcedureShared, RepairShared, TycoonConfig (every part now has a `Description`, used by
  WorkshopShopController), RepairConfig, ShiftShared, WorkOrderConfig, CustomerConfig, WorkshopService,
  ProcedureService, CarBodyService, ProcedureController, ObjectiveState, ShiftController, ShopClientConfig,
  RepairController.
- Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeScratchedCars` (16 scripts, plus the first drafts of the 3 new
  ones).
- Tested in a real solo shift (forced fault, set back): arrive, accept, park, inspect, polish all 5 with the mouse,
  stock 2 → 1, verify, release, paid 186. No new console errors.
- Fixed after that test and re-played (blue Milano, 3 scratches on the door, prompt and objective worked with no
  manual help, tight close-up, Verified, stock 2 → 1, no errors): the paint prompt was switched off by `ObjectiveHighlight`
  (`PROMPT_FOCUS.KEYS` now lists `PaintPrompt`); the objective didn't refresh when the scratches appeared; one
  scratch landed on the underbody; the close-up was too wide.
- Not tested: touch / gamepad rubbing, multiplayer, other car models, running out of Polish.
- Decal: "Scratches 3" (7540518319, ropeccool), static, recorded in ASSET_SECURITY_REPORT.md.
- Details: [SCRATCHED_CARS_HANDOFF.md](SCRATCHED_CARS_HANDOFF.md).

## 2026-12-14 (Aizu + Claude): Gluttony awakening Phase 6, docs (Lobby v435, no changes)

- New [GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md): the short map. It covers what the scene does,
  where everything is, the timeline, the tests, what's untested, the review items, owner actions and versions.
- New [GLUTTONY_AWAKENING_FINAL_REPORT_ID.md](GLUTTONY_AWAKENING_FINAL_REPORT_ID.md): the final report in Indonesian.
- README item 22 now points to the handoff.
- [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md): the `Pack` sound's use and the removed pouch `Glow` light are
  updated for the possession ending.
- **Owner actions:**
  - publish the 12 Gluttony clips and send the IDs;
  - watch one run (the dissolve hasn't been seen on screen: captures rendered black this session);
  - publish the place.

## 2026-12-14 (Aizu + Claude): Gluttony awakening Phase 5, regression (Lobby v435, no changes)

- **Other Sins:** Lust 13.6 s, Wrath 12.5 s, Pride 17.2 s and Greed 16.3 s, all as before, with the right title
  colours.
- **Respawn mid-scene:** respawned during the walk, the caption, the dissolve and the title. All clean, and the
  server never had the scene folder.
- **LEAVE:** clean after a full Gluttony scene.
- **Real server x10:** rolled new Greed #4 + Sloth #7 + Gluttony #10. Greed, then Gluttony, played back to back
  (33.3 s). Server: Gluttony owned, `Class` empty, showcase untouched.
- **Second x10:** Envy only, no scene.
- **Phone text:** `GLUTTONY` fits its title box (450 of 464 design px; the tightest yet). The other lines fit.
- **Console:** 0 errors from the cinematic code.
- **Not tested:** other players watching, an R6 player, a real phone, visuals and sound by eye and ear.
- **Keeper prompt:** late in the test, the gacha keeper's E prompt stopped responding once, and a Play restart fixed
  it. A follow-up repeated every step of that session one by one in a fresh Play session (respawns mid-scene, LEAVE,
  fake and chained pulls, the admin grant, the navigation tool): 12 tries, and the prompt worked every time. No game
  code touches prompts, so it was most likely left-over test threads. No change made. See the brief §19.
- Details: [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) §19.

## 2026-12-14 (Aizu + Claude): Gluttony awakening Phase 4, gacha and preview panel (Lobby v435, not published)

- **Panel (`AwakeningPreviewConfig`):**
  - New pull rows `Pull20`–`Pull24`: x1 new Gluttony, x10 Gluttony at #3, duplicate, Gluttony #2 + Lust #7, and
    Gluttony #2 + Greed #8.
  - The "no scene" row moved to Envy (`Pull25`).
  - GLUTTONY CLIPS and GLUTTONY PLAYER CLIPS (R15 and R6).
  - Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyGacha`.
- **Fix (`ClassAwakening.pocketCues`):** the caption only runs when there is an overlay. The pouch-beat clip
  previews were logging 4 `Caption` errors.
- **Tested (Studio Play, R15, panel clicks):**
  - All 12 clip rows returned true and cleaned up (avatar, R6 dummy, Partner OFF, Front camera).
  - x1 Gluttony: 16.7 s, caption on cue, 0 errors.
  - x10 at #3: the summary is correct and `Class` stayed empty.
  - The duplicate and the new Envy have no scene.
  - Gluttony + Lust plays Gluttony, then Lust. Gluttony + Greed plays Greed first.
  - Nothing is left behind afterwards.
- **Not tested:** fade darkness at each swap (not measured), visuals by ear and eye (3D captures render black),
  and Phase 5. Details in [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) §18.

## 2026-12-14 (Aizu + Claude): Gluttony now possesses the player (Lobby v433, not published)

- **Why:** the owner's rule is that every Sin possesses the player. In v431 Gluttony shrank into the pouch instead.
- **New ending:** after the pats, he steps back and pats his belly. He dissolves in orange puffs (limbs, then body,
  then head and hat), and his pack on the floor fades with him. His orange essence streams from his torso into your
  chest and lands on the chest pulse. The pouch stays on your belt; the clasp glint is the last beat.
- **Where:**
  - `ClassAwakeningConfig.CLASSES.Gluttony`: `Bulge` and `Shrink` became `Burst`, `PackFade`, `FadeOut` and new
    `Timing` keys.
  - `LobbyClient.ClassAwakening`: `packEvents` rewritten; `shrinkInto` and `bulge` removed; `fadeAway`, `unfade`
    and `puff` added; `reset` calls `unfade`.
  - `Gluttony.Effects.Pouch`: the unused `Glow` light removed.
  - Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyPossession`.
  - Details in [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) §17.
- **Tested (Studio Play):**
  - A full run through the "PULL x1 NEW GLUTTONY" row: 16.8 s (was 17.3), events in order, and the essence arrives
    0.02 s before the chest pulse.
  - Camera: 4 moves, 100.6°, peak 41°/s. No console errors.
  - The preview loop resets him and the pack to solid and clears the puffs.
- **Not tested:**
  - Frames of the dissolve: Studio's 3D view rendered black in all captures this session.
  - Phase 4–5 items (panel rows, the other Sins after the shared-code change, LEAVE mid-scene, phones).

## 2026-12-14 (Aizu + Claude): Gluttony awakening Phase 3, the scene (Lobby v431, not published)

- `Sequences.OneMorePocket` and `GluttonyPreviews` in `LobbyClient.ClassAwakening`:
  - he leaves the pack on the floor, gets up and waddles over;
  - he clips a new pouch onto the front-right of your belt (placed from a belt raycast), shrinks into it, and the pack
    follows last;
  - the pouch bulges, glows, and the glow runs to your chest.
  Backup `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyScene`.
- `Gluttony.Audio`: 12 sounds, 4 new ProSoundEffects ones (Notice, Pat, Clip, Pack), gated and recorded as STATIC
  ASSET. `Gluttony.Effects`: orange copies of our own templates plus our own `Pouch` model.
- Tested in Play (the panel's "PULL x1 NEW GLUTTONY" row, three full runs, plus slowed previews of the pack-away):
  17.3 s; camera 4 moves, 100°, peak 41°/s; no errors. The pouch reads at the front-right of your belt from the
  `Pouch` camera once his left hand moved to his hip.
- Not tested yet: panel rows (Phase 4), the other four Sins after the shared-code changes, respawn/LEAVE mid-scene,
  real server pull, phone (Phase 5).
- Details: [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) §16.

## 2026-12-14 (Aizu + Claude): Gluttony awakening Phase 2, the 12 clips and the pouch check (Lobby v427, not published)

- New authoring modules `GluttonyClipSpec`, `GluttonyReactionSpec`, `BuildGluttonyClips`; the 12 clips are in
  `ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips` (new folder, `Effects` and `Audio` empty for Phase 3).
  Backup `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyClips`.
- The pouch position now comes from a raycast onto the player's belt at run time (your coat puts it 1.05 out, a plain
  body 0.5), so the scaled `PocketMark` is only the walk target. Numbers in `CLASSES.Gluttony.Pocket`.
- Tested in Play on your avatar, the default R15 and the R6 dummy (frozen poses every 0.1 s): his hand lands 0.04–0.11
  from the aim point at the clip and both pats; worst box overlap 0.10–0.18; heads at least 2.1 apart. Getting up
  stays above −0.02 with `glide` running; player feet stay above the floor. Your hand on the pouch: R6 0.08, R15
  0.44–0.62 (hand resting on top/side).
- Not tested: the pouch prop, shrink, pack and cameras in a running scene (Phase 3).
- Details: [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) §15.
## 2026-12-14 (Pandu + Claude): full-shift test of battery charging, new charger model (Gameplay v704, not published)

- Two real shifts in Studio: arrival, talk, accept, bay, scan, and `ProcedureService` driving the 2 steps
  (`ChargeOn` → `ChargeOff`). Both cars (Fairheaven, Roadster) ended Repaired at 12.6 V with the charger removed.
  Pressing E early on step 2 shows "Still charging: N%".
- Fixed: the charger sank into Fairheaven's body. It is now dropped onto the surface by a raycast
  (`BatteryBayService.chargerSpot`), with the spot shared with the client through the `Spot` attribute.
- Fixed: clamps didn't snap on a straight drag. The drag plane is now at post height
  (`BatteryChargeController`).
- Fixed: the camera was too close, so the black lead sat off screen. `ShopClientConfig.BATTERY_CHARGE`
  CAMERA_BACK is 1.1 and FIELD_OF_VIEW is 54.
- Fixed: the restock label on the TireDisplay and BatteryStand templates read "Fluids". It now says Tires and
  Batteries.
- One customer at a time with shoppers on: Shopper1 left before the service car came.
- Test-only edits were reverted: `ShiftConfig.FORCE_FAULT` is nil and `RETAIL_UNLOCK_SHIFT` is 2.
- Not tested: the rescan → pay → car leaves step after the charge.
- **Charger model replaced** with Sketchfab "Battery Charger" by Henry Vu (CC BY, credit in CREDITS.md).
  - In Blender: split into the box and the 2 clamps; the coiled cables and power cord were removed. 7.2k triangles.
  - Uploaded as group asset 126633735873780.
  - Template rebuilt: logic Body invisible, Shell* meshes on it, clamps as PosLead/NegLead (rotation in the joint C1),
    readout on the meter, red switch on the ON rocker. `CHARGE.REST_HEIGHT` is 0.28.
  - Played a real shift: clamps on, switch, 1% .. FULL, unclamp, Repaired, no new errors.
  - Clamps made 1.5x bigger afterwards; that size was checked in an Edit preview only.
  - Details in BATTERY_MINIGAME_HANDOFF.md.

## 2026-12-14 (Aizu + Claude): Gluttony awakening Phase 1, stage, calm cameras, config (Lobby v423, not published)

- Backup `ServerStorage.ScriptBackups.2026-12-14_BeforeGluttonyAwakening` (`ClassAwakeningConfig`).
- New stage `Workspace.RoleBoard.Awakening.Gluttony`: `Stage` (GluttonyStart, PackMark, StandMark, PocketMark with
  `ReferenceScale` 1.159, PlayerMark at (-63.5, 68.72) facing -X) and `Cameras` (Open, Rise, Pouch, Transfer, Final).
- Cameras all on the south side, turning one way only: 4 moves, 100° in all, peak 41°/s, each 1.4 s or longer, framing
  only tightens. Checked in Edit with the owner's avatar on `PlayerMark` and a standing copy of him at the owner's scale.
- `ClassAwakeningConfig.CLASSES.Gluttony` added (Sequence `OneMorePocket`, 12 animation IDs at 0). The sequence isn't
  written yet, so `CanPlay("Gluttony")` is false in Studio and live.
- Tested: config loads, every mark/camera/clip it names exists; Play: his showcase loop still plays, `CanPlay` true
  for the four finished Sins and false for Gluttony, no new console errors.
- Fixed a slip of mine: stepping his showcase animation on the real model in Edit left him posed in the saved place;
  his Motor6Ds were replaced with fresh copies and his bounding box matches the Phase 0 record again.
- Not tested: the shots in a running scene (Phase 3), the scaled `PocketMark` on R15/R6 (Phase 2 box test).
- Details: [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) §14.

## 2026-12-14 (Pandu + Claude): overhaul round 1 (warehouse rows, anomaly chance, one customer at a time, battery charging)

All in the Gameplay place, in Studio, **not saved yet, not published**. List: [OVERHAUL_BACKLOG.md](OVERHAUL_BACKLOG.md).

- **Warehouse:** stock shelves in 3 rows in the front room next to the counter (`Workspace.ShopSetup.Warehouse`
  BoxRackA/B plus the 5 shop shelves via `StartLayout`), the small stands removed, all shelves 2.2 deep. Credit in
  CREDITS.md. Play-checked by screenshot.
- **Wandering anomalies off:** Lurker, Apparition, BackLotWatcher, DoorPeek via `AnomalyConfig.DIRECTOR.DISABLED`.
- **Anomaly chance per customer:** `ANOMALY_CHANCE` 0.4, `MIN_PER_SHIFT` 1, `MAX_PER_SHIFT` 2 (replaces
  `ANOMALOUS_PER_SHIFT`). Simulated only (20k nights: 64% one, 36% two).
- **One customer at a time:** `RetailCustomerConfig.MAX_ACTIVE` 1; `ShiftService.serve` waits for shoppers to leave
  (`RetailCustomerService.WaitUntilEmpty`, max `SERVICE_WAIT_MAX` 200 s) and blocks new shoppers while a service car
  is in (`SetServiceBusy`). Compiled, **not play-tested in a shift**.
- **Battery = charging:** clamp the charger on, wait about 45 s, unclamp. Details and tests in
  [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md). Old replacement kept as `REPLACE_PROCEDURE`.
- Backups under `ServerStorage.ScriptBackups.2026-12-12_*` / `2026-12-14_*` and `TemplateBackups`.
## 2026-12-14 (Aizu + Claude): Gluttony awakening approved, Phase 0 audit (nothing changed in the place)

- Owner approved [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md) unchanged; the audit is its §13.
- Findings: he must stand up **without his pack** (the 4-stud pack runs into Lust's showcase wherever he stands near
  his seat), so the pack stays on the floor and is the last thing pulled into the pouch. Stand point (-68.5, 68.72) is
  clear at every size. The pouch clips on the **front-right of the belt** with one hand (the side of the hip is where
  the player's arm hangs; his left hand is 0.8–1.2 short), clean on your avatar, default R15 and R6. `Model:ScaleTo`
  shrinks him and the pack cheaply (0.14 ms per call). His right hand is held up beside his face, not at his mouth.
- Next: Phase 1 (stage, calm cameras, config entry).

## 2026-12-14 (Aizu + Claude): Gluttony awakening brief (waiting for approval)

- New [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md): "One More Pocket". Gluttony (Epic, `Gluttony`,
  orange E8821E) stops mid-bite, gets up off the floor with his huge pack, waddles over, clips an extra pouch onto the
  player's belt (his 4th-slot perk), then shrinks into it. 12 clips, one pouch prop, calm camera limits from the start.
- Facts checked read-only in Studio: R6, sitting on the snow floor against his pack, hat, tool belt, 7 s idle,
  neighbours Greed's bench (3.4 north) and Lust's showcase (2.7 south). Nothing built.

## 2026-12-14 (Aizu + Claude): Greed awakening done, Phase 6 docs (Lobby v420, not published)

- New [GREED_AWAKENING_FINAL_REPORT_ID.md](GREED_AWAKENING_FINAL_REPORT_ID.md) (Indonesian final report: trigger,
  scene, stage, calmer camera, clips with the paired check, coin, effects and sounds, shared changes, batches, bugs
  fixed, panel, publish status, tests done and not done, versions and backups).
- [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md) marked done; README item 21 updated.
- Owner action: publish the 12 Greed clips (plus the 13 Pride, 12 Wrath and 12 Lust clips) and send the IDs.
  Until then live players skip the Greed scene and get the normal gacha.
- Next Sin: Gluttony.

## 2026-12-14 (Aizu + Claude): Greed awakening Phase 5, regression (Lobby v420, not published)

- No place changes. Lust (13.7 s), Wrath (12.7 s) and Pride (17.3 s) fake pulls unchanged.
- Real server x10: the first batch rolled a new Greed; the real scene played (16.4 s), summary GREED NEW, server
  `ClassOwned_Regular` true with `Class` empty. A batch without a new Sin and a real x1 played no scene.
- Respawn with the coin in the air, mid-handshake and during the title: all clean. LEAVE after the scene: clean.
  The server never had the scene folder. Greed's text is shorter than Pride's, which fit on a simulated phone.
- Not tested: other players watching in a live server, an R6 player, a real phone. Details:
  [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md), "Regression (Phase 5)".

## 2026-12-14 (Aizu + Claude): Greed awakening, calmer camera (Lobby v420, not published)

- The owner found Greed's camera dizzying. It made 6 moves (377° in all, up to 186°/s), zoomed in and straight out,
  and swung across the scene and back. Now 4 moves: opens on a new close shot of Greed (the old one was blocked by
  the player's avatar), holds through the coin flip and the walk, then slower moves to the handshake, the transfer
  and the end. Measured in Play: 139° in all, 60°/s at most.
- Changed: `ClassAwakeningConfig.CLASSES.Regular.Camera`, the `Greed.Cameras.Pitch` marker, and three small guards in
  `LobbyClient.ClassAwakening` (TheDeal, Rise/Walk previews). Backup `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedCamera`.
- The owner watched it: feels good now. Details: [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md), "Camera calm-down".

## 2026-12-14 (Aizu + Claude): Greed awakening Phase 4, gacha batches (Lobby v418, not published)

- `ReplicatedStorage.ClassAwakeningAssets.AwakeningPreviewConfig`: new `GREED_DUPLICATE` and four panel rows
  (x10 new Greed at #6, duplicate Greed, Greed #2 + Pride #7, Lust #1 + Wrath #4 + Greed #8). No gacha or cinematic
  code changed. Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedGacha`.
- Tested in Studio Play (R15, panel clicks): every row; chained swaps fully black; summaries in batch order;
  duplicate and Gluttony rows play no scene; respawn mid-chain cuts cleanly and the next scene never starts.
- Not tested: a real server pull with Greed, visuals and sound by ear. Details:
  [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md), "Gacha integration (Phase 4)".

## 2026-12-14 (Aizu + Claude): Greed awakening Phase 3, the scene (Lobby v417, not published)

- `LobbyClient.ClassAwakening`: new `Sequences.TheDeal`, coin helpers (`makeCoin`, `coinTo`, `coinFlip`, `coinTrail`,
  `coinAway`), `GreedPreviews` and a `TheDeal` entry in `PreviewSets`. `glassBurst` now reads its template from
  `Entry.Burst` (Pride unchanged). `reset` also removes the coin.
- `ClassAwakeningConfig.CLASSES.Regular`: `Timing`, `FadeOut`, `Pulse`, `GlowOut`, `Sounds`, `CoinFlip`, `Burst`.
- `Greed.Effects`: GoldSpill, ChestPulse, Glint, CoinTrail and our own `Coin` part. `Greed.Audio`: two new gated
  sounds (Handshakes 2, Coin Throws 2, both **STATIC ASSET**) plus copies of Pride's; see ASSET_SECURITY_REPORT.md.
- Preview panel: `PULL x1  NEW GREED`, the no-scene row is now Gluttony, Greed clip sections.
- Tested in Play: the full scene twice (16.4 s, every cue in order, caption, title, summary, `Class` empty, nothing left
  behind), every Greed preview, the R6 dummy with Partner off, Front camera, loop mode (one coin at a time), Lust /
  Wrath / Pride previews still fine, respawn mid-scene clean, server sees no holder, no console errors.
- Not tested: visuals and sound by ear, R6 players, phone text, a real server pull, batch chains (Phase 4). Details in
  [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md).

## 2026-12-14 (Aizu + Claude): Greed awakening Phase 2, the 12 clips (Lobby v414, not published)

- New in `ServerStorage.ClassAwakeningAuthoring`: `GreedClipSpec`, `GreedReactionSpec`, `BuildGreedClips`. Built into
  `ReplicatedStorage.ClassAwakeningAssets.Greed.Clips`: 4 Greed clips and 4 player clips × R15/R6, no scripts. The
  first frame matches his showcase pose exactly.
- `DealMark` moved 0.22 back to (-65.84, 71.48): an R15 arm needs room to bend at the elbow.
- Changes the solver forced: he rises with his arms forward (his hands can't reach his knees), a shoulder roll
  replaces the chain tug, the player's handshake arm uses an upper-arm twist set per rig.
- Paired check in Play (your avatar, default R15, R6 dummy): the hands meet within 0.09–0.45 (yours at the edge of
  his fist), 4 % arm contact, 0 % elsewhere, faces 2.42+ apart, fade 0 %. Gluttony 0 % through the rise and walk;
  Pride 4 % only in the existing showcase pose. Peak joint speeds 34–432°/s after spreading the fast keys.
- Not tested: anything by eye (no scene yet), a real R6 player. Details in
  [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md).

## 2026-12-14 (Aizu + Claude): Greed awakening Phase 1, stage and config (Lobby v410, not published)

- New `Workspace.RoleBoard.Awakening.Greed`: `Stage` (GreedStart, StandMark, DealMark with `ReferenceScale` 1.159,
  PlayerMark) and `Cameras` (Establish, Pitch, Rise, Approach, Deal, Transfer, Final). Positions and shots in
  [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md).
- New `ClassAwakeningConfig.CLASSES.Regular` (sequence `TheDeal`, 12 animation IDs at 0) and empty
  `ReplicatedStorage.ClassAwakeningAssets.Greed` folders. No shared code changed.
- Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedAwakening`.
- Tested in Play: the config loads; `FindAll` skips Greed (no sequence yet); `CanPlay("Regular")` false; every
  camera projected at scales 0.95 / 1.159 / 1.40 and ray-checked. Transfer and Final moved to the player's front-left
  because Greed's body blocked them. No console errors.
- Not tested: visuals by eye, the real `prepare` (no clips yet), R6 players.

## 2026-12-14 (Aizu + Claude): Greed awakening approved, Phase 0 audit (read only, no Studio change)

- [GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md) marked approved; §12 holds the audit.
- Greed's model, accessories and seated pose solved to world space (leaning forward, hands over his knees, pouch on
  his left hip). Bench lip x -70.51 at his seat; the floor is flat from x -70 to -56.
- **Gluttony:** standing at (-69.55, 72.08) with his arms hanging, Greed's left arm box overlaps Gluttony's right arm
  by 0.26–0.54. Plan: `StandMark` about (-69.55, 72.6) and his left hand kept on the pouch until he walks off.
- **Handshake** solved for your avatar, default R15 and the R6 dummy: hands meet at waist height with Greed
  2.26 × scale in front and 0.97 × scale toward the player's right, so one scaled `DealMark` fits.
- Changes from the brief: the two-handed clasp is out of reach for straight R6 arms (0.65 short), so it becomes a
  no-contact "it's a deal" point; the coin flip goes from the left hand (pouch side) to the right hand.
- Length estimate 14–15 s. Sounds: Pride's Crown clink, Glint, Rustle and Wrath's Grab reused; Pad, Flip, Shake and
  Spill to gate in Phase 3.
- Next: Phase 1 (stage, cameras, config entry).

## 2026-12-14 (Aizu + Claude): Greed awakening brief "The Deal" (waiting for approval, no Studio change)

- New: [GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md). Greed (`Regular`) flips a gold coin, swaggers over,
  shakes the player's hand and leaves the coin in their palm, then spills away into falling gold. Title in D9A93A:
  GREED / THE REGULAR / EVERYTHING HAS A PRICE.
- Facts checked read-only in Studio: the showcase model (R6, seated leaning forward, hair on `HatAttachment`, chain on
  `NeckAttachment`, money pouch on `WaistCenterAttachment`), the pose loop, the gacha weight (1, Legendary), the
  neighbouring stages.
- README item 21 added. Next: owner approval, then Phase 0.

## 2026-12-14 (Aizu + Claude): Pride awakening Phase 6, docs and final report (Lobby v401, not published)

- New: [PRIDE_AWAKENING_FINAL_REPORT_ID.md](PRIDE_AWAKENING_FINAL_REPORT_ID.md), the Indonesian final report (same
  format as Lust and Wrath).
- [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md): status done (Phases 0–6); "Next" is now the owner steps,
  the tuning knobs and the next Sin.
- README item 20: done, clips not published yet, links the report.
- No Studio change in this phase.
- Owner: watch it (panel `PULL x1  NEW PRIDE`), then publish the 13 Pride clips (plus 12 Wrath and 12 Lust) and send
  the IDs.

## 2026-12-11 (Aizu + Claude): Pride awakening Phase 5 regression (Lobby v401 unchanged, not published)

- **Lust and Wrath:** both fake x1s play as before (13.7 s and 12.6 s).
- **Real server pulls** (admin coins): batch 3 rolled a **new Pride and a new Lust** in one x10.
  - The real chain played Pride (17.3 s), then Lust, then the summary with PRIDE / NEW.
  - Pride is owned and not equipped.
  - The server saw nothing during the scene (Pride in place with his crown and tag).
- **Respawn** during the rise, the chin lift, the glass fade and the title: all clean. The circle, the crown on the
  head and the mid-chain cases were covered in Phases 3–4.
- **LEAVE** after a Pride scene: clean.
- **Reopen and a real x1:** normal.
- **Phone (simulated iPhone 7):** the longest Pride line is 13 px and uses 202 of 302 px. The title lines are
  10–49 px and on screen. Simulator reset afterwards.
- **Nothing needed fixing.**
- **Not tested:** a real second player, a real R6 player, gamepad, visuals and sound by ear.
- Details: [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), "Regression".

## 2026-12-11 (Aizu + Claude): Pride awakening Phase 4, gacha batches (Lobby v401, not published)

- **No gacha code change needed:** Pride uses the batch system built for Wrath. Pride and Wrath are both Legendary,
  so batch position decides which plays first, and Lust plays after both.
- **New preview panel pulls:**
  - x10 new Pride at #4;
  - duplicate Pride;
  - Wrath #2 + Pride #6;
  - Pride #3 + Wrath #8;
  - Lust #1 + Pride #5 + Wrath #9.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-11_BeforePrideGacha`.
- **Tested in Play (panel clicks):**
  - x10: one scene, NEW at #4;
  - duplicate Pride and new Greed: no scene;
  - both two-class orders play in batch order, fully black between scenes, titles in their colours, summary in
    server order;
  - all three: Pride → Wrath → Lust (about 48 s), everything restored after;
  - respawn during Pride's crowning in a chain: Wrath never started, everything restored.
- **Not tested:** real server pulls with Pride, visuals and sound by ear.
- Details: [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), "Gacha integration".

## 2026-12-11 (Aizu + Claude): Pride awakening Phase 3, scene, crown, effects and sounds (Lobby v400, not published)

- **`Sequences.TheAppraisal`** (about 17.1 s):
  - throne → monocle glint;
  - he rises → walks to the circle → side-steps round the player facing them;
  - chin lift with the caption → takes his crown → sets it on the player's head;
  - he breaks into cyan glass from the limbs to the head, monocle last;
  - the crown turns to light into the player's chest → pulse → a glint in their eye → title PRIDE.
- **New code in `LobbyClient.ClassAwakening`:**
  - `walk` can face a point and use another stride clip (Lust and Wrath unchanged);
  - `circleWalk`;
  - the crown hand-off: `crownOf`, `holdCrown`, `crownOn` (resized to the player's head, own hat hidden on the proxy
    only), `crownHome`;
  - `glint`, `crownTrail`, `glassBurst`;
  - `PridePreviews`.
- **Assets:** `Pride.Effects` (GlassBurst, ChestPulse, Glint, CrownTrail) and `Pride.Audio`.
  - 3 new gated sounds, all **STATIC ASSET**: Pad 9125674114, Glint 9116223893, Crown 9125616884.
  - 7 copied from Lust.
  - No library dress-shoe step was found, so Lust's step is pitched up.
- **Preview panel rows added early:**
  - `PULL x1 NEW PRIDE`;
  - the no-scene row is now Greed;
  - Pride clip rows.
- **Clip fix:** `PlayerChinReaction` is now 4.0 s, so the proxy no longer drops to its default pose before the
  pride reaction.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-11_BeforePrideScene`.
- **Tested in Play:**
  - three fake pulls, every cue in order;
  - the crown sits on your head (0.13 from the hat attachment) and the real Pride keeps his;
  - summary NEW, no auto-equip;
  - the server never sees the scene;
  - every Pride preview, including the R6 dummy and Partner OFF; Lust and Wrath previews still work;
  - loop mode resets the crown;
  - respawn during the circle and with the crown on: both clean;
  - no console errors.
- **Not tested:** visuals and sound by ear, R6 players, phone, a real pull, batches with Wrath/Lust.
- **To review when watching:** the length (17.1 s, longer than Lust and Wrath) and the crown sliding about 0.45 onto
  the head.
- Details: [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), "Scene".

## 2026-12-11 (Aizu + Claude): Pride awakening Phase 2, clips (Lobby v396, not published)

- **13 clips** in `ReplicatedStorage.ClassAwakeningAssets.Pride.Clips`, no scripts. Built from
  `ServerStorage.ClassAwakeningAuthoring.PrideClipSpec`, `PrideReactionSpec` and `BuildPrideClips`.
  - Pride: Rise (from the real throne pose), InspectWalk, **SideStep** (new), Verdict (markers Chin, Line, Lift,
    Crown), GlassFade.
  - Player, R15 and R6: ScrutinyWait, ChinReaction, PrideReaction, PrideIdle.
- **Design changes found by measuring** (details in the handoff):
  - Pride is now **10 % taller** than the player (`Scale.PerShoulder` 1.1 / 3.82). At the same height his straight
    R6 arm can't put a crown on their head.
  - He **circles facing the player with a side-step**. Walking forward, his 4-stud-wide R6 body went through them.
  - The circle now goes round the player's left side first and is 3.0 wide at the sides.
  - The verdict is in front of the player, offset so his right arm lines up with their face.
  - Markers' `ReferenceScale` is 1.276.
  - No hand to the monocle (a straight arm can't reach his face). He leans in and peers instead.
- **Paired check in Play** (your avatar / default R15 / default R6):
  - circle overlap 0 / 4 / 10 %;
  - hand to chin 0.42 / 0.36 / 0.26;
  - crown gap 0.46 / 0.45 / 0.51;
  - his body in the player 0–2 %;
  - faces at least 1.70 apart;
  - the fade is clean.
- **Peak joint speeds:** 70–357°/s.
- **Not tested:** visuals, and the clips inside a real scene (Phase 3).
- Details: [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), "Clips".

## 2026-12-11 (Aizu + Claude): Pride awakening Phase 1, stage and config (Lobby v393, not published)

- **Stage:** `Workspace.RoleBoard.Awakening.Pride`, with `Stage` and `Cameras` folders.
  - Markers: `PrideStart`, `StandMark`, `PrideWaypoint01`–`06` (the circle), `VerdictMark` and `PlayerMark` at
    (-64.5, 76.13).
  - Seven cameras: Establish, Appraise, Rise, Circle, Verdict, Transfer and Final.
- **Config:** `ClassAwakeningConfig.CLASSES.Inspector` (sequence `TheAppraisal`, colour 3FC8E8, all 12 animation IDs
  at 0). Empty `ClassAwakeningAssets.Pride` folders.
- **Code:** `route` now scales waypoints that have `ReferenceScale` around the player, like the meeting point. Lust is
  unchanged.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-11_BeforePrideAwakening`.
- **Tested in Play:**
  - The route is 14.84 studs and takes 4.27 s for your avatar. The closest it comes to the player is 2.22.
  - Fixed: the walk from the bench came within 2.17 of the player. A new first waypoint makes it touch the circle
    instead.
  - Every camera frames its targets with no wall in the way. Rise and Transfer were re-aimed.
  - Pride is skipped by `FindAll` until his sequence exists.
  - Lust's and Wrath's walk previews still work.
- **Not tested:** visuals, the real `prepare` for Pride (it needs clips), R6 players.
- Details: [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md).

## 2026-12-11 (Aizu + Claude): Pride awakening approved, Phase 0 audit (Lobby, read only)

- The owner approved [PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md) ("The Appraisal") unchanged. The audit is in
  its §12. Nothing was changed in Studio.
- **Pride's model:** `Showcase.Inspector`, R6, pivot (-71.49, 0.5, 76.13).
  - Throne pose: leaning back 8°, chin up about 22°, left arm along the backrest.
  - `GoldCrown` on `HatAttachment` (mesh 1078075) and the monocle over his right eye. No scripts.
- **Floor:** flat and open from the bench to x -57 between z 70 and 82. Only invisible, non-colliding parts are there
  (the class pad, snow, the spawn). The bench lip is at x -70.18, the same as Wrath's.
- **Length:** the brief's circle around the player is about 15 studs, which would make a 15–16 s scene.
  - Default for Phase 1: a three-quarter circle (about 13.5 studs, around 4.3 s).
  - The verdict happens from the player's front-left.
  - That makes the scene about 14–15 s.
- **New code needed:**
  - circle waypoints that scale with the player;
  - the crown hand-off (head → hand → the proxy's `HatAttachment`, resized to the proxy's head, with the proxy's own
    hat hidden locally);
  - a glint effect;
  - `Sequences.TheAppraisal`.
- **Preview panel:** the "no scene" row moves from Pride to Greed.
- **Sounds:**
  - Lust's Cloth Rustle, Shimmer, Wisp, Beat, Pulse and Title can be reused.
  - A pad, a glass glint, a dress-shoe step and a crown clink still need finding and gating.

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 6 (docs) and the Pride brief

- **Wrath is done** (Phases 0–6, Lobby v390, not published). Nothing changed in Studio in this step.
  - New final report in Indonesian: [WRATH_AWAKENING_FINAL_REPORT_ID.md](WRATH_AWAKENING_FINAL_REPORT_ID.md).
  - [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md): status set to done, stale Phase 1 notes fixed, and the
    "Next" list now holds only the owner's steps and the tuning to do if it shows when watched.
  - README item 19 updated.
- **Owner, still to do:** watch and listen (preview panel, "PULL x1 NEW WRATH"), then publish the 12 Wrath clips in
  `ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips` and send the IDs. Lust's 12 clips are still unpublished too.
- **Next Sin:** draft brief [PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md), "The Appraisal". Pride looks the
  player over through his monocle, stands, walks a slow inspection circle around them, lifts their chin and sets his
  crown on their head, then breaks into cyan glints. Waiting for the owner's approval before Phase 0.
  - Facts checked in Studio (Edit, read only): `Showcase.Inspector`, R6, pivot (-71.49, 0.5, 76.13), throne pose,
    animation 81025351603559 (8 s), GoldCrown and MonocleAccessory, colour 3FC8E8.
  - Planned order after Pride: Greed, Gluttony, Envy, Sloth.

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 5 regression (Lobby v390 unchanged, not published)

- **Real server pulls:** 10 x10 batches with admin coins (3,600 per x10).
  - **Batch 1:** a new Lust plus a duplicate. The Lust scene played once.
  - **Batch 10:** a new Wrath #2 plus a duplicate Wrath #7. The Wrath scene played once.
  - **After the Wrath batch:**
    - Wrath owned;
    - +300 XP for the duplicate;
    - not equipped;
    - summary NEW / DUPLICATE;
    - server and client data match.
- **Respawn** during the rise, walk, grab (caption showing) and title: all clean. The fade and chain cases were covered
  in Phases 3–4.
- **LEAVE:** clean.
- **Reopen and a real x1:** normal.
- **Server check during a client's Wrath scene:** nothing changes for anyone else.
- **Phone (simulated iPhone 7):** the longest Wrath line is 13 px and fits. The title lines are 10–49 px and on screen.
  Simulator reset afterwards.
- **Nothing needed fixing.** The only bug found in this work was the ambience volume, fixed in Phase 4.
- **Not tested:** a real second player, a real R6 player, gamepad, visuals and sound by ear.
- Details: [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md), "Regression".

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 4, gacha batches and preview panel (Lobby v390, not published)

- **Gacha:** every new class with a scene now plays in one batch, rarest first, then by batch position.
  - New `ClassAwakening.FindAll` and `RARITY_ORDER` in the config.
  - `GachaScreen.awaken` takes a list.
  - Scenes chain under one black screen (`Play` with `Hold`, then `ClassAwakening.Release`).
  - So a x10 with a new Lust and a new Wrath plays Wrath, then Lust, then the normal summary.
- **Bug fix:** chaining two scenes left the ambience stuck at 0.063 (it should be 0.10).
  - `duck` now remembers the real volume while a restore is still running.
  - This also covers Lust.
- **Preview panel** ("AWAKENING PREVIEW"):
  - new Wrath fake pulls: x1, x10 at #8, duplicate, and Lust + Wrath x10;
  - x1 new Pride as the "no scene" check;
  - a WRATH CLIPS section and a WRATH PLAYER CLIPS section (R15/R6).
  - Rows can now name their class.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-11_BeforeWrathGacha`.
- **Tested in Play:**
  - Lust + Wrath x10: Wrath then Lust, fully black between them, each title in its own colour, server order kept in
    the summary.
  - Wrath x10: one scene.
  - Duplicate Wrath / new Pride: no scene.
  - Wrath clip rows, including the R6 dummy.
  - Respawn during the chain: Lust never started, everything restored.
  - Ambience back to 0.100 after a chain.
- **Not tested:**
  - a real server pull that rolls both classes;
  - visuals and sound by ear.
- Details: [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md), "Gacha integration".

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 3, scene, embers and sounds (Lobby v388, not published)

- **`Sequences.WardensOath` in `LobbyClient.ClassAwakening`**, about 12.5 s:
  - rumble, then black;
  - he rises from the bench with a creak, gliding to `StandMark`;
  - a heavy walk;
  - the shoulder grab, with the heartbeat and the caption line;
  - embers, and a trail down his arm into the player's chest;
  - the red pulse while he fades, gripping arm last;
  - the WRATH title in D8392E.
- **Also in `ClassAwakening`:** the new helpers `glide`, `chestPulse`, `emberTrail` and `setEmitters`, and per-sequence
  preview sets. The Wrath preview routines are Rise, Walk, Grab, GrabReaction, Fade, FuryReaction, Wait and Fury.
  Lust's are unchanged.
- **`ClassAwakeningConfig.CLASSES.Wrath`:** Timing, RiseMove, FadeOut, EmberFrom, TrailFrom, Pulse, GlowOut and Sounds.
- **`StandMark`** moved to -69.55 so his legs clear the bench lip.
- **Effects:** `Wrath.Effects` (EmberBurst, ChestPulse, EmberTrail), recoloured copies of Lust's.
- **Audio:**
  - `Wrath.Audio`: Rumble, Creak, Grab, Ignite and Surge, new from ProSoundEffects, gated as **STATIC ASSET**.
  - Step, Beat, Pulse and Title copied from Lust.
  - Recorded in ASSET_SECURITY_REPORT.md.
- **Tested in Play:**
  - **Fake x1 new Wrath, twice:** every cue on time, the summary "WRATH / NEW", no auto-equip.
  - **Bench clearance:** checked with raycasts on the real cushion.
  - **Wrath previews:** all 9, including the R6 dummy, Partner OFF and the Front camera.
  - **Lust's hug preview:** still works.
  - **Respawn during the fade:** clean.
- **Not tested:**
  - visuals, and sound by ear;
  - the per-step camera shake (left out);
  - R6 players and phone text;
  - a real server pull;
  - the x10 that has both a new Lust and a new Wrath.
- **Note:** the preview panel's "PULL x1 NEW WRATH" row now plays Wrath (Phase 4 relabels it). Live still skips
  Wrath until the owner publishes its 12 clips.

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 2, 12 animation clips (Lobby v386, not published)

- **New authoring modules** in `ServerStorage.ClassAwakeningAuthoring`: `WrathClipSpec`, `WrathReactionSpec`,
  `ReactionRig` (shared R15/R6 pose helpers) and `BuildWrathClips`. Lust's files weren't changed.
- **12 KeyframeSequences** in `ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips`, with no scripts:
  - Wrath: Rise, Walk, ClaimGrab, EmberFade.
  - Player, R15 and R6 each: FaceWait, GrabReaction, FuryReaction, FuryIdle.
- **`GrabMark`** moved to (-64.45, 79.60) so his right arm lines up with the player's left shoulder.
- **Paired grab tested in Play**, playing both sides together and sampling every 0.05 s:
  - **Your avatar:** palm 0.33 from the shoulder, no overlap while reaching, at most 0.06 while holding, face clear.
  - **Default R15 / R6:** 0.21 / 0.27 box overlap at one breath.
  - **No snapping** in any clip.
- **Not tested:**
  - visuals (screenshots black);
  - how the shoulder pads look with the raised arm;
  - the rise against the bench, which comes with the Phase 3 sequence.
- **Owner action:** none yet. Publish the 12 Wrath clips when the scene is approved.
- Details: [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md), "Clips".

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 1, stage and per-class support (Lobby v382, not published)

- New `Workspace.RoleBoard.Awakening.Wrath`:
  - `Stage` (WrathStart, StandMark, GrabMark at -64.30 with ReferenceScale 1.16, PlayerMark at -62.00 facing -X);
  - `Cameras` (Establish, Rise, Advance, Claim, Transfer, Final).
- New empty `ReplicatedStorage.ClassAwakeningAssets.Wrath` with `Clips`, `Effects` and `Audio` folders.
- `ClassAwakeningConfig`:
  - Lust gains `Color`, `Marks` and `ProxyClips`.
  - New `CLASSES.Wrath` entry: copy, lines, 12 animation slots at 0, clip names, marks, cameras.
- `LobbyClient.ClassAwakening` now works per class:
  - stage folder per class, marker names from the config, clip list from the config;
  - `scene.Lust` renamed to `scene.Sin`;
  - `Find` skips classes with no sequence;
  - the title colour comes from the config.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-11_BeforeWrathAwakening`.
- **Tested in Play (R15):**
  - Lust: a fake x1 cinematic (same length, about 13.7 s), the hug preview, and a reaction preview with Partner OFF.
  - `Find` and `CanPlay` for Wrath / Lust / duplicates.
  - The Wrath preview reaches its stage, proxy and clone, then stops at the missing clips (expected).
  - Placement: grab distance 2.30, face gap 0.46, the hand reaches the front of the shoulder (1.61 of 1.83).
  - Every camera frames its targets. `Rise` and `Advance` were moved so the player doesn't block him.
- **Not tested:** visuals (screenshots render black), R6 players.
- **MCP quirk:** `multi_edit` with `replace_all` reported success but changed nothing. I used separate edits instead.
- Details: [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md).

## 2026-12-11 (Aizu + Claude): Wrath awakening Phase 0 audit (read only, no Studio changes)

- The owner approved [WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md) unchanged, including the x10 rule (new
  Lust + new Wrath: play both, Wrath first).
- Audit written in the brief, §12:
  - **Wrath's model and pose:** R6, seated with legs 76°, the pivot 0.5 above the floor. The shoulder pads and the 3D
    face are the clipping risks.
  - **The route:** open floor in front of the bench, a straight route along z 80.2 that clears Pride and Sloth, and
    proposed marks.
  - **Lust-only code:** the parts of `ClassAwakening`, `GachaScreen`, the preview panel and the authoring files that
    are tied to Lust and have to become per-class, with Lust's behaviour unchanged.
  - **Sounds:** Beat, Step, Pulse and Title can be reused. `HorrorSounds.Heartbeat` exists only in the Gameplay
    place.
- Next: Phase 1 (stage markers, Wrath clone, per-class stage support).

## 2026-12-11 (Aizu + Claude): Wrath awakening brief drafted (docs only, nothing built)

- New [WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md): "The Warden's Oath". Wrath stands up from the bench,
  walks straight at the player, grabs their shoulder face to face, and his rage passes into them as embers. Trigger
  `Role` / `Wrath` / `New`; 12 clips; reuses the Lust awakening system.
- Facts checked in Studio: `Showcase.Wrath` is R6, sitting on bench seat 4 at (-71.49, 0.5, 80.18), showcase
  animation 77183846910039, colour D8392E.
- Waiting on the owner: approval or edits to the brief, and the choice for an x10 that has both a new Lust and a new
  Wrath (proposed: play both, Wrath first).
- No Studio changes. Only Lust has a cinematic so far; the other five Sins have no brief yet.

## 2026-12-11 (Aizu + Claude): Lust Awakening Phase 5 regression + Phase 6 (Lobby v380, not published)

- **Real server pulls** (admin coins, Studio saves nothing): a new Lust plus a duplicate Lust in one x10 played 1
  cinematic. Lust was owned but not equipped, and coins were charged once. Later duplicates played none.
- **Respawn** during the walk, the hug and the possession: clean.
- **LEAVE**, reopen and pull: normal.
- **Server-side isolation:** confirmed.
- **Fix:** the black `AwakeningFade` frame could stay `Visible` (invisible) after cleanup. It now hides on the
  tween's `Completed`.
- **Fix (phone):** on an iPhone 7 the overlay text was about 6–8 px. `Content.Awakening.Caption/CaptionShade/Title`
  got a `TouchScale` UIScale, scaled 1.6/1.6/1.7 when `Content.Fit.Scale < 0.5` (config `COMPACT_FIT`,
  `COMPACT_SCALE`). The text is now about 11–13 px.
- **Not tested:** a real second client, gamepad input, visuals by screenshot (the 3D view captures black), sound
  by ear, published animation IDs.
- **Docs:** the handoff's Phase 5 table, and the final report in Indonesian:
  [LUST_AWAKENING_FINAL_REPORT_ID.md](LUST_AWAKENING_FINAL_REPORT_ID.md).

## 2026-12-10 (Aizu + Claude): Lust Awakening: sound effects (Lobby v379, not published)

- **Added `ReplicatedStorage.ClassAwakeningAssets.Lust.Audio`**, 9 non-voice sounds:
  - Drone, Open, Step, Grab, Beat, Wisp, Pulse and Shimmer, all from the Pro Sound Effects and APM licensed
    libraries;
  - Title, a copy of the existing GachaRevealBoom.
  - All passed the AssetReview gate as STATIC ASSET. Details in
    [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md).
- **`LobbyClient.ClassAwakening`:**
  - `sound()` plays a local 2D clone inside the scene folder.
  - A heartbeat loop runs from the hug to the pulse.
  - Footsteps are synced to the walk clip's contacts.
  - The drone and title fade at the end.
  - The audio preloads in the background.
  - Clip previews play the matching sounds.
- **Config:** timings in `ClassAwakeningConfig.CLASSES.Medium.Sounds`; volumes on each Sound.
- **Tested in Play:** fake x1 played every cue once, in order.
  - Open 0.1 s, Grab 6.1 s, Shimmer 8.5 s, Wisp 8.6 s, Pulse 9.2 s, Title 10.1 s.
  - 5 steps and 8 heartbeats.
  - The Dissolve preview plays its cues. No console errors.
- **Not tested:** the actual sound. Nobody has listened to it yet, so judge it in Play.

## 2026-12-10 (Aizu + Claude): Lust Awakening: livelier clips, player never frozen (Lobby v378, not published)

- **Feedback:** "still stiff, the player stays frozen". The player copy used to hold the first frame of the hug
  reaction for about 6 s, and the last frame of the possession reaction for about 4 s.
- **New player clips:**
  - `PlayerWaitIdleR15/R6`: a 4 s loop of breathing, weight shift and looking around, before the hug.
  - `PlayerAwakenedR15/R6`: 4.6 s; he looks at his hand, clenches a fist, then stands tall with a smirk, under the
    title.
  - Clips are now 12; the owner must publish all 12.
- **Player hug and possession reactions:** full body, with a knee dip, a flinch, a fidget, trembles, an arch,
  convulsions and a fold.
- **Lust clips:** hip pops in the turn, a sneaky creep walk, nuzzle and rock during the hug hold (no static hold), and
  a back arch before the rise.
- **Code:**
  - `ClassAwakening` plays wait → hug reaction (Hug marker) → possession → awakened (`Settle` marker).
  - New preview keys `Wait` and `Awakened`; 4 new preview buttons.
  - Config gains `ReactBlend` / `AwakenBlend` and 4 animation IDs (0).
- **Backup:** `ServerStorage.ScriptBackups.2026-12-10_BeforeLivelierClips` (authoring, controller, configs, the old
  8 clips).
- **Tested in Play:**
  - fake x1: the player moved in every sample, the track order was right, and the summary was normal;
  - hug fit: the hand stays on his shoulder (0.62–0.77) and the head gap is 1.07–1.29 (his head turn was cut from
    31° to 18°);
  - the awakened and wait buttons (R6 dummy).
- **Not verified:** how it looks (the 3D view still captures black).
- **Camera note:** the earlier "camera stuck Scriptable after respawn" was the MCP tool resetting the camera, not the
  game.

## 2026-12-10 (Aizu + Claude): rain and puddles, announced by the radio (Gameplay v671, not published)

- **When it rains:**
  - Each night has a 45% chance of rain (`WeatherShared.CHANCE`).
  - 40-200 s into the shift, the radio says "Dispatch to all units. Rain on the highway, visibility is poor." The
    rain fades in 20-35 s later.
  - It rains light (0.55) or heavy (1) for 200-420 s, so it runs across several customers. It stops when the
    shift ends.
  - The line was removed from the random `RulesShared.DISPATCH.LINES.Calm` pool, so the radio never forecasts rain
    that does not come. With the radio off, the rain still comes, unannounced.
- **Owners:**
  - `ServerScriptService.ShopSystem.WeatherService` (`Begin` / `Stop` / `Force`), called by `ShiftService` next to
    `DispatchService`. It writes `State` attributes `RainLevel` (0-1) and `RainSeed`.
  - Config: `ReplicatedStorage.Shop.WeatherShared`.
  - Client: `ShopClient.RainController`.
  - Templates: `ReplicatedStorage.Shop.WeatherAssets` (RainCell + Ground, Puddle, RainSound). The rates, sizes and
    volume are read off the templates.
- **How it looks:**
  - Rain falls in an 11x11 grid of 8-stud cells around the camera. A cell rains only if all 5 sample points under
    it have open sky, so no rain falls through roofs. The rain still shows from inside (through the gate) and on
    CCTV cams mounted under eaves.
  - Ripples and splashes show only on flat, solid ground.
  - 8-14 puddles appear in `Markers.Areas.Forecourt`, placed from the server seed, so every player sees the same
    ones. They grow wetter during the rain and dry about 90 s after it stops, then everything is destroyed.
  - The rain sound goes in the Ambience group, so it ducks during scares. Indoors it plays at 45% volume through
    the `Muffle` EQ.
- **Assets:**
  - Ripple 9872919636 and splash 9873202830, from ANMU `RainSplash`, are 4x4 flipbooks.
  - Gloss 130519966092491 is from the Solova `Genangan`.
  - Sound 9112858162 is from Pro Sound Effects.
  - The rain streak is the built-in sparkles texture.
  - The Creator Store model "Heavy Rain Effect Sky Weather Particle 2" (140549225425678) said "No scripts" but hid a
    Script with its own GUI and input inside its emitter. It was deleted on insert. Do not use it.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-10_BeforeRain` (ShiftService, RulesShared, ShopClient).
- **Tested (Play, 1 client, `WeatherService.Force`):**
  - Forced rain gave 61 open cells outside and 0 cells over the building.
  - 14 puddles appeared.
  - Indoors the sound was at 0.27 and muffled.
  - Rain, puddles and ripples showed on CCTV Cam01.
  - After a stop, rain and sound were gone in about 14 s, and RainFx and the sound were removed by 106 s.
  - No errors.
- **NOT TESTED:** the natural forecast, then rain, on a real night (random delays up to about 4 min), and two
  players at once.

## 2026-12-10 (Aizu + Claude): Lust Awakening Phase 4 (gacha hook) + Studio animation preview panel (Lobby v376, not published)

- **`LobbyClient.GachaScreen`:**
  - New `Awakening` state between Revealing and Results.
  - After the tokens land and the reveal plays, a strict new Lust (`Role` / `Medium` / `New`) runs the cinematic
    once per batch and once per client session. PULL and LEAVE are disabled during it.
  - Afterwards: the normal result line, the normal summary, and state Results.
  - `abort()` cancels the cinematic.
  - Studio-only `GachaScreen.Preview(results)` runs the real reveal with a fake result (no grant).
- **`LobbyClient.ClassAwakening`:**
  - The camera now goes through a `View`: the gacha counter in the real flow, or its own Scriptable camera in the
    preview.
  - New: `CanPlay` (the live game skips while any clip ID is 0) and `Preview(classId, key, options)`.
  - Speed scaling for clips, walk and camera moves.
- **Config:** `ClassAwakeningConfig` gains `START_DELAY` 0.9 and `RETURN_SHOT`.
- **New, Studio-only preview panel:**
  - `StarterGui.AwakeningPreview` and the LocalScript `StarterPlayerScripts.AwakeningPreview`.
  - Config in `ClassAwakeningAssets.AwakeningPreviewConfig`; rigs in `ClassAwakeningAssets.PreviewRigs`
    (R15/R6 default dummies, 0 scripts).
  - Buttons: 4 fake pulls, all 8 clips, speed, loop, partner, camera angle, stop.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-10_BeforeAwakeningGacha`.
- **Tested in Play:**
  - every clip button;
  - the R6 dummy, loop, stop and angles;
  - fake x1 and x10 new Lust (1 cinematic, summary in order);
  - duplicate Lust and new Wrath (no cinematic);
  - respawn mid-hug (clean).
- **Not tested:**
  - anything visual (the 3D view captures black);
  - a real paid pull;
  - a second player, phone, gamepad;
  - respawn during the approach and the possession.
- **Still needed:** the owner publishes the 8 clips. Details:
  [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).

## 2026-12-10 (Aizu + Claude): Lust Awakening: whisper sound removed (Lobby v373, not published)

- On the owner's request ("so bad"), removed `ClassAwakeningAssets.Lust.Audio` (Whisper and Breath, both
  9126213995). They are moved to `ServerStorage.ScriptBackups.2026-12-10_RemovedLustWhisper`.
- `LobbyClient.ClassAwakening`: removed `playSound` and both calls. `ClassAwakeningConfig`: removed `BreathAt`.
- The whispered line stays as a caption. The scene now has no sound of its own; the ambience is still ducked.
- **Tested:** the module compiles in Edit, and no references to the sounds remain. Not replayed in Play.

## 2026-12-10 (Aizu + Claude): Lust Awakening, Phase 3: the cinematic controller (Lobby v372, not published)

- **New:**
  - `LobbyClient.ClassAwakening`: `Find`, `Play`, `Cancel`, `IsPlaying`, with a registry of sequences.
  - `ReplicatedStorage.ClassAwakeningAssets.ClassAwakeningConfig`.
  - Effect templates `Lust.Effects`: PurpleMist with Mist and Motes, SoftTrail, ChestPulse.
  - `Lust.Audio`: Whisper and Breath, both the approved 9126213995.
  - In `StarterGui.GachaScreen`: `AwakeningFade` and `Content.Awakening` (the caption, and the title on a brushed
    plate).
  - Full details: [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).
- **Changed:**
  - `GachaCounter` gained `Frame`, `Cut`, `CutTo` and `HideSelf`, all in the existing render step. Existing calls are
    unchanged.
  - Camera markers `Hug` and `Possession` re-tuned.
- **Not wired into the gacha yet** (Phase 4). No laugh: no licensed clip exists.
- **Tested (Play, 1 client, standalone run with separate instances of the modules):**
  - A full run of about 14 s, then full cleanup.
  - A cancel during the hug restores everything at once.
  - A missing camera marker gives `false` with no visual change.
  - `Alive()` turning false cancels the scene.
  - Screenshots of the opening shot, the whisper caption, the title and the possession lab.
  - No errors in the console.
- **NOT TESTED:**
  - the mist and motes on her head, and the title plate, on screen (the 3D view captured black at the end);
  - the real gacha path, x10, duplicates, respawn during the gacha, a second player, phone, gamepad;
  - published animation IDs.

## 2026-12-10 (Aizu + Claude): CCTV stare jumpscare, Pegboard1 tools (Gameplay v669, not published)

- **CCTV stare scare:** watching a CCTV cam that has a live anomaly for `CCTV_STARE_SECONDS` (6) scares that
  player. Opening the CCTV straight onto that cam counts too. Each player is scared once per anomaly. If a second
  anomaly is on the same cam, it arms after the first. Tutorial (staged) anomalies are skipped.
  - Kinds that count: `AnomalyConfig.CCTV_STARE_KINDS` (Figure, Behind, Glitch, Face, Model, HideStock).
  - The monster in the scare is the same one shown on the feed (`Data.Monster`).
  - Owner: `AnomalyDirector` (`armStare` / `dropStare`, driven by the `CctvWatching` remote).
- **Every player sees the same CCTV anomaly now:** the "closer each time" approach uses a server count
  (`Data.Seen`), and the glitch flicker is seeded by server time.
- **New scare kind `CctvStare`** (`HorrorShared.KINDS`), built from the jumpscare research (Doors and TikTok clips,
  checked frame by frame). Only this scare uses it; the other jumpscares are unchanged.
  - At 4 s the server sends `StareWarn` (`HorrorShared.STARE`, `AnomalyConfig.CCTV_STARE_WARN` = 2): heartbeat,
    ambience ducks to 0.03, static builds to about 45%, and the figure on the feed creeps 35% closer to the camera.
    Looking away cancels it and the sound comes back.
  - At 6 s the reveal: the monster stands about 4.5 studs away for 0.38 s with a whisper.
  - Then the lunge: it closes to 1.25 studs in 0.12 s, with Sting, Boom, shake and FOV punch on that frame.
    About 0.2 s later the screen goes hard black for 0.75 s.
  - `HorrorController.Play` supports `Reveal` / `RevealSound` for any kind. Kinds without them run as before.
- **Pegboard1** (Level 2 renovation template): the block tools were replaced with real-looking tools: a hammer,
  2 screwdrivers, 4 spanners, pliers, 2 ratchets, hooks and a tape measure. The board moved +12 in Z, clear of the
  spotlight.
- **Backups:** `ServerStorage.ScriptBackups.2026-12-10_BeforeCctvStare` and `..._BeforeCctvStareScare`, plus
  `ServerStorage.TemplateBackups.2026-12-10_BeforePegboard1Tools`.
- **Tested (Play, 1 client, real CCTV open):**
  - Warning at 4.03 s and scare at 6.03 s.
  - Monster distance per frame: 4.8 to 4.5 during the reveal, about 1.1 at the lunge.
  - The feed figure went from 30.8 to 22 studs during the warning.
  - Looking away resets the timer, and staring at the same anomaly again does not repeat the scare.
  - Two anomalies on one cam scared at 6 s and 12 s.
  - No errors.
- **NOT TESTED:** two players at once. The lunge frames were too fast for the screenshot tool, so the timing above
  comes from measurement only. Pegboard1 was checked in Edit only, not bought in Play.

## 2026-12-10 (Aizu + Claude): Lust Awakening, Phase 2: the 8 clips and the paired hug (Lobby v368, not published)

- **New clips** (KeyframeSequences, **not published**) in `ReplicatedStorage.ClassAwakeningAssets.Lust.Clips`:
  - Lust (R6): `LustAwakeningTurn`, `LustApproachWalk`, `LustSurpriseHug`, `LustPossessionDissolve`.
  - Player: `PlayerHugReactionR15/R6`, `PlayerPossessionReactionR15/R6`.
  - Lengths and markers: [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).
- **New authoring tools:** `ServerStorage.ClassAwakeningAuthoring` (PoseBuilder, LustClipSpec, PlayerReactionSpec,
  BuildLustClips). The clips come from pose tables and can be rebuilt with one call.
- **Changed:** `LustHugMark` and `LustPossessionMark` moved to 1.45 studs behind the player (attribute
  `ReferenceScale` 1.16).
- **Hug shape:** one arm round the chest and one hand on the far shoulder, cheek beside the player's face. A full
  two-arm wrap clipped through the R15 torso and arms with every pose tried (R6 arms have no elbows).
- **Tested (Play, 1 client, real R15 avatar):**
  - The turn clip's first frame equals the showcase pose (0.000 studs / 0.0°).
  - Hug and reaction frozen at the whisper moment; screenshots from the Hug and a frontal camera. The overlap query
    found no arm through the torso.
  - Possession glance plus player jolt; screenshot.
  - Walk mid-stride: feet at the floor (0.07 vs 0.04).
  - The two R6 player clips load and move an R6 rig.
  - The baked clip matches the hand-tuned pose within 0.04 studs, so pose translations scale with `ScaleTo`.
- **NOT TESTED:** the clips played back to back in real time (Phase 3), other avatar sizes and an R6 player avatar,
  published IDs (the owner must publish the 8 KeyframeSequences, steps in the handoff).

## 2026-12-10 (Aizu + Claude): Lust Awakening, Phase 1: stage and markers (Lobby v365, not published)

- **New:** `Workspace.RoleBoard.Awakening` with `Stage` (PlayerMark, LustStart, LustWaypoint01/02, LustHugMark,
  LustPossessionMark) and `Cameras` (Establish, Approach, Hug, Possession, Final, each with a `FieldOfView` attribute).
  All markers are anchored and invisible, with collide / touch / query off. Positions:
  [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).
- **Not changed:** the shared `Showcase.Medium`, the other six Sins, and all scripts. No gameplay code yet.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-10_BeforeLustAwakening` (gacha and showcase modules and configs,
  plus a full copy of `Showcase.Medium`).
- **Tested (Play, 1 client):**
  - Built a player copy from the live R15 avatar: 0 scripts, 10 accessories, feet on the floor.
  - Built a Lust copy of the showcase model playing her real showcase loop.
  - Placed both on the marks and checked the Establish / Approach / Hug framings with screenshots.
  - Hid the original Lust on the client only. The server still showed her unchanged.
  - Found that the dev tag billboard is cloned with the head and must be stripped.
- **NOT TESTED:** final FOVs through the real camera (screenshots used the default FOV), R6 avatars, very tall bundle
  avatars, a second player.

## 2026-12-10 (Aizu + Claude): Lobby font pass + shared type stylesheet (Lobby v364, not published)

- **Audit:** the screens already used only Josefin Sans + Special Elite. The outliers were world text and one banner.
- **Fixed (explicit fonts):**
  - Car sign title: Merriweather → Josefin SemiBold. Count and status: Roboto Mono → Special Elite. Done on all
    3 `LobbyCars` and `ServerStorage.VanTemplate`.
  - Seat lock badges: Source Sans → Josefin Bold.
  - The keeper's `NameTag` and the `Workspace.Shirt` "Fan Art" tag: Titillium → Josefin SemiBold.
  - `ServerScriptService.DevTagSystem` Developer / Staff / Community Manager tags: Titillium → Josefin SemiBold.
  - `AnnouncementUI`: Fredoka One → Sender Josefin SemiBold, Badge Special Elite, Text Josefin Regular.
  - `PromptHud.BottomLeft.Prompt` container: Arial → Josefin.
  - Plate country band ("D"): left as Source Sans on purpose.
- **Stylesheet:**
  - New `ReplicatedStorage.TypeSheet` (StyleSheet, 5 font tokens, rules `.TypeDisplay/.TypeTitle/.TypeBody/.TypeQuote/.TypeButton`).
  - `TypeLink` added to 10 StarterGui ScreenGuis.
  - 189 text objects tagged by their current role; `FontFace` reset on 159 of them.
  - 30 PaintUI button labels keep explicit fonts (PaintUI copies the font in code). `TransitionGui` is untouched.
  - The rule is written in [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md) ("Lobby type rule") and [CLAUDE.md](CLAUDE.md).
- **Backup:** `ServerStorage.ScriptBackups.2026-12-10_BeforeFontPass` (all 11 ScreenGuis, dev tag templates, car
  signs and seats, name tags).
- **Tested:**
  - Edit: every migrated label rendered identically before and after (TextBounds of a sample string), except the empty
    Arial container that was meant to change.
  - Play: screenshots of the HUD, crew list, dev tag, Fan Art tag, car signs and the gacha screen, all in the expected
    fonts.
- **NOT TESTED:**
  - The announcement banner live; it needs an admin announcement.
  - A phone.
  - The Gameplay place: its own `DevTagSystem` copy (and `AnnouncementUI`, if it has one) still use Titillium /
    Fredoka. The Gameplay studio was not open.

## 2026-12-10 (Aizu + Claude): gacha UI slides out on LEAVE (Lobby v363, not published)

- **Problem:** on LEAVE the top row (coins, ODDS, COSMETICS, LEAVE) and the odds panel stayed on screen through the
  goodbye and the camera move, then vanished in one frame. They also popped in with no animation on entry.
- **Change in `LobbyClient.GachaScreen`:**
  - `chromeIn` / `chromeOut`: the top row slides from and to above the screen, and the odds panel from and to the
    left, clearing any letterbox.
  - `menuOut(keepLine)` keeps only the dialogue line during the goodbye; `lineOut` fades it while the camera returns.
  - LEAVE is dimmed and can't be pressed while a pull is in progress.
- **Config:** `CHROME_IN`, `CHROME_OUT`, `CHROME_SLIDE`, `CHROME_STAGGER`, `LINE_OUT`.
- **Backup:** `ScriptBackups.2026-12-10_BeforeGachaLeaveUI`.
- **Tested in solo Play** (sampled every 0.05 s):
  - entry: both slide in;
  - during a ×1 pull: LEAVE is dimmed (0.55) and a press is ignored;
  - after the result: LEAVE slides everything out within 0.25 s, the line fades 0.7 s later, and the screen is off
    when the camera lands;
  - reopening starts clean.
- **NOT TESTED:** phone or compact layout, and gamepad.

## 2026-12-10 (Aizu + Claude): gacha keeper clips published (Lobby v361, not published)

- The owner published CoinFlip 127705901597033, TenPull 99537734715022 and Reveal 121719072167811.
- They are now in `GachaCounterConfig.ANIMATIONS`.
- **Tested:** all 3 load on `GachaKeeper` in Studio Play, with lengths 1.30 / 1.70 / 1.40 s.
- **NOT TESTED:** a live server.

## 2026-12-10 (Aizu + Claude): new gacha sounds, stray Gold Coin models removed (Lobby v359, not published)

- **Gold Coin models removed.**
  - What: 8 `Workspace.Gold Coin` models, each a MeshPart 7124126253 plus a ParticleEmitter, with no scripts.
  - Where: a row in front of the gacha area at about (-57..-64, 1.7, 84..100).
  - No script referenced them. They were moved to `ServerStorage.ScriptBackups.2026-12-10_RemovedGoldCoins`.
- **New gacha sounds.** All 7 clips are new, from licensed libraries.
  - Per token: a metal ting on the flick, a swish, and a real coin landing and rolling.
  - A reverse metal build-up runs under the whole toss and hard-stops on the reveal.
  - The reveal is a metal strike sting; a Sin also gets the deep boom layered on top.
  - Details are in [GACHA_COUNTER_HANDOFF.md](GACHA_COUNTER_HANDOFF.md) and
    [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md).
- **Fix:** the token sounds used to restart one shared Sound, so in a ×10 each landing cut off the one before.
  `GachaCounter` now plays them as overlapping clones and cleans them up.
- **Changed:**
  - `GachaCounterConfig.SOUNDS`, `SOUND_FOLDER`, `SOUND_JITTER`, `SOUND_TAIL` and `TOKEN_SOUND_AT`.
  - `LobbyClient.GachaCounter`: `playClip`, `stopClips`, the build-up in `Toss`, and the preload in `Start`.
  - `LobbyClient.GachaScreen`: the boom layered on a Sin reveal.
  - Backup: `ScriptBackups.2026-12-10_BeforeGachaSounds`.
- **Tested in solo Play:**
  - ×10: 10 flicks, swishes and landings in order. The build-up started 0.42 s in and ended at the reveal (16.22 s
    vs 16.23 s). A Sin fired `GachaRevealRare` + `GachaRevealBoom`. Every clone was removed afterwards.
  - ×1: the build-up started 2.4 s in, and `GachaReveal` played at the landing + settle. No errors.
- **NOT TESTED:** nobody has listened to the mix (volumes are first guesses), and nothing was tested on a live server.

## 2026-12-10 (Aizu + Claude): gacha counter rework, Phases 6-7: regression tests and handoff (Lobby v358, not published)

- **New handoff:** [GACHA_COUNTER_HANDOFF.md](GACHA_COUNTER_HANDOFF.md) (linked from README, noted in
  GACHA_SHOP_ENDLESS_PLAN). It covers the whole flow, paths, camera, token, colour table, UI, animations (three to
  publish), sounds, what stayed unchanged, tests and open items.
- **Fix found in testing:** old tokens stayed on the counter while a new pull waited for the server; they are now
  cleared when a pull is sent (`LobbyClient.GachaScreen`).
- **Regression results (solo Play + Edit checks):**
  - `GachaConfig` byte-identical to the pre-rework backup; odds 33 rows = 100 %; product IDs and the single
    `ProcessReceipt` unchanged.
  - Colour function: all seven Sins exact, and grey for coins, item, banner, style, shop class, unknown class,
    unknown kind, nil and the wrong kind "Class".
  - All classes owned + all stacks full, real ×10: 4 supplies converted to coins, duplicate Lust +300 XP exactly,
    coins exactly 50,000 − 3,600 + 1,500 + 530; all 10 tokens and summary rows matched the server payload in order.
  - 3 rapid ×1 requests → 1 result, 1 charge. Server refusal → 6 s timeout line, buttons back.
  - LEAVE then E again: clean reopen. Respawn during entry and during a ten-token toss: clean, no second pull.
- **NOT TESTED:** two players, real touch and gamepad, live server (three keeper clips unpublished), pity at 40,
  listening to the sound mix.

## 2026-12-10 (Aizu + Claude): gacha counter rework, Phase 5: keeper coin gestures and token sounds (Lobby v357, not published)

- **New R6 keeper clips** (hand-keyed KeyframeSequences, Action priority, no loop), in
  `ReplicatedStorage.GachaCounter.Keyframes` with editor copies in `ServerStorage.RBX_ANIMSAVES.GachaKeeper`
  (`GachaKeeper_<Clip>`):
  - `CoinFlip` (1.3 s): leans in, right hand dips, flicks up at 0.45 s (the token leaves `TokenStage.Spawn` at the
    same moment, `TOSS_DELAY` 0.45), watches it fly, settles. Plays on PULL ×1.
  - `TenPull` (1.7 s): gathers both hands low over the counter, then spreads them out while the ten tokens go.
  - `Reveal` (1.4 s): leans toward the landed tokens, head turned and tilted, right hand presenting. Plays
    `REVEAL_GESTURE_DELAY` after the last token settles.
  - Each clip starts and ends on the keeper's own idle pose (measured in Play), and `ANIMATION_FADE` is now 0.4, so
    the idle `80205676268015` takes over without a snap. Greet / Talk / Bye still reuse the supply keeper's published
    clips. The old `Point` reuse was removed.
- **Owner action needed:** `GachaCounterConfig.ANIMATIONS.CoinFlip / TenPull / Reveal` are 0. In Studio playtests
  they play through `RegisterKeyframeSequence`; **live servers play nothing for these three until they are
  published** from the Animation Editor (rig `Workspace.GachaBoard.GachaKeeper`, saves under
  `RBX_ANIMSAVES.GachaKeeper`) and the IDs are put in the config. If the editor doesn't list our saves (it only reads
  an `RBX_ANIMSAVES` entry it created itself), open the rig once in the editor and copy the three sequences in.
- **Token sounds** (client only, `SoundService.UISounds`, group `Interface`). They reuse clips already in the
  asset report, so there are no new IDs:
  `TokenFlick` (Click 9120300066, vol 0.3, speed 1.7) at release, `TokenSpin` (Coins 9117246569, first 0.35 s, vol
  0.12) a third into the flight, `TokenClink` (Tick 9116785204, vol 0.5, speed 1.55) on landing, `TokenRattle` (Tick,
  vol 0.2) twice while it settles, at speed 2.0 then 2.4 (rising and fading, like a coin spinning down). Cue
  times are in `GachaCounterConfig.TOKEN_SOUND_AT`. Reveal accent after the last token: metal `RevealRare` if any
  token is a Sin class (`GachaCounterConfig.IsSin`), wooden `Reveal` otherwise; rarity no longer picks the sound.
  No dedicated coin-spin recording exists in the game; the spin is approximated with the start of the coins clip.
- **Tested in solo Play:**
  - ×1: CoinFlip and Reveal played on the keeper; the right shoulder peaked at the flick (0.48 s), matching
    `TokenFlick`. Then spin 0.79, clink 1.43, rattle 1.74 and the wooden reveal 2.06 (non-Sin result).
  - ×10: TenPull and then Reveal; arm motion was smooth in and out of idle (largest change 0.15 rad per frame);
    10 clinks; the metal reveal played because the pull held Sins (Greed, Lust, Greed).
- **Not tested:** the clips on a live server (needs publishing), how the mix sounds to a person, phones, two players.

## 2026-12-10 (Aizu + Claude): gacha counter rework, Phase 4: physical 3D token flip and colour reveal (Lobby v355, not published)

- **What the player sees:** after the server answers a pull, the camera glides to `Reveal`, and the reward tokens
  (clones of `ReplicatedStorage.GachaAssets.TokenTemplate`) are tossed from `TokenStage.Spawn` in front of the
  keeper's right hand. Each one arcs over the counter, flips 3-4 times end over end while turning once, lands on its
  marker, hops once, wobbles like a settling coin and lies flat face up. It flies dark (`TOKEN.Neutral` 3A3836) and
  takes its colour in 0.3 s as it lands: the Sin colour for the seven exclusive classes, grey 858585 for everything
  else (`GachaCounterConfig.TokenColor`, keyed on the server result's `Kind = "Role"` + `Id`; rarity is not used).
  ×1 lands on `Landing`; ×10 lands in server order on `Slot01`-`Slot10`, 0.22 s apart. The summary panel and the
  reveal sound come only after the last token settles. Tokens stay on the counter until the next pull, OK, LEAVE or a
  respawn.
- **How:** `LobbyClient.GachaCounter` (`Toss(colors)`, `ClearTokens()`, `TokensSettled()`). Pure CFrame maths per
  frame (parabola + flips, bounce, decaying wobble), driven by the counter's existing camera render step, so there is
  no extra loop, no physics and nothing on the server. The token is lifted by its tilt so it never sinks into the
  counter. Tokens live in a client-only `Workspace.GachaTokens` folder (only the puller sees them). All timings and
  sizes in `GachaCounterConfig.TOKEN`; sounds: flick `Tick`, single landing `Coins`, ten-pull landings `Tick`
  (Phase 5 will refine).
- **Layout tweaks for the tokens:** the token markers moved 0.35 studs toward the keeper's right (the player's left)
  and the summary panel is 420 wide at 40 from the edge, so the panel no longer covers the right column of tokens. Summary
  rows: tag on the first line, the "RARITY · KIND · STATE" line now spans the row (was cut off).
- **Tested in solo Play:**
  - ×1 (LUST): frame samples showed the arc, flips, landing on `Landing` (0.000 stud error), hop and settle; the
    lowest point never went below the counter top (6.110); token 966EA0 = the summary dot.
  - ×10: 10 tokens on 10 different slots (no two closer than 0.5), all 10 token colours equal their summary rows in
    the same order (Greed D9A93A, Sloth 788C96, Pride 3FC8E8, Gluttony E8821E, the rest 858585). Coins dropped by
    exactly 3,600 plus the coin rewards.
  - Respawn (Health 0) with 4 tokens in the air: tokens removed, no second pull or charge, camera Custom, walk 16,
    prompt, CREW list and HUD back.
- **Not tested:** Envy / Wrath tokens in Play (not rolled; the colour comes from the same table), phone frame rate
  with ten tokens, two players at once, live server.

## 2026-12-10 (Aizu + Claude): gacha counter rework, Phase 3: minimal UI, ODDS toggle, result summary, phone layout (Lobby v354, not published)

- **Screen now** (`StarterGui.GachaScreen.Content`): `TopRight` row (coin plate, ODDS, COSMETICS, LEAVE; small
  off-white paint buttons), `Odds` (top left, open by default on larger screens), `Menu` (dialogue line, the only two
  yellow buttons PULL ×1 · 400 COINS / PULL ×10 · 3,600 COINS, pity line), `Summary` (new), `Wardrobe` (unchanged).
- **Deleted** (copies in `ScriptBackups.2026-12-10_BeforeGachaCounterRework.GachaScreen`): `Backdrop`, `Title`,
  `Subtitle`, the horizontal `Reel` (strip + ReelCard), `Info`, `RobuxSide`, the old 10-card `Results` grid. The reel
  code was removed from the controller in Phase 2; nothing runs it.
- **`Summary`** (cloned from the supply counter's brushed shop panel): "YOUR PULL" / "YOUR PULLS", OK, one row per
  result in server order. Each row: a dot in the token colour (`GachaCounterConfig.TokenColor`: Sin colour for the
  seven exclusive classes, grey 858585 for everything else), the name (Special Elite), a line like
  "EPIC · CLASS · NEW" / "RARE · CLASS · DUPLICATE" / "COMMON · SUPPLY · STACK FULL", and the tag in gold ("NEW",
  "+300 XP", "+1", "+500", "+80 COINS" for a converted duplicate). Its height follows the number of rows (scrolls if it
  doesn't fit). After a pull you can pull again straight away (the summary slides out) or press OK (camera back to
  Close, "Well... what are you looking for tonight?").
- **ODDS** toggles the exact odds list (built from `GachaConfig.RATES / POOL / Chance`, unchanged).
- **Overlays hidden during the visit** and restored on leave / respawn: `PlayerListUI` (CREW list), `AdminUI`,
  `PromptHud` (`GachaCounterConfig.HIDE_GUIS`), plus the HUD and topbar as before.
- **Phones / small screens** (`content.Fit.Scale < COMPACT_FIT` 0.5, which includes every phone in landscape):
  top row x2, menu x1.6, odds x1.9 and closed by default, summary x1.7 on the right edge (past the letterbox) so it
  doesn't cover the middle of the counter where the tokens land; the menu steps aside while the summary is up and
  comes back with OK. On touch screens that aren't compact the rows scale up toward a 44 px target (caps in the
  `MaxTouchScale` attributes).
- **Tested in solo Play, desktop:** PULL ×10 → 10 rows with correct colours (Gluttony orange, Sloth slate, Lust
  purple, the rest grey), PULL ×1 → 1 row "500 COINS · RARE · COINS · +500", OK, ODDS toggle, COSMETICS opens the
  wardrobe, LEAVE restores the CREW list, admin button, prompt HUD, HUD, camera and walk speed.
- **Tested in the Device Simulator (Galaxy A06, 705x338):** the compact layout (pull buttons 207x40 px, top buttons
  33 px tall, summary 483-699 px on the right, readable rows). Clicks from the MCP mouse tool on the small top-row
  buttons and the summary OK didn't land in the simulator (the big pull button did), so those taps are **not tested**
  on a phone.
- **Known:** on a 705x338 phone the top buttons are 33 px, under the 44 px target, and the summary's second line is
  about 6 px tall. The rest of the Lobby UI has the same scaling.
- **Not tested:** real touch, gamepad, two players, live server.

## 2026-12-10 (Aizu + Claude): gacha counter rework, Phase 2: close-up camera and merchant interaction (Lobby v351, not published)

E on The Scriptwriter now opens a counter scene instead of the full-screen reel. Pulls already work through the
existing `GachaPull` remote (server unchanged). The physical token, new keeper clips and the final UI are Phases 3-5.

- **Flow:** E → HUD off, movement frozen, the camera eases from the player's view to `CounterCameras.Close`
  (1.25 s, FOV 70 → 50), the keeper waves, "Some things are better left to chance." types in, then PULL ×1 / PULL ×10
  rise in. A pull dims both buttons, types the keeper's line, glides to `Reveal` (FOV 55) with a point gesture, and
  types the result ("TIRE PATCH KIT · +1 Interesting...", duplicate classes get "Seems you have met this one before.").
  Ten pulls still show the old 10-card result grid with OK. LEAVE (top right): goodbye wave, "Until the next time.",
  then the camera flies back to exactly where it was and everything is restored. Walking away can't close it (movement
  is frozen); only LEAVE or a respawn ends the visit.
- **New:**
  - `ReplicatedStorage.GachaCounter.GachaCounterConfig`: every tunable (camera tweens, FOVs, sway, fade, typewriter,
    timeout, sounds, text) plus the one token colour table (`TOKEN_COLORS`, `TOKEN_FALLBACK` 858585,
    `TokenColor(result)`; classes come back as `Kind = "Role"`).
  - `StarterPlayerScripts.LobbyClient.GachaCounter`: world side (camera render step `GachaCounterCamera` at
    `Camera + 1`, sway, character fade, WalkSpeed / JumpHeight / JumpPower lock, prompt on/off, keeper tracks).
  - `GachaScreen.Content.Menu` (cloned from `CounterScreen`'s menu): dialogue line, the two yellow pull buttons
    (moved from the old `Side`, price "400 COINS" / "3,600 COINS"), pity line.
- **Changed:**
  - `LobbyClient.GachaScreen` rewritten as the counter controller (states Closed / Entering / Idle / Pulling /
    Revealing / Results / Leaving). Same `Start / Open / Close / IsOpen` API, so `bindBoard` is untouched. Kept: odds
    list built from `GachaConfig`, the cosmetics wardrobe, the result grid.
  - `LobbyClient`: `GachaScreen.Start` gets `CanOpen` (no lobby car, Role / Supply screens and the supply counter
    closed).
  - `GachaScreen`: `Backdrop`, `Title`, `Subtitle`, `Reel`, `Info`, `RobuxSide` hidden (deleted in Phase 3);
    `Side` removed after its buttons moved; `PaintPanel` tag removed from `Content`; `Odds` moved to the top left.
- **Keeper clips:** Greet / Talk / Point / Bye reuse the supply keeper's published IDs (same R6 rig type). Talk only
  plays while a line is typing. The keeper's own idle keeps running underneath.
- **Server unchanged** (`GachaConfig`, `PlayerDataService`, products, receipts). The server sends nothing when it
  refuses a pull, so the client waits up to `PULL_TIMEOUT` (6 s) and then says "Nothing happened. Try again.", and it
  spaces pulls by `PULL_GAP` (1.1 s, above the server's 1 s rate limit). Results that arrive while the counter is
  closed (admin free pulls, a Robux receipt retry) are ignored on screen as before; they are already granted.
- Backups (`ScriptBackups.2026-12-10_BeforeGachaCounterRework`): GachaBoard, GachaScreen UI, the old controller as
  `GachaScreen_Controller`, `LobbyClient_Source`, GachaConfig.
- **Tested in solo Play** (8000 test coins from the admin panel):
  - Entry: frame samples showed the eased flight and FOV 70 → 50, walk / jump 0, own head faded, prompt off, typewriter.
  - PULL ×1: coins 8000 → 7600, glide to Reveal and back, result line, buttons dimmed then restored.
  - PULL ×10 clicked three times quickly: charged once (3,600), 10 results in the grid; OK goes back to idle.
  - 100 coins: "Not enough. Come back when you have 400 coins.", NEED 300 MORE, nothing sent.
  - LEAVE: camera back to the saved view and Custom, walk 16 / jump 7.2 / 50, prompt and HUD back.
  - Respawn (Health 0) during the entry flight: camera Custom, controls, prompt and HUD restored.
  - Testing tip: the MCP `execute_luau` tool puts back a camera type that changed during its call, so read
    respawn results inside a single call (it once left the test camera Scriptable after the game had restored it).
- **Not tested:** two players at once, phone, gamepad, respawn during a reveal, the 6 s timeout path, a live server.
- **Known for Phase 3:** the custom CREW player list and the ADM button stay on screen over the close-up; the odds panel
  and the result grid are the old pieces.

## 2026-12-10 (Aizu + Claude): gacha counter rework, Phase 1: cameras, token stage, token model (Lobby v349, not published)

The gacha is being redesigned as a close-up counter scene with The Scriptwriter and a physical 3D token (owner brief,
phases 0-7). Phase 0 was an audit only. Phase 1 adds world pieces only; no script or UI was changed, and E on the
seller still opens the old gacha screen.

- Backup: `ServerStorage.ScriptBackups.2026-12-10_BeforeGachaCounterRework` (GachaBoard, GachaScreen UI, the
  `LobbyClient.GachaScreen` controller, GachaConfig).
- Counter surface (measured by raycast): top at Y 6.11, 1.2-2.85 studs in front of the keeper's root, about 9 studs
  wide. Nothing sits on it.
- `Workspace.GachaBoard.CounterCameras` (invisible 0.4 parts, no collide / query / touch):
  - `Close`: face and upper body, meant for FOV 50 (same distance as the supply counter's `Close`).
  - `Reveal`: higher and steeper, so the keeper's face and all ten tokens are in frame at FOV 55.
- `Workspace.GachaBoard.TokenStage` (invisible 0.2 parts): `Spawn` (in the air in front of the keeper's right hand),
  `Landing` (single pull, middle of the counter), `Slot01`-`Slot10` (2 x 5, 0.7 apart, rows 1.65 and 2.4 in front of
  the keeper). Slot01-05 is the back row and reads left to right from the player's view. Each marker is the token's
  resting pivot (counter top + half the token's thickness), turned like the keeper.
- `ReplicatedStorage.GachaAssets.TokenTemplate`: 2 parts, no scripts, built in Edit with GeometryService.
  - `CoinBody` (PrimaryPart): 0.5 x 0.1 metal disc with a raised rim and a recessed field on both faces.
  - `Star`: a raised five-point star on both faces.
  - Both are UnionOperations with `UsePartColor` on, so code only sets `Color`. Template colour 858585 (the grey
    token), star 28 % lighter. Anchored, no collide / touch / query, massless. Pivot = centre, UpVector = face
    normal. Attributes `Diameter` 0.5, `Thickness` 0.1.
- Checked: screenshots from both markers (keeper framed; a preview of all ten slots in the seven Sin colours plus grey
  sat on the counter without overlap, then was deleted), and a close-up of one token. In Play the markers and the
  template reach the client, the seller prompt is still enabled, and there are no new console errors.
- Not done yet: Phases 2-7 (camera and interaction code, new UI, token animation, keeper clips, sound, tests).

## 2026-12-10 (Aizu + Claude): CCTV fixed for the new layout, broom grip (Gameplay v653, not published)

- CAM 01 showed its own housing because its `Pivot` attribute was still the old position, 6 studs behind the rig.
  CAM 02's `Pivot` was 22 studs behind, so its feed showed the yard outside the back door. Both are now recomputed
  from the rig (`rig:GetPivot() * (-0.765, 0.729, 0)`, the same offset every other camera uses).
- A stray second `Cam02` rig sat just in front of CAM 01. It had no marker, so it never moved. It was moved to the
  backup folder.
- Re-aimed (rig head, neck and marker rotated together, so the model still points where the feed looks):
  - CAM 04 is now "Shelves / Back Door". It looks along the back wall where the retail shelves stand, up to the back
    door.
  - CAM 06 was "Bay 1 Gate" and looked straight down at the pavement. It is now "Front Lot", covering the pavement
    in front where deliveries land.
- New CAM 07 "Shop Floor": on the west wall at z 66. It covers bay 1, the front lane and the retail queue. It is a
  clone of the CAM 06 rig and marker. The site map picks it up by itself, since it is built from the markers.
- `RetailAnomalyCatalog`: shelf anomalies now show on `Cam04` (`RETAIL_CAM`), since CAM 02 can no longer see the
  shelves. The queue anomaly shows on `Cam07` (`QUEUE_CAM`).
- Broom (`ServerStorage.CleaningAssets.Broom`): the old `Grip` held it sideways, with the head up near the camera.
  The new `Grip` puts the hand near the top of the handle and the head on the floor about 2 studs ahead. The old value
  is kept in the `WasGrip` attribute.
- Backups in `ServerStorage.ScriptBackups.2026-12-10_BeforeCctvFix`: the CCTV markers, the CCTV rigs, the stray rig
  and `RetailAnomalyCatalog`.
- Tested:
  - Every feed was screenshotted from its computed view in Edit.
  - In solo Play, the site map lists CAM 01 to CAM 07.
  - CAM 06 and CAM 07 swivel with their rig attached.
  - The equipped broom was checked in first person.
  - Nothing new in the console.
  - Not tested: the sweep swing animation with the new grip, and the shelf and queue anomalies firing on their new
    cameras.

## 2026-12-10 (Aizu + Claude): freecam moved to Shift+C and added to Gameplay (Gameplay v650, Lobby v341, not published)

- Problem: in Gameplay, P opens the main menu (`ShopClientConfig.MENU_TOGGLE_KEYS`), and our freecam was only in the
  lobby, so Shift+P there started Roblox's built-in freecam, which could not move and also opened the menu.
- Toggle is now **Shift+C** in both places (`AdminFreecam.Inputs.ToggleContext.Toggle.Keyboard`). C is unused in
  both places. Lobby backup: `ScriptBackups.2026-12-10_BeforeFreecamKey`.
- Gameplay now has the same system: `ServerScriptService.FreecamSystem` (`FreecamAccess`, `FreecamService`) and
  `ServerStorage.FreecamSystem.AdminFreecam` (identical to the lobby's). Keep the two copies identical.
- Gameplay has no overhead role tags; `ServerScriptService.DevTagSystem` there holds only `DevTagConfig` (same rank
  lists as the lobby) so `FreecamService` can check ranks. Change both places when the rank lists change.
- Tested in solo Play, both places: Shift+C turns it on, every ScreenGui is hidden, W/E/D move the camera,
  Roblox's built-in freecam is removed for the allowed player, and Shift+C restores the UI, the camera (Custom) and the
  character. Not tested: gamepad, live servers, a non-ranked player.

## 2026-12-09 (Aizu + Claude): held jack and shop router use the user's models (Gameplay v647, not published)

- `ReplicatedStorage.Shop.ToolModels.Jack` (tool 3) is now the user's scissor jack.
  - It is the `Workspace.CarJack` mesh with its SurfaceAppearance, as a single `Handle`, non-colliding and massless.
  - `Grip`: held upright in the right hand, long side pointing forward, centre about 0.3 studs below the hand.
  - `View`: first person, bottom right.
- `Workspace.ShopSetup.Router` (the reset-the-router prop for the "router hacked" anomaly):
  - The old `Body` mesh was replaced by a `Visual` model made from the user's `Workspace.Router` (5 MeshParts). It
    stands on the shelf with the antennas against the wall.
  - `Box` was resized to the new router, `PromptPoint` is just in front of it, and `Led` sits on its front edge.
  - Names the anomaly needs are unchanged: `Router`, `RouterPrompt`, `Led`. The `Source` attribute was updated.
- Backups in `ServerStorage.ScriptBackups.2026-12-09_BeforeJackRouter`: the old Router (and `Body_Old`), the old Jack,
  and copies of the user's two source models. At the user's request, `Workspace.CarJack` and `Workspace.Router` were
  then deleted from Workspace (Gameplay v648); the backup copies stay.
- Tested in solo Play:
  - The server-held jack sits upright under the hand, facing forward.
  - The first-person view was checked by screenshot.
  - The router prompt "Reset router" and `Led` are found at the new position.
  - The edit-mode screenshot of the router looks right.
  - Not tested: triggering the router-hack anomaly end to end.
- Found while testing, and not caused by this change: `ShopSetup.NightDetails.Wrench` no longer existed anywhere in the
  place, so `ShopDetailsService` warned "missing ShopSetup.NightDetails.Wrench".
  - Fixed the same day at the user's request (Gameplay v649). The wrench was rebuilt from the 8 parts of
    `RepairAssets.Wrench`, the same red nut driver as the held wrench.
  - All parts are anchored, with collision, touch and shadow off, matching `CoffeeCup`.
  - Its pivot is at the bottom of the bounding box, along the wrench axis, so `PivotTo(spot.CFrame)` lays it flat.
    It starts on `Spots.Wrench1` (the ledge).
  - Tested in Play: the warning is gone. `ShopDetailsService.Show` for nights 1, 3, 5, 6 and 8 put it exactly on the
    spot `ShopDetailsShared.SpotIndex` picks.

## 2026-12-09 (Aizu + Claude): team freecam with every UI hidden (Lobby v338, not published)

- Who gets it: Developer, Community Manager and Staff (the user lists in `DevTagSystem.DevTagConfig`), plus anyone
  with the `Admin` attribute (group rank 253 or higher, set by `AdminServer`).
  - Staff was added at the user's request (Lobby v340). The "admin" they first named meant Staff.
  - Remove `ADMIN_ATTRIBUTE` from `FreecamService.allowed` if group admins should not have it.
- Not from the Toolbox: every Toolbox freecam is a script, and the security gate rejects scripted Toolbox assets.
  Roblox's own freecam couldn't be copied in from Edit, and it only hides the UI that is open when it starts. So this
  is our own small freecam.
- `ServerScriptService.FreecamSystem`:
  - `FreecamAccess` (config) lists the allowed ranks.
  - `FreecamService` clones `ServerStorage.FreecamSystem.AdminFreecam` into PlayerGui for allowed players only, so
    other players never receive the code.
  - It also removes Roblox's built-in `Freecam` (which Studio editors get) from those players, so Shift+P has only
    one owner.
- `AdminFreecam` (ScreenGui, ResetOnSpawn off) contains:
  - `FreecamConfig`: speed, smoothing, sensitivity, FOV limits, and whether to hide prompts and the topbar.
  - `FreecamClient`.
  - `Inputs`, built with the Input Action System:
    - `ToggleContext.Toggle` is Shift+P.
    - `FlyContext` (Sink, priority 5000, on only in freecam):
      - Move: WASD or left stick.
      - Rise: E / Q, or R2 / L2.
      - Look: right stick (the mouse is read directly).
      - Zoom: mouse wheel, or Y / X.
      - Fast / Slow: Shift / Ctrl, or R1 / L1.
      - Space is blocked.
- While freecam is on:
  - Every ScreenGui is hidden. If a script turns one back on, or adds a new one, it is hidden again straight away,
    and the request is remembered for when freecam ends.
  - All CoreGui and the topbar are hidden, and prompts are capped at 0.
  - The character's root is anchored locally, and the camera is Scriptable and re-applied last every frame.
  - Turning it off restores everything (screens, CoreGui, prompts, camera type, CFrame, FOV, mouse, anchoring).
- Tested in solo Play:
  - The test account got `AdminFreecam`, and the engine Freecam was removed.
  - Shift+P hid every screen.
  - W moved the camera 16 studs.
  - Re-enabling LobbyHud / GachaScreen and adding a new ScreenGui all stayed hidden.
  - Shift+P again restored the UI, the camera (Custom) and the root (unanchored).
  - No errors.
- Not tested: gamepad, a live server, and a Community Manager account. There is no touch toggle, so it is keyboard and
  gamepad only.

## 2026-12-09 (Aizu + Claude): overhead team role tags copied from ANMU (Lobby v336, not published)

- New `ServerScriptService.DevTagSystem` in the Lobby, rebuilt from ANMU's system of the same name
  (place 86779099589017):
  - `DevTagServer` (Script) puts the player's rank billboard on their Head every time they spawn. It is made on the
    server, so everyone sees it.
  - `DevTagConfig` (ModuleScript) lists the ranks by UserId, the same list as ANMU:
    - Developer: 3 players.
    - Community Manager: 1 player.
    - Staff: 2 players.
    - Anyone listed under two ranks gets the first one.
  - The billboards `DevTag`, `CommunityManagerTag` and `StaffTag` copy ANMU's look: the ANMU group icons, a TitilliumWeb
    SemiBold label in e8e0cb, 3.9 studs above the head, visible up to 80 studs.
  - The code is the same as ANMU's, with the comments taken out.
- To add or remove someone, edit `DevTagConfig` in both places. ANMU's copy is separate.
- Tested in solo Play: the listed test account automatically got the Developer icon and label over its head (screenshot),
  with no errors.
- Not tested: other players seeing it in a live server.

## 2026-12-09 (Aizu + Claude): lobby E-prompt is compact and animated (Lobby v335, not published)

- `StarterGui.PromptHud.BottomLeft.Prompt` (the custom "E / action / object" prompt for every lobby prompt):
  - The plate, hold bar, fill and content now sit inside a `CanvasGroup` called `Body`, so the whole prompt can fade.
  - Height went from 52 to 44.
  - The key box is 24 px and the text is 17 / 13 (was 20 / 17), both centred vertically.
  - Extra right padding keeps the text off the plate's ragged brushed edge.
  - The hold bar ends before that edge.
- `LobbyClient.PromptController` animations:
  - Show: slides in from the left and fades in.
  - Hide: fades out and slides back a little, then hides once the tween completes. A new show cancels a hide that's
    still running.
  - Pressing the key makes it bounce slightly (`Key.Press` UIScale).
  - The hold fill now tweens to the hold bar's width.
- Tunables are attributes on `Prompt`: `ShowTime` 0.22, `HideTime` 0.14, `SlideOffset` 18, `Style` "Quint",
  `PressScale` 0.86, `PressTime` 0.16.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforePromptTidy` (PromptHud and PromptController).
- Tested in solo Play:
  - The gacha seller's prompt is 219×44.
  - The transparency and slide values were sampled while walking away and back, and both go smoothly.
  - E still opens the gacha screen.
  - No new errors.
- Not tested: phones with Tap prompts, and holding a prompt that has a `HoldDuration` (none in the lobby is enabled
  right now).

## 2026-12-09 (Aizu + Claude): lobby gacha is now the ANMU shop truck (Lobby v330, not published)

- The user pasted the ANMU shop truck (`Sketchfab_Scene`), its seller NPC (`ShopMerchant`) and the
  "The Scriptwriter" billboard into the Lobby. `Workspace.GachaBoard` was rebuilt around them, with no code change:
  - `GachaBoard.Truck` is the truck.
  - `GachaBoard.GachaKeeper` is the seller behind the counter.
    - It got a clone of the old `GachaPrompt` with `MaxActivationDistance` 13 and line of sight off.
    - Its ANMU leftovers were removed: the `ShopPrompt`, the "hello world" `DialogHead` bubble and the
      `CoinShopNpc` tag.
  - The `Zone` pad (walk on it to open the gacha) was moved to the front of the truck.
  - The `Sign` (GACHA) is above the counter opening.
- The old standing keeper and the "The Scriptwriter" billboard are in
  `ServerStorage.ScriptBackups.2026-12-09_BeforeGachaTruck`, together with untouched copies of the old GachaBoard and
  the merchant. Nothing was deleted.
- Tested in solo Play:
  - Walking onto the pad opens the gacha screen.
  - The prompt reads "Gacha / Classes, coins, supplies".
  - No new errors.
- Follow-up, also on 2026-12-09: the seller now plays his ANMU idle animation (80205676268015), looped.
  - `LobbyClient.bindBoard` calls a new `playKeeperIdle(board)`. It plays any `Animation` named `IdleAnimation`
    inside a board's keeper, and boards without one are unaffected.
  - Only the keeper's root is anchored, so the R6 limbs animate.
  - Backup: `LobbyClient_BeforeKeeperIdle` in the same backup folder.
  - Tested in solo Play: the track loads and plays, the arm moves, the seller is visible behind the counter, and there
    are no new errors.
- Follow-up, also on 2026-12-09, at the user's request: the gacha opens with E on the seller instead of the walk-in pad.
  - The yellow `Zone` pad was moved to the backup folder as `GachaZone_Removed`.
  - `GachaPrompt` is now **enabled** (board prompts were turned off on 2026-11-25 when the pads came in). The Role and
    Supply boards keep their pads and disabled prompts.
  - No code change: `bindBoard` already wires `prompt.Triggered`, and it skips the pad when there is no `Zone`.
  - Walking away no longer closes the gacha screen. CLOSE does.
  - Tested in solo Play: walking past no longer opens it, the custom "E Gacha" prompt shows, and E opens the gacha
    screen. No new errors. Saved as Lobby v332.
- Follow-up, also on 2026-12-09: "The Scriptwriter" floating name tag is back above the truck, unchanged from ANMU
  (Titillium Web font).
  - It is `GachaBoard.NameTag`, a clone of the backed-up "The Seller" part at its original spot.
  - Collision, touch and query are now off.
  - The GACHA sign stays on the truck below it.
  - Checked by screenshot in Edit. Saved as Lobby v334.

## 2026-12-09 (Aizu + Claude): held wrench is now the red nut driver (Gameplay v644, not published)

- `ReplicatedStorage.Shop.ToolModels.Wrench` (tool 4, used for the wheel nuts) was rebuilt from the user's model
  `Workspace.ShopSetup.NightDetails.Wrench` (8 cylinder parts welded to `Handle`, all non-colliding and massless).
  - The NightDetails prop itself was left in place: `ShopDetailsShared` moves it between the Wrench spots.
  - Pivot is the centre of the red handle, with the socket along −Z.
  - `Grip` turns it so the socket points forward and slightly down from the right hand.
  - `View` puts it at the bottom right in first person, clear of the HUD plates.
- The old flat mesh wrench is in `ServerStorage.ScriptBackups.2026-12-09_BeforeHeldWrench.ToolModels_Wrench`.
- Tested in solo Play:
  - The server copy sits in the hand with the socket 1.2 studs ahead of it.
  - The first-person view was checked by screenshot.
  - No errors.
- Not tested: how it looks to other players in third person (needs two players), and avatars with unusual hand
  attachments.

## 2026-12-09 (Syu + Claude): lobby player list slides open and closed (Lobby, not saved, not published)

- `StarterPlayer.StarterPlayerScripts.PlayerListClient`:
  - When it closes (Tab or the touch Toggle), the CREW panel slides off the right edge and is hidden afterwards.
  - When it opens, it slides back to its Studio position.
  - Pressing the key again mid-slide reverses the slide straight away.
- The timing is set on `StarterGui.PlayerListUI.Panel` with the attributes `SlideTime` (0.28) and `SlideStyle`
  ("Quart"), so it can be tuned in Studio.
- The resting position is read from the panel. The off-screen position comes from the panel's width.
- Tested in lobby Play: close, open and a fast close-open-close. The console had no new errors.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforePlayerListTween`.

## 2026-12-09 (Syu + Claude): nightly shop details (Gameplay, not saved, not published)

Six small decorations now change with the night number. They are decoration only, chosen when a shift starts, and
follow the `RulesService` pattern.

- **Files:**
  - Data: `ReplicatedStorage.Shop.ShopDetailsShared`. All wording, numbers and night rules live here.
  - Server: `ServerScriptService.ShopSystem.ShopDetailsService.Show(night)`. It has no connections, and it is
    safe to call more than once.
  - `ShiftService` calls `Show(1)` in `Init` and `Show(shiftNumber)` in `Start`, right after `RulesService.Show`.
  - Props are preplaced in `Workspace.ShopSetup.NightDetails` (Calendar, AccidentBoard, Photo, Graffiti, CoffeeCup,
    Wrench). Invisible `Spots` parts mark where things can move to.
- **What changes:**

  | Detail | Behaviour |
  |---|---|
  | Calendar (office, south wall) | Shows Oct 24 + night − 1 and rolls into November. Nights 3, 5 and 7 are circled in red, and nights 3 and 7 carry a short note. |
  | Wall clock | From night 3 it alternates between stopped at 3:17 and running backwards. The server sets the `ClockMode` attribute on `WallClock`, and `ClockController` reads it. |
  | "Days without an accident" board (above the office shutter, workshop side) | Counts 41, 42, 43, then resets to 0 on night 4 and counts up again. |
  | Photo (office, east wall) | From night 2 one face gets blurrier. From night 4 a dark extra figure stands in the doorway. Silhouettes only. |
  | Graffiti (front of the order desk) | "BEHIND YOU" appears one letter per night from night 2. |
  | Coffee cup, wrench, office chair | From night 2 each picks one of 3 spots, seeded by the night. Night 1 is always home. The chair never blocks the office door. |
- **Checked in Play:**
  - Nights 1 to 10 were read back on the server.
  - Calendar, board, photo and graffiti were screenshotted.
  - Clock hands were checked on the client: Backward makes them count down.
  - Every move spot was overlap-tested and sits on its surface.
  - The console was clean.
- **Renovation checked in Play:**
  - Outside Endless Night, `RenovationService.Buy` refuses with "Only during Endless Night."
  - In a run, buying Level 2 and then Level 3 charges 600 and then 1200, and clones both templates.
  - A fourth buy is refused.
  - Pegboard fixes:
    - `Pegboard2` was moved down 2.1, so it now sits under the Bay 2 load scale sign.
    - `Pegboard1` was sitting behind the Bay 1 load scale sign, the shelves and the cable. It now hangs on the west
      wall at z 104, by the work lamp.
    - The old pivots are kept in each model's `WasPivot` attribute.
- **Also fixed:**
  - `ArrivalService.park` no longer waits up to `BAY_WAIT` for the lobby bay when `SPAWN_BAY` is set.
  - `Markers.Intro.Wander` moved +4 z, so after the shift to bay 1 it is not inside the office wall.
  - Backups are in `ScriptBackups.2026-12-09_BeforeNightDetails`: ShiftService, ClockController, ArrivalService,
    and the office chair pivot.

## 2026-12-09 (Syu + Claude): map update follow-up — bay 3 removed, restock by the work lamp (Gameplay, not saved, not published)

Map update: the back wall moved from z 131 to z 111, so bay 3 and the old back strip of the building are gone. The
back door (`Workspace.BackDoor`) now sits at z 111.5, and the space behind it is a covered outdoor alley.

- **Bay 3 removed:**
  - These instances were moved to `ServerStorage.RemovedBay3`, not deleted. Their tags are stripped and kept in a
    `RemovedTags` attribute, and `RemovedFrom` holds the old parent:
    - `Bay3CarSpot`
    - `BayScales.Bay3Scale`
    - `Apparition.Stand.Bay3End`
    - `DoorPeek.Bay3Edge`
  - `TycoonConfig` car lift `Bays` is now `{ 1, 2 }`. A player who already owns a bay 3 lift keeps it in their data,
    but it never shows.
  - `AnomalyCatalog.BAY_Z` is now `{ 62, 86 }`.
- **Everyone arrives at bay 1:** `ArrivalConfig.SPAWN_BAY = 1`, and `ArrivalService.park` uses it before the lobby's
  `IntroBay`. A lobby pick of bay 2 or 3 now lands at bay 1. The lobby is unchanged.
- **Delivery boxes:** unchanged (out front). A brief move to the lamp corner was reverted at the owner's request.
- **Supplier box truck:** new `ServerStorage.VehicleTemplates.BoxTruck` from Creator Store asset 7170735914 ("Mesh
  Van / Truck / Box Truck (closed back)" by alosks). It was vetted in `ServerStorage.AssetReview`: no scripts, one
  mesh, one decal. A hidden `Root` part was added at the base, facing forward, with an empty `Wheels` folder, because
  `VehicleService` needs one. `DeliveryConfig.TRUCK.Template` is now `"BoxTruck"`. Backup:
  `ScriptBackups.2026-12-09_BeforeMapUpdate.DeliveryConfig_BeforeTruck`.
- **Markers that sat behind the new wall:**
  - Shifted -20 z along with the wall:
    - `DoorPeek.BackDoor.*` and `Build.Blocked.BackDoor`
    - `ThreatSpawns` 1 and 3
    - `CoinSpots` 2, 8 and 10; `CoinSpots` 12 was moved to (-125, 107)
    - `Staff.SecurityPatrol.3`
    - `Maintenance` BackC, BackD and FrontCorner
    - `CCTV` Cam02, now at z 110.3 next to its camera model in the back-west corner. That `CCTVCameras.Cam02` model
      moved from z 104.7 to z 109.9.
  - `CCTV` Cam01 is an outside camera, so it was set to z 127.6, on its camera model on the back-east corner post.
    - `AnomalyCatalog` figure spots for Cam01 and Cam04
  - **Retail shelves on the back wall:** all five `Retail.StartLayout` shelves now stand in one row between
    `Workspace.Ladder` and the back door, facing into the shop: 5 (Battery) at x -92.6, 3 (Tool) at -97.6, 2 (Parts) at
    -101.8, 1 (Fluid) at -106 and 4 (Tire) at -111.6, all at z 109.8-109.9. The work lamp `LampuSorot` now sits on
    the other side of the door, at x -130.
  - `DecorationService.relocate` now reads every attribute whose name starts with `Was` (`Was`, `Was2`, ...), not
    only `Was`. Battery keeps `Was` (-129, 93) and gains `Was2` (-135.65, 91.5), so saves at either older spot move
    to the new row.
  - `ShopSetup.CleaningRack` moved to the east wall by the lamp (-86.45, 99), with a `Build.Blocked.CleaningRack` box
    around it.
  - `Build.Zones.Interior` now covers z 37-111, and `Build.Blocked.Bays` covers z 50.5-98.5.
- **Renovation templates** (`ServerStorage.RenovationTemplates`):
  - Lamp1-3 of Level 2 and Level 3 are re-spaced to z 50, 74 and 98. Lamp3 used to hang at z 115.8, outside the
    building.
  - Level 2 `Pegboard3` moved from z 110, where it went through the wall and a pillar, to z 44.2, above the waiting
    bench. It is 0.9 lower so the clock stays clear.
  - Level 3 `NeonStrip` was shortened to end at z 110.4. It used to run to z 134, outside the building.
  - Car lifts follow their bay spots and needed no change.
- Backups: `ServerStorage.ScriptBackups.2026-12-09_BeforeMapUpdate`. It holds:
  - the ArrivalService, ArrivalConfig, TycoonConfig, AnomalyCatalog and DecorationService scripts;
  - `RenovationTemplates`;
  - a copy of `Markers`.
  Tags are stripped from the `Markers` and `RenovationTemplates` copies.
- **Tested in Play:**
  - Only Bay1 and Bay2 are tagged `RepairBay`.
  - No errors from these scripts.
  - The five shelves spawn in the back-wall row. An overlap check against walls, door and ladder came back clean.
  - The box truck drove in, stopped out front with its wheels on the ground, dropped boxes on spots 1-3 and drove
    off.
  - The Cam01 and Cam02 views were checked by photo from the marker position.
  - All 92 markers in the shop area were probed for being stuck in walls. The only hits are by design: door-edge
    peeks, a threat spawn at the back door, and a pre-existing `ThreatSpawns.2` inside the workbench at z 60.
- **Not tested:**
  - The arrival van parking at bay 1 (it only runs after a lobby teleport).
  - Players' saved decor that sat in the removed strip (it is not relocated).
  - Buying renovation Level 2/3 in Play (the templates were only previewed in Edit).
- **Still open:**
  - `ServerStorage.TemplateBackups.GuiFontsBefore_2026-11-24` still carries `PaintButton` tags (pre-existing, not
    touched).
  - `ShopSetup.CCTVCameras` has a second model named `Cam02` on the back-east exterior post. No script reads
    `CCTVCameras`, so it is decoration only.

## 2026-12-09 (Syu + Claude): Employee Rules sheet and radio dispatcher (Gameplay, not saved, not published)

- **Rules sheet:** `Workspace.ShopSetup.Office.RulesSheet` is a paper on the office wall, right of the window. It
  holds a preplaced SurfaceGui with `RowTemplate` and `NoteTemplate`.
  - Wording lives in `ReplicatedStorage.Shop.RulesShared` (`COPY`, `RULES`, 8 rules), and `RulesService.Show(night)`
    fills the sheet.
  - From night 2, one rule is struck through with a handwritten replacement under it (from night 4, two). The rules
    picked are seeded per night.
  - `ShiftService` calls `Show(1)` on Init and `Show(shiftNumber)` on shift start.
- **Radio dispatcher:** `DispatchService.Begin(night)` runs on shift start; `Stop()` runs when the shift ends
  (token-guarded).
  - The first line comes after 45-90 s, then one every 110-180 s.
  - Each line plays the radio `Bulletin` sound and a `DISPATCH` caption through the existing `Dialogue` remote. Lines
    are skipped while the radio is switched off.
  - Night 1 has calm lines only. From night 2, a line can name the plate of a car that is really in
    `Workspace.Vehicles` as missing. From night 3, a line can address a player by display name.
  - Lines are in `RulesShared.DISPATCH`.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeRulesRadio.ShiftService`.
- **Tested in Play:**
  - The sheet showed 8 rules on night 1.
  - `Show(3)` struck rule 6 and added its note.
  - Night 3 lines included the player's name.
  - `Say` showed the DISPATCH caption on screen.
  - The sheet in Edit was checked by photo at night 4 (two struck rules, footer fits).
  - No errors from these scripts.
- **Not tested:**
  - A real shift's timer loop.
  - The missing-plate line (no car was in the lot).
  - The radio-off skip.

## 2026-12-09 (Syu + Claude): rear-seat passenger ghost sits instead of T-posing (Gameplay, not saved, not published)

Owner report: the ghost in the back seat of a customer's car stood in a T-pose.
- **Cause:** `PassengerShadow` / `GhostPassenger` called `Kit.Gait(figure, "Idle")`. That registers Idle as the
  moving track, so `Kit.Animate`'s `Running` handler stopped it at speed 0 and no track played, leaving the
  skinned mesh in its rest pose.
- **Fix: a static seated pose** (`AnomalyCatalog.poseSeated`), no animation track:
  - Bone rest CFrames are turned in figure space from `AnomalyConfig.PASSENGER.POSE`. Hips, thighs, knees and neck
    use a pitch angle. Arms use `Aim` (point the bone at a figure-space direction), because the ghosts' rest poses
    differ (Genderuwo's arms stayed almost straight out with a relative turn and poked through the door).
  - The figure is scaled to fit `Headroom` (minus `ROOF_GAP`) above the cushion and `Footroom` below it, then the
    hips are placed on the seat point.
  - `ridePassenger` welds the figure to `car.Root` (WeldConstraint, Massless, no collide/touch, unanchored) and turns
    the Humanoid state machine off, so it follows `VehicleService.DriveAlong` without PivotTo every tick.
  - Pocong (no leg bones) is filtered out by `PASSENGER.MODES = {"humanoid"}`; Tuyul is in `PASSENGER.SKIP`
    (its crouched rest pose sinks into the seat).
- **Seat markers:** new `RearSeat` Attachment under `Root` of all 21 `ServerStorage.VehicleTemplates` that have a rear
  seat (11 models + their `*Physics` copies; TowTruck has none). Attributes `Headroom` / `Footroom` are designer
  editable. Roadster has `Headroom = 2.4` (coupe roof); Riverside 3.0 / 1.6; the rest 2.8 / 1.8. Cars without the
  marker fall back to `PASSENGER.FALLBACK`.
- **RearSeat variant:** new `ServerStorage.AnomalyTemplates.ShadowFigureSeated` (ShadowFigure posed seated, joints
  off, `SeatWeld` WeldConstraints, pivot on the seat point).
- **OnlyOnCamera variant:** new `ReplicatedStorage.Shop.AnomalyCctv.FigureSeated`; the event sends
  `Template = "FigureSeated"` and `CctvAnomalyController.figureModel` clones it (falls back to `Figure`).
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeSeatedPassenger` (AnomalyCatalog, AnomalyConfig,
  CctvAnomalyController).

Tested:
- Edit, X-ray side views: Kuntilanak in all 11 car models, seated on the rear cushion, head under the roof. 18
  humanoid ghosts posed in Riverside: hands rest on the lap, none reach the door.
- Play, normal shift flow (tutorial skipped with the Skip vote, shop opened with the `ShopFrontDebug` hook, events
  forced with `AnomalyDirector.Force`): GhostPassenger in a black Riverside (Genderuwo) and a white Urban
  (Kuntilanak); RearSeat in Riverside. The Urban was driven with `DriveAlong`: the figure's offset to the car did not
  move (drift under 0.0001 studs) while driving and after parking. Walking within 9 studs made it vanish.
Not tested: the `FigureSeated` model on the actual CCTV feed (the event is staged with the right template, but
nobody watched Cam01); paint colours other than black and white (paint does not change geometry).

## 2026-12-09 (Syu + Claude): horror feel rework, window peek, crew banners (Gameplay, not saved, not published)

Owner request: jumpscares and ambience did not feel scary. Based on two research passes (jumpscare craft, and the
ambience of viral anomaly games such as Exit 8 and I'm on Observation Duty).
- **Jumpscare timeline** (`HorrorShared.KINDS`, `HorrorController.Play`):
  - The white flash is gone, and so is Prank's visible lunge: the figure is simply there, about 1.2 studs away.
  - A preplaced `ReplicatedStorage.Shop.ScareLight` (PointLight) is cloned onto the figure's head so its face reads
    in the dark.
  - The hit stacks: `Lighting.HitGrade` (new ColorCorrection, contrast 0.5, saturation -0.7, red tint), an FOV punch
    of 14-18 over 0.05 s that eases back over 0.5 s, and the ambience ducked to 10%.
  - The figure holds for 0.55-0.65 s, then the screen cuts to black (`Veil`) for 0.7-1 s and fades back over 1.6 s,
    while the ambience comes back over 2 s.
  - Sound is one stinger plus a low `Boom` (Pro Sound Effects 9125484367). The extra `Cut` glitch sound and the
    `PrankHit`/`PrankSting` layers were dropped.
  - `POP_SECONDS` went from 0.12 to 0.08.
- **Build-up** (`KINDS.*.Build`) on Box, Bin and Prank: a random 0.6-1.8 s (Prank 1.5-3.5 s) of ambience ducking to
  10% and lights flickering within 40 studs before the figure appears. Under and Ceiling keep their own build-up.
- **Shop grade:** `Lighting.ColorCorrection` saturation went from 0.1 to -0.15, with tint E9F2EC (slightly green
  fluorescent).
- **Flickering tube:** while a shift is running (`State.Shift` exists and has not ended), the client picks one random
  light in `ShopSetup` and stutters it 2-5 times every 4-14 s. Restores respect generator power. A new tube is picked
  each shift.
- **Window peek (new scare):**
  - Trigger: the player looks at the office window (`Workspace.ShopSetup.Markers.PeekWindows.Office`, invisible
    marker 10 x 3.4 studs under the shutter) for 1.2 s during a shift. The client then sends `WindowLook` on the
    `Horror` remote, at most once per 25 s.
  - Server checks (`HorrorService.onWindowLook`):
    - throttle of 3 s per player;
    - the marker belongs to the `PeekWindows` folder;
    - the player is within 22 studs;
    - `WindowShutter` is open;
    - `HorrorService.Ready` (`MIN_GAP`, at least 2 customers);
    - a 35% roll.
  - On success the server fires `Window` back. The client hangs the figure upside down from the top of the opening,
    on the far side and in front of the player. It creeps down over 0.7 s with a whisper, stares for 1.3 s, then
    yanks up in 0.12 s with a hit and a shake.
  - Tunables: `HorrorShared.WINDOW`. A new window means adding one marker Part with a `Shutter` attribute.
- **Crew list banners (Gameplay `CrewController`):** the banner colour is now the background, with grain over it at
  0.55, so the dark grain no longer swallows the colour. The Lobby `PlayerListUI` and the wardrobe got the same fix.
- Backups: `ServerStorage.ScriptBackups.2026-12-09_BeforeHorrorFeel` (HorrorShared, HorrorController, HorrorService).
- **Tested in Play (one client):**
  - Prank fired from the server: ambience reached 0.10 before the pop. The figure appeared 1.2 studs away with
    ScareLight on, HitGrade on, and FOV 54 at the hit. The veil was black about 1 s later. Afterwards FOV was back to
    70, ambience to 1 and the grade off.
  - Window peek fired from the server with the shutter forced open: the figure hangs upside down in the opening,
    lit.
  - Gaze path: with a fake client-side shift, looking at the window sent `WindowLook:Office` to the server.
  - No errors from these scripts.
- **Not tested:**
  - The server gate for the window during a real shift (needs at least 2 customers).
  - The flickering tube by eye.
  - Box and Bin build-up in a real shift.
  - 2+ players.
  - Phones.
  - Studio photos of the jumpscare frame: `screen_capture` is slower than the 0.6 s hold, so that was checked by
    values.

## 2026-12-09 (Pandu + Claude): realistic models for the tycoon decor (Gameplay, not saved, not published)

Asked: the tycoon item models looked bad; replace them with better, realistic free models, keeping everything scripts
read.

- **Swapped visuals in `ReplicatedStorage.Shop.DecorTemplates` (18 templates):**

  | Template | New model |
  |---|---|
  | `Sofa` | leather couch |
  | `WaitingChair` | plastic chair |
  | `OfficeDesk` | wood office desk |
  | `SmallTable`, `EquipmentTable` | metal folding table |
  | `StorageShelf` | metal shelf |
  | `Cabinet` | filing cabinet |
  | `Crate` | wooden crate |
  | `OilDrum` | red metal drum |
  | `Plant` | bamboo pot |
  | `TrashBin` | metal can |
  | `Painting` | framed seascape |
  | `DeskLamp` | desk lamp |
  | `CeilingLamp` | industrial pendant |
  | `WallLight` | bunker cage light |
  | `CctvMonitor` | CRT TV |
  | `ToolChest` | red roll cab |
  | `IndustrialLight` | yellow tripod twin LED |

  Sources and gate results are in
  [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md#tycoon-decor-models-2026-12-09-pandu--claude).
- **Contract kept:**
  - The invisible `Base` (PrimaryPart), PivotOffset and every attribute (`ItemId`, `Supports`).
  - Seats, `SeatPromptPoint`s, lights, `CctvMonitor.Screen` with its `Feed` SurfaceGui and `PromptPoint`.
  - Collision on/off per item.
- **What changed in the templates:**
  - Visuals are fitted to the Base: bottom on the floor, wall items flush to the wall, and the ceiling lamp hung from
    the top. For `Supports` items the visual top equals the Base top (checked: 0.000 diff).
  - Where the new model's proportions differ, only Base X/Z changed (Y and centre kept). For example, `Sofa` is now
    6.6 x 3.2 and `Crate` 3.9 x 3.2.
  - Sofa and chair seats were moved to the new cushion heights.
  - The `CctvMonitor.Screen` is resized onto the CRT glass.
- **Not changed:**
  - Shelves (already meshes), `LiftTemplate`, `StaffTemplates`, `RenovationTemplates` (LED tube lamps and pegboards).
  - Text items (WallPoster, WorkshopSign, NeonSign, WarningSign), `FloorMat`, `TireDisplay`, `BatteryStand`.
  - `ToolRack`, `WallClock`, `HydraulicJack`, `Workbench`, and `OldRadio` (no clean candidate passed the gate).
  - Tools and the countermeasure have no 3D template.
- **Verified in Play:**
  - All 18 swapped items were placed through the real `DecorAction` "Place" remote: floor, wall (`Painting`,
    `WallLight`), ceiling (`CeilingLamp`), and Surface (`DeskLamp` on the new desk, `CctvMonitor` on the new table).
  - SeatService made 2 `SeatPrompt`s on the sofa and 1 on the chair.
  - The CCTV monitor shows `CctvPrompt` "Watch cameras" with the Feed enabled, and every lamp light is on.
  - Console: no script errors. The only warning, a `203785492` asset-type warning, is not from these templates.
- **Not tested:** sitting a real customer NPC on the new seats, and the CCTV feed picture itself.
- **Backup:** `ServerStorage.TemplateBackups.TycoonModelsBefore_2026-12-09` (DecorTemplates + RenovationTemplates).

## 2026-12-09 (Syu + Claude): BehindYou CCTV figure no longer stands inside doors and walls

- **Report:** on the night-vision office camera a ghost stood half inside the closed office door. DoorPeek was already
  fixed (465bbcb); the remaining cause was the CCTV-only `BehindYou` figure. `CctvAnomalyController.behind` put it a
  fixed 2.6 / 6 studs straight behind the player every frame, with no check for what was there.
- **Fix (`StarterPlayerScripts.ShopClient.CctvAnomalyController`, `behind`):** each frame a `Workspace:Blockcast` (2 x 3.4
  studs, collidable parts only, the player's character and the CCTV folder excluded) runs from the player backwards.
  The figure is pulled in so its back (measured from its bounding box) stops 0.25 studs before the first hit. A
  `GetPartBoundsInBox` body check at the final pose catches desks and door edges the cast misses. If the room behind is
  under 1.4 studs, or the body check hits, the figure is hidden (unparented) until there is room again. It also
  destroys itself once the entry's `Until` passes, so a hidden figure cannot reappear after the event.
- **New constants:** `BEHIND_PROBE`, `BEHIND_BODY`, `BEHIND_BODY_LIFT`, `BEHIND_GAP`, `BEHIND_MIN`.
- **Verified in Play** (fresh client copy of the controller, Cam05): player poses swept over the office (0.5-stud grid,
  8 headings, about 450 valid poses per figure) for Kuntilanak, Jiangshi and PocongGrey. The old placement put the body
  inside furniture, walls or the door in 228-243 poses; the new one in 0. The figure shows in roughly half the poses,
  mostly at the full distance; the office is small, so hiding is common. A Cam05 screenshot shows the figure standing
  in front of the closed office door, not in it.
- **Not tested:** the real two-player path (BehindYou needs a second crew member on camera), and the 6-stud
  `Waiting` variant in the bays.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeBehindYouClip`. Not saved, not published.
## 2026-12-09 (Pandu + Claude): closing a shutter offers QUARANTINE straight away, no call-back needed (Gameplay, not saved, not published)

Asked: once you know the car is an anomaly, you should be able to drop the shutter right away, and closing it should
bring up the QUARANTINE stamp without calling the customer back to the window first.

- **When it counts as "spotted":** the server does not decide this. Gating it on `spec.Anomalous` or
  `AnomalyManifest` would leak the hidden truth (the stamp would only appear for real anomalies). The player's own
  shutter close is the call. It works for any non-training customer who accepted the job and is waiting for the
  call-back (`customer.Waiting`).
- **Flow:** the customer waits ("Call to the window"). A player closes **any** shutter on the panel (Window or Bays).
  That player gets the stamp straight away in **shutter mode**:
  - prompt "Shutters down. Hold {Customer}'s car?";
  - RELEASE greyed out with "shutters are down" (the server also refuses Release in this mode);
  - QUARANTINE works as before: the customer stands up, `leave(Quarantine)`, settle, then the lockdown. With the
    window already shut, the lockdown goes straight to the Door phase;
  - "Not yet" leaves the customer seated and puts the Call-back prompt and the watch back. Another close offers it
    again.
  - Other players can still take the decision over through the customer's Decide prompt (`Handoff` keeps the mode).
- **Reach:** the decision is anchored to both the customer's root and the panel button pressed, so the player at the
  panel (about 48 studs from the waiting chairs, more than `DECISION_REACH` 45) can stamp it.
- **Shutter lock:** `ShutterLocked` while a car drives through now applies only to `ShopFrontConfig.PASS_LOCKED`
  (`Bays`). The Window is never locked by a passing car.
- **Where:**
  - `CustomerService`: `waitAgain` split into `armWait`. New `holdWaiting`, `shutterQuarantine` and
    `stopShutterWatch` (`ShopFrontService.OnToggled`, stopped on call-back, decision and `Remove`). Training
    customers get no watch.
  - `DecisionService`: `Ask(..., mode)`; the anchor may be a list; Release is refused in `DECISION_SHUTTER_MODE`;
    `OpenRemote` carries the mode.
  - `ShopFrontService`: `passLocked`, `Anchor(id)`.
  - `ShopFrontConfig.PASS_LOCKED`.
  - `ShiftShared.DECISION_SHUTTER_MODE` plus `COPY.Decision.PromptShutter` and `ReleaseShutter`.
  - `ShopClient.DecisionController` (shutter mode render).
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeShutterQuarantine` (the 6 scripts above).
- **Tested in Play** (real shift after a K skip vote; shutters opened with `ShopFrontDebug`, closed with the real
  panel prompt):
  - Customer 1 (anomalous, the Director escalated EB 8307 GA): Talk, Accept, waiting. Window closed: stamp opened in
    shutter mode with RELEASE greyed, customer prompt changed to Decide. QUARANTINE: order `Quarantined`, ShiftLog
    `Choice = Quarantine`, lockdown started at Door, then tow, `Lockdown` cleared.
  - Customer 2 (normal, no escalation): window closed, then "Not yet": still seated, prompt back to "Call to the
    window", no log row. Opening the window did not open the stamp; closing it again did (the watch re-arms).
  - A Release fired straight from the client in shutter mode was refused.
  - The order was set to Verified with a temp Script (not a real repair). Then the normal call-back: "is at the
    counter", RELEASE active, paid 237, ShiftLog `Release`.
  - No errors from these scripts.
- **Not tested:** the tutorial training car (reasoned: no watch on `Training`, and DecisionService still refuses
  Quarantine on training); multiplayer handoff in shutter mode; a phone tap; the Bays button as the trigger (same
  code path as Window); Window closing while a car is passing (reasoned from `PASS_LOCKED`).

## 2026-12-09 (Syu + Claude): blackboard lists tonight's anomaly signs (Gameplay, not saved, not published)

Owner request: the chalkboard in the garage (`Workspace.Garage.Papan`) only had maths doodles; it should show what
anomalies are active tonight. Jumpscares and scares are not anomalies, so they never go on the board.
- **What counts as an anomaly:** only `AnomalyDefinitions` (A1-A13), the customer traits that make a car the
  quarantine case. Director events (`AnomalyCatalog`, ambient sightings, escalation) and `HorrorService` scares
  (jumpscares, Prank) are not listed. The Training car never rolls anomalies (it uses `TrainingSpec`), so it is
  skipped by construction.
- **Hints, not the answer:** at shift start `AnomalyService.BeginNight(rng, endless)` draws tonight's pool of signs
  (rarity-weighted, shuffled): `AnomalyConfig.NIGHT_SIGNS = 4`, `NIGHT_SIGNS_ENDLESS = 6`. `AnomalyService.Pick` now
  only rolls from that pool, so the board is always true, but it shows more signs than the anomalous customer
  carries (1-2) and never says which customer. The "truth is never revealed mid-shift" rule holds.
  `TEST_ANOMALIES` still wins (the pool becomes that list). `AnomalyService.EndNight()` clears it,
  `AnomalyService.Tonight()` reads it.
- **Board:** new template `Workspace.Garage.Papan.ChalkSurface` (invisible Part laid on the tilted board face, found
  by raycast) with SurfaceGui `AnomalyBoard`: `Slate` (dark chalk colour + grain tile `99310308346139`), `Title`,
  `Underline`, `Signs` (UIListLayout + hidden `RowTemplate`), `Footer`. Font Patrick Hand. All style lives on the
  template. The old doodle `Plane_Plane.001.Decal` is set to Transparency 1 (kept, not deleted).
- **Copy:** `ReplicatedStorage.Shop.BlackboardShared` (`COPY` title/row/footer/idle, `SIGNS[id]` one chalk line per
  definition, `PATH`). New anomaly definition = add one `SIGNS` line.
- **Owner:** `ServerScriptService.ShopSystem.BlackboardService` (server only, clones `RowTemplate` per sign; the
  SurfaceGui replicates, no remote). `ShiftService`: `Start` -> `BlackboardService.Show(AnomalyService.BeginNight(...))`,
  end of `run` -> `EndNight` + `Clear` (board wiped during the report), `Init` -> `Clear`.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeBlackboard` (ShiftService, AnomalyService, AnomalyConfig).
- **Tested in Play (one client):** skip vote -> Night Shift 01 started by TutorialService -> board showed 4 signs on
  the client ([screenshot](assets/blackboard_anomaly_signs.jpg) from Edit preview). A temp probe ran `Pick` 400 times:
  every id came from tonight's pool (0 outside). `ShiftDebug Skip` ended the shift -> title, footer and rows cleared.
  New Shift (player remote) -> shift 3 showed a different set of 4, no stale rows. No errors from these scripts.
- **Not tested:** Endless (6 signs), a full natural shift to the report with an anomalous customer, phones (text size
  at distance), 2+ players.

## 2026-12-09 (Syu + Claude): DoorPeek no longer clips through the office door (Gameplay, not saved, not published)

Owner report: on CCTV the peeking ghost stood half through the closed office door.
- **Cause 1, the door swung into the ghost.** `DoorService.Hold(door, ajar, toward)` swings the leaf away from
  `toward`, and DoorPeek passed `spot.Hide.Position`. The office `Hide` sits beside the door (mostly in -Z), not behind
  it, so the dot product picked the wrong side: the leaf creaked about 31 degrees into the garage and swept straight
  through the peek spot. Now `toward = door bounding-box centre - Peek.LookVector * DOORPEEK_BEHIND (4)`, a point
  straight behind the door on the ghost's side, so the leaf always opens away from the ghost. Applies to every spot
  with a `Door` (Office, BackDoor).
- **Cause 2, half the body was inside the wall.** `Hide`/`Peek` were the root position, so the front half of deep
  figures (up to 1.56 studs: Kuntilanak, Rangda, Monster_08) sat inside the wall and door frame. New
  `doorPeekFront(template)` measures pivot-to-front from the bounding box, and the figure is placed that far behind
  the marker. **`Hide` and `Peek` now mark the front plane the figure must not cross.**
  - Office markers moved to that plane: `Hide` (-105.9, 0.05, 38.9), `Peek` (-105.9, 0.05, 40.7), `Lean` 24 (the
    wall's back face is -105.37, the trim -105.75).
  - BackDoor, Bay3Edge and Bay1Edge `Hide`/`Peek` moved 1.1 studs forward along their facing, so an average figure
    lands where it did before and only deep figures move back.
- `doorPeekTemplate` no longer falls back to a figure wider than `DOORPEEK_MAX_WIDTH` after 8 tries; it returns nil
  and the event is skipped.
- **Tested in Play (Office spot, forced):**
  - KuntilanakMerah run: the leaf opened into the office (x -103.6), zero overlap ticks between the Body and the
    leaf for the whole event, slipped back, and the door closed afterwards.
  - Kuntilanak (deepest figure) posed at the peek with the door held: 0 parts touching the leaf. Screenshots from
    the laptop, from the garage, from Cam03's position (above the door, garage side) and from Cam05's position
    (inside the office): figure clear of the wall and door, leaf open into the office.
  - The shots are from the camera positions, not through the CCTV UI and its night-vision filter.
- **Not tested:** BackDoor and the two bay spots after the 1.1-stud move (an overlap scan in Edit flagged walls at the
  bay edges with T-pose boxes, which may be false positives; look at them by eye). The new door direction on the
  BackDoor double door.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeDoorPeekClip` (AnomalyCatalog and the DoorPeek markers).
- **T-pose check (owner asked after seeing a T-posed ghost in a test shot):** that shot was a frozen test copy (a clone
  has no playing animation), not the live event. Checked in Play: all 12 figures DoorPeek can pick, spawned with an
  anchored root and Idle played like `Kit.Animate`, play Idle on the client (bone transforms up to 40-44 degrees, the
  three pocong 4 degrees, track length 6.4 s / 3.0 s); a row screenshot shows arms down, no T-pose. A live forced
  DoorPeek was photographed mid-peek from the laptop: arms down, leaning, door open into the office. No code change.

## 2026-12-09 (Syu + Claude): Everyone carries a flashlight, F toggles it (Gameplay, not saved, not published)

Asked: "always carry a flashlight, find a 3D flashlight, press F to turn it on". Also reported: the old blackout
flashlight is barely visible when it turns on.

Backups: `ServerStorage.ScriptBackups.2026-12-09_BeforeFlashlightCarry` (ShopServer, ShopClient, ShiftShared).

- **Model:** Creator Store "PBR flashlight" 15056418026 (static, see
  [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), "Carried flashlight"). Template
  `ReplicatedStorage.Shop.HandFlashlight`: Handle + Lens MeshParts, `Grip` attachment, `Muzzle` attachment with
  `Beam` SpotLight (brightness 4, range 48, angle 55, warm white, shadows) and `Spill` PointLight, both disabled at
  rest, `HandMount` RigidConstraint, attribute `ViewOffset` (first-person position).
- **Config:** `ReplicatedStorage.Shop.FlashlightShared` (names, cooldown 0.25 s, keys F / DPadDown, button copy).
- **Server:** new `ShopSystem.FlashlightService` (started in `ShopServer` after CctvAimService).
  - Clones the template into every character on spawn and points `HandMount.Attachment1` at `RightGripAttachment`
    (R15 and R6; re-points if the hand is rebuilt).
  - Owns the state: player attribute `FlashlightOn`. Remote `Shop.Remotes.Flashlight` toggles it, limited to one
    toggle per 0.25 s per player. The state survives respawn.
- **Client:** new `ShopClient.FlashlightController` (started last in `ShopClient`).
  - F / gamepad DPadDown via `ContextActionService`, plus the HUD button `MainHUD.BottomRight.Tools.Light` (a copy
    of Build, key "F", label LIGHT / LIGHT ON). That button is the mobile control.
  - Every client renders every player's beam from the attribute, so teammates see your light.
  - In first person the own hand copy is dark (the body is hidden) and a camera-space copy of the template is shown
    lower-left with its beam on, so the light follows where you look. Out of first person (Hold, close-ups) the hand
    copy lights instead. `CameraMode` and `CameraOffset` are not touched.
- `ShiftShared` Menu Controls: new row "Flashlight on / off  F".
- **Key conflict:** the only other F binding is the CCTV monitor prompt (`DecorTemplates.CctvMonitor`,
  `CctvPrompt`). Tested: next to the monitor F opens the prompt and does not toggle the light; elsewhere F toggles
  the light. Menus, case files and CCTV already sink F.
- **Tested in Play (solo):** model mounted on RightHand; F on/off; HUD label; 10 remote fires in one frame gave one
  toggle; `LoadCharacter` respawn gave exactly one model and kept the light on; first-person view model shows with
  the beam lit; hand beam points forward and slightly down once the idle animation runs; no errors from the new code.
- **Not tested:** a second player seeing the beam (reasoned only: the attribute replicates and every client renders
  it), a real phone tap on the button, gamepad DPadDown.
- **Open:** `HorrorController`'s blackout flashlight (`Shop.Flashlight`, dim, shadows from inside the head is the
  likely reason it looks invisible) still turns on at blackout and now stacks with this one. It was not touched
  because another session owns HorrorController; remove it there.

## 2026-12-09 (Aizu + Claude): Menu buttons free the mouse only while on screen (Gameplay, saved v606, not published)

- **Report:** during play on PC the mouse pointer stayed free next to the centre dot, so looking around needed a held
  right-click.
  - The dot was showing, so the Alt toggle was locked and the camera was Custom.
  - Roblox re-locks `MouseBehavior` every frame in `LockFirstPerson` (tested: setting it to Default came straight back
    to LockCenter). So the cause has to be a `Modal` GuiButton counting as visible.
  - There are 16 Modal menu buttons (dialogue choices, work order Later, shift report, restock, shop, case file, pause,
    briefing, orientation evidence, build exit, tool wheel catcher, admin close).
  - A panel slid off-screen (the work order's hidden position is past the right edge), clipped, or left Visible inside
    a running UI still frees the mouse in first person. The exact one in the screenshot wasn't reproduced here.
- **Fix in `FirstPersonCameraController`:**
  - Every Modal button in PlayerGui is tracked (marked with attribute `MenuCursor`, so template clones are tracked
    too).
  - Every 0.1 s (`FIRST_PERSON.MODAL_CHECK_INTERVAL`) its `Modal` is set to whether it is really on screen:
    - every ancestor is Visible and the ScreenGui is Enabled;
    - its size isn't zero;
    - it isn't clipped by a `ClipsDescendants` parent;
    - it is inside the viewport.
  - The centre dot hides while a menu frees the cursor. `Debug().MenuCursor` lists the buttons currently freeing it.
  - `FirstPersonUI.Cursor` (the Alt toggle) is left alone.
- **Tested** (solo Studio Play):
  - 16 buttons tracked, none freeing at start.
  - A dialogue choice shown: Modal on, dot hidden. Choices hidden: off, dot back.
  - Work order with Decide visible at its off-screen position: stays off. Moved on screen: on. Hidden: off. No errors.
- **Not tested:**
  - The real multiplayer session from the screenshot.
  - Roblox's own menus (emote wheel, avatar context menu), which this can't control.
  - In Studio the mouse also stays free until you click into the game view.
- **Backup:** the version before this change is `ServerStorage.ScriptBackups.2026-12-09_BeforeCrosshair` plus the
  crosshair/Alt changes in the entry below. No separate backup was taken for this edit.

## 2026-12-09 (Aizu + Claude): Class screen tabs renamed CLASS / EXCLUSIVE (Lobby saved v311, Gameplay saved v601, not published)

- **Change:** the class screen tabs read **CLASS** (was SHOP) and **EXCLUSIVE** (was GACHA). The seven-sins classes
  are the exclusive classes.
- **Where:** `ReplicatedStorage.PlayerData.GachaConfig.COPY.TabShop` / `TabGacha`, changed in both places so the two
  copies stay identical (same source length, 4345). `RoleScreen` reads them through `PaintUI.Spaced`.
- **Unchanged:** the gacha machine's own text (board, prompt, open title "GACHA", "FROM GACHA" action) and the internal
  names.
- **Checked** in Edit: the spaced labels measure 85 px and 157 px, so the tab row ends at x 920, and the `Count` label
  starts at 1007. They don't overlap.
- **Not checked:** the screen opened in Play.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeClassTabs` in both places.

## 2026-12-09 (Syu + Claude): admin panel can give and remove game passes (Lobby and Gameplay, saved Gameplay v601 + Lobby v311, not published)

- New admin section GAME PASSES: positive amount gives, negative removes the admin grant. Saved in
  `profile.Data.GrantedPasses` so the join ownership check does not wipe it. VIP Car grant also works in `CarService`.
- Edited: `PlayerDataService`, `Admin.AdminServer`, `Admin.AdminConfig` (both places), Lobby `CarService`.
  Backups: `ServerStorage.ScriptBackups.2026-12-09_BeforeAdminPasses`.
- Tested give / remove / bad key in both places. Not tested: rejoin with a grant, non-owner account.
  Details: [GAME_PASSES_HANDOFF.md](GAME_PASSES_HANDOFF.md).

## 2026-12-09 (Syu + Claude): five more game passes (Lobby and Gameplay, saved Gameplay v600 + Lobby v310, not published)

- **What:** Bigger Stacks (149), Fast Hands (249), Second Wind (349), Workshop Tycoon (299), Night Owl (99). All show in
  the PASSES tab. Effects and ids: [GAME_PASSES_HANDOFF.md](GAME_PASSES_HANDOFF.md).
- **Where:** `PassConfig` + `ItemConfig` (both, identical), `PlayerDataService` (both), new `StarterPlayerScripts.PassChatTag`
  (both), Lobby `CarService`, `SupplyCounter`, `SupplyScreen`, `workspace.LobbyCars.NightOwlPaint`; Gameplay
  `ShiftService`, `EconomyService`, `RetailCustomerService`, `ShiftShared` (notice `SecondWind`), `ShopClient.ClassController`.
  Backups: `ServerStorage.ScriptBackups.2026-12-09_BeforeMorePasses`.
- **Tested:** stack cap, car paint on/off, chat tag, pay multiplier, prompt hold 2 s → 1.5 s. Not run: Second Wind.
- **Note:** Second Wind was planned as a revive, but nothing in the game kills players, so it forgives the first Endless strike instead.

## 2026-12-09 (Syu + Claude): game passes + SHOP / PASSES tabs at the supply counter (Lobby and Gameplay, saved with the next entry, not published)

- **What:**
  - New passes: 2x Coins (299 R$), 2x XP (249 R$), +1 Item Slot (199 R$). VIP Car is listed too.
  - Supply counter shop panel has SHOP / PASSES tabs. Pass rows show the live price or OWNED.
  - Details: [GAME_PASSES_HANDOFF.md](GAME_PASSES_HANDOFF.md).
- **Where:** `ReplicatedStorage.PlayerData.PassConfig` (new, both places), `ItemConfig` (both),
  `PlayerDataService` (both), Lobby `CounterScreen.Content.Panel.Tabs`, `LobbyClient.SupplyCounter`, `SupplyScreen`,
  `LobbyClient`. Backups in `ServerStorage.ScriptBackups.2026-12-09_BeforeGamePasses`.
- **Tested:** Studio Play in both places (owner account). Not tested: real purchase, XP doubling run, phone HUD with 5 slots.
- **Open:** the three passes still use the default icon.

## 2026-12-09 (Syu + Claude): admin panel + global announcements (Lobby and Gameplay, saved Gameplay v598 + Lobby v307, not published)

- **What:**
  - F2 / `ADM` button panel for group 225192202 rank 253+ (and anyone in Studio).
  - Details and every button: [ADMIN_PANEL_HANDOFF.md](ADMIN_PANEL_HANDOFF.md).
- **Lobby:**
  - Coins, cash, items, classes, class XP, free gacha pulls, replay the orientation, announcements.
- **Gameplay:**
  - Till money, coins/cash, items, classes, perks.
  - Skip customer, reset the clock, skip the orientation.
  - Jumpscare per kind, force any anomaly.
  - Install every tycoon upgrade, single upgrades/lifts/parts/decor, announcements.
- **Announcements:**
  - Red name + verified glyph banner.
  - Text is filtered by TextService.
  - "every server" goes through MessagingService topic `AnomalyAdminAnnounce`, which both places subscribe to.
- **New:**
  - `ReplicatedStorage.Admin` (AdminConfig, AdminAction, Announcement).
  - `ServerScriptService.Admin.AdminServer`.
  - `StarterGui.AdminUI` and `StarterGui.AnnouncementUI`.
  - `StarterPlayerScripts.AdminClient` and `StarterPlayerScripts.AnnouncementClient`.
  - `PlayerDataService.AdminGrant` (both places).
- **Changed (Gameplay):**
  - `UpgradeService.Grant` (the purchase body is split into `buy`).
  - `ShiftService.AdminSkip/ResetClock`, `TutorialService.AdminSkip`.
  - `TycoonConfig.ADMIN_GRANT_CREDIT`.
- **Backups:** `ServerStorage.ScriptBackups.2026-12-09_BeforeAdminPanel` in both places.
- **Tested:**
  - Every grant and action listed in the handoff, solo in Studio, in both places.
  - The till is unchanged after tycoon grants.
- **Not tested:**
  - A non-admin in a live server.
  - An announcement between two real servers.
  - Skip or clock during a running shift.
  - The phone layout.

## 2026-12-09 (Syu + Claude): hired staff no longer carry into Endless runs (Gameplay, saved v595, not published)

- **Bug:**
  - `EconomyService.BeginRun` resets the workshop, which sets the staff to none, but `StaffService.sync` only ever
    spawned NPCs.
  - A Mechanic from the host's saved workshop kept working in the run for free (`PayWages` saw no staff).
  - A carried-over guard just walked around, because `securityScan` found no level.
- **Fix** (`ServerScriptService.ShopSystem.StaffService`):
  - New `dismiss(role)`: `sync` removes the Mechanic when `Staff.Mechanic` is off and Security when its level is 0.
    Dismissing Security also clears `tracked`/`tries`.
  - `doMechanic` stops a job when its NPC is gone. The car gets `MechanicSkipped` and the "MechanicStopped" notice
    instead of a free repair.
  - `sync` already runs on `EconomyService.Changed`, which `BeginRun` fires through `publish`.
- **Tested** (solo Studio Play, temp script):
  - `SetStaff` Mechanic + Security spawned 2 NPCs.
  - `BeginRun` left 0 NPCs (run staff: none).
  - Hiring a Mechanic again inside the run spawned 1.
  - No script errors. The animation HTTP 502 lines in the log were Roblox asset delivery being down.
- **Not tested:**
  - A run starting while the Mechanic is mid-job.
  - Wages at the end of a real Endless shift.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeStaffRunFix.StaffService`.

## 2026-12-09 (Syu + Claude): car lift now raises the car for tire jobs (Gameplay, saved v595, not published)

- **Before:** the bay lift ($500, GARAGE tab) was a static model. Its arms sat at 4.8 studs, through the car body.
  The server skipped the jack, but `RepairWheelController.toolReady` still asked for the jack, so the "no jack" perk
  never worked from the client.
- **Template** `ServerStorage.LiftTemplate`:
  - The four arm carriages (`Car_lift_weight_l/r`) now rest on the floor (arm tips 0.52 above it) and carry the
    attribute `Carriage`.
  - The arms are angled 35° toward the middle of the bay.
  - Both post pairs moved from ±6.6 to ±3.5 along the car. At ±6.6 a post stood right in front of the front wheel
    and blocked the tire camera.
  - The jack's four sounds (`PumpSound`, `ClunkSound`, `LowerSound`, `ClangSound`) were copied onto
    `Car_lift_panel_LOD1`.
- **Config** (`TycoonConfig.LIFTS`): `RaiseHeight` 2.4, `PadGap` 0.15, `CarriageAttribute`. The description now says
  the lift raises the whole car.
- **Code:**
  - `LiftService.Pose(car, key, level)` moves the carriages up and, once the pads reach the body, raises the whole car
    with the new `VehicleService.SetRaised`. Levels at or below 0 still go through `SetLevel`, so a flat car's lean is
    unchanged.
  - `LiftService.Sound(car, name)` returns that bay lift's sound.
  - `RepairService`:
    - In a bay with a lift (`lift.hoist`) no `CarJack` is cloned, and pump/lower drive `LiftService.Pose`.
    - The wheel start payload sends `lift = true`.
    - `StopCar` snaps a raised car and its arms back down.
  - `RepairWheelController`: with `lift`, the Jack and Lower stages need no tool. The panel uses the new
    `RepairShared.COPY.Wheel.LiftStepNames` / `LiftStages` ("Raise the lift", "Lower the lift").
- **Tested** (solo Studio Play, a Saloon placed in Bay 1 by a temp script, lift bought through `LiftService.Buy`):
  - The panel showed "Raise the lift" and "NO TOOL NEEDED".
  - Six Space presses raised the car from 2.20 to 4.60, with the pad tops (3.08) under the body bottom (3.11). The FL
    wheel came off and step 2 opened.
  - `RepairService.StopCar` brought the car back to 2.20 and the arms back to the floor.
  - A car in Bay 2 (no lift) still got the `CarJack` and "Use the jack [3]".
  - No errors.
- **Not tested:**
  - Finishing align, nuts and "Lower the lift" by hand. The lowering uses the same `moveLift` → `Pose` path that
    `StopCar` exercised.
  - Cancelling before the wheel comes off.
  - A flat-tyre car (negative start level).
  - The helper (second player).
  - Phone.
  - A real customer car driven into the bay.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeLiftRaise` (LiftService, RepairService, VehicleService,
  TycoonConfig, RepairShared, RepairWheelController, LiftTemplate).

## 2026-12-09 (Aizu + Claude): New CCTV camera model, pan seen by every player (Gameplay, saved v591, not published)

- **Model:** all six cameras in `Workspace.ShopSetup.CCTVCameras` (Cam01–Cam06) now use the team's camera model (four
  MeshParts with SurfaceAppearance, meshes 10462858958/59/61/29).
  - Each rig is a Model (`ModelStreamingMode` Atomic, anchored, no collide/touch/query) with four parts:
    - `Mount`: the wall bracket. It stays still.
    - `Neck` (`Swivel = "Yaw"`): turns left and right.
    - `Hinge` and `Housing` (`Swivel = "Head"`): turn left and right and tilt.
  - Each mount sits on the wall the old plate was on (raycast). The head's rest direction is the marker's old look
    direction.
- **Markers** (`ShopSetup.Markers.CCTV.CamXX`):
  - Each marker moved to just in front of its lens, about 1 stud from where it was. The look direction, attributes and
    order are unchanged.
  - New attributes: `Pivot` (world hinge point) and `LensOffset` (lens in the head frame).
  - The server-written `AimYaw` / `AimPitch` attributes hold the shared pan.
- **Shared pan:**
  - `CCTVController` sends the pan with `Remotes.CctvAim` at most every 0.1 s, when it changed by 0.5° or more, and
    once more when you switch camera or close.
  - `ShopSystem.CctvAimService` (new, started in `ShopServer`) checks the marker, rate-limits (0.05 s), clamps to
    `PanYaw`/`PanPitch` (default 40/18) and writes the attributes.
  - New client `ShopClient.CctvRigController` (started in `ShopClient`) moves `Neck`/`Head` parts with `BulkMoveTo`. It
    eases them (response 7) only while a camera is moving, then disconnects Heartbeat.
    - The viewer's own camera follows their input directly (`SetLocal`).
    - Rest offsets are cached per rig model, so streaming out and back in is handled.
  - Opening a camera now starts from its shared pan, so the view matches where the camera is pointing.
- **View math:** when the marker has `Pivot`, the CCTV view turns around the same hinge as the head (world-up yaw,
  then pitch) from `LensOffset`. Markers without it keep the old math.
- **Config:** `ReplicatedStorage.Shop.CctvShared` (new) holds the remote and attribute names, limits, send rate and
  swivel speed.
- **Tested** (solo Studio Play):
  - Firing `CctvAim` (30, −10) set the attributes, and the client head turned exactly −30° yaw and the pitch changed
    by +20° between −10 and +10.
  - (99, 99) was clamped to 40 / 18. (0, 0) returned to rest, matching the marker look exactly.
  - The neck turns with the yaw. At rest each view point equals its marker, 0.05 in front of the lens and outside the
    housing.
  - Screenshots show the rig on the wall and the panned head. No errors.
- **Not tested:**
  - Opening CCTV through the laptop and panning with keys. The `sendAim` path in `CCTVController` didn't run, because
    the laptop UI couldn't be driven here.
  - A second player watching the head move.
  - How the six views look after the ~1 stud marker move.
  - The camera anomalies placed relative to markers (`AnomalyCatalog` raycasts from marker positions).
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeCctvRig` (old CCTVCameras, markers, CCTVController,
  ShopClient, ShopClientConfig, ShopServer, and the source model `CCTV_SourceModel` moved out of Workspace).

## 2026-12-09 (Pandu + Claude): Paid perks Jumpscare Everyone + Detect Anomaly (Gameplay, saved v589, not published)

- **Developer products, pay per use** (Open Cloud, universe 10777476810, both on sale):
  - Jumpscare Everyone: `3741896500`, 49 Robux.
  - Detect Anomaly: `3741896472`, 149 Robux.
  - Icons are crops of the in-game props. Sources: `art/gamepass/jumpscare_icon.png` and `detect_icon.png` in the
    project folder.
- **Props:** `Workspace.ShopSetup.Office.PerkProps` sits on the grey counter by the office window, next to the laptop.
  - `Jumpscare` is a small cardboard box cloned from `Workspace.Box`.
  - `Detect` is `ToolModels.Scanner` scaled to 1.6.
  - Each has a `PerkPrompt` cloned from the laptop's Custom `ShopPrompt`. `PerkService` sets the prompt texts from
    `PerkConfig.COPY`.
- **Flow:**
  - Pressing E uses a stored charge if the player has one. Otherwise it opens the Robux purchase.
  - A purchase is used right away once the receipt is saved. If it can't be used yet, the charge stays saved for
    later.
  - The purchase isn't offered when it would be wasted. Detect shows "No customer car" when there's no car, and
    Jumpscare shows "Nobody else is here" or "still resetting".
- **Jumpscare:** every other player with a character gets `HorrorService.Scare(victim, kind)`.
  - Per victim, the figure is random (monster or ghost, `HorrorShared.PickFigure`) and so is the style, from
    `PerkConfig.SCARE_KINDS` = Face, Grab, Ceiling. Tested in Play: Grab and Ceiling (Jiangshi) both play with no
    errors.
  - There's an 8 s server-wide cooldown.
  - The buyer sees "Everyone else just got a scare. N left."
  - The victims see "<name> pulled a prank on everyone" after 1.6 s.
  - It changes no score.
- **Detect:** reads the current customer car from the new `ShiftService.CurrentCase()`.
  - The car must be a non-training car that hasn't been decided yet (not `Leaving`).
  - The result is correct 80% of the time (`DETECT_ACCURACY`).
  - The reading is rolled once per car and shared, so buying again can't average it out.
  - Reading the same car again is free and repeats the result.
  - The messages live in `ShiftShared.COPY.Notices.Perk*`.
- **Data:**
  - Charges are stored in `PlayerDataConfig.TEMPLATE.Perks` (sanitised, capped at 99) and shown on the player as
    `Perk_Jumpscare` / `Perk_Detect` attributes.
  - The receipt goes through the one `ProcessReceipt` in `PlayerDataService`. It is granted only after a confirmed
    save, keyed by PurchaseId, as before.
  - New API: `OnPerkGranted`, `PerkCount`, `UsePerk`.
- **New files:**
  - `ReplicatedStorage.PlayerData.PerkConfig`.
  - `ServerScriptService.ShopSystem.PerkService`, started from `ShopServer`. It has `PerkService.Trigger(player, id)`.
- **Backups:** `ServerStorage.ScriptBackups.2026-12-09_BeforePerks` holds PlayerDataService, PlayerDataConfig,
  ShiftService, ShiftShared and ShopServer.
- **Tested in Studio Play (solo):**
  - The prompt texts are set.
  - Detect and Jumpscare are refused with no car and when solo.
  - On the first real car, Detect used 1 charge and showed "reads normal". The car was in fact normal.
  - Reading the same car again was free.
  - The notices reached the client.
  - `GetProductInfoAsync` returns both products as on sale.
  - No errors.
- **Not tested:**
  - Pressing E on the props. Prompts don't show under MCP Play, and the laptop's prompt doesn't either.
  - The Robux purchase dialog and the receipt-to-auto-use path. ProfileStore runs in mock mode in Studio.
  - Jumpscare on real victims, which needs 2+ players.
  - Phone layout.

## 2026-12-09 (Aizu + Claude): Shelf products use the team's own models (Gameplay, saved v587, not published)

- **What changed:** the five shelf products in `ReplicatedStorage.Shop.RetailAssets.Products` now use the models built
  in Workspace instead of the Toolbox meshes from earlier today. The source models in Workspace were deleted
  afterwards (saved v588); the templates are the only copies.

  | Product | From | Size W × H × D | Turned |
  |---|---|---|---|
  | `Coolant` | `coolant` | 0.36 × 0.90 × 0.40 | 0° |
  | `SparkPlugs` | `spark` | 0.70 × 0.18 × 0.31 | 270° (picture side out) |
  | `OilFilter` | `OIL FILTER` | 0.50 × 0.55 × 0.50 | 0° |
  | `HeadlightBulb` | `HeadlightBox` | 0.84 × 0.44 × 0.56 | 270° (label out) |
  | `WiperBlades` | `WiperBox` | 0.84 × 0.44 × 0.56 | 270° (label out) |

- **How each template is built:**
  - `Visual` holds one cloned MeshPart, keeping its SurfaceAppearance (anchored, no collide/touch/query/shadow,
    massless).
  - `Base` is resized to the new box with the pivot at the bottom centre. `WiperBlades` used to have its pivot 0.09
    above the bottom; that is fixed.
  - The `Width`/`Height`/`Depth`/`Source` attributes are updated.
- `EngineOil` is unchanged; there is no team model for it yet.
- **Not Toolbox assets:** each source has only a MeshPart and a SurfaceAppearance, no scripts.
- **Tested** (Studio Play): shelves D3/D5 render coolant, oil filters, spark box, headlight and wiper boxes with the
  label side facing the aisle.
- **Problem found:** the box ColorMaps `112793727191488` (headlight) and `134183012469556` (wiper) don't load in Play.
  - They render plain grey, and so did the original `HeadlightBox`/`WiperBox` in Workspace.
  - The output shows HTTP 502 / "being generated" for these uploads, so they are probably still processing.
  - Recheck later. If they stay grey, re-upload the textures.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeOwnProductModels` (the five old templates).

## 2026-12-09 (Pandu + Claude): VIP Car game pass created and wired (Lobby saved v305 + Gameplay saved v589, not published)

- **Game pass:** "VIP Car", id `2114779270`, 99 Robux, on sale, in universe 10777476810. It was created through Open
  Cloud.
  - Icon asset `130507575960085`: a graded photo of the lobby van with a VIP diamond and "ROOM FOR 6", set in
    Josefin Sans and Special Elite. It is safe for the round crop. Source: `art/gamepass/vip_car_icon.png` in the
    project folder, not in this repo.
  - **Regional pricing is NOT on.** The API accepted the field but ignored it (`enabledFeatures` stays empty). Turn
    it on in Creator Dashboard > Monetization > Passes > VIP Car.
- **`ReplicatedStorage.Matchmaking.MatchConfig.BIG_CAR_PASS_ID`** is now `2114779270`, edited in BOTH places.
  - Both copies have the same code hash (djb2 14588997), as the contract requires.
  - Backups: `ServerStorage.ScriptBackups.2026-12-09_BeforeVipPassId` in each place.
- **Buy once:** this was already built. `CarService.refreshPass` checks `UserOwnsGamePassAsync` on every join, so a
  past buyer gets rooms of 5-6 in every later game. `PromptGamePassPurchaseFinished` unlocks the room straight after
  a purchase. The popup now shows its Body and the GET VIP CAR button instead of "isn't on sale yet".
- **Tested in Lobby Play:**
  - `GetProductInfoAsync` returns VIP Car, 99, for sale, with the icon.
  - `UserOwnsGamePassAsync` works. The test account already owns the pass because it is the creator.
  - No errors.
- **Not tested:** a purchase by a non-owner, and the popup's buy button by click.

## 2026-12-09 (Aizu + Claude): Crew list and Tools/Build plates tidied (Gameplay, saved v579, not published)

- **Problem:** text sat on, or outside, the torn edges of the dark backgrounds. In the crew list (Tab), the panel itself
  was the brushed frame, so the title, "ON SHIFT" and the status ran into the ragged border. On the HUD plates, the
  Q/B key letters sat in the plate's top-left corner, outside the paint.
- **Crew list (`StarterGui.CooperativeUI`):**
  - The panel's own image is hidden (`ImageTransparency` 1). A clone of `ProcedureUI.Panel.Frame` (same brushed frame,
    191916, 0.12) is added as `Panel.Frame`, oversized `{1,88},{1,40}` behind the content, the way the procedure card
    does it.
  - The panel is more compact: 400 wide (was 470) with 18 px side padding, and moved to y 104 so it no longer covers
    the objective line.
  - Header 36 tall (title 19, count 13, 1 px rule). Rows 38 tall (were 46), with a 26 px avatar, name 17 / role 13 /
    status 15, and name and status truncated with "…". Hint 24 tall, size 12.
- **HUD plates (`MainHUD.BottomRight`):**
  - Plates are 46 tall (were 58). The key letter sits on the left, vertically centred, inside the paint.
  - `Tools.Build` and `Items.SlotTemplate` are 84 wide, with the label centred after the key.
  - `Tools.ToolPlate` is 156 wide (was 176), with a 38 px icon after Q and the label after the icon.
  - Label size 14 everywhere, truncated. BottomRight is 136 tall.
- **No code changed:** `CrewController`, `ToolWheelController` and `ItemController` only set text and icons.
- **Tested** (Studio Play, PC, 1222×591 viewport): Tab shows the crew list with all text inside the frame. Q TOOLS
  and B BUILD sit inside their plates. No new errors (the output has unrelated texture load failures on
  `Workspace.Box`).
- **Not tested:**
  - Phones (both panels keep their `Fit` UIScale).
  - Item slots with real items in them.
  - Four players in the crew list.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeCrewHudTidy` (CooperativeUI, MainHUD.BottomRight).

## 2026-12-09 (Aizu + Claude): First-person cursor stays locked, centre dot, white objective highlight (Gameplay, saved v577, not published)

- **Why the camera needed right-click on PC.** Alt toggles a free cursor (Syu's 2026-12-07 change). Alt+Tab, to
  switch to Studio or another window, counted as an Alt press, so the cursor came back free and looking around needed
  a held right-click. Reproduced in Play: Alt+Tab left `FirstPersonUI.Cursor` (Modal) shown.
- **Fix in `ShopClient.FirstPersonCameraController`:**
  - Alt toggles on key **release**, and only if no other key was pressed while it was held. Alt+Tab, Alt+F4 and
    similar combos no longer free the cursor.
  - `UserInputService.WindowFocusReleased` locks the cursor again (and clears a pending Alt).
  - A plain Alt press still frees and re-locks the cursor, with the same notices.
- **Centre dot:** new `StarterGui.FirstPersonUI.Dot` (5 px round Frame, D3D3D0 at 0.1 transparency, 191916 stroke).
  - `refreshCursor` shows it only when the camera is Custom, no `Hold` is active, and the cursor is locked.
  - It hides in close-ups, build mode, the intro and while Alt has freed the cursor.
  - Config: `ShopClientConfig.FIRST_PERSON.CROSSHAIR = "Dot"`.
- **Objective highlight is white:** `ReplicatedStorage.Shop.UIAssets.ObjectiveHighlight` FillColor and OutlineColor are
  now FFFFFF (was gold). Fill transparency stays 0.8. `RepairAssets.NutGlow` and `BatteryDropMark` are unchanged.
- **Tested** (solo Studio Play, PC):
  - After the intro: Custom, `LockCenter`, dot shown at the exact screen centre, hidden during the Scriptable intro.
  - Alt+Tab: still locked. Alt: freed (dot hidden, Modal shown). Alt again: locked (dot back).
  - The runtime highlight clone is white. No errors in output.
  - The MCP input and Luau tools flip the camera to Scriptable themselves (Assistant log "execute_luau changed
    camera type"). That's a test-tool artefact; the camera was set back to Custom between checks.
- **Not tested:**
  - Real Alt+Tab focus loss (`WindowFocusReleased`).
  - How the dot looks on screen (the capture tool hides it).
  - Phones (the dot shows there too).
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeCrosshair` (FirstPersonCameraController, ShopClientConfig,
  FirstPersonUI, ObjectiveHighlight).

## 2026-12-09 (Pandu + Claude): Router prompt Custom, CleaningUI removed, wheel/tow/shut-out checks (Gameplay, not published)

- **Router prompt:** `Workspace.ShopSetup.Router.Box.PromptPoint.RouterPrompt` now uses `Style = Custom`. It is the
  last Default prompt in Workspace. `PromptController` already draws the 3 s hold bar.
- **CleaningUI:** `StarterGui.CleaningUI` was unused after the cleaning minigame was removed, and nothing referenced
  it. It was moved to `ServerStorage.ScriptBackups.2026-12-09_BeforeWheelSpinShutter.CleaningUI`, not deleted.
- **Checked in Play** for the wheel-spin and shutter work in the entry below:
  - **Shut-out lines:**
    - An anomalous customer said "dark now. that's alright. i know the way back."
    - A normal customer said "Hey! I'm standing right here! ..."
  - **Wheel direction:** the client measured the top of each tyre against the car's travel. Customer car leaving:
    2089 frames with the car vs 43 against. A real `TowService.Tow` run from a temp Script (removed): hitched at 34 s,
    10272 vs 220. The few against are turns and reversing.
  - **Phone (iPhone 17 Pro landscape):**
    - The Router and Sweep prompts render in the Custom style (TAP).
    - The shut-out line shows in the dialogue box.
- **Handed off:** the Lobby CAR panel phone layout went to the Lobby session that found it.

## 2026-12-09 (Aizu + Claude): shopper basket hangs from the hand and swings (Gameplay saved v573, not published)

- **Bug:** `ensureBasket` welded the basket rigidly at a pose worked out from the body, not the hand, so it floated
  beside the leg.
- **New template** `ReplicatedStorage.Shop.RetailAssets.Basket`, built from the team's basket mesh
  (`Workspace.Bucket`, 2 MeshParts + SurfaceAppearance, 0 scripts), scaled to 1.35 studs long:
  - `Shell` and `Handle` are welded to an invisible `Base` (PrimaryPart, density 0.1).
  - `Base.Grip` sits at the top of the handle.
  - `Base.Swing` is a BallSocketConstraint: cone 35°, twist ±15°.
  - `Base.Upright` is an AlignOrientation: responsiveness 9, max torque 60.
  - `Base.HandGrip` and `Base.Facing` are attachments that the code moves onto the shopper.
- **`RetailCustomerService`:**
  - `ensureBasket` puts `HandGrip` in the left hand at `HAND_OFFSET`, puts `Facing` on the root, places the basket so
    `Grip` meets the hand, and turns on `Swing` and `Upright`. The basket then hangs from the hand, sways as the
    shopper walks and turns, and settles upright facing their way.
  - `ClearCarried` also removes both attachments.
  - Items sit in 3 columns along the basket's length and 2 rows across. Long items are turned to lie lengthwise.
  - These shopper rigs have no `LeftGripAttachment` or `RootAttachment`, which is why the template carries its own.
- New keys in `RetailCustomerConfig`: `BASKET_HAND`, `BASKET_HAND_GRIP`, `BASKET_FACE`, `BASKET_HOLD`,
  `BASKET_ROW_GAP`, `BASKET_LAYER_HEIGHT`. `HAND_OFFSET` is now (0, -0.35, 0).
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeBasketSwing` (old template, service, config).
- **Tested in Play (`RetailDebug` Spawn):**
  - The basket appears when the first item is taken.
  - The gap between the hand and the handle stays at 0.00.
  - It tilts up to 12° and lags up to 34° in yaw when the shopper turns or starts walking, then settles to 0°.
  - It replicates to the client.
- **Not checked:** a clean screenshot from the player's view.
- The source model `Workspace.Bucket` was deleted afterwards (saved v574). The template is the only copy.

## 2026-12-09 (Pandu + Claude): car tyres spin; closing the shutter turns the outside lights off and sends the waiting customer away (Gameplay, not published)

- **Tyres spin**
  - Physics cars driven by `DriveAlong` while frozen had their wheel Colliders welded (`CarWeld`) to Root, so the
    tyres never turned.
    - `PhysicsCarService` now locks each wheel `Collider` with a `Motor6D` named `WheelMotor`, carrying the
      attributes `Axle`, `Up`, `Radius` and `Front`, the same as `VehicleService.mount` does.
    - This applies in `Freeze` and `ResetPose`. `Release` removes the weld or the motor. Steering parts stay welded.
  - `ShopClient.WheelController` finds the motor on the wheel itself, on `Tire`, or on `Collider`.
  - **Tow truck:** the `RootWeld` on each of `ServerStorage.VehicleTemplates.TowTruck.Wheels.Wheel_*` was replaced
    with a preplaced `WheelMotor`.
- **Shutter closed**
  - **Outside lights:**
    - The four `Workspace.StreetLight."Street Light 03"` models are tagged `OutsideLight`.
    - `ShopFrontService.publish` is the only writer. It turns their Lights off and their Neon parts to
      `ShopFrontConfig.DARK_MATERIAL` whenever the shop is not open (Bays or Window not fully open), and back on
      once both are open.
    - The original material is saved in the `LitMaterial` attribute.
  - **Waiting customer:**
    - While a customer waits for Talk (`AwaitingInteraction`), `CustomerService` watches
      `ShopFrontService.OnChanged`.
    - On close, the Talk prompt goes away and the customer says a line from `CustomerConfig.SHUT_OUT_LINES`:
      Normal is angry, Anomalous is annoyed and eerie. They then leave through the normal decline path.
    - The shift report records it as `Declined`, so it is a right call for an anomaly and a wrong one for a real
      customer.
    - Training customers are skipped. The watch is stopped on Talk and in `Remove`.
  - `ShiftService.drive` takes a new `outside` flag. `departFrom(car, false)`, a declined car leaving from the
    forecourt, no longer waits for the shutters to open and does not set Passing.
  - The quarantine Lockdown is unchanged.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforeWheelSpinShutter`. It holds the 8 scripts and the old
  TowTruck.
- **Tested in Play**, real shift after a tutorial skip:
  - Shop closed at start: lamps off. Both shutters opened: lamps on.
  - Customer 1 waiting, Window closed:
    - The prompt went off at once and the state went `JobDeclined` > `CustomerDeparting`.
    - All 4 lamps went off and the Neon went dark.
    - `ShiftLog` has `Choice = Declined`. The car drove away with the window still shut.
  - Window reopened: lamps on.
  - A frozen `NegotiatorPhysics` car and a `TowTruck` were moved on the server. On the client, both `WheelMotor`
    Transforms changed every frame (Collider and Wheel_FR).
  - No errors from these scripts in the output.
- **Not tested:**
  - The anomalous line, by eye.
  - Hearing or seeing the customer's line on screen.
  - A real tow run, or a real physics car leaving.
  - Spin direction and steering, by eye.
  - Phone.

## 2026-12-09 (Aizu + Claude): block-built props replaced with reviewed Creator Store meshes (Gameplay saved v567, not published)

- **Shelf products** `ReplicatedStorage.Shop.RetailAssets.Products`:
  - The six products got new meshes:
    - EngineOil: a worn oil jug.
    - Coolant: a jug.
    - SparkPlugs: a cardboard box.
    - OilFilter: a pleated filter.
    - HeadlightBulb: a bulb.
    - WiperBlades: a wiper.
  - Each one keeps its invisible `Base` (PrimaryPart) and its bottom pivot. The mesh is in a child Model `Visual`,
    scaled to the old height. `Base` and the `Width` / `Height` / `Depth` attributes were resized to match.
  - The shelf render, the restock preview and the shopper carry code need no change.
- **Router** `Workspace.ShopSetup.Router`:
  - The router mesh `Body` sits on a new diamond-plate `Shelf` and `Bracket` under the wall plate.
  - `Box` is invisible and still holds `RouterPrompt`. `Led` (Ok/Hacked colours) moved onto the router's front.
    The old antennas were removed.
- **Radios**:
  - `WaitingProps.Radio`: a wooden radio mesh `Shell` was added. `Body` (sounds and prompt) and `Dial` (its light)
    are invisible. `Grille` and `Knob` were removed.
  - `DecorTemplates.OldRadio` got the same mesh.
- **Oil kit**:
  - `CleaningAssets.OilKit.Handle` and `CleaningRack.OilKitSlot1` are now a metal bucket (Part + SpecialMesh).
  - The slot sits on the floor where the old bag was. The `Spout` attachment was kept.
- **Security:** IDs, rejects and findings are in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md). One rejected
  radio (109800927572699) had the same backdoor shape as the car jack. 0 scripts are in any changed model.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-09_BeforePropSwap`.
- **Tested in Play (Studio, solo):**
  - The shelves stock all six new products.
  - The router has its prompt and LED.
  - The radio music plays, with its dial light on.
  - The oil-kit slot is visible.
  - No errors in the output.
- **Not tested:**
  - The router reset during a hack anomaly.
  - Holding the bucket as the oil kit: the hand position may need a `Grip` tweak.
  - Placing an Old Radio from the build menu.

## 2026-12-09 (Syu + Claude): sweeping, mopping and the oil spill are press E a few times (Gameplay, not saved, not published)

Asked for: the oil kit floated in the air while pouring and the pour did nothing; the oil prompt was not the custom
style; sweeping and wiping should just be pressing E a few times, no minigame.
- Cause of the float: the minigame pulled the camera out to a Scriptable shot while the first-person controller kept
  the body hidden, so only the held kit showed, hanging in the air. Hold-click / Space to pour often did not register.
- `MaintenanceConfig`: `Sweep.Presses 4`, `Drip.Presses 4`, `OilSpill.PourPresses 3` + `ScrubPresses 3` (were
  Strokes 9/7, PourTicks 8, Strokes 8). New `PRESS_GAP 0.2`, `COPY.PressProgress "%s  %d/%d"`. Removed the minigame
  keys (stroke/pour timings, camera, stance, exit/pour keys, titles, hints, key labels).
- `MaintenanceService`: new `press(player, job)`. Each prompt trigger on a Sweep/Mop/Pour/Scrub stage adds one step
  (same visuals as before: pieces pushed, puddle shrinks, absorbent shows, oil fades) and the prompt reads e.g.
  "Scrub  2/3". No claim for these steps, so two players can help each other. Dustpan, Bag it up and carrying are
  unchanged. Removed `begin`, `onStroke`, `onPour` and the remote's Stroke/Pour/Leave handler (the remote still
  sends Echo). New model attribute `PresserId`.
- `CleaningController`: minigame removed (camera shot, controls lock, panel, stroke input). Sounds, dust and the
  broom swing now play for everyone from `Progress`, using `PresserId`.
- Prompts switched to `Style = Custom`: CleaningAssets (Paper, OilCan, Debris, WorkshopOilSpill, WaterPuddle),
  `ServerStorage.TrashBag`, the cleaning rack (broom, oil kit), the trash bin. Task prompts (Debris, oil, puddle)
  have `HoldDuration 0`. `ShopSetup.Router.RouterPrompt` is still Default.
- `StarterGui.CleaningUI` is now unused (not deleted).
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeCleanPressE`. All three scripts compile.
- **Tested in Play (debug spawn + trigger):** oil 3x pour -> Scrub, 3x scrub -> Bag, bag carried; sweep 4x ->
  Dustpan -> collected; puddle 4x -> done and removed. **Not tested:** the custom prompt look on screen, a real E
  press, two players, phone.

## 2026-12-09 (Syu + Claude): lobby CAR panel goes two columns on phones (Lobby, not saved, not published)

After the compact pass the panel still shrank to 0.70 on an iPhone 17 Pro (buttons ~29 px). Now short screens get a
wide, two-column panel.
- **Studio (`StarterGui.LobbyHud.CarPanel.Body`):** two new columns, same vertical list (padding 7) as before:
  `Info` (LayoutOrder 1: Head, Status, RoleButton, SupplyButton, Host) and `Controls` (LayoutOrder 2: Actions,
  ModeActions, SizeActions). On desktop the Body list stacks them, so it looks as before.
- **Tunables as attributes on `CarPanel`:** `WideBelowHeight` 480 (HUD height that switches to two columns),
  `WideWidth` 700, `WideGap` 28 (gap between the columns), `WidePosition` {0,16},{0,64} (below the coins badge).
- **`LobbyClient`:** new `applyPanelMode()` runs first in `fit()`. When the HUD is shorter than `WideBelowHeight` it
  sets the Body list Horizontal with `WideGap`, each column to half width, the panel to `WideWidth` at
  `WidePosition`; otherwise it restores the Studio values read at start. While wide, `TopTimer` stays hidden (the
  Status line shows the countdown). References now go through `infoColumn` / `controlsColumn`.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeLobbyPhonePanel` (CarPanel, LobbyClient). Compiles.
- **Tested in Play with the device simulator (landscape):** iPhone 17 Pro: panel 717x232 below the coins, Fit 0.94
  with width 760, then 1.0 after `WideWidth` 700; buttons ~42 px. iPhone 7 (666x374): Fit 0.91, START / size
  buttons 38 px tall, all labels fit, panel ends at y 306 of 316. Desktop 1422x604: one column, scale 1, timer shown,
  same as before. Thumbstick is hidden while in a car (earlier change).
- **Not tested:** tapping on a real phone (simulator clicks don't land), tablets (taller than 480, so one column).

## 2026-12-09 (Syu + Claude): lobby room size is six buttons 1-6, sizes 5-6 open a VIP Car popup (Lobby, not saved, not published)

Asked for: the SIZE button that cycled 1-4 becomes six buttons 1-6; pressing 5 or 6 without the pass shows a popup
asking to buy first.
- **UI (`StarterGui.LobbyHud.CarPanel.Body`):** `RoomActions.SizeButton` removed (kept in the backup as
  `RemovedSizeButton`), `PrivacyButton` is now full width. New row `SizeActions` (LayoutOrder 10; `VipActions` moved to
  11) with `Caption` ("SIZE") and one hidden `OptionTemplate` (44x42 paint button, child `Lock` "VIP" tag). Picked
  style lives on the template as attributes `PickedBackground` / `PickedText` (copied from the REJOIN button).
- **Popup `StarterGui.LobbyHud.VipPrompt`:** cloned from `RejoinPanel` (Caption / Title / Body / `Actions.BuyButton` /
  `CancelButton`), ZIndex 5, in the `fitted` list so it scales on small screens.
- **`LobbyClient`:** clones `Option1..6` from the template (CAR_MIN_SEATS..CAR_MAX_SEATS). Render: the current
  capacity gets the picked style, sizes above `SizeLimit` show the VIP tag, buttons are inactive for guests. Host click
  fires `SetSize n`; above the limit it also opens the popup ("Room for n"). While `BIG_CAR_PASS_ID = 0` the BUY button
  is hidden and the body says the pass is not on sale yet. BUY prompts the pass, NOT NOW closes. The popup closes when
  leaving the car, when the player stops being host, when the van leaves, or once the limit reaches 6.
- **`CarService`:** `CycleSize` replaced by `SetSize(value)`: host only, Open/Countdown only, whole number in
  CAR_MIN_SEATS..CAR_MAX_SEATS. Over the host's limit it only remembers `wantedSize[player]`; below the crew count it
  notifies `SizeBelowCrew`. `onPassGranted` sets the size to the wanted size (or 6), never below the crew count.
  `wantedSize` is cleared on PlayerRemoving.
- **`LobbyCopy`:** `Hud.Size` = "SIZE", new `VipPrompt` table, new notice `SizeBelowCrew`.
- Backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeSizeButtons` (LobbyClient, CarService, LobbyCopy, CarPanel,
  RemovedSizeButton). All three scripts compile; no references to `CycleSize` or `SizeButton` left outside backups.
- **Tested in Lobby Play (solo, desktop 1422x604):** QUICK PLAY -> host of CAR 02, buttons `1 2 3 4* 5VIP 6VIP`.
  SetSize 2 -> capacity 2; SetSize 6 (no pass), 9 and 2.5 ignored; SetSize 3 -> 3. Real mouse click on 5 -> popup
  "Room for 5" with the not-on-sale text and no BUY; NOT NOW closes it; click on 1 -> capacity 1. Screenshot checked:
  row fits inside the 420 px panel (row 372 px).
- **Not tested:** a guest's view, `SizeBelowCrew` (needs a second player), the BUY path (no pass id yet), phones (the
  panel scales with `Fit`, not checked on a device).
- **Follow-up (same day):** the old `VipActions` row (GET VIP CAR button under the panel) is gone, since the popup
  replaces it. Row moved to `ServerStorage.ScriptBackups.2026-12-09_BeforeRemoveVipButton` with the old LobbyClient
  and LobbyCopy; its code and `Copy.Hud.VipButton` removed. `VipHint` stays. Tested in Play: panel builds, no
  VipActions, size row still works.
- **Layout pass (same day):** `Actions` and `SizeActions` layouts use `HorizontalFlex = Fill`, so START / GET OUT
  split the row evenly (both base 100 px) and the six size buttons stretch to the panel edge like the MODE and PUBLIC
  rows. `SizeActions.Caption` keeps 46 px through a `UIFlexItem` (FlexMode None), text 14. The `Lock` "VIP" tag moved
  inside each button's top-right corner instead of hanging under it. Backup `2026-12-09_BeforeSizeLayout` (CarPanel).
  Measured in Play: host START 173 / GET OUT 173 px; with START hidden (guest) GET OUT fills the row. Screenshot
  checked on desktop; phones not checked.
- **Compact pass for phones (same day):** on an iPhone 17 Pro (landscape, 749x381) the panel was 539 px tall, so `Fit`
  shrank it to 0.54 (size buttons 25x22 px) and the thumbstick covered the SIZE row. Changes:
  - `PrivacyButton` moved into `ModeActions` (flex Fill, both 100 px base) so MODE and PUBLIC share one row;
    `RoomActions` moved to the backup. Mode text is now just the mode (`Hud.ModeHost` / `ModeGuest` = "%s").
  - `VipHint` removed (popup and VIP tags explain it); `Copy.Hud.VipHint` removed.
  - `SizeActions` is now a vertical block: `Caption` "ROOM SIZE" on top (13 px), `Options` row below (flex Fill) holding
    `OptionTemplate` and the clones, so 1-6 use the full width.
  - `RoleButton` / `SupplyButton` 58 -> 48 px; Body list padding 10 -> 7; top/bottom padding 22 -> 18.
  - `LobbyClient` sets `GuiService.TouchControlsEnabled = false` while the player is in a car (seated, GET OUT leaves),
    back to true when the panel closes.
  - Backup `ServerStorage.ScriptBackups.2026-12-09_BeforeCompactCarPanel` (CarPanel, LobbyClient, LobbyCopy).
  - Measured: iPhone 17 Pro `Fit` 0.70, size buttons 38x29, START / MODE / PUBLIC 127x29, no thumbstick; VIP popup fits
    at full scale; GET OUT -> controls back. Desktop: panel 420x414 at scale 1. Simulator mouse clicks did not reach the
    buttons (tool limit), the click path was tested on desktop earlier. iPhone 7 size not checked.
- **Landscape only (Syu's call, same day):** the game has no portrait layout, so Lobby `StarterGui.ScreenOrientation`
  `Sensor` -> `LandscapeSensor`. No script sets orientation. Gameplay place not checked (it was in a Play session the
  MCP could not reach); set the same there if it is still `Sensor`.
- Place not saved.

## 2026-12-09 (Syu + Claude): tow truck stays on the road, drives smoothly, towed car on real physics (Gameplay, not saved, not published)

Owner report: after hitching, the recovery truck drove off the road onto the grass, and both the truck and the towed
car moved very stiffly.

**Causes**

- **Off the road:** `VehicleService.ExitRoute` always drove a fixed 42.5 studs straight before the turn.
  - That distance only suits a car starting in a bay.
  - The truck parks about 22 studs further out, so its turn ended at x about -26, on the grass. The lane is at x = -48.
- **Stiff:** the `TowTruck` template had no `DriveAlign` / `DriveTurn`.
  - So `DriveAlong` fell back to `PivotTo` on anchored parts every server Heartbeat, which looks steppy on clients.
  - The towed car was anchored and rigid.

**Changes** (backup: `ServerStorage.ScriptBackups.2026-12-09_BeforeTowExitSmooth`, holds the 3 modules and the old
template)

- **`VehicleService.ExitRoute`:**
  - The straight part is now computed: the distance along the heading to the last departure point, minus
    `BAY_EXIT_RADIUS`, so the turn ends on the lane from any start.
  - Customer cars from a bay shift by about 0.5 stud.
  - `VehicleConfig.BAY_EXIT_STRAIGHT` was removed. It had no other users.
- **`ServerStorage.VehicleTemplates.TowTruck`:**
  - `Root` got `DriveAttachment`, `DriveAlign` and `DriveTurn`, cloned from Kiri.
  - Every other part is welded to `Root` (`RootWeld`), unanchored and massless. The truck now drives on physics like
    the customer cars.
  - `Root` also got `TowHook` (an Attachment) and `TowJoint`.
    - `TowJoint` is a BallSocketConstraint, disabled at rest.
    - Its limits are UpperAngle 40 and twist ±6. Tune them in Studio.
- **`TowService`:**
  - For physics cars (`PhysicsCarService.CanDrive`):
    - Before the lift, the car is frozen with `PhysicsCarService.Freeze` instead of the anchor-everything `freeze`.
    - After the lift, `hitch()` places `TowHook` at the car's front, adds a matching attachment on the car's `Root`,
      enables `TowJoint` and calls `PhysicsCarService.Release`.
    - The car's rear wheels roll on the ground, and the car swings behind the truck on the turn.
    - The car stays in the `Vehicles` folder instead of being parented to the truck, so `beginDrive` doesn't move it
      into the `DrivingCar` group and drop it through the floor.
  - Non-physics cars (a flat-wheel spec) keep a rigid hitch: `attach()` welds the car to the truck `Root` and the car
    rides along.

**Tested** in Play with a `TowTestCar` (KiriPhysics, Training), a temporary test Script, Bay 1 and `TowService.Tow`:

- **Route:** the whole exit stays on asphalt or the shop floor and ends at -48, -62.
- **Towed car:**
  - Pitch is about 9.5°, ride height steady at about 3.0, and the hitch gap is 0.
  - On the turn it swings up to about 41° (the joint limit) and straightens out on the lane.
- **Server:**
  - The truck never fell behind its `DriveAlign` target (lag 0).
  - It moved at most 0.21 stud per frame, which matches 14 studs/s.
- **Client:**
  - Over 975 frames, 1 frame was still each for the truck and the towed car.
  - Even per-frame steps, at most 0.31 stud.

**Not tested:**

- A real shift tow with players around, and on a phone.
- Towing a flat-wheel (non-physics) car.
- Bays 2 and 3.

## 2026-12-08 (Syu + Claude): DoorPeek at four spots, the door creaks ajar, ghosts preloaded (Gameplay, not saved, not published)

Owner request: fix the two DoorPeek problems, and add more places where a ghost can peek.

**Fixes**

- **Closed door.** The office door closed itself whenever nobody stood next to it, so the peek happened behind a shut
  door.
  - New `DoorService.Hold(model, amount, toward)` creaks a door part-way open (`DoorConfig.HOLD_SECONDS = 1.2`). It
    swings away from the ghost and returns a release function.
  - While a door is held, anomaly entities near it no longer swing it wide; players, customers and staff still do.
  - A locked door can't be held, and locking a door clears any hold.
- **Invisible ghost.** `HorrorController.preloadFigures` now also preloads every MeshPart, SurfaceAppearance and Decal of
  the figures in `AnomalyCctv.Monsters`. This helps every scare that uses them. In this session's tests the ghosts were
  textured the first time they appeared.

**Spots** (`Workspace.ShopSetup.Markers.DoorPeek.<Spot>`, each with `Hide`, `Peek` and `Watch` parts)

| Spot | Where | Door |
|---|---|---|
| Office | the old one, at the laptop (`Laptop` renamed to `Watch`, Range 7) | OfficeDoor, ajar 0.35 |
| BackDoor | between the leaves of the back double door (Watch Range 22) | BackDoor, ajar 0.45 |
| Bay3Edge | outside, around the solid wall at the edge of bay 3's gate | none, `Peek.Glow.PeekLight` |
| Bay1Edge | outside, around the wall at the edge of bay 1's gate | none, `Peek.Glow.PeekLight` |

- Folder attributes: `Place` (used in the shift-report finding) and `Ajar`.
- An optional `Door` ObjectValue links a spot to its door.
- `Peek` holds `Lean`; negative values lean the other way.
- The bay spots have a preplaced dim PointLight (disabled) that switches on only while the figure is out. Without it
  the figure was a black shape at night.

**Logic** (`AnomalyCatalog`)

- `doorPeekSpots`, `doorPeekSeen` and `doorPeekTarget` pick a spot with a player in `Watch` range who has line of sight
  to the leaning head.
- The line-of-sight check sees through parts at 0.95 transparency or more, such as the zone boxes. A closed bay shutter
  blocks its spot.
- LaptopUse still prefers the player at the laptop. `context.Spot` can force a spot (used for testing).
- Finding text: "Something leaned out from <Place>, stared at whoever was watching, and slid back."
- Evidence records `{ Place = spot }`. Signal: "Something peeking around a doorway".

**Tested (Play, forced through `AnomalyDirector.Force` from a temp Script; bay shutters forced open)**

- All four spots ran, with screenshots from the player's eye:
  - Office: Pocong behind the door frame, with the door about 31 degrees open.
  - Back door: the leaves ajar, with a small figure between them.
  - Both bay edges: a lit figure at the gate rail.
- Afterwards the door went back to closed, the lights were off, and `AnomalyEntities` was empty. No console errors.
- Found and fixed during testing:
  - The ghost's own root swung the held door fully open.
  - The line-of-sight ray hit the invisible `Areas.Interior` box.
  - The bay gate's shutter rail at z 118.9 / 53.1 is the real edge of the opening.

**Not tested**

- A natural trigger (pressing E on the laptop, idle triggers).
- Multiplayer.
- How the figures look on a phone.

Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeDoorPeekSpots`.

## 2026-12-08 (Syu + Claude): quarantine lockdown and recovery truck (Gameplay, not saved, not published)

Owner request: when a customer is quarantined, the crew must get into the office, drop the window shutter and lock the
office door. The customer then rages outside. If it is an anomaly it also speaks gibberish, vanishes, teleports behind
someone, and gives a jumpscare to whoever opens up too early. At the end it is gone, and a tow truck takes the car away.
Owner decision: **every** quarantine starts the lockdown. A normal customer only yells, pounds and walks off.

**Flow**

1. `CustomerService.leave` with the Quarantine choice calls `hooks.Lockdown(customer, kit)`.
   - The kit exposes Model, Root, Humanoid, GoTo and Say.
   - ShiftService passes this hook only for non-training cars.
2. `LockdownService.Run` (State `Lockdown`):
   - Gather: everyone inside the `Markers.Areas.Office` box. Player attribute `LockdownInside`, State `LockdownOutside`.
   - Shutter: the Window group closed.
   - Door: the office door locked.
   - After 75 s it forces the window shut and the door locked (notice `LockdownForced`).
3. Hold:
   - Anomaly: about 32 s of acts. The first act is always gibberish speech; the rest are weighted Speak / Pound /
     Vanish (to a random `Apparition.Stand` marker) / Behind (teleports behind a player inside, at most twice).
   - Opening the window or unlocking the door during Hold fires `Horror` "Face" with a random ghost at that player, and
     the customer says "there you are", then fades.
   - Outsiders who were locked out get the scare at seal time.
   - Normal customer: three angry lines with pounding, then walks to the exit.
4. Fading footsteps, then the "quiet" notice, then 6 s of silence.
5. Tow phase:
   - `TowService.Tow(car)`: the recovery truck drives the arrival path, reverses in front of the car, and lifts the car's
     front onto the boom (7 degrees tilt).
   - The car is parented to the truck, the truck drives out, and both are removed.
6. `LockdownService.Finish()` unlocks the door, clears the attributes and shows notice `LockdownOver`. The bay is
   released and the shift continues. The window stays down; the existing "Open" objective guides reopening.

**Where**

- New: `ShopSystem.LockdownService`, `LockdownConfig`, `TowService`, `TowConfig`.
- Edited:
  - `ShiftShared.LOCKDOWN` (attributes, phases, `DOOR_PATH`, objective keys), plus `COPY.ObjectiveWords/ObjectiveHints`
    `Lock*` and `COPY.Notices` `Lockdown*`.
  - `ShopFrontService.OnToggled/IsOpenNow/Force`, `DoorService.SetLocked/OnToggled`.
  - `CustomerService.leave`, `ShiftService.serveCar`, client `ObjectiveState`. The lockdown branch is checked before the
    tutorial one.
- Assets:
  - `ServerStorage.VehicleTemplates.TowTruck`, mesh 108551614186741 (credits in CREDITS.md).
  - `ReplicatedStorage.Shop.LockdownSounds`.
- Backups: `ServerStorage.ScriptBackups.2026-12-08_BeforeQuarantineLockdown`.

**Tested (Play, temp server scripts, removed afterwards)**

- Tow on a Kiri parked in Bay 1: arrival, reverse-in, hitch, exit. Both removed, `Tow` returned true.
  - Fixed during testing: path parts vs CFrames, and the truck/car ride height.
  - Hitch pose checked visually.
- Anomalous lockdown:
  - Gather, then Door, then Hold.
  - The HUD showed "LOCKDOWN · STAY INSIDE".
  - Gibberish lines were spoken.
  - Behind-teleport and Vanish both moved the customer.
  - Tow, then Finish: door unlocked, attributes cleared.
  - No new console errors.
- Normal lockdown: three angry lines, pounding, walked off, door unlocked.
- The "Face" jumpscare displays on the client.

**Not tested**

- Early-open trigger from a real prompt press: synthetic E did not reach the door prompt.
- The full chain from a real shift's Quarantine decision (ShiftService is only started by the tutorial).
- Multiplayer gather with more than one player.
- Physics-template cars being towed.
- `ServerStorage.CarImport.TowTruckImport` is a staging import that can be deleted once the owner confirms.

## 2026-12-08 (Syu + Claude): orientation shows who the crew is waiting for, plus a vote to continue without them (Gameplay, not saved, not published)

Owner decision: keep the shared co-op orientation, but stop the blind waiting.

**What it does**

- While a group-gated step waits on someone, everyone else sees "Waiting for Budi (Check the tires)" under the objective, and a "CREW IS WAITING" tag over Budi's head.
- Budi sees "The crew is waiting for you: Check the tires".
- After 60 s on that step, a "CONTINUE WITHOUT BUDI  0/1" button appears (key V). Voters are the players who aren't blocking, and a majority passes it.
- Budi's part of that step is then counted as done, and everyone moves on.
- The Repair step only shows who has the tyre, with no vote, because the car still has to be fixed.

**Where**

- `TutorialService`: `blockers` / `publishWait` / `continueWithout`, action `Continue`, State `TutorialWait`.
- `TutorialConfig.WAIT` and `COPY.Wait`, plus notices `TrainingWaived` / `CrewContinued`.
- `ShopClientConfig.TUTORIAL.WAITING / WAIT_TAG / CONTINUE_KEY / CONTINUE_ACTION`.
- `TutorialGuide.renderWait`.
- Preplaced UI: `MainHUD.TopCenter.Waiting` (`Plate` + `Continue`) and `ReplicatedStorage.Shop.UIAssets.WaitTag`.
- Full detail: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md), "Waiting info + continue vote".

**Tested (Play, me plus a ghost trainee)**

- At ORDER the plate appeared once I had read the order.
- The vote opened at about 60 s.
- A real V keypress passed it: the ghost got Order and the step went to INSPECT. No errors.

**Not tested**

- The blocker's own view, the head tag, majority with more than one voter, and the vote at Observe ending the tutorial. These need 2+ real clients.
- Phone layout, checked afterwards on Galaxy A06 landscape with a forced worst case (two blockers, one with a 20-char name, vote open):
  - At first the plate was one 450 px line, its text didn't fit and its left edge touched the checklist.
  - Fix: `Waiting.Plate.Label` now has TextWrapped plus a UISizeConstraint (max width 500 design px).
  - It now wraps to two lines at x 212–489, y 116–150, with the button at y 154–176. Text fits and nothing overlaps the checklist or the joystick. Screenshot checked.

Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeTutorialWait`.

## 2026-12-08 (Syu + Claude): in-world clocks start at 23:40 during orientation (Gameplay, not saved, not published)

Feedback: "Jam nya belum diubah". I read this as the clocks not matching the HUD.

**The problem**

Before a shift exists, which is the whole First Night Orientation, the HUD shows 23:40 (`WorkOrderConfig.SHIFT_START_MINUTES`). Three other clocks fell back to midnight:

- the waiting-room wall clock showed 12:00 and ticked from there;
- the laptop taskbar showed 12:00 AM;
- the CCTV stamp showed 00:00.

**The fix**

All three now use `SHIFT_START_MINUTES`:

- `ServerScriptService.ShopSystem.WaitingRoomService.Start` anchors the clock at `SHIFT_START_MINUTES * 60` (was 0) and requires WorkOrderConfig.
- `ShopClient.LaptopController.clockText` falls back to `SHIFT_START_MINUTES` when there is no shift (was 0).
- `ShopClient.CCTVController.clockParts` does the same (was 0).
- Once a shift starts, `ShiftService` re-anchors with `SyncMinutes(…, true)` exactly as before.

**Tested in Play**

- During orientation `ClockAnchorSeconds` = 85200.
- Wall clock hands read hour 350°, minute 240°, which is 11:40.
- No errors in output.

**Not tested**

- The laptop and CCTV text on screen: it needs the laptop or cameras opened. Each is a one-line fallback change, and both compile.

**Other notes**

- Deleted at the owner's request: `Workspace.WallClock`, a second WallClock model (Rim + Face only, no dial) at the root of Workspace, about 10 studs above the real one. Nothing referenced it. A copy is in the backup folder below as `Workspace_WallClock_Stray`.
- The `ClockController` infinite yield on `WallClock.Face` from the last entry did not appear this run.
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeClockStart`.

## 2026-12-08 (Syu + Claude): Skip Tutorial and first-night checklist clear of the phone joystick (Gameplay, not saved, not published)

Feedback: on phones the Skip Tutorial button and the bottom of the checklist sat on the touch thumbstick ring.

**`StarterGui.MainHUD.TopLeft`**

- New preplaced `Head` frame (LayoutOrder 1): transparent, AutomaticSize XY, horizontal UIListLayout with padding 8, centred vertically.
- `ShiftBox` (LayoutOrder 1) and `SkipVote` (LayoutOrder 2) moved into `Head`, so Skip now sits next to the clock. `Steps` is LayoutOrder 2.

**Scripts**

- `ShopClient.ShiftController.render`: path changed to `topLeft.Head.ShiftBox` (4 lines).
- `ShopClient.TutorialGuide`:
  - `skipButton` now comes from `TopLeft.Head`.
  - When `UserInputService.PreferredInput` is Touch, `renderSteps` shows only `TUTORIAL.TOUCH_STEP_ROWS = 6` rows: the one before the current step, then the next ones, clamped to the end of the list.
  - Re-renders when PreferredInput changes. Keyboard/mouse still shows all 10 rows.

**Tested in Play**

- Galaxy A06 landscape: the thumbstick ring is at y 245–319. Skip is at y 85–107 and the checklist ends at y 222, showing rows 1–6. Screenshot checked.
- PC: Skip next to the clock, all 10 rows. Shift label reads ORIENTATION / 23:40, and there are no errors.
- The sliding row window was not tested past step 1, since that needs tutorial progress.
- Tapping Skip was not tested: synthetic touch in the MCP doesn't drive buttons. The button and its handler are unchanged.

**Other notes**

- `multi_edit` with `replace_all` reported success but changed nothing in ShiftController. The first Play run caught it (`ShiftBox is not a valid member`). Lines are now edited one by one and verified by reading the source back.
- Seen in output, not mine: `ClockController` line 25 infinite-yields on `WaitingProps.WallClock:WaitForChild("Face")`.
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeSkipVoteMove` (ShiftController, TutorialGuide, the old TopLeft).

## 2026-12-08 (Syu + Claude): customer dialogue no longer cut off; phone HUD scales down (Gameplay, not saved, not published)

Feedback "Dialog masih kepotong", and "scalingnya di ui hp adjust juga".

**Dialogue (`StarterGui.DialogueGui`)**

- New `Stack` frame (bottom centre, AutomaticSize Y, vertical UIListLayout, padding 18, UIScale `Fit`). `Choices` (LayoutOrder 1) and `Box` (LayoutOrder 2) now live inside it, so the choices always sit above the line and can never overlap it.
- `Choices.OptionTemplate`: AutomaticSize Y; `Label` wraps (TextWrapped, no TextTruncate), `Key` fixed 40x44. Long options now take two lines instead of "How long has this…".
- `DisplayOrder` 10 → 27, so the choices draw above MainHUD (25) and WorkOrderUI (26). Before, the tutorial checklist covered them.
- `ShopClient.DialogueController.Start` reads `Stack.Box` / `Stack.Choices`. `refit()` sets `Stack.Fit.Scale` from screen height (HUD_REFERENCE_HEIGHT), then shrinks further if the stack is taller than the room above it (top margin `DIALOGUE_TOP_MARGIN = 8`). Runs on gui and stack AbsoluteSize changes.

**Phone HUD (`ShopClient.ShiftController.fitScale`, `ShopClientConfig`)**

- `HUD_MIN_SCALE` 0.75 → 0.55, new `HUD_REFERENCE_WIDTH = 1200`. MainHUD corners scale by min(height/640, width/1200), clamped 0.55–1.
- PC is unchanged (1526x546 → 0.85 as before). ScannerController's gauge also uses HUD_MIN_SCALE, so it gets the lower floor on phones too.
- Why: on Galaxy A06 in Play the HUD area is 705x280. At 0.75 the TopLeft step list ran to y 287 and Skip Tutorial sat at y 293–323, off screen, and the list covered BottomLeft. At 0.55 the Skip button ends at y 241.

**Tested (Play, worst case: 88-char line + 4 options)**

- Galaxy A06 landscape: fit 0.63, all 4 options fit (`TextFits` true), nothing off screen.
- Galaxy A06 portrait: fit 1, all fit.
- PC 1526x546: fit 0.85, single-line options.
- MainHUD on A06 after the change: measured and screenshotted.

**Not tested**

- A real customer conversation. Tested with the real remotes fired from a temp server call.
- iPhone after the final change.
- Portrait no longer applies: the owner chose landscape only, so `StarterGui.ScreenOrientation` is now `LandscapeSensor` (was `Sensor`). No script overrides it.

**Other notes**

- On A06 the Skip Tutorial plate sits over the touch thumbstick ring.
- Backups: `ServerStorage.ScriptBackups.2026-12-08_BeforeDialogueFit` (gui + controller), `2026-12-08_BeforeHudPhoneFit` (ShiftController, ShopClientConfig, DialogueController).

## 2026-12-08 (Syu + Claude): wheel minigame tested end to end; coach plate and nut driver fixed (Gameplay, not saved, not published)

- **Full run in Play.** A Sedan was spawned at Bay1 with a flat FL tyre and `RepairService.PlayWheel` was started. The
  stages were driven through `RepairAction`: Jack, then Align, then Nuts, then Lower. The session ended with `won=true`
  (first run).
  - For Align and Turn, the test sends `at` slightly ahead of the server clock, so the server rejects the real
    controller's own sends while the real controller still draws everything.
- **Bug: coach plate (and the Lower plate) blown off screen.** `RepairUI.Coach` and `RepairUI.FinishButton` had their
  background images (`Grain` and `Frame`, scale size 1×1) inside the horizontal `UIListLayout`.
  - With `AutomaticSize X` the coach grew to 4549 px, and "PRESS SPACE IN RHYT…" was cut off at the right edge.
  - FinishButton's "PRESS SPACE TO LOWER THE CAR" sat to the right of an empty box.
  - Fix: the three labels and the layout now live in a child `Row` (a transparent Frame with `AutomaticSize X` and 18 px
    side padding). Both plates have `AutomaticSize X`.
  - `RepairWheelController` reads `Coach.Row.*` and `FinishButton.Row.*`.
  - Checked: the coach is 519–631 px and centred in Play on Jack and Nuts; FinishButton is 389 px in Edit.
  - A sweep of StarterGui found no other horizontal list with a full-size child.
- **Nut driver tilt.** A driver pointing straight at the head-on wheel camera showed up as a black disc (the handle end)
  over the nut.
  - It now leans `ShopClientConfig.NUT_DRIVER_TILT = 35`° toward the bottom-right of the screen: the axis is the hub's
    `LookVector` blended with the camera's right-minus-up direction, projected onto the wheel plane.
  - It still spins with the turn direction.
  - Play screenshot: the socket is on the marked nut, the shaft and red handle run to the bottom right, and the other
    nuts stay visible.
- Backups: `ScriptBackups.2026-12-08_BeforeNutDriverPose` (RepairWheelController, `RepairUI_Coach`,
  `RepairUI_FinishButton`).
- Not tested: phone and gamepad layouts, the helper (second player) view, and FinishButton in Play after the Row
  change (checked in Edit only).

## 2026-12-08 (Syu + Claude): nut driver points out of the nut (Gameplay, not saved, not published)

- Discord feedback: the screwdriver looked backwards ("Screwdriver kebalik").
- Cause: `RepairAssets.Wrench` is now a nut driver built along its X axis (socket at 0, handle at about 1.5 studs).
  `RepairWheelController.stepNuts` still posed it like the old lever wrench: X ran along the handle direction across
  the wheel face, so the driver lay flat on the rim.
- Fix: the X axis is now the hub's `LookVector`, which points out of the car.
  - Seated: `CFrame.fromMatrix(socketAt, outward, right)`, so the driver turns around the axle as you turn it.
  - Floating: `fromMatrix(float, outward, sideways)`; the old 25° tilt is removed.
- Backup: `ScriptBackups.2026-12-08_BeforeNutDriverPose`.
- Checked:
  - Compiles.
  - An Edit preview on the Sedan's front-left wheel shows the socket on the nut and the handle pointing at the player.
  - On all 84 `Hub_*` attachments in `VehicleTemplates`, `LookVector` points out of the car.
- Not tested: the full wheel minigame in Play, which is also the first real look at the wheel coach.

## 2026-12-08 (Syu + Claude): customers wait until the shop is clean (Gameplay, not saved, not published)

- Discord feedback: customers kept arriving in the middle of a cleaning job. The next car customer now waits until
  every cleaning task is done.
- `ShiftService.run` (normal and endless) calls `waitForCleanShop()` after the arrival gap. If
  `MaintenanceService.Pending()` is true, it sends the notice `CleanBeforeCustomer` ("Clean up the shop. The next
  customer comes in once it's clean.") and waits on `MaintenanceService.WaitUntilClear(ShiftConfig.CLEAN_HOLD_MAX)`.
  - This waits on an event, not a poll: `remove()` wakes the waiting threads when the last task is gone.
  - `CLEAN_HOLD_MAX = 180` s is a safety cap, so an ignored mess can't stall the shift (tasks expire after 900 s).
  - A customer already in the shop is not affected, and neither are retail shoppers or the tutorial car.
- Backup: `ScriptBackups.2026-12-08_BeforeCleanHold` (ShiftService, MaintenanceService, ShiftConfig, ShiftShared).
- Tested in Play:
  - With one sweep mess and the shop open, no car came in for 12 s and the notice showed 4 s after opening.
  - After sweeping and collecting the mess, the first car spawned 0.0 s after the last task cleared.
  - In an earlier run the mess spawner put out 3 tasks while customers were held.
- Not tested: the 180 s cap running out; endless mode.
- Watch in playtests: messes spawn every 55–95 s (max 3), so players may spend a lot of time cleaning between cars.
  If that drags, raise `SPAWN_GAP_*` or only count messes older than a few seconds.

## 2026-12-08 (Syu + Claude): shift report shows the truth and the verdict; anomalous customers you let in escalate (Gameplay, not saved, not published)

Asked for: the report never said which customer was the anomaly (row 01's CONDITION was nearly invisible, rows 02-03 said
"Normal" but had anomaly notes), and letting an anomalous customer in should make strange things pile up around their car
and them.

- **Why the report was confusing:**
  - `UITheme.Colors.Red` is `b8b7b2` (light grey, from the monochrome pass), so "red" text on the paper disappeared. That
    hid row 01's condition and the reputation value.
  - `Kit.Finding` wrote every event's finding into the current customer's spec. Ambient events (Apparition, BehindYou,
    CameraFace, DoorPeek...) fired while a normal customer was in the shop got printed as that customer's notes.
- **Report (`ShiftReportUI` + `ShiftController.renderReport`):**
  - Columns: TRUTH (`ANOMALOUS` / `NORMAL`), YOUR CALL (`Held` / `Released` / `Refused`), new VERDICT (`RIGHT` / `WRONG`).
    Template: `Paper.Header.Verdict` and `Paper.RowTemplate.Verdict` (cloned from Disposition), columns re-spaced inside
    the same 712 px.
  - Emphasis is now a style on the template, not a colour in code: `Paper.Styles.Alert` (inverted ink chip),
    `Styles.Plain`, `Styles.AlertStat` (bold ink), `Styles.PlainStat`. `applyStyle` copies TextColor3, BackgroundColor3,
    BackgroundTransparency and FontFace. ANOMALOUS and WRONG get the chip; reputation/unresolved get AlertStat.
    `INK` / `RED` are gone from the controller.
  - Notes: one line per anomalous customer ("Order 0001, Name (anomalous): ...", or "...: nobody noticed anything."), none
    for normal customers. Ambient sightings go in one separate line: "Also tonight, not tied to any customer: ...".
  - Copy in `ShiftShared.COPY.Report` (`Columns.Verdict`, `Verdicts`, `Notes.Unseen`, `Notes.Sightings`, new `Truths` and
    `Choices` wording, `Choices.Declined`). The case file reads the same `Truths` / `Choices`.
- **Server truth:** new `ShiftShared.RightCall(anomalous, choice)` (anomalous: anything but Release is right; normal:
  only Release is right, so refusing a normal customer is wrong). `ShiftService` stores `Correct` on every log entry
  (release/quarantine and refused at the counter); `publicLog` strips it until the shift ends, like `Truth`.
- **`AnomalyDirector`:** a finding goes into the customer's report only when the event is customer-bound
  (`Requires.Anomalous`, or fired by escalation) and the spec is anomalous. Everything else goes into `sightings`
  (per shift, de-duplicated), read through `AnomalyDirector.Sightings()` into `shift.Sightings` at the end of the shift.
- **Escalation (agreed with Syu):** `ShiftService`'s `Accepted` hook calls `AnomalyDirector.Escalate(context, customer)`
  for an anomalous spec. Owned by the Director (`escalations[customer]`, a token per run). First step after 40 s, then
  every interval x0.75, never under 12 s (`AnomalyConfig.DIRECTOR.ESCALATION`). Each step forces the events of its level
  through the normal `run()` (same history, cleanup, OnEvent listeners, findings):
  - L1 `UnrestCar` Lights: lights flash, 3 knocks from inside.
  - L2 `UnrestCar` Handprints (`BodyMarks.Handprints` on a random corner) + `GlitchCustomer`.
  - L3 `PassengerShadow` GhostPassenger + `UnrestCar` Circling (footsteps walk a circle around the car).
  - L4+ `Lurker`. If a level's events are already active, it falls back to a random lower one.
  - Stops on `ResolveCustomer` (release or quarantine), when the car is gone, and on `EndShift` / `BeginShift`.
  - New catalog entry `UnrestCar` (last in `AnomalyCatalog`, `Triggers = { "Escalation" }` only, so it never fires on its
    own). Tuning in `ESCALATION.UNREST`.
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeReportTruthEscalation` (ShiftService, AnomalyDirector,
  AnomalyConfig, AnomalyCatalog, ShiftShared, ShiftController, ShiftReportUI). All six scripts compile.
- **Tested in Play (solo):**
  - Escalation, using a temp Script with a Sedan clone in bay 1 and the player as a stand-in customer: L1 Lights at 41 s,
    L2 Handprints + GlitchCustomer at 71 s (handprints seen on the door), L3 GhostPassenger + Circling at 94 s, L4 Lurker
    at 115 s (it grabbed the player). Findings for all of them landed in the spec. After `ResolveCustomer`, no step fired
    for 25 s.
  - Report rendered from a fake ended shift (4 rows): ANOMALOUS and WRONG show as ink chips, notes only for the two
    anomalous customers, the sightings line separate.
- **Not tested:** a real natural shift (Accept at the counter -> escalation -> decide -> report), 2+ players, escalation
  in endless mode (same code path).
- **Seen, not fixed:**
  - At the small Studio viewport (UIFit 0.72) a long Notes block loses its last lines: `TextFits` is false while
    AutomaticSize stops short on long wrapped paragraphs. Short notes are fine. The "wrong calls" line was dropped
    because the VERDICT column already says it.
  - GhostPassenger under the test car spawned WhiteLady at Y -42 with a 73x116x27 bounding box (sent to the session
    that owns PassengerShadow).

## 2026-12-08 (Syu + Claude): sideways wheels, floating NPCs, laptop lock, cleaning tools in the Q wheel, wheel coach, nut driver, handprints, ghost passenger, shopping basket (Gameplay, not saved, not published)

- **Sideways wheels (fixed, tested).** On 16 of 21 car templates (all 7 Sketchfab cars, their Physics copies, and
  SaloonPhysics), each wheel model's `WorldPivot` sat 90° off its `Hub_<key>` attachment. The 5 older cars were at 0°.
  `VehicleService.mount` does `wheel:PivotTo(hub)`, so a wheel turned 90° sideways whenever it was mounted: at spawn
  (non-physics), on a flat, and on refit.
  - Fix is data only: wheel `WorldPivot` = its hub (templates) and the matching pivot on the 7 spare sets in
    `RepairAssets.Wheels`.
  - Old pivots: `ScriptBackups.2026-12-08_BeforeWheelPivots` (CFrameValues).
  - Tested in Play from a temp Script on Kiri, Riverside, Murphy, Sedan and Urban: every tire's axle sits 0° from
    `Root.RightVector` after Spawn, SetFlat and Remove + FitWheel (before the fix: 90°). Screenshot of a mounted Kiri
    shows the rims facing out.
- **Floating "sitting" NPCs (fixed, measured).** The NPC rigs ignore the Hips translation in the Mixamo clips: the
  hips stay at standing height, so any clip that lowers the hips lifts the feet instead.
  - Measured with the root anchored over a test floor:
    - `Crouch` holds the feet 2.1–2.3 studs up for the whole clip.
    - `Terrified` reaches about 1.3 studs; `Scared` reaches 1.5 studs in its first 2 s.
    - `Reach`, `Idle`, `SitScared` and the other watch acts stay on the floor (0.01 studs).
  - `CustomerWaitConfig`: `Crouch` is removed from `WATCH_ACTS`, and standing fear reactions play `SitScared`
    (upper body only).
  - `StaffActConfig`: the mechanic's flat-tyre work is `Reach` instead of `Crouch`, and the mechanic's fear clips are
    `SitScared`.
  - Backup: `2026-12-08_BeforeFloatFix`.
  - Not tested: a customer or mechanic doing these acts in a real shift.
  - Real fix for later: re-export `Crouch`, `Scared` and `Terrified` so the clips work with locked hips.
- **Laptop lock + lit screen (tested in Play, 1 player).**
  - New `ShopSystem.LaptopService` (started from ShopServer) owns the `LaptopUser` attribute on the laptop's
    `ScreenAnchor`. The prompt is off and the `ScreenGlow` SurfaceGui is on while someone uses the laptop.
  - `LaptopController` asks through the prompt and gives the laptop back through the `LaptopRelease` remote.
  - `ShiftShared.LAPTOP` holds the names.
  - Tested: triggering sets the user, turns the prompt off and the glow on. SHUT DOWN releases it. `LoadCharacter`
    while using it releases it too.
  - Not tested: a second player seeing the lit screen and the hidden prompt.
- **Cleaning tools in the Q wheel (tested in Play).**
  - Slot 5 `Carried` shows the broom or oil kit you picked up (icons in `ReplicatedStorage.Shop.CleaningIcons`), under
    the category CLEANING.
  - The `HandsOnly` player attribute (`ToolShared.HANDS_ATTRIBUTE`) stows the cleaning tool; `ToolService` and
    `MaintenanceService` keep the attributes in step.
  - Tested: with the broom picked up, the wheel shows BROOM / CLEANING. The SelectRemote sequence Hands → Carried →
    Wrench → Carried equips and stows correctly.
  - Picking with the mouse inside the wheel worked but registered late under MCP.
- **Wheel minigame coach + nut driver (not tested in Play).**
  - `RepairUI.Coach` (a FinishButton-style plate) shows a "PRESS [KEY] ACTION" line per stage. The copy lives in
    `RepairShared.COPY.Wheel.Stages.*.Coach/CoachTouch/CoachGamepad`.
  - `RepairAssets.Wrench` is now a red-handled nut driver, which also replaces the "wrench" wording in the hints.
  - Backup: `2026-12-08_BeforeWheelCoach`.
- **Wounds anomaly is easier to spot (not tested in Play).**
  - The car also gets dark handprints around the dent: template `ServerStorage.AnomalyTemplates.CarHandprints`,
    `BodyMarks.Handprints`, `NightShared.WOUNDS.HANDPRINTS`.
  - Decals: Handprint Left/Right by Colbie988 (Creator Store, free), tinted near black. The source is on the template.
  - A scratch alone is still NOT an anomaly: NightSignService puts the same scratch on normal cars as a decoy (35 %).
- **Ghost passenger (placement tested).** `PassengerShadow` has a new variant `GhostPassenger` (weight 3), alongside
  RearSeat 1 and OnlyOnCamera 2.
  - A humanoid or pocong ghost sits scaled into the back seat and follows the car.
  - It fades out when someone walks up.
  - Fixed a giant ghost under the map. The ghost templates sit at Model scale 0.0375 and `ScaleTo` is absolute, so
    `ScaleTo(factor)` blew them up about 21x, and the figure was not anchored, so it fell.
  - The ghost is now anchored first, then scaled with `ScaleTo(GetScale() * fit)`, then lifted until its top is under
    the roof. Backup: `2026-12-08_BeforeGhostScale`.
  - Tested in Play with the same math on Sedan, Kiri and Estate, using WhiteLady, Genderuwo and Pocong. The ghosts came
    out 4.3 to 6.1 studs tall, stayed inside the car and held still. Not tested: a spawn rolled by the director.
  - Backup: `2026-12-08_BeforeHandprints`.
- **Trash bins** moved 1 stud off the wall, and their prompt needs line of sight (it showed through the wall).
- **Retail shopping basket.** `ReplicatedStorage.Shop.RetailAssets.Basket` was six red boxes. It is now the shopping-basket
  mesh 16827312584 by whatsupumana (Creator Store, free; no scripts), rescaled to 1 stud tall and recoloured dark red
  with a metal handle.
  - The invisible `Base` (PrimaryPart, `Grip`) is unchanged, so `RetailCustomerService` places it and fills it exactly
    as before.
  - Old basket: `2026-12-08_BeforeBasket`.
  - Checked in Edit with a screenshot; not seen on a shopper in Play.
- **Shared Studio:** four sessions use the same Gameplay Studio. Check `get_studio_state` before `start_stop_play`,
  and never stop a Play you did not start.

## 2026-12-08 (Syu + Claude): ceiling jumpscare is now a water puddle you clean, then a look-up cutscene (Gameplay, not saved, not published)

Asked for: the CeilingDrip monster hung upside down in plain view in the middle of the workshop. Now only water drips
and a growing puddle show; cleaning the puddle plays a short look-up cutscene with the monster, then the jumpscare.
- **`AnomalyCatalog` CeilingDrip (Overhead):** same spot search (`NightShared.DRIP.SPOTS`, headroom and empty hang box),
  plus a down ray from the hang point that must land on the floor (not on a car, within `FLOOR_BELOW` of the player's
  floor). It spawns a maintenance task `Drip` on that floor point and parents a clone of `ReplicatedStorage.Shop.CeilingDrip`
  (drops now grey, `Drip` loop, `Moan` every 20-40 s) into the task model at the ceiling. No monster is created and
  nothing is sent to clients at this point. `job.OnDone` calls `HorrorService.Drip(player, hang)`.
- **`MaintenanceService`:** new kind `Drip` (`MaintenanceConfig.TYPES.Drip`: broom, $6, 7 strokes, `Anomaly = true` so
  the random spawner skips it). `Spawn(kind, spot, at)` takes an optional floor point. New stage `Mop`: broom strokes
  shrink the puddle (`MopShrink`); the puddle grows from `GrowFrom` to full over `GrowSeconds` until the first stroke.
  At 100% it sets stage `Mopped` (the cleaning view closes), pays, and runs `job.OnDone(player)`. `MaintenanceDebug`
  (ServerStorage, server only) gained `Rack` and `Trigger` actions because MCP cannot press ProximityPrompts.
- **`HorrorService.Drip(player, position)`:** fires only to the player who cleaned it (was every client, on spawn).
- **`HorrorController.ceilingDrip(position, monster)`:** locks movement, places the picked monster upside down at the
  hang point facing the player (out of view while looking at the floor), tilts the camera up from the head
  (`DRIP.LOOK_SECONDS`), holds `STARE_SECONDS`, removes it and plays the existing `Ceiling` jumpscare, then gives the
  camera and walk speed back. The old "look up within 12 studs" check is gone.
- **Cleaning UI / objective:** `CleaningController` accepts mode `Mop` (scrub sound + broom swing); copy `TitleMop`,
  `HintMop(Pad)`, `MopAction`, `PuddleObject` in `MaintenanceConfig.COPY`; objective key `Puddle` ("MOP UP THE WATER")
  in `ShiftShared` and `ObjectiveState.CLEAN_KEYS`.
- **New template `ServerStorage.CleaningAssets.WaterPuddle`:** `Water` part (Glass, grey, sphere SpecialMesh so it is an
  oval), `CleanPrompt`, `DropPoint.Splash` emitter. Water only, no red anywhere.
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeCeilingPuddle` (all 9 scripts + the CeilingDrip part). All edited
  scripts compile.
- **Tested in Play (forced via `AnomalyDebug`, broom via `MaintenanceDebug`):** puddle appears under the drip, grows,
  ceiling is empty (no camera models); Trigger opens the MOP UP panel; 7 strokes shrink it, "Cleaned up. +$6.00";
  camera tilts up (LookVector.Y -0.31 -> 0.80), monster visible upside down, then the Ceiling jumpscare; camera back to
  Custom, WalkSpeed 16, task removed, no errors. Run 3 times.
- **Not tested:** pressing the real prompts (rack and puddle) by hand, a natural roll of the anomaly, a second player
  (others should see the puddle and drips but not the cutscene), the 900 s expiry of an uncleaned puddle.

## 2026-12-08 (Syu + Claude): DoorPeek anomaly, a ghost leans out of the office doorway next to the laptop (Gameplay, not saved, not published)

Asked for: while someone is at the office laptop, a ghost peeks out from the door frame edge beside the laptop
cabinet, holds, and slips back.
- **New event `DoorPeek`** in `ShopSystem.AnomalyCatalog` (Environmental, Uncommon, weight 3, cooldown 240 s, duration
  15 s, MinCustomer 2). Triggers: new `LaptopUse`, plus `IdleWorkshop`, `EnvironmentalTrigger`, `RandomOpportunity`.
  `Requires.Check` only passes when a player stands within `Range` (7) of the laptop marker and nobody is on the
  hidden side of the wall (within 30 studs, behind the wall plane 2 studs in front of `Hide`).
- **Figure:** `HorrorShared.PickFigure` (ghosts and monsters), re-rolled up to 8 times to skip Krasue/Manananggal and
  anything wider than 5 studs. Put on the floor from its bounding box (same idea as `ground` in
  `CctvAnomalyController`), root anchored, Idle plays through `Kit.SpawnFrom`.
- **Motion:** spawns upright behind the wall at `Hide`, slides 0.8 s to `Peek` while leaning 22° sideways
  (`Peek.Lean` attribute, tilt about the feet toward `Peek`'s RightVector) and turning to face the player at the
  laptop; holds 1.4-2.2 s; slides back in 0.25 s and is destroyed. If someone walks within 4 studs of its head or
  steps onto the hidden side, it ducks back early (`Interaction` = "Ducked away when approached").
- **Preplaced markers** `Workspace.ShopSetup.Markers.DoorPeek` (invisible, no collide/query/touch, copied from the
  Apparition stand style): `Hide` (-106.6, 0.05, 38.6), `Peek` (-106.6, 0.05, 40.3) with `Lean = 22`, `Laptop`
  (-101, 0.05, 39.8) with `Range = 7`. All face +X (into the office). Move them in Studio to retune.
- **`LaptopUse` trigger:** `AnomalyDirector.Start` now listens to `ProximityPromptService.PromptTriggered`; a prompt
  whose ancestor has an `AnomalyTrigger` string attribute fires `Trigger(<that>, context with Player)`. The laptop
  model `Workspace.ShopSetup.Office.OrderDesk.Laptop` has `AnomalyTrigger = "LaptopUse"`. `AnomalyConfig.DIRECTOR.
  TRIGGER_CHANCE.LaptopUse = 0.5`. Tutorial still blocks it (`Trigger` checks `TutorialHooks`).
- New local helpers in AnomalyCatalog: `doorPeekMarkers`, `doorPeekBlocked`, `doorPeekTarget`, `doorPeekTemplate`,
  `slideModel` (NumberValue proxy tween, destroyed after).
- **Tested in Play** (forced from a temp Script, door leaf hidden on the client only for the photo): Jiangshi leaned
  out past the frame edge, head, shoulder and one arm visible, talisman facing the laptop spot (screenshot).
  Full run: out, hold, back, destroyed after 2.5 s, Interaction "Slipped back behind the doorway". With the player
  on the hidden side it ducked back early. No console errors. All three scripts compile.
- **Not tested:** the real `LaptopUse` path from pressing E on the laptop (MCP cannot fire prompts), multiplayer, the
  door being open during a natural run (the office door is an auto `SwingDoor`; with nobody near it, it is closed
  and the peek is behind a closed door). The other session reworking the laptop (LaptopService / SurfaceGui) must keep
  the laptop's prompt under the `Laptop` model, or move the `AnomalyTrigger` attribute, or `LaptopUse` stops firing
  (the idle triggers still work).
- **Found on the way:** a ghost cloned for the first time is invisible until its texture has streamed (the mesh
  draws only its shadow for several seconds in Edit and Play; HTTP 502 on some ghost textures in the log). A short
  scare like this one can play while still invisible. Fix idea: preload the figures' `Body` MeshParts in
  `HorrorController` next to `PRELOAD_CLIPS`.
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeDoorPeek` (AnomalyCatalog, AnomalyDirector, AnomalyConfig).

## 2026-12-08 (Aizu + Claude): Envy showcase animation live, all seven Sins animate (Lobby saved v287, not published)

- Envy 134485816146010: 18 keyframes, 7 s, first torso pose matches the foot-fixed `ShowcasePose`. Set on
  `Workspace.RoleBoard.Showcase.Envy.ShowcaseAnimation`.
- Play test: all seven tracks load and play looped (Pride 8 s, Greed 6, Wrath 6, Gluttony 7, Lust 8, Sloth 10,
  Envy 7).
- The ID table in [CLASS_PREVIEW_MODELS_HANDOFF.md](CLASS_PREVIEW_MODELS_HANDOFF.md) now lists the new IDs.

## 2026-12-08 (Aizu + Claude): Greed, Lust, Sloth showcase animations live (Lobby saved v286, not published)

- Checked each upload with `GetKeyframeSequenceAsync`; keyframe count, length and first pose match the fixed
  `ShowcasePose`:
  - Greed (`Regular`) 72895171736917: 17 keyframes, 6 s.
  - Lust (`Medium`) 121342102330127: 11 keyframes, 8 s.
  - Sloth (`NightOwl`) 71737315792386: 12 keyframes, 10 s, legs at 112° (the foot-fixed version).
- Play test: six Sins play their tracks. Screenshot check: Sloth's legs rest on top of the floor.
- Only Envy is left: it still needs a fresh upload and holds its pose until then.

## 2026-12-08 (Aizu + Claude): Wrath, Pride, Gluttony showcase animations live (Lobby saved v284, not published)

- Checked each upload with `GetKeyframeSequenceAsync` and set `ShowcaseAnimation.AnimationId`:
  - Wrath 77183846910039: 39 keyframes.
  - Pride (`Inspector`) 81025351603559: 14 keyframes.
  - Gluttony 137627629972168: 29 keyframes.
- Play test: all three tracks play looped (lengths 6, 8 and 7 s). The other four hold their pose.
- Sloth 123012818837339 was not set: it is the version from before the foot fix (legs at 64°, feet under the
  floor). It needs republishing.
- The Animation Editor had made new empty saves for Lust (`Medium`) and Greed (`Regular`), so Load was greyed out.
  Every save for all 7 rigs now holds the fixed `Showcase` (duplicate copies removed).
- Still to come: Lust, Greed, Envy, and a new Sloth.

## 2026-12-08 (Aizu + Claude): Sin showcase feet no longer sink into the floor (Lobby saved v282, not published)

- Measured the lowest foot of every `Workspace.RoleBoard.Showcase.<Rig>.ShowcasePose` across the loop (floor is
  Y 0.01).
- Sloth (`NightOwl`): legs were 64° forward on a floor sit, so feet were 1.2 studs under the floor. Legs are now
  keyed at about 110° at every torso key, so the thighs lie on the floor.
- Lust (`Medium`) and Envy: weight shifts pushed a foot 0.05-0.17 under the floor. The torso is lifted by that
  amount at each key.
- After the fix: lowest foot 0.03-0.05 for Lust, Envy and Sloth; Gluttony dips 0.05 at worst (left as is).
  Greed, Pride and Wrath sit on seats and were not changed.
- Every `RBX_ANIMSAVES` entry and rig `AnimSaves` holds the fixed `Showcase`. Backup:
  `ServerStorage.ScriptBackups.2026-12-08_BeforeFootFix`.
- Not tested: viewed in the Animation Editor or in Play. The animations still have to be republished.

## 2026-12-08 (Syu + Claude): lobby car rooms: auto 60 s countdown, PUBLIC / FRIENDS ONLY, room size 1-6 (Lobby + MatchConfig in both places, not saved, not published)

Asked for: when the room host gets in, a 60 s countdown starts by itself; the host picks friends only or public; the
host picks 1-4 players for free, 5-6 with Robux. Decided with Syu: 5-6 stays the **VIP Car game pass** (no developer
product, no ProcessReceipt change). The pass is still not created: `MatchConfig.BIG_CAR_PASS_ID = 0`, so 5-6 stay
locked until Syu makes the pass and sets the id (price is Syu's call).
- **Contract `ReplicatedStorage.Matchmaking.MatchConfig` (Lobby + Gameplay, hash `46230200` in both):**
  `COUNTDOWN_SECONDS` 20 -> 60 (it was unused since 12-03), new `CAR_MIN_SEATS = 1`. Not a VERSION bump.
- **`ServerScriptService.Matchmaking.CarService` (Lobby):**
  - The first player in (host) starts a `COUNTDOWN_SECONDS` countdown. START still cuts it to
    `FULL_COUNTDOWN_SECONDS` (5 s). This replaces the 12-03 "wait for the host's START" rule.
  - New `car.size` (the host's choice, default 4). `capacity = clamp(size, CAR_MIN_SEATS, CarCapacity(host owns pass))`.
    New host-only action `CycleSize`: size + 1, wraps back to the current crew count (never below it) past the host's
    limit (4, or 6 with the pass). Buying the pass in the van sets the size to 6. New van attribute `SizeLimit`.
  - `TogglePrivate` unchanged: friends only = only the host's Roblox friends can join (checked on the server in
    `addMember` for the prompt, the floor zone, QUICK PLAY and FIND A CAR; QUICK PLAY and the directory skip private
    vans).
  - **Host leaves, others stay:** the next member becomes host, the countdown keeps running, privacy is kept (now
    checked against the new host's friends), the size is clamped to the new host's limit (members over it get
    `SeatsLocked`).
  - **Van empties:** countdown cancelled, back to Open, Public, size 4, mode Night Shift.
  - **Departure fails** (`abortDeparture`) with members still in: a new 60 s countdown starts.
- **UI (`StarterGui.LobbyHud.CarPanel.Body`):** `Actions.PrivateButton` ("OPEN TO ALL") removed; new row
  `RoomActions` (cloned from `ModeActions`, LayoutOrder 9) with `PrivacyButton` ("PUBLIC" / "FRIENDS ONLY") and
  `SizeButton` ("SIZE  n"), inactive for guests; `VipActions` moved to LayoutOrder 10. Status line counts down:
  host "Leaving in 42s. START goes now.", guests "Leaving in 42s." VIP hint shows while the host's limit is 4.
- **Van sign:** count is crew/size (e.g. `1/2`); status gets "  -  PUBLIC" or "  -  FRIENDS ONLY" once there is a
  host (`LEAVING IN 42s  -  FRIENDS ONLY`). The "VIP" seat badge only shows on seats 5-6 (seats closed by a smaller
  size have no badge).
- Copy in `LobbyCopy` (`Sign.PublicSuffix`, `Hud.Countdown/HostCountdown/Waiting/Privacy/Size/VipHint`; removed
  `HostWaiting`, `PrivateOn/Off`).
- Backups: `ServerStorage.ScriptBackups.2026-12-08_BeforeCarRoomRework` (Lobby: CarService, MatchConfig, LobbyCopy,
  LobbyClient, CarPanel; Gameplay: MatchConfig). All four scripts compile.
- **Tested in Lobby Play (solo):** QUICK PLAY -> Countdown with 58 s left, panel "Leaving in 59s..."; SIZE cycled
  1, 2, 3, 4, 1 (no pass); friends only -> sign `1/1` "LEAVING IN 49s  -  FRIENDS ONLY"; badges only on seats 5-6;
  START -> 4.4 s left; GET OUT -> Open, 0/4, Public, no host.
- **Not tested:** a second player (a non-friend refused by friends only, host hand-over keeping the countdown), the
  pass path (no pass id), a real departure after 60 s (would teleport to the saved Gameplay version).
- Neither place saved. Save both (MatchConfig changed in Gameplay too) before an end-to-end test.

## 2026-12-08 (Aizu + Claude): Animation Editor Load fixed for the Sin rigs (Lobby saved, not published)

- The owner could Load only Envy in the Animation Editor. When a rig is opened the editor makes its own
  `RBX_ANIMSAVES.<Rig>` entry and a rig `AnimSaves` (Value = that entry) and reads those, so the entries made by us
  looked empty. Envy also had two "Showcase" saves; the editor loaded the old 3-keyframe one, so the new Envy upload
  82708664612913 is the old stiff loop (checked: 3 keyframes), not the refined one.
- Every `RBX_ANIMSAVES` entry pointing at a Showcase rig, and every rig `AnimSaves`, now holds the refined
  `Showcase` (copy of `<Rig>.ShowcasePose`: Envy 18, Sloth 12, Wrath 39, Pride 14, Gluttony 29, Greed 17, Lust 11
  keyframes). Old saves replaced (originals are in `ScriptBackups.2026-12-07_BeforeSinAnimRefine`).
- Envy's new ID was not put in. Next: owner reselects each rig, Loads "Showcase" (timeline should show many keys),
  publishes, sends the IDs.

## 2026-12-08 (Syu + Claude): CCTV figures are our ghosts and monsters; dialogue box grows with the line (Gameplay, saved v523, not published)

- **Black blocky CCTV figure:** CCTV kind `Figure` always cloned `AnomalyCctv.Figure` (a black R6 shadow), so the
  tutorial CAM 03 figure and the `UnknownFigure` anomaly never showed our models.
  - `CctvAnomalyController`: new `figureModel` clones `AnomalyCctv.Monsters[entry.Data.Monster]` (same pool as
    jumpscares), stands it on the floor and plays its Idle; without a `Monster` it falls back to the shadow. The
    floor placement from `face` moved into a shared local `ground`.
  - `AnomalyCatalog.UnknownFigure` (both variants) sends `Monster = HorrorShared.PickFigure(kit.Rng())`.
  - `TutorialService.stageFigure` picks one figure per server (`tutorialFigure`) so it does not change between
    re-stages.
  - `PassengerShadow` (Cam01, rear seat of a car) keeps the shadow on purpose: a standing ghost would go through the
    roof.
  - Tested in Play: Kuntilanak staged on Cam03 stood on the floor (bottom 0.05, floor 0.05) with an Animator; the
    shadow fallback still rendered. Not checked by eye on the CCTV screen.
- **Dialogue cut off:** `DialogueGui.Box` was a fixed 92 px, so only one line of `Line` showed. `Box.AutomaticSize`
  = Y and `Line` = {1,0},{0,30} with AutomaticSize Y, so the box grows upward. Tested: a 3-line customer line shows
  in full (screenshot).
- **Dialogue repeating** is the `RepeatedDialogue` anomaly (Uncommon; the customer says the line twice more, the
  `Stutter` variant stammers), not a bug.
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeCctvGhostFigure` (CctvAnomalyController, AnomalyCatalog,
  TutorialService, the old dialogue Box).

## 2026-12-08 (Aizu + Claude): Sin showcase T-pose fixed, name tags fixed size (Lobby saved v277, not published)

- **Why the Sins stood in a T-pose:** the 7 uploaded animations hold no usable keyframes (read back as 0 keyframes;
  Syu's entry below found why: the uploads are the `ShowcaseAnimation` Animation object with the sequence inside it,
  not the KeyframeSequence). Loading such a clip makes the Animator reset the joints. They must be published again.
- **Caused by our layout:** the runtime pose copy was a child of `ShowcaseAnimation`, so publishing that object looked
  right. It now lives at `<Rig>.ShowcasePose` (`SinShowcaseConfig.POSE`), and `ShowcaseAnimation` has no children.
  Publish `ServerStorage.RBX_ANIMSAVES.<Rig>.Showcase` (the KeyframeSequence) instead.
- `SinShowcase.animate` now waits up to `SinShowcaseConfig.LOAD_TIMEOUT` (5 s) for the track to have a length; an
  empty or broken clip is destroyed and the rest pose is kept. Tested: all 7 posed, 0 tracks with the empty IDs.
- **Name tags:** fixed 128 x 38 px on screen (no longer grow or shrink with distance), visible up to 34 studs,
  Pride's 3.4 studs above the head (others 1.7) so the bench tags don't stack. Checked at about 20 studs (no overlap,
  plates visible) and up close (same 128 x 38).
- Backup: `ServerStorage.ScriptBackups["2026-12-08_BeforeShowcaseFix"]` (script, config, all 7 tags).

## 2026-12-08 (Syu + Claude): Alt cursor notices instead of a HUD plate (Gameplay, saved v523, not published)

- An "ALT CURSOR" plate next to BUILD was tried first and removed (looked out of place). The Alt toggle now speaks
  through the existing top-centre notice (`MainHUD.TopCenter.Notice`, the same box as "Repair checked."):
  - once per session, 2 s after the van intro ends (`IntroPhase` Done, Custom camera, keyboard, first person):
    "Press ALT to free your mouse cursor." (`ShiftShared.COPY.Notices.CursorHint`);
  - on every Alt press: "Cursor free. Press ALT to lock it again." / "Cursor locked. Press ALT to free it."
    (`CursorFree` / `CursorLocked`).
- Code: `FirstPersonCameraController` (`hintCursor`, `toggleCursor`, `introPending` mirrors ArrivalController's van
  check; `FIRST_PERSON.CURSOR_HINT_DELAY = 2`). New `RepairController.Notice(key, ...)` shows a local notice and
  returns false while the HUD is hidden, so the first hint is retried instead of being lost under the intro.
- Why players thought Alt "did not lock": in first person Roblox still draws the arrow at screen centre while the
  mouse is locked (`MouseIconEnabled` stays true, and Modal menus rely on it), so locked looked unlocked. The lock
  notice now says which state you are in. Hiding the arrow / a crosshair dot is not done.
- Tested in Play: hint appears 1.5 s after the intro, Alt -> free notice + Modal cursor button, Alt -> locked notice,
  `MouseBehavior` LockCenter. Not tested: phone/gamepad (no notices without a keyboard).
- Backup: `ServerStorage.ScriptBackups.2026-12-08_BeforeCursorHint` (FirstPersonCameraController, ShopClientConfig,
  ShiftShared, RepairController).

## 2026-12-08 (Syu + Claude): why the Lobby Sin showcase animations never play

- All 7 `RoleBoard.Showcase.*.ShowcaseAnimation` IDs (CLASS_PREVIEW_MODELS_HANDOFF.md) are Approved and Active, owned by
  the group, but the uploaded file's root is the `Animation` instance `ShowcaseAnimation` with the KeyframeSequence
  as its child (checked with `GetObjects`: root=Animation, child Showcase, 39 keyframes for Wrath). Roblox needs the
  KeyframeSequence itself as the root, so every load fails with "AnimationClip loaded is not valid". It is not
  processing and will not fix itself.
- Fix: publish each `ShowcaseAnimation.Showcase` (or `RBX_ANIMSAVES.<Rig>.Showcase`) KeyframeSequence itself
  (Animation Editor > Publish to Roblox, group owner) and replace the 7 IDs. Not done yet.

## 2026-12-08 (Aizu + Claude): tool wheel redrawn as a torn-paint ring (Gameplay saved v519, not published)

- Owner asked for the exact look of a reference radial menu, in the game's UI style. The wheel is now 8 rotated
  wedge images forming a ring (rough torn edges, thin light outline), a round hub with a thick dark ring, thin inner
  line, gold quatrefoil ornament, tool name (Special Elite) and gold category, and four-point stars at the rim and seams.
- Our own art, generated with `assets/ui/toolwheel/make.py` (in this repo) and uploaded to Roblox:
  wedge fill 87108027047210, wedge outline 115055377401501, star 135940521986212, ornament 126545862353741
  (first wedge pair 126122138145995 / 109707484258081 is unused: its grain made the wedges see-through).
- Hover: the wedge turns warm brown (UIGradient, outer edge lighter) with a bright outline and the icon pops; the
  equipped wedge is slightly lighter. Clicking/tapping the dim background picks by angle (rotated images can't be
  buttons). `ToolWheelUI` DisplayOrder 60 so tutorial cards don't cover it.
- Tested in Play: hover scanner -> SCANNER / DIAGNOSTICS with the brown wedge; releasing Q equipped it; a click on
  the wrench wedge equipped it and closed the wheel. No errors. Not tested on touch or gamepad.

## 2026-12-07 (Aizu + Claude): tool wheel (hold Q) and 3D held tools (Gameplay saved v517, not published)

- **Tool wheel:** `StarterGui.ToolWheelUI` (made in Studio): dimmed background with a Modal catcher (frees the
  cursor in first person), 8 torn-paint segments around a round hub with the tool name, category (gold) and hint,
  diamond marks around the edge. Slots: Gauge, Scanner, Jack, Wrench, 3 empty, Hands. 3D icons are ViewportFrames of
  the tool models. Hold **Q**, point, release to equip; click/tap a segment; tap the bottom-right plate to open it on
  touch; thumbstick selects on gamepad. Number keys 1-4 and D-pad cycling still work. New
  `ShopClient.ToolWheelController`; settings `ShopClientConfig.TOOL_WHEEL`; copy in `ToolShared.COPY`.
- **Bottom right:** the four tool slots were replaced by one `Tools.ToolPlate` ("Q  TOOLS" + icon of the current
  tool). Build stays. `ToolController` no longer styles slots and has `ToolController.Equip(name)`. The tutorial
  spotlight now points at the plate.
- **Held models:** `ReplicatedStorage.Shop.ToolModels` (Gauge, Scanner, Wrench from the Toolbox, Jack our own; see
  ASSET_SECURITY_REPORT.md, one candidate jack was a **backdoor** and was deleted). `ToolService` welds the model to
  the right hand (`HeldTool`, everyone sees it; offsets in the `Grip` attribute). `ShopClient.HeldToolView` shows
  a first-person copy in front of the camera (`View` attribute, walking bob) only while in first person.
- Tested in solo Play: Q opens only when the HUD is up (not in the van intro); hover on the scanner showed
  SCANNER / DIAGNOSTICS; release equipped it; Hands put the tool away; 1/3/4 keys; hand weld 0.3 studs from the
  hand and hidden in your own first-person view; first-person views of all four tools checked in screenshots. No
  errors. Not checked: the third-person grip by eye (only by position), phones, gamepad, other players.
- Backups: `ServerStorage.ScriptBackups["2026-12-07_BeforeToolWheel"]`.

## 2026-12-07 (Aizu + Claude): tutorial back on + skip vote (Gameplay saved v511, not published)

- `TutorialConfig.ENABLED = true` again (owner's decision).
- New skip vote: "SKIP TUTORIAL 0/N" button under the step list, key K. Every player in the server must vote; then
  new players are marked as having finished the tutorial and Night Shift 01 starts. Details in
  FIRST_NIGHT_TUTORIAL_HANDOFF.md ("Guidance pass").
- Tested solo in Play: skip worked (Shift 01, profile saved as complete); a real run up to INSPECT showed the step
  list and gauge spotlight working on the real server state. Not tested with 2+ players or on touch.

## 2026-12-07 (Syu + Claude): sit and stand with E; tutorial no longer sticks at VERIFY; seated customers rest their hands (Gameplay saved v512, not published)

- **Seats (press E):** players sat by touching a waiting-room chair and could not get up, because first person turns
  jump off (`FIRST_PERSON.DISABLE_JUMP`).
  - Seats tagged `PlayerSeat` (`ShiftShared.SEAT_TAG`) carry a preplaced `SeatPromptPoint.SeatPrompt` (style Custom,
    E, no hold, 6 studs), set 3 studs up and 2 in front of the seat so it stays on screen while seated.
  - Tagged: `Office.Waiting.Chair1..3` (CanTouch now false, so touching no longer sits you) and the template seats of
    `DecorTemplates.WaitingChair` and `Sofa`, so build-mode clones get it too. Garage benches stay `Disabled`.
  - Server `ShopSystem.SeatService` owns sitting: E sits you if the seat is free, not `Reserved` and you are not
    already seated; E again on your own seat stands you up (removes the SeatWeld). Customers still use `seat:Sit`.
  - Client `ShopClient.SeatController` owns the prompt text and visibility: "Sit" on free seats, "Stand up" only for
    the person sitting, hidden on taken or reserved seats and while you sit elsewhere (van included). Wording in
    `ShiftShared.COPY.Prompts.Sit/Stand/Seat`.
  - Tested in Play: sit and stand on `Chair1`, `Chair2` and a cloned `WaitingChair`, the other chairs hide while
    seated, "Stand up" sits mid-screen when looking forward from the seat. Not tested: two players on one seat.
- **Tutorial stuck at VERIFY (multiplayer):** one player verified, called and released the training car, while
  another trainee had not done the Verify gauge check. The scenario waited for `allHave("Verify")` forever, and that
  trainee's objective became "Plug the scanner in again" with no car.
  - `TutorialService.runScenario` now runs the job steps through `runJob` / `jobStep`. Once the training car is
    served, every job step stops waiting and the scenario jumps to Observe. `setStep("Observe")` runs
    `checkDeferred`, so a trainee who missed a milestone the car took with it is marked Deferred ("You'll finish this
    next time. Help the crew."), as the existing design intended.
  - Tested: the step order with stubs (served at Inspect, Repair or Verify jumps to Observe; not served still waits
    at Verify), and a Play run reaching the Open step with no errors. Not tested: a real 2-player run.
- **Seated customers' arms (SitRest):** Mixamo "Sitting Idle" retargeted to all 28 civilians and sheriffs, upper
  body only, uploaded as `SitRest` (28 approved, ids in `assets/mixamo_clips/manifest.json`) and added to each
  `NpcCharacters.<char>.Acts`. `CustomerService.setupAnimation` loads it and plays it while seated
  (`CustomerWaitConfig.SEATED_REST_PRIORITY` Action2); seated acts are now forced to Action3 (`ACT_PRIORITY`) so
  they still win. Tested on placed clones: hands moved from beside the hips to the lap. Not tested with a real
  customer in the waiting room.
- `TutorialConfig.ENABLED` is `true` again (the `false` Aizu found was our test switch). The old
  `TutorialConfig_Original` copy (older than v508) was moved out of ReplicatedStorage into the backup folder below.
- **Backups:** `ServerStorage.ScriptBackups.2026-12-07_BeforeSeatPrompts` (ShopServer, ShopClient, ShiftShared,
  TutorialService, the stale TutorialConfig copy) and `2026-12-07_BeforeSitRest` (CustomerService,
  CustomerWaitService, CustomerWaitConfig).

## 2026-12-07 (Aizu + Claude): car engine audible again; tutorial step list, tool spotlight, short text (Gameplay saved v508, not published)

- **Car sound:** the idle clip 9113001368 was nearly silent (measured loudness ~4 vs ~66 for the start clip). Every
  `VehicleTemplates.*.Root.EngineSound` now plays the idle part (2.3-4.9 s) of 9125345260, the same engine as the
  start/stop clips. `EngineStart`/`EngineStop` volume 0.08 -> 0.55, InverseTapered 25-200.
  `ShopClientConfig.VEHICLE_AUDIO`: idle 0.55, drive 0.95, roll-off 25-200. Measured in Play: loudness ~46 from
  arrival to the curb, revs while driving, stop clip at engine off. Not heard by ear.
- **Tutorial:** step list on the left, dark screen + pointer on the tool to equip (gauge, scanner, jack), one-line
  hints and radio lines. Details in FIRST_NIGHT_TUTORIAL_HANDOFF.md ("Guidance pass").
- **Found:** `TutorialConfig.ENABLED` is `false` in the place right now, so new players skip the orientation. It was
  true at the start of this session; not changed back (may be a teammate's test switch). Needs a decision.
- Backups: `ServerStorage.ScriptBackups["2026-12-07_BeforeTutorialEasy"]` (ShopClientConfig, ShiftController,
  ShopClient, TutorialConfig, MainHUD, VehicleAudio, one EngineSound).

## 2026-12-07 (Syu + Claude): Alt toggles the cursor; removed wheels lie on the floor (Gameplay, not saved, not published)

- **Cursor lock toggle:** in first person the cursor was freed only while Alt was **held**, and no hint mentions Alt.
  - `FirstPersonCameraController`: Alt (`FIRST_PERSON.CURSOR_KEYS`) is now a toggle. One press frees the cursor
    (shows the Modal `FirstPersonUI.Cursor` button), the next press locks it again.
  - Losing window focus no longer resets it.
  - The cursor stays locked by default after the briefing (`LockFirstPerson`, MouseBehavior `LockCenter`).
  - Not done: a hint that tells players about Alt.
- **Floating removed wheel:** `VehicleService.RemoveWheel` lays the wheel flat (axle up) but set its height from half
  the tire **diameter** (about 1.5), so it floated about 1 stud above the floor.
  - It now places the wheel, measures the lowest visible part (new local `lowestPoint`), and drops it onto the floor,
    so it works for every wheel model.
  - Tested in Play: Estate, Sedan and Roadster, all 4 wheels each, removed wheel bottom 0.00 on a floor at 0.
- **Lobby car "floating" (reported from the live game):** in Studio all three `LobbyCars` vans sit flush (wheel bottom
  y 0.06, floor 0.04) in Edit and Play, and no script moves them. The live game may run an older publish; check
  again after the next publish.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-07_BeforeCursorAndWheelFix` (FirstPersonCameraController,
  VehicleService).

## 2026-12-07 (Aizu + Claude): Sin animation IDs wired; name tag text scales with its plate (Lobby saved v275, not published)

- `ShowcaseAnimation.AnimationId` set for all 7 (IDs in CLASS_PREVIEW_MODELS_HANDOFF.md). All are group-owned
  Animations, but Studio still says "AnimationClip loaded is not valid" for each (still processing after upload), so
  **none play yet**; re-check in Play later.
- `SinShowcase.animate` now holds the rest pose first and only loads the track when `ContentProvider:PreloadAsync`
  reports Success. Before, a failing ID left the rig in the default stance (the Animator resets joints while a
  failed track is loaded). Tested: all 7 hold their poses with the failing IDs.
- Name tags: `Title`/`Tagline` now `TextScaled`, so text no longer overflows the plate when zooming out. Tags stay
  sized in studs. Screenshot from the street: no overlaps, text inside plates.
- Not tested: the uploaded clips actually playing (blocked on Roblox processing), phones.

## 2026-12-07 (Syu + Claude): Apparition anomaly, a ghost far away that vanishes when looked at (Gameplay saved v503, not published)

New anomaly `Apparition` in `ShopSystem.AnomalyCatalog` (Environmental, Uncommon, weight 3, cooldown 300 s, duration
45 s, MinCustomer 2). It is harmless; its only job is to make you doubt what you saw.

- **Standing** (weight 2): one of the 10 humanoid ghosts stands still at a spot.
- **Crossing** (weight 1): a Pocong hops (6 studs/s), or a Krasue or Manananggal floats (3.5 studs/s), from one end of
  a path to the other, then fades out.
- **Vanishing:** the ghost fades out (0.35 s) and is destroyed when a player has stared at it for 1 s, or when a player
  comes within 16 studs (the spot's `Near` attribute overrides this).
  - "Stared at" means: within 120 studs, root facing within about 14° (dot 0.97), and a clear line from the player's
    head.
  - The line of sight passes through parts that are more than half transparent, so glass doesn't block it, but a
    closed shutter does.
  - All of this runs on the server from the root facing, the same signal `Kit.Watched` uses. There's no new remote.
- **It never spawns in view:** a spot is skipped if someone is already within its `Near` distance or is staring at it.
- **Spots are preplaced** in `Workspace.ShopSetup.Markers.Apparition`, and can be moved in Studio:
  - `Stand`: Fence1 and Fence2 (across the road), Bay1End to Bay3End, and OfficeWindow (`Near = 5`, seen from the
    cashier). The facing comes from each part's LookVector.
  - `Cross`: Road and FenceLine, each with an A and a B end. The direction is picked at random.
- **Templates:** ghosts are cloned straight from `ReplicatedStorage.Shop.AnomalyCctv.Monsters`, filtered by the
  `Mode` attribute, so there's no second copy. `AnomalyDirector` gained `Kit.SpawnFrom(template, cframe)`, and
  `Kit.Spawn` now calls it.
- **Tested in Play:**
  - Stare: WhiteLady faded 1.2 s after being looked at from 51 studs. Genderuwo at the office window, looked at from the
    cashier through the open shutter, faded after 1.3 s.
  - Approach: Rangda at the fence vanished at 14 studs.
  - Crossing: PocongGrey hopped the FenceLine path at 6 studs/s with the hop clip and faded at the end. Krasue floats
    with its lowest bone 4.4 studs up.
  - No console errors.
  - Not tested: the 45 s timeout cleanup through the real director thread, and multiplayer.
- **Test note:** a temp test Script that calls `AnomalyDirector.Force` must stay alive until the event ends. Destroying
  it kills the threads the event started (the poll loop), so the ghost never vanishes.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-07_BeforeApparition` (AnomalyCatalog, AnomalyDirector).

## 2026-12-07 (Syu + Claude): the 15 folklore ghosts join the jumpscare and CCTV pool (Gameplay saved v503, not published)

The ghost templates are no longer inert. Every system that picked a monster for a scare now picks from monsters and
ghosts together.

- **Moved:** all 15 ghosts went from `ServerStorage.GhostCharacters` to `ReplicatedStorage.Shop.AnomalyCctv.Monsters`,
  next to the 6 monsters (21 figures). The empty `GhostCharacters` folder was deleted; no script referenced it.
  `assets/sketchfab_ghosts/ghost_builder.lua` now builds into the new folder.
- **One picker:** `HorrorShared.PickFigure(rng)` picks a ghost half the time (`GHOST_SHARE = 0.5`) and a monster
  otherwise. `HorrorService`, the NightRider anomaly in `AnomalyDefinitions`, and BehindYou plus the CCTV figure in
  `AnomalyCatalog` all call it. The local `MONSTERS` copy in `AnomalyCatalog` is gone.
- **First-scare fix:** the first scare of a figure used to play with no motion, because its Jumpscare clip had not
  loaded yet (track `Length` 0; this also hit the monsters before). `HorrorController` now preloads the clips named in
  `HorrorShared.PRELOAD_CLIPS` (Jumpscare, Idle) for every figure with `ContentProvider:PreloadAsync` at start.
- **Tested in Play:** 8 s after joining, all 21 figures' Jumpscare tracks had a length 0.15 s after `Play` (ghosts
  1.5-1.87 s, monsters 1.73-2.07 s). Earlier: all 15 ghost heads land 2.6 studs in front of the camera on a Face scare.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-07_BeforeGhostPool` (AnomalyCatalog, AnomalyDefinitions,
  HorrorService, HorrorShared, HorrorController).
- **Next:** an "Apparition" anomaly where a ghost stands far away and vanishes when stared at or approached.

## 2026-12-07 (Aizu + Claude): Sin showcase animations refined (Lobby saved v270, not published)

- All 7 `Showcase` KeyframeSequences rebuilt with per-joint keys (breathing, head looks, gestures, fidgets, overlapping
  timing). Loops: Pride 8s, Greed 6s (rubs hands, glances at Pride), Wrath 6s (heavy breath, knee bounce, snaps a glare
  at Pride with trembling fists), Gluttony 7s (reach, bite, chew), Lust 8s (hip sway, hair play, shy glance), Sloth 10s
  (deep breath, nods off and jerks awake), Envy 7s (foot tap, glare at Pride, scoffs away).
- Legs (and Pride's bench arm, Wrath's fists) are counter-rotated so they keep their world angle; the torso is shifted
  so it pivots around the hips.
- Editor copies now live in `ServerStorage.RBX_ANIMSAVES.<Rig>.Showcase` (where the Animation Editor keeps them; it had
  already moved Envy's there, leaving Envy with no fallback pose). Runtime copy: `<Rig>.ShowcaseAnimation.Showcase`.
  `AnimSaves` removed; `SinShowcase.holdPose` reads the runtime copy; `SinShowcaseConfig.SAVES` removed.
- Tested in Play with `KeyframeSequenceProvider:RegisterKeyframeSequence`: all 7 play at full length, planted limbs
  0.0 degrees drift. Final hip-pivot pass not re-measured in Play. Not checked by eye (no video taken).
- Backup: `ServerStorage.ScriptBackups["2026-12-07_BeforeSinAnimRefine"]` (old sequences + both scripts).

## 2026-12-07 (Syu + Claude): monsters get Mixamo clips: Lurker roars and creeps, BackLot monster twitches (Gameplay saved v499, not published)

- **New clips (Adobe Mixamo, retargeted in-house).** Mutant Roaring → `Roar`, Mutant Walking (in place) → `Creep`,
  Zombie Idle upright twitching → `Twitch`, Zombie Reaction Hit stumble back → `Stumble`. Uploaded for all six
  monsters (Monster_06/07/08, Killer_08/09/10): 24 uploads, all `Approved`.
  - They sit in a new `Acts` folder on each `NpcCharacters` monster and on `AnomalyTemplates.Lurker` and
    `BackLotMonster`, with a `CreepReference` attribute (3.52 to 6.37, measured from the clip) for the walk rate.
- **`AnomalyDirector` Kit:**
  - `Kit.Animate` also loads `Acts`.
  - `Kit.Play(model, name, looped)` can set looping and returns the track.
  - New `Kit.Gait(model, name)` swaps the moving clip and scales its rate by `<name>Reference` (cap 1.8).
  - New `Kit.Halt(model)` stops the moving clip.
- **Lurker (`AnomalyCatalog`):**
  - On spawn it stands and roars for 2 s (`LURKER_ROAR_SECONDS`) before it chases. This adds 2 s before the chase starts.
  - Stalker (speed 9) moves with `Creep`, played at 1.8x, so the feet slide a little. Rusher keeps the pack Run.
  - The countermeasure stops the walk and plays `Stumble`.
  - A grab stops the walk before `Jumpscare`.
- **BackLotWatcher:**
  - Plays `Twitch` at the fence.
  - When the bays stay shut, it roars for 2.5 s (`BACKLOT_LEAVE_SECONDS`) and then disappears. When it gets in, it
    disappears straight away as before.
- **Tested in Play (forced from a temporary Script):**
  - Stalker: roar, then Creep at 9 studs/s, 1.8x. The repel played `Stumble` and then Idle.
  - Rusher: roar, Run, grabbed the player, `Jumpscare`.
  - BackLot: `Twitch`. With the bays shut through `ShopFrontDebug` it roared and was gone 13 s later.
  - No script errors.
- **Not retested:** the `Kit.Halt` before `Jumpscare` (one line, compile-checked). Killers and Monster_07 have the
  clips but nothing plays them yet. The client-side scares in `HorrorController` and the CCTV monsters are unchanged.
- **Tools:** `retarget.py` reads `RAW_DIR` (default `raw`), and `upload_clips.py` knows the four monster names.
- **Backups:** `ServerStorage.ScriptBackups["2026-12-07_BeforeMonsterActs"]` (AnomalyDirector, AnomalyCatalog).

## 2026-12-07 (Aizu + Claude): Sin name tag colours (Lobby saved v268, not published)

- The name tags by the tree now use a colour per Sin instead of the rarity colour: Pride cyan blue 3FC8E8, Wrath red
  D8392E, Envy dark green 2E8A4C, Gluttony orange E8821E. Greed (gold), Sloth and Lust are unchanged.
- Set directly on each `RoleBoard.Showcase.<Class>.Head.NameTag.Title.TextColor3`; `SinShowcase` does not touch colour.
- Checked in an Edit-mode screenshot: all seven names readable. Red and dark green have the lowest contrast on the plate
  (about 3:1), which is fine for large title text.

## 2026-12-07 (Syu + Claude): sheriffs and staff get the Mixamo clips; hired staff spawn again; staff walk through doors (Gameplay saved v497, not published)

- **Sheriffs.** `Character_Sheriff_N` and `Character_Sheriff_N_01` now have the same 16-clip `Acts` folder as the
  civilians (32 uploads, all `Approved`). Their walk is the Mixamo walk, and `WalkReference` was re-measured from the
  clip: 5.71 and 5.46.
- **Staff templates.** `ServerStorage.StaffTemplates.Mechanic` (Male_42) and `Security` (Sheriff_N) got the same `Acts`
  plus `Reach`, the Mixamo walk and the new `WalkReference` (4.99 / 5.71).
- **Bug fixed: hired staff never spawned.** `StaffService.spawnNpc` called `math.clamp(x, 6.5, 6)`, because
  `WALK_SPEED_MIN` (6.5) was above `STAFF_WALK_SPEED_MAX` (6). That throws, so buying a Mechanic or Security did
  nothing. `CustomerLooks.WalkSpeed` takes an optional minimum, and staff now use `STAFF_WALK_PACE = 1.15`,
  `STAFF_WALK_SPEED_MIN = 5.5`, `STAFF_WALK_SPEED_MAX = 6.5`. Mechanic walks 5.7 studs/s, Security 6.5.
- **`ShopSystem.StaffActConfig` (new, all tuning) + `StaffService`:**
  - Mechanic at home: Bored / LookAround / Texting / Phone now and then.
  - Mechanic at work: Crouch on a flat tyre, Reach on anything else, for the whole job; it resumes after a fright.
  - Security: LookAround at each patrol stop and after responding, Bored at the CCTV desk.
  - Fear (`AnomalyDirector.OnEvent`): the Mechanic plays Terrified for Threat and Scared for Audio / Environmental /
    Workshop events in range. Security only glances round (LookAround), never for Threat. Not while walking.
  - Every walk stops the current act first. Clips still at Length 0 are reloaded, like the customer service.
- **Staff walk through door leaves.** The office door swings away from whoever comes through, so after Security left
  the office westward the open leaf blocked his turn north and he stood still for good. Pathfinding ignores the leaf.
  New collision groups `DoorLeaf` (the leaf of both `SwingDoor` doors) and `StaffNpc` (staff template parts) don't
  collide. Players and customers still collide with doors. `StaffService` also recomputes a path (up to 3 times)
  when a waypoint is not reached.
- **Tested in Play (hired through `EconomyService.SetStaff`):**
  - Both staff spawn; the Mechanic cycles idle clips at home; Security patrols all 5 stops through the office door,
    plays LookAround at stops and Bored at the desk.
  - A real FlatTire job: the Mechanic walked to the wheel, crouched for 45 s, the car came out `Repaired`, and he
    walked home.
  - PowerFailure: Mechanic Scared, Security LookAround, both back to normal.
  - No script errors.
- **Not tested:** Reach on a real DeadBattery job (the clip loads, 1.0 s), a Threat fright on the Mechanic, staff in
  a multiplayer server. Screen captures came out black in this run, so poses were checked by track data, not by eye.
- **Seen in passing:** one customer clip (Male_34 Phone) returned HTTP 502 from asset delivery; the reload pass
  retries it.
- **Backups:** `ServerStorage.ScriptBackups["2026-12-07_BeforeStaffActs"]` (StaffService, CustomerLooks,
  CustomerConfig, the old walks with their old WalkReference).

## 2026-12-07 (Aizu + Claude): CLASS sign moved to the tree, name tags over the Sins (Lobby saved v266, not published)

- **Sign:** `RoleBoard.Sign` (CLASS banner) now hangs above the bench centre at (-72.3, 10, 76.0), facing the pad.
- **Name tags:** each Sin in `RoleBoard.Showcase` has `Head.NameTag`, a BillboardGui with:
  - the torn-paint Lobby plate;
  - the Sin's name in Special Elite, in its rarity colour;
  - its tagline in Josefin Sans.
  `LobbyClient.SinShowcase` fills the text from `ClassConfig`.
- **Checked in Play** by reading back all 7 tags and the sign; no errors.
- **Follow-up (v267):**
  - Screenshots showed the bench tags running together, so the tags are narrower and Pride's sits higher; a
    projection from the front found no overlaps.
  - Envy and Lust now turn toward Pride.
  - Details: [CLASS_PREVIEW_MODELS_HANDOFF.md](CLASS_PREVIEW_MODELS_HANDOFF.md).

## 2026-12-07 (Aizu + Claude): Class board moved to the Christmas tree, Seven Sins posed there (Lobby saved v265, not published)

- **Class pad:** the owner's pad in front of the bench by the tree is now `RoleBoard.Zone` and opens the class screen
  (tested).
  - The old pad and `RoleKeeper` were removed; the class prompt was kept on the new pad, because `LobbyClient`
    waits for it.
  - The CLASS sign is still at the old spot.
- **The seven Sins** are in `RoleBoard.Showcase`:
  - Pride on the bench centre like a throne, with Greed (seat 1) and Wrath (seat 4) either side.
  - Gluttony and Sloth sitting on the floor.
  - Lust and Envy standing at the ends.
  - The bench's 4 `Seat` parts are disabled.
- **Animations for the owner to upload:** each model has a looping `KeyframeSequence` in `AnimSaves` and an empty
  `ShowcaseAnimation`.
  - New `LobbyClient.SinShowcase` plays the uploaded animation; until then it holds each pose.
  - Config: `UIAssets.SinShowcaseConfig`.
- **Not checked by eye yet:** the final arm poses (close-up screenshots came back black). Upload steps and joint
  notes: [CLASS_PREVIEW_MODELS_HANDOFF.md](CLASS_PREVIEW_MODELS_HANDOFF.md).

## 2026-12-07 (Aizu + Claude): Seven Sins passive skills, Phase 4: testing and balancing (Gameplay saved v494, Lobby v261, not published)

- **Multiplayer rules** were tested from the exact `ItemService` source with stand-in players (Studio only runs one
  player here):
  - Echo Link picks the nearest living teammate within 30 studs, once per repair, 45 s team cooldown, highest-level
    Envy as source.
  - Threat Awareness cues each nearby Wrath once per chase, with the range for their level.
  - Greed and Gluttony team skills use the highest level and never stack.
- **Fixed:** with two Envy players the link could go to the other Envy, who already had a stronger Echo. Players who
  just got an Echo are now skipped.
- **Regression in Play:**
  - Every class multiplier at LV 1 / 10.
  - Greed quarantine coins (35 ×5 then 25 at the Night cap; Endless cap 150).
  - Adrenaline; Mechanic + Echo Link (no stacking).
  - Real Gacha x1 / x10 with +300 XP duplicates, wearing a class through the real remote, the class screen with real
    XP. No errors.
- **Balance:** Wholesale and Retail Dividend come out very small at the requested numbers ($1–6 a shift); Last
  Stand and Fourth Pocket are small by design. Tunable in `ClassConfig` (both places).
- **Not tested:** 2–4 real players live, a full shift, a live shopper checkout, Pride on a real car, real phones,
  gamepad.
- Details: [PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md).

## 2026-12-07 (Aizu + Claude): Seven Sins passive skills, Phase 3: PASSIVE SKILLS list on the class screen (saved: Lobby v261, Gameplay v493, not published)

- **Lobby `RoleScreen`:** for a Sin the detail panel grows into the empty space below it (300 → 448) and shows a
  scrolling PASSIVE SKILLS list.
  - Each skill shows its name, PASSIVE + UNLOCKED / UNLOCKS AT LV n, the description, the current value and the next
    level's value.
  - Gluttony's Fourth Pocket is an indented "LEVEL 2 UPGRADE" row.
  - LEVEL 2 / LEVEL 3 lines say what unlocks and what improves.
  - Locked classes show "LOCKED CLASS" and the values at unlock.
  - Shop classes are unchanged.
- **New instances** in `RoleScreen.Content.Right.Detail`: `Skills` (ScrollingFrame + Title), `SkillRow`,
  `MilestoneRow`, colour / size / position attributes.
- **Tested in Play:** all 7 Sins at LV 0/1/2/3/4/10 through the real cards, Clerk unchanged, close/reopen, the Gacha
  screen still opens, no errors.
  - Fixed during the test: the rarity line cut off "LOCKED CLASS" and "LV 10".
- **Saved both places together** after checking the shared modules are identical (Lobby v261, Gameplay v493). The
  Gameplay save also includes Syu's earlier unsaved customer-waiting work from today.
- **Not tested:** a real gamepad scroll, real phones. On an iPhone 7-sized screen the whole class screen is tiny
  (existing scaling), and this text is no exception.
- **Still open (Phase 4):** 2–4 player tests, a full real shift, phones, gamepad.
- Full details: [PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md).

## 2026-12-07 (Aizu + Claude): Seven Sins passive skills, Phase 2: gameplay effects (Gameplay, saved in v493 with Phase 3, not published)

All new passive skills now work in the Gameplay place, all automatic. Details, hooks and test numbers:
[PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md).

- **Server:** Fourth Pocket, Shelf Feeder, Wholesale Instinct, Retail Dividend, Echo Link (target pick), Threat
  Awareness (trigger), Last Stand, Pride's evidence log.
- **Client:** Still Focus, the Echo Link hold, Phantom Signal, the Threat Awareness sound, the scanner EVIDENCE LOG
  page and the gauge line.
- **New hooks:** `ProductInventoryService.OnSettled` / `SetDiscount` / `Feed`, `ShiftService.Info`,
  `ItemService.Threatened` / `GrabSeconds`, `PerkConfig.GRAB_SECONDS` (the Lurker grab's 2.5 s is no longer
  hardcoded).
- **Team skills** use the highest-level holder, so nothing stacks.
- **Tested in a one-player playtest:** every skill's values, caps, cooldowns and locked levels (temporary test scripts;
  the shift number was stubbed because only the tutorial may start a shift). A real forced Lurker grab released a
  LV 10 Wrath after 2.27 s. No script errors.
- **Not tested:** anything needing 2+ players (Echo Link target, Threat Awareness trigger, several holders), Pride on
  a real car in a shift, real shopper checkouts, a full shift, phones, gamepad.
- **Backups:** the 13 changed scripts in `ScriptBackups["2026-12-07_BeforePassiveSkillProgression"]`.

## 2026-12-07 (Aizu + Claude): Seven Sins passive skills, Phase 1: skill data in ClassConfig (Lobby + Gameplay, not saved, not published)

- `ReplicatedStorage.PlayerData.ClassConfig` gained a `Skills` list per Sin, skill text in `COPY.Skills`, UI labels,
  and helpers (`SkillUnlocked`, `SkillValue`, `PlayerSkill`, `NextUnlock`, `LevelChanges`, `SkillEffect`).
  Identical in both places: 3ed0fd70, 440 lines. All old fields and helpers unchanged.
- The existing perk of each Sin is its skill 1 and still uses `Fraction`, so nothing is calculated twice. New skills
  use `min(Base + PerLevel (L - Unlock), Max)`. Full table:
  [PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md).
- The owner accepted the five audit defaults (darkness rule, no fake scaling for Pride's new skills, Greed rounding,
  no Lucky Charm in Fourth Pocket, Echo Link nearest teammate within 30).
- Tested in Edit: all 7 Sins at LV 0/1/2/3/4/10, XP edges, `PlayerSkill`, shop classes unchanged. Nothing reads
  the new data yet, so there is no gameplay change and nothing to test in Play.
- Backups: `ServerStorage.ScriptBackups["2026-12-07_BeforePassiveSkillProgression"]` (old `ClassConfig`) in both.
- **Save both places together.** Gameplay currently also holds Syu's unsaved customer-waiting work.

## 2026-12-07 (Aizu + Claude): Seven Sins passive skill progression, Phase 0 audit (no change made)

Audit only, no script or instance changed. Full notes and open decisions:
[PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md).

- Contract modules are identical in Lobby and Gameplay (`ClassConfig` 52894d18, `PlayerDataService` 95736ba6).
- Every new skill has an existing server or client hook. The only code that needs a small structural change is the
  Lurker grab, whose 2.5 s is hardcoded in `AnomalyCatalog`.
- Waiting on the owner: how Sloth's "darkness" is defined, Pride's skills having no numeric scaling, Greed's
  rounding, the Lucky Charm and Fourth Pocket, and the Echo Link target.

## 2026-12-07 (Aizu + Claude): Seven Sins preview characters on the class screen pedestal (Lobby, saved version 256, not published)

Selecting a Sin card on the class screen now shows that Sin as a full R6 character on the left pedestal, with a
small idle. Locked Sins can be inspected too. The four shop classes still show the player's own avatar. Full details:
[CLASS_PREVIEW_MODELS_HANDOFF.md](CLASS_PREVIEW_MODELS_HANDOFF.md).

- **Models:** `ReplicatedStorage.UIAssets.ClassPreviewModels` holds seven R6 avatars named by class ID, each
  dressed only in Roblox marketplace items through a `HumanoidDescription`. At the owner's request there is no
  custom geometry; two earlier custom-built Pride versions were dropped and kept in backups. 9 to 11 parts each.
  - Wrath was redone once: the welding mask hid the face and read as a mechanic. It is now an angry 3D face, buzz
    cut, red torn leather jacket, heavy chain and spiked shoulder pads.
- **Security:** all 41 items are in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md) as STATIC ASSET. The walk
  of all 515 descendants found 0 scripts and 0 PackageLinks. Roblox's default `Animate` from the rig builder was
  removed. Deviation: the candidates were not held in `AssetReview`, and Play was run while choosing them; the full
  inspection was done on the saved models afterwards.
- **Config:** `ReplicatedStorage.UIAssets.ClassPreviewConfig` (new) has the framing, the fade, a 30 fps idle cap, and
  each Sin's pose and idle sine waves on the R6 joints. There are no animation uploads.
- **`LobbyClient.RoleScreen`:**
  - `render` ends with `showPreview(selected)`. A Sin goes into a WorldModel in `Left.Avatar`, framed at one fixed
    height so all seven share a scale.
  - The avatar fallback is unchanged. Every change fades in.
  - One throttled `RenderStepped` drives the idle; it is disconnected on change and on close.
  - The WorldModel and Camera are created once at runtime, because a Camera saved in the GUI never reaches the
    client.
  - The models are preloaded on start.
  - `RoleCaption` follows the preview ("PRIDE  LV 1" / "WRATH  LOCKED"), never WEARING for a preview.
- **Tested in Play:**
  - All 11 cards by mouse; tab switching both ways; 10 fast clicks (one model, one camera afterwards); 3
    close/reopen cycles (nothing left over).
  - Opening while wearing Pride, Wrath, Lust (screenshots) and Clerk; Enter on a focused card.
  - Device Simulator iPhone 7 (666×374): readable on the pedestal. The Gacha screen still opens. No new console
    errors.
- **Not tested:** a real gamepad (simulated ButtonA did nothing; same `Activated` path as Enter), real phones,
  several players.
- **Known:** the avatar fallback still floats a little with big hats and copies the walking pose (existing
  behaviour). With no class worn, reopening shows the last selected card, even if it is a Sin.
- **Backups:** `ServerStorage.ScriptBackups["2026-12-07_BeforeClassPreview"]`: RoleScreen, the Left frame, and the
  rejected Pride and Wrath versions.

## 2026-12-07 (Syu + Claude): customers wait like people (Mixamo clips, watching the bay, fear reactions), Mixamo walk, briefing jitter fix (Gameplay, not saved, not published)

Customers who leave their car now do things while they wait, instead of sitting frozen on a chair.

- **New clips (Adobe Mixamo, retargeted in-house).** All 26 `ServerStorage.NpcCharacters` templates have a new `Acts`
  folder with 16 Animations: Bored, Crouch, LookAround, Nod, Phone, Shrug, Talk, Texting, Scared, Terrified, WalkAlt,
  RunAlt, plus four upper-body seated versions (SitTexting, SitPhone, SitLook, SitScared). 416 uploads, all
  `Approved`. Credit and licence notes are in [CREDITS.md](CREDITS.md).
  - Acts is a separate folder on purpose: `setupAnimation` loads every child of `Animations` as a looped track.
  - Seated clips key only the spine, arms and head (the Hips pose has weight 0) at priority Action2, so the legs keep
    the Sit pose underneath.
- **`ShopSystem.CustomerWaitService` (new) + `CustomerWaitConfig` (new, all tuning).** `CustomerService.waitAgain`
  calls `Begin`; `callBack` and `Remove` call `Stop`.
  - Seated: plays SitTexting / SitPhone / SitLook now and then.
  - Watching: sometimes (40 %, 30 s cooldown) stands up, walks to a free spot beside their car in its bay, faces the
    nearest player (or the car), and cycles Bored / LookAround / Crouch / Texting / Phone / Shrug, plus Nod and Talk
    when a player is close. Then walks back to the same chair. The spot is raycast to the floor and rejected if it
    is blocked or a player stands there.
  - Fear: listens to `AnomalyDirector.OnEvent`. Threat events make customers within 70 studs stand up and play
    Terrified; Audio, Environmental and Workshop events play Scared (SitScared while seated). CCTV-only events are
    ignored, and so is the customer who is the anomaly.
  - Skips customers marked `Still` (A4) and tutorial customers. Reloads the clips when A3 swaps the `Look`.
  - `CustomerService.sitDown` was split into `walkToSeat` / `seatOn`; new `returnToSeat`; `standUp(c, true)` keeps the
    chair reserved.
- **Track loading.** Some first loads of a new animation never load (Length stays 0). The service loads the clips when
  the customer sits down. On every loop pass, and before and after each play, it reloads any clip still at Length 0
  three seconds after its last load, so a fear clip is ready before it is needed.
- **Fixed: the waiting customer ignored world anomalies.** Idle events carry the current job's customer in
  `Context.Customer`, so the "skip the anomaly's own customer" rule skipped exactly the customer who was waiting. A
  customer now counts as the source only when the anomaly `Requires.Customer`.
- **Mixamo walk for every civilian.** All 26 civilian templates and the intro `VanOwner` now walk with the Mixamo
  walk (`Animations.Walk` = their `Acts.WalkAlt`). Each template's `WalkReference` was re-measured from the clip
  (4.63 to 5.65). Run is still the pack run. Sheriffs, monsters and killers are unchanged.
  - `CustomerConfig.WALK_PACE` went from 2.6 to 1.25. With the old pace every civilian would hit the 8 studs/s cap and
    play the walk at about 1.5x. Walk speeds now land at 6.5 to 7.1, close to before. Staff use `STAFF_WALK_PACE` and
    are unaffected.
  - Tested in Play: a customer walked at 6.6 studs/s with the clip at 1.22x, so the feet match the ground.
  - Backups: `ServerStorage.ScriptBackups["2026-12-07_BeforeMixamoWalk"]` (old Walk animations with their old
    WalkReference, and CustomerConfig).
- **Briefing notes jitter fixed.** `ShopClient.UIFit` bounced between two scales (0.786 and 0.821) because the text
  re-wrapped at each size. It now ignores changes within a hysteresis band and refuses to return to the scale it just
  left when only the content changed. This is used by all 8 fitted panels; tested: the briefing settles in one step.
- **Tested in Play:**
  - A customer sat, rose about 36 s later, walked beside the Bay 1 car, played Shrug, Phone, LookAround, Bored and
    Texting while facing the player, then went back to the chair and repeated.
  - Seated SitTexting, SitLook and SitPhone played in the real flow; on the client the legs stay seated while the
    arms animate (screenshot).
  - No script errors.
- **Fear reactions tested in Play** (events forced through `AnomalyDirector.Force` from a temporary Script):
  PowerFailure made a seated customer play SitScared and go back to texting. DeadFeed (Threat, 47 studs away) made
  them stand, play Terrified and sit back down. FalseAlarm (78 studs) and MovingTool (34 studs) were out of range and
  correctly got no reaction.
- **Not tested:** calling a customer back while they are watching at the bay (the harness could not trigger that
  prompt; `Stop` runs first in `callBack`).
- **Backups:** `ServerStorage.ScriptBackups["2026-12-07_BeforeWaitBehaviour"]`.

## 2026-12-07 (Aizu + Claude): Seven Deadly Sins, Phase 4: class collection UI (Lobby + contract text; Lobby saved as v248, Gameplay as v473, not published)

- **Collection row:** `RoleScreen.Content.Right.Grid` is now a horizontal ScrollingFrame (510 × 216, gap 11,
  gacha-style 4 px scrollbar), so all 7 Sins fit in one scroll row.
  - The 4 shop cards still fit without scrolling.
  - It opens scrolled to the worn class; gamepad selection scrolls on its own.
- **Rarity and ownership:**
  - Sin rings use the gacha rarity colours (`CardTemplate` attributes copied from the reel card), dimmed when
    locked.
  - The detail line shows rarity + level ("LEGENDARY  LV 4"); that label was widened to 256 px.
- **Text:** shorter perk lines for Envy / Gluttony / Pride / Greed / Wrath. `ClassConfig` is 52894d18 in both
  places.
- **Tested in a Lobby playtest:**
  - all 7 cards, scrolling, the gamepad scroll;
  - the shop tab, with no scroll;
  - every Sin line measured at LV 10;
  - a real x10 pull's results screen.
  - Details in [SEVEN_SINS_CLASS_HANDOFF.md](SEVEN_SINS_CLASS_HANDOFF.md).
- **Open:**
  - Sin emblems (need art);
  - multiplayer;
  - a real phone;
  - Envy with a real teammate;
  - a full shift.
- **Both places must be saved and published together.**

## 2026-12-07 (Aizu + Claude): Seven Deadly Sins, Phase 3: gameplay perks (Lobby + Gameplay, saved with Phase 4, not published)

- **Greed:** a capped bonus for each correct quarantine: 10 + 1/level per Greed player, at most 50 per Night Shift
  and 150 per Endless Night (`CoinPickupService`).
- **Gluttony:** a 4th supply slot while worn.
  - Shared contract: `ItemConfig.LoadoutSize`, `MAX_LOADOUT`, key 8; `PlayerDataService.fitLoadout` on every class
    change.
  - Lobby screens: `SupplyScreen` (panel 256 px), `SupplyCounter`, the van-panel line.
  - In the shift: the `ItemController` hotbar.
- **Envy:** a teammate's finished repair gives a 45 s Echo charge. It shortens the next repair hold by 3 %
  (+0.2 %/level) and is spent only when that hold succeeds.
- **Wrath:** the Lurker's chase loop triggers `ItemService.Hunted`: +8 % speed for 3 s, once per event, 75 s
  cooldown.
- **Speed boosts:** they now share one helper; the strongest wins (no stacking with the Energy Drink).
- **Bug fixed:** a boost could leave the player boosted, because the exact `==` speed check never matched after a
  boost (`WalkSpeed` is stored at lower precision). This also fixes the Energy Drink.
- **Contract:** identical in both places (`ItemConfig` bde19388, `PlayerDataService` 95736ba6).
- **Tested in Studio playtests** (numbers in [SEVEN_SINS_CLASS_HANDOFF.md](SEVEN_SINS_CLASS_HANDOFF.md)):
  - Greed caps at LV 1 and LV 10;
  - Gluttony in the hotbar, key 8, class switch, server refusals, Lobby screen;
  - Envy hold scaling and expiry;
  - Wrath direct, with the drink, and on a real Lurker chase and grab;
  - Sloth;
  - a real x10 Lobby pull and the odds rows.
- **Not tested:** Envy with a real teammate, two or more players, a full shift, phone, gamepad.

## 2026-12-07 (Aizu + Claude): Seven Deadly Sins, Phases 1–2: class data and gacha pool (Lobby + Gameplay, saved with Phase 4, not published)

- **`ClassConfig`** (identical in both places, hash 9ae89838):
  - new Envy (Rare), Gluttony (Epic), Wrath (Legendary);
  - Inspector moved to Legendary;
  - display names now the Sins: Sloth / Lust / Pride / Greed for NightOwl / Medium / Inspector / Regular. The
    internal IDs are unchanged, so ownership and XP carry over.
  - Greed tips cut to 10 % + 1 %/level, and its double anomaly coins removed (the capped bonus comes in Phase 3);
  - new `Perk` tables and the helpers `Perk` / `ExtraSlots`.
- **`GachaConfig`** (identical, hash 7c10c320): Rare Sloth 3 / Envy 3, Epic Lust 2 / Gluttony 2, Legendary
  Pride / Greed / Wrath 1 each. Rates, costs, pity and products unchanged.
- **Tested:**
  - profile cleanup on legacy and bad data;
  - 100,000-pull simulation (all within 2.21 standard errors);
  - new and duplicate rewards for all 7 Sins through the real server code;
  - pity.
  - Details in [SEVEN_SINS_CLASS_HANDOFF.md](SEVEN_SINS_CLASS_HANDOFF.md).
- **Do not publish yet:** the new Sins have no gameplay effect until Phase 3, and the Lobby collection overflows
  until Phase 4.

## 2026-12-07 (Aizu + Claude): Seven Deadly Sins class rework, Phase 0 audit (Gameplay read only, no change)

- Audited the class, gacha, loadout and perk code in the Gameplay place.
- Results, odds today, contract hashes and risks: [SEVEN_SINS_CLASS_HANDOFF.md](SEVEN_SINS_CLASS_HANDOFF.md).
- **Not done:** the Lobby side (RoleScreen, GachaScreen, Lobby contract hashes). The Lobby was not open.

## 2026-12-05 (Aizu + Claude): sound for the supply counter and the Lobby UI (Lobby, saved as version 241, not published)

- **Counter:**
  - shutter roll up / roll down + metal slam;
  - a whoosh on every camera move, typewriter ticks while the keeper's line types;
  - cash register + coins on a buy, a box grab on TAKE, a thunk when refused.
- **Lobby UI:**
  - hover tick + typewriter click on every paint button, a whoosh when a paint panel opens;
  - gacha: reel ticks, then a reveal thunk (metal clang for Epic / Legendary), and a thunk when a pull is
    unaffordable.
- **Where:**
  - new `ReplicatedStorage.UISound` + `UISoundConfig`, started in `LobbyClient`;
  - clips in `SoundService.UISounds` (SoundGroup `Interface`) and on `Workspace.SupplyBoard.Shutter`;
  - names and timings in `SupplyCounterConfig.SOUNDS` / `DOOR_SOUND_FADE` / `SLAM_AT` / `TYPE_EVERY` /
    `COINS_DELAY`;
  - `GachaScreen` reel ticker.
  - Tag `UISound` added to the RoleScreen tabs and the PromptHud prompt.
  - `PaintUI` is untouched (byte-identical with Gameplay).
  - Details in [SUPPLY_COUNTER_HANDOFF.md](SUPPLY_COUNTER_HANDOFF.md), "Sound".
  - IDs in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md).
  - Backup `ServerStorage.ScriptBackups.2026-12-05_BeforeSounds`.
- **Tested (Studio playtest, `Sound.Played` logged):**
  - walk-in: shutter open + whoosh + typing;
  - SHOP: hover, click, whoosh; BUY with 0 coins: click + deny;
  - a landed buy: register, then coins 0.15 s later;
  - INVENTORY loadout change: take;
  - LEAVE: whoosh, then shutter close, then slam 0.3 s later;
  - gacha result (Epic): panel whoosh, reel ticks during the spin, rare reveal.
  - No script errors.
  - The landed buy and loadout were triggered by setting the attributes locally. The profile doesn't load in
    Studio this session (API access off), so the server refused real purchases.
- **Not tested:** how it sounds to a person (levels set from measured peaks only), phones, a live server
  (garage-door clips are community uploads), several players at once.

## 2026-12-05 (Aizu + Claude): supply keeper animations published (Lobby, saved as version 239, not published)

- The owner published the 5 R6 clips. Their IDs are now in `SupplyCounterConfig.ANIMATIONS`:
  - Idle 119331731900564
  - Greet 84753255834569
  - Talk 95446685202220
  - Point 123855595710857
  - Bye 87374234188843
- `ServerStorage.RBX_ANIMSAVES.SupplyKeeper` holds the editor-loadable copies (merged into the entry the Animation
  Editor made itself).
- **Tested (Studio playtest):** every clip loaded from its asset ID with the expected length. Idle 4.0 s loops,
  Greet 1.8 s, Talk 3.2 s loops, Point 1.6 s, Bye 1.4 s. Each played at its step: idle, walk-in, menu, SHOP, LEAVE.
  No load errors.
- **Not tested:** a live server.

## 2026-12-05 (Aizu + Claude): supply counter transitions made smooth (Lobby, saved as version 236, not published)

- **What changed:** the hard camera cut is gone.
  - The camera now flies in from the player's view while the shutter rises.
  - SHOP / INVENTORY / BACK glide between two framings while the panel slides in or out.
  - LEAVE flies back to the player's exact view while the shutter rolls down.
  - The menu buttons rise in with a stagger, and the keeper's line types itself out.
  - There is a slight handheld sway, and the player's own character fades out when the camera passes close.
- **Where:**
  - `LobbyClient.SupplyCounter` was rewritten: a render-step camera driver plus UI motion, and input is locked
    while a transition runs.
  - `SupplyCounterConfig` gained `ENTER_CAMERA`, `LEAVE_CAMERA`, `MENU_*`, `PANEL_*`, `TYPE_RATE`, `SWAY_*` and
    `HIDE_*`.
  - The `PaintPanel` tag was removed from `CounterScreen.Content` and `.Panel`.
  - The previous controller and config are backed up as `SupplyCounter_v1` / `SupplyCounterConfig_v1` in
    `ServerStorage.ScriptBackups.2026-12-05_BeforeSupplyCounter`.
- **Tested (Studio playtest, camera and UI sampled every frame):**
  - entry, SHOP, BACK, LEAVE;
  - respawn in the middle of the entry flight;
  - the player's head fully hidden at the counter.
- **Found:** the MCP `execute_luau` also resets the camera to `Custom` (the console says so). It does not affect the
  game.
- **Not tested:** phone frame rate, gamepad, two players at once. Saved as Lobby version 236.

## 2026-12-05 (Aizu + Claude): Lobby supply booth as a walk-up shop with an R6 shopkeeper (Lobby, saved as version 234, not published)

- **What:** walking onto the supply booth zone (or E, "Enter Shop") freezes the player and rolls the new shutter up.
  The keeper waves, and the camera cuts to a close-up with SHOP / LEAVE / INVENTORY.
  - SHOP moves the camera and shows the item list with BUY.
  - INVENTORY shows owned items with TAKE / TAKEN.
  - LEAVE waves goodbye, gives the camera back and closes the shutter.
  - Handoff: [SUPPLY_COUNTER_HANDOFF.md](SUPPLY_COUNTER_HANDOFF.md).
- **Changed:**
  - `Workspace.SupplyBoard`: the `SupplyKeeper` is now R6, plus new `Shutter` and `CounterCameras`.
  - New `ReplicatedStorage.SupplyCounter` (`SupplyCounterConfig`, 5 R6 `Keyframes`).
  - New `StarterGui.CounterScreen`, cloned from `SupplyScreen` pieces.
  - New `LobbyClient.SupplyCounter`. `LobbyClient` now starts it instead of `bindBoard` for the supply board.
  - `ItemConfig` and the server are unchanged.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-05_BeforeSupplyCounter`.
- **Owner action for live servers:** publish the 5 clips from the Animation Editor and fill
  `SupplyCounterConfig.ANIMATIONS`. Until then they only play in Studio.
- **Tested (Studio playtest):**
  - walk-in, door, close-up;
  - SHOP: buying took 1000 test coins to 770, with the status line and owned counts;
  - INVENTORY: TAKE / TAKEN;
  - BACK, LEAVE (camera, HUD, controls, shutter);
  - E re-entry;
  - respawn at the counter.
- **Found while testing:** the MCP `screen_capture` tool switches the camera back to Custom, so close-up
  screenshots look wrong although the game is right (see the handoff).
- **Not tested:** phone, gamepad, two players at once, live animation IDs. The shelves are empty and the keeper
  has no clothing yet (that needs Toolbox assets through the security gate).

## 2026-12-05 (Aizu + Claude): First Night Orientation: Lobby profile scripts mirrored, both places saved (not published)

- Copied the `Tutorial` profile additions into the Lobby's `ReplicatedStorage.PlayerData.PlayerDataConfig` and
  `ServerScriptService.PlayerData.PlayerDataService`.
  - Before the change the Lobby copies matched the old Gameplay hashes (`0eaa31c3` / `47289689`), so the change was
    only the tutorial additions.
  - Both places now hash to `d129e0ec` / `c537139d`.
  - Backup: Lobby `ServerStorage.ScriptBackups.2026-12-05_BeforeTutorialMirror`.
- **Tested** (Lobby playtest, ProfileStore in mock mode):
  - the profile loaded and `TutorialVersion = 0` was set;
  - `DataDebug` "Tutorial" returned the new table, and "SetTutorial" with version 1 set the attribute to 1 (reset to 0
    afterwards);
  - only the usual Studio API-access warnings in the output.
- **Saved** on 2026-12-05 (Team Create, not published): Gameplay version 467, Lobby version 227. These saves
  include everything open in each place, including earlier unsaved work (the orientation phases and the ghost
  templates in Gameplay).
- **Not tested:** a real Lobby → Gameplay teleport with saved data.

## 2026-12-04 (Syu + Claude): 15 folklore ghost NPC templates from Sketchfab (Gameplay, inert templates, not saved, not published)

`ServerStorage.GhostCharacters` now holds 15 ghost templates. They are **inert**: nothing spawns them yet, and no
gameplay system reads the folder. They live apart from `NpcCharacters` on purpose, because
`ShopSystem.CustomerConfig` picks customers from `NpcCharacters` and a ghost there could turn up as a customer.

- **Ghosts:**
  - Indonesian: Kuntilanak, KuntilanakMerah, KuntilanakPale, WeweGombel, Rangda, Genderuwo, Tuyul, Pocong,
    PocongGrey, PocongStained.
  - Other Southeast Asian and Chinese: Jiangshi, WhiteLady (Philippines), Tikbalang (Philippines), Manananggal
    (Philippines), Krasue (Thailand).
  - Sources and licences are listed in [CREDITS.md](CREDITS.md). Every model also carries its credit in the
    `Source` attribute.
- **Template shape** is the same as `NpcCharacters`, so existing NPC code can drive a ghost:
  - one skinned MeshPart `Body` with a single 1024 texture (15k triangles or fewer);
  - `HumanoidRootPart` 2.5 × 2.5 × 1.25, Humanoid (HipHeight 2.5) with an Animator;
  - invisible proxies `Head`, `UpperTorso` and `LeftHand`, welded to the root;
  - an `Animations` folder with Idle, Walk, Run, Jumpscare and Hit;
  - attributes `Character`, `Role = "Ghost"`, `Mode`, `FloatStuds` and `Source`.
- **Modes:**
  - `humanoid` (10 ghosts) reuses the Monster_07 clips, retargeted onto each ghost.
  - `pocong` (3) has its own hop cycle.
  - `krasue` and `manananggal` float, with their own hover clips; the manananggal's wings flap. Their root sits lower
    by `FloatStuds` (3.0 and 2.5), so the hover height comes from the clip.
- **Content cleanup:** before rigging, blood was recoloured to grime on 8 models. The Wewe Gombel got a kemben and a
  hip cloth. White Lady's low neckline was filled with dress colour, and the pink stains on her dress were
  desaturated.
- **Uploads (group 225192202):** 15 models and 75 animations, all `Approved`. The IDs are in
  `assets/sketchfab_ghosts/manifest.json` (local tool folder, not in this repo).
- **Tested in Play** (temporary floor, removed afterwards):
  - All 15 load all 5 clips. Clip lengths match the source: humanoid Walk 1.47 s, Idle 6.4 s; pocong hop 0.73 s.
  - All 15 face −Z like the other NPCs, with no T-pose.
  - Walk and a frozen Jumpscare were photographed for all 15. With the root at normal Humanoid height, Krasue and
    Manananggal hover.
  - Not tested: a ghost driven by a real Humanoid moving through the map, because no system spawns them yet.
- **Fixed on the way:**
  - Nine ghosts had been exported at 24 fps, so their clips played 25 % slow and the feet slid. Their 45 clips were
    re-timed to 30 fps and re-uploaded. The 45 old IDs are unused and listed in
    `assets/sketchfab_ghosts/superseded_anims_24fps.json`.
  - Rangda's FBX skeleton sat 90° off its mesh, so the rig was taken from the idle pose.
  - Jiangshi's textures were unlinked in the FBX. Its robe, hat and talisman now take nearest-bone weights.
- **Roblox drops bones that have no skin weight.** For example, Kuntilanak arrives with 20 bones instead of 65.
  Animations still play, because the poses for missing bones are ignored. Because of this, the builder takes facing
  from the hip bones rather than the toes.
- **IP risk (Syu chose to use them all):**
  - KuntilanakPale, WeweGombel and Rangda contain textures ripped from other games and films.
  - Krasue may come from the game *Eyes*.
  - Several are AI-generated (Meshy).
  - Check these before publishing.
- **Rebuild:** regenerate `assets/sketchfab_ghosts/ghost_builder.lua` with `tools/make_ghost_builder.py` and run it in
  Studio Edit. It replaces any model of the same name in the folder.

## 2026-12-04 (Syu + Claude): feature and anomaly test of the 7 Sketchfab cars (Gameplay, no code change, not saved, not published)

Cars: Riverside, Kiri, Fairheaven, Negotiator, Murphy, Milano, Urban. All seven are in
`ShiftConfig.VEHICLE_TEMPLATES`. Tested in Play with the real services. Nothing broke, so nothing was edited.

- **Parked in a bay** (Reserve, Rebase, SettleOnFloor, `WorkshopService.Watch`, InBay): all 7 work.
- **Flat tyre:** `SetFlat(RR)` gives IsFlat true. The tyre drops 0.55 and the body sags 0.14. Remove + FitWheel puts it
  back on the hub (within 0.05) with IsFlat false.
- **Prompts:**
  - The scanner sits 0.3 in front of the bumper on every car.
  - UnderPromptL/R sit at about ±(half width − 0.4) at the centre.
  - The Engine prompt and BatteryMount exist.
- **Battery:** `BatteryBayService.CanMount` is true on all 7. The bay model sits under the closed hood (inside the hood
  box, x −1.8).
- **Anomalies:**
  - WrongPlate: both plates change, including the tailgate plate on Milano (photographed).
  - OilLeak: the puddle sits on the floor (+0.05).
  - PassengerShadow: same root-relative spot as Saloon on every car, so no regression. The figure is hard to see
    through the glass, as on Saloon.
  - BatterySignal: 5 light parts per car.
  - BreathingTire attribute set without errors.
- **Customer:** real `CustomerService.Board` + `Arrive` (training spec) on Milano, Urban, Riverside, Kiri, Fairheaven and
  Negotiator; Murphy was already done by Aizu.
  - The driver sits on the right.
  - Getting out puts the customer on the driver side, outside the body (Milano: x 2.0 to 7.2), and they then walk
    round the front.
- **Not tested:**
  - a full shift serve with the dialogue and moving to the bay through the drive path;
  - a player doing the battery procedure by hand.
- **Driver door at the stop works (not a bug):**
  - `CarBodyService.Watch` opens `DriverDoor` when `CustomerState` becomes `CarBodyConfig.EXIT_STATE`
    (`CustomerExiting`), and ShiftService writes that state through the `StateChanged` hook.
  - My first test stubbed that hook, which is why the door looked shut.
  - Re-tested with the real hook on Milano, Urban and Saloon: the door is open about 1.5 s while the customer climbs
    out, then closes.
- **Test tip:** `require` from MCP `execute_luau` (Server) returns fresh, unstarted module copies (EconomyService
  `workshop` is nil, so `WorkshopService.Watch` errors). To use the real service state, run test code from a temporary
  Script in ServerScriptService during Play.

## 2026-12-04 (Aizu + Claude): First Night Orientation phase 9: regression pass, Night Notice button, final report (Gameplay, not published, not saved)

Details and the full acceptance and test table: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md)
"Phase 9".

- **Regression** (returning player, dead battery forced for the test and set back):
  - Shift 01 started straight away;
  - a real customer had Decline in the dialogue;
  - the battery was diagnosed and the battery procedure opened and closed;
  - a real quarantine was accepted and logged (reputation −1);
  - the report showed, then Shift 02 started with retail unlocked;
  - chores were active in the real shift.
- **During the orientation:** no chores, bags, shoppers or shift.
  - The Night Notice opens from the pause menu, and closing it changes nothing.
  - **Fixed:** its button said "START SHIFT" there; during the orientation it now says CLOSE.
- All test switches are back to normal. No script errors.
- **Still needed:**
  - real 2–4 clients, a lobby rejoin, phone and gamepad, live saving;
  - mirroring `PlayerDataConfig` and `PlayerDataService` to the Lobby (hashes in the handoff).

## 2026-12-04 (Aizu + Claude): First Night Orientation phase 8: hand-off to Endless / Night Shift, exactly once (Gameplay, not published, not saved)

Details: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md) "Phase 8". No code change.

- Tested in Play with `State.Mode = Endless`, me as a returning player and a stand-in trainee:
  - **during the orientation:** no shift, bank still 0 (`BeginRun` not run), mode still Endless;
  - **after it:** an Endless shift (level 1, 0/3 strikes), bank 250 (`BeginRun` ran then), HUD "ENDLESS NIGHT
    LV 1", no Night Notice.
  - Extra completion checks afterwards didn't start a second shift.
- No script errors. There were unrelated "asset not found" warnings for an `Apple-Logo-Png-Download` image that
  nothing in the game references.

## 2026-12-04 (Aizu + Claude): First Night Orientation phase 7: saving, resume, disconnect grace, late trainees (Gameplay, not published, not saved)

Details: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md) "Phase 7".

- **Disconnects:** a trainee who leaves keeps their place for `REJOIN_GRACE` = 90 s.
  - The crew's shared steps don't wait for them, but the real shift doesn't start before the 90 s are up.
  - If they rejoin, their milestones are reattached.
  - If the tyre holder leaves, the next trainee can take the tyre.
- **Deferred:** a trainee who comes back or joins too late to earn a missing milestone (tyre already fitted, or car
  gone) is told they'll finish next time.
  - Their progress is saved and they stop blocking. They still play that shift unfinished (known limit).
- **Resume in a new match:** saved personal milestones are restored. The shared job restarts from OPEN.
- `Gauge` now counts at any time before the repair.
- **Tested in Play** (one real player + stand-ins, grace 15 s for the test):
  - restored progress let ORDER clear without J;
  - the profile showed checkpoint `Inspect` with milestones Order, Talk;
  - a character reset mid-INSPECT recovered;
  - the holder disconnecting freed the tyre;
  - VERIFY didn't wait for the absent trainee;
  - a late return and a late join were both deferred;
  - the shift started 15.8 s after the last unfinished trainee left;
  - no errors.
- **Not tested:** a real lobby rejoin, live DataStore saving.

## 2026-12-04 (Aizu + Claude): First Night Orientation phase 6: co-op participation and tyre rotation (Gameplay, not published, not saved)

Details: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md) "Phase 6". Backup of `RepairService`
added to `ServerStorage.ScriptBackups.2026-12-04_BeforeTutorial`.

- **Every trainee does their own part:**
  - Talk: by pressing Talk, or by meeting the customer within 10 studs, which is the new GREET task. INSPECT waits
    for it.
  - Their own service order and their own tyre reading (tyres split by seat).
  - At least one part of the tyre change, then their own verify reading, CCTV and evidence drill.
- **Tyre rotation:**
  - `RepairService` reports each finished part (jack off, line up, nuts) and has `Yield(player)`.
  - `TutorialService` hands the next part to a trainee who hasn't done one yet. The worker gets "Good. Step back,
    {name} takes the next part."; the next trainee gets "Your turn on the tire."
  - A guard in `WorkshopService` refuses the tyre to anyone else, and to everyone before INSPECT is done.
  - Mentors (returning players) can't take a trainee's part, and their actions never count for a trainee.
- **Training car only:** a stopped job resumes at the nut stage on the next nut. Real shifts are unchanged.
- Early finishers see "Waiting for the rest of the crew"; the shift starts when nobody present is unfinished.
- Tested in Play with one real player plus a Studio-only stand-in trainee (`TutorialDebug Ghost/GhostMark/GhostLeave`):
  - two trainees: the group waits, the tyre is handed over, the second trainee is blocked, it resumes after the
    other leaves, it resumes at the nuts;
  - early finisher waits, shift starts on leave;
  - mixed party: the mentor gets nothing counted and is refused the tyre.
  - No errors.
- **Not tested:** real 2–4 client sessions (the Studio tools can't start a second client).

## 2026-12-04 (Aizu + Claude): First Night Orientation, phases 0–5: mandatory tutorial gate, training flat-tyre job, CCTV demo, evidence drill (Gameplay, not published, not saved)

Details: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md). Backup:
`ServerStorage.ScriptBackups.2026-12-04_BeforeTutorial`.

- **Profile:** a `Tutorial` table was added to `PlayerDataConfig.TEMPLATE`.
  - Fields: `CompletedVersion`, `LastCompletedAt`, `ProgressVersion`, `Checkpoint`, `Milestones`.
  - `PlayerDataService` gets `Tutorial`, `SaveTutorialProgress`, `CompleteTutorial` and the attribute
    `TutorialVersion`.
  - Old profiles load with `CompletedVersion = 0` and everything else unchanged.
  - **Lobby copy not mirrored yet** (the place wasn't open). New hashes: config `d129e0ec`, service `c537139d`.
- **Shift gate:** new `ShopSystem.TutorialService` + `TutorialHooks` + `Shop.TutorialConfig`.
  - `ShopServer` now calls `TutorialService.Start(ShiftService.Start)` instead of starting the shift on the first
    spawn.
  - After the intro and once all profiles have loaded:
    - returning players start Shift 01 at once;
    - anyone with `CompletedVersion < 1` gets the orientation first.
  - `ENABLED = false` brings back the old start.
- **Training job through the real code:**
  - `ShiftService.serve` split into `serveCar`, plus `TrainingSpec` and `ServeTraining`.
  - The job: Estate, flat FL, fixed complaint, order No. 0000.
  - No pay, log, coins, reputation, Director, tyre stock, staff mechanic or trash bag.
  - No Decline in the dialogue; QUARANTINE refused on the training car.
- **Steps:** OPEN → WAIT → TALK → ORDER → INSPECT (4 tyres + scanner) → REPAIR (FIT THE WHEEL) → VERIFY → CALL →
  DECIDE (Release) → OBSERVE → QUARANTINE → FINISH.
  - Per-player milestones are recorded only from server events.
  - The one-word objective comes from `ObjectiveState`; the HUD shows ORIENTATION.
- **CCTV demo:** `AnomalyDirector.Stage/Unstage` put a figure on CAM 03 only, on the client only. It has no Director
  record.
- **Evidence drill:** new `StarterGui.OrientationUI` (Evidence + Card), built from the procedure card, and a client
  `TutorialController`.
  - Shows JRX-204 vs JRX-240; the right answer is QUARANTINE.
  - A wrong answer shows one hint and lets you retry.
- **Night Notice:** auto-opens only when the shift starts without an orientation. It is still in the pause menu.
- **Tested solo in Play, two full runs** (mock ProfileStore; tyre change driven by the real `RepairAction`
  reports):
  - new player → orientation → `CompletedVersion = 1` → Night Shift 01 started once with real customers;
  - returning player → Shift 01 straight after the intro, with the Night Notice;
  - bank and tyre stock unchanged; no shift, log or Director seed during the orientation;
  - no errors.
- **Fixed during the runs:**
  - a trash bag from the training car;
  - the decision panel staying shut after the refused QUARANTINE;
  - plate readability, card position, button z-order.
- **Not done yet:**
  - co-op (only one player can do the tyre change and press Talk, so 2+ trainees would wait forever);
  - a rejoin test;
  - an Endless play-through;
  - live persistence;
  - phone and gamepad;
  - Lobby mirror.

## 2026-12-04 (Syu + Claude): four more Sketchfab cars: Negotiator, Murphy, Milano, Urban (Gameplay, saved as version 450, not published)

- **Source:** four more CC BY 4.0 models by Daniel Zhabotinsky (credit lines in [CREDITS.md](CREDITS.md)), badges
  deleted the same way as the first three.
- **Pipeline changes (`assets/vehicles/`):**
  - `sketchfab_prep_car.py`:
    - `hood_cut` / `trunk_cut` cut a panel out of a body mesh by box + face normal (Urban has no separate hood or
      tailgate mesh);
    - `trunk_islands` moves whole mesh islands inside a box to the trunk (Milano's tailgate pieces);
    - a car can list only `Front` doors (Milano is a 3-door hatch);
    - the front-of-car check now uses the FL wheel, not the hood.
  - `sketchfab_build.lua`: skips doors a car does not have; `Body_Wheel` parts (Murphy's brake calipers) get the
    rim look.
  - New helpers:
    - `sketchfab_verify.py` renders the export with every panel coloured and pulled open, to check the cuts;
    - `sketchfab_profile.py` raycasts the roof line into `TopSupport` blocks (it replaces the lost generator,
      matched against the Riverside profile);
    - `sketchfab_inspect.py` / `sketchfab_islands.py` render grids and list mesh islands for picking cut lines.
- **Uploaded to group 225192202:**

  | Car | Mesh |
  |---|---|
  | Negotiator | 105074723114089 |
  | Murphy | 104927468588687 |
  | Milano | 119838437203400 |
  | Urban | 115979703476864 |

- **In Studio:**
  - `ServerStorage.VehicleTemplates`:
    - `Negotiator`, `Murphy`, `Milano`, `Urban` and their `*Physics` variants;
    - `TopSupport` blocks: 8 / 8 / 5 / 4.
  - `RepairAssets.Wheels`: spare sets for all four.
  - **Registered:**
    - `ShiftConfig.VEHICLE_TEMPLATES` (10 cars now);
    - `VehicleConfig.PHYSICS_TEMPLATES`;
    - `PhysicsVehicleConfig.PROFILES`:

      | Car | Drive | SpringSag | TopSpeed |
      |---|---|---|---|
      | Negotiator | RWD | 0.6 | 38 |
      | Murphy | FWD | 0.55 | 40 |
      | Milano | FWD | 0.5 | 40 |
      | Urban | FWD | 0.6 | 38 |

    - `NightShared` SCALE.CURB: 1700 / 1350 / 1050 / 1300.
  - Backup: `ServerStorage.ScriptBackups.2026-12-04_BeforeSketchfabBatch2`.
  - `CarImport` was deleted again.
- **Tested in Play (same server steps as the first batch):** all four ran these steps.
  - Arrival: 7.8–7.9 s, 0.19 off, upright, no fallback.
  - Into Bay1/Bay2: 23–33 s, 0.20 off, then settled.
  - Every panel each car has opened: Milano hood, tailgate and 2 doors; the others hood, trunk and 4 doors.
  - The RR wheel was refitted (≤0.04 from the hub).
  - No new console errors.
- **Not tested:** same list as the first batch (full shift with a customer, player door clicks, flat tyre, battery,
  scanner, anomalies).
- **Known limits:**
  - Milano is the widest car (10.45 studs incl. mirrors), because every car is scaled to the same tyre. It fits
    the bay.
  - Milano / Urban: the rear plate rides on the tailgate.
  - Murphy: a small strip of fender comes with the front door when it opens.

## 2026-12-03 (Syu + Claude): three new customer cars from Sketchfab: Riverside, Kiri, Fairheaven (Gameplay, not published, not saved)

- **Source:** three free CC BY 4.0 models by Daniel Zhabotinsky. Credit is required before publishing, see
  [CREDITS.md](CREDITS.md). Brand badges were deleted, and the plate texture (US state names) was dropped.
- **Pipeline (local, in the project's `assets/vehicles/`):**
  - `sketchfab_prep_car.py` runs Blender headless. It removes the badges, cuts the doors, hood and trunk into
    their own panels, splits the wheels into Tire/Rim, scales the cars so the tyre is 3 studs, and exports an FBX.
  - The FBXs were uploaded to group 225192202: meshes 119885072805510, 91941772342929 and 123839725025114.
  - `sketchfab_build.lua` builds a template in the Saloon layout.
    - Root attachments (hubs, jacks, contacts, prompts, scan, battery mount, under prompts) are mapped from Saloon.
    - Hinge + `HingeMotor` on the hood, trunk and 4 doors, with `DoorClick` / `DoorClickTarget` / `PanelPrompt`.
    - `Paint` parts, `LightGroup` lights (Head / Tail / Reverse), plates with `PlateGui`, the driver seat and the
      ground shadow.
  - `sketchfab_physics.lua` builds the physics variant, using the same steps as `physics_convert.lua` plus a
    `TopSupport` folder that follows each roof line.
- **In Studio:**
  - `ServerStorage.VehicleTemplates`: `Riverside`, `Kiri`, `Fairheaven`, `RiversidePhysics`, `KiriPhysics` and
    `FairheavenPhysics`.
  - `ReplicatedStorage.Shop.RepairAssets.Wheels`: `Riverside`, `Kiri` and `Fairheaven` spare sets.
  - **Registered:**
    - `ShiftConfig.VEHICLE_TEMPLATES` (6 cars now, so AnomalyCatalog picks them too);
    - `VehicleConfig.PHYSICS_TEMPLATES`;
    - `PhysicsVehicleConfig.PROFILES`: Riverside RWD, Kiri FWD, Fairheaven RWD, all WheelRadius 1.5;
    - `NightShared` SCALE.CURB: 1450 / 1300 / 1600.
  - Backup: `ServerStorage.ScriptBackups.2026-12-03_BeforeSketchfabCars`.
  - The `ServerStorage.CarImport` staging folder was deleted.
- **Tested in Play (server calls, the same steps as `ShiftService.serve` / `moveToBay`):** all three ran these
  steps.
  - They spawned painted, with the plate text set.
  - Each drove the physics arrival path to the stop: 7.8–9.2 s, 0.19 studs off, upright, no fallback.
  - Each backed into its own bay (Bay1/2/3): 23–36 s, 0.20 off, then settled on the floor.
  - Hood, trunk and all 4 doors opened through `CarBodyService.SetOpen`.
  - A wheel was removed and refitted with `FitWheel` (0.01 studs from the hub).
  - No new console errors.
- **Not tested:**
  - A full shift with a real customer: the customer walking out of the driver door, and the cashier.
  - Clicking doors as a player.
  - The flat-tyre path (`SetFlat` on the non-physics template).
  - Battery fitting.
  - The scanner / underbody prompts.
  - Anomalies on these cars.
- **Known limits:**
  - Fairheaven has no modelled engine bay (flat panel under the hood).
  - Headlights are one mesh per car, so both glow together.

## 2026-12-03 (Syu + Claude): trash bag uses a Creator Store model (Gameplay, not published, not saved)

- **`ServerStorage.TrashBag`** is now the free "Garbage Bag" mesh [107197703837401](https://create.roblox.com/store/asset/107197703837401)
  instead of the primitive sphere-and-knot, which looked like a bomb.
  - The mesh part is renamed `Bag` (PrimaryPart), dark grey 2B2B29, anchored, no collide, box collision.
  - It keeps our `Grip` attachment (top of the bag) and the `PickPrompt` attachment with its prompt.
  - The store mesh's `PivotOffset` was reset; without that the bag floated 0.9 studs.
- The repair junk bag (`HorrorService`) and the used-absorbent bag (`MaintenanceService`) both clone it. Neither
  depends on the old shape.
- **Tested in Play:** spawned with the same floor math (bottom 0.04 on a 0.04 floor), carried with
  `HorrorService.CarryItem` (objective switched to THROW IT OUT, bag top at the hand). No new console errors.
  - **Not tested:** throwing it in the bin and the absorbent bag. Carrying wasn't seen from a third-person view, because
    the Play camera ignored the capture angle.
- **Security gate:** two other candidates were rejected; one hid a Studio-only script that opens a fake
  "procedure / code sample" window. See [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), section "Trash bag".
  Backup: `ServerStorage.ScriptBackups.2026-12-03_BeforeBagModel`.

## 2026-12-03 (Aizu + Claude): first-person camera at each avatar's own eye height, jump off (Gameplay, not published, not saved)

Details: [FIRST_PERSON_CAMERA_HANDOFF.md](FIRST_PERSON_CAMERA_HANDOFF.md). Backup:
`ServerStorage.ScriptBackups.2026-12-03_BeforeFirstPerson`.

- **The Gameplay place is first person.**
  - `StarterPlayer.CameraMode = LockFirstPerson`.
  - New `ShopClient.FirstPersonCameraController` with `ShopClientConfig.FIRST_PERSON`.
  - Roblox's camera still does all looking. The controller only sets `Humanoid.CameraOffset` from one render step.
  - The Lobby place is unchanged.
- **Eye height comes from the avatar's own head.**
  - It walks the rest-pose joints from the head to the root (Motor6D and AnimationConstraint).
  - The height above the feet is smoothed, so scale changes ease in instead of snapping.
  - Taller avatars see from higher up. The pitch is never touched.
- **Motion, only in normal play:**
  - walk bob (±0.05, sway 0.025);
  - run bob above walk speed (±0.08);
  - idle breathing;
  - a small landing dip.
  - All of it is off in Scriptable close-ups, build mode, while seated and when dead.
- **Hand-off.**
  - When a close-up sets Scriptable, the controller frees the locked mouse, so drag minigames still work.
  - Build mode calls `FirstPersonCameraController.Hold("Build")` and gets third person, zoom 10–40.
  - Holding Alt shows a Modal button (`StarterGui.FirstPersonUI.Cursor`) to free the cursor for HUD clicks.
- **Jump disabled** on the client (`DISABLE_JUMP`).
- **Tested solo in Play:**
  - spawn, eye height at scale 1 / 1.35 / 0.8, the smooth transition;
  - walk and run bob, standing still, jump blocked, landing;
  - laptop → CCTV → back to first person (FOV, mouse lock, hidden head restored);
  - build mode in and out, respawn; no errors in Output.
- **Battery job run** (dead battery forced with `ShiftConfig.FORCE_FAULT` for the test, set back to `nil`):
  - Talking to the real customer stays first person, and the reply buttons free the cursor.
  - The scanner works once you look down at its prompt.
  - Step 01's close-up took the camera (FOV 46, cursor free, no body in the shot). Clicking and turning the nut
    worked.
  - Backspace returned first person cleanly, twice.
  - A later run finished the whole job (steps 01–05, car `Repaired`) in first person:
    - every step kept the close-up camera with the cursor free;
    - stopping and resuming mid-run worked;
    - first person came back on its own at the end;
    - no errors.
  - The fault was forced for the test only and is back to `nil`.
- **Fix: the scanner prompt is no longer hidden during the guided tyre checks.**
  - `ShopClientConfig.GUIDE.PROMPT_FOCUS.ALWAYS` gets `Scan`.
  - Before, a battery car couldn't be scanned until all four tyres were checked.
- **Unexplained, once:** in step 02 the server ignored the turns while the client showed the wrench seated. Backspace
  and E cleared it, and it didn't repeat.
- **Not tested:**
  - wheel repair, cleaning, face scare;
  - phone, gamepad, R6, two players;
  - Alt freeing the real cursor, and how the bob feels by hand.

## 2026-12-03 (Syu + Claude): playtest batch: shared Decide, trash after the car leaves, objective hints, drip clipping, jumpscare glitch, blackout flashlight, hub caps, battery clamp (Gameplay, not published, not saved)

Backups: `ServerStorage.ScriptBackups.2026-12-03_BeforeIntroPose`, `_BeforeSharedDecide`, `_BeforeFlashlight`,
`_BeforeClampRelease`.

- **Intro pose and radio timing** (asked: players sit in the work pose in the intro van, like in the lobby car; the
  radio bulletin only after the screen transition):
  - `ArrivalService` sets the player attribute `IntroPose` (`ArrivalConfig.POSE_ATTRIBUTE`) from the seat's `Pose`
    attribute instead of playing tracks on the server.
  - `ArrivalController` plays Fix/Crouch looped from a random start while the player is seated and the attribute is
    set (`ArrivalConfig.POSE_FADE`).
  - `NightSignService.onShift` waits for `IntroPhase` (timeout `NightShared.BULLETIN_WAIT` = 60) before the bulletin
    delay.
- **Everyone can answer the customer's DECIDE**, not only the player the panel opened for:
  - `DecisionService.Handoff(orderId, player)` moves the open decision to the player who pressed the prompt.
  - `CustomerService.offerDecision` / `endDecision` enable the customer prompt ("Decide", `ShiftShared` Prompts)
    while a decision is pending. TalkPrompt reach is now 12 studs with no line-of-sight check, so it works across the
    counter window.
  - Tested solo (handoff to the same player re-opens the panel; Later resolves). **Two players not tested.**
- **Repair junk is thrown out after the car is done:**
  - `HorrorService.watchCar` records the bag spot when `Repaired` is set and spawns the bag only when the car leaves
    (or is destroyed), once. Bags go in the preplaced `Workspace.TrashBags`.
  - Objective "TAKE OUT THE TRASH" highlights the bag, then "THROW IT OUT" highlights the bins.
  - Tested in Play: 0 bags before Leaving, 1 after, no duplicate on Destroying; the bag and bin steps highlight and clear.
- **Restock, trash and floor cleaning now have objectives with hints and highlights** (`ObjectiveState`, wording in
  `ShiftShared` ObjectiveWords/ObjectiveHints/ObjectiveTools): RESTOCK (nearest low shelf with backroom stock), CLEAN
  (fetch the broom/oil kit from the cleaning rack first), SWEEP THE FLOOR, CLEAN THE OIL SPILL, PICK UP THE RUBBISH.
  Tested: RESTOCK on Decor.D1, CLEAN on the rack without a broom, SWEEP on Sweep1 with one. The rack prompt itself
  could not be pressed through MCP, so the broom was given by attribute.
- **Green monster stuck in a shelf (ceiling drip):** `AnomalyCatalog` CeilingDrip now tries the spots in
  `NightShared.DRIP.SPOTS`. It keeps one only if the ceiling is at least `MIN_HEADROOM` up and the hanging box is
  empty, otherwise it skips the anomaly. On a 235-spot grid test the old code clipped 19 times and the new code never
  did.
- **Jumpscare is tenser:** during the scare hold only, `HorrorController.glitch` flickers the Static layer, shows the
  new preplaced `HorrorGui.Tears` bars and pulses the new `Lighting.ScareGrade` (disabled at rest). It plays "Cut"
  with the scare and "Heartbeat" after. Tunables are in `HorrorShared.GLITCH`. Tested: the layers are on during the
  hold and reset after (Static 1, Tears hidden, grade off); no errors.
- **Blackout flashlight:** when `Workspace.Generator.Running` goes false, each player gets a dim warm-yellow light.
  - It clones the new `ReplicatedStorage.Shop.Flashlight` (SpotLight "Beam" plus a faint PointLight; colour, range
    and `Offset` attribute are set on the template). It sits at the head, aims where the camera looks, and is removed
    when the power is back.
  - Client-only, so a player sees their own beam, not teammates'.
  - Tested: on at blackout and aligned with the camera, gone after the fix.
- **Brand emblems on rims covered:**
  - A plain `HubCap` cylinder was added to every Saloon, Estate and Roadster wheel model (36 in total): static
    templates, `*Physics` (with a `PhysWeld` to Collider, massless, no collide/query) and
    `RepairAssets.Wheels.<Car>`.
  - The cap matches the rim colour; the Roadster one is near-black to match its dark rim.
  - Not touched: the old Sedan rims, and the small "Sport" badge on the Estate fender (part of the body texture, a
    generic word, not a brand).
  - Checked by close-up capture; a car driving or a tyre change with the cap was **not** played through.
  - Test cars `Workspace.BrandTest` deleted.
- **Battery clamp PULL UP didn't release right away** (Aizu's `BatteryGameController.stepLift`): the server caps how
  fast the lift can rise per update. A fast drag to the top was clamped part-way, and the client stopped sending while
  held at 1 (the value didn't change), so it sat there until the mouse moved. The client now keeps sending every
  `SEND_INTERVAL` while held at the top, so it releases in about 0.2 s. The same path drives the cover lift. Compiles;
  **not played through in Play.**

## 2026-12-03 (Syu + Claude): lobby cars wait for the host's START; Endless smoke test (Lobby + Gameplay, not published)

Asked for: joining a car must not start the countdown; the host presses START first.
- **`ServerScriptService.Matchmaking.CarService` (Lobby only, not a contract module):**
  - `addMember` no longer calls `setCountdown`: not on the first join (was 20 s), not when the car fills (was 5 s).
  - **Start** (host only) now works from **Open** as well as Countdown and sets `MatchConfig.FULL_COUNTDOWN_SECONDS`
    (5 s). `COUNTDOWN_SECONDS` is now unused.
  - A failed departure (`abortDeparture`) goes back to Open instead of restarting a countdown.
  - If the host leaves during a countdown, it is cancelled (back to Open) and the new host has to press START.
- **Copy:** `LobbyCopy.Hud.Waiting` is now "Waiting for the host to press START." and the new `HostWaiting` reads "Press
  START when your crew is in." `LobbyClient.renderCarPanel` shows the host the second line.
- Backup: `ServerStorage.ScriptBackups.2026-12-03_BeforeHostStart` (Lobby).
- **Tested in Lobby Play:**
  - Quick Play into CAR 02: state Open, CountdownEnds 0, still Open 5 s later.
  - The host panel read "Press START when your crew is in."
  - START gave Countdown with 3.8 s left after 1.2 s.
- **Not tested:** a second player (guest text; host leaves while others stay).
- **Endless Night smoke test (Gameplay):** `State.Mode` was set to Endless by hand and removed after.
  - HUD: "ENDLESS NIGHT LV 1", "CUSTOMER n · STRIKES 0/3", $250 run bank.
  - Two customers arrived; the first was declined and left; no script errors in the console.
  - No bug found. Need a description from Syu/Appdod of what goes wrong.

## 2026-12-03 (Syu + Claude): customers can no longer stay in the driving pose outside the car (Gameplay, not published)

Correction to the entry below: Syu looked at the 9:55 crop more closely. There is no chair under that customer, and the
pillar is a bay-entrance pillar inside build mode's Blocked zone (`PlacementRules.Validate` refuses a WaitingChair there
at every distance tried). The pose is the **driving pose** (arms forward, knees up), next to a car. It is the same family
as "the blue-shirt character walks sitting".

Two ways a customer could end up in the driving pose while not in the car (`CustomerService`):
1. **`rideToBay` and the arrival driver set the driving pose first, then `seat:Sit`.** If the seat refused them, they
   stood beside the car in the pose while it drove off; the pose was only reset when the ride finished.
   - `sitInCar` now returns whether the weld was made.
   - On failure the pose is cleared at once. A boarding customer rides hidden in `RidingFolder`, like the existing
     no-seat path.
2. **Leaving a seat any other way** (the weld breaks, physics knocks them out) kept the pose until the ride ended.
   - `Humanoid.Seated(false)` now clears the driving pose.
   - A customer who walks while not seated has the driving pose and any Sit track cleared.
   - `holdDrivePose` is forward-declared so `setupAnimation` can call it.

**Tested in Play:** an Estate customer seated for the ride to the bay; the server destroyed the SeatWeld and set
`Sit=false`. The first DrivePose bone went back to rest, and only Idle was playing. **Not tested:** a natural seat
refusal (can't force one without changing the seat), two players. Backup:
`ServerStorage.ScriptBackups.2026-12-03_BeforeDrivePoseGuard`.

## 2026-12-03 (Syu + Claude): Appdod's 3 Dec screenshots checked; removed tyre no longer sinks into the floor (Gameplay, not published)

Went through everything Appdod posted since 2 Dec 12:52: a video (2:25), text (5:55) and four screenshots with no text
(9:55, 10:00, 10:10).
- **Video, "gabisa di apa apakan":** the tyre softlock Aizu already fixed. It shows the whole Estate outlined and
  "REPAIR · Work on the engine under the open hood". It was recorded on the build published before the fix.
- **Customer sitting in mid-air by a pillar (9:55):** first read as a build-mode chair. **That was wrong; see the
  entry above** (driving pose stuck outside the car).
  - Also checked: the intro van's six `ArrivalVan.WorkSeats` are enabled Seats on the bay floor, but they move with the
    van when it drives away, so they are not the cause.
- **Highlighted wheel stuck against the car (10:00): fixed.**
  - Since Aizu's softlock fix, the objective outlines `RemovedWheel<key>` during a tyre job (`GUIDE.WHEEL_NAMES`). That
    is the intended target.
  - But `VehicleService.RemoveWheel` set the old wheel's height to `floor + Tire.Size.X / 2`. `Size.X` is the tyre's
    width (~1.0), not its radius (~1.48), so the upright tyre stood ~0.95 studs inside the floor and read as a broken
    wheel stuck to the car.
  - Now it uses `math.max(Tire.Size.Y, Tire.Size.Z) / 2`.
  - Measured on a SaloonPhysics rig with the same math: bottom -0.91 → 0.04 on a 0.04 floor
    (`playtest-evidence/35_removed_wheel_sunk_before.jpg`, `36_removed_wheel_on_floor_after.jpg`).
  - Backup in `ServerStorage.ScriptBackups.2026-12-03_BeforeRemovedWheelHeight`.
  - **Not tested:** a full tyre job in Play after the change. Aizu's "gap 0.000" measurement in the master fix pass
    probably checked the floor hit, not the tyre bottom.
- **Clock "NIGHT SHIFT 01 00:30" plus a floor guide arrow (10:10):** unclear what is wrong; still to ask Appdod.
- **The sparks on players' heads in several shots** are most likely a held Flare from the Supply Shop, not a bug.

## 2026-12-03 (Aizu + Claude): cleaning card restyled, debris square removed, asset security gate (Gameplay, not published)

- **Cleaning card** (`StarterGui.CleaningUI`): rebuilt from the procedure card's pieces.
  - The first draft is in `ScriptBackups.2026-12-03_BeforeCleaning.CleaningUI_FirstDraft`.
  - Same brushed frame, grain, header strip, rules, bar and placement.
  - Fonts: Josefin Sans title and hint, Special Elite reward, percent and key tag; a STOP plate button.
  - The title, hint and key line follow the input device; the text lives in `MaintenanceConfig.COPY`.
  - Checked in Play: it renders next to the HUD in the same fonts and the progress reads 33%. The world wasn't
    rendering then, so it wasn't seen over the 3D view.
- **Debris pile:** the square dust patch is now invisible; it only anchors the prompt. The trash pieces are 1.6–1.7×
  bigger. Seen in an Edit screenshot.
- **Security gate:** the owner's rule is now in [CLAUDE.md](CLAUDE.md). Every cleaning asset was re-inspected
  recursively: [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md).
  - 7 production assets: APPROVED FOR TESTING.
  - 2 REJECTED for executable content (push broom 117766724597218: 3 ModuleScripts; cement bag 109979031971092:
    a Script). My first count missed the cement bag's Script.
  - 3 REJECTED as incomplete inspections.
  - All 5 rejected candidates were deleted from the place; 0 third-party scripts remain.
  - Earlier Play tests ran while they sat in ServerStorage (where they cannot run). That's now forbidden by the gate.
- **New team rule in CLAUDE.md:** new UI must copy the game's existing UI (fonts, colours, frames).

## 2026-12-03 (Aizu + Claude): workshop cleaning chores + audio atmosphere (Gameplay, not published)

Full detail: [CLEANING_AUDIO_HANDOFF.md](CLEANING_AUDIO_HANDOFF.md). Backups:
`ServerStorage.ScriptBackups.2026-12-03_BeforeCleaning`.

- **Cleaning (optional, server-paid once per task):**
  - Sweep a dirt pile with a broom, then use the dustpan: $5.
  - Loose paper or oil can to the existing bins: $4.
  - Ordinary oil spill: pour absorbent, scrub, bag it up, bin it: $10.
  - Tools hang on a new rack by the trash bins.
  - New `MaintenanceService` + `MaintenanceConfig` (director: 3 active max, spawn gaps, per-type and per-spot
    cooldowns, claims, expiry) and `CleaningController`. CLEAN objective only when idle.
- **No second trash system:** `HorrorService` gained `CarryItem` (same hand weld, bins, `CarryingTrash`, Bin scare). The
  old-parts bag is unchanged. `AnomalyTemplates.OilPuddle` / OilLeak untouched; ordinary spills use their own
  `CleaningAssets.WorkshopOilSpill`.
- **Creator Store models:** 7 accepted with 0 scripts (glli push broom, Section2B dustpan, crumpled paper, oil can, oil
  decal, sack, cone), 9 rejected (script flags, primitive-heavy, wrong style). Review attributes in
  `ServerStorage.AssetReview.Cleaning`.
- **Audio:**
  - SoundGroups Ambience/Vehicles/Footsteps/Cleaning/Mechanical/Horror.
  - Outdoor bed (PSE Farmland Presence) with an indoor/outdoor crossfade (`WorkshopAmbienceController`,
    `AmbienceConfig`, `Markers.Areas.Interior`).
  - Positional fluorescent hum, compressor, road traffic.
  - Ambience ducks during scares.
  - `Bug Night` is now looped (it went silent after 87 s).
  - Footsteps for service customers and staff.
  - Cleaning foley.
  - Vehicle audio audited and kept as is.
- **Tested solo in Play:** every task end to end with real mouse drags and keys, payouts once, the rack swap,
  stow/restore while carrying trash, distance/spam/rate rejection, the respawn reset, the CLEAN objective, the
  ambience crossfade and ducking (values read back), and screenshots of the broom pose and sweep framing.
- **Not tested:** two players, phone/touch/gamepad, a natural full shift, NPC footsteps watched live, the echo
  scare, anything by ear, the community audio uploads in a live server, and the `Died` release path (added after
  the death test).

## 2026-12-03 (Aizu + Claude): tyre "objective gone" report checked against the current build (no code change)

Report: the owner's screenshot from a two-player session (Appdod). After the tyre job, the objective read "REPAIR · Work on the
engine under the open hood", the whole car and the jack were outlined, and nobody could do anything.

- **That screenshot is the old objective code**, the softlock fixed earlier today (entry "repair softlock fix" below).
  - The current `ObjectiveState` never outlines the whole car for Repair/Verify.
  - The old one did when `Wheel<key>` was missing: the old wheel was off (`RemovedWheel<key>`) and the new one was not yet
    fitted, i.e. the tyre game ended between the jack and the last nut.
  - So the game that was played most likely doesn't have today's Studio changes yet. **Confirmed by the owner: that session
    ran a version published before today's fixes.**
- **Full tyre job in the current Studio build, played by hand** (solo Play, real shift, forced Estate + flat FL; the forced
  ShiftConfig was restored after):
  - Shutter, customer talk, car into Bay 1, gauge check → Diagnosed.
  - Real input, start to finish: 6 jack pumps; spare lined up by mouse + scroll; 5 nuts by scroll, no slip; Jack [3] + Space.
  - Server: `stop won=true`, `TireChanged`, order `Repaired`, `WheelFL` fitted, jack removed, `TireTaken`.
  - Client objective: "VERIFY · Check the front left tire again with the gauge [1]", with the FL prompt live.
- Space at the Lower step while holding the wrench does nothing; the panel says "USE THE JACK [3]".
- Not tested: a live two-player server, the staff mechanic working the same car as a player, phone/gamepad.

## 2026-12-03 (Aizu + Claude): master fix pass: bay height, sliding on cars, door click/tap, battery on every car (Gameplay, not published)

Asked for (in this order): NPC sitting / T-pose, cars floating in the bay, players sliding on parked cars, door
prompts replaced by click/tap, BatteryMount on every customer car. Backups: `ServerStorage.ScriptBackups.2026-12-03_BeforeMasterFix`
(ShiftService, VehicleService, VehicleConfig, PhysicsCarService, CustomerService, CustomerConfig, CarBodyService,
CarBodyConfig, BatteryBayService). The removed door prompts are in `ServerStorage.TemplateBackups.2026-12-03_DoorPrompts`.

**1. NPC sitting / T-pose: not reproduced, nothing changed.** Three natural customers were watched with a server monitor
(seat, state, playing tracks, every 0.1 s): RoadsterPhysics battery job, RoadsterPhysics anomaly (quarantined), Estate and
Saloon flat-tyre jobs. Arrival seated with the baked drive pose, climb-out to Idle, walk, talk, ride to the bay seated
until the car stopped, climb-out, Sit on Chair1/Chair2, call-back, stand up, cashier, back to the chair ("later"),
departure and boarding. No sit pose while moving and no seated T-pose anywhere. Also checked: the drive pose reaches the
client (legs ~88 degrees, arms down); all 26 customer characters have a complete DrivePose and loadable Idle/Walk/Sit
(two Idles were only slow on a cold first load); a DifferentPerson body swap while seated keeps the Sit animation;
the 8 bench Seats are still Disabled and Chair1-3 still usable. The screenshots in the brief didn't come through.

**2. Cars floating in the bay: fixed.** Root cause: every template's pivot is at tyre contact, but
`CustomerVehicleStop` and `Bay1-3CarSpot` sit at Y 0.2 over a floor at Y 0.0, so `ShiftService.moveToBay`'s final
`car:PivotTo(parked)` left every car ~0.2 high. `PhysicsCarService.Freeze` also welds the wheel colliders wherever the
suspension happens to be; after a physics leg that fell back to the old mover they ended up to ~1.5 studs off their built
positions (one RoadsterPhysics sat a stud high with three wheels in the air).
- `PhysicsCarService.ResetPose(car)` (new): a frozen physics car's wheel colliders and knuckles go back to their template
  offsets from Root.
- `VehicleService.FloorGap(car)` / `SettleOnFloor(car)` (new): raycast the real floor under each wheel (lifts, vehicles,
  customers and characters ignored) and lower the car **and its rest pose** (`Rebase`) by the smallest gap, so the jack and
  `FloorY` follow. Skips the flat wheel; ignores gaps under `SETTLE_MIN_GAP` 0.01 or over `SETTLE_MAX_GAP` 1.5. Called once
  in `moveToBay` after the existing snap.
- Flat-tyre cars: the old flat lean (about the opposite wheel) would sink two good tyres once the rest pose sits on the
  floor, so while a car has a flat it settles by its real good-tyre bottoms instead (attribute `SettledOnFlat`). When the
  flat is fixed and the car is back at level 0 (`SetLevel` or `FitWheel`, either order) it settles again on its rest pose.
- The lift upgrade only speeds up the jack (`LiftService.HoldScale`); there is no lifted parking state.
- RoadsterPhysics FR/RL/RR Tire and Rim had **no weld to their Collider** (FL had `PhysWeld`), so those tyres were loose
  once the car drove. Added the same `PhysWeld`s; a loose-part audit of all three physics templates now finds none.
- **Removed wheel under the map (found while testing, pre-existing):** a base car's wheel Models keep their spawn-time
  pivot because the old mover moves the car by its welded parts, so `RemoveWheel`'s `PivotTo` put the removed wheel
  ~64 studs under the floor on every flat-tyre job. `RemoveWheel` now resets the wheel's pivot to its hub first and lays
  it on the raycast floor.
- Measured (solo Play):
  - Test harness, all 3 physics cars x all 3 bays: the old snap left tyres +0.17..+0.23 (clean leg) or -1.2..+1.5
    (fallback leg); after the fix every case is -0.017..+0.005, unchanged 3 s later, roll/pitch 0.00, velocity 0.
    (Roadster rears -0.017 is the template's own tyre vs collider offset.)
  - Real shift, RoadsterPhysics twice into bay 1: physical bay leg, no fallback, tyres +0.002/+0.002/-0.017/-0.017.
  - Real shift, flat Estate and flat Saloon: lowest good tyre on the floor (FL -0.008), nothing sinks; jack raised the flat
    corner 0.72; removed wheel lies on the floor (gap 0.000) beside the car; after fit + lower all four tyres
    -0.001..+0.004.
  - The test harness's fallbacks came from skipping the shop open/passing state (`ShopFrontService.WaitUntilOpen`); real
    shift legs did not fall back.

**3. Sliding on parked cars: fixed for the physics cars.** Reproduced: a still player on a parked car drifted ~1.4 studs/s
and fell off in ~2.3 s. Cause: `Freeze` anchored the car but kept its velocity from that moment, so the anchored car acted
like a conveyor (zeroing it stopped the drift completely). Also the only collider on top was `MainCollision`, a flat box at
3.75, under the hood and ~2.6 below the roof.
- `Freeze` zeroes `AssemblyLinearVelocity` / `AssemblyAngularVelocity`.
- New invisible massless support blocks fitted to the real hood, windscreen, roof, rear glass and trunk
  (`<Car>.TopSupport`, 12 / 10 / 9 blocks on Saloon / Estate / RoadsterPhysics, welded to Root, `CustomerCars`). They only
  collide while frozen (`Freeze` on, `Release` off). Name in `VehicleConfig.TOP_SUPPORT`.
- Tested: 0.000 drift over 3 s on hood, roof and trunk; feet within 0.00..0.06 of the visible paint/glass; walked hood >
  windscreen > roof, jumped, landed and stood on the trunk. In a real departure the supports were off while driving.
- Base cars carry no velocity (moved as an anchored body, measured 0) and keep their own `Body_Paint` collision. The base
  Estate's `Body_Paint` is a Box hull (standing on its hood holds you at roof height): not changed.

**4. Door prompts replaced by click/tap: done.**
- The 20 side-door `PanelPrompt`s (Saloon, Estate, Roadster and their Physics copies) were moved to the backup folder. Hood
  (no prompt), Trunk/Tailgate prompts and all other prompts are unchanged.
- Each `Body.Door_*` model has a `DoorClick` ClickDetector (covers every door part) and a thin invisible
  `DoorClickTarget` plate welded to the door's Hinge, just outside the body. The plate is needed because clicks use
  collision geometry and the body hulls covered most doors (3 of 221 screen points reached the door before, 60 of 165 with
  the plate, the rest being off the door's edge).
- `CarBodyService`: click distance `DOOR_CLICK_DISTANCE` 10 while in the bay and not leaving, 0 otherwise. The server checks
  in bay and not leaving, side door only, player alive and within 10 + `DOOR_CLICK_SLACK` 2, not in a repair game
  (`RepairService.HasSession`), and a `DOOR_CLICK_COOLDOWN` of 0.35 s per player; then the same tween and sounds as before.
- Tested with the real mouse: front-left open and close, rear-right open and close (DoorClose sound on the hinge), only the
  clicked door moves, a 0.1 s double-click toggles once, a click from 17.8 studs does nothing, `Leaving` closes the door and
  a click then does nothing. **Not tested:** a real touch tap (ClickDetectors take taps natively).

**5. Battery on every customer car.** The 2026-12-02 entry said the Estate's hood opens onto the cabin; measured again,
`Body.Hood` on Estate / EstatePhysics is a normal front bonnet over a basin ~4.8 wide.
- New `Root.BatteryMount` on Estate and EstatePhysics: Root-space (-1.85, 0, -7.1), tray 2.2 above the ground, same side as
  the Saloon. Closed-hood clearance 0.48 at the tightest part; screenshot with the hood shut shows nothing through it.
- EstatePhysics played in Studio: Step 01 (seat, 18.85 rad, clamp off), Step 02 (cover, ratchet with returns, clamp off),
  Step 04 (turn with E, drop on the outline) and Step 05 (both clamps, torque in the green after backing off an
  overtighten) **by hand**; Step 03 lifted out by hand (clears the bay, stays level), the carry finished by the test hook.
  Result Repaired 12.6 V, objective moved to VERIFY. Every step camera shows the battery clearly.

| Template | Spawned by the shift? | BatteryMount | Steps chosen | Bay on mount | Visual fit | Five games |
|---|---|---|---|---|---|---|
| Saloon | flat-tyre jobs only | existing | 5 hands-on | yes, 0.000, one bay | earlier entries | earlier entries |
| SaloonPhysics | yes | existing | 5 hands-on | yes, 0.000, one bay | earlier entries | earlier entries |
| Roadster | flat-tyre jobs only | existing (stows when shut) | 5 hands-on | yes, 0.000, one bay | 2026-12-02 entry | 2026-12-02 entry |
| RoadsterPhysics | yes | existing (stows when shut) | 5 hands-on | yes, 0.000, one bay | 2026-12-02 entry | 2026-12-02 entry |
| Estate | flat-tyre jobs only | **new** | 5 hands-on | yes, 0.000, one bay | same body as EstatePhysics | not played on this copy |
| EstatePhysics | yes | **new** | 5 hands-on | yes, 0.000, one bay | **checked, hood shut and open** | **played (4 by hand, Step 03 half)** |
| Sedan | **no** (not in `VEHICLE_TEMPLATES`, no hood panel) | none | Hold E | n/a | n/a | n/a |

"Steps chosen" and "Bay on mount" were checked headlessly on all six with `ProcedureService`'s own rule. Base Estate,
Roadster and Saloon only arrive with a flat tyre, so they can't get a DeadBattery job in a normal shift.

**Integrated flow (real shift, solo Studio Play):** arrival > talk > accept > ride to bay (seated) > park on the floor >
customer to chair > call-back > cashier > "later" back to chair > call-back > pay > release > customer boards > physical
departure (supports off) > removed. Anomaly customer > quarantine fade-out. Flat-tyre job > jack > removed wheel on floor >
fit + lower > all four tyres on the floor. No game-script errors in the console.

**Not tested:** multiplayer (Studio runs one player), phone touch tap on doors, gamepad, a full tyre game by hand after
this change (jack and the final fit/lower were tested; align and nuts were not), radiator job, retail, CCTV, staff
mechanic (its `SetLevel` then `FitWheel` order is covered by the `FitWheel` re-settle but wasn't run). Test scripts
removed, `ShiftConfig` back to all three templates and no forced fault.

## 2026-12-03 (Aizu + Claude): repair softlock fix: whole-car highlight, Step 02 slip feedback (Gameplay, not published)

Asked for: fix the reported softlock (Step 02 wrench "can't be rotated", then on exit the whole car is highlighted,
the guide is wrong and the car can't be used). Phase 0 was a reproduction in Studio Play before any edit.

**Root causes (reproduced in Play):**

1. **Whole-car highlight and dead car: a tyre-job bug in the objective, not the battery game.**
   - Repro: flat-tyre job, start the tyre game, jack 6 times (the wheel comes off), Backspace. Result: the whole
     car and the jack highlighted, hint "Work on the engine under the open hood", hood closed, and every
     `WheelPrompt` at `MaxActivationDistance` 0. This matches the owner's screenshot.
   - Why: `VehicleService.RemoveWheel` renames the wheel to `RemovedWheel<key>`. `ObjectiveState.wheel()` only
     looked for `Wheel<key>`, so it fell back to the whole car. `ObjectiveHighlight.focusPrompts` then found no wheel
     key in the target and switched off every wheel prompt, so the tyre game couldn't be resumed.
   - The battery job can't produce this: its target is `Body.Hood`, which every spawned template has.
2. **Step 02 "wrench can't be rotated": no lock, unclear feedback.**
   - Repro: two strokes (2.93 rad, 24%), then a fast turn. The server slipped the wrench and kept the progress
     (7.12 rad).
   - The wrench then floats unseated, and the dial reads **CONNECTED**, with no arrow and no handle. Swings do
     nothing until the nut is clicked again. Clicking it resumed at once (7.12 → 9.22).
   - The 120° stops never locked anything: pushing past both red marks and coming back kept counting.
3. **Battery exits were already clean** in the same build:
   - Backspace mid cover-drag (cover dropped back to 0).
   - Backspace after a slip.
   - Walking 14 studs away (server distance cancel).
   - Death mid-game.
   - Each restored HUD, guide, hood highlight, `MaxPromptsVisible` 16, camera Custom / FOV 70 and mouse, kept the
     progress, and pressing E resumed at the right stage.

**Changes:**

- `ShopClient.ObjectiveState`:
  - `wheel()` looks for each name in `GUIDE.WHEEL_NAMES` (`Wheel`, `RemovedWheel`).
  - Repair/Verify no longer fall back to the whole car (no wheel → nil); `hood()` returns nil without a hood.
  - `Watch` re-resolves when a wheel is renamed, added or removed.
- `ShopClientConfig.GUIDE`:
  - New: `WHEELS_FOLDER`, `WHEEL_NAMES`.
  - `PROMPT_FOCUS.WHEEL_TARGET` is now `"Wheel(%u%u)$"`, so the removed wheel keeps its own prompt focused.
- `ShopClient.ShiftController.hintFor`: uses that pattern, so the hint stays "change the front left tire".
- `ReplicatedStorage.Shop.ProcedureShared.GAME_COPY` (Neg/PosTerminal):
  - Seat state words: `CLICK NUT` / `TAP NUT` / `PRESS A` (was `CONNECTED`), plus `WaitState`
    "RESEAT IN %.1fs" and the `SlipHint*` texts.
  - Step 02 Loosen: `StopState` "STOP REACHED", `ReturnState` "RATCHET RETURN", with `AtStopHint*` and
    `ReturnHint*` texts.
  - Lift hints start "Nut loose."; Lift/Done states are "PULL CLAMP UP" / "TERMINAL OFF".
- `ShopClient.BatteryGameController`:
  - Hint and dial word follow the real state. After a slip: red SLIPPED, the dial's direction label counts
    "RESEAT IN 0.6s" down, then a red CLICK NUT until the wrench is seated again.
  - Stroke phase (`strokeState`: Forward / Stop / Return) is judged by distance, so slow swings count:
    `STROKE_TURN_DEGREES` 8 back from the forward stop (`STROKES.PosTerminal.ForwardStop = "Low"`). Stop and return
    words win over STUCK.
  - Unused nut glows are switched off; before, a glow with no target outlined everything under the camera.
  - `WindowFocusReleased` drops any held drag, touch or stick.
  - `Stop` restores screens, prompts, camera, FOV, mouse icon and MouseBehavior first, then destroys the visuals.
- `StarterGui.ProcedureUI.Game.Dial.State.Outline` (UIStroke): the red words were hard to read over the red
  terminal.
- Not changed: server rules (slip speed 15, pause 0.6 s, 3 turns, 120° arc), the tyre game, RepairService.
- Backup: `ServerStorage.ScriptBackups.2026-12-03_BeforeSoftlockFix` (ProcedureShared, BatteryGameController,
  ShopClientConfig, ObjectiveState, ShiftController, ObjectiveHighlight).

**Tested after the fix (solo Studio Play, mouse; real shift with forced Saloon + fault, restored after):**

- Tyre (forced FlatTire), same repro:
  - Highlight on `RemovedWheelFL`, hint "change the front left tire", FL prompt live (7).
  - Pressing it resumed the tyre game at Align; Backspace again left it the same.
- Battery Step 02 by hand (Step 01 and 03-05 skipped by the test hook):
  - The dial read COVER → CLICK NUT → STUCK → STOP REACHED → RATCHET RETURN → LOOSENING → STOP REACHED →
    RATCHET RETURN.
  - Slip: SLIPPED + countdown 0.6 → 0.1 s → red CLICK NUT. A click reseated it with the turns kept (2.69 → 3.38).
  - Then turned to loose, pulled the clamp off, and the run went on to Step 03.
  - Backspace in Step 03 restored camera Custom (logged by a listener), HUD and hood highlight.
- Full job: Repaired 12.6 V, rescan "Electrical OK / no fault codes", order Verified, objective CALL. No
  game-script errors. The Director ran its anomalies as normal.
- Note for testers: an MCP `execute_luau` call puts the camera type back to what it was when the call began ("The
  execute_luau changed camera type. Resetting …" in the output). Check the camera with a listener or a
  screenshot, not a probe that sets it.

**Not tested:** touch (the X button, finger strokes), gamepad (stick strokes against the stops, B), a real fast
mouse slip (MCP mouse moves are smoothed, so the slip was forced with the scroll wheel), the full tyre game to the
end after the fix, two players, a phone, cashier / radiator / staff mechanic in this build.

## 2026-12-02 (Aizu + Claude): BatteryMount for the Roadster; Estate stays on Hold E (Gameplay, not published)

Asked for: BatteryMount for Estate / Roadster / Sedan. The owner chose how to handle the two problem cars
(see below).

- Shifts spawn the `*Physics` templates (`VehicleConfig.PHYSICS_TEMPLATES`), so a mount goes on both a car and its
  Physics copy. **Sedan** isn't spawned anywhere and has no hood: skipped.
- **Roadster / RoadsterPhysics:** `Root.BatteryMount` at (-2.0, 0.78, -6.6), on the flat black panel at the
  car's front-left, beside the real engine.
  - With the hood open all five steps look right: Step 03's carry path arcs over the fender to the mat, Step 04's
    outline sits in the bay, and the panel clearance from the last entry works.
  - The bonnet is too low there (about 0.3 studs over the panel): with the hood shut, the terminals and fuse box
    poke through. Lowering or moving the battery didn't work: further down it sinks into the cover, and nearer
    the windscreen it's inside the engine mesh.
  - Owner's choice: keep the spot and stow the bay once the hood shuts. Two new optional mount attributes, read
    by `BatteryBayService.Ensure`:
    - `StowWhenClosed = true`: the bay model is removed `ProcedureShared.BATTERY.STOW_DELAY` (1 s) after the car
      becomes `Repaired` or `Leaving`, the same moments `CarBodyService` closes the hood. The delay outlasts
      Step 05's 0.7 s finish animation.
    - `RestLift = 0.3`: raises the tray's `NegRest` / `PosRest` / `PosCoverRest` before anything reads them, so the
      loose clamps rest on top of the engine cover instead of inside it.
  - Saloon mounts have neither attribute and behave as before.
- **Estate / EstatePhysics:** no mount, so it stays on Hold E (owner's choice). The van's "Hood" is the lid
  behind the back window. It opens onto the cabin, with no engine compartment, and the step cameras were blocked
  by interior trim (tested: Step 01 showed seat trim and glass, not the battery). A proper hands-on battery needs
  an engine-bay model first.
- Tested in solo Studio Play (test car of each template with a real work order and the real prompt; Steps 01-04
  and the final win skipped by a test hook):
  - RoadsterPhysics: all five steps screenshot-checked. After `RestLift` both loose clamps sit visibly on the cover,
    and the + clamp was dragged from its lifted rest onto the post with the mouse. The bay was removed 1.02 s after
    Repaired (12.6 V). No errors.
  - SaloonPhysics: unchanged. Rests at their normal height, bay kept after Repaired, 12.6 V.
  - Closed-hood checks were done in Edit with preview copies: Saloon and Estate show nothing through the hood;
    Roadster pokes through, hence the stow.
- Not tested:
  - The real hood-close moment with the stow (the test car isn't driven by `CarBodyService`; the stow only reads
    the attributes).
  - A Roadster mid-job customer leaving.
  - A natural shift with a Roadster dead battery.
  - Phone, gamepad, a second player.
- Note for tests: while the shift briefing is up, the player camera is a Scriptable intro shot, and a battery run
  started then correctly returns to it.
- Backup: `ServerStorage.ScriptBackups.2026-12-02_BeforeBatteryMount` (BatteryBayService, ProcedureShared). Shift
  config unchanged, test scripts and previews removed.

## 2026-12-02 (Aizu + Claude): BatterySignal shows inside the hands-on battery game (Gameplay, not published)

Asked for: the last item of the battery plan, "add BatterySignal". The original brief (section 12) says to keep the
existing Director anomaly as the only battery anomaly, let it show in the battery game without breaking normal
validation or progress, keep the server authoritative, and not fire on every job.

- No new anomaly system. The Director's existing `BatterySignal` (catalog, triggers, Anomalous + DeadBattery
  requirements, Scanner / Headlights variants, 12.9 V reading) is unchanged except:
  - `Duration` 25 -> 40, so the effect can last from Step 03 into Step 05.
  - `Run` also stamps `ProcedureShared.BATTERY.SIGNAL` (`BatterySignalUntil`, server time) on the car;
    `Cleanup` clears it.
  - New field `InRun = true`: `ProcedureService` no longer stops the one-press run when this anomaly fires (any
    other DuringRepair anomaly still stops it), because this one now shows inside the game.
- Client, cosmetic only: new `ShopClient.BatterySignalFx`, started by `RepairController` for each battery step and
  stopped on run end, a non-run stop, a failed start or character removal. While `BatterySignalUntil` is in the
  future:
  - Every 0.8-2.6 s a disconnected clamp (`<Side>Off` true) throws sparks with a blue flash and a zap. It looks
    live although it's off. Once a clamp is back on, it stops sparking.
  - A low electrical hum plays at the tray, fading in and out.
  - In Step 05 the torque needle flickers in short bursts (up to 14% of the gauge). Only the needle drawing
    changes: the readout, the IN RANGE / TOO TIGHT words and the server's settle check use the real value.
  - A Heartbeat runs only while the signal is live or the hum is fading out.
- New assets in `ReplicatedStorage.Shop.RepairAssets`:
  - `SignalArc`: an Attachment with `Sparks` (built-in sparkle texture), `Glow` and `Zap`, using Pro Sound Effects
    "Electric Arcing 6", 9114237705.
  - `SignalHum`: Pro Sound Effects "Electrical Hum Buzz 1", 9119997638, looped, volume 0.18, speed 0.7.
  - Tunables in `ShopClientConfig.BATTERY_SIGNAL`.
- Tested in solo Studio Play (test car with a real work order and the real prompt; the test hook made the Director
  pick BatterySignal through `Director.Force` at the Step 03 advance, with an anomalous DeadBattery spec):
  - The anomaly started, the attribute was set, and the run carried on into Step 03 without stopping.
  - In 8 s there were 6 zaps and 6 flashes alternating between both loose clamps; the hum was loaded and playing.
  - After 40 s the Director cleared the attribute and the hum faded out and stopped.
  - In Step 05, with the signal re-stamped by hand: + clamp dragged on with the mouse. The needle was off the real
    value in 10 of 75 frames (peak 8.8%) while the readout stayed at 3.4 Nm. With the signal off: 0 frames off.
  - With the signal on, + still tightened and settled normally at 7.2 Nm. After that only the - clamp sparked
    (3 zaps in 7 s, + none).
  - Run end: car Repaired, 12.6 V; every spark and hum object removed. No errors.
- Not tested: the sparks and needle seen on screen (Studio stopped drawing 3D, so these were measured, not
  watched); how loud the hum and zap are by ear; the Headlights variant inside the game; a natural Director roll
  in a real shift (Trigger chance); phone, gamepad, a second player.
- Backup: `ServerStorage.ScriptBackups.2026-12-02_BeforeBatterySignal` (AnomalyCatalog, ProcedureService,
  ProcedureShared, RepairController, BatteryConnectController, ShopClientConfig). Shift config unchanged and test
  scripts removed.

## 2026-12-02 (Aizu + Claude): battery screens kept clear of the panel, Step 05 by hand, run checks re-done (Gameplay, not published)

- Overlaps fixed:
  - New `BatteryGameKit.ClearOfPanel`: each battery step's camera slides sideways just enough that the job's parts
    sit right of the procedure panel (tunables `ShopClientConfig.PANEL_CLEAR`: MARGIN 44, EDGE 24, SPEED 6). The
    slide freezes while a part is held, so dragging never moves the view under the pointer. The slide carries
    across the step handover through `Kit.TakeHandoff`, so there's no jump between steps.
  - Parts measured: Steps 01-02 the clamp, nut and cover; Step 03 the battery; Step 04 the battery and the outline;
    Step 05 both clamps and nuts while connecting, only the active terminal while tightening.
  - Step 02's PULL UP bar now sits beside the cover and clamp (right side, left if no room), not on a fixed +70/+40
    offset (`BATTERY_GAME.LIFT_BAR_GAP` 26).
  - The ANTICLOCKWISE label in Step 01 was clear in the screenshots, so it was left as is.
- Found and fixed while playing: the first version also moved the view while dragging the - clamp, because the
  held clamp counted as a part. The post slid 80 px and the clamp missed. That's why the slide now freezes while
  holding.
- Tested in solo Studio Play:
  - Screenshots of all five steps: nothing under the panel; Step 04 outline edge at 346 px against the panel's
    316 px.
  - Scripted run (test car, real prompt, test hook winning each step): all five steps chain, step 6, Repaired,
    12.6 V. A forced anomaly after Step 01 ended the run. Backspace in Step 01 stopped with no next step.
  - Real shift (Saloon + DeadBattery forced, set back after): Steps 01-04 skipped by a test hook (they were played
    by hand in the entry below). Step 05 played by hand with the mouse: + clamp dragged on, tightened to 7.0 Nm;
    - clamp on, tightened to 7.3 Nm. The car ended Repaired at 12.6 V, with the normal camera back.
  - The first try overtightened to 10 Nm, then backing off anticlockwise to 7.6 Nm settled fine.
- Not tested: the scripted run again after the "freeze while holding" change (the hand-played Step 05 covers
  dragging); phone sizes (narrow screens fall back to centring between the panel and the edge); gamepad; touch;
  a second player.
- No errors. Shift config restored, test scripts removed.
- Backup: `ServerStorage.ScriptBackups.2026-12-02_BeforeOverlapFix` (kit, the four controllers, client config,
  ProcedureUI).

## 2026-12-02 (Aizu + Claude): battery run played by hand in a real shift + handover fix (Gameplay, not published)

- Real shift (Saloon + DeadBattery forced for the test, set back after): window opened, customer accepted, tyres
  gauged, scanned, then Steps 01-04 played by hand with the mouse in one run. Each next step started by itself
  1.1 s after the win.
- Bug found and fixed: Step 04 keeps running ~1 s after its win to lower the battery, then restored the player
  camera in the middle of the hold (camera snapped to the player and back), and the hold saved the step camera as
  the "normal" one, which could leave the player stuck in a bay camera after the run. Now every battery controller's
  `Stop(won, done)` calls `done(lastFrame, lastFov)` once it has fully cleaned up; `RepairController` holds the shot
  only then, and finishes a still-winding-down step before the next one starts. Re-played: no camera jump 04 -> 05.
- Seen while playing (not fixed): Step 02's PULL UP bar is drawn across the cover and the clamp; Step 03's
  procedure panel covers the left part of the battery; Step 04's panel touches the outline; one knock near the end
  of a Step 03 carry (game rule, not a bug).
- Not done: Step 05 by hand in this run (Studio stopped accepting simulated mouse moves), and the scripted full-run /
  anomaly / Backspace checks were not re-run after the fix. Backup before the fix: `2026-12-02_BeforeJoinSteps`.

## 2026-12-02 (Aizu + Claude): battery job plays as one run (Gameplay, not published)

Asked for: join the five battery steps into one run.

- One press of the engine prompt now plays Steps 01-05 back to back. After each won step the next one starts 1.1 s
  later for the same player (`ProcedureService.playStep` / `continueRun`, `RepairConfig.PROCEDURE_RUN_DELAY`).
- The run stops, and the player gets their normal view back, when a DuringRepair anomaly fires after a step, the
  player walks off, another repair session is open, the order closes, or the next step can't start (no battery in
  stock). Backspace still stops at any time; pressing the prompt again carries on from the current step.
- Between steps the camera holds the finished shot and the next step's camera glides from it, instead of cutting to
  the player and back (`RepairController` hold, `ShopClientConfig.RUN_HOLD_SECONDS` 4 s max; controllers take
  `setup.handoff`). Server/client signal: `RepairService.MarkRun` / `EndRun`, `RepairStop` third argument `run`,
  `RepairShared.RUN_END_ID`.
- Tested (solo Studio Play, test car with a real work order, real prompt, a test hook winning each step after 2.5 s):
  all five steps in one run -> step 6, `Repaired`, 12.6 V, order Repaired; no camera jump between steps; a forced
  anomaly after step 1 ended the run with the normal camera back; Backspace in step 1 stopped with no next step.
  No errors; test scripts removed. Not tested: all five games played by hand in one run, how the hold looks (no 3D
  in Studio this session), a real shift, no stock at step 4, phone, gamepad, a second player.
  Backup `ServerStorage.ScriptBackups.2026-12-02_BeforeJoinSteps`.

## 2026-12-02 (Aizu + Claude): Step 05 clamp stays under the pointer (Gameplay, not published)

Asked for: fix the Step 05 clamp drag found during the style pass.

- `BatteryConnectController.stepHold` no longer adds up pointer moves. Each frame the held clamp goes to the point the
  pointer aims at, on a plane at the clamp's clamped-on height (`holdPlane` uses `clampHome.Y`, was
  `clampHome.Y + HOLD_LIFT`). So pointing at a post puts the clamp on that post.
- `holdPose` lifts the held clamp toward the camera instead of straight up, so it is still raised off the battery but
  drawn right under the cursor (`ShopClientConfig.BATTERY_CONNECT.LIFT_TOWARD_MIN` 0.25 = fallback to straight up).
  Other players' screens still use the server's straight-up pose.
- `BATTERY_CONNECT.MAX_DRAG_STEP` removed (unused). Server rules, snap distances and the gamepad stick path unchanged.
- Tested (solo Studio Play, mouse, test car): clamp, its grip point and the cursor on the same pixel while dragging
  (700,338); over the + post they all meet the post (760,198), "LET GO TO CLAMP IT ON", let go -> clamped on, 0.012
  studs from home. - clamp onto the - post first -> "+ GOES ON FIRST", sent back to its rest. No errors; test script
  removed. Not tested: touch (the finger hides the clamp now that it sits under it), gamepad, phone, a second player.
  Backup `ServerStorage.ScriptBackups.2026-12-02_BeforeDragFix`.

## 2026-12-02 (Aizu + Claude): battery overlays tuned over the real engine bay (Gameplay, not published)

Asked for: adjust the style (no preference given; keep both the floating hint and the panel hint).

- Seen in Play over the engine bay for the first time (Step 04 on a test car, Step 05 up to the torque gauge). Fixed:
  - Step 04's floating line covered the hanging battery. It now sits above the battery's screen box, or under it when
    there is no room (`BatteryFitController.screenBounds`, `ShopClientConfig.BATTERY_FIT.STATE_GAP` 12,
    `STATE_FLIP_MARGIN` 24). Floating lines keep out of the top 70 px (Roblox top bar; `STATE_EDGE` Y 40 -> 70, both
    steps).
  - The label plates were too thin over the bright floor: plate transparency 0.28 -> 0.12, the same as the panel
    (`Fit` / `Connect` plates, `Torque.Back`, `Level.Plate`).
  - The procedure card cut off long hints and the text ran past its dark brush ("RACK 2", "Q /"). `ProcedureUI.Panel`
    and its `Hint` now grow with the text (AutomaticSize Y), the brush reaches 16 px further right, `Tool.Value`
    shrinks to fit (13-19). Checked: Step 04 / 05 hints and the part line all fit.
  - Step 05 said "PUT THE WRENCH ON" twice (dial and gauge). The dial now says what to do, the gauge only the torque
    result (`BATTERY_CONNECT.GAUGE_STATES`). The gauge plate is 16 px taller at the top so "TORQUE" stays on the dark.
- Found, not fixed: in Step 05 a dragged clamp runs ahead of the pointer (pointing at the + post left it ~0.4 studs
  past, ~170 px off on screen). The drag is relative and is measured on the raised hold plane while the clamp starts
  low in the tray. Logged in the battery handoff.
- Tested: solo Studio Play, mouse, test car; no new errors; test script removed. Not tested: phone, gamepad, the
  Step 01-03 overlays over the scene, a full shift. Backup `ServerStorage.ScriptBackups.2026-12-02_BeforeStyleScene`.

## 2026-12-02 (Syu + Claude): Appdod feedback round 4 (Gameplay + Lobby, not published)

From Appdod's 11:26 list. Backups are in `ServerStorage.ScriptBackups.2026-12-02_BeforeFeedback4` (both places).

**Bugs**
1. **Lobby car signs blank until someone gets in.** Streaming: the CarSign billboard arrived after `LobbyClient`
   rendered the car, and nothing redrew it until an attribute changed. `trackCar` now redraws when a BillboardGui
   streams in, and watches seats that stream in later.
   - Tested in Lobby Play: all three signs read "CAR 0x 0/4 OPEN - WALK IN" (`27_lobby_car_signs.jpg`). The real
     streaming race was not reproduced in Studio.
2. **Calling a customer before the repair.**
   - Reproduced his steps (call from INSPECT, then let them give up). After they sat down, INSPECT and focus came back.
   - What was still wrong: while the customer walked back, the objective stayed DECIDE with every prompt showing.
     `waitAgain` now resets the state as soon as they give up.
   - The decision also left the order sheet open; `DecisionController.hide` now closes it
     (`WorkOrderController.Hide`).
   - Tested: after "Not yet", the sheet closes and INSPECT with 9 hidden prompts shows straight away.
3. **Car customer and shopper lines collide.** There is one dialogue box and a new line replaced the old one mid-type.
   `DialogueController` now queues a line from a different speaker until the current one finishes (max 3; lines older
   than 8 s are dropped).
   - Tested with two lines fired 0.4 s apart: shown one after the other.
4. **Look-under camera.** Could not reproduce. Tested in a bay with the oil-leak feet: clean view, and the camera and
   walk speed restored (`24_look_under.jpg`). Need details from Appdod.
5. **Blue-shirt character walks sitting.** Not reproduced solo; the intro owner walks normally
   (`26_intro_owner_walk.jpg`). Likely cause: ArrivalService stopped a player's intro crouch/fix animation and
   destroyed the track in the same frame, which can leave it looping on other clients.
   - Fix: stop the track, destroy it 1 s later; stop it as soon as the player leaves the seat; never stack two.
   - Needs a two-player test.

**Suggestions**
- **Walk speed:** customers walked at 3.5–5.5 studs/s. `CustomerConfig` WALK_PACE is now 2.6, MIN 6.5, MAX 8, and the
  walk animation speeds up to match. Retail fallback is 7.6–9.6.
- **Objective text:** brighter. The word is off-white, the hint pale yellow, with a dark stroke; set on the MainHUD
  template. The OPEN/TALK/... word stays (Syu's call). The Talk hint no longer says "press E".
- **Battery job, one step at a time** (Aizu's panel, with Syu's OK): `ProcedureController` shows only the current
  step. The panel is 120 px shorter (Steps 52 px, a row 50 px) (`25_battery_one_step.jpg`).
- **Analog clock:** the minute hand ticks per minute, and a time jump (next customer) catches up a few minutes per
  tick instead of snapping (`ShopClientConfig.CLOCK_CATCHUP`). Tested with a 40-minute jump.
- **Order sheet** no longer opens by itself; the SERVICE ORDER tab shows instead (J or tap). It still opens for the
  release/quarantine decision.
- **Left for Syu (design questions, no code):** what is the difference between the shop and the class gacha, and why
  the customer doesn't wait at the counter.

**Screenshot review by two independent agents, then fixes:**
- **Service order sheet.**
  - The Disposition prompt was cut off. It now wraps, and the copy is shortened to "%s is at the counter."
  - The stamp hints are shortened ("keep car · no pay", "till locked · no pay").
  - Checklist rows used mixed text sizes (TextScaled). They are now a fixed 16 px with truncation.
  - The SERVICE ORDER [J] tab was clipped at the screen edge. It is now 210 px wide.
- **Car scrape (`AnomalyTemplates.CarDamage`)** looked like a plate. It is now one decal on a surface part, using a
  procedural texture we generated (grey tapered scratches plus a small rust fleck, no text): rbxassetid://131343597710216
  (`33_car_scrape_texture.jpg`).
- **No blood anywhere.** A procedural blood-stain texture I uploaded (126519640360252) was flagged by Roblox moderation
  within minutes. It put a warning on Syu's account and disconnected Studio; it was never used in the game.
  - A torn shirt with a grease stain was tried next. Syu felt it no longer read as an anomaly.
  - **Now:** `AnomalyTemplates.BodyScrape` puts the car's *exact* scrape decal (grey scratches plus a rust fleck) on
    the customer's body, as if they were sheet metal, with small pale glass shards stuck in it like windscreen glass.
    The shards are WedgeParts (Glass, 0.35 transparency). It is placed on the same side as the car's dented corner
    (`34_body_scrape_glass.jpg`). Template scale 1.35.
  - New wording. Short: "carried the car's scrape on their own body". Reveal: "The same scrape and rust as the car's
    dented corner were on the left side of their chest, with windscreen glass stuck in it."
  - **Rule for everyone: never upload or add blood/gore-looking visuals; Roblox moderates them against the account.**
- `BodyMarks` gives every mark a random size (0.85–1.15) and twist (±25°).
- The scale's LOAD line is down to 34 px so "kg" stays on the panel.
- **Bay scale** re-shot: the text is clear of the shelf (`30_bay_scale_v2.jpg`).
- **Reviewer flags that were test artifacts:** the blank Supply Shop buttons (I enabled the screen directly, so it
  never rendered), four mirrored stains (a test put all four corners on one customer), and the battery hint saying
  "negative" (my own preview text).

## 2026-12-02 (Aizu + Claude): battery minigame UI matches the procedure panel (Gameplay, not published)

Asked for: the minigame UI and font to look like the procedure panel, so all UI is balanced.

- The battery overlays (`ProcedureUI.Game`: Step 03 level, Step 04 fit labels and touch buttons, Step 05 connect
  labels and torque gauge, the Step 01/02/05 dial) were all typewriter text, the floating lines sat straight on the 3D
  view, and the gauge was a plain rounded box.
- Now they use the panel's rule: Josefin Sans for state lines, details and buttons, Special Elite only for small tags
  and numbers, the panel's greys (D3D3D0 / 9E9E9B / 898986), and the same brushed dark plate and grain as the touch
  Stop button behind each floating label, the gauge, the level readout and the touch buttons. Label plates size
  themselves to the text; an empty detail line is hidden.
- Code: `ShopClientConfig.BATTERY_GAME.TEXT` / `TEXT_DIM` for text colours; the fit and connect controllers find the
  labels inside the new `Plate`. Logic unchanged.
- Checked in Play: Step 05 started and drove the new labels; a preview of every overlay on a plain backdrop (the 3D
  view did not render in Studio this time, so the look over the engine bay was not seen). Rule written down in
  [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md). Backup `ServerStorage.ScriptBackups.2026-12-02_BeforeUiStyle`.
- Left as they are: CCTV (all typewriter on purpose, a camera overlay) and the guide arrow glyph.

## 2026-12-02 (Aizu + Claude): battery Step 05 hands-on: reconnect and torque (Gameplay, not published)

Step 5 "Reconnect and tighten the terminals" is no longer Hold E. Order: + on and tight, then -.

- Drag each cable clamp from its rest onto its post. It glows green and says LET GO TO CLAMP IT ON over the right post.
  Over the wrong post it shows WRONG POST and goes back; the - clamp before + is tight shows "+ GOES ON FIRST".
- Then put the wrench on the nut and circle clockwise: the nut runs down, then a torque gauge (6-8 Nm green) rises.
  Stop turning in the green to lock it. Too tight: turn back a little. No fail state.
- The red + cover drops back on when + is tight. When - is tight the procedure finishes (repaired, 12.6 V).
- Server checks the post, the order, the torque and the stop; stopping keeps progress and resumes there.
- Tested solo with mouse on a test car, including the real step advance. Not tested: touch, gamepad, phone, two
  players, a full shift, sounds by ear.
- Details: [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md) "Step 05 as built". Backup
  `ServerStorage.ScriptBackups.2026-12-02_BeforeStep05`.

## 2026-12-02 (Aizu + Claude): battery Step 04 tuned (Gameplay, not published)

Asked for: easier lining up, a closer camera, a clearer outline and +/-, more sound, a heavier set-in. Drag kept.

- Green zone 0.16 -> 0.26 studs, no flicker at the edge, and a magnet: turned right and close, it pulls to the centre;
  letting go of the mouse near the outline drops it in by itself.
- Camera follows the battery and zooms from FOV 40 to 33 as it nears the tray (was a fixed FOV 48).
- Outline: brighter Neon box, thicker edge, corner brackets, pale blue when far; a shadow of the battery on the tray
  plus a drop line.
- Round red + / dark - tags over the battery's posts and the outline's posts; the rule is "red + on red +".
- New sounds (Pro Sound Effects): turn rub, latch click when green, heavy thud on landing, latch after it; slosh while
  moving.
- Set-in: lift, drop, small sink and settle; thud, camera dip, dust puff, rumble, FITTED pops.
- Tested solo with mouse on a test car (refusal, magnet, auto drop, landing log, stock once per job, no errors). Not
  tested: touch, gamepad, phone, two players, a full shift, sounds by ear.
- Details: [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md) "Step 04 tuning". Backup
  `ServerStorage.ScriptBackups.2026-12-02_BeforeStep04Tune`.

## 2026-12-02 (Syu + Claude): research round 3, six new anomalies (Gameplay, not published)

All wording and tuning live in `ReplicatedStorage.Shop.NightShared` (new tables PULSE, FEED, DEAD_FEED, HACK, SCALE,
WOUNDS, BREATH). Each item below was tested in Play with `AnomalyConfig.TEST_ANOMALIES`, which is back to `nil`.

1. **Pulse (A10, customer).** While this customer is within 30 studs of a player, every 6 to 10 s the lights near them
   dip, their car's lights double-blink and the radio crackles, all at the same moment.
   - Code: `HorrorService.Pulse` and the client `HorrorController.pulse`. `flicker` now takes a centre and a radius.
   - Tested: two pulses about 6 s apart, and the headlights blinked on cue.
2. **Dead camera feed (catalog event `DeadFeed`).** One camera covering a bay shows NO SIGNAL, and a ShadowFigure
   stands in that bay. Walking up to it gives a Grab scare and brings the feed back. If nobody checks, it ends after
   45 s.
   - New preplaced `CCTVUI.Screen.Feed.NoSignal`. New `Kit.CctvEnd`. `CctvAnomalyController.Bind` reports the feed
     state to `CCTVController.renderSignal`.
   - Tested: CAM 02 went black (`16_dead_feed_no_signal.jpg`). Walking up removed the figure and cleared the feed.
3. **Voice in the CCTV laptop (catalog event `LaptopVoice`).** While someone watches the cameras, a whisper plays with
   four taunt lines. Then every feed goes black until someone resets the new `Workspace.ShopSetup.Router`, on the wall
   by the generator (hold E for 3 s). The router LED is red while hacked.
   - Tested: the lines, the blackout, the red LED, the reset and the green LED afterwards.
   - Audio: Pro Sound Effects whisper, 9126213995 (free Creator Store).
4. **Overweight (A11, vehicle).** New wall displays `Workspace.ShopSetup.BayScales` (tag BayScale), rendered by the new
   `BayScaleService`, show LOAD against SPEC for the car in each bay. This car reads 260 to 340 kg heavy, and something
   thumps underneath while a player is within 12 studs.
   - Audio: Metal Tank Impact, 9116887596.
   - Tested: 1,503 kg against 1,190 kg (`17_bay_scale_overweight.jpg`), and a thump after 9 s.
   - The panels were raised to y 11.4 so the bay 1 shelf no longer covers them.
5. **Wounds match the dents (A12, customer).** The new `BodyMarks` module adds a scrape to one corner of the car
   (`AnomalyTemplates.CarDamage`) and a mark on the customer's shirt on the same side (now `AnomalyTemplates.BodyScrape`,
   the car's scrape plus glass shards; see the round 4 entry above). Front corners go on the chest, rear corners on the stomach.
   - 35% of other customers get a scrape with no shirt mark as a decoy (`NightSignService.Dress`).
   - Face cuts were tried first and dropped: the skinned face renders in front of its bind-pose collision hull by a
     different amount on each look, so a cut either hid or floated.
   - Tested on 3 customer looks (`19_car_damage.jpg`; the stain shots were removed).
6. **Breathing tire (A13, vehicle).** One tire that isn't flat reads normal, but after the count the gauge keeps rising
   and falling (±1.4 psi), faster the longer you look. For that tire the gauge stays open for 11 s.
   - Tested: 33.0, then 34.4, then 32.1 psi. The longer display time was not re-tested after the change.

**Also:**
- Because the car's `Bay` attribute is now set, `LiftService.ForCar` works, so a bought lift's faster hold time now
  actually applies. Not tested.
- The `BriefingController` "Actions is not a valid member" errors in the log came from my test destroying the briefing
  screen. They are not a game bug.
- **Not covered:** a natural (unforced) roll of any of these, two players, phone, and the decoy scrape on a normal
  customer.

## 2026-12-02 (Syu + Claude): Appdod feedback round 3 (Gameplay + Lobby, not published)

1. **Objective hints:** a second line `StarterGui.MainHUD.TopCenter.Objective.Hint` sits under the objective word.
   - The wording is in `ShiftShared.COPY.ObjectiveHints`, and `ShiftController.hintFor` fills in the wheel and the tool
     key, e.g. "Equip the gauge [1] and check the front left tire."
   - Tested in Play: OPEN, WAIT, TALK, GOING TO THE CAR, PARKING IN BAY 1, INSPECT and DECIDE all show the right hint.
   - Not tested in Play: the REPAIR and VERIFY hints.
2. **"Customer stuck boarding":**
   - **The objective never left GOING TO THE CAR.** Nothing ever set the car's `Bay` attribute, so the whole drive
     into the bay looked stuck. `ShiftService.moveToBay` now sets `ShiftShared.BAY_ATTRIBUTE`, and `ObjectiveState`
     reads that constant (the copy in `ShopClientConfig.GUIDE` is removed).
   - **The door point was inside the car.** It was a fixed 4.6 studs, but the Roadster is 4.46 per side and the
     Estate 5.7. `CustomerService.exitPoint` now uses the car's half-width plus `CustomerConfig.EXIT_SIDE_GAP` (2).
   - **Tested** with an Estate (left-hand drive): the customer boarded in 4.8 s, the objective went to PARKING IN
     BAY 1, then to INSPECT.
3. **Calling an unrepaired customer:** after a customer gives up at the window, `CustomerService.waitAgain` resets
   them to WaitingForInspection.
   - **Tested:** the customer went CustomerCalled, then Payment, then back to their seat. The objective returned to
     INSPECT and prompt focus came back (9 prompts hidden).
4. **Lobby Supply Shop overflow:** `SupplyScreen.Content.List` is now a ScrollingFrame with the same name, size and
   layout, so there are no code changes.
   - **Tested:** all 9 rows load, and the last row (Lucky Charm) is reachable by scrolling.

## 2026-12-02 (Syu + Claude): shift test of the night anomalies (Gameplay, not published)

Played a real shift with `AnomalyConfig.TEST_INDEX = 1` and `TEST_ANOMALIES = { "NightRider", "NightSign" }`.
Both are back to `nil` afterwards (checked).
- **Bulletin at shift start:** tonight's sign was NoShadow.
- **Customer 1, through the normal pipeline:** arrived with `NightAnomaly=Rider` (Killer_08) and `NightTell=NoShadow`, with
  every part's CastShadow off.
- **Real CCTV flow** (laptop prompt, Cameras icon, N): `CctvNight` went true and the rider clone was created. At 4×
  zoom on CAM 01 a second, taller figure stands behind the customer by the car. It's subtle in the dark night vision.
  Screenshot: `playtest-evidence/15_cctv_night_rider_real.jpg`.
- **Radio off:** switched off with E, customer 1 declined, customer 2 arrived with **no** RADIO line. The gate works.
  Customer 2 was normal and got no decoy (30% chance).
- **Test artifacts, not bugs:**
  - My positioning sat the player on Chair3, so client moves didn't replicate.
  - One of my E presses closed the service window, so the departing car waited (departures wait for the shop to be
    open).
- **Not covered:** a decoy customer, a natural (unforced) roll of these anomalies, CeilingDrip arriving on its own,
  phone, two players.

## 2026-12-02 (Syu + Claude): research round 2, three new anomalies (Gameplay, not published)

Built the top 3 from the second research round (Scary Shawarma Kiosk, Doors, No I'm Not a Human). New data module
`ReplicatedStorage.Shop.NightShared` holds all wording and tuning. Backups in
`ScriptBackups.2026-12-02_BeforeBugFixes`.

1. **Camera-only anomalies** (new AnomalyDefinitions `NightRider` A8 and `NightMissing` A9, Uncommon, conflicting with
   each other). In person the customer looks normal. On the CCTV with night vision on, either a monster clings to their
   back or there's nobody there.
   - `CCTVController.applyNight` sets the local player attribute `CctvNight`.
   - `HorrorController.setNight` binds a render step while it's on: it places the rider clone (scaled relative to the
     template, which is at scale 0.04) at `RIDER_OFFSET`, or sets `LocalTransparencyModifier` 1 on "Missing"
     customers. Everything is cleared when it turns off.
2. **Ceiling drip** (catalog event `CeilingDrip`, Environmental, from customer 2, cooldown 300 s).
   - It picks a player inside the shop and raycasts up 3 studs ahead of them. The hang point is
     min(ceiling, player + 9 studs).
   - `HorrorService.Drip` tells every client. Each client shows the `ReplicatedStorage.Shop.CeilingDrip` template:
     dark drops, a constant drip, a growl 2–5 s in, and a monster hanging upside down.
   - A local player within 12 studs whose camera looks up (LookVector.Y ≥ 0.55) gets the new jumpscare kind
     `Ceiling`, which drops from above. The effect ends after 16 s.
   - Sounds: Pro Sound Effects 9120548428 and 9114628818.
3. **Nightly radio bulletin with honest decoys** (new `NightSignService`, AnomalyDefinitions `NightSign` A7):
   - Each new shift picks a sign into `State.NightSign`: NoShadow (CastShadow off), HeadTilt (neck attachment 24°) or
     SlowWalk (walk speed × 0.55).
   - The radio announces it 8 s after shift start and on every customer arrival, through the Dialogue line
     ("RADIO") and the `Radio.Body.Bulletin` sound (Pro Sound Effects 9113734204). It only plays if the radio is
     switched on (`WaitingRoomService.RadioOn`).
   - Anomalous NightSign customers show tonight's sign. 30% of normal customers show a different sign as an honest
     decoy (`CustomerService.Arrive` calls `NightSignService.Dress`).
   - The case file reads "The radio warned about people who …".
- **Tested in Play:**
  - Bulletin at shift start: sign picked, line shown about 6 s in.
  - Rider shows on the customer's back when night vision is on and clears when it's off; the Missing customer hides.
  - Forced CeilingDrip: monster hung at y 12; looking up fired the scare and removed it.
  - All three tells apply (shadows off, 24° tilt, walk 7 → 3.8).
- **Not tested:** the real CCTV laptop flow (I set the night attribute directly), the bulletin with the radio off, the
  NightSign, NightRider and NightMissing anomalies or decoys appearing in a natural shift, phone, two players.
  Screenshots: `playtest-evidence/13_drip_and_radio.jpg`, `14_night_rider.jpg`.

## 2026-12-02 (Syu + Claude): three bug fixes, stuck arrival, bin prompt, look under in intro (Gameplay, not published)

Backup: Gameplay `ServerStorage.ScriptBackups.2026-12-02_BeforeBugFixes`.
1. **Physics car stuck on arrival stalled the whole shift.** `PhysicsDriver` gave up as "Blocked" but never
   finished, so `VehicleService.DriveAlong`'s existing kinematic fallback never ran and the customer never arrived. Both
   paths now call `_finish({ status = "Blocked" })`: giving up after failed recoveries, and a new
   `DRIVER.BLOCKED_GIVE_UP = 15` s spent stuck behind an obstacle. The fallback then drives the car in.
   - The physics Estate alone drives the arrival path fine (13 s), so the original stall came from something in the
     road.
   - Tested with a wall across the road: it yields, then shows Blocked at (−49, 221), the same spot as the original
     bug. After 15 s it falls back and arrives.
   - `DriverStatus` stays "Blocked" during the fallback drive; that's cosmetic only.
2. **Shelf RestockPrompt stealing E at the bins.** While the local player carries a trash bag (`CarryingTrash`),
   `HorrorController.focusTrash` hides every prompt except the bin prompts and car prompts by setting
   `MaxActivationDistance` to 0 locally, and restores them on drop. The kept folder is `HorrorShared.TRASH.KEEP_FOLDER`.
   Tested with a fake restock prompt 1.5 studs from a bin: hidden while carrying, back after dropping.
3. **Look under during the shift-start intro.** `HorrorService.LookUnder` refuses while `State.IntroPhase` is set and
   isn't `ArrivalConfig.PHASE_DONE`. That constant is new, and ArrivalService now uses it. Tested: refused during
   "Owner", allowed at "Done".

## 2026-12-02 (Syu + Claude): Lobby class screen cleanup, "roles" renamed "class" (Lobby + Gameplay copy, not published, not saved)

Owner feedback on the role screen. Backup in Lobby `ServerStorage.ScriptBackups.2026-12-02_BeforeClassScreen`.
- **Wording:** player-facing "role" is now "class" in `ClassConfig.COPY` (screen title, board, prompt, captions,
  hints) and in 4 `GachaConfig.COPY` strings. Internal keys (`Role` reward type, `NoRole*`, `RoleScreen`) are
  unchanged. Both modules were edited in Lobby **and** Gameplay; the hashes match after the edit (ClassConfig
  1890966417, GachaConfig 1229322308). New key: `ClassConfig.COPY.XpLocked`.
- **`RoleScreen` template:**
  - `Middle.Current` is now a horizontal UIListLayout with the Portrait and a `TextBlock` (UIFlexItem Fill). The
    portrait is hidden when no class is worn, so "NO CLASS YET" sits flush left.
  - `XpTrack` and `XpText` moved from `Right.Detail` into `Middle.Levels`.
  - Levels shows one row: the next level (LV 1 when not owned), with header "NEXT LEVEL".
  - The detail text now has a 44 px right margin; `StateText` moved to y 254; Detail is 300 tall.
  - Levels is resized so both panels end at y 562.
  - Card `NameStrip.RoleName` is inset 12 px with a minimum text size of 6, so "MECHANIC" and "DIAGNOSTIC TECH"
    fit the painted strip.
- **`LobbyClient.RoleScreen`:** hides the Portrait; uses `TextBlock.*`, the Levels XP elements and the single
  next-level row.
- **Checked in Lobby Play:** screenshot `playtest-evidence/12_class_screen.jpg`. Not checked: owned and worn states,
  max level, the gacha tab, phone.

## 2026-12-02 (Syu + Claude): DoorService with locks, generator blackouts (Gameplay, not published, not saved)

**Doors.** New `ShopSystem.DoorService` and `DoorConfig` own every model tagged `SwingDoor`. The office door moved out
of ShopFrontService, and its door code and `DOOR_*` keys were removed. The back double door, `Workspace.Door`, was
renamed `Workspace.BackDoor`; nothing referred to it.
- **Leaves:** any part with a `Hinge` attachment. The back door's two leaves hinge at their outer edges. Each leaf
  swings away from whoever comes within 5 studs, and closes 1.5 s after nobody is near.
- **Lock:** a `LockAnchor` part (invisible, static) in each door holds `LockPoint.LockPrompt` (Lock / Unlock, hold
  0.5 s).
  - A locked door stays shut for players and anomaly entities. Customers and staff still pass, so the shift can't jam.
  - A player at a locked door gets the notice "It's locked." (4 s cooldown).
  - State is shown in the model attributes `Open` and `Locked`.
- **Tested in Play:**
  - Both doors open away from the player, from both sides, and close after.
  - Locking shuts the door even with the player standing at it.
  - A staff NPC still opens a locked door; a Lurker doesn't.
  - The notice shows.
- **Not tested:** customers walking through on their real routes, and two players.

**Generator.** The generator assets already existed: `Workspace.Generator` with a prompt, fail, run, repair and done
sounds, sparks, smoke, lamps and `RepairId=3`, but no code used them. New `GeneratorService`, `GeneratorConfig` and
`ReplicatedStorage.Shop.GeneratorShared`:
- **State:** the only state is the model attribute `Running`. A change handler drives the lights, sounds, particles,
  prompt and notices.
- **Breakdown:** new catalog event `PowerFailure` (Environmental, from customer 2, cooldown 420 s). The lights
  flicker for 1.5 s, then `Running = false`:
  - FailSound plays and sparks come on;
  - every light tagged `GeneratorPowered` goes off (21 lights: the garage lamps, the interior spot, the industrial
    lights and the generator floods; street lights stay on);
  - every player gets the notice "The power just died. Fix the generator behind the waiting room."
- **Repair:** hold E on the generator for 5 s. On the first hold of each blackout there's a 35% chance of a jumpscare
  (new `HorrorShared.KINDS.Generator`) 1–3.5 s into the hold, or a 30% chance a Rusher Lurker is forced. When it's
  fixed, the lights come back, DoneSound plays and players get "Power's back."
- `HorrorController.flicker` no longer switches powered lights back on during a blackout.
- **Tested in Play:** the fail (21/21 lights off, sparks, prompt, notice) and the repair (lights back, engine on).
  The scare and chase rolls weren't hit in the runs.
- **Check with the team:** someone built these generator assets; make sure this doesn't clash with their plans.

## 2026-12-02 (Syu + Claude): radio switch, self-opening office door, Roadster driver re-tune (Gameplay, not published, not saved)

- **Radio.** A new preplaced prompt `Office.WaitingProps.Radio.Body.RadioPromptPoint.RadioPrompt` turns the radio off
  and on. `WaitingRoomService` stays the only owner. `renderRadio()` sets the music, the static and the dial light
  from `switchedOff` plus the anomaly static count, so `SilentPayment`'s static still plays with the radio off.
  Wording is in `ShiftShared.COPY.Prompts` (RadioOff, RadioOn, Radio). Tested in Play: off, on, then anomaly static
  and back.
- **Office door.** `ShopFront.OfficeDoor` no longer has a prompt or a ClickDetector; both are backed up in
  `OfficeDoorInputs`. `ShopFrontService.watchDoor` checks the door every 0.15 s; there is no event for "someone is
  near". When a player, customer, staff NPC or anomaly entity comes within 5 studs, the door swings away from them,
  and it closes 1.5 s after nobody is near. Settings are in `ShopFrontConfig` (`DOOR_SENSE_*`, `DOOR_CLOSE_DELAY`).
  Tested in Play from both sides, and the door closed after the player left. Not tested with NPCs walking through.
- **Roadster driver.** Appdod-style check from the side with the door hidden: at the default 1.5 forward the driver sat
  in front of the seat, hugging the wheel. It is now `PoseForward = 0.6`, `PoseLift = 0.8` on both Roadster seats, and
  the driver sits upright in the bucket seat with hands at the wheel. The Estate and Saloon were checked the same way
  and are fine at the defaults.

## 2026-12-02 (Syu + Claude): wheels, driver pose, and research-based horror pacing (Gameplay, not published, not saved)

Follow-up to the entry below. Backups are in `ServerStorage.ScriptBackups.2026-12-02_BeforePlaytestFixes`: the
AnomalyCatalog, AnomalyDirector and AnomalyConfig scripts, `RoadsterWheels` and `RoadsterPhysicsWheels`, and the
old driver-seat CFrames as `*_DriverSeatCFrame` values.

**Wheels.** The earlier Roadster fix was wrong. The real fault: on 3 of the 4 Roadster wheels (FR, RL, RR) the rim
mesh faced inward, so from outside you saw the back of the rim, a black disc. All four wheels are now rebuilt from the
front-left wheel, turned 180° for the right side. This covers `VehicleTemplates.Roadster`, `RoadsterPhysics` (welds
re-pointed) and `RepairAssets.Wheels.Roadster`. Checked from both sides on the Roadster, RoadsterPhysics, Estate and
Saloon.

**Item 9: driver pose.**
- The Estate and Roadster interiors are left-hand drive, but their DriverSeat sat on the right, so the driver sat in
  the passenger seat with no wheel in front. Their seats are mirrored to the left (physics variants too), and
  `DriverDoor` is now `Door_FrontLeft`.
- `CustomerService.exitPoint` mirrors `EXIT_OFFSET` to whichever side the seat is on.
- Per-car tuning lives in DriverSeat attributes `PoseLift` and `PoseForward`, with CustomerConfig defaults. The
  Roadster uses `PoseLift = 0.6`, because at the default its head went through the roof.
- Checked by eye with `CustomerService.Board` on the Saloon, Estate and Roadster.
- Not yet checked: a full arrival, park and exit on the left side.

**Horror pacing from the research** (sources in the research summary in chat):
- **Shorter jumpscares:** Grab hold 1.6 → 1.1 s, Under hold 1.2 → 1.0 s.
- **Quiet start:** the optional Box and Bin scares only fire from customer 2 on (`HorrorShared.MIN_CUSTOMER`).
- **Lurker warning:** the Lurker now picks its spot and calls `kit.Warn`. Every client hears an electric crackle
  (`HorrorSounds.Warn`, Pro Sound Effects 9114237487) and the lights within 90 studs flicker for 6 s; the monster
  spawns after that. Client side: `HorrorController.flicker`, token-guarded, which re-enables only the lights it
  switched off.
- **Fake-out scares:** new `FalseAlarm` catalog event (Audio, from customer 2). A clank, a door bang or a chair drop
  plays 14–26 studs behind a player, with no monster. The template is `AnomalyTemplates.FalseAlarm`, with Pro Sound
  Effects assets 9116521880, 9113431334 and 9113768971.
- **Tested in Play:**
  - FalseAlarm played 23 studs behind the player.
  - The Lurker spawned at about 7 s, not at 0.
  - 13–18 of 28 lights were off during the warning, and all were back afterwards. The 8 generator lamps are off by
    design.
- **Not tested:** how it all feels in a full shift, and two players.

## 2026-12-02 (Syu + Claude): fixes for Appdod's playtest list (Gameplay, not published, not saved)

Appdod's list from #staff-chat, 2026-12-02. Backup: `ServerStorage.ScriptBackups.2026-12-02_BeforePlaytestFixes`. It holds
HorrorService, CustomerService, CarBodyService, CarBodyConfig, CustomerConfig, HorrorShared, HorrorController,
PromptController and the old Roadster wheel set. ShiftController, RepairController, RepairWheelController,
ShopClientConfig and ObjectiveHighlight were edited before that backup was taken.

1. **NPCs walking or standing in a sit pose.** Cause: the waiting-room bench mesh `Workspace.Garage.Seat` still had
   its own 4 Seat parts, sitting exactly on top of `Office.Waiting.Chair1-3`. A second copy of the bench, at the back of
   the garage (z 133), had 4 more. Any NPC that touched them was auto-seated, including a customer standing up from a
   chair. Fix: all 8 are now `Disabled`, and staff and retail NPCs have `HumanoidStateType.Seated` turned off
   (StaffService.spawnNpc, RetailCustomerService). Players can still sit on Chair1-3.
2. **Only the highlighted part shows a prompt.**
   - `ObjectiveHighlight.focusPrompts` hides the objective car's other prompts locally, by setting
     `MaxActivationDistance` to 0 and restoring it later. Inspect allows only the next wheel to check, then the scanner.
     Repair allows only the flat wheel, or the engine. Verify allows only that wheel, or the scanner.
   - Rules live in `ShopClientConfig.GUIDE.PROMPT_FOCUS`. Look under is always allowed.
   - Look under is enabled only when the customer complained about a leak: car attribute `LeakComplaint`, set by
     `HorrorService.Complaint(text, spec, vehicle)`.
   - The Look under prompts are now the Custom style. They used to draw a second, default Roblox prompt.
3. **Customer sinking into the bench.** `CustomerService.sitDown` raises the SeatWeld by `CustomerConfig.CHAIR_LIFT` (1.1).
4. **Tire looked unchanged.** The Roadster's rims were near-black and the same width as the tire, so the tire sidewall
   covered them and the wheel read as a black disc. The rims now use the Saloon's silver and are 0.07 wider than the tire.
   Applied to `VehicleTemplates.Roadster`, `RoadsterPhysics` and `RepairAssets.Wheels.Roadster`.
5. **Tire repair objective.** The RepairUI panel shows only the current step; the panel was shortened by 104 px.
6. and 7. **Objective and notices.** New `MainHUD.TopCenter` (top middle) holds the Objective with the Notice below it.
   Item-use and repair notices therefore show under the objective. `BottomLeft` is empty now.
8. **Look under camera in the grass.** The camera height came from the car pivot, not the floor, so it could end up below
   the shop floor and show the terrain. It now:
   - raycasts down to the real floor;
   - looks from the side the player is standing on;
   - stops before any wall, and stays between the car and the player's legs (`UNDER.FLOOR_REACH`, `WALL_GAP`,
     `BODY_GAP`, `CAMERA_MIN_OUT`).

**Tested in solo Play:**
- Prompt focus: one wheel prompt at a time, then the "Change tire" prompt on the flat wheel only.
- Tire job on a Saloon up to step 3: a single step shows at a time and the spare is correct.
- The objective shows at the top middle.
- Bench sit: tested by raising the weld by hand. It looks right; the code does the same thing.
- Look under on a test Saloon with a leak: camera at floor level, puddle and monster feet visible.

**Not tested:**
- Item 9 (NPC sitting in the car, driver pose): not changed. I couldn't get a lit shot of the driver.
- A staff NPC walking past the benches after the fix.
- A full tire job finished on a Roadster.
- Phone and two players.

**Found:**
- An arriving physics Estate gave up as `DriverStatus=Blocked` against `Workspace.Garage.Outside.Folder.Part` on the
  approach road.
- The first prompt-focus version used a weak-keyed table, so the hidden prompts were never restored. It's fixed: the
  table is strong now.

## 2026-12-01 (Syu + Claude): horror pass: jumpscares, oil-leak anomaly, trash chore, CCTV face (Gameplay, not published)

Why: the owner found the game had almost no horror feel. Before this pass no anomaly scared anyone on screen: the
Lurker grab was only a text notice. Research (Exit 8, Scary Shawarma Kiosk, night-shift anomaly games, horror pacing)
pointed to: quiet build-up and then a short sharp scare, scares hidden inside chores, and evidence that contradicts the
scanner. Scares are rationed: an optional scare needs a 70 s gap per player.

- **Jumpscare presenter (client).** New `ShopClient.HorrorController` and preplaced `StarterGui.HorrorGui` (Flash,
  Static, Veil). A scare plays a stinger, a short flash, camera shake, then a monster face 2-3 studs in front of the
  camera playing its `Jumpscare` clip, then a cut to black. Sounds: `ReplicatedStorage.Shop.HorrorSounds` (Sting =
  APM "Brute Force Sting 3" 1837950656; Hit / Wail / Heartbeat / Cut = Daily Sounds FX, synthesized, free). Each
  sound records its source in a `Source` attribute. Kinds and timings live in `ReplicatedStorage.Shop.HorrorShared`.
- **Server owner.** New `ShopSystem.HorrorService` (started in `ShopServer`), remote `Remotes.Horror`.
  `Scare(player, kind)`, `Opportunity(player, kind)` (chance + gap), `Complaint`, `MarkLeak`, `LookUnder`, trash chore.
  Director kit gained `Kit.Scare`; the Lurker grab now plays the `Grab` scare.
- **Oil leak (anomaly A6 `OilLeak` in `AnomalyDefinitions`).** The customer adds a leak line to the complaint
  (`WorkOrderConfig.LEAK_COMPLAINTS`, appended in `CustomerService.Arrive` via `HorrorService.Complaint`), but the
  scanner shows only the normal fault. Every car in a bay now has two preplaced **Look under** prompts
  (`Root.UnderPromptL/R` on all 7 `VehicleTemplates`, enabled with the panels in `CarBodyService`). Looking under
  drops the camera to the floor with a flashlight (`ReplicatedStorage.Shop.UnderLight`):
  - On a leaking car: a black puddle (`AnomalyTemplates.OilPuddle`), a heartbeat, and a monster's feet on the far side
    of the car. The feet vanish, the camera comes up into the monster's face, then the notice "Black oil is pooling
    under the car, but the scanner found no leak... Send it away."
  - On a normal car: "Nothing under there. The floor is dry."
  - Decoys: 20 % of normal customers also complain about a leak (`LEAK_DECOY_CHANCE`), so the check is needed, not a
    giveaway.
- **Delivery boxes:** opening one has a 30 % chance of a `Box` scare (`DeliveryService.Open`).
- **Trash chore:** every finished repair (`Repaired` attribute) drops a "Bag of old parts" beside the car (template
  `ServerStorage.TrashBag`, max 3 bags, notice `TrashReady`). Pick it up (it sits in the right hand) and **Throw out**
  at the preplaced `BinPrompt` on the two bins in `Workspace.Trash`: +$5 to the till, and a 40 % `Bin` scare. Dying
  or leaving drops the bag.
- **CCTV:** new event `CameraFace` (CCTV only): 1-2.5 s after you switch cameras, a monster face fills the lens (or
  stands 7 studs away) with a static burst and a power-down sound. `CctvAnomalyController` handles the `Face` kind.
  CCTV trigger chance 0.35 -> 0.45, gap 12 -> 10 s.
- Notices added to `ShiftShared.COPY.Notices`: UnderLeak, UnderDry, UnderBusy, TrashReady, TrashDumped, TrashFull.
  Backup: `ScriptBackups.2026-12-01_BeforeHorror`.
- **Tested in solo Play:**
  - all 5 sounds load
  - remote scare: flash, plus a monster 2.6 studs in front of the camera on screen
  - look-under on a leaking test car in bay 2 (video and still): the camera drops, the flashlight shows the puddle and
    the monster's legs, the face pops, the screen cuts to black, the notice shows, and the camera comes back
  - trash bag spawns on `Repaired`, pick-up with E, throw-out with E (bag gone, Bin scare fired)
  - CCTV face entry: head 2.2 studs in front of Cam01, facing it
- **Not tested:**
  - a full natural shift where `OilLeak` is rolled (the complaint line and puddle placement on a real parked car)
  - phone and touch
  - two players
  - the box scare from a real delivery
- **Known issues:**
  - A shop shelf placed next to the bins wins the E key (closer prompt), so the player has to stand on the bin's far
    side.
  - Look-under started during the shift-start intro camera is overridden by the intro.

## 2026-12-01 (Aizu + Claude): battery Step 04 is hands-on: fit the new battery from stock (Gameplay, not published)

- Step 4 "Fit a new battery from the rack" is no longer a Hold E. A new battery from stock hangs over the bay, turned
  the wrong way. Drag it over the tray (mouse anywhere / finger / left stick), turn it with Q / E (touch buttons, LB /
  RB), and let go when the ghost outline in the tray turns green (Space / SET IN / A also work). The label says what
  is wrong: not turned to fit, wrong way round (+ goes next to the red cable), or not over the tray. It lowers in and
  the old battery stays on the mat. Detail: [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md) "Step 04 as built".
- Stock: checked when the step starts (no battery -> "The rack has no battery..." and it does not start), taken once
  when the server accepts the set-in (car attribute `PartTaken`); `ProcedureService.Advance` skips its own take when
  `PartTaken` is set. Cancelling takes nothing and removes the new battery.
- Where: `ProcedureShared` (`PART_TAKEN_ATTRIBUTE`, step 4 `Game = "FitNew"`, `BATTERY.NEW_*` / `FIT_*`, `FitSign`,
  `FitPose`, `FitStatus`, `GAME_COPY.FitNew`); `RepairShared` (`GAMES.BATTERY_FIT`, notices `BatteryIn`, `NoBattery`,
  `TrayBlocked`); `BatteryBayService` (new battery make / pose / clear, `FitNew` handler, `playFit`, `Reset` and
  `StepDone` changes); `ProcedureService.Advance`; new `ShopClient.BatteryFitController` (registered in
  `RepairController`); `ShopClientConfig.BATTERY_FIT`. Instances: `RepairAssets.BatteryFitGhost`, bay `Tray.CameraFit`
  / `CameraFitFocus`, `ProcedureUI.Game.Fit` (status label) and `FitControls` (touch buttons). Backup:
  `ScriptBackups.2026-12-01_BeforeStep04`.
- Fixed in testing: the new battery's body was left at the template spot (its welds locked a wrong offset; the copy is
  now placed before parenting). Both the Step 03 and Step 04 controllers now place the camera before reading the mouse
  (Studio's test tool flips the camera to Custom, and the mouse was read through Roblox's camera for a frame: drags
  overshot; likely also the unexplained instant tilt in early Step 03 runs). The ghost's +/- marks were off its canvas.
- Tested solo Play: test car (refused when wrong way round, fitted exactly, stock 2 -> 1 once, re-press takes nothing,
  cancel takes nothing, no-stock refused, real `Advance` did not take a second one) and a natural shift (Steps 01-03
  skipped by a test script after the scan; prompt -> game -> fitted -> Step 05 Hold E -> Repaired, 12.6 V, bay reset,
  stock 2 -> 1 once, no errors). Settings restored, test scripts removed. Not tested: touch, gamepad, phone, second
  player, other cars, ghost marks in game, Step 03 replay after the camera fix.

## 2026-12-01 (Aizu + Claude): battery Step 03 tuned: smoother carry, warning before a knock, closer camera (Gameplay, not published)

- Asked for: same speed but smoother, a warning before knocking, a closer camera, a bigger bubble, a clearer line, more
  sound, a clearer knock. Detail: [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md) "Step 03 as built".
- Carry eases in and out (same 2.4 studs/s cap). Past the limit it now warns for 0.3 s (TIPPING!, pulsing bubble, red
  screen edges) and only knocks if you stay past it; the server checks the same window. Knock: second metal hit
  sound, red edge flash, harder jolt with a roll.
- Camera: FOV 50 -> 42, a little closer, aim follows the battery along the line (up over the wing, down to the mat).
  To stop the moving camera from tilting a still mouse, the grip point now moves with the world and only real mouse
  movement moves it; the cursor hides while dragging and a ring shows the grip.
- Level 1.45x bigger, kept on screen, bubble colour shifts amber -> red with the tilt. Dots bigger, brighter, outlined,
  with a fading trail behind the battery. New acid slosh loop while tilting (PSE 9114190684), louder scrape on the lip.
- Where: `ProcedureShared.BATTERY.TILT_GRACE_SECONDS`, `GAME_COPY.LiftOut.Carry.DangerState`; `BatteryBayService`
  `onCarry` (`overSince`, `KnockHitSound`); `ShopClient.BatteryLiftController`; `ShopClientConfig.BATTERY_LIFT`
  (CAMERA_TRACK / PUSH, CARRY_*, LEVEL_SIZE / EDGE, BUBBLE_SHIFT_FROM, DANGER_*, GUIDE_SIZE_*, TRAIL_*, TILT_SOUND_*,
  EDGE_*, GRIP_PIXELS, SCRAPE_TILT_SHARE). New instances: `ProcedureUI.Game.TiltSound`, `EdgeFlash`, `Trail`, `Grip`,
  outlines on the `Guide` dots; template `BatteryBay.Tray.KnockHitSound` (PSE 9116519635), `KnockSound` volume 1.
  Backup: `ScriptBackups.2026-12-01_BeforeStep03Tune`.
- Tested solo Play on a test car with the mouse: two full carries won with no knock; a still mouse held the tilt steady;
  a short overshoot did not knock, a held one did (screenshot checked); Backspace mid-drag restored everything; no
  errors; test script removed. Not tested: gamepad, touch, phone, a full shift after the tuning. Two early runs showed
  an instant huge tilt on grab; cause not found, not seen after the grip change.

## 2026-12-01 (Aizu + Claude): battery Step 03 is hands-on: carry the old battery out (Gameplay, not published)

- Step 3 "Lift out the dead battery" is no longer a Hold E. Grab the battery and drag it along a dotted line: straight
  up out of the tray, over the wing, down onto a green mat on the floor beside the car. It is heavy (max 2.4 studs/s).
  A bubble level above it shows the tilt; dragging off the line tips it. Past the limit (9 deg in the tray, 22 deg
  once clear, +3 grace) it knocks the bay, slides back 0.7 studs and you must grab it again. Letting go in the tray
  drops it back in; letting go once clear holds it where it is. At the mat it is set down (server poses it there).
  Gamepad: stick up carries, stick sideways tips. Detail: [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md).
- Where:
  - `ProcedureShared`: step 3 `Game = "LiftOut"`, `BATTERY.CASE_*`, `OUT_*`, `TILT_*`, `KNOCK_*`, `OutPath`,
    `OutPoint`, `ClearShare`, `TiltLimit`, `CasePose`, `GAME_COPY.LiftOut`.
  - `RepairShared`: `GAMES.BATTERY_LIFT`, notices `BatteryKnocked`, `BatteryOut`.
  - `BatteryBayService`: case joint home, floor probe (`CaseFloor`), side (`CaseSide`), `LiftOut` handler, `StepDone`
    (the battery is back in the tray once Step 04 fits the new one). `ProcedureService.Advance` calls `StepDone`.
  - Client: new `ShopClient.BatteryLiftController` (registered in `RepairController`), new `ShopClient.BatteryGameKit`
    (helpers now shared with `BatteryGameController`), `ShopClientConfig.BATTERY_LIFT`.
  - Instances: `BatteryBay.Tray.CameraLift` / `CameraLiftFocus`, `Tray.KnockSound`, `Tray.SetDownSound` (PSE
    9117555269), `RepairAssets.BatteryDropMark`, `ProcedureUI.Game.Level` (bubble level), `Game.Guide` (18 dots),
    `Game.GripSound` (PSE 9113579415). Backups: `ScriptBackups.2026-12-01_BeforeStep03`.
- Tested solo Play with mouse:
  - Full shift (forced Saloon + DeadBattery, restored after): Steps 01 and 02 played (after the helper move), Step 03
    carried out with a knock along the way, 03 -> 04, Step 04 Hold E put the battery back in the tray and stock went
    2 -> 1 once, Step 05 -> `Repaired`, 12.6 V, Electrical OK, bay reset. No errors.
  - Test car in Bay 1: set down on the floor (bottom on the floor exactly), knock in the tray, ~23 deg tilt held
    without a knock, Backspace halfway puts it back and restores camera / FOV / HUD.
  - Found and fixed in testing: bubble went to the low side; camera following the battery moved the line under a still
    pointer (follow 0.35 -> 0.1, tilt per pixel 0.3 -> 0.25); server judged tilt with its older position just past the
    lip.
- Not tested: gamepad, touch, phone, two players, other cars (only Saloon has a mount), set-down spot next to a wall
  or another car. The knock notice sits in the hidden HUD (same as the wrench-slip notice); the level says KNOCKED.

## 2026-11-30 (Aizu + Claude): battery bay uses real Creator Store models: battery, hex nuts, ring wrench (Gameplay, not published)

- Owner brief: replace the placeholder battery / nut / wrench with free Creator Store models after a script audit.
  22 candidates were inserted into `ServerStorage._BATTERY_ASSET_REVIEW` and scanned for scripts. One had 3
  ModuleScripts and was rejected. Picked:
  - "Car Battery" 5925343657 (BMWM3Competition), a textured "MAX POWER" mesh.
  - "Spanner/Wrench" 8467636587 (Oskarster), a 12-point ring combination wrench. Only its body was kept; the engraved
    text pieces were removed.
  - "its a nut" 14712768880 (caesuicat), a hex nut.
  No free terminal clamp exists, so the clamps stay ours (lead grey now). Full report:
  [BATTERY_ASSET_REVIEW.md](BATTERY_ASSET_REVIEW.md).
- Where:
  - Bay template: `BatteryBay.Battery.Body`, `*NutHex`; clamps, cover and cameras moved onto the mesh posts with weld
    C0s recomputed; +/- marks beside the posts; red cable sags.
  - New `RepairAssets.BatteryWrench` (the tire game keeps its own wrench).
  - `ProcedureShared.BATTERY.NUT_LOOK`, `ShopClientConfig.BATTERY_GAME.WRENCH_ASSET`, a smaller dial (0.8-1.15), and
    `BatteryGameController` uses both.
  - Backups: `ScriptBackups.2026-11-30_BeforeRealAssets`.
- Tested solo Play with mouse, one full shift: Steps 01 and 02 played with the new models (ring on the hex nut, clamps
  ended on their rest spots), then 03-05 Hold E. Battery stock went 2 -> 1 once, the car is `Repaired`, the bay reset,
  the rescan shows Electrical OK, and there were no errors.
- Not tested: battery lift / install / torque (Steps 03-05 not built yet), touch, gamepad, phone, two players.

## 2026-11-30 (Aizu + Claude): battery Step 02 is hands-on: cover flip + ratchet strokes (Gameplay, not published)

- Step 2 "Disconnect the positive terminal" is no longer a Hold E. Drag the red cover up: it hinges open and pops off
  onto its rest spot. Then the wrench works in a tight spot: it only swings inside a 120 deg arc (two red stops on the
  dial, a clunk when you hit one), so it is stroke anticlockwise to the stop, swing back, repeat. Stuck start, slip,
  ticks, rumble and the clamp lift are the same as Step 01. Detail: [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md).
- Where: `ProcedureShared` (step 2 `Game = "PosTerminal"`, COVER_* names/tuning, `CoverPose`, PosTerminal copy),
  `RepairShared` notice `PosTerminalOff`, `BatteryBayService` (cover state/pose/reset, `cover` action, PosTerminal
  handler), `BatteryGameController` (Cover stage, stroke stops), `ShopClientConfig.BATTERY_GAME` (STROKES, COVER_*,
  RUMBLE.Stop). New instances: `BatteryBay.Tray.CameraPos`, `Tray.CoverSound`, `ProcedureUI.Game.StopSound`,
  `Dial.StopLow/StopHigh`. Backups: `ScriptBackups.2026-11-30_BeforeStep02`.
- Tested solo Play with mouse in one shift: Step 01 then Step 02 end to end, step 2 -> 3, everything restored, no
  errors. Not tested: stick/touch strokes, + side slip, two players.

## 2026-11-30 (Aizu + Claude): battery Step 01 tuned: ratchet turning, stuck nut, ticks, rumble, new camera (Gameplay, not published)

- Owner tried Step 01: circling felt awkward, camera off, not enough feedback. Changes:
  - **Ratchet:** only anticlockwise turns the nut; swinging back just clicks (no undo), so short back-and-forth swings
    work as well as full circles. Slip is judged on forward speed only. Pointer near the nut centre counts less
    (no spikes), dial scales with screen height.
  - **Stuck nut:** the first 0.9 rad turn at 40% ("STUCK"), then it cracks free (sound, camera jolt, wrench twist).
    While stuck the wrench and view tremble.
  - **Feedback:** tick sound + flash each dial tick, ratchet clicks on the back swing (PSE 9116785204), wrench loop
    pitch follows speed, scrape while pulling the clamp, gamepad rumble (ticks, strain, break, slip, loose, lift,
    off), dial reads "SLIPPED" in red.
  - **Camera:** closer shot centred on the terminal, right of the left panel; slow push-in as it loosens. HUD
    (`MainHUD`, `GuideGui`) and other prompts hidden during the step, restored after.
- Where: `ProcedureShared` (BREAK_TURN/SHARE, WRONG_WAY_SHARE 0, `LoosenStep`, `TurnSpeed`, copy),
  `BatteryBayService.onTurn`, `BatteryGameController`, `ShopClientConfig.BATTERY_GAME`, `ProcedureUI.Game`
  (TickSound, BackSound, BreakSound, Dial.Fit), `RepairTemplates.BatteryBay.Tray.CameraNeg` (old CFrame kept as
  attribute `PreviousCFrame`). Backups: `ScriptBackups.2026-11-30_BeforeStep01Tune`.
- Tested solo Play with mouse (2 runs): ratchet swings (back swing undid nothing), break at 0.9, slip by fast scroll
  (SLIPPED, progress kept), tick/ratchet/scrape sounds and tick flashes playing, lift, step 1 -> 2, HUD/prompts/FOV/
  mouse restored, no errors. Not tested: rumble on a real pad, touch, the lowered wrench-loop threshold (changed after
  the last run), two players.

## 2026-11-30 (Aizu + Claude): battery replacement Step 01 is hands-on (Gameplay, not published)

- Battery job step 1 "Disconnect the negative terminal" is no longer a Hold E: wrench onto the nut, three
  anticlockwise circles (mouse / finger / scroll / stick; too fast and it slips, progress kept), then drag the clamp up
  off the post. Steps 2-5 still Hold E until the owner approves Step 01. Full detail:
  [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md).
- New: `ServerStorage.RepairTemplates.BatteryBay` (real battery, clamps, nuts, cables), `Root.BatteryMount` on
  Saloon + SaloonPhysics only, `ShopSystem.BatteryBayService`, `ShopClient.BatteryGameController`,
  `StarterGui.ProcedureUI.Game`. Changed: `ProcedureShared`, `ProcedureService`, `RepairService` (`PlayCustom`),
  `RepairShared` (game `Battery`), `RepairController`, `ProcedureController` (`SetGame`), `ShopClientConfig.BATTERY_GAME`.
  Backups: `ScriptBackups.2026-11-30_BeforeBatteryGame`.
- Tested solo with mouse in a real shift: complete, slip, stop + resume, partial lift falling back, step advance,
  everything restored after. Not tested: touch, gamepad, two players, last two small fixes in Play.
- Found, not fixed: service order task always says "Replace ... tire" even for a dead battery.

## 2026-11-29 (Syu + Claude): backlog sweep: doors, shopper reach, supplier van, host hand-over, CCTV Film, Estate + Roadster physics (Lobby + Gameplay, not published)

- **Lobby VIP text:** `LobbyCopy.Hud.VipHint` "4 spots are free. Spots 5-6 open when the host owns the VIP Car pass.",
  `SeatsLocked` no longer says "back row".
- **Car doors + trunk:** every door and the trunk/tailgate of Estate, Roadster, Saloon and SaloonPhysics has a
  preplaced `Body.<Panel>.Hinge.PanelPrompt` (attachment + ProximityPrompt, 18 in all). `CarBodyService` enables
  them only while the car is `InBay` and not `Leaving`, toggles Open/Close with the door sounds, and closes every
  panel when the car leaves. Hood stays automatic. Words in `ShiftShared.COPY.Panels`. Tested: tailgate opened to
  -75 deg, prompt text flipped, Leaving closed it and disabled the prompts.
- **Shopper pick-up:** new per-character `Reach` animation (right arm reaches forward at chest height; Action priority,
  only RightArm/RightForeArm weighted so Idle keeps the rest). Built from IK (`assets/characters_extras/reach_pose.lua`,
  `ReachPose` folders), uploaded with `upload_reach.py` (28 ids in `reach_manifest.json`, all approved), `Animations.Reach`
  on all 28 human templates. `RetailCustomerService.takeItem` faces the shelf, plays it, puts the item in the basket,
  stops it (`RetailCustomerConfig.REACH_*`). Tested: Reach played during SelectingProduct -> AddingToBasket.
- **Supplier van:** orders no longer drop from the sky. `DeliveryService` gathers orders for 3 s, a white Estate
  ("SupplierVan", `DeliveryConfig.TRUCK`) drives `Markers.SupplierRoute.In` (lane x -58, clear of the customer stop),
  stops at `Stop` (-66, 30) beside the delivery spots, unloads each box from its side, lingers 2 s and leaves by
  `Out`. Box data is still saved at order time; a server restart before the van arrives just shows the boxes.
  Tested: 2 orders, one van, arrived ~12 s, both boxes on spots, van left and was removed.
- **Host hand-over (owner chose "save to the old host"):** `EconomyService` remembers the workshop owner. After they
  leave, changes are sent to their profile with `PlayerDataService.SendWorkshop` (ProfileStore `MessageAsync`,
  only when changed, at most every `TycoonConfig.WORKSHOP_SEND_SECONDS` 15 s, and at once when the last player leaves).
  `PlayerDataService` applies the newest `Workshop` message on load (`WorkshopAt`). Nobody else can take the
  workshop over mid-shift (before, a late joiner could replace it); the owner rejoining gets the live workshop back.
  **Contract:** `PlayerDataService` changed in both places, code-identical (hash 2094789789). Tested: ProfileStore
  mock: 3 queued messages -> newest applied, older ignored, live message delivered to an active session; normal host
  economy unchanged. Not testable in Studio: a real host leaving with others staying.
- **CCTV Film:** item is back in the supply shop (`ItemConfig` in both places, code-identical, hash 1560097601).
  Every client keeps a rolling 12 s record of tracked figures (players + Customers folder). Using the film (item key
  or [R]/[X] on the monitor) makes the server spend it and the client replays the last 10 s on the camera: live
  figures hidden, ghost copies (walk/idle animated) follow the recording, feed shows PLAYBACK, then back to live; if the
  monitor was not open it opens for the replay and closes after. Tested: film spent, monitor opened, 3 ghosts moved,
  closed after 10 s.
- **Estate + Roadster physics:** `assets/vehicles/physics_convert.lua` rebuilds a physics car from any template
  using SaloonPhysics as the reference (validated: Saloon -> identical colliders, knuckles, attachments, 716.9 mass,
  16 constraints). Built `EstatePhysics` (FWD) and `RoadsterPhysics` (RWD), profiles in `PhysicsVehicleConfig.PROFILES`,
  mapped in `VehicleConfig.PHYSICS_TEMPLATES`. Fix found on the way: the base templates' wheel parts are anchored
  until mounted, the converter now unanchors everything. Tested: arrival 11.9 s (0.15-0.16 off), bay 1 reverse-in
  ~21 s (0.17 off, <0.4 deg), exit 16-21 s, no contact, no fallback; one 7.4 deg tilt seen once on Estate, not
  reproduced leg by leg.
- Read the Roblox physics docs the owner linked (Spring, Cylindrical, Hinge, mechanical constraints, network
  ownership); the build follows them (Cylindrical X slide + 90 inclination, ownership reclaimed after every unanchor).
- Backups: `ServerStorage.ScriptBackups.2026-11-29_BeforeCarPanels`, `_BeforeShopperReach`, `_BeforeSupplierTruck`,
  `_BeforeHostHandover` (both places), `_BeforeCctvFilm`.
- Still open: flat-tyre customers stay on non-physics cars; engine audio from `PhysicsSpeed`; multiplayer for all of the above.

## 2026-11-29 (Syu + Claude): rejoin button in the lobby, gameplay sends stray players to their shift (Lobby + Gameplay, not published)

- **Lobby:** the rejoin panel's "NO THANKS" is now **LATER** (closes the panel, keeps the rejoin pass). A preplaced
  `StarterGui.LobbyHud.BottomBar.RejoinButton` ("REJOIN SHIFT m:ss", copy of BrowseButton, LayoutOrder 0) stays in
  the bottom bar while the pass is valid; clicking it (or REJOIN on the panel) teleports straight back into the
  shift. Copy in `LobbyCopy.Rejoin.Decline` / `.Bar`; `LobbyClient` offer section.
- **Roblox limit:** "Join" on a friend cannot enter a reserved server (Roblox docs: following does not work into
  reserved servers), so clicking a friend who is in a shift cannot drop you into it directly.
- **Gameplay:** a player who lands on a public gameplay server (no teleport data) is no longer kicked with RJ01:
  `MatchSessionService.redirect` sends them straight into their shift if they hold a valid rejoin pass, otherwise to
  the lobby (kick only if that teleport fails, also via `TeleportInitFailed`). Rejoin arrivals from the gameplay
  place itself are accepted (`isRejoin` only); every other check is unchanged.
- **Contract:** the rejoin route check moved to `MatchStore.ReadRoute` (was `RejoinService.checkRoute`), used by the
  lobby and the gameplay. MatchStore is code-identical in both places again (len 8836, same hash).
- Backups: lobby `ServerStorage.ScriptBackups.2026-11-29_BeforeRejoinButton`, gameplay
  `ServerStorage.ScriptBackups.2026-11-29_BeforeRejoinRedirect`.
- Tested in Studio: `ReadRoute` against MemoryStore with test records (valid route returned; dead session, not a
  member and a departing pass all return nil and clear the pass); lobby panel → LATER → bar button with countdown →
  click hides it. **Not tested:** a real disconnect and rejoin (needs saved places and live servers), the
  public-server redirect (Studio accepts players without teleport data on purpose).

## 2026-11-29 (Syu + Claude): every car backs into its bay, service order waits for it, physics car drives home (Gameplay, not published)

- **All cars** (not only the physics Saloon) now use the reverse-in bay route and park nose out. The old route turned
  the car while sliding it into the bay and snapped it straight at the end, which looked crooked. Route code moved
  to `VehicleService.BayRoute` (settings `VehicleConfig.BAY_ROUTE_*`); old `BAY_LINEUP_OFFSET` /
  `BAY_APPROACH_OFFSET` / `BAY_TURN_ROOM` removed from ShiftConfig.
- **Leaving the bay:** `VehicleService.ExitRoute`: straight out 42.5, left turn radius 25 onto the departure lane
  (x −48.5), then `DeparturePath`. Planned against all collidable parts (2.9 to the rails, 2.1 to the fence with
  mirrors). `VehicleReleased` is now a physics state, so the Saloon drives itself home. `ShiftConfig.BAY_DRIVE_OUT` removed.
- Tree `Workspace.Tree.Tree.Mesh_AlpTrees4` at (−12.8, −7.5): both MeshParts set to `CarPassThrough` (their Box
  collision covered the departure lane; players still collide).
- **Service order sheet** only slides in once the car is parked (`WorkOrderController` uses `ObjectiveState.Parked`).
- **Objective while waiting** is spelled out: `WAIT · CUSTOMER GOING TO THE CAR` → `WAIT · CAR PARKING IN BAY n` →
  `INSPECT`; `WAIT · ALL BAYS FULL` when no bay is free (`BaysFull` car attribute while `BayService.WaitReserve` waits).
- Backups: `ServerStorage.ScriptBackups.2026-11-29_BeforeBayRouteAll`.
- Tested in Play: Roadster (old mover) full flow into bay 1, nose out, exact pose; objective texts in order; sheet
  hidden until parked. Physics Saloon exit from all 3 bays: 22 / 23 / 27 s, no contact, no fallback, 0.15 from the end.
  Not tested: an old-mover car leaving, a full repair-to-release flow, bays full.
- Still open for physics: Estate and Roadster conversion (Saloon was built by hand, no builder script), flat-tyre
  customers on physics, engine audio from `PhysicsSpeed`.

## 2026-11-29 (Syu + Claude): objective waits until the car is parked in its bay (Gameplay, not published)

- While the customer drives the car to its bay the objective is **WAIT** (no guide marker); **INSPECT** and the
  marker on the car only appear once it is parked. Two notices tell everyone what is happening:
  "{Customer} is parking the car in bay {n}. Wait until it stops before you start." and
  "The car is parked in bay {n}. You can start the inspection."
- The customer's accept line no longer says "Keys are in the car" (they drive it in themselves), e.g. "Okay. Okay,
  good. I'll park it in the bay for you, then I'll be inside." All four personalities changed.
- Code: `ShiftShared.IN_BAY_ATTRIBUTE` ("InBay") set on the car by `ShiftService.parkedIn` after both the physics and
  the old bay route; `ObjectiveState.Resolve` returns Wait while an Open order's car is not `InBay` and re-resolves
  when it changes; notices `CarToBay` / `CarInBay` in `ShiftShared.COPY.Notices`; lines in
  `CustomerConfig.PERSONALITIES.*.Accepted`. Backups `ServerStorage.ScriptBackups.2026-11-29_BeforeBayWait`.
- Tested in Play (Roadster on the old route, Saloon on the physics route): objective WAIT from accept until parked,
  then INSPECT; both notices fired at the right moments with the customer's name and bay number. The HUD itself was
  covered by the unclosed briefing in the test, so the look on screen was not checked.

## 2026-11-29 (Syu + Claude): physics Saloon backs into its bay by itself (Gameplay, not published)

- The physics Saloon now drives from the customer stop into its bay: forward-right 68° toward the fence, then reverses
  on an arc straight into the bay and parks **nose out**. A forward turn-in does not fit (rails leave 15.7 studs,
  the car turns at ~27); the route was planned against every collidable part (3.65 studs to the rails, ~2 to the fence).
  Leaving the bay is now forward. Detail: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md) "Bay leg".
- Driver fixes: reversing was unstable (wrong steering sign + short lookahead; now a 45-stud reverse ends 0.00 off);
  obstacle scan looks along the path and not past the end of the route.
- Changed: `PhysicsCarService.BayLegs`, `ShiftService.moveToBay` / `departFrom`, `VehicleConfig.PHYSICS_*`,
  `PhysicsDriver`, `PhysicsVehicleConfig.DRIVER.REVERSE_LOOKAHEAD`. Backups `2026-11-29_BeforePhysicsBay`.
- Tested in Play: all 3 bays (0.17 off, ≤0.37°, no contact), full customer flow into bay 1, drive out + departure,
  arrival unchanged. Not tested: repair/pay/release on a nose-out car in one go, quarantine, car lift, multiplayer.

## 2026-11-29 (Syu + Claude): Inspector's extra hint line, customers walk around the car (Gameplay, not published)

- **Inspector hint (gacha role, `ClassConfig.CLASSES.Inspector.Hint`):** the server works the hint out only for a
  player whose role has `Hint`, and sends it with the normal reading. Nobody else's client receives it.
  - Scanner: a sixth row on the Summary page, `ORDER CHECK`, reads `MATCHES ORDER` / `PLATE OFF` / `MILEAGE OFF` /
    `PLATE + MILES OFF`. Plate = every plate label on the car against the order's plate (catches WrongPlate and
    WrongLicensePlate, rear-only variant too). Mileage = odometer reading against the order (LowMileage). It says
    nothing about customer, CCTV or workshop anomalies, so `MATCHES ORDER` is not a clean bill.
  - Gauge: a new line under the verdict, `LOWEST: REAR LEFT` when a tyre is under `PRESSURE_GOOD_MIN`, else
    `ALL FOUR IN RANGE`. Shown when the reading finishes.
  - Code: `VehicleService.LowestWheel` / `PlateMatches`, `WorkshopService` (`recordHint`, scan + checkPressure),
    `ScannerController.rowsFor`, `GaugeController.show`. Copy in `ShiftShared.COPY.Scanner.Record` /
    `Labels.Record` and `COPY.Gauge.HintLowest` / `HintAllGood`.
  - Studio: `StarterGui.DiagnosticUI.Gauge.Lcd.Hint` (new label, a copy of `Verdict`), Gauge height 176 → 194;
    Scanner `LineTemplate` 28 → 26 px and list padding 4 → 3 so six rows fit (171 of 176 px).
  - Backups: `ServerStorage.ScriptBackups.2026-11-29_BeforeInspectorHint`.
  - Tested in Play: `LowestWheel` (RL at 9 psi), `PlateMatches` false on a car with a changed plate, `Has("Hint")`
    for Inspector; the gauge showed `LOWEST: REAR LEFT`; the scanner drew all six rows with the hint.
    **Not tested:** a real scan / gauge check on a customer car in a bay (the remotes were fired by hand), how it
    looks on a phone.
- **Customers walk around the car:** after climbing out (and walking back to it after accepting or declining)
  customers go round the car's front or back corner, sized from its bounding box, instead of walking into the
  bumper (the navmesh had not updated for the just-parked car). `CustomerService.goAroundCar`,
  `CustomerConfig.CAR_CLEARANCE` 2.5 / `CAR_PASS_MARGIN` 0.75. Tested in Play: around the front, ~2 studs clear,
  talk point in ~10 s. Not tested: the walk back to the car.
- Also today (see the entry below for the characters): drive pose baked into bones so there's no T-pose in cars,
  the original per-character walk styles back with speed matching, and the HUD money column moved to the top bar row.

## 2026-11-29 (Syu + Claude): new NPC characters (in-house pack) + 3 monster anomalies (Gameplay, not published)

**Characters.** The team's own Mixamo pack (`assets/characters_extras`, see its README for the pipeline) is now in
the game: 34 models and 142 animations (Idle / Walk / Run, Jumpscare / Hit for monsters, a generated Sit pose for
civilians and sheriffs), all uploaded to the game's group 225192202 through Open Cloud and approved.
- `ServerStorage.NpcCharacters.<Character>`: one rig per character (skinned `Body` mesh, HumanoidRootPart with
  HipHeight 2 so it stands like R15, Humanoid + Animator, `Animations` folder, invisible proxy parts `Head` /
  `UpperTorso` / `LeftHand` welded to the root so old code that looks for them still works, `TalkPrompt` on civilians).
- Customers and shoppers: `CustomerConfig.CHARACTERS` (26 civilians). `CustomerLooks.Pick` now returns
  `{ Character = name }`, `CustomerLooks.Template(look, fallback)` picks the template (falls back to the old StandIn),
  and `Apply` swaps the whole `Body` when a look changes (the "different person comes back" and window-reflection
  anomalies). Wired in `CustomerService.Arrive`, `RetailCustomerService.Spawn`, `RetailAnomalyCatalog.shopperFigure`.
- Staff: Mechanic = Male_42, Security = Sheriff_N (StaffRole kept). Lurker = Monster_06 (Vulnerable + Breath kept),
  new `AnomalyTemplates.BackLotMonster` = Monster_08 (8 studs), `AnomalyCctv.Monsters` = the 6 monsters for CCTV.
  Old templates backed up in `ServerStorage.TemplateBackups.NpcBefore_2026-11-29`.
- `AnomalyDirector`: `Kit.Spawn` now plays a spawned model's Idle and switches to Run/Walk while it moves
  (`Kit.Animate`), `Kit.Play(model, clip)`, `Kit.Force(id)`. The Lurker plays Jumpscare when it grabs and holds
  still 1.6 s before vanishing.

**New anomalies** (`AnomalyCatalog`, client drawing in `CctvAnomalyController`):
- **BehindYou** (CCTV only): on a camera that sees a crew member, a monster stands right behind them and follows them.
- **GlitchCustomer** (CCTV only, the shift's anomalous customer): on every camera the real customer is hidden and a
  copy jitters, snaps and flickers (Frozen variant lags behind); in person they look normal.
- **BackLotWatcher** (major threat): a monster at the fence across the road (`Markers.BackLot` 1-3, seen on Cam01 and
  through the open bays) + notice "Shut the bays". Bays shut within 22 s and kept shut 8 s -> it leaves ("has gone").
  Otherwise "Something got in" and the Lurker starts. Never fires while a customer is passing (bays are locked then).
- `ShopFrontService`: `IsClosed(id)`, `IsPassing()`, `OnChanged(cb)`; Studio-only `ServerStorage.ShopFrontDebug`
  (BindableFunction, like AnomalyDebug) to open/close shutters in tests.

**Checked in Play:** walker rig walks with MoveTo; BackLotWatcher both paths (shut -> left after 10.6 s, no Lurker;
open -> Lurker after 22 s); Lurker chases and grabs; BehindYou monster drawn behind the player on the CCTV client;
Glitch copy jitters while the real customer is hidden; a real shift customer arrived as Character_44_Female, walked
in and waited at AwaitingInteraction.
**Not checked:** a full customer visit through seat / bay / cashier on the new rigs, shoppers in a retail shift,
staff walking, GlitchCustomer fired naturally by the Director on an anomalous customer, multiplayer, phones.
**Watch:** right after upload one Idle clip failed with HTTP 502 from asset delivery (new assets still processing);
that track stays empty for that NPC. Should go away once Roblox finishes processing; re-check after publishing.

## 2026-11-29 (Syu + Claude): Endless Night best-nights board in the lobby + Endless title on the shift report (Lobby + Gameplay, not published)

Closes two open items from the gacha / item shop / Endless Night plan.

- **Lobby board:** `Workspace.EndlessBoard` (Model > `Board` part > `BoardGui` SurfaceGui) on the back wall above
  the filing cabinets, in line with the GACHA / SUPPLIES / ROLES signs (x -109.2, z 37.1, 8 x 5.4 studs). Paint
  backing, paper title strip, one `RowTemplate` cloned per entry, `Empty` line when there is nothing yet; the top 3
  are gold (`TopColor` / `TopCount` attributes on the template).
- **Service:** `ServerScriptService.EndlessBoard.EndlessBoardService` (+ `EndlessBoardConfig`: TOP_COUNT 5,
  REFRESH_SECONDS 60, wording), started by `Matchmaking.LobbyServer`. It only **reads** the existing ordered store
  `MatchConfig.ENDLESS_BOARD_STORE` (`ANOM_EndlessBest_v1`); the only writer stays the gameplay
  `ShopSystem.EndlessBoardService.Submit`, called by `ShiftService` when a run ends. Top 5 once a minute, names
  cached per server, title from `LobbyCopy.Hud.Modes.Endless`.
- **Shift report:** in Endless the report reads **END OF THE NIGHT** / **NIGHT REPORT** (`ShiftShared.COPY.Report`
  `EndlessTitle` / `EndlessDocTitle`, set in `ShiftController.renderReport` from `shift.Mode`). Night Shift unchanged.
- **Checked in Play:** board title, subtitle and empty line fill on start; 5 test entries render (gold top 3, long name
  cut with ...); forced an ended Endless state in gameplay: report shows the new titles.
  **Not checked:** real store data (Studio has DataStore API access off, so the read fails with a warning and the
  board shows the empty line), a real finished Endless run feeding the board.

## 2026-11-27 (Aizu + Claude): physics Saloon wired into the roadside arrival (Gameplay, not published)

Detail: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md) "Live arrival".

- **Scope:** Saloon customers (no flat tyre) arrive in the new `ServerStorage.VehicleTemplates.SaloonPhysics` and
  physically drive in. Bay, release and departure stay on the old mover with the car frozen rigid. Estate, Roadster
  and flat-tyre customers are unchanged.
- **Changed:**
  - `VehicleService`: Spawn, DriveAlong, groundOffset.
  - `VehicleConfig`: `PHYSICS_*`.
  - `ShiftService.serve`: physics approach path.
  - New `ShopSystem.PhysicsCarService`.
  - Physics modules: mass from parts, corners from the turning radius, sensor uses the car's collision group.
  - Saloon handling profile.
- **New in the place:**
  - `Arrival.PhysicsArrivalPath` 1–5. The old `ArrivalPath` is untouched.
  - Collision groups `CustomerCars` / `CarPassThrough`.
  - Two roadside trees (whose Box collision reaches into the road) set to `CarPassThrough`. Players still collide
    with them.
  - Backups in `ServerStorage.ScriptBackups.2026-11-27_BeforePhysicsArrival`.
- **Fixed on the way:**
  - Flung at spawn: release now waits 2 physics frames, and mass comes from the parts.
  - Old route too tight for a real turning circle: it crawled and stopped 3.9° off.
  - Car floated 0.56 in the bay: ride height now comes from the wheel colliders.
- **Tested (solo Play, with every template temporarily forced to the physics Saloon and the fault to DeadBattery;
  both restored):**
  - Arrival: ~12 s, stop 0.16 from the marker, 0.08 sideways, ≤ 0.56° off parallel, peak roll 0.6°.
  - Full visit through bay 1, release and departure; car removed.
  - No console errors.
- **Not tested:** a natural random Saloon customer, bays 2 and 3, quarantine, declined departure, multiplayer,
  phones. Wheels don't spin on the old-mover legs.

## 2026-11-27 (Aizu + Claude): physics car tuning pass (Gameplay, not published)

Detail and before/after table: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md) "Tuning pass".

- **Wheel colliders:** Cylinders → Balls centred 0.5 studs inboard. Flat cylinders made the car resist leaning like a
  box. Lean is now even and comes from the springs (2.25° at a firm sideways load). The inset stops the ball rubbing
  curbs.
- **Car:**
  - A lift-off zone in the pedal (`EngineBrakeThrottle`) blends engine braking in smoothly.
  - New `DriveAccel` / `BrakeAccel` / `CoastAccel` helpers.
- **Driver:**
  - The whole route's speed is planned up front, ramped down at 3.5 studs/s² before bends, speed changes and the stop.
  - Feed-forward + PI speed control through one rate-limited pedal.
  - Full-lock turn when the target is behind the car.
  - `OffRoute` safety stop.
  - Stuck handling presses to full throttle before backing off. After two tries it stays `Blocked`, and the count
    only resets past the stuck spot.
- **New test helper:** `ServerStorage.PhysicsLab.PhysicsLabTests` (`RunRoute`, `Obstacle`, `Spawn`, `Reset`).
- **Tested (solo Play):**
  - Throttle on/off switches 256 → 12 per lap.
  - Peak controller braking ~5 studs/s² (was 55 / 8).
  - Straight-line yaw 1.1°/s.
  - Stop 0.16 studs from target, heading 0.00°.
  - Steep ramp → retries, then `Blocked`.
  - Target behind → U-turn and stop.
  - Wall and 1.2 bar stops.
  - Four cars at 0.015 ms each.
- **Not tested:** multiplayer, phones. Still not wired into live customers.

## 2026-11-27 (Aizu + Claude): physics customer car prototype + AI driver, on a test track (Gameplay, not published)

Full detail: [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md).

- **Audit:**
  - Live customer cars are an anchored `Root` steered by AlignPosition / AlignOrientation. Their wheels are look-only
    Motor6Ds.
  - The jack / flat / wheel-change code moves `Root.CFrame` directly, so a physics car will need freezing while it's
    in a bay.
- **Prototype:** `ServerStorage.PhysicsLab.NPC_PhysicsVehicle_Prototype`, built from the Sedan, which looks the same.
  - Four cylinder wheel colliders, each on a CylindricalConstraint (suspension + drive motor) with a SpringConstraint.
  - Front steering knuckles on HingeConstraint servos.
  - An invisible body collision box.
  - A `BodyLift` VectorForce: it scales the car's gravity to 0.35, so suspension, dive and hill climbing feel like a
    car under Roblox's high gravity.
- **New modules** in `ServerScriptService.PhysicsVehicle`:
  - `PhysicsVehicleConfig`: per-model handling profiles and driver tuning.
  - `PhysicsVehicle`: throttle, brake, steer, park; RWD / FWD / AWD; server network ownership; one Heartbeat only
    while driving.
  - `PhysicsDriver`: look-ahead steering, curve, steering-lock and stopping speed limits, throttle/brake controller,
    obstacle box-cast, stuck recovery.
- **Test track:** `ServerStorage.PhysicsLab.TestTrack` (bump, curb, ramp, S-bend, U-turn, park box by a curb). Parent
  it to Workspace to use it. The live map is unchanged.
- **Tested (solo Play, measured):**
  - Level static stance.
  - Independent compression on curb and bump.
  - Ramp climb.
  - Steering with Ackermann; returns to centre.
  - Acceleration and braking with squat and dive.
  - Full autonomous route: stopped 0.05 studs from target, heading 0.08° off, 0.35 studs average off the line.
  - Stops for a wall (1.9 studs short) and goes on when it's cleared.
  - Recovers from a sideways knock.
  - Four cars at once: ≈ 0.013 ms per car per frame.
- **Not tested:** 2 / 4-player multiplayer, phones, the two-try stuck cap.
- **Not done yet:** connecting it to the live arrival, bays, departure or audio; the Estate, Roadster and Saloon.
  Production scripts and templates were not changed.

## 2026-11-26 (Aizu + Claude): car door open / shut sounds (Gameplay, not published)

- Clip: Pro Sound Effects "2007 Dodge Charger 6" (9113015345), driver-side door open then shut, 3 s.
  Cut by a loudness trace into two Sounds in `ReplicatedStorage.Shop.VehicleAudio`:
  - `DoorOpen`: region 0.6–1.3 s (the latch), volume 0.2.
  - `DoorClose`: region 1.95–2.9 s (the slam at ~0.12 s in), volume 0.15.
  - Both roll off InverseTapered 8–90. Levels were matched to the engine start clip.
- `CarBodyService.openDriverDoor` (server) clones the open sound onto the door's `Hinge` part when the door
  opens. It clones the close sound `DOOR_CLOSE_SOUND_DELAY` 0.38 s after the door starts shutting, so the slam
  lands as the 0.5 s close tween ends. Each clone is destroyed when it ends.
  - This covers both getting out (`Alight` / `CustomerExiting`) and getting in (`Board`).
  - The Sedan has no hinged door, so its sounds play from the car's `Root` with the same timing.
  - The open sound plays once even when `Alight` and the `CustomerExiting` watcher both fire (`DoorOpen` flag).
  - Settings are in `CarBodyConfig`: `SOUND_FOLDER`, `SOUND_ROOT`, `DOOR_SOUNDS`, `DOOR_CLOSE_SOUND_DELAY`,
    `DOOR_SOUND_LIFETIME`.
- **Tested in Studio Play (solo):**
  - A real roadside arrival (Estate): the open sound played on the hinge as the customer got out, and the
    close sound ~2 s later.
  - `Board` on the same car: the client heard both. The open sound was at 0.77 s in its region and the close
    sound at 2.12 s, right on the slam.
  - A Sedan copy with `Alight` called twice: one open and one close sound, both on `Root`.
  - No sound clones left behind and no new errors.
- **Not tested:** hearing the mix by ear, a live server with several players, and a customer boarding through
  the real job flow (the `Board` call was made by test script).

## 2026-11-26 (Aizu + Claude): one-word objective + single guide marker, prompts beside their target, retail from Shift 02, car engine audio (Gameplay, not published)

Backups of every script touched, and of MainHUD: `ServerStorage.ScriptBackups.2026-11-26_BeforePolish`.

- **Objective = one word.** `MainHUD.TopLeft.Objective` keeps `Title` + `Line1` only; `Line2`, `How` and `Next`
  (the "THEN:" line) were deleted. Words in `ShiftShared.COPY.ObjectiveWords`: OPEN, WAIT, TALK, INSPECT,
  REPAIR, VERIFY, CALL, DECIDE, SHOP, STOCK, REPORT. `ObjectiveHelp` / `ObjectiveThen` were removed; the old
  `COPY.Objectives` sentences are now unused but kept.
- **One guide target.** New client module `ShopClient.ObjectiveState`:
  - `Resolve()` returns the word key and the one target, read only from replicated state: `Shift`,
    `WorkOrder` (Status, `Checked`, `Scanned`, Finding), `ShopOpen`, `Shoppers`, the customers' `State` /
    `OrderId` attributes and their `TalkPrompt`.
  - `Watch()` re-resolves on those changes, coalesced with `task.defer`. No polling.
  - Targets:
    - INSPECT: the next unchecked wheel (FL, FR, RL, RR, the same order as the service-order checklist), then
      the hood for the scan.
    - REPAIR / VERIFY: the flat wheel, or the hood for battery and radiator jobs.
    - TALK / CALL / DECIDE: the customer.
    - SHOP: a shopper whose till prompt is on.
    - OPEN: the shutter panel.
    - WAIT / STOCK / REPORT: no target.
- **Guide drawing.** `ObjectiveHighlight` was rewritten to `Set(key, target, visible)`:
  - One Highlight on the target.
  - One arrow `ReplicatedStorage.Shop.UIAssets.GuideMarker` (BillboardGui) above the target's top.
  - An edge arrow `StarterGui.GuideGui.Edge` when the target is off screen. Its render step is bound only while
    a target exists.
  - Hidden while the HUD is covered (briefing, report, service-order card) or the repair UI is open. It drops
    the target when the target is removed.
  - For OPEN, the existing "SHUTTER PANEL ▼" billboard is used as the arrow. `ShopGuideController` is now just
    `Show(on)`, driven by the guide.
  - Settings: `ShopClientConfig.GUIDE`.
- **Prompts beside their target.** `MainHUD.BottomLeft.Prompt` moved into a new `MainHUD.PromptAnchor` (with
  its own `Fit` UIScale). `BottomLeft` keeps the notices.
  - `PromptController` keeps every shown Custom prompt as a candidate and shows only the nearest one. It
    switches only when another is `SWITCH_MARGIN` 1.5 studs closer, and never while one is held.
  - The box is placed on screen next to the prompt's attachment or part, every frame, only while shown.
  - It is kept inside the screen edges. On touch, it also stays clear of the joystick, the jump button and the
    bottom strip (`TOUCH_SAFE_*`).
  - Tapping or clicking the box still holds the prompt. Settings: `ShopClientConfig.PROMPT`.
- **Retail from Shift 02.** `ShiftConfig.RETAIL_UNLOCK_SHIFT = 2`. `RetailCustomerService.Unlocked()` uses
  `shift.Number`, and Endless mode always counts as unlocked.
  - It gates the shopper spawn loop and the service customers' basket shopping (`HybridShop`).
  - Shelves, stock, the supplier and the till code are unchanged.
- **Engine audio.** The server only sets the car attribute `Engine` (true/false):
  - On at spawn.
  - Off when the customer gets out (`VehicleConfig.ENGINE_OFF_STATES`), when the customer alights in the bay,
    and on quarantine fade.
  - `ShiftService.drive` turns it on and waits `ENGINE_START_DELAY` 1.3 s before moving.
  - The server no longer plays `EngineSound` itself.
- **Client audio.** New `ShopClient.VehicleAudioController` plays, per car, from the car's `Root`:
  - The start clip, then the `EngineSound` idle loop. Its pitch (1 → 1.5) and volume (0.7 → 1.25) follow the
    car's measured speed.
  - The stop clip, then a fade-out.
  - Clips are in `ReplicatedStorage.Shop.VehicleAudio`: `EngineStart` / `EngineStop`, both PSE 9125345260
    (1987 Jeep Wrangler start / idle / off). Regions are 0.2–2.0 s and 5.0–6.6 s, picked from a loudness
    trace.
  - Roll-off is InverseTapered 12–160 studs. Settings: `ShopClientConfig.VEHICLE_AUDIO`.
  - A single Heartbeat connection runs only while some engine is on or fading. Entries are cleaned when a car
    is removed.
  - No brake or tire-roll sounds: only hard skids exist among licensed sounds (see open items). Door sounds
    were added afterwards (next entry).
- **Studio-only debug:** `ServerStorage.ShiftDebug` (BindableFunction). `Invoke("Skip")` ends the current shift
  before its next customer. `Invoke("Info")` returns {Number, Ended, Retail}.
- **Tested in Studio Play (solo):**
  - Every word and target, including the off-screen arrow on CALL:
    - The real flow covered OPEN, WAIT, TALK and INSPECT, then CALL, DECIDE and back to WAIT.
    - The other states were set on the client: wheel order, hood for the scan, REPAIR / VERIFY for tire,
      battery and radiator.
  - Prompt placement: the box sits 28 px right of the target's screen point (shutter, customer, call-back).
    Walking away hides it. On the shutter's OnePerButton prompts the box always matches what E triggers.
  - Shift 01 had no shoppers in 60 s; before this change they came after 14–24 s.
  - Shift 02 had shoppers with baskets. One was rung up at the till: bank $0 → $30, 1 sale. Shift 03 also has
    retail.
  - Audio, measured on the client:
    - Arrival: idle, up to 1.5× while driving, back to idle at the curb, then stop clip + fade when the
      customer gets out.
    - Bay drive: start clip, idle, stop clip after parking.
    - Release departure: start, reverse out, drive off, car removed with no car sound left playing.
  - Roadside stop, bay 1 route, reverse out and departure all ran in the full visit (the order was marked
    repaired by a temporary test script).
  - Phone (iPhone 17 Pro simulator, 750×381): HUD word and prompt beside the shutter button, screenshot checked.
  - No new errors.
- **Not tested:**
  - A real touch screen. The simulator reports a keyboard, so the touch-safe placement wasn't exercised.
  - Gamepad.
  - Multiplayer: each player's guide reads shared state, so it should stay in sync, but this wasn't run with
    two players.
  - The quarantine fade audio.
  - Bays 2 and 3 in a live visit (checked by script yesterday).
  - Hearing the mix by ear.
- **Seen while testing (not changed):** teleporting a character right next to a customer can make the engine
  show the Talk prompt for one frame and then hide it. Walking up is steady.

## 2026-11-26 (Aizu + Claude): customer cars pull over along the road (Gameplay, not published)

- Customer cars used to stop crosswise to the road, nose into the garage. They now park along the curb,
  facing the way they drove in, as Aizu drew on a screenshot.
- `Markers.Arrival.CustomerVehicleStop` now faces -Z; its position is unchanged (-70, 86). The FutureFootage
  CCTV anomaly reads the same marker, so its fake car matches.
- `ArrivalPath` 1..3 moved to (-48, 138), (-58, 118), (-70, 103), so the car leaves the lane and runs straight
  along the curb into the stop.
- Bay route (`ShiftService.moveToBay`): if the bay's lineup point is less than `ShiftConfig.BAY_TURN_ROOM` 14
  ahead of the car, it first reverses straight back along the curb (`REVERSE_SPEED`), then drives forward and
  turns left into the bay. Bay 1 needs no reverse; bay 2 backs up to z 100.5 and bay 3 to z 124.7. The parked
  pose in the bay is unchanged (it comes from the bay spot).
- The customer gets out of the right-hand driver door on the road side (EXIT_OFFSET is relative to the car)
  and walks round the front to `CustomerTalkPoint`.
- Tested in Play:
  - A real shift (service window opened) brought car 1 in along the new path. It settled at (-70, 86) facing
    -Z, and the customer reached the talk point. Screenshot checked.
  - A script drove a Sedan from the stop to bays 1, 2 and 3. Each ended exactly on its spot facing -X; the
    path stayed between x -116 and -70 and z 62.5 to 124.7, with no collidable parts in that strip.
  - No new errors.
- Not tested: a full visit with an accepted order (the real bay drive with the customer seated), and a live
  server.

## 2026-11-25 (Syu + Claude): intro spots match the lobby, cars drive properly, objectives, web shop, queue, driver visible (Lobby + Gameplay, not published)

- **Intro spots = lobby seats:** the lobby now writes each player's car seat into the match record
  (`CarService` -> `record.seats[userId]`, optional field, contract VERSION unchanged). Gameplay
  `MatchSessionService` sets the player attribute `LobbySeat` before spawning them, and `ArrivalService` puts
  them on the same spot. The gameplay van got `ArrivalVan.WorkSeats.Seat1-6`, copied from the lobby car (same
  van model, same local offsets and crouch / stand poses); the old 3 work seats were removed (interior seats
  stay in `Seats`). `ArrivalConfig`: WORK_SPOTS 6, SLOTS 9, cashier 7, chair 8, wander 9 (only for players
  without a lobby seat, e.g. Studio tests). Owner chose this over Aizu's 4 = cashier / 5-6 = sit + wander.
- **Cars no longer clip the building, sit on the ground, move smoothly:**
  - Route into a bay: line up straight outside the gate first (`ShiftConfig.BAY_LINEUP_OFFSET` 46), then drive
    straight in; backing out goes 48 (`BAY_BACK_OUT`). Measured overlap with the building on the way into bay 1:
    old route 11 samples, new route 0; back-out and departure 0.
  - Height follows the ground under the car (raycast each frame, `VehicleConfig.GROUND_*`).
  - While driving, the car is unanchored and moved by preplaced `Root.DriveAlign` / `Root.DriveTurn`
    (rigid, server-owned, collision group `DrivingCar` that touches nothing), so clients get smoothed physics
    replication instead of choppy anchored teleports. Parked cars are anchored exactly as before.
- **Customer visible while driving to the bay:** every car template has an invisible `DriverSeat` (welded,
  no touch); `CustomerService.rideToBay` seats the customer there (their Sit animation plays) instead of moving
  them to `ServerStorage.RidingCustomers`, and stands them up at the door after parking.
- **Objectives:** the top-left box now has a how-to line (yellow) and a "THEN:" line for every step
  (`ShiftShared.COPY.ObjectiveHelp`, `MainHUD.TopLeft.Objective.How / Next`). New client
  `ObjectiveHighlight` outlines what to work on (`UIAssets.ObjectiveHighlight`): the car while finding the
  fault, the flat wheel, the hood for battery / radiator, the new wheel to check.
- **Gauge vs battery panel:** the procedure panel hides while the tire change, the gauge reading or the scanner
  is on screen (`ShopClientConfig.PROCEDURE_BLOCKERS`).
- **Cashier queue:** 6 spots, starting right behind the person paying and running back along the wall, each
  facing the one ahead (`Markers.Retail.Queue`), clear of bay 1's car lane.
- **Laptop:** the desktop now scales up to fill the laptop screen (`LAPTOP_FIT_CEILING`); the shop is restyled
  as a plain web page (light page, site header, link menu, white product rows, web buttons; paint tags removed
  from that page only; colours `ShopClientConfig.WEB_*`).
- Briefing now says the cameras are on the office laptop.
- Tested in Play: player on WorkSeats.Seat1; bay 1 route / back-out / departure clean; customer stand-in stays
  seated for the whole drive; objective text + highlight on the flat wheel; web shop render. Not tested: a real
  lobby -> gameplay teleport with several seats, smoothness on a live server, a full customer visit with the
  seat, the queue with many shoppers.

## 2026-11-25 (Syu + Claude): laptop desktop OS, tire-change hints, one player per wheel, cashier reach (Gameplay, not published)

- **Laptop is a desktop now ("JOTHEM 97", our own late-90s look):** the laptop prompt zooms the camera into the
  screen, boots (logo + bar), then shows a desktop: wallpaper, icons (Parts Shop, Cameras), taskbar with SHUT DOWN
  and the shift clock. **Parts Shop** opens a browser window ("WebSurfer"): the address types itself
  (`http://www.jothem-supply.com/orders`), a load bar runs, then the shop page appears inside the window; X or
  Backspace closes the window. **Cameras** opens the CCTV feed; exiting it returns to the desktop.
  - New owner `ShopClient.LaptopController` (prompt `ShopPrompt`, camera move, screen fit, boot / desktop /
    browser / camera states, close keys). `WorkshopShopController` now only draws the shop page
    (`Show` / `Hide`); `CCTVController.Open(onClosed)` added.
  - UI preplaced in `WorkshopShopUI.Dim.Os` (Boot, Wallpaper, Icons.IconTemplate with one glyph per app,
    Taskbar, Browser with TitleBar / AddressBar / Content / StatusBar). The shop `Panel` moved into
    `Browser.Content` (Fit 0.6625, its own X hidden). Wording `ShiftShared.COPY.Laptop`; apps and timings
    `ShopClientConfig.LAPTOP_*`.
  - The CRT box on the office counter (`ShopSetup.Office.CctvMonitor`) is removed: cameras are on the laptop.
    The buyable CCTV Monitor decor still opens the cameras directly.
- **Tire change hints:** nut step text per device (PC: scroll down or circle the mouse; phone: draw circles;
  controller: spin the left stick). PC can now tighten with the **mouse wheel** (`NUT_SCROLL_STEP` 1.1 rad per
  notch; scrolling too fast still slips).
- **One player per wheel:** a second player at a wheel someone is changing gets "Someone is already working on
  that." The helper / hold-the-tire join was removed (`RepairService.joinHelper` deleted).
- **Cashier reach:** customer `TalkPrompt` 9 -> 12 studs (`CustomerTemplates.StandIn`), so the customer at the
  window can be talked to from behind the counter.
- Tested in Play: laptop boot, desktop, browser load into the shop, Cameras and back to the desktop, Shut Down
  restores the camera; no errors on start. Not tested: buying through the browser, mouse-wheel nut turning in a
  real wheel change, the busy lock with two players, talking to a customer from inside.

## 2026-11-25 (Syu + Claude): wheel change uses the car's own wheel, auto wrench, service order to-do, shutters (Gameplay, not published)

- **Own wheel:** the line-up / bolting view showed the stock `SpareWheel` and only swapped to the real wheel at the
  end. New library `ReplicatedStorage.Shop.RepairAssets.Wheels.<Template>.Wheel<FL|FR|RL|RR>` (copies of the
  `VehicleTemplates` wheels, anchored, no joints). `RepairService` sends `template` + `key` to the client;
  `RepairWheelController` shows that wheel; `VehicleService.FitWheel` fits it too (spare only as fallback). If a
  template's wheels change, refresh that folder as well.
- **Wrench:** reaching the lug-nut stage equips the wrench (`ToolService.Equip`), and with the wrench in hand the
  socket seats on the current nut by itself; the player only turns.
- **Service order:** the step to do next is highlighted (yellow fill, red text, "TO DO" tag: first unchecked
  inspection item before a diagnosis, then the next repair task); finished rows are greyed. Labels use the full
  row when there is no value and shrink to fit (12-19) instead of "..." (`WorkOrderController.setLine`,
  `ShopClientConfig.ORDER_*`, `ShiftShared.COPY.Order.TaskNext`).
- **Bay shutters:** no longer locked for the whole customer visit, so players can shut them when an anomaly shows
  up. They lock only while a car is driving through (`ShopFrontService.SetPassing`, called around every
  `ShiftService.drive`), and every drive first waits for the shop to be open again.
- Tested in Play: fitted wheel = the car's own wheel parts; service order render with the highlight; no errors on
  start. Not tested: a full hands-on wheel change with the auto wrench, closing shutters mid-customer.

## 2026-11-25 (Syu + Claude): live-server fixes: attached wheels, smoother driving, CCTV with streaming, retail racks (Gameplay, not published)

Found from a live test with Aizu. Gameplay has StreamingEnabled (min radius 64), and Studio hides what it breaks.

- **Wheels left behind / floating:** spawned cars had their wheels as separate anchored parts, moved by the server
  every frame apart from the body; on a live server the two streams drift and wheels end up hanging in the air.
  Now `VehicleService.mount` welds each wheel to its `Tire`, and the tire hangs off `Root` by a `Motor6D`
  (`ShiftShared.WHEEL_MOTOR`, attributes Axle / Up / Radius / Front). `Spawn` mounts all four, so a car is one
  assembly. The server no longer spins wheels (WheelSpin is now only used by the intro van).
- **Natural driving:** new client `ShopClient.WheelController` sets `Motor6D.Transform` from how each car in
  `Workspace.Vehicles` really moves: wheels roll with distance, front wheels steer from the turn rate
  (`ShopClientConfig.WHEEL_BASE/STEER_MAX/STEER_SMOOTH`); flat wheels do not roll. `VehicleService.DriveAlong`
  rounds every corner of a route into a curve (`VehicleConfig.DRIVE_CORNER_RADIUS` 7, `DRIVE_CORNER_STEPS` 8),
  so cars arc instead of pivoting on waypoints.
- Vehicle templates, repair and retail assets, decor templates, the intro van and the tire stacks are
  `ModelStreamingMode = Atomic` (a model arrives whole).
- **CCTV [F] did nothing live:** `Markers.CCTV` was a Folder of loose parts that streamed in late; the controller
  read them once, found none, and `open()` returned. It is now a Persistent Model; the controller also adds cameras
  that arrive later (`ChildAdded`, map redrawn) and calls `RequestStreamAroundAsync` on the selected camera so the
  far views have geometry.
- **Retail racks:** `Markers.Retail.StartLayout` moved off the bay 1/2 walkway (they stood in front of the bays'
  own shelving) to the bay 3 back wall, flush: Fluids z 117, Parts 121.5, Tools 126, Tire display 107.5; Battery
  stand in the free gap of bay 2 (z 91.5). Each marker has `Was` = its old spot; `DecorationService.relocate` moves
  saved racks still on those spots (tolerance `DecorationConfig.RELOCATE_TOLERANCE`).
- Tested in Play: spawned car drives a cornered route with wheels on and turning; flat, jack, remove wheel, fit
  spare all keep the wheel on its hub; racks seed in the new spots. Not tested: a live server, the full customer
  arrival, the intro van (still the old wheel spin), wall clock `Face` infinite-yield warning (seen in output).

## 2026-11-25 (Syu + Claude): lobby car panel width, gacha/supplies/roles boards for real players (Lobby, not published)

- **Car panel:** `LobbyHud.CarPanel` 360 -> 420 wide; the START / OPEN TO ALL / GET OUT row (328 px) no longer runs
  past the right edge. Buttons 108 / 150 / 98.
- **Boards did not open for teammates (Aizu):** the lobby has StreamingEnabled, and `LobbyClient.bindBoard` waited only
  10 s for each board and looked for its prompt and `Zone.Trigger` once. In Studio everything is there at once; on a
  live server the parts stream in later, so binding gave up and neither the prompt nor the floor pad opened anything.
  Fix: `RoleBoard`, `GachaBoard`, `SupplyBoard` are `ModelStreamingMode = Persistent`, and `bindBoard` runs in its
  own thread and waits (no timeout) for the board and its prompt.
- Tested in Play: panel layout, standing on the gacha pad opens `GachaScreen`. Not tested: a live server with a
  second player (needs a publish by the owner).

## 2026-11-25 (Syu + Claude): CCTV zoom, night vision, 2 more cameras, HUD coin fix, intro driver (Gameplay, not published)

- **CCTV bar:** `CCTVUI.Screen.TopRight` moved to the top edge ({1,-20},{0,12}), level with the camera title.
- **Zoom:** Z / X (held), mouse wheel, RT / LT, and new `+` / `-` buttons in `LookPad` (`ZoomIn` / `ZoomOut`,
  top corners of the pad, for phones). Zoom is per camera, 1x-4x (`ShopClientConfig.CCTV_ZOOM_MIN/MAX/RATE/WHEEL`),
  pan slows down while zoomed. Readout `Feed.Mode` ("ZOOM 2.6X").
- **Night vision:** N / L3 or the new `TopRight.NightButton`. Swaps `Lighting.CCTVGrade` for `Lighting.NightVision`
  (green, brighter); the choice stays on between opens; both effects go off when the monitor closes.
- **Brighter feed:** `CCTVGrade` Brightness 0.03 -> 0.12, Contrast 0.18 -> 0.10.
- **New cameras:** `Markers.CCTV.Cam05` "Cashier" (office wall, looks at the counter) and `Cam06` "Bay 1 Gate"
  (on the header above gate 1, looks at the apron in front of it). Keys 5 / 6 select them directly.
- **Cameras sit on walls now:** every marker was snapped 1.5 studs off the wall behind it, and each has a visible
  body in `ShopSetup.CCTVCameras` (housing, hood, lens, red LED, arm, wall plate; no collision, no query). Cam03
  (waiting room) was floating in the middle of the room and moved to the east wall; Cam01 moved onto the facade corner.
- **Site map:** tags that would overlap are pushed down (`buildMap`), so CAM 03 / 05 / 06 stay readable.
- **HUD:** coin pill now uses the cash pill's image and width floor; both right-aligned (`MainHUD.TopRight`).
- **Intro:** when the van parks in bay 1 or 3, the NPC driver is shifted with it (`ArrivalService.park`).
- Copy in `ShiftShared.COPY.Cctv` (Night, Zoom, NightOn, new hints).
- Tested in Play: bar position, zoom (keys), night vision toggle, Cam05 / Cam06 views, map tags, coin HUD.
  Not tested: mouse wheel and gamepad zoom, phone layout of the +/- buttons, full intro with a bay 1 teleport.

## 2026-11-25 (Syu + Claude): laptop shop, deliveries as boxes, intro cinematics (Lobby + Gameplay, not published)

- **Order laptop (gameplay):** `ShopSetup.Office.OrderDesk` in the office corner by the door (where Syu put a
  marker): `DeskBox` + `DeskTop` (simple wooden box, per Syu) and `Laptop` = Creator Store "old laptop off"
  (15497965997, no scripts; Syu set its facing by hand). Earlier free models (a gothic desk and a "DJ laptop") both hid
  a `Runtime` script with a RemoteFunction/ScreenGui despite "No scripts" in their description; they were stripped
  and then replaced. `Laptop.ScreenAnchor` (invisible part on the display, Up = screen normal, size = display)
  carries `ShopPrompt`, the `PartsRack` tag (server reach check) and attributes `CameraDistance` 1.75 /
  `CameraSeconds` 0.6. The old `Front.ShopTerminal` box was deleted; `Build.Blocked.Terminal` moved to the desk.
  `WorkshopShopController`: opening tweens the camera to face the display, then projects the anchor's corners and
  sizes `Dim` to that rectangle (dark backlight from `Dim` attribute `ScreenTransparency`), with `UIFit` now fitting the
  panel inside `Dim` (floor 0.2), so the shop UI sits inside the laptop screen; closing restores `Dim` and the camera.
- **Deliveries as boxes:** new `ShopSystem.DeliveryService` (+ `Shop.DeliveryConfig`) owns pending deliveries in workshop
  section `Deliveries` (saved; reset with an Endless run). Parts (`UpgradeService.buyPart`), supplier stock
  (`ProductInventoryService.Order`) and decor (`DecorationService.Buy`) now charge, then `Ship` a box instead of adding
  the goods; capacity checks count unopened boxes. Boxes are clones of `ServerStorage.DeliveryBox` (cardboard, hold-E
  `OpenPrompt` 1.5 s) dropped from 14 studs onto `Markers.Delivery.Spot1-8` (forecourt in front of the office, stacked
  when full) under `ShopSetup.Deliveries`. Opening calls the handler each service registered (`Register`: rack /
  backroom / decor storage) and notices `DeliveryOpened` / `DeliveryRackFull` / `DeliveryBackroomFull` /
  `DeliveryStorageFull` (new keys in `ShiftShared`). Upgrades, staff, lifts and tools stay instant.
- **Gameplay intro cinematic:** `ArrivalService` publishes `Shop.State.IntroPhase` (Work, Owner, Leave, Done);
  workers are stood up before the van moves and players are released 3.5 s into the Leave shot.
  `ArrivalController` drives a scriptable camera from `ArrivalConfig.SHOTS` (van-relative: wide shot of the crew with a
  slow dolly, then tracking the owner, then tracking the van out of the gate; smoothed every frame), hides the HUD
  (`HudCover` "Intro"), and hands the camera back at Done.
- **Lobby departure cinematic:** `DepartureFade` cuts to a wide shot of the crew's van (`TransitionConfig.SHOT_*`,
  car-relative) with a 3 s dolly, hides `LobbyHud`, fades at 1.8 s; teleport moved to 3.0 s.
- **Checked in Play:** laptop opens with the UI inside the laptop screen and closes back to the player; tire, decor and
  stock bought → three boxes dropped; tire box opened (rack 2 → 3), decor box opened (Office Desk in storage);
  intro Work and Owner shots (HUD hidden), lobby shot with LOADING fade. **Not checked:** opening a stock box, the
  Leave shot on screen (too short to catch), a real teleport, phones.

## 2026-11-25 (Syu + Claude): no van ride; the crew pretends to fix the van, the owner drives it away (Lobby + Gameplay, not published)

Design from Aizu, confirmed by Syu: after a room forms, the players stay in the shop and pretend to fix that van;
the screen goes black in place; in gameplay it is night, the van's owner gets in and leaves, then the shift starts.
Slots by player count apply in gameplay only: 1-3 fix the van, 4 at the cashier, 5 sitting, 6 free.

- **Animation:** generated with the Studio animation generator from the owner's words ("pura pura lagi benerin
  mobil"), published as `rbxassetid://120812991272161` (standing, hands working forward). Preplaced as
  `ReplicatedStorage.Matchmaking.FixAnimation` (lobby) and `ReplicatedStorage.Shop.FixAnimation` (gameplay).
  The generator's clip stays in gameplay `ServerStorage.RBX_ASSISTANT_ANIMGEN`; the rig it inserted was deleted.
- **Lobby:** the six van seats are now invisible "work spots" around each van (front wheels, rear wheels, front
  bumper, rear engine), 1.3 studs off the floor so a seated player stands at normal height, facing the van. New
  `Matchmaking.WorkPose` plays the fix animation (Action4, looped, random start) when a seat gets an occupant and
  stops it when it empties; called from `CarService.onOccupantChanged`. Room logic is unchanged (still seat based,
  jump or GET OUT to leave). Drivers and `DriverSeat` removed. Departure no longer drives: `CarService` stamps
  `DepartStartedAt`, the screen fades at 0.3 s and teleport is called at 1.8 s (`TransitionConfig`, now only fade
  numbers). `CarDrive` and the lobby `WheelSpin` were deleted (no references left). `LobbyCopy`: "OPEN - WALK IN",
  "Working on the van.", "The night shift is starting.", VIP hint says spots 5-6.
- **Gameplay intro (`ShopSystem.ArrivalService`, rewritten):** `ArrivalVan` now parks in Bay 2 nose-in with Seat1-3
  as work spots (right-front wheel, front bumper, rear) so the driver side stays clear. Markers in
  `ShopSetup.Markers.Intro`: `Cashier`, `Wander`, `OwnerStart`, `OwnerDoor`, and `Sit` (ObjectValue to
  `Office.Waiting.Chair1`). Each player's first character takes the next free slot (1-3 work spot + animation,
  4 cashier, 5 chair, 6 near the van), `Arriving` = true. Once the first player is ready (loading done or SKIP),
  2.5 s later the owner (`CustomerTemplates.StandIn`, walk animation) walks from the office door to the driver door
  and gets in (the posed `Driver` appears), everyone is released (`Arriving` false, the notice opens) and the van
  reverses out of the bay, swings south, pulls into the lane and drives north to z 245, wheels turning, then moves
  to ServerStorage. Players joining after that spawn normally. Numbers in `Shop.ArrivalConfig`.
- **Checked in Play:** lobby: walking into the CAR 02 box put the player at the front-left wheel at standing height
  with the fix animation playing; START faded to black in place with LOADING (van stayed). Gameplay: player at the
  right-front wheel working, owner walked to the driver door, release at 4.1 s, van ended at (-46, 245) with the
  driver; screenshot of the work phase. **Not checked:** slots 4-6 (needs 4+ players), several players in one lobby
  room, a real teleport.
- **Follow-up, same day:** the intro van now parks in the bay of the lobby car the crew used. Lobby cars carry
  attribute `Bay` (CAR 01 = 1, CAR 02 = 2, CAR 03 = 3) and `CarService` writes `bay` into the match record (extra
  field, older servers ignore it). Gameplay `MatchSessionService` stores it as `Shop.State` attribute `IntroBay`;
  `ArrivalService` waits up to 4 s for it before placing the first player (behind the loading screen), then moves the
  van and the `OwnerApproach` / `OwnerDoor` / `Wander` markers from Bay 2 (`HOME_BAY`) to that bay. The owner now walks
  `OwnerApproach` (behind the van on the driver side) then `OwnerDoor`, because in Bay 1 the straight line ran into
  the van. Checked in Play with `IntroBay` = 1 set by hand (removed after): van in Bay 1, player at its wheel, owner
  reached the driver door, van reversed out and turned north.
- **Crouch at the tyre (Aizu's voice note: "yang satu lagi di ban"):** second generated animation
  `rbxassetid://138119729393593` ("animasi jongkok di ban"), preplaced as `CrouchAnimation` next to `FixAnimation`
  in both places. Seats with attribute `Pose = "Crouch"` (0.5 studs lower) play it: lobby Seat1/4/5/6 (the four
  wheels), gameplay Seat1/Seat3; `WorkPose` and `ArrivalService` pick the animation from that attribute. Clip
  sources for both animations: gameplay `ServerStorage.RBX_ASSISTANT_ANIMGEN` (`puraPuraLagiBenerinM`,
  `animasiJongkokDiBan`). Checked in Play: lobby CAR 02 Seat1 crouching at the front wheel.
- **Intro van faces out like the lobby vans:** `ArrivalVan` now parks nose to the gate. Work spots: right-front
  wheel (crouch), front-right corner (stand, outside the drive path), left-rear wheel (crouch). The owner walks from
  the office straight to the driver door (south side; `OwnerApproach` removed). The van drives forward out of the
  gate, turns right at x -60 (radius 14) into the lane at x -46 and goes north to z 245 (`TURN_X`, `TURN_RADIUS`;
  the reverse settings are gone). Checked in Play (Bay 2): owner reached the door, van left east then north.
- **Stray shelves:** `Shelf_Level_1/2/3` and one more `Model` with the same rack mesh stood loose in the gameplay
  Workspace root on the bay entry line (x -98 / -87), referenced by nothing. Moved (not deleted) to
  `ServerStorage.ShelfSourceModels`. The rack against the back wall at (-136, 82) was left in place.

## 2026-11-25 (Syu + Claude): wheels turn, every car double sided, arrival van leaves up the road (Lobby + Gameplay, not published)

- **Wheels turn while driving:** new `WheelSpin` module (one copy in `ServerScriptService.Matchmaking`, one in
  `ShopSystem`; server-only, not a contract). `Collect(model)` finds `Wheels/*` (customer cars: wheel Models) and
  `Wheel_*` parts (vans); `Step(wheels, carFrame, distance)` rolls each wheel about the car's right axis through its
  own centre by distance / radius, so mirrored left/right wheels work. Used by `CarDrive` (lobby departure),
  `ArrivalService` (arrival van leaving) and `VehicleService.Drive` / `DriveAlong` (every customer car).
- **Double sided:** `DoubleSided = true` on every MeshPart of the lobby vans and `VanTemplate` (132), `ArrivalVan`,
  all four `ServerStorage.VehicleTemplates` and `Shop.RepairAssets.SpareWheel` (295). Drivers left as they were.
- **Arrival van exit:** instead of 7 s straight then vanishing, it pulls out of the forecourt into the road lane
  (S-curve to x -46 over 30 studs, `ArrivalConfig.LANE_X` / `PULL_OUT`) and drives north to z 245 (the customer car
  spawn, deep in the dark; `EXIT_DISTANCE` 205) before it moves to ServerStorage. The lane was measured: asphalt
  x -49..-41, fence from x -40.
- **Checked in Play:** arrival van ended at (-46, 245) facing north with the front-left wheel rolled; lobby CAR 01 wheel
  angle kept changing during the drive. **Not checked:** a customer car's wheels on screen, the wheel direction by
  eye (sign worked out from the axis maths).

## 2026-11-25 (Syu + Claude): walk-in zones, NPC drivers, loading screen with bar + skip, van lights (Lobby + Gameplay, not published)

- **Walk-in car rooms (lobby):** `Workspace.LobbyZones.<car name>` = a coloured floor box (fill + neon edges +
  invisible `Trigger`) beside each van's sliding door. `CarService` joins a player whose HumanoidRootPart touches the
  trigger (same `addMember` path as the old prompt); after leaving a car there is a 3 s lock so a player who steps
  out inside the box isn't pulled back in. `render` colours the box from the zone's `OpenColor` (green, room has
  space) / `ClosedColor` (red, full, private or leaving) attributes. `EnterPrompt` on every van (and on
  `ServerStorage.VanTemplate`) is disabled, not deleted.
- **Walk-in NPC boards (lobby):** `RoleBoard/GachaBoard/SupplyBoard.Zone` (amber box in front of each keeper).
  `LobbyClient.bindBoard` opens the screen when the local root enters the trigger; it only fires again after
  leaving and re-entering, and not while in a car or with another screen open. Board prompts disabled.
  Leaving the box closes that board's screen (`bindBoard` now takes `close`/`isOpen`); a `TouchEnded` only counts
  when the root is really outside the trigger's footprint, so standing still doesn't flicker it shut. Checked in
  Play: gacha opened on entry, stayed open 2 s while standing in the box, closed on walking out.
- **NPC drivers:** each lobby van has `Driver` (clone of RoleKeeper, posed sitting at the wheel and anchored so it
  moves with `CarDrive`; the rig uses AnimationConstraints, so the pose is computed from the joint attachments).
  Old `Seat1` is now `DriverSeat` (Disabled); player seats renumbered: Seat1 front passenger, Seat2-3 middle,
  Seat4-6 back bench (Seat6 new, in the middle). Capacity 4/6 unchanged. Gameplay `ArrivalVan` got the same
  (`Driver` from `CustomerTemplates.StandIn`; `ArrivalService` only uses enabled `Seat<n>` seats).
- **Loading screen:** lobby `TransitionGui` and the teleport GUI show "L O A D I N G" (fades with the black). In
  gameplay `ArrivalController` puts `Shop.ArrivalScreen` (black, same label position, progress bar, SKIP paint
  button) over the arriving GUI, waits for `game.Loaded` and for `ContentProvider.RequestQueueSize` to drain
  (bar = share of the peak queue, 25 s cap), or for SKIP, and only then fires `ArrivalReady` and fades in.
- **Van lights (gameplay, night):** `ArrivalVan` headlights and taillights are Neon with a SpotLight (front) and a red
  PointLight (rear).
- **Checked in Play:** walking into the Gacha zone opened the gacha screen; walking into the CAR 02 zone seated the
  player in Seat1 with the countdown running; driver visible at the wheel; gameplay: bar filled, faded in, seated
  in Seat1, stepped out at (-64, 43). **Not checked:** the 3 s re-join lock, the Role and Supply zones, the red
  closed colour, the gameplay van's lights and driver on screen (the gameplay Studio viewport would not redraw in
  Edit), a real teleport. Copy note: the car panel still says "Back row (seats 5-6) opens with the VIP pass"; with
  the new layout one back seat is in the base 4.

## 2026-11-25 (Syu + Claude): lobby → gameplay transition (van drives out, fade, arrive in a van and step out) + notice glitch (Lobby + Gameplay, not published)

- **Lobby departure:** new `ServerScriptService.Matchmaking.CarDrive` owns the van's motion. When a car goes
  `Departing`, `CarService` calls `CarDrive.Start`: the van drives straight out of the garage, turns left at x -64 and
  heads down the road (x -52, -Z), accelerating (path and timing in new `ReplicatedStorage.Matchmaking.TransitionConfig`).
  Collisions are off while it drives, so it can't shove bystanders. `CAR 02` has attribute `ExitOffset = 3` so it
  slides +3 studs while leaving and misses the Christmas tree by gate 2. `CarService` now waits until
  `TELEPORT_AT` (5.4 s) before `TeleportAsync` (re-checks who is still in the server), and `CarDrive.Reset` puts the
  van back in its bay on abort and on the 15 s reset.
- **Lobby fade:** `LobbyClient.DepartureFade` + preplaced `StarterGui.TransitionGui`. At 4.2 s after the drive starts
  (server time in attribute `DriveStartedAt`) it fades to black in 1.1 s and passes a clone of
  `Matchmaking.TransitionScreen` to `TeleportService:SetTeleportGui`, so the loading screen stays black. Fades back
  in if the car returns to `Open`, on the `DepartFailed` notice, or after 25 s.
- **Gameplay arrival:** `Workspace.ArrivalVan` (rebuilt from the lobby `VanTemplate` meshes; same TEST van, still
  must be replaced before publishing) parked on the forecourt at (-56, 40), sliding door toward the shop, with
  `ExitPoints`. `ReplicatedFirst.ArrivalScreen` keeps the arriving black teleport GUI. New
  `ShopSystem.ArrivalService` seats each player's first character in the van (attribute `Arriving`), waits for the
  client's `Remotes.ArrivalReady`, holds 1.8 s, slides the door open, unseats (destroys the SeatWeld, waits for
  `SeatPart` nil) and stands them at the door; 3 s after the last one is out the van closes the door, drives off up
  the forecourt and moves to ServerStorage. `ShopClient.ArrivalController` fades the black out once seated (in Studio,
  without a teleport, it clones `Shop.ArrivalScreen` so the fade can still be seen). Numbers in
  `Shop.ArrivalConfig`. Players joining more than 45 s after the server opened spawn normally.
- **Notice glitch:** two `UIFit` bugs. The top-bar inset was read once at bind time (0 before the top bar loads), so
  the notice was fitted 58 px too tall and ran off the top. And a scale change re-wrapped the text, which changed
  the height, which changed the scale again (0.765 ↔ 0.772 flicker). Inset is now read on every update and
  `TopbarInset` changes refit; updates are coalesced 0.05 s after layout settles; changes under 0.015 are ignored.
  `BriefingController` now opens the notice only after `Arriving` turns false (so not during the van scene).
- **Checked in Play:** lobby: the drive path for CAR 02 (out at z 89.4, turn at x -63, heading -Z at x -52),
  fade to black, abort fades back in and puts the van home. Gameplay: seated in Seat1, ready → door → standing at
  (-64, 43), van gone to ServerStorage, notice opens 2.3 s in at scale 0.771 and stays put.
  **Not checked:** a real teleport (Studio can't reserve servers), so the black loading screen between places and
  the arriving GUI hand-off are untested; 2+ players in the van.

## 2026-11-25 (Syu + Claude): last four gameplay screens moved to the paint style (Gameplay, not published)

Audit of every ScreenGui in both places: fonts were already one pair everywhere (SpecialElite + JosefinSans); the
lobby was all paint style. Four gameplay screens were still flat or on the 2026-11-19 double-frame texture:

- **DialogueGui:** `Box.Shade` (flat gradient bar) replaced by the panel paint (`97262305096663`, sliced) + grain;
  `Choices.OptionTemplate` is now a PaintButton (brush strip `79113488936779` + `Motion` UIScale, hover/press from
  PaintUI), stroke removed, key number grey. `DialogueController` hover-stroke lines and the two
  `DIALOGUE_OPTION_*STROKE` config values removed. Choices moved up to y -142 so they clear the painted box.
- **CooperativeUI (TAB, crew list):** was a light grey box with a stroke. `Panel` is now an ImageLabel that carries
  the panel paint itself (a child image with a scale size made AutomaticSize grow on every layout pass), content
  moved into `Panel.Body` (keeps the UIListLayout); light text colours; `CrewController` reads through `Body`.
  Role label 15 px so "MECHANIC" no longer runs into the status dot.
- **WorkOrderUI:** the paper uses the briefing's cream sheet (`96632668928135`) with its shadow; the board is the dark
  panel paint; clip darker. **Bug fixed on the way:** `Clipboard` carried the `PaintPanel` tag, whose open tween
  (deferred Visible signal) ran after `WorkOrderController`'s slide and pulled the order back to its hidden position,
  so the service order never showed. Tag removed; the controller's own slide is the only animation now.
- **DiagnosticUI:** `Scanner` and `Gauge` frames swapped from the old double frame to the panel paint.
- **Checked in Play:** a real customer: painted subtitle and four painted choices, chose "I'll take a look", the
  service order slid in (x -20) on the cream paper; TAB crew panel. Scanner and gauge checked in Edit only.
  Noticed, not changed: checklist lines are cut ("Tire pressure,...") in the service order.

## 2026-11-25 (Syu + Claude): Endless Night tycoon, step 2: the shop looks better as it levels (Gameplay, not published)

- **Renovation** (`TycoonConfig.RENOVATION`, `EndlessOnly`, resets with the run like the rest of the Endless
  workshop): Bare Garage → **Clean Garage** $600 (3 extra ceiling lamps over the bays, 3 tool pegboards on the west
  wall; Appeal +4, Light +2) → **Night Garage** $1200 (3 more lamps over the retail aisle, amber neon strip along the
  west wall, OPEN ALL NIGHT neon sign above bay 2 outside; total Appeal +12, Comfort +2, Light +5). The numbers feed
  `DecorationService.Totals()`, so they work through the existing effects: more shoppers and buy chance (appeal),
  comfort tips, fewer anomalies (light).
- Models are preplaced templates `ServerStorage.RenovationTemplates.Level2/Level3` (lamps are clones of the existing
  `Garage.Lamp` model); new `ShopSystem.RenovationService` (started in `ShopServer`) clones the owned levels into
  `Workspace.ShopSetup.Renovation` and clears them when a new run starts (`Adopted`). Workshop field `Renovation`,
  purchase key `Renovate:Upgrade`, third row in the GARAGE tab (ENDLESS ONLY outside a run).
- **Checked in Play** (Mode set to Endless by hand, removed after): both levels bought (bank 3250 → 1450), appeal
  13 → 17 → 25, third buy refused, models appear; interior screenshot; sign checked in Edit (text fits one line).
  **Not checked:** the effect on shopper numbers over a real night, Night Shift refusal of this key (same code path as
  Tools, which was checked).

## 2026-11-25 (Syu + Claude): Endless Night tycoon, step 1: run-only workshop, Rack III, Pro Tools (Gameplay, not published)

Owner's decision: the extra tycoon upgrades exist **only in Endless Night** and **reset every run** (roguelite).
Order agreed: tools + Rack III first, then the shop that looks better as it levels, then more bays and a bigger shop.

- **Run workshop:** `EconomyService.BeginRun()` (called by `ShiftService.Start` when `Shop.State.Mode` is Endless,
  before retail starts) swaps in a fresh workshop: bank `TycoonConfig.ENDLESS.StartBank` (250), Rack I, start stock,
  no staff, lifts, decor or countermeasure, then fires `Adopted` so decor, retail stock and lifts rebuild. While a run
  is active `commit()` never writes the host's saved `Workshop`, `IsSaved()` is false and a host loading later does
  not replace the run. The Night Shift workshop in the save is untouched by an Endless night.
- **Rack III** (`RACK_LEVELS[3]`, `EndlessOnly`): $900, 24 parts, backroom 140 (`ProductConfig.BACKROOM_CAPACITY`
  now `{40, 90, 140}`; shelf display stays at the Rack II numbers).
- **Pro Tools** (`TycoonConfig.TOOLS`, `EndlessOnly`): Impact Wrench Set $350 (holds x0.85), Pro Tool Cart $700
  (x0.7). Workshop field `Tools` (1..3). `UpgradeService.ToolScale()` multiplies every repair hold in
  `WorkshopService` and `ProcedureService` (on top of lift and workbench). Purchase key `Tools:Upgrade`.
- `UpgradeService` refuses Endless-only buys outside a run ("Only during Endless Night."). The GARAGE tab shows both
  rows; outside Endless their button reads ENDLESS ONLY. In a run the terminal message says the run resets.
- **Checked in Play:** Night Shift: Tools and Rack III refused by the server, Rack II still bought. Endless (Mode
  set by hand, removed after): run bank 250, Rack I, `Saved` false, 5 default shelves seeded; bought Tools 2 and 3,
  Rack II and III (bank 3250 → 900), 4th buys refused; backroom capacity 140; GARAGE tab screenshot.
  **Not checked:** the shorter hold on a real repair prompt, the locked ENDLESS ONLY look in Night Shift, a full
  teleported Endless run.

## 2026-11-25 (Syu + Claude): gacha reel, coins and items in the gacha, gacha/supply NPCs, custom lobby prompt (Lobby + Gameplay contract, not published)

- **Gacha screen = horizontal reel** (layout from the owner's reference, look kept in the game's paint style):
  `StarterGui.GachaScreen.Content.Reel` (Strip + `ReelCard` template, gold diamond markers, attributes `Cards` 34,
  `Land` 28, `SpinSeconds` 3.2, `Jitter` 0.3), `Info` under it, `Odds` left, `Side` pull buttons centre,
  `RobuxSide` right, `Results` grid for x10. Controller `LobbyClient.GachaScreen` lands the reel on the best result
  by measuring card `AbsolutePosition`; pulls and Robux buttons are blocked while it spins. Old Pool/Detail removed.
- **Gacha gives coins and items too** (owner: "ga selalu class"). `GachaConfig` (contract, hash **1709153794** in
  both places) now has a weighted pool per rarity: Common 50 % (150 coins, Tire Patch, Diagnostic Chip, Jump Pack,
  Energy Drink, Flare), Rare 30 % (Night Owl, 500 coins, Salt Pouch, Pocket Watch, Lucky Charm), Epic 15 % (Medium,
  Inspector, 1500 coins), Legendary 5 % (The Regular); pity 40 unchanged. Helpers `RollRarity`, `Pick`, `Chance`;
  `Roll` now returns the reward table. `PlayerDataService.grantPulls` (contract, hash **1989880874** in both places)
  grants by kind; an item over `MAX_STACK` turns into coins at its shop price (`Converted`). Results carry
  `Kind/Id/Amount/Rarity/New/Converted`.
- **Odds list shows every reward with its chance** (Robux random-item rule): `Odds.List` is now a ScrollingFrame,
  `HeaderTemplate` per rarity + `RowTemplate` per reward. This also fixed the clipped "LEGENDAR".
- **NPCs instead of buttons:** `Workspace.SupplyBoard` (SupplyKeeper, x -123.5) and `Workspace.GachaBoard`
  (GachaKeeper, x -131) next to RoleBoard; the BottomBar supply button and the RoleScreen gacha button are gone.
  GachaBoard sign moved 0.85 forward so the wall conduit no longer cuts through it.
- **Custom prompt in the lobby:** `StarterGui.PromptHud` + `LobbyClient.PromptController` (port of the gameplay one);
  every lobby ProximityPrompt (and `ServerStorage.VanTemplate.Door.EnterPrompt`) uses `Style = Custom`.
- **Checked in Play (lobby):** x1 pull landed on the centre card (4 px off), info and NEW tag right; x10 pull with
  the new pool: coins 8000 → 6200 matches 3600 cost + 150 + 150 + 1500, items and Night Owl XP in the profile match the
  result grid. 100 000-roll simulation matches the odds. **Not checked:** Robux pull receipt with the new pool,
  item-over-stack conversion, the gameplay side (only the contract modules changed there).

## 2026-11-25 (Syu + Claude): cars park in the white bay box, customer rides in, car lift as a garage upgrade (Gameplay, not published)

- **Parking:** the three `ShopSetup.Markers.Bay<n>CarSpot` markers were at x -102, so cars stopped across the yellow
  line. Measured the painted boxes from above (x -136.5..-104.6, ~24 wide). The default retail shelves
  (`Markers.Retail.StartLayout`, x -129) stand at the back of the boxes and the owner chose to keep them there, so
  the spots are now at **x -116** (z 62.5 / 86.5 / 110.7): the longest car (Estate, 23) fills -127.5..-104.5, from
  just in front of the shelves to the yellow line. `Build.Blocked.Bays` now -127..-83 so nothing can be built where
  cars park; StartLayout marker 4 (Tire Display) moved to x -130.4 so it stays out of that strip. Retail layout
  re-checked in Play: all 5 shelves Open, hard paths 10/10.
- **Customer rides in:** after "accept" the customer walks to the driver door, the door opens, the customer is parked
  in the new `ServerStorage.RidingCustomers` folder while the car drives to the bay (`Hooks.Accepted` now awaited), then
  steps out at the car in the bay (door opens via new hook `Alighting` → `CarBodyService.Alight`) and walks to the
  waiting room. Falls back to the old flow if the car is gone; a customer left inside a vanished car is put back at the
  talk point. Checked in Play: door opens at 4 s, car leaves at 6 s, parks at exactly (-120.2, 62.5)
  [before the -116 move], customer out at 17 s.
- **Car lift (tycoon upgrade, per bay):** `Workspace.TempatMobil` moved to `ServerStorage.LiftTemplate` (attribute
  `SpotOffset` places it centred on a bay spot). New `ShopSystem.LiftService` (started in `ShopServer`): owned bays in
  workshop section `Lifts.Bays` (`Bay1..Bay3`, saved with the host's workshop, published as `Workshop.Lifts`), clones
  the lift into `ShopSetup.Lifts`. `TycoonConfig.LIFTS`: $500 per bay, `HoldScale` 0.75. Bought at the shop terminal:
  the RACK tab is now **GARAGE** (Parts Rack + one row per bay lift), key `Lift:Bay<n>` (`UpgradeService` key pattern
  now allows digits). Effect for a car whose `Bay` has a lift: no jack needed to start or finish a tire job
  (`WorkshopService`, `RepairService` Jack/Lower stages), and every repair prompt hold ×0.75 (`WorkshopService`,
  `ProcedureService`). Terminal row descriptions now scale (12–17) instead of being cut.
- **Checked in Play:** GARAGE tab rows, bought Bay 1 lift (bank 2000 → 1500, row INSTALLED, lift at (-116, 62.5)).
  **Not checked:** a tire or battery job in a bay with a lift (jack-free path and shorter holds), lift on a live save.

## 2026-11-24 (Syu + Claude): text padding inside painted panels (Lobby + Gameplay, not published)

- Measured text-to-paint-edge gaps (design px) with every screen open. Fixed: `RoleScreen` ActionButton and
  `GachaScreen` PullOne/PullTen (label y14 size 34, NEED line y52) so the words sit inside the visible paint; card
  names (`CardTemplate`/`ResultTemplate` `NameStrip.RoleName`) scale to fit (TextScaled + wrapped, max 11; note: turning
  TextWrapped off also turns TextScaled off); shop terminal `ItemTemplate` 92 tall with ~12 px above and below;
  HUD `Prompt` 52 tall with 6 px top/bottom padding on `Content`.
- **Checked:** role screen and gacha screen screenshots, HUD prompt.
- 2026-11-25 follow-up (all of yesterday's work was found saved in both places):
  - **Build mode:** the key-hint row `BuildModeUI.Root.Hint` still sat at y 104 and now overlapped the banner that had
    moved to y 70 → moved to y 162. `Tray` and `Controls` 20 px from the screen edges.
  - **Restock:** `RestockUI.Dim.Panel.List.RowTemplate` 92 tall (name y12, description y36, status y62, bar 14 px from
    the bottom); description scales 12–17 so the upgrade line ("Twice as wide. Holds 2x the stock.") is no longer cut;
    panel 560x440; `Message`/`Hint` ("[BACKSPACE] CLOSE") 28 px in from the sides. `RestockController` now reads the
    design size from the panel instead of a hard-coded 560x400.
  - **Checked in Play:** build mode, pause menu, case files, restock. Case files and other big sheets still touch the
    top/bottom only in the 576 px Studio window (UIFit FLOOR). **Not checked:** the repair wheel screen.

## 2026-11-24 (Syu + Claude): UI spacing pass: nothing under the Roblox top bar, margins and padding (Lobby + Gameplay, not published)

Owner: "pastikan tiap tempat ada margin atau padding di bagian luar container". Measured in Play with every screen
opened: panels closer than 12 px to a screen edge or inside the 58 px top bar, and text closer than 6 px to its panel.
- `ShopClient.UIFit`: when the ScreenGui ignores the GUI inset, the top-bar height is added to the top **and** bottom
  margin (sheets are centred), so briefing, shift report, case file, shop terminal, restock and pause no longer scale
  up into the top bar. Callers that pass their own `MarginTop` (work order clipboard) are unchanged. Below a ~720 px
  tall window the `FLOOR` 0.72 still wins (text stays legible) and big sheets can touch the top bar.
- Fixed positions moved below the top bar (y 70): `RepairUI.CloseButton`, `BuildModeUI.Root.Banner`,
  `CCTVUI.Screen.TopRight` (EXIT/LOG). `WorkOrderUI.Tab` 12 px off the right edge, 186 wide. MainHUD corners now 20 px
  from the sides (16 top, 20 bottom). Notice padding 14/8. Hotbar key numbers at (9,5), labels 15 px.
- Lobby: new shared `LobbyClient.ScreenFit` (used by `RoleScreen`, `GachaScreen`, `SupplyScreen`, replacing three
  copies of `fit()`): scales the 1600x900 content into the area below the top bar minus `Content` attribute `Margin`
  (16) and centres it there. `CarPanel` at (20,16), `TopTimer` y 12. Supply rows 78 tall with ~14 px above the name
  (owner's screenshot: the name sat on the paint edge); price label not letter-spaced.
- Leftover cashier wording: customer prompt "Call to the window", MechanicDone "Call them to the window."
- **Checked:** both places re-measured in Play after the pass (lobby: no element at an edge; gameplay: only the
  big sheets at the 576 px Studio window, see FLOOR above); supply screen screenshot. **Not checked:** phones.

## 2026-11-24 (Syu + Claude): one type pair in both places (Lobby + Gameplay, not published)

Owner: the gameplay font "beda banget" from the lobby and reads as AI slop. Census: gameplay used 6 families (Roboto
Mono 159 labels, Source Sans Pro 109, Josefin 37, Merriweather 16, Special Elite 16, Legacy Arial 3); lobby used 2.
- Every gameplay label and the 17 leftover lobby labels moved to the lobby pair: Roboto Mono and Merriweather →
  **Special Elite**; Source Sans Pro, Legacy Arial, Montserrat → **Josefin Sans** with the same weight (310 labels).
  Josefin labels that do not auto-scale grew 10 % (smaller x-height); hotbar labels and the Start Shift button were put
  back after an overflow check; `ProcedureUI.Panel.Header.Title` scales (max 18). `UITheme.Fonts` now names the same
  pair. Backups: `ServerStorage.TemplateBackups.GuiFontsBefore_2026-11-24` in both places.
- Logged to the design knowledge base (`e:\web\ai reference`): new type pattern "menus art-directed, in-game HUD left
  on engine defaults" and rejected entry `anomaly-gameplay-hud-and-screens`.
- **Checked:** briefing, HUD, shop terminal in Play; overflow scan of all filled labels: none left.

## 2026-11-24 (Syu + Claude): gacha / item shop / Endless Night, step 5: Endless Night mode (Lobby + Gameplay, not published)

- **Contract `MatchConfig` (both places, hash 501471945):** `MODES = { "Shift", "Endless" }`, `MODE_DEFAULT`,
  `IsMode`, `NextMode`, `ENDLESS_BOARD_STORE = "ANOM_EndlessBest_v1"`, `ENDLESS_BOARD_SIZE`. Not a VERSION bump
  (the field is optional; old records read as Shift).
- **Lobby:** `CarService` keeps `car.mode` (reset to Shift when the van empties or leaves), attribute `Mode` on the van,
  host-only action `CycleMode` (Open/Countdown only), and writes `mode` into the match record. Van panel row
  `LobbyHud.CarPanel.Body.ModeActions.ModeButton` "MODE  NIGHT SHIFT / ENDLESS NIGHT" (guests see "(HOST PICKS)").
  `LobbyCopy.Hud.Modes/ModeHost/ModeGuest`.
- **Gameplay:** `MatchSessionService` copies the record's mode to `Shop.State.Mode` when it claims the match.
  `ShiftService` reads it at shift start: Endless loops customers until 3 strikes or every player is down at once
  (`Humanoid.Died` + all humanoids at 0). Every 3 customers = one level: anomalous chance 30 % +10 %/level (max 75 %),
  gap between customers shrinks 1 s/level (min 2 s), the Director sees `Remaining = 99`. Strike = released an
  anomalous car or quarantined a normal one (notice "Strike n of 3"); a right call pays every player 20 coins.
  End: notice "Three strikes..." or "Nobody is left standing...", `PlayerDataService.RecordEndless` (profile best +
  runs), `ShopSystem.EndlessBoardService.Submit` (OrderedDataStore, keeps the best). Tunables `ShiftConfig.ENDLESS`.
  HUD: "ENDLESS NIGHT  LV n" and "CUSTOMER n · STRIKES s/3" (`ShiftController`, `ShiftShared.COPY.Hud`).
- **Checked:** lobby: host joins a van, the mode button cycles to ENDLESS NIGHT (van attribute `Mode = Endless`).
  Gameplay with `Shop.State.Mode` set by hand (attribute removed again after the test): HUD shows Endless, a normal
  car quarantined gave Strike 1/3 and no coins, killing the only player ended the night after the customer had left
  (EndlessWiped notice, EndlessBest 1, shift report, +100 shift coins). Board write refused in Studio (no API access),
  expected.
- **Not built / not checked:** the lobby leaderboard board that shows the best nights; a full teleport lobby → gameplay
  in Endless (Studio loads the *saved* gameplay version); a run to 3 strikes; the shift report still says "END OF
  SHIFT". A wipe while a customer is still being served only ends the night after that customer.

## 2026-11-24 (Syu + Claude): gacha / item shop / Endless Night, step 4: items and gacha role perks in the shift (Gameplay + contract, not published)

- **Using items:** new `MainHUD.BottomRight.Items` row above the hotbar (one `SlotTemplate` cloned per loadout
  slot, keys **5 / 6 / 7**, click or tap works too); `BottomRight` is now 160 tall so the row grows upwards. Client
  `ShopClient.ItemController`; remote `Shop.Remotes.UseItem`; server `ShopSystem.ItemService` (+ `PerkConfig`),
  started from `ShopServer`. Order on the server: item must be in the loadout → effect runs (no yield) → only then
  `PlayerDataService.UseItem` spends it, so a refused use costs nothing.
- **Effects:** Tire Patch = `WorkshopService.ItemPatch` (new wheel from the car's template, car back to level,
  marked repaired; the tire still has to be checked with the gauge); Diagnostic Chip = `WorkshopService.ItemScan`
  (scanner readings + instant diagnosis, flat tires included); Jump Pack = `ProcedureService.Complete` (dead-battery
  job only, after diagnosis); Salt Pouch = nearest anomaly entity within 30 studs in any direction, same push as the
  shove (`CountermeasureService.Target` / `Push`, split out of the shove code); Energy Drink = x1.3 walk speed for
  20 s (restores only if nothing else changed the speed; waits out a grab); Flare = `ServerStorage.ItemAssets.Flare`
  (neon stick + red light + smoke) dropped at your feet for 60 s; Pocket Watch = `ShiftService.AnomaliesLeft()`;
  Lucky Charm = coin boost 0.5 for the next `RecordShift`. Notices in `ShiftShared.COPY.Notices` (`Item*`, `Whisper`).
- **CCTV Film is out of the shop for now** (`ItemConfig.ITEMS.CctvFilm.Hidden = true`, removed from `ORDER`): a camera
  replay needs a recording system that does not exist yet. Its data entry is kept.
- `ItemConfig` (both places, hash 1775892125): `Short` names, `KEYS`, `USE_REMOTE`, `USE_RATE_SECONDS`,
  `CAR_REACH` 14, `SALT_REACH` 30, COPY `SlotCount`, `Keys`; `IsItem` ignores hidden items.
- **Gacha role perks:** Night Owl = `Lighting.NightVision` (ColorCorrection, attributes `BrightnessPerBonus` 0.45,
  `ContrastPerBonus` 0.15) switched on by `ClassController` for that player only; Medium = `ItemService` listens to
  `AnomalyDirector.OnEvent` and sends "Whisper" to Medium players within 40 studs x the role bonus; The Regular =
  `CoinPickupService.RewardAnomaly` x2 (`ClassConfig.Has(player, "AnomalyCoins")`) and bigger tips (existing `Tip`
  bonus); Inspector = faster reads (existing `ReadTime` bonus). **Inspector's extra hint line is not built yet.**
- `PlayerDataService` debug hook got `GiveItem`, `ClearLoadout`, `SetClass` (Studio only, both places, hash
  1631778835).
- **Checked in gameplay Play:** HUD slots "5 DRINK x2 / 6 FLARE / 7 WATCH"; Energy Drink 16 → 20.8 speed; Flare
  dropped at the feet; Pocket Watch "1 wrong customer left"; Lucky Charm boost 0.5; Salt Pouch with nothing near was
  refused and kept; Night Owl turned night vision on; Medium got "Whisper" on an anomaly forced next to them; on a
  real accepted flat-tire job: Jump Pack refused ("No dead battery job") and kept, Diagnostic Chip found "Flat tire,
  front left", Tire Patch fitted a new wheel exactly on the hub (repaired, 33 psi, service order REPAIRED).
- **Not checked:** Jump Pack on a real dead-battery car, Salt Pouch hitting a lurker, The Regular's double coins on a
  quarantine, phones/gamepad for the item slots. Slots compact when an item runs out (the next item moves to key 5).

## 2026-11-24 (Syu + Claude): lobby coin counter no longer stretches in the Studio edit view (Lobby, not published)

- `StarterGui.TopbarHud.Coins` filled the whole screen height in Edit (its height is scale 1 of the top-bar inset,
  and Edit has no top bar, so 576 px of paint down the right edge). Added a `UISizeConstraint` (max height 58) and
  anchored it top right (`AnchorPoint 1,0`, `Position 1,-4,0,0`).
- **Checked:** Edit view: 82x58 at the top right. Play: unchanged, 95x58 in the top-bar row (the row is 58 tall, so
  top-aligned and centred are the same). Gameplay has no top-bar GUI.

## 2026-11-24 (Syu + Claude): gacha / item shop / Endless Night, step 3: supply shop screen + loadout (Lobby, not published)

- **New `StarterGui.SupplyScreen`** (same paint style, 1600x900 fitted): title, coins + CLOSE; `List` = one row per
  item cloned from `Content.RowTemplate` (name, detail, group, owned count, `BuyButton` "BUY price", `TakeButton`
  TAKE / TAKEN); `Side.Loadout` panel "TAKING n/3" with one slot row per loadout slot; `Side.Status` line for
  short messages (not enough coins, carry limit, "Buy one first.", "You can take 3 items."). Button colours are
  attributes on the template buttons (`Ink`/`Text`, `IdleInk`, `TakenInk`, `EmptyInk` ...).
- **Controller** `StarterPlayerScripts.LobbyClient.SupplyScreen`; the server stays the judge (`BuyItem`,
  `SetLoadout`). Opened by the new **SUPPLIES** button in `LobbyHud.BottomBar` and by the new `SupplyButton`
  ("ITEMS · TAKING n/3") in the van panel `LobbyHud.CarPanel.Body` under the ROLE button.
- `ItemConfig.COPY` got `Open`, `Caption`, `Slot`, `Empty`, `BuyPrice`, `Taken`, `NoneOwned`, `LoadoutHint`
  (both places, hash 231418980).
- **Checked in lobby Play:** SUPPLIES opens the screen with the nine items; bought Energy Drink and Flare (coins 2000 →
  1820), took both (TAKEN, slots 1–2 filled), taking a Salt Pouch you do not own was refused with "Buy one first.".
  **Not checked:** the van-panel ITEMS button (needs a seat in a van), phones, gamepad.
- Items do nothing in a shift yet (next step).

## 2026-11-24 (Syu + Claude): gacha / item shop / Endless Night, step 2: role gacha screen + Robux products (Lobby, not published)

- **Robux products** (created through Open Cloud with the owner's API key, on sale): `Role Gacha x1` = 3735713171
  (39 R$), `Role Gacha x10` = 3735713219 (349 R$). Set in `GachaConfig.PRODUCTS` (both places). The product
  descriptions state the odds and the pity.
- **New `StarterGui.GachaScreen`** (built from `RoleScreen` parts, same paint style and fonts, 1600x900 fitted):
  title, coins + CLOSE; `Pool` = the four exclusive roles as cards (ring colour per rarity: attributes `RareRing`,
  `EpicRing`, `LegendaryRing` on the card templates), `Detail` (lore, perk at the current level, OWNED / LOCKED);
  `Side` = `Odds` panel (one `RowTemplate` row per rarity from `GachaConfig.RATES`), PULL x1 / PULL x10 (coin price,
  "NEED x MORE"), Robux x1 / x10 (prices from `GetProductInfo`), pity line; `Results` overlay (one
  `ResultTemplate` card per pull, NEW or +300 XP tag, frame on a Legendary, OK).
- **Robux rules:** the Robux buttons show only when `PolicyService:GetPolicyInfoForPlayerAsync().ArePaidRandomItemsRestricted`
  is false; the odds are on screen before buying.
- **Controller:** `StarterPlayerScripts.LobbyClient.GachaScreen` (ModuleScript). Opened by the new GACHA button in the
  `RoleScreen` top bar and by the FROM GACHA action; CLOSE goes back to the role screen.
- **`RoleScreen`:** collection now has tabs `Right.Tabs.Shop` / `Right.Tabs.Gacha` (colours = attributes
  `ActiveText` / `IdleText`; old `CollectionHeader` hidden), 4 cards per tab; a gacha role you do not own shows
  FROM GACHA (`ActionButton` attributes `GachaInk` / `GachaText`) and opens the gacha; no Robux button for gacha
  roles; `GachaConfig.COPY` got `Open`, `Pool`, `Unknown`, `OddsValue`, `OddsHint`, `RobuxPrice`, `Results`, `Ok`,
  `TabShop`, `TabGacha`.
- **Checked in lobby Play:** NPC opens the role screen, GACHA tab shows the four roles with FROM GACHA, GACHA button
  opens the gacha screen (odds, prices R$ 36 / 315 shown to the test account, pity line), PULL x10 with coins showed ten
  results (one Legendary, NEW / +300 XP tags), coins 8000 → 4400. Simulated receipts through `DataDebug`: x10 gave
  10 pulls, the same PurchaseId again gave nothing, x1 gave 1. Contract hashes equal in both places
  (PlayerDataService 2133492494, GachaConfig 1713998523).
- **Not checked:** a real Robux purchase (live server only), phones, gamepad focus on the new buttons.
- The four gacha role perks are not wired in gameplay yet (step 3/4).

## 2026-11-24 (Syu + Claude): gacha / item shop / Endless Night, step 1: data layer (Lobby + Gameplay, not published)

Plan: [GACHA_SHOP_ENDLESS_PLAN.md](GACHA_SHOP_ENDLESS_PLAN.md). No UI yet.

- **Contract modules, byte-identical in both places (hashes: PlayerDataService checked equal after the debug hook,
  PlayerDataConfig 1555749287, ClassConfig 527988741, GachaConfig 1069200414, ItemConfig 971854431):**
  - `ClassConfig`: `ORDER` now has 8 roles; new gacha roles `NightOwl` (Rare, bonus `NightVision`), `Medium` (Epic,
    `Whisper`), `Inspector` (Epic, reuses `ReadTime` + `Hint = true`), `Regular` (Legendary, reuses `Tip` +
    `AnomalyCoins = 2`); `Gacha = true`, `Rarity`; helpers `IsGacha`, `Has(player, flag)`; COPY for the four roles,
    `FromGacha`, `GachaHint`, `Rarity`.
  - New `GachaConfig`: 400 coins / 3600 for ten, rates 70/25/5, pity 40, duplicate = +300 role XP, `Roll(rng, pity)`,
    `Percent`, `PRODUCTS = { One = 0, Ten = 0 }` (Robux products not created yet), COPY.
  - New `ItemConfig`: the 9 items, prices, groups, `LOADOUT_SIZE` 3, `MAX_STACK` 20, COPY.
  - `PlayerDataConfig.TEMPLATE`: `Gacha {Pity, Pulls}`, `Items`, `Loadout`, `Boosts {Coins}`, `Endless {Best, Runs}`.
  - `PlayerDataService`: sanitises the new fields; renders attributes `GachaPity`, `GachaPulls`, `Item_<id>`,
    `Loadout` (comma list), `CoinBoost`, `EndlessBest`; handlers for `GachaPull` (1 or 10, rate limited, server
    rolls), `BuyItem`, `SetLoadout`; results sent on `GachaResult`; `ProcessReceipt` also grants gacha pulls for the
    future products (same PurchaseId record + confirmed save); API `Loadout`, `UseItem`, `SetCoinBoost`,
    `RecordEndless`; `RecordShift` applies and clears the coin boost.
  - Studio-only test hook `ServerStorage.DataDebug` (BindableFunction, both places; ignored outside Studio):
    AddCoins / Data / UseItem / RecordShift / SetBoost / Receipt.
- **Remotes (Lobby only):** `PlayerData.Remotes.GachaPull`, `GachaResult`, `BuyItem`, `SetLoadout`.
- **Checked:** 100k simulated pulls: Rare 69.7 %, Epic 24.5 %, Legendary 5.8 % (pity included), never more than 40
  pulls without a Legendary. In lobby Play: x1 and x10 pulls (coins 10000 → 5550 with two item buys), duplicates gave
  XP, x5 pull and unknown item refused, loadout set, UseItem spends and drops the slot at 0, not-carried item refused,
  Lucky Charm boost made a shift pay 150 coins instead of 100 and then cleared.
- **Next:** gacha screen and Robux products, supply shop screen + loadout picker, gameplay item effects, the four
  role perks, Endless Night.

## 2026-11-24 (Syu + Claude): lobby HUD auto-size scan (Lobby, nothing changed)

- Scanned every `AutomaticSize` GuiObject in the lobby `StarterGui` (25: `LobbyHud`, `TopbarHud`, `RoleScreen`).
  Only one match for the old pattern: the paint `Frame` (ImageLabel `{1,28},{1,24}`, centred) inside the auto-height
  `LobbyHud.CarPanel`, `RejoinPanel` and `ListPanel`.
- Measured in Studio by adding and removing text lines: each panel grows with its `Body` and shrinks back to the same
  height (CarPanel 346 → 403 → 346, RejoinPanel 238 → 277 → 238, ListPanel 394 → 478 → 394). It settles at
  Body + 12 px (the paint's bottom overhang) and never runs away, so it was left as it is. If a panel ever stretches,
  the fix is the gameplay one: paint `Frame` at `(1,0,1,0)` and +12 px top/bottom `UIPadding` on `Body`.
- `TopbarHud.Coins` and `RoleScreen` auto-sized items follow the rule already.

## 2026-11-24 (Syu + Claude): cashier props removed, shutter buttons and office door clickable (Gameplay, not published)

- **Cashier props gone** (owner: "ga perlu ada cashier"): `Tray`, `Slot`, `BellBase`, `BellButton`, `BellDome` (bell
  prompt) and `LockLamp` deleted from `Workspace.ShopSetup.Front.Cashier`; backup in
  `ServerStorage.TemplateBackups.CashierBefore_2026-11-24`. The markers `CustomerCashierPoint`,
  `CashierInteractionPoint`, `CashTrayPosition` stay, so customers and shoppers still queue and pay at the window.
- `CashierService` now works with no tray: `Open` / `Close` / `Lock` / `Pay` keep the same states (`CashierTray`
  attribute, 2.6 s payment an anomaly can interrupt, locked flow) and only skip the slide/cash/lamp visuals when those
  parts are missing. No bell: calling a seated customer back is the customer's own E prompt.
- Wording: `ShiftShared` `ReleaseTrayLocked` → "till locked · no payment", `Prompts.CallBack` → "Call %s back to the
  window"; `RetailAnomalyCatalog` ImpossibleCurrency signal/notice say till / counter instead of tray.
- **Click to press:** preplaced `ClickDetector` named `Click` (range 10) in `ShutterPanel.Buttons.Bays`,
  `Buttons.Window` and `Front.OfficeDoor`; `ShopFrontService` wires `MouseClick` to the same toggle as the E prompts
  (`ShopFrontConfig.CLICK`). E prompts kept for gamepad. Hotbar tools are attributes, not Tool instances, so
  clicking works whatever the player holds.
- **Checked in Play:** clicking WINDOW opened the shop (ShopOpen true), clicking the office door opened it; a play-server
  copy of `CashierService`: Points found, Pay true after 2.6 s, Pay interrupted → Locked, Unlock → Closed. No new
  console errors. **Not checked:** a full customer payment and a retail checkout in a real shift, touch tap on the
  buttons.

## 2026-11-24 (Syu + Claude): car doors, hood and lights move (Gameplay 82609083848662, not published)

- **Templates** (`ServerStorage.VehicleTemplates` Saloon / Estate / Roadster; backup in
  `ServerStorage.TemplateBackups.VehicleTemplatesBefore_2026-11-24`): every door / `Hood` / `Trunk` / `Tailgate` group
  has a new invisible `Hinge` part at its hinge pivot, joined to `Root` by Motor6D `HingeMotor`; the group's parts
  now weld (`CarWeld`) to `Hinge` instead of `Root`. Attributes on `Hinge`: `Axis` (Y doors, X hood/boot) and
  `OpenAngle` (doors ±70, hood 55, trunk -60, tailgate -75; tweak them in Studio). Template attribute
  `DriverDoor = "Door_FrontRight"` (the side the customer gets out). Light parts carry `LightGroup` = `Head`
  (LowBeam, DRL), `Tail`, `Reverse`. No part moved (checked: 0 parts changed position). Old `Sedan` has no groups.
- **New `ShopSystem.CarBodyService` + `CarBodyConfig`**, the only writer of hinge motors and car light state:
  - driver door opens when the customer gets out (`CustomerState = CustomerExiting`) and closes after 1.6 s;
    opens again when the customer reaches the car to leave (released or declined) via a new `Boarding` hook;
  - hood opens once the car is diagnosed with a procedure fault (dead battery etc.), closes on `Repaired` / `Leaving`;
  - headlights + tail lights on while the car drives, reverse lights too while backing out, all off when parked
    (lit = Neon material + the part's Light enabled).
- **Wired in:** `ShiftService` (`Watch` after spawn, lights in `drive`, `Boarding` hook), `CustomerService`
  (`leave` and `decline` call `Hooks.Boarding` at the car before the customer is removed).
- **Checked in Play:** first customer (Estate) arrived with headlights on, lights off at the stop, driver door
  opened to 70° as the customer got out and closed. On a test Saloon in the play server: hood 0 → 55 on diagnosis
  → 0 on repair, `Board` opened and closed the door, reverse/tail lights on and off, destroy with a door open, no
  errors. Edit preview: all panels of the three cars open the right way.
  **Not checked:** a full shift through release and decline (the `Boarding` hook in a real departure), multiplayer.
- The BatterySignal "Headlights" anomaly still flashes light parts by Material; it runs only while the car is parked
  (lights off), so the two do not overlap.

## 2026-11-24 (Syu + Claude): fewer coin pickups in the shift (Lobby + Gameplay, not published)

- `ReplicatedStorage.PlayerData.CoinConfig` (byte-identical in both places, hash 834450097 both sides):
  `PICKUP_FIRST_DELAY` 20 -> 90 s, `PICKUP_INTERVAL` 40 -> 150 s, `PICKUP_MAX_ACTIVE` 3 -> 1, `PICKUP_LIFETIME`
  90 -> 60 s. Amount per coin (5-15), shift reward and anomaly reward unchanged. No code change in
  `CoinPickupService`.
- **Checked in Play (Gameplay):** shift 1 started, the first coin appeared ~90 s in, only one coin at a time.
  **Not checked:** a full shift to count total pickups.

## 2026-11-24 (Syu + Claude): full-screen role screen + typewriter fonts (Lobby + Gameplay, not published)

- **New `StarterGui.RoleScreen`** (Lobby) replaces the old `LobbyHud.ClassPanel` popup (deleted). Full screen,
  1600x900 design fitted to the screen. Left: your own avatar (character cloned into `Left.Avatar` ViewportFrame
  on open, destroyed on close; camera tunables are attributes `Turn`, `FieldOfView`, `Distance` on the viewport)
  on a painted pedestal, name and worn role. Middle: current role, one action button (BUY with coin price and
  "NEED x MORE" / WEAR / WEARING; colours are attributes on `ActionButton`), Robux button, LEVELS table (one
  `RowTemplate` cloned per level, current level marked). Right: COLLECTION grid (one `CardTemplate` cloned per role,
  LOCKED / OWNED / WEARING) and a detail panel (lore, bonus at your level, XP bar). Top right: coins + LEAVE.
  Opened by the RoleKeeper NPC prompt and the van ROLE button; LobbyHud and TopbarHud hide while it is open.
  Controller: `StarterPlayerScripts.LobbyClient.RoleScreen` (ModuleScript). New wording in `ClassConfig.COPY`
  (ScreenTitle, Levels, Collection, Need, Wear, Wearing, Owned, Leave, per-role `Lore`), identical in both places.
- **Fonts:** Oswald is gone. Large text = **Special Elite** (worn typewriter), small labels/buttons =
  **Josefin Sans SemiBold**, labels written as spaced caps via `PaintUI.Spaced` (shared, identical both places).
  Lobby 13 titles + 20 labels, Gameplay 30 + 38. Roblox does not allow uploading font files; all fonts are Roblox
  built-ins.
- **Checked in Play:** NPC opens the screen; avatar shows; Mechanic bought with coins (800 -> 50) and worn, all
  three columns update; Clerk shows NEED 1200 MORE; gameplay shop terminal with the new fonts.
  **Not checked:** phones (fit scale only), gamepad navigation of the cards, a real Robux purchase.

## 2026-11-24 (Syu + Claude): all UI moved to the paint style + UI motion (Lobby + Gameplay, not published)

- **Shared `ReplicatedStorage.PaintUI`** (+ `PaintUIConfig`), byte-identical in both places, started by `LobbyClient`
  and `ShopClient`. Driven by CollectionService tags:
  - `PaintButton`: hover grows to 1.05, press squashes to 0.94 (UIScale child `Motion`); the paint image (child with
    attribute `Paint=true`) copies the button's `BackgroundColor3`, so controllers that colour buttons by state
    (shop/restock affordable, hotbar active) keep working unchanged; a `PaintLabel` child mirrors the button's own
    Text / colour / size / font (the paint would otherwise cover the button's text).
  - `PaintPanel`: slides up 16 px and fades its paint in when it opens (Visible or its ScreenGui Enabled).
  - Tags copy with `:Clone()`, so template rows (shop items, restock rows, Aizu's new upgrade row) are covered.
- **Converted recipe:** old 9-slice frame `82209239162563` (buttons) -> paint banner `79113488936779`; panel frame
  `104888855026335` -> paint panel `97262305096663` (Slice 180,140,844,500, scale 0.45); grain hidden; header bars
  and list rows get a paint strip; Merriweather titles -> Oswald Bold (documents keep their serif).
  Gameplay: 38 buttons, 6 panels, 8 headers/rows, 12 fonts, 8 animated panels (Repair, Procedure, Workshop shop,
  Restock, Shift report, Case file, Work order clipboard, Pause side). Lobby: 11 buttons, 4 panels, 4 fonts, all
  lobby panels + role picker buttons animated.
- **Left as they were on purpose:** CCTV screen (owner asked for its old button style), Briefing paper, handheld
  gauge/scanner bodies and the work-order clipboard body (objects, not signs; their buttons are painted),
  `RepairUI.FinishButton`, `PauseMenu.Side` and `BuildModeUI.Root.Hint` (their children are in a layout).
- **Lobby coin counter** moved to its own ScreenGui `TopbarHud` (`ScreenInsets = TopbarSafeInsets`), so it sits in
  the Roblox top bar row on every device.
- **Checked in Play:** lobby bar/list/role picker painted, hover 1.05, panel slide; gameplay HUD hotbar, shop
  terminal panel with header. **Not checked:** every gameplay window one by one (repair, procedure, restock with the
  new upgrade row, build mode, case file, pause), phones, gamepad selection (hover motion is mouse only).

## 2026-11-24 (Aizu + Claude): retail shelves use Aizu's steel rack, upgradable to level 3 (Gameplay 82609083848662, not published)

The Fluids Shelf, Parts Shelf and Tool Display now use Aizu's `Shelf_Level_1/2/3` rack mesh (asset 91925089164317)
instead of the old part-built shelves. Each placed shelf has its own level, 1 to 3. Tire Display and Battery Stand
are unchanged.

- **Templates:** `ReplicatedStorage.Shop.DecorTemplates.FluidShelf` / `PartsShelf` / `ToolShelf` are level 1; `_L2` and
  `_L3` copies are levels 2 and 3 (rack 3.57 / 6.57 / 10.07 studs wide, 10.2 tall). Stock sits on the rack's boards via
  the `Slot<n>` attachments on `Base` (attributes Width / Depth / Rows). The old templates are kept in
  `ServerStorage.TemplateBackups.ShelvesBefore_2026-11-24`. Aizu's three source models are still in Workspace.
- **Upgrade:** stand at the shelf → Restock (E) → the top row "Upgrade to level N", $200 for level 2, $400 for level 3.
  Each level multiplies every product's display capacity (level 2 = x2, level 3 = x3). Stock, products, position
  and stored state are kept. A wider shelf is checked like a new placement: if something is in the way, it is
  refused, nothing is charged, and the message says to move it somewhere wider. Shopper spots grow with the width.
- **Config:** `DecorationConfig.SHELF_LEVELS` (cost, DisplayScale, text), `UPGRADE_COPY`, `LEVEL_ATTRIBUTE`
  ("ShelfLevel" on the model), `LEVEL_TEMPLATE` ("%s_L%d"), `Upgradable = true` on the three items, helpers
  `MaxLevel / ClampLevel / TemplateName / DisplayScale`.
- **Code:** `DecorationService` (level saved in `entry.State.Level`, level-aware spawn / placement / Place / Move,
  `Upgrade(id)`, decor state publishes `StoredLevel`), `PlacementRules` (optional level), `ProductInventoryService`
  (`CapacityOf`, `Upgrade` action on `RetailAction`), `RetailAnomalyCatalog` (EndlessShelf uses the shelf's
  capacity), `BuildModeController` (ghost and checks use the shelf's level), `RestockController` (upgrade row; the
  window follows the shelf when it is respawned).

Tested in solo Play: the three level 1 racks spawn with stock; Parts shelf 1 → 2 → 3 through the remote (caps 6 → 12
→ 18, bank $1000 → $400, fourth upgrade refused); the Fluids $200 button clicked in the Restock window: refused while the
level 3 Parts rack stood next to it (no charge), then upgraded once the rack was stored, and the window stayed open on
the new shelf; stored level 3 shelf kept its level, build ghost was 10.07 wide, server refused spots only a level 1
shelf fits; placed again with all stock, reachable. No console errors. Studio save is off in this place, so the test
upgrades did not persist.
Not tested: phones and gamepad (the upgrade row in the Restock window), multiplayer, a shopper buying from a level 3 rack.

## 2026-11-23 (Syu + Claude): sketch UI repainted after Aizu's review (Lobby + Gameplay, not published)

Aizu: "looks like marker scribbles, not paint on a wall". Every ink texture is swapped for a paint version
(`assets/anomaly_ink_ui/make_paint.py`: solid paint swipe, soft rough edge, dry-brush drag only at the ends, grain and
wall pores; ids in that folder's README) and every PermanentMarker label is now **Oswald Bold** (painted-sign look).
Lobby: 15 images + 9 labels (role picker, van ROLE button, coin counter, RoleBoard sign). Gameplay: 5 images + 3 labels
(cash, shift box, coin counter, role badge). Old ink ids are no longer used anywhere.
Checked in Play: role picker (locked / owned / selected / Robux states) and gameplay HUD.

## 2026-11-23 (Syu + Claude): coins, buyable roles, role NPC in the lobby, coin pickups (Lobby + Gameplay, not published)

Two currencies now, kept apart:
- **Cash** (unchanged): in-shift money / shop bank (`Workshop.Bank`) for garage upgrades, stock and staff at the
  shop terminal (`TycoonConfig`, `EconomyService`, `UpgradeService`).
- **Coins** (new): lobby currency, saved in ProfileStore (`TEMPLATE.Coins`). Used to buy roles.

- **Roles are no longer free.** New players have no role (`Class.Selected = ""`, no bonus, badge hidden). Roles are
  bought with coins (Mechanic 750, Diagnostic 1000, Security 1000, Clerk 1250, `ClassConfig.PRICE`) or with Robux
  (developer products in `ClassConfig.PRODUCTS`: Mechanic 3735167817 / 49 R$, Diagnostic 3735167853 / 79 R$,
  Security 3735167861 / 79 R$, Clerk 3735167872 / 99 R$, created 2026-11-23 through Open Cloud, on sale).
  `Class.Owned` holds what you own.
- **Shared data modules (byte-identical in both places, hash-checked):** `PlayerDataConfig` (Coins, Class.Owned,
  Receipts, MAX_RECEIPTS, RECEIPT_SAVE_TIMEOUT), `ClassConfig` (PRICE, PRODUCTS, NONE, new COPY), new `CoinConfig`
  (SHIFT_REWARD 100, ANOMALY_REWARD 25, pickups 5-15 every 40 s, max 3 at once, 90 s lifetime), `PlayerDataService`
  (AddCoins, BuyClass handler, coins in RecordShift, **sole owner of `MarketplaceService.ProcessReceipt`**: grants a
  role, records the PurchaseId in the profile, returns PurchaseGranted only after `OnAfterSave`; NotProcessedYet on
  error or shutdown). Remotes `SetClass` and `BuyClass` exist only in the lobby.
- **Coin rewards (Gameplay):** +100 per finished shift (RecordShift), +25 to every player when an anomalous car is
  quarantined (`ShiftService.settle` -> `CoinPickupService.RewardAnomaly`), random pickups during the shift:
  `ShopSystem.CoinPickupService` clones `ServerStorage.CoinPickup` at `Workspace.ShopSetup.Markers.CoinSpots`
  (12 spots, move them freely). Client `CoinController` spins coins and shows the HUD counter
  (`MainHUD.TopRight.Coins`). Notices `CoinAnomaly` / `CoinPickup` in `ShiftShared.COPY.Notices`.
- **Lobby:** `Workspace.RoleBoard` = NPC `RoleKeeper` by the filing cabinets next to the side door, `RolePrompt`
  (E) opens the role picker, wall sign "ROLES". Cards show LOCKED + gold coin price button, Robux button (hidden
  while the product id is 0), owned -> SELECT / SELECTED. Coin counter top-right (`LobbyHud.Coins`).
  The van ROLE button still opens the same picker. New icon `ink_coin.png` = `rbxassetid://97872818471379`.
- **Checked in Play:** lobby NPC prompt opens the picker; with 800 test coins, Mechanic bought (800 -> 50) and
  selected; Diagnostic refused with "Not enough coins."; gameplay coin spawned after 20 s, picked up (+7), HUD and
  notice updated.
- **Checked:** the lobby cards show the Robux buttons with prices read from `GetProductInfo` (Studio showed
  45 / 72 / 72 / 90, the price shown to the test account, not the configured price).
- **Not checked:** a completed Robux purchase (receipt -> role granted after save), anomaly reward and shift reward in a real full shift, phone layout
  of the bigger picker. Existing warning seen once: "Maximum event re-entrancy depth exceeded ... UIFit line 15"
  (briefing/report sheet fit, not touched here).
- **Open item:** test a real Robux purchase on a live server once published (Studio purchases are test purchases).

## 2026-11-23 (Syu + Claude): role (class) system + ink-brush sketch UI, first pass (Lobby + Gameplay, not published)

Four work roles, picked in the lobby van, levelled with XP saved in ProfileStore, each with one bonus in the shift.

- **Data (identical in both places, hash-checked):**
  - New `ReplicatedStorage.PlayerData.ClassConfig`: roles `Mechanic`, `Diagnostic`, `Security`, `Clerk`, max level 10,
    XP curve `150 + (level-1)*75`, bonus per level, all wording in `ClassConfig.COPY`, helpers `LevelFor`, `Multiplier`,
    `ForPlayer`, `Best`.
  - `PlayerDataConfig.TEMPLATE.Class = { Selected, Xp = { per role } }`. The lobby copy also got Aizu's `Workshop`
    section, so both copies are the same file again. `CLASS_RATE_SECONDS = 0.5`.
  - `PlayerDataService` (still the only data owner): sanitises `Class`, renders attributes `Class`, `ClassLevel`,
    `ClassXp`, `ClassXpNeeded`, `ClassXp_<role>`; `RecordShift` also gives the selected role `120 + cash*0.5` XP.
    Remote `PlayerData.Remotes.SetClass` exists **only in the lobby** (validated id, rate limited), so the role can not be
    changed mid-shift.
- **Bonuses (Gameplay):**
  - Mechanic: repair holds 10% shorter (+2%/level). Server writes `BaseHold` on the wheel and procedure prompts;
    client `ShopClient.ClassController` sets the local `HoldDuration` from it (no compounding).
  - Diagnostic: gauge/scanner read 15% faster (+3%/level): `WorkshopService` read delays, `GaugeController`,
    `ScannerController`.
  - Security: shove cooldown 10% shorter (+3%/level): `CountermeasureService`.
  - Clerk: tips 10% bigger (+4%/level), best Clerk in the server counts: `ShiftService` settle.
- **UI:**
  - Ink textures made procedurally (`assets/anomaly_ink_ui/make_ink.py`, no AI, no text; ids in that README):
    banners `86190013221458` / `100483889946283`, underline `139982717940189`, panel `91857170570817`,
    ring `124651309308951`, blot `119578760574207`, sketch frame `108316920888323`. White, tinted by `ImageColor3`.
  - Lobby `LobbyHud.ClassPanel` (one `CardTemplate` cloned per role; selected card gets the sketch frame and a red
    stamp button; colours for idle/selected are attributes on `SelectButton`) and `CarPanel.Body.RoleButton`
    (paper brush banner, "ROLE  MECHANIC LV 1"). Car panel hides while the picker is open. Font: PermanentMarker.
  - Gameplay `MainHUD`: Cash and ShiftBox sit on black ink strokes (old frame/grain hidden, not deleted);
    new `TopRight.ClassBadge` (paper brush banner).
- **Checked in Play:** lobby picker opens from the van, switching role updates card + badge; gameplay badge shows,
  Mechanic hold 2.0 -> 1.8 at LV1 and 4.0 -> 2.88 at LV10 on a test prompt; no new errors.
- **Not checked:** XP from a real finished shift (Studio API access is off so profiles are not saved, and the lobby
  role does not carry into a Studio test of the gameplay place); Diagnostic/Security/Clerk numbers in a real shift;
  phone layout of the picker (it is fitted with the `Fit` UIScale like the other lobby panels).

## 2026-11-22 (Aizu + Claude): build mode, shop terminal and restock restyled to the monochrome UI (Gameplay 82609083848662, not published)

These screens were still in the old olive/amber look. They now follow the monochrome UI pass (as `RepairUI` / `MainHUD`):

- **Panels:** `191916` at 0.12 with tiled grain `99310308346139` and 9-slice panel frame `104888855026335`
  (40,40,472,472, scale 0.6), plus a `373734` header bar with a Merriweather title.
- **Buttons:** button frame `82209239162563` (14,14,114,50) plus grain. Light `d3d3d0` keycaps.
- **Text:** greys only. RobotoMono for numbers, SourceSans for prose.

What changed on each screen:

- **`BuildModeUI`:**
  - Banner: header with title + item name; the status line got a small LED (green/red is kept as an instrument colour).
  - The key hint is a row of keycaps, shown only with a keyboard.
  - Tray has a header strip; slots use the button style with a white outline on the selected one.
  - Side buttons have a keycap + `Label` child (the controller now sets `Snap.Label.Text`).
- **`LayoutAssets.ShelfStatus`:** sized in studs (5.6 × 2.4), so labels shrink with distance instead of piling up.
  LED + short title (REACHABLE / BLOCKED / NO WAY IN / NO WAY TO TILL), two short lines (door / till distance;
  spots · seen · lit).
- **`WorkshopShopUI`, `RestockUI`:**
  - Same panel recipe; tabs, close and buy buttons framed.
  - ZIndexBehavior changed Global → Sibling, so the frame/grain layers draw.
  - Tabs 96 wide so all 7 fit the panel.
- Code: `BuildModeController` (LED, item label path, keycap labels, slot outline refresh on select/cancel);
  `LayoutConfig` (shorter label text, grey function LED).
- **✅ Checked in solo Play at 1222×591:** build mode idle and placing (LED green/red), shelf labels (with
  AlwaysOnTop switched off on the live copy, because Studio screenshots skip always-on-top billboards), DECOR tab,
  Restock window.
- **Not checked:** phone sizes, gamepad, the tab row after the 96-px change.

## 2026-11-22 (Aizu + Claude): layout drives the shop: shelf access, functional furniture (Gameplay 82609083848662, not published)

Detail: **[RETAIL_DECOR_HANDOFF.md](RETAIL_DECOR_HANDOFF.md) → "Layout drives the shop"**.

- New `LayoutService` + `ReplicatedStorage.Shop.LayoutConfig`: per shelf access (free browse spots), walking
  distance to door and till, visibility from the door, lit; re-run only on furniture/shop changes or a shopper's
  report. Results as model attributes + `State.Layout`.
- Shoppers pick only reachable shelves, weighted by stock, preference, visibility, light and distance; they share
  browse spots, wait or move on when a shelf is full, and switch shelves (or leave) when one turns out blocked.
- Placement: till/queue/waiting/exit paths stay hard; blocking a shelf only warns; leaving no reachable shelf is refused.
  Path checks now parallel and cached (0.2–0.4 s per placement, was 2.9 s).
- Functional furniture: cabinets/storage shelves add backroom space (can't be stored if stock would overflow),
  workbench speeds repair steps nearby, tool chest speeds the mechanic, chairs/sofa are real waiting seats, lamps
  light shelves, new **CCTV Monitor** item. DECOR tab marks FUNCTION vs COSMETIC; build mode shows status labels.
- Changed: `DecorationService`, `ProductInventoryService`, `RetailCustomerService` + config, `CustomerService`
  (seat choice), `ProcedureService`, `StaffService`, `RepairConfig`, `UpgradeService`, `ShopServer`,
  `DecorationConfig`, `ShiftShared`, client `BuildModeController`, `WorkshopShopController`, `ShiftController`;
  templates `WaitingChair`/`Sofa` (Seats), new `DecorTemplates.CctvMonitor`, `LayoutAssets.ShelfStatus`.
- **✅ Play-tested solo** (real remotes): blocked shelf warning + skip, runtime block → re-check + replacement shelf,
  visibility, last-shelf refusal, stock kept through store/place, crowding (max 2 on a 2-spot shelf), storage
  capacity + store guard, placed chair used by a service customer, workbench hold 1.2 → 0.96 s and back, mechanic
  45 → 38 s with a tool chest, lamp radius, CCTV monitor, save round trip.
- **Not tested:** labels on screen (viewport stopped rendering), phones/gamepad, multiplayer, hard-path refusal
  in practice, a natural battery job at the bench.

## 2026-11-22 (Aizu + Claude): retail shop, stock, free decoration, build mode (Gameplay 82609083848662, not published)

Full detail, data layout and the test table: **[RETAIL_DECOR_HANDOFF.md](RETAIL_DECOR_HANDOFF.md)**.

- **Retail:** supplies aisle with 5 shelves west of the bays; shoppers (4 profiles) browse real shelf stock, carry a
  basket, queue at the same till as service customers and are served with *Ring it up / Refuse*. Hybrid: service
  customers may add shelf items to their repair bill.
- **Stock:** backroom (supplier orders, SUPPLIER tab), display (shelf slots, Restock prompt with +1 / FILL), repair
  reserve (`Workshop.Stock`, untouched by retail). Reservations prevent double-selling; payment settles once.
- **Decoration:** DECOR tab (32 items), build mode on **B** with green/red ghost, rotate, snap, move, store, per-object
  locks, server path check so furniture can't block customers. Appeal / comfort / light have gameplay effects.
- **Anomalies:** 17 retail events in `RetailAnomalyCatalog`, merged into the existing Director (shopper, product,
  cashier and CCTV-only); 3 of them lock the till with the basket kept.
- **✅ Play-tested solo:** spec tests 01–13, 17, 18 (see the handoff). Tests 14 and 15 only simulated (JSON round trip,
  fake lock owner). Test 16 (4 players), phones, gamepad and a real DataStore rejoin **not tested**.
- Fixed while testing: queue thread crash (would have soft-locked the shift), ghost highlight not rendering, PLACE
  button dragging the ghost on PC, hybrid picking empty shelves, basket angle.

## 2026-11-22 (SyuQyu + Claude): full-screen CCTV with map buttons and look controls (Gameplay 82609083848662, not published)

- **CCTV is now full screen** (horror-cam style, in our monochrome look). `StarterGui.CCTVUI.Screen`: `Feed` (camera
  name, timestamp and REC stacked top left, scanlines, vignette, switch flash) fills the screen; `MapPanel` bottom
  right (site map, click a CAM tag to switch); `LookPad` bottom left = four 72 px buttons in the normal panel style
  (grain + metal frame, ▲ ◀ ▼ ▶) laid out like keyboard arrow keys (▲ on top, ◀ ▼ ▶ below; hold to look, the arrow
  lights up while held, colour = button attribute `PressedColor`); `TopRight` in the very top corner has LOG, EXIT,
  the key hint under them and the pop-up event log below. Every group has a `UIScale` named `Fit` set from the screen
  height (`CCTV_UI_REFERENCE_HEIGHT` 900, min 0.65, max 1.25).
- Removed: the desk layout (camera list, controls panel, note, header, `CamTemplate`, `CCTV_DESIGN` and its config).
  Old desk kept in `ServerStorage.UILegacy` (`CCTV_Desk_2026-11-22`, `CCTV_CamTemplate_2026-11-22`); delete when
  nobody needs it.
- Keys: Q / E or LB / RB or 1–4 switch camera; W A S D, arrows, D-pad look; L / Y log; R recording; Backspace / B exit.
  Arrows and D-pad left/right used to switch camera and now look around.
- Look limits per camera: marker attributes `PanYaw` / `PanPitch` (defaults `CCTV_PAN_YAW` 40, `CCTV_PAN_PITCH` 18),
  speed `CCTV_PAN_SPEED` 50 °/s. Each camera remembers where it was pointed. Wording in `ShiftShared.COPY.Cctv`
  (`Exit`, `Log`, `Pan`, `Hint*`; the desk-only strings were removed).
- `CctvAnomalyController` untouched: it still gets `Show(marker)` on every switch, so CCTV-only anomalies keep working.
- **✅ Play-tested solo (PC):** opens from the monitor; W A S D panned ~40° / ~15° and stopped at the limits while the
  character stayed put; holding ◀ with the mouse panned and stopped on release; clicking CAM 03 on the map switched;
  L opened the log; Backspace restored the normal camera and movement. Layout checked at 576, 720 and 1080 px tall.
- **Not tested:** phone touch on the pan buttons and map, gamepad, CCTV-only anomalies with a turned camera.

## 2026-11-20 → 21 (SyuQyu + Claude): cars, customer cars, office, shop front, paper notice, HUD fix (Gameplay 82609083848662 + Lobby 111351856377896, not published)

Written up on 2026-11-22; the work itself came before Aizu's gameplay-loop entries below. Full detail:
**[GAMEPLAY_SHOP_HANDOFF.md](GAMEPLAY_SHOP_HANDOFF.md)**.

- **Test cars:** BMW 3 Touring, Mercedes SLK 55 (Forza 7 rip) and Toyota Camry split in Blender (doors, hood, boot,
  separate lights, tyre/rim), exported to `assets/anomaly_*_test` (local, not in this repo). Test only.
- **Customer cars ✅ Play-tested solo:** templates `ServerStorage.VehicleTemplates/Estate`, `Roadster`, `Saloon`
  (Sedan contract: `Root` + hub/jack/contact/prompt attachments, `Wheels`, welded `Body`). `ShiftConfig.VEHICLE_TEMPLATES`
  random pick, 10 colours; paint = parts with attribute `Paint`, plates = every `PlateGui`. `VehicleService.FitWheel`
  uses the car's own wheel. Glass = lobby van look (transparency 0.75). EU plates also on the lobby vans.
- **Office restored ✅:** `Workspace.ShopSetup.Office` was in ServerStorage after the map swap (shift could not start).
  Chairs sit invisibly on the map's own bench seats; clock, radio, CCTV monitor placed; old visuals in
  `ServerStorage.OfficeLegacy`.
- **Shop front:** `ShopFrontService` + `ShopFrontConfig`. Shutters are the map's own parts tagged `ShopShutter`
  (the six `Garage.Rolling.RollingGate` strips = group `Bays`, `Workspace.WindowShutter` = group `Window`); they open
  and close by stretching along their own Y axis (attributes `OpenSize`, `ClosedSize`, `FixedSide`, `StartOpen`).
  Panel `Front.ShutterPanel` (BAYS / WINDOW buttons, lamps), office door `Front.OfficeDoor` (hinge away from the
  handle, swings into the hallway). Bays start open, window closed; the first customer waits for both; bays and
  window lock while a customer is in. **Tested:** panel prompts, door, lock, shift waiting for the window (on the
  earlier curtain version). **Not tested in Play:** the final stretch-the-strips version (Studio previews of open and
  closed only; the MCP play button got stuck).
- **Night notice as paper ✅:** `BriefingUI.Dim.Sheet.PaperHolder` (aged paper 9-slice, tape, shadow, coffee ring),
  textures generated procedurally, provenance in the GUI attribute `TextureProvenance`.
- **HUD auto-size fix (the prompt bar that kept stretching):** decorations in auto-sized boxes are now direct
  children at exactly `(1,0,1,0)`, padding on an inner element, no nested scale frames. `BottomLeft.Notice` and
  `TopRight.Cash` are now `Frame` + `Label`; `TopLeft.ShiftBox` labels are in `Body`; the prompt `Fill` is a direct
  child (`PromptController` reads its height from the template). ✅ Verified in Studio edit mode (boxes grow and
  shrink, prompt stays 104 px while the hold bar fills); **not checked in Play**. Lobby HUD not scanned yet.
- **Open:** check the shutters and the HUD in Play; scan `LobbyHud` for the same auto-size pattern; radio loudness
  (it plays at 0.45 within 40 studs: louder or silent?); replace or license every test car before publishing.

## 2026-11-22 (Aizu + Claude): master gameplay prompt finished, phases 6–8 (Gameplay place 82609083848662, not published)

Final delivery report (what is tested, what isn't, what is blocked): **[GAMEPLAY_LOOP_HANDOFF.md](GAMEPLAY_LOOP_HANDOFF.md)**.

- **Countermeasure (TEST 09) ✅ Play-tested solo:** before purchase G is not bound and the server answers
  `CounterLocked`; bought at the rack ($600) → G / R1 / touch SHOVE bound; real G press 6 studs in front of a forced
  Lurker → "It staggered back.", Lurker anchored for the stun, then removed (recorded "Repelled by the
  countermeasure"); second press → cooldown notice. Note: a Lurker within 3.4 studs grabs at once (2.5 s stun), so the
  shove must land before it reaches you.
- **Radiator procedure ✅:** rack II + radiator bought → Overheating car (118 °C, P0217) → scan → 6 steps
  (jack up 0.5 studs, wrench ×2, fit radiator: stock 1 → 0, wrench, jack down) → 89 °C, codes clear → rescan Verified.
- **Full natural shift ✅ (3 customers, Overheating forced, customer 1 anomalous):** anomalous customer's tray locked
  at the window by itself (WrongCustomerRecord fired at the counter), greyed RELEASE click did nothing, QUARANTINE →
  tray closed, $0, customer walked out. Customers 2 and 3 released and paid ($227, $200; tray Open → Closing → Closed).
  Shift ended: report with 3 jobs, $427, the quarantined anomaly and its findings in the notes, wages 0 (no staff),
  bank saved in the state (1017).
- **Fixed: customers stuck on the waiting-room bench.** `standUp` cleared `Sit` but the bench `Seat` grabbed the
  customer again on touch, and `goTo` reported success anyway, so the cashier talk played from the bench and a
  quarantined customer never left. `CustomerService.standUp` now disables that seat for `CustomerConfig.SEAT_REARM_SECONDS`
  4 (re-enabled before anyone sits); `goTo` re-paths up to `PATH_RETRIES` 2 when `STUCK_STEPS` 2 steps in a row fail,
  and stands the customer up first if still seated. Tested: customer walks bench → window (0.9 studs off the mark) and
  out after quarantine, every time in the next shift.
- **Fixed: shift-report notes doubled punctuation** ("Halim..", capital after ";"): `ShiftController` trims each
  finding's full stop and lowercases its first letter before joining. Not re-checked on screen.
- Events seen firing on their own this session: PassengerShadow, WrongReflection, MovingEquipment, EmptyFootsteps,
  WrongCustomerRecord (twice). SilentPayment forced (RadioDies) ran clean. WrongLicensePlate's Run/Finding tested in Edit
  on a real car template (both variants); in play it was correctly refused because that customer's profile already had
  the plate anomaly.
- **Test switches reverted:** `ShiftConfig.FORCE_FAULT = nil`, `AnomalyConfig.TEST_INDEX = nil`. A normal shift was
  started afterwards (random fault DeadBattery, no errors). No ZZ leftovers.
- Co-op and saves reviewed in code only (Studio can't run 2 players and has no DataStore access here): see the handoff.

## 2026-11-21 (Aizu + Claude): master gameplay prompt, phases 0–5 (Gameplay place 82609083848662, not published)

Working from the user's "MASTER IMPLEMENTATION PROMPT" (full gameplay loop, cashier, Anomaly Director, tycoon,
staff, countermeasure, co-op). Backups of every Shop script before this work:
`ServerStorage.ScriptBackups.2026-11-21_BeforeGameplayLoop` (48 scripts as disabled ModuleScripts).

**Phase 0 audit (what already existed and is kept):** shift loop (3 customers), customer NPC + routes, work
order, gauge/scanner/jack/wrench tools, FIT THE WHEEL tire repair, release/quarantine stamp decision at the
service window, 5 anomalies (A1–A5), CCTV, case file, end-of-shift report, ProfileStore saves (teammate's
`PlayerDataService`), matchmaking, shutters. Missing: front-of-shop arrival, dialogue choices, multiple bays,
battery/radiator repairs, cashier tray, Anomaly Director, tycoon, staff, countermeasure.

**Phase 1 ✅ Play-tested solo:** customer arrival rebuilt.
- Markers `Workspace.ShopSetup.Markers.Arrival`: `CustomerVehicleSpawn` (road, z 245), `ArrivalPath/1..3`,
  `CustomerVehicleStop` (forecourt in front of bay 2), `CustomerTalkPoint`, `CustomerExitPoint`,
  `DeparturePath/1..3`. Tags `CustomerSpawn`, `CustomerStop`, `CustomerTalkPoint`, `VehicleExit`.
- Three bays: `Bay1CarSpot`, new `Bay2CarSpot` (z 86), `Bay3CarSpot` (z 110), tag `RepairBay`, attribute `BayIndex`.
- `VehicleService.DriveAlong` (multi-point drive with speed ramp, smooth heading, optional reverse),
  `VehicleService.Rebase` (moves the car's jack rest pose when it changes spot). Tunables in `VehicleConfig.DRIVE_*`.
- New `BayService` (free bay, reserve, queue waiters, release). New `DialogueService` + remotes
  `DialogueOptions` / `DialogueChoose` (server validates token, option, distance; timeout 60 s).
- `CustomerService`: state machine on the model attribute `State` (and car attribute `CustomerState`), states in
  `CustomerConfig.STATES`. Car stops out front → customer gets out → pathfinds to the talk point → Talk →
  greeting by personality (Tired / Nervous / Chatty / Curt) → complaint → options *What happened? / How long? /
  I'll take a look / I'm not available*. Accept = keys + work order, car drives into a free bay, customer walks to
  the waiting room. Decline = customer drives off, logged as "Declined", reputation −1 at shift end.
- `DialogueGui.Choices` + `OptionTemplate` (keys 1–4 or click, Modal so the mouse is free).
- Verified: car route road → stop → bay 1 (8 s), customer exit + talk point, dialogue lines and options, accept →
  bay + waiting room + order created; gauge and scan prompts work in the new spot.

**Phase 2 (battery ✅ Play-tested solo; radiator tested 2026-11-22):**
- Faults now picked per customer: `RepairConfig.FAULTS` (FlatTire 4, DeadBattery 3, Overheating 3 needs rack level 2).
  Bad readings (`BAD_BATTERY_*`, `BAD_ENGINE_TEMP_*`, `FAULT_CODES`) are set on the car; the scanner reports them.
- New `ReplicatedStorage.Shop.ProcedureShared` (step lists: battery 5 steps, radiator 6 steps with jack up/down),
  `ProcedureService` (server: engine-bay prompt shows the current step, checks tool, takes the part from the rack,
  keeps progress on the car attribute `ProcedureStep`, so nothing resets if interrupted).
- Each car template got `Root.Engine` attachment + `EnginePrompt`.
- `WorkshopService.scan` diagnoses battery/radiator faults and verifies them after the repair.
- New `ProcedureUI` (copy of the repair card with a step template) + client `ProcedureController` (shows while the
  engine-bay prompt is on screen).
- Tire changes now use a spare tire from the rack (`NoTire` notice when empty).
- Verified: dead-battery car → scan diagnoses → 5 steps (wrench/hands/part) → battery stock 2→1 → rescan → Verified →
  objective "Call … back".
- Test switch `ShiftConfig.FORCE_FAULT` was used here; set back to nil on 2026-11-22.

**Phase 3 cashier ✅ Play-tested solo (normal pay, mid-payment interrupt, locked → quarantine):**
- New `Workspace.ShopSetup.Front.Cashier` on the service-window ledge (no map change): sliding `Tray` (diamond
  plate, lips, `Cash` bundle, attribute `OpenOffset`), `Slot` guard, `LockLamp` (green idle / amber open / red
  locked, colours as attributes), counter bell (`BellDome.PromptPoint.CallPrompt` "Call customer"), markers
  `CustomerCashierPoint` (tag `CashierPoint`), `CashierInteractionPoint`, `CashTrayPosition`. Sounds: bell PSE
  9114132512, tray slide PSE 9125690244, lock clunk 9113437465.
- New `CashierService` + `CashierConfig`: tray states Closed / Opening / Open / Locked / Closing (State attribute
  `CashierTray`), `Open`, `Close`, `Lock`, `Unlock`, `Pay` (2.6 s window that an anomaly can cancel), `Interrupt`,
  bell prompt.
- `CustomerService.callBack` rewritten: Call (bell when the order is Verified, or the seated customer's prompt
  any time) → walks to the window → dialogue → tray opens → stamps. RELEASED = customer pays into the tray, server
  deposits, tray closes, customer leaves. QUARANTINE = tray closes, no pay. Not yet = back to the seat.
- Anomalous customer at the till: if the customer is flagged (`customer.Manifest`, or model attribute
  `AnomalyManifest`, which the Director will set), the tray **locks**, anomaly lines play, order gets
  `TrayLocked = true`, RELEASED is refused by the server and greyed on the stamp ("tray locked · no payment"),
  only QUARANTINE resolves it (then the tray unlocks). If the flag is set during the payment window, the payment
  is cancelled and the tray slams shut.
- Design call: only anomalies that *openly manifest* lock the tray. Subtle data anomalies (wrong plate, low
  mileage, changed look) do not, so the player still has to judge them; the truth stays hidden until the report.
- Seen once, not reproduced: a "Not yet" arrived from the client right after the stamps opened (customer went back
  to sit). Second run behaved. Watch for it in playtests.

**Phase 4 Anomaly Director (core ✅ Play-tested solo with forced events; natural random firing not yet observed):**
- New `AnomalyDirector` (server): data-driven, weighted pick per trigger, chance per trigger
  (`AnomalyConfig.DIRECTOR.TRIGGER_CHANCE`), escalation by customer index and shift number, per-event cooldown,
  anti-repetition (last 3), conflicts, max 1 major + 2 subtle at once, global gap 18 s, major gap 150 s, quiet idle
  loop (25–50 s) firing IdleWorkshop / EnvironmentalTrigger / RandomOpportunity. Shift seed per shift
  (`DIRECTOR.TEST_SEED` to reproduce; current seed in `ServerStorage` attribute `AnomalyShiftSeed`). History
  (event, variant, time, location, customer, vehicle, interaction, resolution, evidence). `ActiveSources()` for the
  security guard. `Force(id, variant)` only through `ServerStorage.AnomalyDebug` (BindableFunction, Studio only).
- New `AnomalyCatalog` (data + run functions): the 12 prototypes, each with triggers, requirements, variants,
  duration, cooldown, detectability, signal: WrongLicensePlate, PassengerShadow (rear seat / camera only),
  RepeatedDialogue (exact / stutter, manifests), WrongReflection (different person / no face / facing away, in
  the service window glass), BatterySignal (scanner / headlights, manifests), MovingTool, UnknownFigure (CCTV only,
  standing / closer each time), FutureFootage (CCTV only, shows the next customer's car, which then really comes),
  WrongCustomerRecord (manifests), SilentPayment (silent / radio dies, manifests), EmptyFootsteps (past the bay /
  behind you), MovingEquipment (slid / turned to face). Customer events only fire on the shift's anomalous
  customer, so the end-of-shift truth stays consistent. Their findings go into the report
  (`spec.EventFindings`, shown through `AnomalyService.Reveal`). Moved props go back at the next shift.
- Triggers wired: arrival, before/during dialogue, inspection (gauge, scan), repair steps and tire jobs, after
  repair, before cashier, cashier dialogue, cashier transaction, CCTV watching (new remote `CctvWatching`), idle.
  The old A1–A5 stay as each anomalous customer's built-in profile.
- CCTV-only: server publishes State attribute `CctvEvents`; models that only clients may draw are replicated in
  `ReplicatedStorage.Shop.AnomalyCctv.Live`. New client `CctvAnomalyController` spawns them locally under
  `Camera.CctvOnly` only while that camera is on screen. Verified: the CAM 02 figure existed on the client only
  while CAM 02 was selected, never on the server or in the normal world.
- Templates: `ServerStorage.AnomalyTemplates.ShadowFigure`, `.Footsteps` (Roblox built-in footstep sound),
  `ReplicatedStorage.Shop.AnomalyCctv.Figure`. Props tagged `AnomalyMovable` (attribute `MoveKind`): office chair,
  two tire stacks, two traffic cones inside the shop.
- Verified forced: PassengerShadow, UnknownFigure (CAM 02 only), MovingEquipment, EmptyFootsteps, RepeatedDialogue
  → cashier tray locked on arrival without opening, FutureFootage (car drawn on CAM 01 only), MovingTool.
  Not yet verified: WrongLicensePlate, WrongReflection, BatterySignal, WrongCustomerRecord, SilentPayment in play.
- Fixed: the service order showed through the CCTV feed window; CCTV now hides `WorkOrderUI` while open.
- Test switch `AnomalyConfig.TEST_INDEX = 1` was used here; set back to nil on 2026-11-22.

**Phase 5 tycoon + staff ✅ Play-tested solo:**
- HUD cash now shows the **workshop bank** (`Workspace` State attribute `Workshop`), not this shift's takings. Starts
  at $0 for a new owner. The report still shows the shift's earnings.
- Shop terminal: prompt `Workspace.ShopSetup.Front.ShopTerminal.ShopPrompt` at the office parts rack (tag
  `PartsRack`). New `StarterGui.WorkshopShopUI` (tabs Parts / Parts Rack / Employees / Security / Defense, rows from
  `ItemTemplate`, bank + rack stock in the header, Backspace or X closes) + client `WorkshopShopController`.
- Server `UpgradeService`: RemoteFunction `WorkshopPurchase` (keys `Part:<name>`, `Rack:Upgrade`,
  `Staff:Mechanic`, `Staff:Security`, `Defense:Countermeasure`); checks you're at the rack, 0.4 s rate limit,
  money, rack capacity, rack level. All prices in `TycoonConfig`. Wages charged at shift end (notice shows paid /
  short).
- Rack: level 1 holds 6 (tires, batteries); level 2 ($400) holds 14 and unlocks radiators, which is also what makes
  overheating cars start arriving (`RepairConfig.FAULTS` MinRack).
- New `StaffService` + templates `ServerStorage.StaffTemplates.Mechanic / Security`, markers
  `Markers.Staff.MechanicHome`, `Markers.Staff.SecurityPatrol/1..5` (5 = CCTV desk, attribute `CctvDesk`).
  - Mechanic ($300, wage $40): waits 6 s after a car is parked, then repairs tire or battery jobs the players haven't
    started, using rack stock; marks the order Verified and tells everyone to call the customer. Never talks to
    customers, never touches the till or the stamps. Stops if a threat is active.
  - Security guard ($350, wage $45, level 2 training $300): patrols, watches the cameras at the desk, every 4 s rolls
    detection on active Director sources (level × event detectability, 3 tries per source, range 60), tracks at most
    **2** at once (`MaxTrackedAnomalies`), warns everyone ("Security: Object out of place, bay 2 (23:44)").
    CCTV-only events only while at the desk.
- Studio-only test hook `ServerStorage.EconomyDebug` (BindableFunction, adds money).
- Verified: bank $1,500 → rack II (real button click), 2 radiators, mechanic, guard, a tire = $275 left; second
  mechanic and the countermeasure refused correctly; unknown key refused. Mechanic did a full battery job
  (5 steps, battery stock 2 → 1, order Verified) while BatterySignal fired on its own mid-job. Guard tracked 2 sources
  and ignored the third.
- Seen: the guard's CCTV-desk point sits behind the office door; it stood just outside the office but still counted
  as "at the desk". Move point 5 or open the door path.

**Economy foundation (part of phase 5):** `ReplicatedStorage.Shop.TycoonConfig` (prices, parts, rack levels,
staff, countermeasure, pay per fault), `EconomyService` (workshop bank, stock, rack level, staff, saved in the
**host's** profile under `Workshop`; `PlayerDataConfig.TEMPLATE.Workshop` added). Payments deposit into the bank.
Free supplier delivery tops up 1 tire + 1 battery at each shift start.

## 2026-11-19: CCTV rebuilt to the user's "security system" reference ✅ (solo Play-tested, not published)

- **New `CCTVUI.Desk`** (design 1280×720, one UIScale fit):
  - Paper header plate: cog + wrench logo, JOTHEM AUTO REPAIR / SECURITY SYSTEM v1.2.
  - CAMERA NETWORK ● ONLINE box.
  - Camera list (`Cams.List`, cards from `CamTemplate` with a thumbnail, code and area).
  - CONTROLS: ▲▼ select, ▶ view recording, X exit monitor, with key hints under each label.
  - The feed window, with burnt-in camera name, blinking REC, a "11/18/1997 11:40:02 PM" style stamp, scanlines,
    vignette and scan bar.
  - EVENT LOG and SITE MAP panels, and a taped paper NOTE with a red stamp.
  - Metal backplate frames mask everything except the feed.
- **Feed framing:** the feed is a window onto the real camera. `frameCamera` widens the FOV and angles the camera
  so each marker's own FieldOfView fills exactly the window.
- **Site map** is drawn from `Markers.Areas` and the CCTV markers (positions and look directions), so it follows
  map changes. Click a tag to switch; the selected tag is green with a view cone.
- **Event log:** a real motion check runs once a second, only while viewing. It looks for players and
  `Workspace.Customers` NPCs that move in a camera's view cone (90 studs, 48°, line of sight). It logs "Motion
  detected." straight away and "No motion." after 5 s still. Also "[SYSTEM] Monitor on. Recording." when the
  monitor opens.
- **View Recording** (R / X / ▶) logs "No tape in the recorder." for now.
- `CCTVController.Log(source, message, color)` is exposed so future anomalies can write to the log.
- **Thumbnails:** each camera card reads a `Thumbnail` attribute (image id) on its marker; until one is set it
  shows NO IMAGE.
- **Compact layout:** below 0.72 scale (phones) it switches to 980×500 with the list, a big feed and an exit button
  only (no map, log or note). That's about 0.76 scale on an iPhone landscape screen.
- Tunables live in `ShopClientConfig.CCTV_*`, copy in `ShiftShared.COPY.Cctv`.

## 2026-11-19: UI pass 3, review + refine ✅ (solo Play-tested at desktop size, not published)

Full findings and changes: [UI_REVIEW_2026-11-19.md](UI_REVIEW_2026-11-19.md).
- Two breakages from the map/lighting rework fixed: `Lighting.CCTVGrade` was missing, which stopped the case file,
  clock, menu and night notice from starting; `DiagnosticUI.Scanner.Side` was missing, so the scanner showed no
  readings.
- The decision is now RELEASED / QUARANTINE rubber stamps inside the work order (`Columns.Right.Decide`), replacing
  the card panel the clipboard used to cover.
- New `HudCover`: the HUD hides under full-screen documents and devices.
- Restyled: dialogue as subtitles, crew as a paper roster, CCTV LED channel list, case file index tabs, menu dim.
  The work order and HUD text are larger.
- **Place state at this point:** the shop structure, Baseplate, terrain and night lighting are missing from the
  Workspace and Lighting (being rebuilt by the user?), so a fresh Play falls through the world. The UI tests used a
  Play-only floor.
- Also 2026-11-19: `Modal` set on one button per modal screen (LaterButton, NewShiftButton, StayButton, case file
  CloseButton, StartButton, CCTV ExitButton), so the first-person mouse is free while they're open.

## 2026-11-18: M5 playtest prep ✅ (solo Play-tested, not published)

Guide, observer sheet and questions: [PLAYTEST_M5.md](PLAYTEST_M5.md). The playtest itself is the user's (publish + friends).

- **Night notice** (`BriefingUI` + `BriefingController`): a paper memo from the owner, shown once when you join. Five
  rules: talk and take keys, find the fault first, compare car/owner with the order, "some cars that come in at night
  are not what they say they are", release vs quarantine (and that holding an honest car costs). Enter / A / Space /
  button closes it. Reread from the menu ("Night Notice", new 3rd item). Copy in `ShiftShared.COPY.Briefing`.
- **Playtest analytics** (`ShopSystem.PlaytestLog`, `ShiftConfig.PLAYTEST_*`): `AnalyticsService:LogCustomEvent`
  `Decision` (1 = right call; fields: Normal/Anomalous, choice, anomaly ids) and `ShiftEnded` (right calls; fields:
  "x/3", reputation, player count). The deciding player is `customer.Decider` (the one who called them back).
- **Fixed a truth leak:** quarantining a normal customer used to show "left angry, Reputation −1" and drop REP on the
  HUD at once, so you knew immediately you'd been wrong. Now both cases say "Car quarantined. X left without it.", the
  reputation is held (`pendingReputation`) and applied when the shift ends, and the mid-shift log has no Reputation.
- **Tested in solo Play:** a natural 3-customer shift with a random pick (customer 2 got A2; all three quarantined):
  report showed Anomaly + "odometer reads lower than the order", reputation −2, 4 analytics events fired, START NEXT
  SHIFT reset to shift 2. A 1-customer normal shift (test settings, restored): HUD stayed REP 0 with the neutral notice,
  report −1. Briefing screenshot checked. Console: only the slow-load "DialogueGui" infinite-yield warning.
- **Multiplayer review** (by reading, not tested): see "Known limits" in the guide (work order slides in for everyone,
  only the caller decides, A3/A4 depend on the nearest player, anyone can start the next shift). StreamingEnabled is on;
  the whole shop fits in the stream radius, so CCTV cameras and props load.

## 2026-11-18: M4 anomalies ✅ (solo Play-tested, not published)

One customer per shift (random, `AnomalyConfig.ANOMALOUS_PER_SHIFT` 1) is anomalous with 1 anomaly (60%) or 2 (40%,
`SECOND_CHANCE`). Weighted by GDD rarity (`RARITY` Common 60 / Uncommon 25 / Rare 10 / VeryRare 5).

**Data format** (`ServerScriptService.ShopSystem.AnomalyDefinitions`, the format the full Director can read later):
each entry has `Id`, `Code`, `Category`, `Rarity`, `Conflicts`, `Short`, `Reveal(spec)` and optional phase hooks
`Spec(spec, rng)`, `Customer(customer)`, `Seated(customer)`, `Standing(customer)`, `Removed(customer)`.
`AnomalyService`: `AnomalousIndices`, `Pick` (weighted, no repeats, honours conflicts both ways), `Run(spec, phase, ...)`
(each hook in a pcall with a warning), `Reveal(spec)` → findings {Id, Code, Short, Text}. Hooks are called from
ShiftService (Spec) and CustomerService (spawned, seated, call-back, removed).

| | Id | Category / rarity | What happens |
|---|---|---|---|
| A1 | WrongPlate | Vehicle / Common | One digit or one end letter of the plate on the car differs from the order (`spec.PlateShown`; work order and scanner keep the real one) |
| A2 | LowMileage | Vehicle / Common | Scanner odometer reads 18,000–42,000 km less than the order's mileage |
| A3 | DifferentPerson | Customer / Uncommon | 10 s after sitting, when no player is within 20 studs, the customer's look changes (skin, shirt, trousers); if never unseen, it changes when called back. Same name |
| A4 | WrongBody | Customer / Uncommon | No idle or walk animation (glides), and the head turns (up to 85°) to follow the nearest player within 45 studs. Stand-in for the mirrored walk / statue clips until the Mixamo export |
| A5 | ShopReacts | Workshop / Uncommon | While they sit: the waiting-room clock runs backwards and the radio switches to static; back to normal when they stand |

A3 and A4 conflict (never together).

**New for this:**
- `CustomerLooks` + `CustomerConfig.LOOKS`: every customer now gets a seeded look (4 skins, 6 shirts, 4 trousers), so a
  face can be remembered (needed for A3).
- `Office.WaitingProps`: a wall clock above the chairs (SurfaceGui hands, client `ClockController`) and a radio on the
  table (Music = "The Saxophone Stayed Late" 109558786368038, Static = 8028069841, both load; EQ'd thin).
- `WaitingRoomService`: shared clock (State `ClockAnchorTime/Seconds/Rate`, server time, so every client agrees), a true
  forward clock for log times (`Minutes()`), radio music/static.
- The shift log sent to clients has no Truth/Anomalies/Findings until the shift ends (they were readable before).
  Log entries carry `Anomalies` and `Findings`. `Closed` is now the real shift clock (was the arrival time).
- Ledger notes list each anomalous order ("Order 0001, Wenny Gunawan: a different person came back."); case file
  Evidence shows "Irregularities", Notes lists the full reveal text.
- Fixed: the ledger/case file showed "Green Green Sedan" (the log's Car already has the colour).
- Test switches: `AnomalyConfig.TEST_ANOMALIES` / `TEST_INDEX` (both nil now).

**Tested in solo Play:**
- A1+A2+A4+A5 on customer 1: plate on car PT 2601 EN vs order PT 2691 EN; odometer 202,854 vs 228,978; no animation
  tracks; seated → radio static, clock rate −1, second hand 24 → 12 over 2 s; head within 0.2–0.7° of the player
  from two positions; call back → music and forward clock back, walked at 7 with no tracks.
- Mid-shift client log had no Truth/Findings.
- A3 in a 1-customer shift (CUSTOMERS was set to 1 for the test, back to 3): look 1-3-4 → 4-2-2 after 10 s out of
  sight; quarantine → ledger "Anomaly" + finding note, case file CONTAINED + irregularity.
- 10,000 picks: 60/40 one/two, Common ≈ 2.3× Uncommon, A3+A4 never together, anomalous customer evenly 1/2/3.
- Console clean.

**Not tested:** a full natural 3-customer shift with a random pick, the release path for an anomalous car
(UNRESOLVED), A1/A2 seen in the 3D view (checked through data), how loud the radio is, 2+ players (stare picks
the nearest), phone.

## 2026-11-18: UI design system + pass 2 ✅ (solo Play-tested, not published)

From the user's second reference sheet ("UI DESIGN SHEETS") and a phased brief. Analysis, tokens, type scale,
audit and plan: [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md). Still no "ANOMALY DETECTED" alert (sheet 9 ignored).

**New shared pieces**
- `ShopClient.UIFit`: one fit-to-screen rule for every modal (design size, floor 0.72, ceiling 1.15, margins incl.
  separate top/bottom). Replaces the per-controller `fitScale` code in the report, work order and case file.
- `ShiftShared.Money` is now "$152.00" everywhere (was "$152" in the report, "$0.00" in the HUD).
- No GUI text below 13 design px left (checked by a sweep). At the 0.72 phone floor that is ≥ 9.4 pt; labels on the
  ledger, work order and case file were raised to 14 (≥ 10 pt).

**End of Shift** (`ShiftReportUI.Dim.Sheet`, rebuilt): printed ledger with letterhead (ring logo, JOTHEM AUTO REPAIR,
SHIFT REPORT No. / closed time), END OF SHIFT, four summary boxes (completed jobs, total earned, reputation, unresolved
cases; red when bad), a ruled service log (#, customer, vehicle colour + model, plate, condition, disposition,
payment), shift notes written from the log, total payment, a rotated SHIFT CLOSED stamp, and under the paper OPEN CASE
FILES + START NEXT SHIFT. Height follows the rows (no empty block). Server: `ShiftService` log entries gained Colour,
ColourHex, Fault, Mileage, Arrived, Closed. "Unresolved" = anomalous car released.

**Work Order** (`WorkOrderUI.Clipboard`, rebuilt): landscape 720×480 form on a dark clipboard with a brass clip.
Letterhead + SERVICE ORDER No. 0001; left column facts (customer, vehicle, plate, mileage, arrived), complaint,
requested service, findings; right column status stamp, boxed inspection checklist, repair tasks, disposition. Fits
between the top-right HUD and the tool row (`ORDER_MARGIN_TOP/BOTTOM`); WorkOrderUI DisplayOrder 6 → 26 so it draws
over the HUD. The decision panel was not changed.

**HUD:** clock 30 bold, objective 16/17, cash in a framed box, tool slots 82×58 with 14/16 text,
`HUD_REFERENCE_HEIGHT` 640 and floor 0.75. Top-right now has MENU beside PLAYERS (`TopRight.Buttons`).

**Scanner:** device 660 wide with a side panel (4 hardware keys, PWR and DATA lamps; DATA is amber while scanning and
green when done), larger readings (20) and labels.

**Repair panel:** bigger labels, square info badge. **Players list:** hint 11 → 14, title 20.

**CCTV (new):** `CCTVUI` + `CCTVController`. Monitor on the office counter (`Office.CctvMonitor`, prompt F / D-pad up,
"Watch cameras"). Four fixed cameras in `ShopSetup.Markers.CCTV` (Cam01 Parking, Cam02 Service Bay, Cam03 Waiting
Room, Cam04 Rear Entrance; attributes Label, Area, Order, FieldOfView). Grey grade `Lighting.CCTVGrade` (local),
bezel, vignette, slow scan bar, burnt-in camera name, blinking REC, a running timestamp from the shift clock, camera
list with keys. 1–4 / Q E / LB RB switch with a short black cut, Backspace / B / EXIT leave. Player controls are
disabled while watching and restored after; the camera is held by a render step only while open.

**Case File (new):** `CaseFileUI` + `CaseFileController`. Manila folder: index of case slips, paper sheet with
CASE FILE #, status stamp, tabs Evidence (painted car photo in a ViewportFrame from `Shop.UIAssets.SedanPhoto`, a
stripped copy of the Sedan; facts and observation), Records (ten fields) and Notes. A case = a quarantined car, plus
any released anomaly once the shift ends. Status: UNDER REVIEW during the shift; after it CONTAINED, CLOSED (no anomaly)
or UNRESOLVED. Opened from the ledger and the menu. Q/E tabs, Up/Down cases, Backspace closes.

**Menu (new):** `PauseMenu` + `PauseController`. P / Select / MENU button. Resume, Controls (key list), Case Files,
Leave Shift (confirm, then the player leaves the server). It says "THE SHIFT KEEPS RUNNING": nothing is paused.

**Tested in solo Play (1222×591):** ledger with three entries (stats, red values, notes, totals), case file empty
state and with two cases (evidence photo, records, notes, tab and case keys), live work order from a real customer and
an injected verified order, HUD, scanner layout, all four CCTV cameras (Cam03 moved after it rendered inside a wall),
leaving CCTV restores camera/HUD/grade, menu open/Controls/Case Files/Resume restores the HUD. Console clean.
**Phone:** checked by calculation from each modal's real design size for 750×381: ledger, work order, case file and
menu fit at ≥ 0.72 after trimming the ledger and folder. Not seen on a real phone. **Not tested:** gamepad, touch,
2+ players, the Leave button (it kicks the player), the scanner reading layout during a real scan.

## 2026-11-18: UI PRD pass 1 ✅ (solo Play-tested, not published)

Built to the user's Workshop Industrial UI PRD ([UI_PRD.md](UI_PRD.md)). The user chose:
- all 7 modules, in two passes (CCTV and Case File come in pass 2, after review)
- no "ANOMALY DETECTED" banner
- real tool selection
- built UI rather than texture images

Colours and fonts live in `ReplicatedStorage.Shop.UITheme`: PRD tokens; Oswald for display text, RobotoMono for
technical data, Source Sans for body text, Special Elite for stamps.

**Screens** (each one is a real instance tree in StarterGui; the old WorkOrderGui, GaugeGui, DecisionGui, ShiftHudGui,
NoticeGui and ShiftReportGui are gone):
- **MainHUD**:
  - Top left: NIGHT SHIFT 01, the clock, and the OBJECTIVE with 2 lines. The first line follows the job ("Find the
    fault…", "Replace the front right tire", "Call X back…"); the second always reads "Keep an eye on the workshop".
  - Top right: cash ($0.00), JOB n/3 · REP, and a PLAYERS button on touch only.
  - Bottom left: notices and a **custom interaction prompt** (all shop prompts are now Style Custom): a key box
    (E / X / TAP), the action, the object, and a hold bar. Tap or click it to use it on mobile.
  - Bottom right: the equipped tool and **tool row** 1 GAUGE · 2 SCAN · 3 JACK · 4 WRENCH (number keys, D-pad left/right,
    or tap; picking the same tool again goes back to HANDS).
  - Corners scale with screen height. The top corners and the prompt hide while the repair panel is open.
- **WorkOrderUI**: a **service order** on a clipboard (J opens and closes it):
  - Header: J mark, SERVICE ORDER, JOTHEM AUTO REPAIR.
  - Order No., Arrived, Vehicle, Plate, Mileage, Customer.
  - Complaint (in quotes) and requested service.
  - **Inspection checklist:** each tire's pressure as it's measured, plus "Diagnostic scan DONE".
  - Findings / diagnosis (keeps the original flat reading).
  - Repair tasks (Replace X tire, Verify tire pressure), ticked as they're done.
  - Disposition, and a rotated stamp (IN PROGRESS / DIAGNOSED / REPAIRED / CHECKED / RELEASED / QUARANTINE).
  - The body scrolls, and the clipboard shrinks on short screens. It opens by itself only when a new order arrives or
    the status changes, not on every pressure reading.
  - The release decision moved in here as **FINAL DISPOSITION** (ORDER 0001, RELEASE / QUARANTINE / NOT YET, with
    coloured top bars). RELEASE is faded out until the job is CHECKED.
- **DiagnosticUI**:
  - **JAS DIAGNOSTIC SCANNER**: dark device body, battery icon, green CRT screen.
    - **VEHICLE STATUS** page: battery V, engine temp °C, oil pressure, electrical, fault codes.
    - **VEHICLE DETAILS** page: vehicle, plate, VIN, odometer, modules.
    - SCANNING… % progress, then SCAN COMPLETE. Buttons: F1 RESCAN, F2 DETAILS/SUMMARY, Backspace BACK (gamepad X/Y/B,
      tap on touch).
    - It closes when you walk 14 studs away. Rescans ask the server again, so M4 can change readings between scans.
  - **DIGITAL TIRE GAUGE**: a handheld with a grey-green LCD, a big PSI number, a bar with the good band, a verdict,
    and a status LED (red / green / amber).
- **RepairUI** (was RepairWheelGui; the same game, restyled): a side panel with TIRE REPLACEMENT / STEP n/4, the 4
  steps (OK / > / pending), a **TOOL** line ("JACK READY", or "USE THE WRENCH [4]" in amber, flashing red when you try
  without it), progress, and the hint split into lines.
- **ShiftReportUI**: the END OF SHIFT paper report (rows 01–03, totals, START NEXT SHIFT).
- **CooperativeUI**: **PLAYERS (n/4)** with signal bars. Each row: headshot, name ("You"), Mechanic, a status dot
  (green idle / amber busy / red down) and the activity ("Changing a tire", "Scanning vehicle"…) or the area ("In
  Service Bay" / "In Office" / "In Waiting Room" / "In Parking"). Opened with Tab (the Roblox player list is turned off)
  or the touch button.
- DialogueGui was restyled to match (dark strip, amber speaker name).

**Tools (PRD 7.5):**
- **Server:** `ToolService` validates the `SelectTool` remote and sets the player attribute `Tool`.
- **What needs which tool:**
  - Check pressure: the gauge.
  - Diagnostic scan: the scanner.
  - Starting a new tire job: the jack.
  - Pumping and lowering: the jack.
  - Nuts: the wrench.
  - Lining up the spare: no tool.
- **Wrong tool:** the notice "Use the right tool: JACK [3]." The repair controller also checks on the client, so it
  doesn't count a pump it would then have to take back.
- **Activity:** `ToolService.SetActivity` sets the player attribute `Activity` for the players list.

**Scanner on the server:**
- New car attributes come from the spec: `Vin`, `Odometer` (the scanner's reading, normally the same as Mileage, so
  M4's mileage anomaly can make them differ), `Battery`, `EngineTemp`, `OilPressure`, `Electrical`, `Modules`,
  `FaultCodes` (JSON).
- The port is `Sedan.Root.Scan.ScanPrompt` ("Plug in scanner / Diagnostic port"), at the **front of the car** with a
  4.5-stud reach. At the door it lost to the wheel prompts, which use the same E key.
- The `ScanRequest` remote handles rescans (it checks the car, the reach, the scanner tool and that the order is open).
- The order records `Checked[wheel]`, `Scanned`, `FindingPsi`, `Repaired` and `Verified`.

**Other:**
- New remotes: `SelectTool`, `ScanRequest`, `ScanResult`.
- The State attribute `CustomerWaiting` drives the "Talk to the customer" objective.
- New: `Markers.Areas` (WaitingRoom / Office / ServiceBay / Forecourt boxes, non-colliding and non-queryable).
- **Gotcha:** while they were queryable, they blocked prompts' line-of-sight. Keep marker boxes `CanQuery = false`.

**Tested in solo Play** (Studio didn't draw the 3D world this session, so only the GUI was seen):
- HUD, prompt and objective at every stage.
- Wrong-tool notices for the gauge, jack and wrench.
- Real number keys switch tools.
- The gauge reading fills the checklist.
- The scanner: progress, both pages, F1, F2, Backspace.
- The repair driven with real Space presses for pumping and tool switches. Resuming after Backspace continues at
  Align.
- Task ticks and the CHECKED stamp, then call-back, disposition, release (with pay notice and cash), quarantine,
  and the report.
- Tab player list.
- No errors.

**Not tested:**
- A real phone or tablet; the scaling is maths only so far.
- Gamepad.
- 2+ players in the list.
- How it all looks over the actual lit 3D shop.

## 2026-11-18: M3, a full shift + inspect and verify steps ✅ (solo Play-tested, not published)

Added the GDD's **diagnosis** and **verification** steps, which the slice plan had skipped, as well as the M3 shift.

**Flow per customer** (3 per shift):
1. **Arrival:** a car drives in through the bay 1 door, then the customer gets out at the driver door (`Markers.DriverExit`)
   and walks to the counter (route `FromCar`). The engine idle plays while the car moves.
2. **Talk:** the same 4 lines as before. The complaint is now vague (pulling to one side, a thumping noise) and doesn't
   say which tire. The work order has a new **FINDING** row, which shows "-" at this point. The customer sits down, and
   their prompt becomes **"Call back"**.
3. **Inspect:** every wheel's prompt reads **"Check pressure"** (hold 0.6 s).
   - A gauge panel counts up to the reading over 1.4 s.
   - Normal tires read 31–34.5 PSI, and the flat reads 3–9.
   - Checking the flat sets FINDING to "Flat tire, rear left", changes the stamp to **DIAGNOSED** and shows the notice
     "Found it…".
   - The flat wheel is **random per car** (FL/FR/RL/RR).
4. **Repair:** only after diagnosis does that wheel's prompt become **"Change tire"** (the M2 game). The stamp then
   reads REPAIRED, with the notice "Tire changed. Check its pressure…".
5. **Verify:** checking the new wheel shows 33 PSI. The stamp changes to **CHECKED**, with the notice "Repair checked. Call the
   customer back…".
6. **Call back:** the customer stands up, walks to the counter (route `ToCounter`) and asks "Is it done?". The
   **decision panel** opens for the player who called them, and the work order card opens beside it.
   - **RELEASE** works only once the job is CHECKED; before that it is greyed out ("Repair not checked yet"). The
     customer pays $120 plus a $10–40 tip and walks back to the car. The car then reverses out and is removed.
   - **QUARANTINE** is always available. The customer gets angry and walks out the front. The car fades out ("kept"). Pay
     is $0, and reputation drops by 1 for a normal customer. M4 adds a bonus for anomalous ones.
   - **NOT YET:** they go back to their chair, and "Call back" is offered again.
7. After 3 customers the **END OF SHIFT** report shows every customer, plate, decision, WHAT IT WAS (always "Normal" until
   M4), pay, total earned and reputation. **START NEXT SHIFT** runs a new one.
- **HUD** (top left): clock · CUSTOMER n/3 · cash · REP, with a till sound when money comes in.
- **Cars:** each one has a random plate (`AB 1234 CD`), colour (5 options), mileage (42k–236k), flat wheel and per-wheel
  pressures. The hand-placed `Bay1Car` is gone; cars spawn from `ServerStorage.VehicleTemplates.Sedan`.

**New / changed (all instances made in Studio):**
- **Server** (`ServerScriptService.ShopSystem`):
  - `ShiftConfig`: counts, timings, pay, colours, pressure ranges, decision reach and timeout.
  - `ShiftService`: runs the night, writes State attributes `Shift` and `ShiftLog`, and listens for the `NewShift` remote.
  - `OrderService`: reads and writes State `WorkOrder`.
  - `DecisionService`: `Ask`/`Cancel`. The server checks the choice: RELEASE needs status Verified, and the player must be
    alive and within 45 studs of the customer. Death, leaving or 90 s without an answer counts as NOT YET.
  - `WorkshopService` was rewritten: prompt modes, the pressure check, diagnosis, verification.
  - `VehicleService` gained `Spawn`, `Drive` (Heartbeat lerp; runs only while a car moves), `FadeOut`, `Pressure` and
    `ClearRemoved`.
  - `RepairService.StopCar`.
  - `CustomerService` gained the call-back, decision and leave flow, and a stand-up fix (it destroys the `SeatWeld`;
    `Humanoid.Sit = false` alone sometimes left them seated).
  - `ShopServer` now just starts the services and the shift.
- **Shared:** new `ReplicatedStorage.Shop.ShiftShared` (remote names, statuses, choices, pressure rules, all the new
  text). In `WorkOrderConfig`, the complaints are vaguer. `RepairShared.TireChanged` was reworded.
- **Remotes:** `TireReading`, `DecisionOpen`, `DecisionChoice`, `DecisionClose`, `NewShift`.
- **Client:** new `GaugeController`, `DecisionController` and `ShiftController`. `WorkOrderController` gained the FINDING
  row, new stamps and `Show()`. `RepairController` notices also look in `ShiftShared`.
- **GUIs:** `GaugeGui`, `DecisionGui`, `ShiftHudGui` and `ShiftReportGui` (with a `RowTemplate`). `WorkOrderGui.Card` is
  394 tall with the new `Finding` row.
- **Markers:** `DriverExit`, plus the routes `FromCar`, `ToCounter` and `ToCar`. `Bay1CarSpot` is now exactly the
  parked car's pivot.
- **Sounds:**
  - `Sedan.Root.EngineSound`: PSE 9113001368, "1991 Range Rover" idle, region 1–14 s.
  - `GaugeGui.HissSound`: PSE 9113046623, an aerosol hiss.
  - `ShiftHudGui.CashSound`: 134810204798705, a "Cash Register" sound by a non-PSE creator. Swap it if you'd rather not
    use it.
  - Wheel templates and `SpareWheel` have a `Pressure` attribute.

**Tested in solo Play:**
- One full shift of 3 customers:
  - Customer 1: diagnosed the front left, repaired it, checked it, and released (real mouse click). $145.
  - Customer 2: diagnosed only. RELEASE was locked, and clicking it did nothing. NOT YET sent them to their chair. A
    second call-back worked, then QUARANTINE (real click). REP −1, they walked out, and the car faded.
  - Customer 3: released. The report showed the right rows and totals, and START NEXT SHIFT (real click) began shift 2
    with a new car.
- The repairs were driven by firing the real `RepairAction` reports, not by mouse. The minigame was already tested by
  hand in M2.
- No errors in the output.

**Not tested / known:**
- Co-op (two players at once), phone and gamepad.
- The car moves by CFrame and doesn't push players: someone standing in the bay doorway as it drives in would be
  clipped.
- Cars arrive with their headlights off, so they're a dark shape.
- A quarantined car just fades away.

## 2026-11-18: M2, tire repair ✅ (solo Play-tested, not published)

Ported from ANMU Chapter 2's FIT THE WHEEL (read from the open PUBLIC Chapter 2 Studio; nothing there was changed).
The ANMU story, inventory and monster-noise hooks were dropped.

**Flow:**
1. Once the customer has handed over the keys, the flat wheel's **"Change tire"** prompt switches on (hold E 0.4 s).
2. **Jack:** pump with Space, click, tap or A in rhythm, 6 pumps. The car really tilts up on a scissor jack for
   everyone. At the top the flat comes off and lies on the floor beside the car.
3. **Line up the spare:**
   - The spare hangs in front of the hub and sways.
   - Move it with the mouse, finger, WASD or the left stick. Turn it with scroll, Q/R, LB/RB or the on-screen
     < > buttons.
   - Hold the orange hole marks on the white stud marks for 0.8 s.
4. **Nuts**, in star order 1-3-5-2-4:
   - Move onto the glowing nut, then circle it clockwise for 2 turns.
   - Too fast and the wrench slips with a clang. The nut keeps its progress.
   - When the last nut is tight, the real new wheel appears on the car.
5. **Lower:** press Space, A or the FINISH button. The car comes down level, the jack clears 2.5 s later, and the work
   order stamp changes **OPEN → REPAIRED**.
- **Co-op:** a second player using the prompt during a job holds the tire. While they hold, the sway is 30% and
  each nut needs 60% of the turns. Ported but **not tested** (needs 2 players).
- **Giving up** (Backspace, B, the X button, or walking 14+ studs away):
  - Before the flat is off, the car drops back onto the flat.
  - After it's off, the car stays on the jack, and the next attempt resumes at the stage it reached.

**Car changes:**
- **Template `Sedan`:**
  - The body and plates are now welded to the anchored `Root`, so tilting `Root` tilts the whole body. Wheels stay
    separate and anchored.
  - Per wheel (FL/FR/RL/RR) there are attachments on `Root`: `Hub_XX` (the wheel centre, LookVector outward, with an
    ObjectValue `Wheel`), `Jack_XX`, `Contact_XX` (where the tire touches the ground) and `Prompt_XX` with a
    disabled `WheelPrompt`.
  - New `Hubs` folder: a brake rotor, flange, 5 studs and a cap behind each wheel, seen when a wheel is off.
  - **Wheel models' pivot = their hub frame.** A leftover PrimaryPart offset had them turned 90°; that is fixed.
- `Workspace.Vehicles.Bay1Car` is a fresh copy of the template. **The flat is no longer posed by hand:**
  `ShopServer` calls `VehicleService.SetFlat(car, "FL")` at start (`CustomerConfig.FAULT_WHEEL`). In Edit the car
  looks healthy; the flat appears in Play.

**New instances:**
- `ServerStorage.RepairTemplates.CarJack`: a scissor jack built from parts. Its `Saddle` holds the PSE sounds
  Pump, Clunk, Clang and Lower.
- `ReplicatedStorage.Shop.RepairAssets`: `Nut`, `Wrench`, `HoleMark`, `StudMark`, `NutGlow` (Highlight), `Lamp`, and
  `SpareWheel` (a healthy wheel whose pivot is its hub frame).
- `ReplicatedStorage.Shop.Remotes`: `RepairStart`, `RepairAction`, `RepairUpdate`, `RepairStop`, `RepairNotice`.
- `StarterGui.RepairWheelGui` (AimArea, Marker ring, Panel with Title/Bar/Percent/Hint, CloseButton,
  TurnLeft/Right, Helper, FinishButton with a keycap, Wrench/Tight/Slip sounds) and `StarterGui.NoticeGui`.

**Scripts:**

| Script | Job |
|---|---|
| `ReplicatedStorage.Shop.RepairShared` | All game rules and numbers (pumps, align tolerances, nut order/turns, slip speed), sway formula, all wording |
| `ServerScriptService.ShopSystem.VehicleConfig` | Lift height (0.45 studs), flat drop (0.27), flat tire / bulge sizes, attachment names |
| `ServerScriptService.ShopSystem.VehicleService` | Car state: `Prepare`, `SetLevel` (tilt about the opposite wheel's contact), `SetFlat`, `RemoveWheel` (lays it on the floor), `FitWheel` |
| `ServerScriptService.ShopSystem.RepairConfig` | Jack timing, sync intervals, reach / stop distance |
| `ServerScriptService.ShopSystem.RepairService` | Sessions, jack posing and lifting, judging every report (the client never decides a result), helper, resume after giving up |
| `ServerScriptService.ShopSystem.WorkshopService` | Hooks each car's wheel prompts. A prompt is on only with an order and a wheel that needs work. On a win it marks the order Repaired |
| `StarterPlayerScripts.ShopClient.RepairController` | Routes start/update/stop to the game's controller; shows notices |
| `StarterPlayerScripts.ShopClient.RepairWheelController` | Camera, spare/nuts/wrench drawing, input, prediction. Hides your body, the work order card and dialogue while open |

**Improvement over the ANMU version:** seating the wrench and every turn report carry the nut number. The server
acknowledges seating, ignores reports for an old nut, and the client asks to resync if no answer comes within 1 s.
This is the "stuck between bolts" problem from ANMU §5bb.

**Tested in solo Play:**
- Whole job by real keyboard and mouse input: 6 pumps → wheel off and on the floor; mouse onto the hub + scroll →
  lined up; mouse circles → all 5 nuts; Space → lowered.
- After the job: all 4 tires on the floor (y 0.20), car level, order Repaired, prompt off, jack gone, camera / FOV /
  HUD / mouse / body restored, card shows REPAIRED.
- Slip: two fast turn reports → slipped, notice shown, progress kept.
- A stale report for an already-finished nut was ignored.
- Giving up at the Jack stage → back on the flat. Giving up at Align → stays jacked, and restarting resumes at Align.
- No errors.

**Not tested:**
- Two players (helper, watching the jack lift).
- Phone (drag, < > buttons, finger circles) and gamepad (stick circles).
- Whether a real mouse's circling speed feels right against the slip limit.
- The walk-away cancel.

**Known looks to tune:** the jack is small next to this car (ANMU scale); the removed flat lies close to the
camera in the Lower view.

## 2026-11-18: M1, customer + work order ✅ (solo Play-tested, not published)

**Flow:**
1. About 4 s after the first player spawns, a customer appears on the forecourt.
2. They walk in through bay 1 to the front counter and wait. Their Talk prompt (E) switches on.
3. Talking plays 4 lines. The speaker shows as "CUSTOMER" until they say their name.
4. With "Here are the keys", the **work order card** slides in on the right with name, plate, vehicle, mileage and
   complaint.
5. They walk to the waiting corner and sit in the first free chair.

**Instances:**
- `Workspace.ShopSetup.Office`:
  - `Counter`, the front counter at z ≈ 45.5, next to bay 1 (customer side z > 46).
  - `Waiting`: chairs `Chair1–3` are real Seats with the attribute `CustomerSeat`, plus a table.
- `Lights.OfficeTube` and `Lights.WaitingTube`, two new tubes over the counter and the chairs.
- `Markers.CustomerRoutes`: folders `Arrive`, `ToWaiting` and `Leave`, each holding numbered invisible points. The
  customer walks them in order. The last `Arrive` point's facing is where they look while at the counter. **Move
  these points if the building changes.**
- `Markers.Bay1CarSpot.Vehicle`, an ObjectValue pointing at the car this customer owns.
- `Workspace.Customers`, the folder customers spawn into.
- `ServerStorage.CustomerTemplates.StandIn`:
  - A plain R15 stand-in with an `Animations` folder (Walk, Idle, Sit, all Roblox defaults) and a
    `HumanoidRootPart.TalkPrompt`.
  - **Placeholder until the Mixamo customers are imported.** The code only needs a Humanoid, a HumanoidRootPart
    with a `TalkPrompt`, and an `Animations` folder with Walk, Idle and Sit.
- `StarterGui.DialogueGui` (`Box` with `Speaker` and `Line`) and `StarterGui.WorkOrderGui` (`Card` with `Fields`
  rows Customer/Plate/Car/Mileage/Complaint, `Tab`, `CloseButton` and `PaperSound`).
- `ReplicatedStorage.Shop`:
  - `Remotes.Dialogue`, a RemoteEvent, server → all clients: (speaker, text, seconds).
  - `State`, whose `WorkOrder` attribute holds the current order as JSON. Clients read it, so late joiners see it too.
- Car attribute `ModelName` = "Sedan"; the car gets `OrderId` when the keys are handed over.

**Scripts** (no comments, per your Roblox rule):

| Script | Job |
|---|---|
| `ReplicatedStorage.Shop.WorkOrderConfig` | Name lists, complaint lines per fault, shift start time 23:40, minutes per order |
| `ReplicatedStorage.Shop.WorkOrderShared` | Builds a work order from a seed + the car's attributes; JSON encode/decode; formatting |
| `ServerScriptService.ShopSystem.CustomerConfig` | Walk speed, line timing, the conversation lines (`{Customer}`, `{Complaint}` are filled in) |
| `ServerScriptService.ShopSystem.CustomerService` | `Arrive()`: spawns, walks routes, talk prompt, conversation, issues the order, sits. Animations follow `Humanoid.Running` / `Seated` events (no polling). `Remove(customer)` cleans up connections |
| `ServerScriptService.ShopSystem.ShopServer` | Starts the first customer once a player has spawned |
| `StarterPlayerScripts.ShopClient.DialogueController` | Typewriter dialogue box |
| `StarterPlayerScripts.ShopClient.WorkOrderController` | Card slide in/out, J or gamepad Y to toggle (bound only while there is an order), tab and × buttons for touch, scales down on small screens |
| `StarterPlayerScripts.ShopClient.ShopClientConfig` | Typing speed, toggle keys, card animation and scale numbers |

**Tested in solo Play:**
- The customer walked the whole route, with walk/idle switching as they moved and stopped.
- The prompt switched on at the counter, and pressing it played all 4 lines.
- The card appeared together with the keys line and filled in correctly: random name, plate `KR 4471 ZN`, Maroon
  Sedan, 148,230 km, complaint.
- The car got its `OrderId`.
- The customer sat in Chair1 with the sit animation.
- J put the card away (tab shown) and brought it back.
- No errors.

**Not tested:** phone (the × button, the tab, card scale), gamepad Y, two players.

## 2026-11-18: M0, night shop with one car ✅ (solo Play-tested, not published)

**Fixed in your building:** 166 of its parts were unanchored with no welds, so the whole building would have fallen
apart in Play. All anchored now. Nothing else of yours was renamed, moved or deleted, except the spawn (below).

**Added (everything is in `Workspace.ShopSetup`, so it is easy to find or remove):**
- `Structure`:
  - `ShopFloor`: concrete floor inside.
  - `Forecourt`: an asphalt apron in front of the bays.
  - `Roof`: a corrugated metal sheet over the trusses at y 33.5. Without it the inside was open to the sky.
  - `BayLines`: yellow lines between the bays, with painted numbers 1–3.
- `Lights`:
  - Fluorescent tube fixtures hanging from the roof: two bright ones over bay 1, one dimmer one over each of
    bays 2 and 3, one over the rear.
  - An orange sodium lamp over each bay door.
  - `YardPole`, a sodium pole light on the forecourt.
  - Only `Bay1TubeFront` and `YardPole` cast shadows, to keep phones fast. Each tube model has a
    `BaseBrightness` attribute, so a later flicker anomaly has a value to return to.
- `Markers.Bay1CarSpot`: an invisible marker where the customer car parks in bay 1, facing in.

**Lighting:**
- ClockTime 23.5, dark blue ambient.
- Atmosphere fog (density 0.4, haze 2.2), SunRays off, Bloom toned down.
- New `NightGrade` ColorCorrection: saturation −0.3, contrast +0.12, slightly green tint.
- The PS1 look still needs low-res textures; Roblox has no vertex-jitter shader.

**Car:**
- `ServerStorage.VehicleTemplates.Sedan`, built from the free Creator Store model 108398927073330 (a boxy 80s sedan
  with separate wheels).
  - **That model hid scripts** (`BloomDefect`, `Shifter.PoseLink`, a typical backdoor), and so did the other
    candidate (71641105057134). All scripts were deleted; only meshes and unions are kept.
- Layout:
  - `Root` is the invisible PrimaryPart; the pivot is at ground level under the car's centre.
  - `Body` contains `Paint`, `Trim`, `Glass`, `Underbody`, `Headlights`, `Taillights` and `Grille`.
  - `Wheels` contains `WheelFL`, `WheelFR`, `WheelRL` and `WheelRR`. Each has a `Tire`, a `Rim`, a `Hub` attachment
    on the tire pointing outward, and a `Flat` attribute.
  - `PlateFront` and `PlateRear` each have a SurfaceGui with an `Arcade`-font number.
  - Attributes on the model: `Plate`, `Mileage`, `ColorName`. The work order will read these.
- `Workspace.Vehicles.Bay1Car` is the placed copy, plate `KR 4471 ZN`.
  - Its **front-left tire is flat**: the tire is squashed, there is a `Sag` bulge at the bottom (a squashed tire
    mesh copy), the rim sits low, and the body leans about 0.3 studs toward that corner.
  - This pose was set by hand for M0. M3's VehicleService should apply the flat from config instead, and the
    placed copy can then go.

**Spawn:** `Workspace.SpawnLocation` moved from the world origin to the forecourt (-58, 0.3, 74), facing the
shop, and made invisible and non-colliding.

**Tested in solo Play:**
- The building stands.
- The car is in bay 1 with all four tires on the floor (y 0.2).
- The plate is readable from the door.
- No console errors.

**Not tested:** phone brightness and performance, and how dark it reads on low graphics settings.
