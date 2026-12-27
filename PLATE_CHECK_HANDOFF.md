# Plate check and calling Dispatch (customer clue A22, `BadRecord`)

Gameplay place 82609083848662. Built 2026-12-27 (Aizu + Claude), saved v1137, not published. SS = `ServerScriptService.ShopSystem`, SC = `ShopClient`, RS = `ReplicatedStorage.Shop`.
Old scripts and the old paper: `ServerStorage.ScriptBackups.2026-12-27_BeforePlateCheck` (22 items).

Why: the scanner used to show the plate, so nobody had to look at the car. The radio also sometimes said "never registered. Disregard." about a car that had nothing to do with it.

## What the player does

1. **Check plate:** at the front or the back of the car. The clipboard opens and the pencil writes the plate next to the one that should be there. The game doesn't say if they match.
2. **Call Dispatch:** the office phone, free, once per car, about 11 seconds. The answer is also written on the order. Without a plate on the order the game says to check the plate first.
3. **Decide** as before.

| Dispatch says | On the order | Meaning |
|---|---|---|
| Registered to Darto Santoso. Red Riverside. Nothing on file. | the name | The car is fine. The driver can still be fake |
| Registered to Joko Gunawan (customer: Mira Gunawan) | the other name | Same family. Harmless, this is the twin of the clue |
| That plate was never registered. | not registered | Wrong plate (clue A1). Quarantine |
| Owner reported it stolen three days ago... | STOLEN | Clue A22. Quarantine |
| The registered owner is dead. They died in that car. | OWNER DEAD | Clue A22. Quarantine |
| Plate ... has been reported missing. Do not approach the driver. | MISSING | The radio named this car before. Quarantine |

After a stolen, dead or missing answer the customer stops every small movement, and only the head follows the nearest player (the same `expose` as clue A14). No jumpscare.

**Money:** plate + scanner + call + the right decision = $30 extra (`TycoonConfig.CHECK_PAY`). A wrong decision gives no bonus. It is in `entry.Check` in the shift log and in the notes of the night report.

## Rules for new work

- **Dispatch never lies** (owner decision). The anomaly board and the Night Notice say so. It only knows the car, not the driver.
- **The radio and the phone must agree.** A radio line that names a car as stolen or missing has to ask `PlateCheckService.OnAir(record)` for the plate. It gives the plate of the car in the shop only if that customer
  is an anomaly and Dispatch hasn't been called yet, and it adds the clue. If it returns nil, use a made-up plate.
- **Both plates of a car always show the same text.** The old random event with only a wrong rear plate is gone, because one check at either end has to be enough.
- The tutorial car has no plate prompt, no call and no extra lines on the order.
- The Seven Sins hint of the Inspector still uses the plate in the background (`Record.Plate`), it is only not shown on the scanner any more.

## Where things are

- `RS.PlateShared`: all names, texts and numbers (how often the harmless family name comes: 50% on nights when the clue is on the board, else 15%).
- `SS.PlateCheckService`: puts the prompt on both plates, reads the plate, finds the answer, `OnAir`, `Complete`.
- `SS.PhoneService`: the call. Order on the phone: a ringing call first, then an unheard message, then "Call Dispatch", then "Play last call".
- `SS.AnomalyDefinitions` `BadRecord`, `RS.BlackboardShared.SIGNS.BadRecord`, `SS.ShiftService` (`rewardCheck`).
- `ServerStorage.PlateCheck.PlatePoint`: the prompt that is cloned.
- `SC.PlateController`: the scanner socket and the trunk handle are closer than 3.6 studs to a plate, and Roblox shows only one prompt per key. So while a plate can be read, those two are hidden.
  With the scanner in the hand the scanner prompt wins. `SC.ObjectiveHighlight` does the hiding, so there is one place that changes the distance of car prompts.
- `StarterGui.WorkOrderPaper.Paper.Columns.Left.Info.Plate.Seen`: the pencil plate. The checklist lines are 31 px high now, or the decision page is too long with the "can't fix it" button.

## Voice

Recorded: the plate letter by letter, stolen, missing, and "That plate was never registered." (cut from the old line, without "Disregard").
Text only for now: "Registered to ..." and "The registered owner is dead. They died in that car."

## Tested (solo, Studio Play)

- **PC:** all six answers. Stare from three sides. Right quarantine: $30 extra. Right release: $30 extra. Wrong release (stolen car) with all checks: a strike and no bonus. Night report, case file, anomaly board, Night Notice.
  Calling before the plate is read. A ringing phone while you want to call. Tutorial car. Longest name and widest plate on the order.
- **Galaxy A06 simulator:** Night Notice (13 px), prompt with a finger, pencil plate, the fullest decision page, the call.
- **Shortcuts in these tests:** for the releases the repair was marked as done by script. "Missing", "dead" and "family" were set by script on a real customer. `OnAir` was called by script, not by a real radio line.

## Not tested

Two players, a real controller, a real phone, all 21 car models in Play (the distances were measured on all of them in Edit).
