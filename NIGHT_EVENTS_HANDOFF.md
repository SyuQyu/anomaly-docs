# Night events handoff

Written 2026-12-24, four events added 2026-12-25 (Pandu + Claude). Ten short situations, one per night from night 2, each with a warning, one rule and a clear end. The idea and
the research are in [NIGHT_EVENTS_PLAN.md](NIGHT_EVENTS_PLAN.md). Pandu and Aizu both said yes on 2026-12-24 and asked for more variety, so the plan's four
events became six. On 2026-12-25 Aizu asked for even more, so now there are ten.

**Gameplay place only.** The lobby has none of this. Saved v997, not published.

## The ten events

| Id | What happens | What the crew does | How it is lost |
| --- | --- | --- | --- |
| `Fog` | Thick fog rolls in, something knocks and whispers outside | Everybody inside, bay shutters down, wait about 45 s | Outside for more than 7 s: that player gets the scare. Bays open for more than 5 s: the event is lost |
| `StrangerCar` | An empty car stands on the lot | Keep looking at it for 35 s in total, by eye or on CAM 03 (front lot). Don't touch it | Unwatched for 4 s it moves one step closer. At the bay door, when touched, or after 110 s: scare |
| `LightsOut` | The lamps die, the generator keeps running. Steps circle the crew | Stand still for 28 s | First move: a warning. Second move: scare |
| `Inspection` | An inspector is on his way | Clear every mess in 100 s. Then only footsteps walk through | Still dirty: the footsteps stop behind the nearest player, then a scare |
| `Knock` | Somebody knocks at the back door with the voice of a crew member | Leave the door shut | Whoever opens it gets the scare |
| `FalseCall` | "Dispatch" asks for the back door to be opened. **No objective on the HUD** | Remember the rule on the sheet | Whoever opens it gets the scare |
| `Box` | A knocking box stands in the shop, far from everybody | Pick it up and throw it in the trash bins within 80 s. Keep walking while you hold it | Standing still with it: a warning after 1.6 s, lost after 4.5 s. Or time up |
| `Radio` | A second radio plays somewhere, lower and slower each time | Find it by ear and switch it off, three times (45, 36 and 28 s). It gets louder, and for the last 12 s it is marked | One song that plays to its end |
| `Light` | A pale light without a lamp shows up where somebody looks | Turn your back until it goes out (1.2 s), seven times | Looking for 2.2 s: first time a warning and the light comes closer, second time lost. People on the cameras don't count |
| `Handles` | All shutters go down. Something tries the doors and shutters one by one | Stand within 9 studs of the banging one for 4 s, five times, 16 s each. With two or more players two at once from round 3 | The second one you miss. Opening the one it is on is lost at once |

## Rules that hold for all of them

- **Story nights only**, from night 2 (`FROM_NIGHT`). One per night, no repeats in a run. Not in the tutorial, not in Endless.
- **It starts between two customers**, before a random customer from the second one on. Shoppers finish and leave first.
- **It is never too late (since v1098):** if the shop time left may not be enough for one more customer, it starts before the next one (`NightEventService.Late`, `NightEventConfig.LATE_MARGIN`).
- **The closing time waits** while an event runs (`shift.HeldAt`), so nobody misses the quota because of it. Exception: `FalseCall`. A stopped clock
  would give the lie away.
- **The rule stands on the EMPLOYEE RULES sheet that night** (last line, written by hand). About 14 s after the night starts a notice says somebody added a line.
- **Losing never gives a strike.** Keeping to the rule pays 25 coins each.
- **The scare asks `ScareDirector` first.** If tonight's loud one is used, the player gets a quiet one (the sound drops, a growl, a notice).
- **The warning always comes**: Dispatch on the radio, or a notice when the radio is off.
- **No figure is shown**, only sounds, fog, a car and the dark. A lost event can end in the face jumpscare without an anomaly customer on the lot.
- **The stranger car always gets in:** it waits until nobody looks at its spot. If somebody keeps looking there for 12 s, the lamps blink once and it stands there.
- **Quiet while an event runs:** Dispatch lines, new messes, `AnomalyDirector` events, the door ram and the supplier truck wait.

## Where everything lives

| What | Where |
| --- | --- |
| Words, order, objective keys, fog look | `ReplicatedStorage.Shop.NightEventShared` |
| All other numbers | `ServerScriptService.ShopSystem.NightEventConfig` |
| Which event, when, start and end | `ShopSystem.NightEventService` |
| Shared tools for an event (phases, sounds, players, scare, pay, clean-up) | `ShopSystem.NightEventKit` |
| The events, one module each | `ShopSystem.NightEvents.<Id>` |
| Fog on the client | `ShopClient.FogController` |
| Positions | `Workspace.ShopSetup.Markers.NightEvents`: `Car1` to `Car6`, `Bay1` to `Bay3`, `BackDoor1`, `Lure1` to `Lure3`, `Walk1` to `Walk9`, `Box1` to `Box8`, `Radio1` to `Radio10`, `Light1` to `Light24`, `Handle1` to `Handle5`. **No gaps in the numbers:** the kit stops at the first missing one |
| The empty car, the invisible walker, the box, the radio, the pale light | `ServerStorage.NightEventAssets` |
| Fog dome and drifting smoke | `ReplicatedStorage.Shop.WeatherAssets.FogDome`, `FogDrift` |
| HUD objectives, hints and notices | `Shop.ShiftShared.COPY` (`ObjectiveWords`, `ObjectiveHints`, `Notices`, keys `Fog*`, `CarWatch`, `Dark*`, `Inspect*`, `KnockHold`, `Box*`, `Radio*`, `LightAway`, `Handle*`, `NightEvent*`) |

