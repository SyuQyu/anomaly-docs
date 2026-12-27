# Tire pump game: soft tires get air, damaged tires get a new wheel

Gameplay place 82609083848662. Built 2026-12-27 (Aizu + Claude), last change saved v1122, not published. SS = `ServerScriptService.ShopSystem`, SC = `ShopClient`, RS = `ReplicatedStorage.Shop`.
Old scripts: `ServerStorage.ScriptBackups.2026-12-27_BeforePumpGame` (17 scripts).

Why: the testers wrote that changing a whole wheel because the pressure is low makes no sense. Now a flat tire is one of two kinds, about half and half.

| | Soft tire | Damaged tire |
|---|---|---|
| Gauge | 12-20 PSI | 3-9 PSI (as before) |
| Look | half sunk, rubber is whole | flat, with a nail or a cut in the side |
| Right job | pump air | change the wheel (the old job, not changed) |
| Tire from the rack | no | yes ($35) |
| Customer pays | $90 | $120 (as before) |
| Held anomaly pays | $80 | $80, plus $35 if a tire was used |

## What the player does

1. The gauge finds the low tire. The prompt on that wheel says "Fix tire".
2. A close-up of the wheel opens with two buttons: CHANGE TIRE and PUMP AIR. Both look the same, so the button doesn't give the answer away. The player has to look for a nail or a cut.
3. PUMP AIR: the red pump appears next to the wheel. The camera moves in on the round gauge on the wheel. Hold to pump, let go when the needle is in the green (30-36 PSI). It gets faster the longer you hold.
4. The tire has to stay in the green for 0.9 s with the button up. Then the close-up closes and the tire is checked with the gauge, as before.

**Wrong choices**

- Pumping a damaged tire: the air leaks out again, and the camera moves back so you can see the nail or the cut. It only costs time. CHANGE TIRE is still there.
- Changing a soft tire: works, but uses a tire from the rack for a job that pays $90.
- Too much air: hold LET AIR OUT.
- Over 45 PSI: the tire pops with a loud bang and the camera moves back. It gets a cut and now has to be changed. The pay stays $90, because the job was a soft tire.
- No tire on the rack: the plate says so for 3 s and the close-up stays open.

**Buttons:** Space / A / R2 or the big button = pump. R / X / L2 = let air out. C / Y = change. Backspace / B or the X on phones = stop. You can stop and go on later, the pressure stays.

**Hired mechanic:** pumps a soft tire (33 PSI) and doesn't use a tire. A damaged one he changes as before.

## Where things are

- `RS.TirePumpShared`: the rules both sides use, and most numbers: `SOFT_CHANCE` 0.5, soft range, `POP_PSI` 45, pump and leak speed. The green range is `ShiftShared.PRESSURE_GOOD_MIN/MAX`.
  `Good` and `Shown` round the same way, so 36.4 still counts as 36.
- `SS.TirePumpService`: `Open` (close-up for one player), `Fill` (the mechanic), `AddDamage` (nail or cut). The server decides the pressure. The client only sends "pump", "let out" or "stop" and draws its own copy.
- `SS.TirePumpConfig`: where the pump, the gauge, the nail and the cut go.
- `SC.TirePumpController`, `ShopClientConfig.TIRE_PUMP`: camera and buttons. `LOOK_CAMERA` shows the whole wheel, `GAUGE_CAMERA` the gauge. Below 500 px screen height `GAUGE_CAMERA_SMALL` is used, so the gauge fits between the text and the buttons.
  There is no dial on the screen (owner decision 2026-12-27): the needle on the model is the only read-out. Its green zone is painted in the texture, so a new green range needs a new texture (`dial` in `art/tools/decals.py`).
- `SS.WorkshopService`: decides between the close-up and the old wheel job. `SS.ShiftService` rolls soft or damaged and puts the nail or cut on when the car spawns.
- `RS.ProcedureShared.PartFor(fault, soft)`: a soft tire needs no part. `RS.TycoonConfig.PAY.SoftTire` = 90.
- **Models:** `ServerStorage.RepairTemplates.AirPump`, `TireNail`, `TireCut`. Our own, made with `art/tools/pump.py`. The five sounds are inside `AirPump`.
- **UI:** `StarterGui.ProcedureUI.Game.AirControls` (buttons), `AirStop`. The old dial `Air` is in `ServerStorage.ScriptBackups.2026-12-27_BeforeGaugeCloseUp`.

**Attributes on the car:** `SoftTire` = true for a soft tire (nil = damaged). `FlatSquash` = how far the tire is sunk (1 = flat, 0 = full).

## Rules for new work

- Something that needs the wheel to come off (like "don't stare", `TireFeetService`) must make the tire damaged first.
- The tutorial car is always damaged, because the tutorial teaches the wheel change.
- New code that gives, takes or prices a tire: call `PartFor` with `SoftTire`.

## Tested (solo, Studio Play)

- **PC:** soft tire pumped, too much, let out, done, checked with the gauge. Damaged tire pumped (leaks), then changed: $120 and one tire used. Held anomaly with a soft tire: $80. Stopping halfway keeps the pressure.
- **Galaxy A06 simulator:** finger hold, pop at 45, X button, "No tires on the rack", texts 12.8-16 px, buttons 48 px high.
- **Pay:** a pumped tire on a normal customer paid $90 plus tip. In that run the hired mechanic finished the tire (33 PSI, no tire used).
- **Changing a soft tire on purpose:** the normal wheel job, one tire gone from the rack, $90 plus tip.
- Controller buttons Y, A and X with simulated presses. Nail and cut looked at on the Sedan and the Roadster. Training car stays damaged when every tire is set to soft. "Don't stare" makes the tire damaged.
- **Gauge close-up (v1122):** PC and Galaxy A06 simulator, on five car models: pumping, good, too much, let out, pop, leak.
- **Not tested:** two players, a real controller, a real phone, the sounds by ear, a towed car with a soft tire, the nail and the cut on every car model.
