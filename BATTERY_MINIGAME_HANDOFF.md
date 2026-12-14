# Battery replacement: interactive steps (handoff)

Gameplay place 82609083848662. Started 2026-11-30 (Aizu + Claude). Not published.

The battery job still has the same five steps, the same server step counter (`ProcedureStep`), the same stock,
work order and scanner check. What changes is how a step is done: a step with a `Game` field in
`ProcedureShared.PROCEDURES.DeadBattery.Steps` becomes a small hands-on game instead of a Hold E. Steps without
one keep the old Hold E. The plan agreed with the owner: get Step 01 right first, use it as the quality bar, then
do Steps 02-05, then join them up, then add BatterySignal.

## 2026-12-14: replaced by charging (overhaul 2b)

The dead-battery job is now a **charge**, not a replacement (roro's overhaul list, owner picked "clamp, charge,
unclamp"). The five replacement steps below are kept, switched off, as `ProcedureShared.REPLACE_PROCEDURE`; to go back,
point `PROCEDURES.DeadBattery` at it. Their handlers and controllers are untouched.

| Step | Text | Game |
|---|---|---|
| 1 | Clamp the charger on | `ChargeOn`: drag the red lead onto + first, then black onto -, then click the switch. Wrong post / wrong order refused. Winning starts the charge and ends the step. |
| 2 | Unclamp the charger | `ChargeOff`: refused (notice with the %) until the charger reads FULL. Then click black - off, then red + off. Then the normal finish: 12.6 V, Electrical OK, `Repaired`. |

- No stock used (`Part` removed). The battery voltage climbs from its dead value to 12.6 while charging.
- Charge time `ProcedureShared.BATTERY.CHARGE.SECONDS` = 45; the player can walk away. All tunables in
  `BATTERY.CHARGE` (spot on the tray, snap radius, lead rise, readout text). Text in `GAME_COPY.ChargeOn/ChargeOff`
  and `RepairShared.COPY.Notices` (Charger*).
- Instances: `ServerStorage.RepairTemplates.BatteryCharger` (Body + Readout SurfaceGui, Switch, PosLead/NegLead on
  `*LeadJoint` welds with a `Home` attribute, Beam cables, sounds). Cloned into the bay at step 1, destroyed by
  `BatteryBayService.Reset`.
- Code: `BatteryBayService` (`chargeHandlers`, `playCharge`, `startCharging`, `clearCharger`), new client
  `ShopClient.BatteryChargeController` (game `RepairShared.GAMES.BATTERY_CHARGE`), config
  `ShopClientConfig.BATTERY_CHARGE`. `BatterySignal` anomaly now fires at steps 1-2.
- Backups: `ServerStorage.ScriptBackups.2026-12-14_BeforeBatteryCharge`.
- Tested (solo Studio Play, test car, mouse): black first refused, red on + clamps with its cable, black on -,
  switch -> CHARGING, readout 1% .. FULL in about 40-45 s, voltage 10.9 -> 12.6, one win; unclamp: red first refused,
  black then red -> CHARGER OFF, one win; camera, FOV, prompts and HUD restored; no errors. Charger moved to the right
  of the battery and checked by screenshot.
- Full shift tested later the same day (3 cars, see PROGRESS): ProcedureService runs both steps, "Still charging: N%"
  shows on an early E, finish to Repaired 12.6 V and the charger is removed.
- **Charger model (2026-12-14, later):** the Part-built charger was replaced with a Sketchfab model (Henry Vu, CC BY,
  see CREDITS.md; asset 126633735873780).
  - Visible parts: `Shell*` MeshParts welded to the logic `Body`. The Body is now invisible and the size of the box,
    0.85 x 0.557 x 0.563. `CHARGE.REST_HEIGHT` is 0.28 (half its height).
  - `Switch` is a small red part over the mesh's ON rocker. The readout `Display` SurfaceGui sits on a new `Screen`
    part over the analog meter.
  - `PosLead` and `NegLead` are the clamp MeshParts. Their joint's **C1** holds the clamp rotation, a 25° nose-down
    tilt and the jaw-tip offset (tip lands 0.25 below the joint point, about on the post). No code reads C1, and C0 is
    still the code's.
  - Backup of the old model: `ServerStorage.TemplateBackups.2026-12-14_BeforeChargerMesh`; ProcedureShared backup in
    `ScriptBackups.2026-12-14_BeforeChargerMesh`.
  - Tested in a real shift (Saloon): clamps on, switch, 1% .. FULL on the meter, unclamp, Repaired.
  - After that test the clamps were made 1.5x bigger. That size was checked only in an Edit preview, not in Play.
- Not tested: touch, gamepad, phone framing, a second player, sounds by ear.

## Status (old replacement steps, now switched off)

| Step | Text | State |
|---|---|---|
| 01 | Disconnect the negative terminal | **Interactive, tuned once, tested solo** (wrench on nut, ratchet 3 turns anticlockwise, stuck start, drag clamp off) |
| 02 | Disconnect the positive terminal | **Interactive, tested solo** (drag red cover off, ratchet strokes between two stops, drag clamp off) |
| 03 | Lift out the dead battery | **Interactive, tested solo** (carry along a line, bubble level, knock, set down on a mat) |
| 04 | Fit a new battery from the rack | **Interactive, tuned once, tested solo** (new battery from stock hangs over the bay, drag its shadow onto the outline, Q / E turn so red + meets red +, let go near it and it drops in; stock taken once when it is set in) |
| 05 | Reconnect and tighten the terminals | **Interactive, tested solo** (drag + clamp onto its post, torque it into the green, then -; wrong post / wrong order refused; over-tight backs off) |

## How it fits together

- **Physical battery.** The cars had an empty engine bay, so there is now a battery assembly:
  `ServerStorage.RepairTemplates.BatteryBay` (tray + bracket, `Battery` model with case/lid/label/posts, `NegClamp`
  / `PosClamp` with `*Ear`, `*Boot`, `*Nut`, red `PosCover`, `GroundBolt`, `FuseBox`, Beam cables `NegCable` /
  `PosCable`, attachments `Work`, `CameraNeg`, `NegRest`, `PosRest`, `PosCoverRest`, sounds `SlipSound`, `OffSound`,
  `LooseSound`). Movable bits hang on `Weld`s (`NegClampJoint`, `NegNutJoint`, `PosClampJoint`, `PosNutJoint`,
  `PosCoverJoint`, `CaseJoint`) so the server moves them by `C0` and every player sees it.
- **Where it goes:** attachment `Root.BatteryMount` in each car template; shifts spawn the `*Physics` copies, so
  set both. A car without a mount keeps the old Hold E for every step.
  - `Saloon` / `SaloonPhysics`: (-1.8, 0.55, -7.7), fits under the closed hood.
  - `Roadster` / `RoadsterPhysics`: (-2.0, 0.78, -6.6), front-left on the black panel beside the engine.
    Attributes `StowWhenClosed = true` (the bonnet is too low there, so `BatteryBayService` removes the bay 1 s,
    `BATTERY.STOW_DELAY`, after `Repaired` or `Leaving`) and `RestLift = 0.3` (raises the tray's clamp/cover rest
    points so loose clamps sit on the cover).
  - `Estate` / `EstatePhysics` (2026-12-03): (-1.85, 0, -7.1) in Root space, tray 2.2 above the ground, same side as
    the Saloon; the fuse box sits on the left wall ledge. The earlier "no engine bay" note was wrong: `Body.Hood` is a
    normal front bonnet over a basin ~4.8 wide (floor at local Y 0.9-1.3). Closed-hood clearance 0.48; no stow needed.
  - `Sedan`: not spawned, no hood.
  - Placing a mount: check it in Edit with a preview copy, hood open (hinge `Body.Hood.Hinge`, `OpenAngle` about
    X) and closed, and from the bay's own camera attachments (`Tray.CameraNeg/Pos/Lift/Fit/Connect`). Box overlap
    and raycasts don't work on these single-mesh bodies.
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
- **One run (2026-12-02):** one press of the engine prompt plays all five steps back to back.
  - Server: `ProcedureService.playStep` starts a step; when it is won and advanced, `continueRun` starts the next one
    after `RepairConfig.PROCEDURE_RUN_DELAY` (1.1 s) for the same player. It does not continue if a DuringRepair
    anomaly fired on that advance (`quiet[car]`), the player walked out of reach, already has another repair
    session, the order closed, or the next step can't start (e.g. no battery in stock). Then
    `RepairService.EndRun(player)` tells the client the run is over. The player can stop with Backspace at any
    time; pressing the prompt again resumes from the current step and runs on from there.
  - `RepairService.MarkRun` flags a session that has a next step; its won stop then carries `run = true`
    (third argument of `RepairStop`). `RepairShared.RUN_END_ID` (0) is the "run over" stop.
  - Client: `RepairController` holds the finished shot on a won `run` stop (camera stays where the step left it,
    HUD screens and prompts stay hidden, at most `ShopClientConfig.RUN_HOLD_SECONDS` 4 s), then hands that camera to
    the next step (`setup.handoff` / `handoffFov`), so each step's camera glides from the last one instead of
    snapping to the player and back.
  - Handover: each controller's `Stop(won, done)` calls `done(lastFrame, lastFov)` only after it has fully cleaned
    up (Fit / Connect lower the battery or clamp first). `RepairController` starts the hold in that callback, and
    finishes a still-winding-down step (`winding`) before the next one starts.
- **Clear of the panel (2026-12-02):** `BatteryGameKit.ClearOfPanel(frame, fov, parts, panel, settings, dt, frozen)`
  slides each step's camera sideways so the listed parts sit right of `ProcedureUI.Panel`
  (`ShopClientConfig.PANEL_CLEAR`). If the parts are wider than the free space, it centres them between the panel
  and the screen edge. `frozen` (a part is held) keeps the current slide, so a drag never moves the view under
  the pointer. The slide is one shared value in the kit: `Kit.TakeHandoff(setup.handoff)` removes it from the
  handed-over frame, and a start with no handoff resets it to 0. Step 02's PULL UP bar is placed beside the
  screen bounds of the part being lifted (`Kit.ScreenBounds`, `BATTERY_GAME.LIFT_BAR_GAP`).
- **BatterySignal in the game (2026-12-02):** the Director's existing `BatterySignal` anomaly stays the only
  battery anomaly. Its `Run` stamps `BatterySignalUntil` (`ProcedureShared.BATTERY.SIGNAL`, server time) on the
  car for its `Duration` (40 s), and `Cleanup` clears it. `InRun = true` keeps the one-press run going when it
  fires.
  - `ShopClient.BatterySignalFx` (`Watch(car, bay)` / `Stop()` / `Jitter()`) is driven by `RepairController`.
    While the time is in the future it sparks the disconnected clamps (`RepairAssets.SignalArc`), plays
    `RepairAssets.SignalHum` at the tray, and gives a needle offset that Step 05 adds to the drawn needle only.
  - Nothing here touches progress, validation or the server's settle check. Tunables:
    `ShopClientConfig.BATTERY_SIGNAL`.
  - Testing: Studio has no natural way to force the roll. Use a test script that sets
    `Director.Context = { Car = car, Spec = { Anomalous = true, Fault = "DeadBattery" } }` and calls
    `Director.Force("BatterySignal", "Scanner", context)`. The `Check` needs step 3-5.

## Real models (2026-11-30)

The bay now uses free Creator Store models. Details, audit and credits: [BATTERY_ASSET_REVIEW.md](BATTERY_ASSET_REVIEW.md).

- **Battery:** `Battery.Body` is the "MAX POWER" mesh, welded to the now-invisible `Battery.Case`. `CaseJoint` still
  moves the whole battery.
- **Nuts:** `NegNut` / `PosNut` are invisible pose drivers. The visible hex nuts are `NegNutHex` / `PosNutHex`, welded
  to them; `ProcedureShared.BATTERY.NUT_LOOK` names them, and the glow uses them.
- **Wrench:** the battery game uses `RepairAssets.BatteryWrench` (`ShopClientConfig.BATTERY_GAME.WRENCH_ASSET`), a ring
  spanner. Its invisible `Socket` PrimaryPart sits at the ring centre (+`SOCKET_UP`), local X is the nut axis, and the
  handle runs along +Z.
- **Positions:** mesh posts are at (±0.51, 0.80, -0.165). Clamps, ears, boots, the red cover and the two camera
  attachments were moved onto them.
- **If you swap the battery mesh,** move those parts and recompute the clamp and cover weld `C0`s.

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

## Step 02 as built (2026-11-30)

Same controller and rules as Step 01 (`PosTerminal` in `BatteryBayService.handlers`), plus two things:

1. **Cover:** stage `Cover` first. Hold on the red `PosCover` and drag up (or stick up): it flips open on its hinge
   (`ProcedureShared.CoverPose`, `COVER_HINGE` / `COVER_TILT` 72 / `COVER_RAISE`); let go early and it drops back. At the
   top it pops off with `Tray.CoverSound` and settles on `PosCoverRest` (server attributes `PosCoverLift`, `PosCoverOff`;
   server rate-limits like the clamp lift).
2. **Ratchet strokes in a tight spot:** the wrench can only swing inside a 120 deg arc (`ShopClientConfig.BATTERY_GAME
   .STROKES.PosTerminal` Center -60 / Span 120, screen degrees). Two red marks on the dial show the ends
   (`Dial.StopLow` / `StopHigh`, the one you are pressed against lights up); hitting an end clunks (`StopSound`) and
   rumbles. Pushing past an end does nothing, so it is stroke to the stop, swing back (ratchet clicks), repeat.
   Stuck start, slip, ticks are the same as Step 01. Camera = `Tray.CameraPos`.
3. Clamp lift as Step 01; it settles on `PosRest`. Notice "Positive terminal off." (`RepairShared` `PosTerminalOff`).

Progress panel: cover 0-12%, turns 12-65%, lift 70-100% of the step.

### Clear feedback and exits (2026-12-03, Steps 01-02)

The dial word and the panel hint now follow the real state (`BatteryGameController.renderDial` / `hintFor`, copy in
`ProcedureShared.GAME_COPY.NegTerminal` / `PosTerminal`):

| State | Dial word | Panel hint |
|---|---|---|
| Wrench not seated | CLICK NUT / TAP NUT / PRESS A | "Click the red + terminal nut to seat the wrench." |
| First 0.9 rad | STUCK | "Turn anticlockwise to the red stop. Too fast slips." |
| Pressed on the forward stop (`STROKES.PosTerminal.ForwardStop` "Low") | STOP REACHED | "Stop reached. Swing back clockwise; the ratchet keeps your turns." |
| Swung back 8 deg or more from it (`STROKE_TURN_DEGREES`) | RATCHET RETURN | "Ratchet return. Now turn anticlockwise to the stop again." |
| Turning forward | LOOSENING | as the first Loosen hint |
| Slip, during the 0.6 s pause | SLIPPED (red), direction label "RESEAT IN 0.6s" counting down | "Slipped. Your turns are kept. Wait, then click the nut to reseat the wrench." |
| After the pause, until reseated | CLICK NUT (red) | same slip hint |
| Nut loose | dial hidden | "Nut loose. Hold the mouse on the clamp and drag it up off the post." |

- Stop and return are judged by distance, not speed, so a slow swing still counts. They win over STUCK on the dial.
- `Dial.State` has a dark `Outline` UIStroke so the red words read over the red terminal.
- Exits: Backspace, pad B, the X button, walking off (server distance watch), death and run end all go through
  `RepairController` cancel/stop → the controller's `Stop`. `Stop` is idempotent (`view` cleared first).
  - It restores screens, prompts, camera type / CFrame / FOV, mouse icon and MouseBehavior first, then removes the
    wrench, glows and lamp.
  - The server keeps the bay attributes, so pressing E again resumes at the same stage. An unused nut glow is
    switched off instead of outlining the camera's contents.
- The "whole car highlighted, car can't be used" report was the tyre job: see PROGRESS.md 2026-12-03 and
  `ObjectiveState.wheel()`.

## Step 03 as built (2026-12-01)

Own game: `RepairShared.GAMES.BATTERY_LIFT`, client `ShopClient.BatteryLiftController`, server handler `LiftOut` in
`BatteryBayService`. Helpers shared with the terminal game live in `ShopClient.BatteryGameKit`.

1. Press E at the hood: camera `Tray.CameraLift` moved 20% of the way toward `Tray.CameraLiftFocus` (sideways only, so
   it stays above the wing), FOV 42. Its aim follows the battery's place on the line 55% (`CAMERA_TRACK`), so it looks
   up as the battery rises and down to the mat as it comes down. Dotted line (`ProcedureUI.Game.Guide`, 18 dots, 13 px
   near to 8 px far, dark outline) from the battery to a green mat (`RepairAssets.BatteryDropMark`, local copy) on the
   floor, plus a fading trail of 6 dots behind it (`Game.Trail`). Bubble level (`Game.Level`, drawn 1.45x) above the
   battery, kept on screen (`LEVEL_EDGE`).
2. Hold on the battery and drag along the line. Path (`ProcedureShared.BATTERY.OUT_PATH`, tray space, offsets from the
   case home): up 0.95, over the wing, out 3.4 studs to the side, down to the floor. The side follows the mount
   (`CaseSide`: left mount goes left). The floor height is a server raycast when the step starts (`CaseFloor`).
   Max speed `OUT_SPEED` 2.4 studs/s, so ~3.5 s at best. The client eases into and out of that speed
   (`CARRY_FOLLOW` 7, `CARRY_EASE` 9) instead of sticking to the pointer.
   While dragging, the grip point is a world point that moves with the camera; only real mouse / finger movement
   moves it. Without this, a still mouse drifted off the line as the camera followed and tilted the battery by itself
   (~17 deg measured). The system cursor hides during a mouse drag and a ring (`Game.Grip`) marks the grip.
3. Off the line tips it (`TILT_PER_PIXEL` 0.25 deg/px, smoothed). Bubble goes to the high side and its colour shifts
   from amber to red from 30% of the limit; the frame's outline follows. Red past 60% of the limit (TILTING). Past the
   limit + 3 (9 deg in the tray, 22 deg once clear) it warns first: TIPPING!, the bubble pulses, the screen edges pulse
   red (`Game.EdgeFlash`), a pad rumbles. Only if it stays past that for `TILT_GRACE_SECONDS` 0.3 does it knock: server
   checks the same 0.3 s from the client's timestamps (`overSince`). Knock: `KnockSound` + `KnockHitSound` (PSE
   9116519635), back 0.7 studs, 0.6 s pause, grab released (KNOCKED), red edge flash, harder camera jolt with a roll.
   Sounds: acid slosh loop (`Game.TiltSound`, PSE 9114190684) louder and higher as it tilts past 30% of the limit;
   scrape (vol 0.55) while it rises in the tray or leans on the lip.