**One owner each:** `NightEventService` and its kit write `State.NightEvent` (JSON with `Id`, `Phase`, `Until`, and since 2026-12-25 `At`, the path of the thing to mark), `State.FogLevel` and the player attribute
`NightEventInside`. `ShiftService` is still the only one that writes the clock, `GeneratorService` the only one that switches the lamps
(`GeneratorService.Blackout(on)`, attribute `Blackout` on the generator).

## Changes in existing scripts

| Script | Change |
| --- | --- |
| `ShiftService` | Runs a due event before the next customer, holds the clock, `ForceNightEvent(id)` for the admin panel |
| `GeneratorService`, `GeneratorShared` | `Blackout(on)`; `GeneratorShared.Lit(model)` says whether the lamps should be on |
| `HorrorController`, `PowerCutController` | Ask `GeneratorShared.Lit` instead of only `Running` |
| `DispatchService` | Waits during an event, and another `LINE_SECONDS` after it, so a random line never follows the closing line. `Say(text, true)` also speaks with the radio off |
| `RulesService` | `Show(night, final, extra)`: third argument is the hand-written line |
| `DoorRamService`, `AnomalyDirector`, `MaintenanceService`, `DeliveryService` | Wait while an event runs |
| `ObjectiveState`, `ShiftController` | Show the event's objective and timer. The stranger car gets the outline and the edge arrow |
| `RainController` | `RainController.Indoors(position)` is public now, the fog uses it |
| `HorrorService` | `CarryItem` takes `Holder` (the body part that holds the item), `DropItem(player, model)` is new. A dying player puts the item back at once |
| `AdminConfig`, `AdminServer` | Section "NIGHT EVENT (BEFORE THE NEXT CUSTOMER)" |

The camera labels were changed to CAM 01 to CAM 05 in the same work (attributes `Label` and `Order` on `Markers.CCTV.Cam01` to `Cam05`). Keep them equal to the
marker names: texts and scripts say CAM 03 for the front lot.

## The four events of 2026-12-25: good to know

- **The carried box** hangs in front of the chest (`HOLDER = "HumanoidRootPart"`, position = attachment `Grip` in the asset) and lives in `Workspace.NightEvent`, not in the character.
  In first person the character is invisible, so a box inside it would be too. While it is carried `CanQuery` is off. If you turn that on, the box blocks the view to the bin and
  the "Throw out" prompt never shows.
- **Check marker spots in Play, not in Edit.** The shelves in the waiting room only exist while the game runs. Keep a box or radio about 7 studs away from other prompts,
  otherwise the player presses the wrong one.
- **`Handle` markers** carry attributes: `Door` (path of the door) or `Shutter` (group in `ShopFrontService`), and `Sound`. The event shuts bays and window and puts them back afterwards.
- **New kit functions:** `Spots()` (where everybody stands), `Far(markers, points, gap)` (a random marker away from them), `Clear(from, to, ignore)` (free line of sight, looks through glass),
  `Bystanders()`, `Find(path)`, `MarkerPath(marker)`. `StrangerCar` uses `Clear` and `Bystanders` now instead of its own copy.
- **Marking something on the HUD:** `kit:Phase("Find", seconds, { At = path })`. `ObjectiveState` turns the path into the outline and the edge arrow.

## Adding another event

1. Add the id to `NightEventShared.ORDER`, its objective keys to `OBJECTIVES` and its words to `COPY` (`Labels`, `Rules`, `Radio`).
2. Add its numbers to `NightEventConfig.<Id>`.
3. Add a module `NightEvents.<Id>` with `Run(kit)`. Optional: `Ready()` (false = try again before the next customer) and `Hidden = true` (the clock keeps running).
4. Put every clean-up in `kit:Defer(...)`. It runs on a win, a loss, an error, a skipped night and a closed night.
5. Wait only through `kit:Each(...)`. It stops by itself when the night ends.
6. `NightEventService.Run(id, cancelled)` needs the second argument, a function that returns true when the night ends. `ShiftService` always passes one.

## Try it

Admin panel (F2 or ADM), "NIGHT EVENT (BEFORE THE NEXT CUSTOMER)", pick one. It starts before the next customer, after the shoppers left. Don't use "Skip current
customer" to get there: that ends the night after the customer who is there now, and no event starts any more that night.

## Tested (Studio, solo, 2026-12-24)

- All six events won and lost on PC, and one natural event (lights out, night 3) in a run on the iPhone 17 Pro.
- Stranger car: forced, waited until the shopper left, stood still for 35 s on CAM 03, won. Second time: opened its door, caught, no strike, everything cleaned up.
- The car can be seen on CAM 03 at `Car1`, `Car3` and `Car6`. A customer's parked car can partly hide it at `Car6`.
- All HUD texts fit on the Galaxy A06 and the iPhone 17 Pro.
- **Not tested:** co-op, a real phone, the sounds by ear, Endless (by code no events there), the phone call clue in the same night.

## Tested (Studio, solo, 2026-12-25)

- `Box`: won (thrown out, 25 coins), lost by standing still, lost by time. The holder died: the box went back to its spot and could be picked up again.
- `Radio`: won (three radios), lost by time. `Light`: won (seven lights), lost on the second long look after one warning.
- `Handles`: won, lost by missing two, lost at once by opening the service window it was on. The shutters went back to how they were.
- `StrangerCar`: won again after its code moved to the kit.
- HUD of the box event on the Galaxy A06 simulator: everything fits.
- **Not tested:** two doors at once, co-op, a real phone, the sounds by ear, one of the four as the natural event of a night (they were started by hand).
