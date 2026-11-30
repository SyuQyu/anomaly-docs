# Battery replacement: interactive steps (handoff)

Gameplay place 82609083848662. Started 2026-11-30 (Aizu + Claude). Not published.

The battery job still has the same five steps, the same server step counter (`ProcedureStep`), the same stock,
work order and scanner check. What changes is how a step is done: a step with a `Game` field in
`ProcedureShared.PROCEDURES.DeadBattery.Steps` becomes a small hands-on game instead of a Hold E. Steps without
one keep the old Hold E. The plan agreed with the owner: get Step 01 right first, use it as the quality bar, then
do Steps 02-05, then join them up, then add BatterySignal.

## Status

| Step | Text | State |
|---|---|---|
| 01 | Disconnect the negative terminal | **Interactive, tuned once, tested solo** (wrench on nut, ratchet 3 turns anticlockwise, stuck start, drag clamp off) |
| 02 | Disconnect the positive terminal | Hold E (old) |
| 03 | Lift out the dead battery | Hold E (old) |
| 04 | Fit a new battery from the rack | Hold E (old), stock taken by `Advance` as before |
| 05 | Reconnect and tighten the terminals | Hold E (old) |

## How it fits together

- **Physical battery.** The cars had an empty engine bay, so there is now a battery assembly:
  `ServerStorage.RepairTemplates.BatteryBay` (tray + bracket, `Battery` model with case/lid/label/posts, `NegClamp`
  / `PosClamp` with `*Ear`, `*Boot`, `*Nut`, red `PosCover`, `GroundBolt`, `FuseBox`, Beam cables `NegCable` /
  `PosCable`, attachments `Work`, `CameraNeg`, `NegRest`, `PosRest`, `PosCoverRest`, sounds `SlipSound`, `OffSound`,
  `LooseSound`). Movable bits hang on `Weld`s (`NegClampJoint`, `NegNutJoint`, `PosClampJoint`, `PosNutJoint`,
  `PosCoverJoint`, `CaseJoint`) so the server moves them by `C0` and every player sees it.
- **Where it goes:** attachment `Root.BatteryMount` in each car template. Only `Saloon` and `SaloonPhysics` have one
  so far, at (-1.8, 0.55, -7.7) (fits under the closed hood). A car without a mount keeps the old Hold E for every
  step. **Estate / Roadster / Sedan need a mount** (Roadster has a real engine mesh in the bay: place carefully).
- **Server:** `ServerScriptService.ShopSystem.BatteryBayService` clones the bay into the car (welded to `Root`) when a
  DeadBattery car is diagnosed, keeps the terminal state as attributes on the bay model (`NegTurned`, `NegLoose`,
  `NegLift`, `NegOff`, same for `Pos`), poses the welds from them, and judges every input. `ProcedureService`
  decides when a step is a game (`playable`), sets `ProcedureGame` on the car, makes the prompt a plain press
  (HoldDuration 0) and on press calls `BatteryBayService.Play`; winning calls the existing `ProcedureService.Advance`.
  On `Repaired` the bay is reset to connected. The session plumbing is the tire game's: `RepairService.PlayCustom`
  (new, generic: per-anchor lock, distance watch, cancel, remotes `RepairStart/Action/Update/Stop`).
- **Client:** `ShopClient.BatteryGameController` (registered in `RepairController` as game `Battery`) runs the
  camera, input, the local wrench copy and the UI in `StarterGui.ProcedureUI.Game` (`AimArea`, `Dial` with 24 ticks /
  handle / orbiting arrow / state word, `Lift` bar, `StopButton`, sounds). The left panel stays up and shows the step's
  hint and progress through `ProcedureController.SetGame`.
- **Tuning:** rules in `ProcedureShared.BATTERY` (turns 3, slip 15 rad/s, lift rate, pose offsets), words in
  `ProcedureShared.GAME_COPY`, client feel in `ShopClientConfig.BATTERY_GAME` (camera, FOV 46, pixel radii, colours).

## Step 01 as built (after the 2026-11-30 tuning)

1. Press E at the hood: camera eases onto a close shot of the - terminal (right of the left panel), the wrench is
   equipped, the black clamp and its nut glow amber. HUD (`MainHUD`, `GuideGui`) and other prompts are hidden.
2. Click / tap the nut (or Space / pad A): the wrench seats on it.
3. Swing the mouse / finger / left stick anticlockwise round the nut (scroll up also works). It is a ratchet: only
   anticlockwise turns the nut, swinging back clicks and undoes nothing, so short swings work. The first 0.9 rad the
   nut is stuck ("STUCK", 40% of the swing counts, wrench and view tremble), then it cracks free (sound, jolt).
   Each dial tick clicks and flashes. Too fast (over 15 rad/s forward, smoothed): the wrench slips with a clang,
   the dial reads "SLIPPED", progress kept, re-seat after 0.6 s. Gamepad rumbles on ticks, strain, break, slip.
4. After 3 full turns the clamp goes green ("LOOSE"): hold on it and drag up (or push the stick up), with a scrape.
   Let go early and it drops back. At the top it comes off with a clunk and settles beside the battery.
5. Backspace / pad B / the X button stops at any time; turns already done are kept on the bay.

Tuning: rules `ProcedureShared.BATTERY` (LOOSEN_TURNS, SLIP_SPEED, BREAK_TURN, BREAK_SHARE, WRONG_WAY_SHARE);
feel `ShopClientConfig.BATTERY_GAME` (MIN/FULL_PIXELS, DIAL_*, BACK_*, TICK_*, STRAIN_*, BREAK_*, CAMERA_PUSH,
WRENCH_*, SCRAPE_*, RUMBLE). Camera shot = attachment `BatteryBay.Tray.CameraNeg`.

## Tested (solo Studio Play, natural shift: forced Saloon + DeadBattery for the test only, restored after)

- Full Step 01 with real mouse input: seat, ~3.5 circles, loosened, drag up, terminal off, `ProcedureStep` 1 -> 2,
  prompt switched to "Disconnect the positive terminal", panel 20%, camera / FOV / mouse / HUD / character restored.
- Slip: fast scroll -> notice, back to CONNECTED, progress kept (12.42 of 18.85 rad).
- Stop + resume: Backspace kept 12.42, pressing E again resumed there and finished.
- Partial lift drag fell back to 0 after letting go; full drag finished it; clamp exactly on `NegRest` on the server.
- Dial now centred on the nut (it was 58 px high first: the ScreenGui's AbsolutePosition is -58 under DeviceSafeInsets).
- No errors in the output.

## Not tested / open

- After the tuning: rumble on a real pad, touch swings, the lowered wrench-loop threshold (0.35 rad/s, changed after
  the last run). Ratchet, stuck nut, slip label, sounds, camera and restore were tested in Play with a mouse.

- Touch (finger circles, tap seat, X button) and gamepad (stick circles, A, B): code paths exist, no device test.
- A second player: the per-bay lock (`Busy` notice) and others seeing the clamp move (server poses every 0.15 s).
- After the last fixes (panel shown even while the scanner screen is flagged open; straight red cable) there was no
  new Play run.
- `StaffService` mechanic auto-complete: bay resets on `Repaired`, not watched in play.
- Found, not mine, not fixed: the service order's task line is always "Replace <wheel> tire"
  (`WorkOrderController.renderTasks`), even for a dead battery.
- Steps 02-05, polarity / torque, stock commit in the new Step 04, BatterySignal: next, after the owner reviews Step 01.

Backups of every script touched: `ServerStorage.ScriptBackups.2026-11-30_BeforeBatteryGame`.