4. Let go: in the tray it sinks back; once clear it stays where it is. Backspace / B / X: stop, it goes back in the tray.
5. At the end: server sets `CaseRemoved`, poses it on the floor (turned 18 deg), `SetDownSound`, notice "Old battery
   out.", step 3 -> 4. The old battery stays on the mat through Step 04 (a separate new battery is fitted) and goes
   back into the bay model's tray only when the car is repaired (`BatteryBayService.Reset`).

Server: attributes `CaseOut` (0-1 along the path), `CaseTilt`, `CaseRemoved`; rate-limited like the clamp lift;
the tilt limit uses the newer of its own and the reported position. Tuning: `ProcedureShared.BATTERY` (OUT_*, TILT_*,
KNOCK_*), `ShopClientConfig.BATTERY_LIFT` (camera, grab radius, search window, level pixels, colours, rumble).

## Step 04 as built (2026-12-01)

Own game: `RepairShared.GAMES.BATTERY_FIT`, client `ShopClient.BatteryFitController`, server handler `FitNew` in
`BatteryBayService`. Step 4 in `ProcedureShared.PROCEDURES.DeadBattery` has `Game = "FitNew"` (still `Part = "Battery"`).

1. Press E at the hood. The server checks the old battery is out (`CaseRemoved`, else notice `TrayBlocked`) and that
   stock has a battery (`EconomyService.StockOf("Battery")`, else notice `NoBattery` and nothing starts). Nothing is
   taken yet.
