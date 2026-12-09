# First-person camera (Gameplay place, 2026-12-03)

The Gameplay place is now played in first person. The camera sits at the eye height of each player's own avatar, with a
little head bob. Roblox's own camera still handles mouse, touch and gamepad look. The Lobby place is unchanged.

Backup of everything touched: `ServerStorage.ScriptBackups.2026-12-03_BeforeFirstPerson` (ShopClientConfig,
ShopClient, BuildModeController, and the old StarterPlayer camera settings).

## Audit: what existed before

- **No camera manager.**
  - `StarterPlayer` was Classic third person, zoom 0.5–128.
  - Nothing set `CameraMode` or `Humanoid.CameraOffset`, and there was no forked PlayerModule.
- **Interaction cameras take the camera and give it back.** Each saves `CameraType`, switches to Scriptable,
  then restores it:
  - BatteryGame, BatteryLift, BatteryFit, BatteryConnect;
  - Repair, RepairWheel, Laptop, CCTV;
  - Arrival intro, Horror face scare, Cleaning.
- **Restoring other state.**
  - Battery and wheel games also save and restore FOV, `MouseIconEnabled` and body `LocalTransparencyModifier`.
  - BatteryGame saves and restores `MouseBehavior`.
- **Cursor in menus.**
  - Most menus already have a `Modal` button, which frees the cursor in first person.
  - Those menus: pause, briefing, dialogue choices, work order, shift report, laptop shop, restock, build mode exit,
    case file.
- **Camera-relative effects** (camera shake, jumpscare follow, flashlight) bind after the camera step. They work on top
  of any camera.
- **Build mode** places furniture with the free mouse from a third-person view.

## What was added

- **`ShopClient.FirstPersonCameraController`** (new ModuleScript, started first in `ShopClient` with `task.spawn`).
  - This is the only first-person camera code.
  - It doesn't move the camera itself. Each frame it sets only `Humanoid.CameraOffset`, from one `BindToRenderStep`
    at `RenderPriority.Camera - 1`, so Roblox's camera reads it the same frame.
- **`ShopClientConfig.FIRST_PERSON`** holds every number; nothing is tuned inside the script.
- **`StarterPlayer.CameraMode = LockFirstPerson`**, set in Studio so the first frame after spawning is already first
  person. The controller sets the player's mode too (and Classic if `ENABLED = false`).
- **`StarterGui.FirstPersonUI`** (new ScreenGui, ResetOnSpawn off) with an invisible `Modal` TextButton `Cursor`.
  Holding Left/Right Alt (`CURSOR_KEYS`) shows it and frees the PC cursor, for clicking HUD buttons such as Build or
  the tool slots.
- **`BuildModeController`**: `enter`/`exit` call `FirstPersonCameraController.Hold("Build", true/false)`. While any hold
  is on, the player gets Classic third person at zoom 10–40 (`RELEASE_MIN_ZOOM` / `RELEASE_MAX_ZOOM`). First person
  comes back when the hold ends.
- **Jump is disabled** (`DISABLE_JUMP`): `Humanoid:SetStateEnabled(Jumping, false)` on the client for each character.
  This also hides the phone jump button.

## Eye height

1. **Rest-pose head.** On spawn, and whenever the rig changes, the controller walks the joints from `Head` up to
   `HumanoidRootPart`, using the rest pose with no animation.
   - It handles both `Motor6D` (`C0 * C1:Inverse()`) and `AnimationConstraint` (`Attachment0.CFrame *
     Attachment1.CFrame:Inverse()`).
   - The test avatar uses AnimationConstraints, so both are needed.
2. **Eye point.** It is the head centre plus `EYE_HEIGHT_ADJUSTMENT` (0.12) × the head's height, and `EYE_FORWARD`
   (0) studs forward.
3. **No head.** The fallback is `FALLBACK_EYE_HEIGHT` (1.5) × half the root height.
4. **Height above the feet.** The target is stored as the eye's height above the feet: root half-height + `HipHeight`,
   or root height × `R6_LEG_RATIO` for R6.
5. **Smoothing.** That height moves toward the target with `1 - exp(-CAMERA_HEIGHT_SMOOTHING * dt)`, which doesn't
   depend on frame rate.
6. **Offset.** Each frame `CameraOffset.Y` = smoothed height − current feet depth − Roblox's own head offset.
   - Roblox's head offset is 1.5 + (root height / 2 − 1) for R15 with scaling, 2 for R15 without, 1.5 for R6. Its
     constants are in config.
   - Smoothing above the feet, not in root space, matters because a scale change moves the root and Roblox's offset
     instantly. Without it the camera would snap.
