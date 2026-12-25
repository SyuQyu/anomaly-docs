# Night events plan: one thing that makes tonight different

**Built on 2026-12-24, with six events instead of four. How it works now: [NIGHT_EVENTS_HANDOFF.md](NIGHT_EVENTS_HANDOFF.md).** The text below is the
original proposal, written the same day (Pandu + Claude) before anything was built.

## The short version

Every night has the same rhythm today: car, repair, verdict, next car. Scares and rain vary, but the crew never has to **do** something different.
A night event is one short situation with a warning, one simple rule and an end.

| # | Event | What happens | What the crew does | If it goes wrong | Size |
| --- | --- | --- | --- | --- | --- |
| 1 | **The fog** | The radio warns, fog rolls in, something walks outside | Everybody inside, bay shutters closed, wait about 1 minute | Whoever is still outside gets a scare | M |
| 2 | **The stranger car** | An empty car stands in the lot without a work order | Don't touch it, keep an eye on it with the CCTV. Unwatched, it comes closer | It stands in the bay, then a scare | M |
| 3 | **Lights out** | The lights die but the generator still runs. Something walks through the shop | Stand still while it faces you, move when it looks away | A scare, and the current repair loses progress | L |
| 4 | **The inspection** | Somebody from the company visits at night | Floor clean and trash out before they walk in | Less pay | M |

**Recommended first package: 1 + 2.** They reuse the most, and 2 is made for co-op: one person watches the camera while the others work. 3 is the
scariest and fits the last night, so it comes after a playtest.

Size: S = config and one script, M = a new scene with props, L = a new system.

## What other games do

| Game | Event | The rule | Time |
| --- | --- | --- | --- |
| Scary Shawarma Kiosk (Roblox) | Fog | Close the kiosk, stay inside until it clears | Not stated |
| | Inspection, Friday 2 AM | Leave the kiosk and don't look back | Until the screen turns blue |
| | A car stops, nobody gets out | Do nothing, watch it leave | Not stated |
| | The meat starts to pulsate | Lights off, get out, come back when the sound stops | Until the sound stops |
| Animal Hospital (Roblox) | Ritual, fainting patient, ambulance | One clear task against the clock | 40, 60 and 120 s |
| Shift At Midnight (not Roblox) | Power outage | The checking tools are gone, so check by hand | Not stated |

What they share: **a sign first, one rule you can say in one sentence, and a clear end.** None of the pages says how big the chances are.

The research is thin in places: several guides refused to load, so the Shawarma rows come from few sources. Links are at the bottom.

## Why it fits our game: the rules sheet

The EMPLOYEE RULES sheet in the office already hints at events that never happen. `RulesService` only writes the text; the one rule with an
effect is the radio rule (6, the OFF AIR ending).

| Rule on the sheet (`Shop.RulesShared`) | Event that would make it true |
| --- | --- |
| 7, changed: "If the lights go out and the generator is still running, stay where you are." | 3, lights out |
| 8: "Nobody leaves before the last car is gone." Changed: "Count the cars in the lot before you leave. Then count them again." | 2, the stranger car |
| 5: "Report anything strange on the cameras. Do not go looking for it." | 2, the stranger car |

A player who reads the sheet then knows what to do. The changed lines are picked per night today (`RulesService.changed`), so an event night
should show **its own** line.

## Proposed rules for every event

- **Night 1 has none.** From night 2 on: one event per night, never the same one twice in a run.
- **It starts between two customers**, never during the tutorial, a repair close-up, a dialogue or a quarantine lockdown. The clock starts at 23:40
  and the second customer is at 00:05, so an event lands after midnight by itself.
- **The closing time waits** while an event stops the work (1, 3 and 4), so nobody misses the quota because of it. During the stranger car the
  work goes on, so the clock does too.
- **Losing an event never gives a strike.** Strikes stay about wrong calls only. Doing it right gives a small coin bonus.
- **Always a sign first**, on the radio or on the HUD. If the radio is off, the HUD still has to say it.
- No blood, no strobe, no long white flash.

## Where it would hook in (read from the code)