2. A new battery (`BatteryBay.NewBattery`, a clone of the template's `Battery`, its `CaseJoint` on the tray) hangs
   `FIT_HOVER` 1 stud above the tray, off to the mount side (`FIT_START` (1.6, 0, -0.35), X flipped by `CaseSide`),
   turned 90, 180 or 270 degrees (random). Camera `Tray.CameraFit` -> `Tray.CameraFitFocus`; since the 2026-12-02 tuning it follows the battery and zooms in as
   it nears the tray (see below).
3. In the tray: a ghost outline (`RepairAssets.BatteryFitGhost`: see-through box + SelectionBox + "+" / "-" marks at
   the posts), white when far, amber when turned wrong, green when it fits. A label above the battery says what is
   wrong: TURN IT TO FIT THE TRAY (90 / 270), WRONG WAY ROUND / + goes next to the red cable (180), MOVE IT OVER THE
   TRAY, LINED UP.
4. Controls: hold the mouse anywhere and drag (the battery follows the mouse on the hover plane), Q / E turn it 90
   degrees, let go when green to set it in (also Space / Enter). Touch: drag, `< TURN` / `TURN >` and `SET IN` buttons
   (`ProcedureUI.Game.FitControls`), X stops. Gamepad: left stick moves (camera-relative), LB / RB turn, A sets, B stops.
   Letting go when it is not green just leaves it hanging; Space when not green gives a refusal click and a shake.
5. Server: `NewX`, `NewZ` (tray space, clamped to `FIT_RANGE`, speed `FIT_SPEED` 3.5 studs/s), `NewTurn` (0-3) on the
   bay model, poses `NewBattery` every 0.15 s. `set` is judged on the server's own values
   (`ProcedureShared.FitStatus`, tolerance `FIT_TOLERANCE` + `FIT_SERVER_SLACK`; 0.26 + 0.12 since the tuning).
6. **Stock:** taken exactly once, in `set`, when it is accepted: `EconomyService.TakePart("Battery")` and car attribute
   `PartTaken` = true. If stock ran out meanwhile, notice `NoBattery` and the session ends. `ProcedureService.Advance`
   now skips `TakePart` when the car has `PartTaken`, so the step advance does not take a second one. Cancelling
   (Backspace / walking off) before it is set destroys `NewBattery` and takes nothing.
7. When set: `NewFitted` = true, the battery lowers into the tray over `FIT_LOWER_SECONDS` (client), the server
   poses it home and plays `SetDownSound` when it lands (`FIT_LOWER_SECONDS` x `FIT_LAND_SHARE`), notice "New battery in. Now reconnect the terminals.", step 4 -> 5.
   The old battery stays on the mat. `StepDone` no longer puts the old one back when the new one is fitted.
   `BatteryBayService.Reset` (car repaired) destroys `NewBattery` and puts the old battery model back in the tray.

### Step 04 tuning (2026-12-02)

Asked for: lining up was too strict, the camera too far, the outline hard to see, +/- unclear, too quiet, and the
set-in not satisfying. The drag itself was kept.

- **Strictness** (`ProcedureShared.BATTERY`): `FIT_TOLERANCE` 0.16 -> 0.26. Once green it stays green until
  0.26 + `FIT_HYSTERESIS` 0.06 (no flicker at the edge). Server slack 0.06 -> 0.12.
- **Magnet:** turned the right way and within `FIT_SNAP_RADIUS` 0.5 of the outline, the battery is pulled to the centre
  (`FIT_SNAP_PULL` 6 per second when let go, `FIT_SNAP_PULL_HELD` 1.2 while dragged, so a drag still goes past it).
  Letting go of the mouse inside that radius drops it in by itself as soon as it turns green (`dropWhenReady`);
  turning or grabbing again cancels that. Touch still needs SET IN, gamepad A.
- **Camera** (`ShopClientConfig.BATTERY_FIT`): FOV 48 -> `FAR_FIELD_OF_VIEW` 40 at the start, zooming to
  `NEAR_FIELD_OF_VIEW` 33 over the tray (`FOV_SPEED`); the focus follows the battery (`FOCUS_TRACK` 0.5, the camera
  `CAMERA_TRACK` 0.3, both sideways only) and sits `FOCUS_LIFT` 0.35 higher so the hanging battery is not cut off.
- **Outline** (`RepairAssets.BatteryFitGhost`): Neon box, transparency 0.74 / 0.58 when green, outline 0.03 thick, 8
  corner brackets (`Brackets`, attribute `FitTint`) tinted with the status colour. Far colour is now pale blue
  `8EC5FF` (was off-white, lost against the engine bay) and breathes slowly. The old SurfaceGui `Marks` were removed.
- **Shadow:** `RepairAssets.FitFootprint` (dark plate, tinted edge) on the tray plane under the battery, with its turn,
  plus a thin tinted line `FitDrop` down to it. Hidden once it is set. Over the fender it is hidden by the bodywork.
- **+/-:** round tags `RepairAssets.FitTagPlus` (red) / `FitTagMinus` (dark) above the new battery's posts
  (`PosPost` / `NegPost`) and, fainter, above the outline's posts (attachments `PlusTag` / `MinusTag` on the ghost
  box). Rule on screen: red + on red +. Wording: Reversed detail "Red + must sit on the red + of the outline".
