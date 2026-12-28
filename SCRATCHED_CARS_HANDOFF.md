# Scratched cars (paint polish job): handoff

Gameplay place, built 2026-12-14 (Pandu + Claude). Saved as Gameplay v711 on 2026-12-15, not published.

Since v1203 (2026-12-28, Aizu + Claude) the close-up is a 3D repair: tin, pad, cloth and two gloved hands. The placement, the prompts and the pay didn't change. The test notes from 2026-12-14 below are about the old flat version.

## What the player does

1. A customer brings a car with the fault `Scratched`. The complaint mentions scratches (`WorkOrderConfig.COMPLAINTS.Scratched`).
2. In the bay, 3-5 scratch marks sit on one side of the body. The scanner shows no codes, and the tyres and hood are not
   part of this job.
3. **Inspect paint** (hold E at the scratched side): the order becomes Diagnosed, Finding `Scratched`, with the notice
   "Scratched paint: N scratches on the right/left side."
4. **Polish out the scratches** (E): this uses 1 **Polish compound** from stock. It opens a close-up of the panel.
   - **Dip:** click or tap the tin (or key E, controller A or X). One dip lasts for about two scratches.
   - **Rub:** hold on a scratch and move back and forth. A white smear appears and the scratch fades.
   - **Wipe:** the hand takes the cloth by itself. Wipe until the smear is gone. The paint sparkles and the card ticks the scratch.
   - Controller: the hand goes to the next scratch by itself. Hold A (or R2) and swing the left stick.
   - Backspace, controller B or the X button on a phone stops. The scratches keep how far they are, the paste on the pad is lost.
5. When every scratch is gone, the procedure finishes: the order is Repaired, with the notice "Scratches polished out".
6. **Check the paint** (E): the order is Verified. Then do the normal call-back and release. Pay is `TycoonConfig.PAY.Scratched` (110), plus the tip.

## Where it lives

| Piece | Path |
|---|---|
| Names, tunables, copy, `Transparency(wear)` | `ReplicatedStorage.Shop.PaintShared` |
| Server: places the scratches, prompt, rub validation, steps | `ServerScriptService.ShopSystem.PaintService` (`PaintService.Watch(car)`, called at the end of `WorkshopService.Watch`) |
| Tin, pad, cloth and hands | `ReplicatedStorage.Shop.PaintProps` (`Tin`, `Pad`, `Cloth`). The pivot of pad and cloth is the point that touches the paint, +Z away from the car, +Y to the fingers |
| Sounds | `StarterGui.ProcedureUI.Game`: `RubSound`, `WipeSound`, `DipSound` |
| Client minigame | `ShopClient.PaintPolishController`, registered in `RepairController` as `RepairShared.GAMES.PAINT_POLISH` |
| Procedure card | `ProcedureShared.PROCEDURES.Scratched` (`Paint = true`, one step `Game = "Polish"`) + `GAME_COPY.Polish` |
| Client tunables | `ShopClientConfig.PAINT_POLISH` |
| Templates | `ServerStorage.RepairTemplates.ScratchPatch` (Part + Decal "Scratch", Decal "Haze" = the smear, ParticleEmitter "Shine"), `ServerStorage.RepairTemplates.PaintSpot` (Attachment + ProximityPrompt "PaintPrompt") |
| Part / price / pay | `TycoonConfig.PARTS.Polish` (Cost 20, MinRack 1), `START_STOCK.Polish = 2`, `PAY.Scratched = 110` |
| Fault weight | `RepairConfig.FAULTS` `{ Fault = "Scratched", Weight = 3, MinRack = 1 }` |
| Dialogue | `CustomerConfig.FAULT_LINES.Scratched`, `ShiftShared.COPY.Faults.Scratched`, `ShiftShared.COPY.ObjectiveHints.*Paint` |

## How it works

- **Placement (server):** rays are cast inward from one side, between the front and rear hubs, inside a random
  `CLUSTER_LENGTH` (4.2 stud) window. The window keeps the close-up tight enough to rub on a phone.
  - Only visible `Body` parts are hit. Names containing `PaintShared.SKIP_PARTS` are skipped (Underbody, Interior,
    lights, glass).
  - Each hit gets a clone of `ScratchPatch` facing outward, welded to that body part. It is tinted dark on light paint
    and light on dark paint (`LIGHT_LUMA`).
  - The `PaintSpot` prompt goes on `Root` at the centre of the scratches. The car gets the attribute `PaintSide` (1 right, -1 left).