| Need | What exists |
| --- | --- |
| Moment to start | `ShiftService.run`: the loop between two customers, around `pause`, `waitForCleanShop` and `serve` |
| Hold the closing time | `shift.CloseAt`. Move it by the length of the event, then `publish()`; the HUD counts down from it |
| Warning | `DispatchService.Say(text)`. It returns false when the radio is off, so send a notice too |
| Everybody inside | The areas in `ShopSetup.Markers.Areas` (`Interior`, `Forecourt`, `Office`), and the gather phase of `LockdownService` as an example |
| Bay shutters | `ShopFrontService.IsClosed("Bays")`, `Force`, `OnToggled` |
| Who watches which camera | The remote `CctvWatching(player, cam)`, already used by `AnomalyDirector` and `DoorRamService` |
| Cars | `ServerStorage.VehicleTemplates`, moved with `VehicleService.DriveAlong` |
| Cleaning | `MaintenanceService.Pending()` and `WaitUntilClear` |
| Coins | `PlayerDataService.AddCoins(player, amount, reason)` |
| Scares and tonight's figure | `ScareDirector` |

One new server module (for example `NightEventService`) would own which event runs and its phase, with its numbers and words in one shared config.
Each event would be its own module. Not designed in detail yet: the design gate of `roblox-architecture-refactor` comes first.

## Things to solve before building

1. **The loud budget.** There is one loud scare per night. An event that ends in a loud scare must count in `ScareDirector`, and we have to
   decide what happens when tonight's is already used (suggestion: a quiet ending instead).
2. **Figures only with an anomaly customer** (owner decision, 2026-12-23). A figure in the fog or in the dark shop breaks that rule for cameras.
   Either the owner allows it for events, or the fog only has sounds.
3. **Fog has a second writer.** `StoryScarService` already changes `Lighting.Atmosphere` for the red sky. One owner has to decide the final values,
   or a fog night after two lost nights shows the wrong sky.
4. **Closed bays stop the night.** `ShiftService` waits until the bays are open again. After the fog the crew must be told to open them.
5. **Lights out needs lamps off while the generator runs.** Today only `GeneratorService` switches the lamps, together with the generator. The new
   state belongs in there, not in a second script.
6. **The inspection is weak as it stands.** The shop already has to be clean before each car (`waitForCleanShop`, up to 180 s). It needs a check of
   its own, for example tools back in place or shutters closed.
7. **Other things must stay quiet during an event:** the door ram, a random power cut, new shoppers and `AnomalyDirector` events.
8. **The stranger car** must not stand in the way of arriving cars, shopper cars or the tow truck.

## Relation to the jumpscare plan

Event 3 is "The Quiet Minute" from [JUMPSCARE_PLAN.md](JUMPSCARE_PLAN.md) (idea 8, step H): last night only, once per run. Build it once, as an
event, not twice.

## Build order

| Step | What | Needs |
| --- | --- | --- |
| 1 | The event runner, the clock pause, an admin button to force an event | the owner's pick |
| 2 | The fog | step 1 |
| 3 | The stranger car | step 1 |
| 4 | Playtest with 3 to 5 people | steps 2 and 3 |
| 5 | Lights out, the inspection | step 4 |

## Decisions for the owner

1. Which events first? (Recommended: the fog and the stranger car.)
2. One event **every** night from night 2, or only on some nights? (Recommended: every night. Easy has 3 nights, so that is 2 events per run.)
3. May a figure show up during an event without an anomaly customer?
4. Endless mode: events too, or story nights only at first? (Recommended: story nights only.)

## Sources

- [Stealthy Gaming: special events in Scary Shawarma Kiosk](https://stealthygaming.com/all-special-events-scary-shawarma-kiosk/)
- [Beebom: anomalies in Scary Shawarma Kiosk](https://beebom.com/all-anomalies-in-scary-shawarma-kiosk)
- [BlueStacks: Scary Shawarma Kiosk guide](https://www.bluestacks.com/blog/game-guides/roblox/rl-scary-shawarma-kiosk-complete-guide-en.html)
- [AllThings.How: monsters and events in Animal Hospital](https://allthings.how/animal-hospital-monsters-and-events/)
- [DTGRE: random events in Shift At Midnight](https://www.dtgre.com/2026/07/shift-at-midnight-random-events-guide.html)