- **Sounds** (all `ProcedureUI.Game`, Pro Sound Effects, free; regions measured with an AudioAnalyzer):
  `FitTurnSound` 9113579462 (Box Slide Cardboard Rub 9, 0-0.38 s) on each turn; `FitReadySound` 9125920864 (seat belt
  latch, 0.3-0.62 s) when it turns green; `FitLandSound` 9113527923 (Body Impact 1, 0.3-0.85 s) on landing;
  `FitLatchSound` 9125920864 (1.02-1.45 s) 0.22 s later; the slosh loop `TiltSound` while it moves, by speed.
- **Set-in:** `FIT_LOWER_SECONDS` 0.4 -> 0.6: lifts 0.06 first, drops (ease in), sinks 0.018 and settles at
  `FIT_LAND_SHARE` 0.8. On landing: thud, camera dip + roll (`LAND_JOLT` / `LAND_ROLL`), dust puff
  (`RepairAssets.FitDust`, built-in smoke texture, 16 particles), big rumble (`RUMBLE.Land`), the FITTED label pops,
  then the latch click.

Tuning: `ProcedureShared.BATTERY` (`NEW_*`, `FIT_*`), words `GAME_COPY.FitNew`, client `ShopClientConfig.BATTERY_FIT`
(camera, ghost colours / transparency, move / turn smoothing, stick speed, `MAX_DRAG_STEP`, keys, rumble).

