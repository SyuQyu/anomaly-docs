# Arrival variety: tow-ins and drivers who stay in the car

Gameplay place, built 2026-12-15 (Pandu + Claude). Overhaul backlog Phase 1 item 1 ("vary how customers arrive").
Saved as Gameplay v715 on 2026-12-15, not published.

## What the player sees

Each story customer now arrives in one of three ways:

| Arrival | What happens |
| --- | --- |
| `Drive` (as before) | The car drives in and stops out front. The driver gets out and walks to the talk point. |
| `StaysIn` | The car stops and honks, but the driver stays in the seat. It honks again every 9 s, up to 3 times, until someone comes over. The player talks to the driver through the window. On "I'll take a look." the driver drives into the bay and gets out there. On a decline, the driver leaves with the car. |
| `Towed` | The `TowTruck` template (the same truck that tows quarantined cars away) arrives with the car hitched behind it, tilted. It parks ahead of the stop point and lowers the car onto it. The customer appears at the truck's cab door and walks to the talk point while the truck drives off. After that the job is the same as a normal arrival. |

Training cars always use `Drive`.

## Odds (`ShiftConfig`)

- `ARRIVALS`: the weight of each arrival, split by whether the customer is an anomaly.

  | Arrival | Normal | Anomalous |
  | --- | --- | --- |
  | Drive | 70 | 55 |
  | StaysIn | 15 | 25 |
  | Towed | 15 | 20 |

  The pick is rolled from `spec.Seed + ARRIVAL_SEED_OFFSET`, so it does not change the shift's main random sequence.
- `TOWED_FAULTS`: a car can only be towed in with FlatTire, DeadBattery or Overheating. For other faults, Towed is
  left out of the roll.
- Measured over 20,000 rolls:
  - Normal FlatTire: 70 / 15 / 15 %.
  - Anomalous FlatTire: 54 / 25 / 20 %.
  - Normal Scratched: 82 / 18 / 0 %.
  - Anomalous Scratched: 69 / 31 / 0 %.
- `FORCE_ARRIVAL`: set it to `"StaysIn"` or `"Towed"` for tests. **Keep it `nil`.**

## Code

Backups are in `ServerStorage.ScriptBackups.2026-12-15_BeforeArrivalVariety`.

- **`ShiftService`**:
  - `pickArrival(spec)` runs in `serve` after the anomaly roll and writes `spec.Arrival`.
  - In `serveCar`, a towed arrival calls `TowService.Deliver(car, stopPose)` and stores the cab door in
    `spec.ArrivalDoor`.
  - If `Deliver` returns nil (for example, a missing template), the normal drive-in runs instead.
- **`TowService.Deliver`** (`TowConfig`: `DELIVERY_NAME`, `DROP_PAUSE`, `DROP_SECONDS`, `LEAVE_DELAY`,
  `DOOR_SIDE_GAP`, `DOOR_BACK`):
  - It reuses `extents`, `rideHeight` and the tow-away hitch maths.
  - The car's root is anchored and follows the truck through one Heartbeat connection. The connection is
    disconnected when the truck parks.
  - The car is lowered with `VehicleService.Drive`, and its root's anchored state is restored afterwards.
  - The truck leaves on its own thread and is destroyed at the end of the departure path.
- **`CustomerService`** (`CustomerConfig`: `HORN`, `HORN_TIMES`, `HORN_GAP`, `STAYS_IN`):
  - `honk` clones `ServerStorage.CustomerTemplates.DriverHorn` onto the car's PrimaryPart and destroys the clone
    when it ends.
  - `waitInCar` sets `customer.InCar`, honks, and offers the talk prompt.
  - With `InCar` set:
    - `face` does nothing.
    - `rideToBay` skips the walk to the door and the second sit.
    - `decline` skips the walk around the car.
  - `Arrive` spawns a rider-less customer at `spec.ArrivalDoor`, facing the talk point, when there is one.

## Tested (Play, 2026-12-15)

- **StaysIn, accepted:**
  - The driver stayed seated, the prompt was on, and the horn played.
  - E from 3.3 studs at the driver's window opened the dialogue.
  - The objective read "Meet the customer out front."
  - After "I'll take a look." the driver drove to bay (-116, 67), got out, and sat in the waiting area.
  - The order id was set.
- **StaysIn, declined:** the driver and car left together and the car drove off the departure path. No errors.
- **Towed, FlatTire, accepted:**
  - The truck arrived with the car hitched, parked, and lowered the car to the stop point.
  - The customer got out at the cab and walked to the talk point while the truck drove off.
  - After "I'll take a look." the car drove to the bay normally.
  - Bug found and fixed: the truck dropped 2 studs into the road when it parked. It now keeps its driving height
    (2.21), and the car lowers smoothly from 1.87 to 0.07.
- No new console errors. The usual Studio noise was still there: Office Chair, DataStore, asset 203785492, and a
  CCTV marker infinite-yield warning from streaming.
- `FORCE_ARRIVAL` and `FORCE_FAULT` are back to nil, and no temp scripts are left.

## Not tested / open

- Anomalous customers in either new arrival. Anomaly effects that move the customer model might fight the car seat
  (`StaysIn`).
- Multiplayer, and phones (reaching the driver's window prompt on a touch screen).
- Car models other than the Milano.
- Towed DeadBattery and Overheating cars (only FlatTire was played).
- The towed car rides into the bay with the customer driving it, same as a flat tyre did before. Pushing it in would
  need new animation work.