7. **When it recalculates.** Only when something changes:
   - `Head` / root `Size`, `HipHeight`, `RigType`, `AutomaticScalingEnabled`;
   - each chain joint's `C0`/`C1`/`Part0`/`Part1` or attachment `CFrame`;
   - a Motor6D, AnimationConstraint, `Head` or root being added or removed.
8. **Never changed:** pitch and rotation. Mouse look stays instant.
9. **Limit:** the offset is clamped to ±`MAX_EYE_OFFSET` (8).

## Motion (only while live)

- **When it runs.** "Live" means:
  - no hold;
  - `CameraType == Custom`;
  - `CameraSubject` is the player's Humanoid;
  - Health > 0.
- **When it stops.** In any other state (battery/wheel/laptop/CCTV/cleaning close-ups, build mode, dead), bob,
  breathing and the landing dip reset to zero.
- **Walking.**
  - Vertical bob `sin(2φ)` at `WALK_BOB_AMPLITUDE` 0.05.
  - Sideways sway `sin(φ)` at `WALK_SWAY_AMPLITUDE` 0.025.
  - Frequency `WALK_BOB_FREQUENCY` 1.9 × speed / 16 (at least `MIN_BOB_RATE`).
  - It only bobs on the floor, with `MoveDirection` held, not sitting or PlatformStand. A moving platform alone doesn't
    bob the view.
- **Running.** Above walk speed it blends toward `RUN_*` (0.08 / 0.035 / 2.5 Hz), full at `RUN_SPEED` 21 (item speed
  boosts).
- **Fade.** Intensity blends in and out with `BOB_RESPONSE` 7, so stopping doesn't cut the bob.
- **Idle breathing.** `IDLE_BREATHING_AMPLITUDE` 0.012 at 0.22 Hz, fading out while walking.
- **Landing.**
  - Falls faster than `LANDING_MIN_SPEED` 12 dip the view by up to `LANDING_DIP` 0.22, full at 45 studs/s.
  - It eases in (`LANDING_RESPONSE` 30) and recovers with `LANDING_RECOVER` 9.
- **Switches.** Each effect has its own switch: `ENABLE_HEAD_BOB`, `ENABLE_IDLE_BREATHING`, `ENABLE_LANDING_DIP`.
- **Who sees it.** All of this is local. `CameraOffset` set on the client doesn't replicate, so there is no network
  traffic.

## Hand-off to other cameras

- **The rule.** Any system that wants its own shot sets `CameraType = Scriptable` and restores what it saved.
  - First person never fights a Scriptable camera: Roblox ignores `CameraOffset` then, and the controller pauses
    motion.
- **Cursor.** When `CameraType` leaves Custom while the mouse is `LockCenter`, the controller sets `MouseBehavior =
  Default`.
  - Without this, Roblox leaves the cursor locked in a Scriptable shot after first person, and the drag minigames
    couldn't be played.
  - Back on Custom, Roblox locks it again.
- **Body.** In first person Roblox's own transparency controller hides the local body (tools stay visible).
  - The battery/wheel games save the body's `LocalTransparencyModifier` (1) and restore it, so nothing shows inside the
    head afterwards.
- **A new mode that needs third person**, like build mode: call `FirstPersonCameraController.Hold(key, true)` on enter
  and `Hold(key, false)` on exit. Don't set `CameraMode` yourself.

## Tested (solo, Studio Play, PC, 2026-12-03)

- **Spawn.**
  - `LockFirstPerson`, zoom 0.5, head and torso hidden locally, mouse `LockCenter`.
  - The screenshot shows the street from eye level with the HUD.
- **Eye height.**
  - The focus is root + (1.49 + offset): Roblox's head offset formula checked against `Camera.Focus`.
  - Eye 5.36 studs above the floor at scale 1, with the top of the head at 5.64.
- **Scale changes.**
  - `ScaleTo(1.35)` gives a higher eye. `ScaleTo(0.8)` gives 4.30, which is 5.36 × 0.8.
  - The eye moved smoothly 6.7 → 4.3 over ~0.35 s with no snap, settling 0.27 below the top of the head.
- **Walking at 16.** ±0.05 vertical, 0.025 sway.
- **Running at 24.** ±0.08, 0.035 sway.
- **Standing still.** Settles to a 0.007 stud breathing drift.
- **Jump.** Space gives 0 rise; jumping is disabled.
- **Landing.** After a 12-stud drop the view dips 0.13 and recovers in ~0.4 s.
- **Laptop → CCTV → Backspace → power off.**
  - Scriptable with the cursor freed, offset held and no bob.
  - CCTV uses its own FOV (72).
  - Back in first person: Custom, FOV 70, `LockCenter`, head hidden, eye height and breathing back.