Also fixed while testing (both controllers): the camera is now placed (and forced to Scriptable) before the mouse is
read each frame. Studio's test tool switches the camera back to Custom between calls, and Roblox's camera then moved
it for one frame, so the mouse was read through the wrong camera (Step 04 drags overshot ~2x; most likely also the
unexplained instant tilt seen in early Step 03 runs). Step 04 also ignores any single-frame drag jump over 0.6 studs.

## Step 05 as built (2026-12-02)

Own game: `RepairShared.GAMES.BATTERY_CONNECT` ("BatteryConnect"), client `ShopClient.BatteryConnectController`,
server handler `Reconnect` in `BatteryBayService`. Step 5 in `ProcedureShared.PROCEDURES.DeadBattery` has
`Game = "Reconnect"`, so the prompt is a press, not Hold E. One session covers the whole step, in this order (real
practice: + on first, - last): **connect +, tighten +, connect -, tighten -**.

1. Press E at the hood. The server refuses if the new battery is not in (`NewFitted`, notice `NoNewBattery`). The
   stage comes from the bay attributes (`<side>Off`, `<side>Loose`), so stopping and pressing E again resumes where it
   was. Camera `Tray.CameraConnect` -> `CameraConnectFocus`, FOV 44.
2. **Connect:** both cable clamps lie on their rests, glowing amber, with + / - tags (the Step 04 tags) on the clamps
   and fainter ones on the battery's posts. Hold the mouse on a clamp and drag it: it rises `HOLD_LIFT` 0.32 and follows
   on that plane (server: `<side>Held`, `<side>HoldX/Z`, speed `HOLD_SPEED` 4, area `HOLD_MIN/MAX`). Near its own post
   (`CONNECT_SNAP` 0.14, server + 0.08) it dips, glows green and says LET GO TO CLAMP IT ON. Let go there: it clamps on
   loose (`ConnectSound`), nut raised one turn (`RUN_DOWN_TURNS`).
   - Over the other post: red glow, WRONG POST; letting go sends it back to its rest (`WrongPostSound`, notice
     `WrongPost`). Reversed polarity is never accepted.
   - The - clamp on its own post before + is tight: amber "+ GOES ON FIRST", sent back (notice `PositiveFirst`).
   - Let go anywhere else: it swings back to its rest. Gamepad: LB / RB pick a clamp, A grabs and drops, stick moves.
