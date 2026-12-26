# Four clues on the car and the papers (A17 to A20)

Built 2026-12-25 (Pandu + Claude). Gameplay place only. Saved v997, not published.

## What the player sees

| Clue | Anomaly customer | Harmless look-alike |
| --- | --- | --- |
| `GlassWriting` A17 | You stand next to the parked car and letters appear on the inside of a side window, one by one and backwards (WAIT, OUT, AWAY, HIM) | "WASH ME" or "CLEAN ME" in the dust. Readable, and there from the start |
| `SeatBelts` A18 | Scanner, tab VEHICLE, row SEAT BELTS: "1 FASTENED" in an empty car. Every new scan finds one more, up to the number of seats | "SENSOR FAULT" |
| `SignedCrew` A19 | "Signed by" on the service order shows the name of a player in the crew | Only initials, like "S. S." |
| `TrunkPlates` A20 | The trunk holds 5 to 7 plates of other cars. Some belong to cars the crew served earlier | One spare plate with the car's own number |

A customer without the clue and without the look-alike has clean glass, "NONE FASTENED" on the scanner, their own name on the order and an empty trunk.

## Where it lives

| What | Path |
| --- | --- |
| All numbers, words, window and trunk positions per car | `ShopSystem.CarClueConfig` |
| The logic | `ShopSystem.CarClueService` |
| Templates | `ServerStorage.AnomalyTemplates.GlassWriting`, `LoosePlate` |
| Definitions and report lines | `AnomalyDefinitions` |
| Blackboard lines | `BlackboardShared.SIGNS` |
| Scanner and order words | `ShiftShared.COPY` (`Scanner.Labels.Belts`, `Scanner.Belts`, `Order.Fields.Signed`) |
| The new line on the order | `StarterGui.WorkOrderUI.Clipboard.Paper.Columns.Left.Info.Signed` |

Three hooks: `ShiftService` calls `CarClueService.Dress(car, spec)` when it makes the car, `CustomerService` asks for `Signature(customer)` when the order is written,
`WorkshopService` asks for `Belts(car)` with every scan.

## Rules

- **Look-alikes:** 50% of the other customers when the clue is on tonight's board, 8% on other nights (`DECOY_TONIGHT`, `DECOY_OTHER`). Never 0.
- Nothing happens on `Training` cars (tutorial) or on guests.
- **A new car template needs an entry in `GLASS.PANES` and `TRUNK.FLOORS`.** Without one that car simply never shows the writing or the plates.
- The writing starts when a living player is within 13 studs of the window and the car is in the bay. It picks the side the player stands on.
- The trunk can't be opened while the objective is a wheel, engine or paint step: `PROMPT_FOCUS` in `ShopClientConfig` hides the other prompts on the car then.
- These are quiet clues, so they don't ask `ScareDirector`.

## Try it

Admin panel (F2 or ADM), "FORCE ANOMALY CUSTOMER", the four new "Next customer" buttons.

## Tested (Studio, solo, 2026-12-25)

- One real customer with `GlassWriting` (green Murphy): accepted the job, car in the bay, "HIM" written backwards while standing next to it.
- On that same car, dressed again by code: the scanner row, seven plates in the open trunk, and all three look-alikes on the car.
- `Signature` called by code: a crew name for the clue, initials in 26 of 400 normal customers.
- Service order on the Galaxy A06 simulator with a 20 character name: fits.
- **Not tested:** a whole job up to the report with one of these clues, the other nine cars in Play (positions were measured in Edit), opening the trunk during a normal job, co-op, a real phone.