- **Build mode (B).** Classic, zoom 10, cursor free, body visible. B again gives first person (min zoom 0.5, max 128).
- **Alt.** It shows the Modal button. Whether the real cursor is freed can't be checked with simulated mouse moves.
- **Respawn.** After death and respawn the new character gets the right offset, first person, jump disabled, and the
  camera follows its Humanoid.
- **Output.** No errors from the new code.

### Battery job run (same day, second Play session)

- **Setup.**
  - `ShiftConfig.FORCE_FAULT` was set to `"DeadBattery"` for the run and set back to `nil` afterwards.
  - The shutters were opened with `ShopFrontDebug("Window"/"Bays", true)`.
- **Dialogue with the real customer.** The camera stayed first person (Custom), and the reply buttons freed the cursor;
  clicking "I'll take a look" accepted the job.
- **Scanner.**
  - The scanner prompt sits low on the car: it only appeared once the view looked down at it. A real player looks down
    to it.
  - Older issue, not from first person: `ObjectiveHighlight` hides the scanner prompt while the objective points at a
    wheel. For the test the prompt's range was put back on the client.
- **Step 01, "Disconnect the negative terminal"** (pressed E with the wrench), started twice:
  - **During the step:** Scriptable camera, FOV 46, cursor `Default`, body hidden. The close-up shows no body or head.
  - **Input works:**
    - clicking the nut seats the wrench;
    - swinging the mouse anticlockwise turns it ("LOOSENING");
    - after the server's turn count was set near the end, the nut came loose.
  - **Backspace out (both times):** Custom, `LockCenter`, FOV 70, zoom 0.5, eye 5.38 above the floor, head hidden, HUD
    back. Pressing E again resumed the step.
- **The first attempt stopped at the clamp drag.** My drags were 58 px off: the MCP mouse tool's coordinates sit below
  the top bar, while the game reads the full screen.

### Full battery job run (third Play session): steps 01–05, car repaired

- **Scanner fix checked.** The scanner prompt appeared and worked straight away, with no tyre checks first (see
  "Fix" below).
- **Run as one press of E** (the battery game plays all five steps back to back), all in first person:
  - **01 and 02:** nut seated and loosened, then the clamp dragged off. For step 02, flip the red cover first.
  - **03:** lifted the old battery out along the dotted path to the mat.
  - **04:** turned the new battery so red + matched, dragged it until "LINED UP", and it dropped in.
  - **05:** dragged the + clamp on and torqued it (7.4 Nm, in the green), then the − clamp. The car was marked
    `Repaired`.
  - The nut-turning counts were set near the end on the server, to skip about 70 simulated mouse loops per nut.
- **Camera through the whole run:**
  - Scriptable the whole time, with the cursor `Default` and the body hidden in every step.
  - Each controller's own FOV (46, 42, then 40–44) and no flicker back to first person between steps.
  - **Stopping and resuming** in the middle of step 02 (Backspace, then E) returned first person and resumed
    cleanly.
  - **After the last step,** first person came back on its own: Custom, `LockCenter`, FOV 70, zoom 0.5, eye 5.36, body
    hidden, prompts visible again, HUD back.
- **Output:** no errors.
- **One unexplained moment, not from first person:**
  - In step 02 the client showed the wrench seated and "Stop reached", but the server didn't count the turns.
  - Backspace and E fixed it at once. I couldn't reproduce it; it may come from my test input or the server-side
    shortcut.
  - Watch for it when playing by hand.

### Fix: scanner prompt no longer hidden

- **The problem.** The guided Inspect objective points at each tyre in turn. While it does, `ObjectiveHighlight` set
  the scanner prompt's range to 0. On a battery car the right tool (the scanner) couldn't be used until all four tyres
  were checked.
- **The fix.** `ShopClientConfig.GUIDE.PROMPT_FOCUS.ALWAYS` now includes `Scan` (the scanner prompt's attachment), so
  that prompt is never hidden. The objective still suggests the tyres first.

## Not tested

- **Not run:** tyre/wheel repair, cleaning close-up, horror face scare.
- **Phones and gamepad:** not tried. Roblox's touch and gamepad camera aren't replaced. The phone jump button should
  hide.
- **R6 and avatars without a Head:** only the fallback code path.
- **Two players:** each runs its own local controller with no shared state, but this wasn't run.
- **By hand:**
  - Alt freeing the real cursor.
  - How the bob feels (amplitudes are in config).
  - The intro van seat (camera seated, bob off).

## Not implemented

- **A pitch limit.** It stays at Roblox's default (~80°); changing it would need a forked camera module.
- **Own body visible when looking down.** Roblox hides the whole local body in first person.
- **A crosshair.** Added 2026-12-09: `FirstPersonUI.Dot`, shown only while first person is live with the cursor
  locked. Alt now toggles the cursor on release, ignores Alt combos such as Alt+Tab, and the cursor locks again
  when the window loses focus (see PROGRESS.md).