3. **Tighten:** camera moves to that post (`Tray.CameraPos` / `CameraNeg`, as Step 01/02). Click the nut to put the
   wrench on, circle clockwise (or scroll down / stick). The dial ring fills as the nut runs down (one turn), then the
   **torque gauge** (`ProcedureUI.Game.Torque`: arc of 25 segments, needle, Nm readout) takes over:
   - Torque rises with each turn past snug and stiffens as it goes (`ProcedureShared.TorqueOf`, `TORQUE_RATE` 0.2,
     `TORQUE_STIFF` 0.55, full gauge = `TORQUE_NM_FULL` 10 Nm). Green zone `TORQUE_LOW` 0.6 - `TORQUE_HIGH` 0.8 (6-8 Nm).
   - A click (torque-wrench style) when the needle enters the green; a metal groan when it passes it.
   - **Stop turning** for `TORQUE_SETTLE` 0.45 s to lock it. The server checks: below green -> STILL LOOSE, keep
     going; in green -> tight (`TightSound`); above -> TOO TIGHT (`StrainSound`, notice `OverTight`), turn back
     anticlockwise into the green and stop again. Nothing is lost by a mistake; there is no fail.
   - Too fast still slips the wrench (`SLIP_SPEED`, as Step 01); the torque so far is kept.
4. When + is tight its red cover drops back on by itself (`CoverOff` false, `CoverSound`). When - is tight: notice
   `TerminalsOn`, the session wins, `ProcedureService.Advance` finishes the procedure (`Repaired`, 12.6 V, bay reset).
5. Stopping (Backspace / B / X / walking off) drops a held clamp back to its rest; connected and tightened sides stay.

Tuning: `ProcedureShared.BATTERY` (`HOLD_*`, `CONNECT_*`, `RUN_DOWN_TURNS`, `TORQUE_*`), words
`GAME_COPY.Reconnect`, client `ShopClientConfig.BATTERY_CONNECT` (camera, drag, gauge position, colours, rumble).
Sounds (Pro Sound Effects, regions measured with an AudioAnalyzer): on the tray `ConnectSound` 9113756805 (Chain Hit
Metal 11), `WrongPostSound` 9116768135 (Metal Pole Impact With Wrench 4, 0.05-0.7 s), `TightSound` 9125920864 (seat
belt latch, 1.02-1.45 s), `StrainSound` 9114882891 (Iron Door Movements 2, 0.28-1.2 s); in `ProcedureUI.Game`
`TorqueClickSound` and `TorqueStrainSound` (same clips). No spark sound: no free Creator Store spark with a clear
source was found, so wrong polarity is a metal clang plus red feedback.

## Tested (solo Studio Play, natural shift: forced Saloon + DeadBattery for the test only, restored after)

- Full Step 01 with real mouse input: seat, ~3.5 circles, loosened, drag up, terminal off, `ProcedureStep` 1 -> 2,
  prompt switched to "Disconnect the positive terminal", panel 20%, camera / FOV / mouse / HUD / character restored.