- **One number per scratch (`Wear`, 0 to 1):** 0 to `POLISHED` (0.8) is rubbing with the pad, the rest is wiping with the cloth. `PaintShared.ToolFor(wear)` says which tool is needed.
- **Rubbing:** the client sends `rub(index, amount)` or `wipe(index, amount)` about every 0.15 s, and `dip`. The server owns the wear and the paste. Each tool has its own speed limit
  (`PaintShared.TOOLS.<Tool>.Rate`, with a burst of `BURST_SECONDS`), and both sides count it with the same `PaintShared.Take`. A patch at `CLEAN_AT` or more snaps to 1 (gone).
  - Faster or slower: `Studs` (how far you rub for one scratch) and `Rate` (most per second) in `PaintShared.TOOLS`.
  - The paste runs out: the server sends `{paste = 0}`. `PASTE_FULL` 1.76 is a bit more than two scratches.
- **Camera and hands:** the camera moves back until all scratches fit beside the job card (4.4 to 9 studs). The hand can't go further than `ZONE_PAD` from the scratches, so the arm stays short.
  On touch the hand is a little above the finger (`TOUCH_LIFT`). A weak lamp (`LAMP_LIGHT`) goes with the camera.
- The Polish part is taken when the minigame starts (`PartTaken`), so `ProcedureService.Advance(car, player, true)` does not take it twice.
- `WorkshopService` scan / ItemScan, `ProcedureService` (the EnginePrompt stays off) and `CarBodyService` (the hood
  stays shut) all skip `procedure.Paint`.
- Training cars and cars whose fault is not `Scratched` are never watched.

## Tested (solo Studio Play, `FORCE_FAULT = "Scratched"` for the test, set back to nil)

- Full job on a White Milano:
  - The customer arrived, talked and accepted, and the car parked with 5 scratches on the right side.
  - Inspect gave Diagnosed. Polish opened the close-up ("POLISH THE SCRATCHES, 5 of 5 left").
  - All 5 were rubbed off with the mouse: Repaired, PartTaken, Polish stock 2 → 1, and the camera came back.
  - Check the paint gave Verified. Call-back and Release paid 186 ((110 + 14 tip) × 1.5 pass multiplier).
- The objective hint read "Inspect the paint on the right side again." at Verify.
- Console: no new errors or warnings.

## Bugs found in that test and fixed after it (re-played the same day, see below)

- `ObjectiveHighlight` set `MaxActivationDistance = 0` on every car prompt not listed in `PROMPT_FOCUS.KEYS`, so the
  paint prompt could not be used. Fix: `PaintPrompt = true` was added to Inspect / Repair / Verify.
- The objective stayed on "check the front left tire" because nothing recomputed it when the `Scratches` folder
  replicated. Fix: `ObjectiveState.Watch` now listens for the folder and each patch's `Wear`.
- One scratch landed on `Body_Underbody`, and the close-up was framed too wide. Fix: `SKIP_PARTS` and `CLUSTER_LENGTH`.

## Re-test after the fixes (solo Studio Play, forced fault, set back)

- On a blue Milano, 3 scratches all landed on `Door_FrontRight_Paint` (none on the underbody), 2.4 studs apart along the car.
- No manual help was needed this time:
  - The paint prompt worked at its normal 6-stud reach.
  - The objective read "Look over the paint on the right side." as soon as the car parked.
- The close-up now fills the screen with the door. The light scratches show clearly on dark paint.
- The mouse rubbed all 3 off, the order went to Verified, Polish stock went 2 → 1, and the camera came back.
- No new console errors. Release was not repeated in this run.

## Not tested / open

- 3D version (v1203): a real phone, a real controller, 2+ players and a full night with a scratched customer. Tests that were done: [PROGRESS.md](PROGRESS.md), 2026-12-28.
- 2+ players, an anomaly on a scratched car, other car models (only Milano), the
  Backspace stop, and running out of Polish ("PaintNoPolish").
- `WorkOrderController`'s Findings / Tasks text assumes a wheel (the battery job has the same issue). On a paint order
  it can show "Scratched paint, " with an empty wheel.
- The camera stops before a wall or another car (`roomOf`), but only solid parts count. Not tested right next to a wall.