- Slip: fast scroll -> notice, back to CONNECTED, progress kept (12.42 of 18.85 rad).
- Stop + resume: Backspace kept 12.42, pressing E again resumed there and finished.
- Partial lift drag fell back to 0 after letting go; full drag finished it; clamp exactly on `NegRest` on the server.
- Dial now centred on the nut (it was 58 px high first: the ScreenGui's AbsolutePosition is -58 under DeviceSafeInsets).
- No errors in the output.

## Not tested / open

- Step 02 tested solo Play with mouse (Step 01 run first, both in one shift): cover flipped open and popped off onto
  `PosCoverRest`, seat, two 120 deg strokes = 2.89 rad (overshoot past the stops added nothing, stop clunk and ratchet
  clicks played), finished, clamp on `PosRest`, `ProcedureStep` 2 -> 3, prompt "Lift out the dead battery" back to
  Hold E, HUD / prompts / FOV restored, no errors. Not tested: stick strokes against the stops, touch, a slip on the
  + side, stopping during the cover drag, two players. Shortened Step 02 hint after the run (not re-seen).
- Cosmetic: the red `PosCable` now sags like the black one (CurveSize 0.25 / -0.15). Not re-judged once the clamp is off.

- After the tuning: rumble on a real pad, touch swings, the lowered wrench-loop threshold (0.35 rad/s, changed after
  the last run). Ratchet, stuck nut, slip label, sounds, camera and restore were tested in Play with a mouse.

- Touch (finger circles, tap seat, X button) and gamepad (stick circles, A, B): code paths exist, no device test.
- A second player: the per-bay lock (`Busy` notice) and others seeing the clamp move (server poses every 0.15 s).
- After the last fixes (panel shown even while the scanner screen is flagged open; straight red cable) there was no
  new Play run.
- `StaffService` mechanic auto-complete: bay resets on `Repaired`, not watched in play.
- Found, not mine, not fixed: the service order's task line is always "Replace <wheel> tire"
  (`WorkOrderController.renderTasks`), even for a dead battery.
- Step 03 (2026-12-01): tested solo with mouse in a full shift (01-02 played, 03 carried with a knock, 04-05 Hold E,
  stock 2 -> 1 once, `Repaired`, no errors) and on a test car (set down flat on the floor, tray knock, 23 deg held
  without a knock, Backspace halfway restores everything). Not tested: gamepad stick carry, touch drag, phone framing,
  two players watching the pose (server poses every 0.15 s), a car parked against a wall or next to another car (the
  mat could land in it), other cars (no mount yet).
- Step 03 tuning (2026-12-01, test car, solo mouse): two full carries won with no knock (tilt peaked 8 deg, and 22
  deg once at the turn down, under the 25 deg knock line); mouse held still for 2 s mid-carry: tilt stayed at 8.2 deg
  (no drift); a short overshoot (15 deg for just under 0.3 s) did not knock; a held one knocked once (screenshot: red
  edges, KNOCKED, red bubble); Backspace mid-drag restored camera Custom / FOV 70 / cursor / HUD; new sounds load; no
  errors. In two early runs (before the grip-point change) a grab showed a huge tilt at once and knocked; the cause
  was not found and it did not happen in the later runs. Not tested: gamepad, touch (the finger and the grip ring part
  as the camera moves), phone framing of the closer camera, a real full shift after the tuning.
- Step 04 (2026-12-01, solo, mouse + keyboard):
  - Test car: turn with E, drag over the tray, letting go / Space while it is the wrong way round is refused (stock 2,
    nothing taken); turned right -> green -> let go -> lowered into the tray exactly (offset 0, yaw 0), stock 2 -> 1.
    Pressing again after it is fitted finishes without taking stock. Backspace halfway removes the new battery and
    takes nothing. With stock drained to 0 the step does not start ("The rack has no battery..." shown), and starts
    again after refilling. Through the real `ProcedureService.Advance`: stock stayed 1 (no second take), step 4 -> 5.
  - Natural shift (forced Saloon + DeadBattery, restored after; Steps 01-03 skipped by a test script that set the bay
    to "old battery out" after the scan): the prompt became "Fit a new battery from the rack" as a press, the game
    started from it, fitted (screenshots: hanging start, lined up green, fitted), Step 05 Hold E -> `Repaired`, 12.6 V,
    Electrical OK, `NewBattery` removed and the bay reset, stock 2 -> 1 once over the whole job. No errors.
  - Not tested: touch buttons, gamepad, phone framing, a second player watching, other cars (no mount), the "+" / "-"
    marks on the ghost in game (fixed after the last run and checked from above in Edit only), Step 03 after the
    camera-order fix (not replayed).
- Step 04 tuning (2026-12-02, test car, solo mouse + keyboard): E to the wrong way round + Space refused (WRONG WAY
  ROUND, red + tags on opposite ends, screenshot); dragged in and held: the magnet pulled it to LINED UP; dragged past
  and let go 0.33 studs off (outside green): it pulled in and set itself 0.23 s later; landing logged frame by frame
  (drop, 0.017 sink, settle, land sound on contact, camera dip 0.035 then back, latch 0.24 s later), set exactly at
  home; ghost, tags, shadow, dust and camera cleaned up; stock 2 -> 1 -> 0 over two separate jobs (one each), no
  errors. Not tested: touch, gamepad, phone framing, a second player, a full shift after the tuning, the sounds by ear.
- Step 05 (2026-12-02, test car with `Fault` DeadBattery and step 5, solo mouse): - clamp onto its post first ->
  "+ GOES ON FIRST", sent back; + clamp onto + -> clamped loose, camera to the + nut; 1.7 clockwise turns -> 6.7 Nm IN
  RANGE, stopped -> tight, red cover back on, camera back for -; - clamp onto + post -> WRONG POST, sent back, + stayed
  tight; - onto - -> clamped; turned to 8.5 Nm -> TOO TIGHT, stopping did not lock it; a quarter turn back -> locked at
  7.1 Nm. Second run: Backspace after + clamped, pressing again resumed at "tighten +", then the full step through the
  real `ProcedureService.Advance`: `Repaired`, 12.6 V, step 6, bay reset, new battery cleared, one win. Both clamps end
  exactly at home, camera / FOV / HUD restored, no errors. Screenshots: start, wrong order, near post, wrench on, too
  tight, in range. Not tested: touch, gamepad, phone, a second player watching (server poses every 0.15 s), a full
  shift from the counter, the sounds by ear.
- Step 05 drag (fixed 2026-12-02): the held clamp used to run ahead of the pointer (summed moves on the raised hold
  plane). Now `stepHold` puts it each frame where the pointer aims on the clamp's clamped-on height (`holdPlane` =
  `clampHome.Y`), and `holdPose` lifts it toward the camera so it is drawn under the cursor. Tested with a mouse:
  cursor, clamp and post on the same pixel -> clamps on; - first still refused. Touch: the finger now covers the
  clamp; if that reads badly on a phone, aim a little above the finger for touch only.
- Overlay style tuned over the real bay on 2026-12-02 (see PROGRESS.md and UI_DESIGN_SYSTEM.md).
- One run (2026-12-02, solo Studio Play, test car with a real work order through the real prompt and
  `ProcedureService`; each step won by a test hook that set the step's done state and finished the session the way
  its handler does, 2.5 s per step): steps 1-5 ran from one press, next step 1.1 s after each win, step 6,
  `Repaired`, 12.6 V, order Repaired, prompt off. Camera never moved more than 1 stud in a frame and never went
  back to the player between steps. A forced DuringRepair anomaly after step 1 ended the run and gave the normal
  camera back; Backspace in step 1 stopped it with no next step. Not tested: the five games played by hand in one
  run, how the 1.1 s hold looks and feels (Studio drew no 3D), a real shift from the counter, no-stock at step 4,
  phone, gamepad, a second player.
- Real shift by hand (2026-12-02): Steps 01-04 played by hand in one run, plus Step 05 by hand in a second real
  shift (both clamps on, 7.0 / 7.3 Nm, Repaired 12.6 V, normal camera back). Scripted full run, anomaly stop and
  Backspace stop re-checked after the handover fix and the panel slide. Panel overlaps (Steps 02-04) fixed and
  screenshot-checked. Still open: phone sizes, gamepad, touch, a second player, no stock at step 4.
- BatterySignal in the game (2026-12-02): forced through the Director at the Step 03 advance. The run kept going,
  loose clamps sparked (6 zaps in 8 s), the hum played, and after 40 s the attribute cleared and the hum stopped.
  Step 05's needle flickered while the readout and the real torque stayed put, and + still settled normally at
  7.2 Nm. Only loose clamps spark, and everything is removed at run end. Not seen on screen (Studio drew no 3D),
  not heard by ear, Headlights variant not tried in the game, no natural roll in a real shift.
- BatteryMount (2026-12-02): the Roadster ran through all five steps with every step screenshot-checked. The +
  clamp was dragged from its lifted rest by mouse, and the bay was stowed 1.02 s after Repaired. The Saloon is
  unchanged. The Estate stays Hold E. Not tested: the real hood-close moment, a customer leaving mid-job, a
  natural Roadster shift.
- Estate mount (2026-12-03): EstatePhysics played in Studio with every step camera screenshot-checked. Steps 01, 02,
  04 and 05 by hand, Step 03 lifted out by hand (clears the bay, level) and the carry finished by the test hook;
  Repaired 12.6 V. Hood shut over the new battery shows nothing through it. All six spawnable templates now pick the
  five hands-on steps (checked with the `ProcedureService` rule); per-car table in PROGRESS.md 2026-12-03.
  Not tested: the base `Estate` copy in play (only arrives with a flat tyre), a natural Estate battery shift, phone.
- Softlock fix (2026-12-03, see "Clear feedback and exits" above and PROGRESS.md):
  - Tested: Step 02 by hand through stops, return, slip and reseat to clamp-off. Backspace in Steps 02-03,
    walk-away and death restore everything. Full job to Verified.
  - Not tested: touch / gamepad strokes and slips, a real fast mouse slip (MCP mouse is smoothed), phone, two
    players.

Backups of every script touched: `ServerStorage.ScriptBackups.2026-11-30_BeforeBatteryGame`, `2026-11-30_BeforeStep01Tune`,
`2026-11-30_BeforeStep02` (also holds the bay template and `ProcedureUI.Game` as they were), `2026-12-01_BeforeStep03`,
`2026-12-01_BeforeStep03Tune` (scripts, `ProcedureUI.Game`, bay `Tray`), `2026-12-02_BeforeStep05` (bay service, procedure service, both shared modules, client config, `RepairController`,
`ProcedureUI`, bay template), `2026-12-02_BeforeStep04Tune` (bay service, fit controller, both shared configs, ghost, bay template),
`2026-12-02_BeforeStyleScene` (fit / connect controllers, client config, `ProcedureShared`, `ProcedureUI`),
`2026-12-02_BeforeDragFix` (connect controller, client config),
`2026-12-02_BeforeJoinSteps` (RepairController, the four battery controllers, client config, ProcedureService,
RepairService, RepairConfig),
`2026-12-02_BeforeOverlapFix` (BatteryGameKit, the four battery controllers, client config, `ProcedureUI`),
`2026-12-02_BeforeBatterySignal` (AnomalyCatalog, ProcedureService, ProcedureShared, RepairController, connect
controller, client config), `2026-12-02_BeforeBatteryMount` (BatteryBayService, ProcedureShared),
`2026-12-03_BeforeSoftlockFix` (ProcedureShared, BatteryGameController, ShopClientConfig, ObjectiveState,
ShiftController, ObjectiveHighlight),
`2026-12-01_BeforeStep04` (bay service,
procedure service, both shared modules, client config, `RepairController`, `ProcedureUI.Game`, bay `Tray`).
