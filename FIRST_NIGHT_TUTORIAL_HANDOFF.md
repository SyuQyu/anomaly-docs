# First Night Orientation (mandatory tutorial): handoff

Status (2026-12-04, Aizu + Claude):
- **Phases 0–9 done** as far as Studio alone allows. Phases 0–5 were played solo end to end twice.
- Phase 6 (co-op) was tested with a Studio-only stand-in trainee, because the Studio tools can't start a second
  real client. A real 2–4 player test is still needed.
- Phase 7 (save, restore, reset, disconnect grace, late trainees) was tested in the same way.
- Phase 8 (hand-off to the selected mode, exactly once) was tested in Endless.
- Still needed: real multi-client sessions, a real lobby rejoin, phone and gamepad, live saving. See "Final
  report". Nothing published. The Lobby copy of the profile scripts was mirrored on 2026-12-05 (hashes match).
Source brief: the owner's "MANDATORY FIRST NIGHT ORIENTATION" implementation prompt (tutorial version 1).

Three things must be proven in Play before this feature counts as done:

1. **New vs returning.** A new player must finish the tutorial; a player whose completion is saved never repeats it.
2. **Co-op.** One player can't do all the work and finish the tutorial for the whole party.
3. **Shift isolation.** The tutorial is not Shift 01. It has no three-customer queue, and it doesn't touch money,
   reputation, XP, coins or anomaly production.

The training job is a **flat tyre** (FIT THE WHEEL). Batteries and radiators are taught later, in real shifts.

## The owner's opening speech (2026-12-26)

- **What:** on the first night the owner (voiced by Damos) says 11 sentences: who they are, what the job is, and to shut the garage door when something looks wrong. Texts: `COPY.Opening` in `TutorialConfig`.
- **When:** it starts during the van scene (`IntroPhase` Owner or Leave, `TutorialConfig.OPENING.PHASES`), once a player who still needs the tutorial has their data loaded. Without a van it starts with the first step.
- It runs through the steps Open and Wait (`OPENING.THROUGH`). The radio line of those steps waits. The first line of any later step, or skipping the tutorial, stops the speech.
- `Lines.Open` is shorter now ("First, open the shop."), because the speech already says welcome.
- Tested in Play three times (solo, PC). Not tested: a second trainee who joins in the middle of the speech.

## Guidance pass: step list, tool spotlight, short text (2026-12-07, Aizu + Claude)

Owner feedback: the tutorial was confusing and too wordy. Changes (Gameplay v508):

- **Step list** `MainHUD.TopLeft.Steps` (cloned from `ShiftBox`, `Body.RowTemplate` cloned per row). Ten rows from
  `TutorialConfig.CHECKLIST` (labels in `COPY.Checklist`): done rows are struck through and dimmed, the current row
  is bright with `>`, later rows grey. Current = first unfinished row whose step has started or that holds the
  player's own `TutorialTask` (Observe and Quarantine rows also use the player's milestones). Shown only while
  `TutorialActive` and the player has a task.
- **Tool spotlight** `MainHUD.Spotlight` (dark full-screen frame, ZIndex 0, so the HUD corners stay bright) and
  `MainHUD.SpotPointer` (ring around the tool slot, bobbing arrow, "PRESS 1" / touch "TAP GAUGE" tag). Shown while the
  objective needs a tool that isn't equipped: Inspect / Verify on a wheel = Gauge, on the hood = Scanner, Repair on
  a wheel = Jack (`ShopClientConfig.TUTORIAL.SPOT_TOOLS`). Hidden during the wheel game. Tutorial only.
- New client module `ShopClient.TutorialGuide` (started before `ShiftController`); `ShiftController.renderObjective`
  calls `TutorialGuide.Update(key, target)`, so it reuses the one objective resolution.
- **Shorter text:** every `COPY.Hints` and owner radio line (`COPY.Lines`) is one short sentence; new tutorial hints
  `RepairWheel`, `VerifyWheel`, `Call`, `Decide`.
- **Skip vote** (owner request: returning players shouldn't have to sit through it again):
  - Button `MainHUD.TopLeft.Head.SkipVote` (moved next to the clock on 2026-12-08, was `TopLeft.SkipVote`; cloned from a tool slot) "SKIP TUTORIAL  0/2", key **K**
    (`ShopClientConfig.TUTORIAL.SKIP_KEY`); voting again cancels ("CANCEL SKIP"). Shown while `TutorialActive`.
  - On touch (2026-12-24) the text is shorter ("SKIP 0/2", "CANCEL 0/2": `COPY.Skip.VoteTouch`, `VotedTouch`) and the button takes its
    `TouchSize` attribute, because it ran into the objective title.
  - Server: `TutorialAction` remote action `Skip` toggles the player's vote. State attributes
    `TutorialSkipVotes` / `TutorialSkipNeeded`, player attribute `TutorialSkipVoted` (`TutorialConfig.SKIP`).
  - Needs **every player in the server** (ghosts don't count), so a returning player can't skip it for a new one.
    Leaving removes your vote and re-checks.
  - On skip: every present unfinished trainee gets `PlayerDataService.CompleteTutorial` (they won't see it again),
    notice `TutorialSkipped`, then the normal `launchShift(Trained)` (clean-up, Night Shift 01 once). Absent trainees
    are only marked done for this match; their save is untouched.
- **Waiting info + continue vote** (2026-12-08, owner request: co-op orientation felt like waiting around with no idea why):
  - Server owner: `TutorialService.publishWait`, which runs at the end of every `refreshTasks`, on join/leave, and once
    `CONTINUE_AFTER` has passed. It writes JSON to State `TutorialWait`:
    `{List = {{Id, Name, Task}}, Open, Votes, Needed}`.
  - Who blocks: present, unfinished trainees missing the step's keys in `TutorialConfig.WAIT.STEPS`:
    - Order: Order. It only counts once the car is parked.
    - Inspect: Talk, Gauge.
    - Repair: just the current tyre holder.
    - Verify: Verify.
    - Observe: Observe, Quarantine.
  - The wait only shows when at least one player present is not blocking (a finished trainee or a mentor).
  - Ghost names come from `COPY.Wait.Ghost`. `Task` is a `COPY.Checklist` key.
  - Vote: after `WAIT.CONTINUE_AFTER` (60 s) on one step, `Open` = true, except on Repair (`WAIT.NO_VOTE`).
    - Voters are every present player who isn't blocking. `TutorialAction("Continue")` toggles your vote; player
      attribute `TutorialContinueVoted` is nil for blockers.
    - It needs a majority (`voters // 2 + 1`).
    - When it passes, `continueWithout` grants the blockers the step's keys and sets `Waived` on their record, then
      saves. Blockers get notice `TrainingWaived`; voters get `CrewContinued`. Real players then go through
      `complete`, and the run ends with `CheckDone`. At Observe, that can start the shift.
    - Votes and the timer reset on every step change, and when the wait clears.
  - Client: `TutorialGuide.renderWait`.
    - UI is preplaced at `MainHUD.TopCenter.Waiting`: `Plate` (a Notice clone) and `Continue` (a SkipVote clone,
      key **V**, `ShopClientConfig.TUTORIAL.CONTINUE_KEY`).
    - Blockers read "The crew is waiting for you: …" and get no button. Everyone else reads
      "Waiting for Name (Task), …" and gets the button once it's open.
    - Over each real blocker's Head there is a clone of `ReplicatedStorage.Shop.UIAssets.WaitTag` (BillboardGui,
      AlwaysOnTop, "CREW IS WAITING"), parented to PlayerGui and rebuilt on every render.
  - Tested (one client plus a ghost): at Order the plate showed "Waiting for Trainee 2 (Read the order)". The button
    appeared about 60 s later as "CONTINUE WITHOUT TRAINEE 2  0/1". Pressing V granted the ghost Order and the step
    moved to Inspect. No errors.
  - Not tested: the blocker's own view, the head tag, and multiple voters. These need a second real client.
- `TutorialConfig.ENABLED` set back to `true` (it had been switched off during the session).
- **Tested in Play (Gameplay v511):**
  - Run 1: orientation started 11 s in (gate Tutorial, step list, skip 0/1). K -> 1/1 -> gate Trained, Night
    Shift 01, profile `CompletedVersion = 1`, step list and button hidden.
  - Run 2, real flow: shutters -> training car arrived (engine audible by measurement) -> Talk prompt -> "I'll take
    a look" -> car parked -> J -> INSPECT with the gauge spotlight ("PRESS 1"), pressing 1 cleared it. Step list
    advanced correctly at every step. Steps after INSPECT were checked earlier by setting client state only.
  - Not tested: the vote with 2+ real players, touch screens, a full real run past INSPECT this session.

## Step shots with fixed cameras (2026-12-27, Aizu + Claude, saved v1109, not published)

This replaces the camera part of the section below. The automatic angle search is gone: it put the camera inside the car and flew more than 100 studs to the dark road.

- **What the player sees:** the screen fades to black (0.3 s), the shot runs 3.2 s with a slow push-in, fades to black, and the player is back in their own view. Bars, SKIP and the radio line work as before.
- **`ShopClientConfig.TUTORIAL.CINEMA.SHOTS[step]`:** one entry per step, a step without an entry has no shot.
  - `From`, `To`: camera start and end. `Focus`: the point it looks at.
  - `Car = true`: these three are relative to the training car (its pivot, facing forward). Otherwise they are world positions.
  - `Follow = true`: look at the middle of the objective target instead of `Focus` (Talk, Call).
  - `Arriving = true`: the target is the training car while it drives in (Wait).
  - `Spot` + `Near`: only start when the target is within `Near` studs of `Spot` (Wait, Decide).
  - `Delay`: seconds before the shot may start, so the tire pressure popup is gone (Repair, Call).
  - `Wait`: how long to wait for the target, default `TARGET_WAIT` 10 s. Order has 90 because the car needs up to 40 s to park.
  - `Glow = true`: shows the objective outline on the target during the shot (Open, the panel is dark).
- **If something is moved** (shutter panel, office window, laptop, waiting bench, bay 1), check its shot again. World positions don't follow the model.
- `StarterGui.TutorialCinemaUI.Fade` is the black frame. The script needs it.
- **Tested** in solo Play on PC: all nine shots in the real flow. Not tested: touch and controller skip, two players.

## Cinematic step shots (2026-12-16, Pandu + Claude, saved v749, not published)

**The camera part is old, see the section above.** Phase 2 item "Cinematic tutorial at the start". Owner picked: a short camera shot at the start of each step.

- **What the player sees:** when a step starts, letterbox bars slide in and the HUD hides. The camera flies 1 s to
  the step's target, holds 2.6 s with a slow push-in, then flies 0.8 s back to the player's view. The owner's radio
  line (DialogueGui) still shows over the bottom bar. Movement is off during the shot.
  Skip with Enter, gamepad A, or the SKIP button (touch: "TAP TO SKIP").
- **Steps with a shot** (`ShopClientConfig.TUTORIAL.CINEMA.STEPS`): Open (shutter panel), Wait (the training car,
  found by plate `TRAINING.PLATE`), Talk, Order, Inspect, Repair, Call, Decide (all use the objective target from
  `ObjectiveState.Resolve`), Observe (the office laptop). No shot for Verify (same wheel as Repair), Quarantine
  (evidence panel) and Finish. Each step plays once per session.
- **Client only.** The server and `TutorialService` are untouched. The shot starts on `State.TutorialStep`, and
  only for a trainee (`TutorialTrainee`, not `TutorialDone`) while `TutorialActive`.
- **It never cuts off reading** (v1029): while the service order is up the shot waits, and the 10 seconds below start after it is put away.
- **It waits, then gives up:** up to `TARGET_WAIT` (10 s) for the target to exist and for the screen to be free
  (camera Custom, no `HudCover`, none of `TUTORIAL.BLOCKING` open, the orientation title `Card` hidden). If it
  never is, the shot is skipped, not queued.
- **Framing:** the camera sits on the player's side of the target, distance
  `clamp(radius * FRAME + PAD, MIN_DISTANCE, MAX_DISTANCE)` (5 to 16 studs), `HEIGHT` above it. It tries 8 angles.
  An angle is used when a ray from the target reaches at least 90% of the distance (parts with Transparency >= 0.95
  are looked through) and at least 4 of 5 sight rays from the camera reach the target.
- **Ends early** when the step changes (instant cut back), the tutorial ends or is skipped, the player finishes,
  or the character is removed.
- **Files:**
  - New ModuleScript `StarterPlayerScripts.ShopClient.TutorialCinema` (started from `ShopClient` after
    `TutorialController`).
  - New preplaced `StarterGui.TutorialCinemaUI`: `Top` / `Bottom` bars and `Bottom.Skip`, DisplayOrder 24,
    ResetOnSpawn off. Bar height is read from the template.
  - Tunables: `ShopClientConfig.TUTORIAL.CINEMA`. Text: `TutorialConfig.COPY.Cinema` (Skip, SkipGamepad, SkipTouch).
  - Hides the mouse cursor with `FirstPersonCameraController.HideCursor("TutorialCinema", true)` during the shot.
- **Tested in solo Play** (new trainee, Studio store):
  - Open shot started after the title card closed and ended back on Custom with the HUD shown.
  - Wait and Talk shots also played.
  - Enter ended the Talk shot after 1.3 s instead of 4.4 s.
  - The camera came back to the exact start position.
  - No errors.
  - Framing was checked in screenshots for the customer, the wheel, the laptop and the shutter panel.
- **Not tested:**
  - Order to Observe shots in a real run (only their framing was checked).
  - Touch and gamepad skip.
  - Co-op with 2+ players.
  - Skipping the tutorial in the middle of a shot.
- **Seen, not changed:** the radio line for Open ends while the title card is still up, so it doesn't overlap
  the Open shot. An NPC in a tie stood in a T-pose near the front bay during the test.
- Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeTutorialCinema` (ShopClient, ShopClientConfig,
  TutorialConfig).

## Phase 0 audit: how the Gameplay place starts today

### Startup order (as of 2026-12-04)

1. `MatchSessionService` (Matchmaking folder):
   - It turns `CharacterAutoLoads` off and admits each player from teleport data.
   - In Studio with no teleport data, every player is accepted.
   - When the match is claimed it sets `Shop.State.Mode` (`Endless` or the default) and `IntroBay` from the match
     record, **before** any character loads.
   - Then `player:LoadCharacter()`.
2. `PlayerDataService` (ProfileStore, store `DEV_AnomalyPlayer_v1` in Studio) loads each profile in parallel:
   - `Reconcile` adds missing template keys, then `Migrate` and `sanitize` run.
   - It sets the player attribute `DataLoaded = true` and fires the `OnLoaded` callbacks.
   - If loading fails, the player is kicked (`ANOM-DATA01`).
   - Nothing waits for the profile before the character spawns.
3. `ShopServer` starts every service, then calls `ShiftService.Init()`.
   - **`ShiftService.Start()` runs as soon as the first character exists.** No profile check, no intro check.
4. `ShiftService.Start` runs these, all at once:
   - shift number +1;
   - `EconomyService.BeginRun()` (Endless only);
   - `RetailCustomerService.BeginShift`, `CoinPickupService.Begin`, `EconomyService.Delivery()`;
   - `AnomalyDirector.BeginShift` (starts the idle anomaly loop and reseeds);
   - the clock sync;
   - it publishes `State.Shift`, which starts the HUD, `NightSignService` (picks tonight's sign, radio bulletin after
     the intro), `MaintenanceService` chores (they pay into the bank) and `HorrorService` readiness.
5. `ShiftService.run`:
   - `ShopFrontService.WaitUntilOpen()` blocks the first customer until a player opens both required shutters;
   - `FIRST_ARRIVAL_DELAY` 4 s;
   - `serve(index)` × `CUSTOMERS` (3), or the Endless loop.
   - At the end: wages, reputation, `PlaytestLog.ShiftEnded`, then `MatchSession.ShiftEnded`, which runs
     `PlayerDataService.RecordShift` for every accepted player (cash, coins, XP, class XP, `Shift.Completed`).
6. Arrival cinematic, in parallel (`ArrivalService`):
   - each player's first character is seated in the van (`Arriving = true`);
   - `IntroPhase` goes Work → Owner → Leave → `Done`, then every player gets `Arriving = false`;
   - only players whose first character spawns within `WINDOW_SECONDS` get a van slot; later ones spawn normally.
7. `BriefingController` (client) opens the Night Notice as soon as `Arriving` turns false. It is one-time and
   closable, and it can be reread from the pause menu.

### What a tutorial must stop or replace

| Runs today during the first minutes | Problem for a tutorial | Plan |
|---|---|---|
| `ShiftService.Start` on first spawn | Shift 01 starts before the tutorial; the clock, HUD, retail, delivery and the Director's idle loop all start | Gate it: start only after every required trainee finishes, exactly once |
| `AnomalyDirector` `CCTVMonitoring` trigger | Fires on any CCTV watch, even with no shift, so a real anomaly could appear in the tutorial | Suppress Director triggers while the tutorial is active |
| `MaintenanceService` chores | Active whenever a shift exists and isn't ended; they pay the bank | No real shift exists during the tutorial, so they stay off |
| `HorrorService` scares | Need `shift.Customer >= MIN_CUSTOMER` | No shift, so they stay off |
| `NightSignService` | Picks a sign per shift number | No shift, so it stays off; it runs normally when Shift 01 starts |
| `WorkshopService` tyre change | `EconomyService.StockOf("Tire")`, then `TakePart("Tire")` uses the host's saved stock; at 0 it blocks with `NoTire` | Training tyre: skip the stock check and don't take a part in the tutorial |
| `ShiftService.settle` | Deposits pay, tips, retail, coins (Endless), PlaytestLog, reputation | Tutorial settle: no deposit, no log, no analytics, "training" notice only |
| `StaffService` mechanic (if hired in a returning host's workshop) | Could do the tyre job for the trainee | Staff idle while the tutorial is active |
| Night Notice auto-open | Covers the tutorial | Don't auto-open; keep it in the pause menu |

### Systems the tutorial reuses (no copies)

- **Arrival:** `ShiftService.serve`'s pipeline: `VehicleService.Spawn` → physics or path arrival → stop →
  `CustomerService.Arrive` (dialogue, keys, order, waiting room, call-back, `DecisionService`) → `moveToBay` →
  departure.
  - Plan: split `serve` so the same code runs a training spec without touching `shift`, the Director or `settle`.
- **Work order:** `OrderService` (`State.WorkOrder`), with `WorkOrderUI` and `WorkOrderController` on the client.
- **Inspection:**
  - `WorkshopService` gauge (`checkPressure`: player, wheel, psi → `order.Checked`, diagnose on the flat wheel);
  - scanner (`scan` → `order.Scanned`);
  - verify (gauge on the repaired wheel with good psi → `Verified`).
  - All of these know the acting player, so per-player milestones can be server-side.
- **Repair:** `RepairService.PlayWheel(player, car, key, done)`, the existing FIT THE WHEEL game, owned by the
  player who started it.
- **Decision:** `DecisionService.Ask/Handoff`. Release is refused unless the order is `Verified`.
- **Objectives:** `ObjectiveState.Resolve` is order-driven: Open, Talk, Inspect, Repair, Verify, Call, Decide.
  - Today it returns nothing without `State.Shift`. The tutorial adds an orientation state, so it resolves the same
    words with no shift, plus `Order`, `Observe`, `Quarantine` and `Finish`.
- **CCTV-only visuals:**
  - `CctvAnomalyController` (client) draws entries from `State.CctvEvents` (kind `Figure` = a figure model at a
    position, only on that camera, until `Until`).
  - The server writes that list only in `AnomalyDirector`.
  - The client reports the camera it is watching through remote `CctvWatching`, so the server can see who watched
    the training camera.
- **Shop front:** `ShopFrontService` (`IsOpen`, `OnChanged`, `REQUIRED` shutters).

### Profile and places

- `PlayerDataConfig` and `PlayerDataService` are **code-identical in Lobby and Gameplay** (the Lobby copy is
  authoritative; compare hashes after edits).
  - Lobby copy mirrored 2026-12-05: config `d129e0ec`, service `c537139d` in both places.
  - `Reconcile` only adds keys, so an old profile gets the new `Tutorial` table with `CompletedVersion = 0` and
    keeps everything else.
- Existing Studio debug hooks: `ServerStorage.DataDebug` (profile data), `ShiftDebug`, `ShopFrontDebug`,
  `AnomalyDebug`. All are Studio-only BindableFunctions; players can't reach them.

### Risks found while reading

- Players are admitted one at a time, so "the party" is only known once the van scene's join window has passed.
  - The gate decides at `IntroPhase = Done` (or after the first spawn plus the window when there is no van).
  - Profiles still loading at that moment are waited for (with a timeout and an on-screen state).
- A trainee who drops out after the others finish can't hold the real shift forever.
  - Rule: a disconnected trainee is dropped from the wait list. Their `CompletedVersion` stays unchanged, so they
    do the tutorial in their next match.
  - A trainee who rejoins while the real shift is already running can't be put back into a tutorial; this is a
    known limit.
- FIT THE WHEEL is one player's mini-game.
  - With 2–4 trainees and one flat tyre, only one person can do the tyre change.
  - Each other trainee needs a different genuine repair interaction (planned in phase 6: split the job by
    sub-step).

## Phase plan

| Phase | What | Proof in Play |
|---|---|---|
| 1 | `Tutorial` table in the profile template + sanitize (both places, identical code, hashes) | An old profile loads with `CompletedVersion = 0` and nothing else changes |
| 2 | `TutorialService` gate: decide after the intro, returning party → `ShiftService.Start` once; any trainee → hold the shift | Returning: Shift 01 starts after the intro. New: no shift, no customers, no Director |
| 3 | Training spec (normal customer, flat tyre, fixed car) through the real serve pipeline, isolated settle | One customer arrives, no pay, no log, no stock used |
| 4 | Steps OPEN → WAIT → TALK → ORDER → INSPECT → REPAIR → VERIFY → CALL → DECIDE with objectives | Solo run end to end |
| 5 | OBSERVE (CCTV-only figure on one camera) + evidence drill (RELEASE / QUARANTINE) | Solo run; Director history unchanged |
| 6 | Per-player milestones, repair sub-step rotation, mentors can't complete for trainees | Two-client test |
| 7 | Checkpoint saves and resume | Leave mid-way and rejoin |
| 8 | Hand-off to the selected mode exactly once (Night Shift or Endless) | Shift 01 / Endless starts once, `BeginRun` after the tutorial |
| 9 | Full tests + docs | Test list in the brief |


## What was built (phases 1–5)

Backups: `ServerStorage.ScriptBackups.2026-12-04_BeforeTutorial` (every script touched below, as it was before).

### Profile schema (phase 1)

- `PlayerDataConfig.TEMPLATE.Tutorial`:
  - `CompletedVersion = 0`, `LastCompletedAt = 0`;
  - `ProgressVersion = 0`, `Checkpoint = ""`, `Milestones = {}`.
  - Plus `TUTORIAL_TEXT_MAX = 32` and `TUTORIAL_MAX_MILESTONES = 64`.
- `PlayerDataService`:
  - `sanitize` cleans the `Tutorial` table (numbers ≥ 0, short strings, `true`-only milestone keys).
  - `render` sets the player attribute `TutorialVersion`.
  - New `Tutorial(player)` returns a copy.
  - New `SaveTutorialProgress(player, version, checkpoint, milestones)` writes the table, then `profile:Save()`.
  - New `CompleteTutorial(player, version)` sets `CompletedVersion`, clears progress, then `profile:Save()`.
  - Studio-only `DataDebug` actions `Tutorial` and `SetTutorial`.
  - The client has no way to set any of this.
- Old profiles get the table through `Reconcile` with `CompletedVersion = 0`. Nothing else changes (checked in Play:
  Cash, Coins, Shift, Workshop, Endless intact).
- **Lobby place not updated yet** (it wasn't open in Studio).
  - Copy both scripts to the Lobby so the two copies are code-identical again.
  - Until then the Lobby still loads these profiles fine: `Reconcile` never deletes keys, and the Lobby's `sanitize`
    ignores `Tutorial`.
- Code hashes (FNV-1a 32 over `.Source`):

| Script | before | after |
|---|---|---|
| `ReplicatedStorage.PlayerData.PlayerDataConfig` | `0eaa31c3` | `d129e0ec` |
| `ServerScriptService.PlayerData.PlayerDataService` | `47289689` | `c537139d` |

  The hash snippet: `h = 2166136261`, then for each byte `h = bxor(h, byte)` and
  `h = (lshift(h, 24) + h * 403) % 2^32` (= × 16777619). `"a"` gives `e40c292c`.

### Gate (phase 2): `ServerScriptService.ShopSystem.TutorialService`

- `ShopServer` no longer starts the shift on the first character. It calls `TutorialService.Start(ShiftService.Start)`.
  TutorialService starts the shift exactly once.
- Order of events:
  1. Wait for the first character.
  2. Wait for `IntroPhase = Done` plus `DECIDE_GRACE` 2 s. With no arrival van, wait `NO_INTRO_WAIT` 8 s instead.
  3. Wait for every present player's profile. While any is missing, `State.TutorialGate = "Loading"`; it never
     starts the shift without a completion check.
  4. Every present player with `CompletedVersion < TutorialConfig.VERSION` (1) becomes a trainee; the rest are
     mentors.
  5. No trainees: gate `Shift` and `ShiftService.Start()` right away, which is the old behaviour, just after the
     intro instead of at the first spawn. Otherwise gate `Tutorial` and the scenario runs.
- `TutorialConfig.ENABLED = false` brings back the old start (shift on the first character).
- While the tutorial is active (`TutorialHooks.Active()`):
  - `AnomalyDirector.Trigger` returns nil, so CCTV watching can't roll a real anomaly.
  - No `State.Shift` exists, so there are no maintenance chores, no horror scares, no night sign and no retail.
- `BriefingController` auto-opens the Night Notice only when the gate becomes `Shift` directly. For trainees and
  after an orientation it stays shut; it can still be read from the pause menu.
- State used:
  - `ReplicatedStorage.Shop.State`: `TutorialGate` (Waiting / Loading / Tutorial / Shift / Trained),
    `TutorialActive`, `TutorialStep`.
  - Player attributes: `TutorialTrainee`, `TutorialDone`, `TutorialTask`.

### Training scenario (phase 3)

- `ReplicatedStorage.Shop.TutorialConfig.TRAINING`:
  - Estate (the template with a full hand-played tyre job), Navy, plate `JA 1024 TR`;
  - flat front left at 6 psi, others 32–33;
  - seed 424242, order number 0;
  - complaint "Hey, I got a flat tire on the way here. Can you take a look?"
- `ShiftService`:
  - `serve` was split. The new `serveCar(spec, index, training)` is the same code for real customers and the
    training one.
  - New `ShiftService.TrainingSpec(training)` and `ShiftService.ServeTraining(spec, callbacks)`.
  - With a training spec: no Director context or triggers, no cashier Director hooks, decline doesn't log, and
    `Decided` only sets the order status and calls the tutorial back.
  - `settle` never runs, so there is no pay, tip, coins, reputation, PlaytestLog, ShiftLog or CaseFile.
  - The car gets the attribute `Training = true`.
- `CustomerService` (training spec only):
  - doesn't bump the order counter, and the model is named `TrainingCustomer`;
  - uses the fixed complaint and sets `order.Training`;
  - no night-sign dressing and no hybrid retail;
  - the dialogue offers no **Decline**.
- `DecisionService` refuses QUARANTINE on a training order, shows "This one checks out. Release the car." and
  re-opens the decision panel.
- `WorkshopService`:
  - a training car doesn't need tyre stock and doesn't take one;
  - gauge, scan and tyre change report the acting player to `TutorialHooks`.
- `StaffService`: the staff mechanic never takes a training car.
- `HorrorService`: no old-parts trash bag for a training car (it paid money in the real shift).

### Steps and objectives (phases 4–5)

`TutorialService.runScenario` runs one step at a time. Each step plays one owner radio line
(`TutorialConfig.COPY.Lines`) and sets `TutorialStep` and each player's `TutorialTask`.

| Step | Advances when (server) | Per-trainee milestone |
|---|---|---|
| OPEN | `ShopFrontService.IsOpen()` (skipped if already open) | – |
| WAIT | the training car's `CustomerState = AwaitingInteraction` | – |
| TALK | the training order exists (job accepted) | `Talk`: whoever pressed Talk, plus trainees within `TALK_RADIUS` 20 at acceptance |
| ORDER | car parked and every trainee has `Order` | `Order`: the client reports opening the service order; only accepted from this step on, with the order present and the car parked |
| INSPECT | all four tyres checked, scanned, diagnosed, every trainee has `Gauge` | `Gauge`: a real gauge reading on the training car |
| REPAIR | order `Repaired` (real FIT THE WHEEL) | `Repair`: whoever finished the tyre change |
| VERIFY | order `Verified` and every trainee has `Verify` | `Verify`: a good reading on the repaired wheel |
| CALL | the customer was called back (the prompt on the customer in the waiting room, there is no bell) | – |
| DECIDE | the training car has left (Release only) | – |
| OBSERVE | (individual) | `Observe`: the server sees this player's `CctvWatching` = `Cam03` while the figure is staged |
| QUARANTINE | (individual) | `Quarantine`: evidence card answered QUARANTINE (server checks the answer) |

- When a trainee has every `TutorialConfig.REQUIRED` milestone (Talk, Order, Gauge, Repair, Verify, Observe,
  Quarantine):
  - `PlayerDataService.CompleteTutorial` runs; if the save fails it retries every 5 s;
  - the client shows ORIENTATION COMPLETE.
- When no present trainee is left unfinished: clean-up (figure, any leftover car, customer or order), gate
  `Trained`, then `ShiftService.Start()` once, which is Night Shift 01.
- Milestones are saved at every milestone and step change (`SaveTutorialProgress`). A trainee who joins again
  starts with their saved milestones.
- **CCTV demo:**
  - New `AnomalyDirector.Stage(id, cam, kind, data, seconds)` / `Unstage(id)` put one entry in `State.CctvEvents`
    with no record, history or listeners.
  - The tutorial stages a `Figure` on Cam03 (front lot, `-67, 3.2, 85`, `TutorialConfig.CCTV`) and refreshes it while the step lasts. Until
    2026-12-24 it stood in the waiting room, where no camera could see it any more.
  - `CctvAnomalyController` draws it only on that camera, only on the client.
- **Evidence drill:**
  - `StarterGui.OrientationUI.Evidence` was made in Studio from the procedure card (`ProcedureUI.Panel` frame,
    header paint, plates, rule, the Set-button style).
  - It shows record plate JRX-204 next to car plate JRX-240 with RELEASE / QUARANTINE.
  - It opens by itself when the task is QUARANTINE and no CCTV, laptop, pause or repair screen is open.
  - A wrong answer shows one hint and lets you try again.
- **Client changes:**
  - `ObjectiveState`: during the orientation it resolves from `TutorialTask`. It reuses its normal resolution for
    Talk, Repair, Verify, Call and Decide, and handles OPEN, WAIT, ORDER, INSPECT (all four tyres, then the
    scanner), OBSERVE (laptop), QUARANTINE, FINISH and CREW itself.
  - `ShiftController`: during the orientation the HUD shows `ORIENTATION` and the objective, but no money.
  - `WorkOrderController` reports opening the order. `RepairController` notices also read
    `TutorialConfig.COPY.Notices`.
  - New `TutorialController` (opening card, evidence card, completion card); `ShopClientConfig.TUTORIAL`.
- All player-facing text is in `TutorialConfig.COPY`. Remote `Shop.Remotes.TutorialAction` carries only "Order"
  and "Evidence"; it can't complete anything by itself.

## Tested in solo Play (Studio, mock ProfileStore)

Two full runs, start to Night Shift 01. Real prompts, keys and GUI clicks were used. The tyre change was driven by
firing the real `RepairAction` reports, the same way as the M3 test.

- **New player:** the orientation started 2 s after the intro.
  - There was no shift, no customers and no Night Notice.
  - The HUD showed ORIENTATION; the objective was OPEN, with the owner's radio line.
- **Returning player** (`DataDebug SetTutorial CompletedVersion = 1` before the gate decided): gate `Shift`,
  Shift 01 started at the end of the intro, and the Night Notice opened as before.
- **Steps, all passed:**
  - Shutters (via `ShopFrontDebug`), then the training Estate drove the real arrival route.
  - Talk → dialogue without Decline → accept. The order (No. 0000, the fixed complaint) was created and the car
    drove into the bay.
  - J → ORDER done.
  - Gauge on all four tyres (FL diagnosed at 6 psi) and the scanner → REPAIR.
  - FIT THE WHEEL (6 pumps, aligned, 5 nuts, lowered) → `Repaired`. The host's tyre stock stayed at 2.
  - Gauge again → `Verified`.
  - Call back.
  - QUARANTINE refused with the hint; the panel re-opened (second run).
  - RELEASE: "TransactionCompleted", the customer left and the car departed. Bank unchanged, no shift, no shift log.
  - Laptop → Cameras → CAM 03: the figure exists only in the client's camera folder. No Director entity, no
    Director seed.
  - Evidence card: RELEASE showed the hint; QUARANTINE → ORIENTATION COMPLETE.
  - Profile `CompletedVersion = 1`; gate `Trained`.
  - Night Shift 01 started once (number 1, 3 customers), and its first real customer drove in.
- No errors in Output.
- **Found and fixed during the runs:**
  - the training car left an old-parts trash bag (paid money in the real shift);
  - the decision panel stayed closed after the refused QUARANTINE;
  - the plate text was hard to read and the cards sat over the objective;
  - the button text drew under its plate.

## Phase 6: co-op participation

Every trainee must do each personal step themselves. A mentor (someone who already finished the tutorial) can help
with the shared world actions, but can't earn milestones for anyone or take a trainee's turn.

- **Talk:**
  - Whoever presses Talk gets it, and so does any trainee within 20 studs when the job is accepted.
  - A trainee who missed it gets the task GREET ("Meet the customer in the waiting room…"). The server gives Talk
    when they stand within `GREET_RADIUS` 10 of the training customer, checked every second during ORDER and
    INSPECT.
  - INSPECT now also waits for every trainee's Talk, so nobody can miss the customer before they leave.
- **Order:** each trainee opens their own service order. The others see `WAIT · CREW STILL TRAINING`.
- **Inspect:**
  - Each trainee gets a seat (`TutorialSeat`), and the client points each seat at a different unchecked tyre.
  - A trainee with no reading yet is sent to a good tyre once all four are done.
  - The step needs one reading per trainee.
- **Repair rotation:**
  - The tyre change has 4 parts: jack the wheel off, line up the spare, tighten the nuts, lower.
  - `RepairService` now reports when each part finishes (`TutorialHooks.Note(player, "RepairStage")`). It also has
    `RepairService.Yield(player)`, which stops a wheel session without lowering the car.
  - When a part finishes and a present trainee still has no Repair milestone:
    - the server makes them the holder;
    - tells the worker "Good. Step back, {name} takes the next part.";
    - stops the worker's session after 1.2 s;
    - tells the next trainee "Your turn on the tire."
  - `TutorialHooks.SetGuard` + `WorkshopService` refuse the tyre change to anyone who isn't the holder
    ("Another trainee has this part…"), and to everyone before INSPECT is done ("Finish the inspection first.").
  - Mentors are refused while any trainee still needs a part.
  - Non-holders get the task WATCH (WATCH DONE if they already did a part), pointed at the wheel.
  - If the holder leaves, the turn goes to whoever starts next.
  - 1 trainee does all 4 parts without being stopped. 2–4 trainees each get at least one part.
  - **Training car only:** a session stopped after the spare is lined up now resumes at the nut stage on the next
    nut, instead of going back to the line-up (`lift.aligned`, `lift.nut`, `lift.angle`). Real shifts are unchanged.
- **Verify:** each trainee takes their own good reading on the new tyre. Those done see CREW.
- **Observe / evidence drill:** individual, as before.
- **Finish:** a trainee who finishes early sees ORIENTATION COMPLETE with "Waiting for the rest of the crew". The
  shift starts when no present trainee is unfinished.
- New player attributes: `TutorialSeat`, `TutorialMilestones` (the player's own milestone keys, for the objective
  only). New state attribute: `TutorialTrainees`.
- **Test stand-in (Studio only):** `ServerStorage.TutorialDebug`:
  - `Ghost` adds a stand-in trainee that counts as present;
  - `GhostMark <key>` gives it a milestone;
  - `GhostLeave` removes it (like a disconnect);
  - `Holder` returns who has the tyre.
  - It is a BindableFunction connected only in Studio; players can't reach it.

### Tested in Play (one real player + the stand-in)

- **Two trainees (me + stand-in):**
  - ORDER waited for the stand-in (my task showed CREW), then INSPECT.
  - My objective pointed at FL (seat 1).
  - With all four tyres read and scanned, INSPECT still waited for the stand-in's Gauge and then its Talk; then
    REPAIR.
  - Pressing the tyre during INSPECT was refused with "Finish the inspection first".
  - I jacked the wheel off: Repair milestone, the hand-over notice, my session stopped after 1.2 s, and my task
    became WATCH DONE.
  - The wheel stayed off, my retry was refused, and the holder was the stand-in.
  - The stand-in left: my retry resumed at the line-up. I lined up and did nut 1, then cancelled on purpose. The
    next start resumed at the nut stage on nut 2 (spare in place, wrench equipped).
  - Nuts done, lowered, verified, called back, released.
  - A second stand-in was added at OBSERVE. I did CCTV and the drill: ORIENTATION COMPLETE with "Waiting for the
    rest of the crew", HUD still ORIENTATION, no shift.
  - After the stand-in left: gate `Trained`, Night Shift 01 (number 1), my profile `CompletedVersion = 1`.
- **Mixed party (me as a returning player, stand-in as the new player):**
  - The gate still chose the orientation; I was a mentor and no shift ran.
  - My Talk, J, four tyre readings and scan gave the stand-in nothing, and ORDER and INSPECT waited for its own
    actions.
  - At REPAIR my tyre attempt was refused ("Another trainee has this part…"), and my objective was WATCH on the
    wheel.
- No errors in Output.
- **Not tested:** real 2–4 client sessions (use Studio Test → Clients and Servers), 3–4 trainee rotation with real
  hand-overs, two real players gauging different tyres at once.

### MCP test tips for the tyre game

- The real wheel controller also sends its own line-up reports, from the mouse position and Q/R turns.
- Before scripting the line-up:
  - put the mouse on the hub: `WorldToViewportPoint(hub)` minus the GUI inset;
  - hold R or Q for `|start angle| / 90` seconds (the start angle is in the `RepairStart` setup).
- Otherwise the server keeps getting a misaligned wheel and never fills the hold.

## Phase 7: saving, resuming, disconnects

- **Saving:**
  - Every milestone and every step change writes `Tutorial.ProgressVersion`, `Checkpoint` (the step) and
    `Milestones` through `PlayerDataService.SaveTutorialProgress`, which calls `profile:Save()`.
  - `CompletedVersion` changes only in `CompleteTutorial`, after all `REQUIRED` milestones are done.
- **Resuming in a new match:**
  - A trainee whose saved `ProgressVersion` = 1 starts with their saved personal milestones.
  - The shared job (car, customer, tyre) always starts again from OPEN, because the world is new. Steps that only
    wait for personal milestones go by on their own.
- **Same-server rejoin (MatchSession rejoin pass):**
  - A trainee who leaves keeps their record (by UserId) for `REJOIN_GRACE` = 90 s.
  - During that time:
    - they don't block the crew's shared steps (those only count present trainees);
    - the real shift is **not** started while their own orientation is unfinished.
  - If they come back, the record (milestones, seat) is reattached and they continue.
  - After 90 s without them, the shift may start, and their `CompletedVersion` stays unchanged.
  - If the tyre holder leaves, the next trainee who still needs a part can take it.
- **Deferred (too late to finish here):**
  - When a trainee is back or joins but a milestone they lack can't be earned any more, they are marked
    `Deferred`. That means the tyre is already fitted (Repair), or the car has left (Talk, Order, Gauge, Verify).
  - They get "You missed part of this orientation… you'll finish it next time" and the task WAIT.
  - They stop blocking the crew and the shift. Their progress is saved, and they do the orientation in their next
    match. This is the known limit: they play that shift without having finished.
- A tyre reading now counts as `Gauge` at any time before the repair (it used to count only before the REPAIR
  step), so a returning trainee can still get it.
- **Character reset:** step, task, objective, HUD and the first-person camera all come back. A stopped tyre job
  resumes (training-car resume rules).
- **Test hooks (Studio only):**
  - `TutorialDebug`: `GhostDrop <id>` / `GhostBack <id>` (disconnect / rejoin a stand-in);
  - `GhostMark <key> <id>`;
  - `Grace <seconds>` (runtime override for tests).
  - `Info` now shows Present / Grace / Deferred.

### Tested in Play (one real player + stand-ins, grace set to 15 s for the test)

- **Restore:** saved progress `{Talk, Order}` was set before the gate decided. The record started with Talk and
  Order, and ORDER cleared when the car parked, with no J.
- **Saving:** at INSPECT the profile showed `Checkpoint = Inspect`, `ProgressVersion = 1`, milestones
  `Order, Talk`, `CompletedVersion = 0`.
- **Reset:** I was killed during INSPECT and respawned in about 6 s: same step and task, HUD and objective (INSPECT
  → FL) back, first person restored. The inspection then went on normally.
- **Holder disconnect:**
  - I jacked the wheel off and the turn went to stand-in A.
  - A dropped: in grace, the crew count went 3 → 2, and the tyre was free again. Stand-in B took its part.
  - I lined up, did the nuts and lowered.
  - VERIFY waited for B (present) but not for A (gone).
- **Deferred:**
  - A came back after the tyre was fitted: Deferred, not counted.
  - A new stand-in joining after the repair: Deferred at once.
- **Grace:**
  - I finished (ORIENTATION COMPLETE, waiting for crew), then B disconnected unfinished.
  - The shift started 15.8 s later: Night Shift 01, my `CompletedVersion = 1`.
- No errors in Output.
- **Not tested:**
  - a real disconnect and rejoin through the lobby (Studio can't do it);
  - live DataStore saving across servers (Studio API access is off);
  - leaving during the evidence card or the CCTV.

## Phase 8: hand-off to the selected mode

- No code change was needed.
  - `TutorialService` calls `ShiftService.Start` once, guarded by `shiftStarted`. Every later `CheckDone` (leaves,
    grace timers) returns early.
  - `ShiftService.Start` reads `State.Mode`, which `MatchSessionService` sets from the lobby match before any
    character loads. The tutorial never touches it.
  - `EconomyService.BeginRun()` is only called inside `ShiftService.Start`, so it runs after the orientation.
  - `NEW_SHIFT_REMOTE` only starts a shift when one has ended, so a client can't start one during the orientation.

### Tested in Play (Endless)

- Setup: `State.Mode = Endless`, me as a returning player, plus a stand-in trainee.
- **During the orientation:** gate `Tutorial`, no `State.Shift`, the workshop bank still 0 (not the Endless start
  bank of 250), so `BeginRun` hadn't run. `Mode` stayed `Endless`.
- **After the last trainee was gone:**
  - gate `Trained`;
  - shift `Mode = Endless`, number 1, level 1, strikes 0/3;
  - bank 250 (`BeginRun` ran now);
  - HUD "ENDLESS NIGHT LV 1 · CUSTOMER 0 · STRIKES 0/3"; the Night Notice stayed shut.
- **Exactly once:** extra completion checks after the start (a stand-in added, left, dropped) didn't start anything
  again. Still number 1, one fresh start published.
- Night Shift: covered by the earlier runs (Shift 01, 3 customers, started once).
- **Output:**
  - no script errors;
  - "Request asset was not found" warnings for an image named `Apple-Logo-Png-Download`. Nothing in PlayerGui,
    Workspace or ReplicatedStorage references it, so it probably comes from Studio or a plugin.
- **Not tested:** Endless with a real trainee finishing the whole orientation. The hand-off code is the same one
  the Night Shift runs used.

## Phase 9: regression and final report

### Regression pass (2026-12-04, returning player, dead battery forced for the test, set back to `nil`)

- **Gate:** a returning player got gate `Shift`, and Night Shift 01 started after the intro.
- **Real customer (Murphy):**
  - went through `ShiftService.serveCar` (the split serve);
  - the dialogue offered all four answers, Decline included;
  - accepted → order No. 1 → bay;
  - the scanner diagnosed `DeadBattery`, the engine-bay prompt came on, and the battery procedure opened
    (`RepairStart` Battery, close-up camera). Backspace returned first person.
  - Called back unrepaired, then QUARANTINE was accepted on a real car.
- **Settle:** shift log row 1 (Quarantine, Normal, reputation −1, pay 0). `ShiftDebug Skip` ended the shift and
  the report showed.
- **Shift 02:** NEW SHIFT started Night Shift 02 with retail unlocked (`ShiftDebug Info`). Cleaning chores existed
  during the real shift (3).
- **During an orientation:**
  - no chores, no trash bags, no shoppers, no shift after 30 s;
  - the pause menu's Night Notice opened, and closing it changed nothing (same step, still no shift).
  - **Fixed:** the memo's button said "START SHIFT" there. During the orientation it now says "CLOSE [ENTER]" /
    "CLOSE" / "CLOSE [A]" (`TutorialConfig.COPY.Briefing`, `BriefingController.renderButton`).
- **Test switches after the runs:**
  - `ShiftConfig.FORCE_FAULT = nil`, `CUSTOMERS = 3`;
  - `AnomalyConfig.TEST_ANOMALIES` / `TEST_INDEX = nil`;
  - `TutorialConfig.ENABLED = true`, `REJOIN_GRACE = 90`.
- No script errors in any run.
- **Not re-run in this pass:** radiator, a full battery job to the end, staff mechanic and decoration, CCTV
  anomalies in a real shift.

### Final report

**Implemented and played in Studio:**
- the gate;
- the training job through the real services;
- all 12 steps;
- the CCTV demo and the evidence drill;
- economy and Director isolation;
- per-player milestones;
- the tyre rotation and mentor guard (with a stand-in trainee);
- save, restore, reset, disconnect grace and deferral (with stand-ins);
- the Endless / Night hand-off, exactly once;
- the Night Notice changes.

**Implemented, not played:**
- real 2–4 clients;
- a lobby rejoin;
- live DataStore saving (Studio API access is off, so ProfileStore ran in mock mode);
- phone and touch, gamepad;
- Lobby profile scripts: mirrored 2026-12-05 and loaded in a Lobby playtest; not played through a real teleport.

**Existing systems reused:**
- `ArrivalService`, `ShiftService` (serve split), `CustomerService`, `DialogueService`, `VehicleService` / physics
  arrival, `OrderService` + `WorkOrderUI`;
- `WorkshopService` (gauge, scanner, verify), `RepairService` (FIT THE WHEEL), `DecisionService`,
  `CashierService`, `ShopFrontService`;
- the CCTV / laptop UIs + `CctvAnomalyController`, `ObjectiveState` / `ObjectiveHighlight` / `ShiftController`;
- `RepairNotice`, the radio dialogue line, `PlayerDataService` / ProfileStore, `MatchSessionService` (mode, rejoin).

**Scripts changed** (backups in `ServerStorage.ScriptBackups.2026-12-04_BeforeTutorial`):
- `PlayerDataConfig`, `PlayerDataService`;
- `ShopServer`, `ShiftService`, `CustomerService`, `WorkshopService`, `RepairService`, `DecisionService`,
  `StaffService`, `HorrorService`, `AnomalyDirector`;
- `ObjectiveState`, `ShiftController`, `WorkOrderController`, `RepairController`, `BriefingController`,
  `ShopClient`, `ShopClientConfig`.

**New:**
- `ShopSystem.TutorialService`, `ShopSystem.TutorialHooks`, `Shop.TutorialConfig`;
- `ShopClient.TutorialController`, `StarterGui.OrientationUI` (Evidence, Card);
- `Shop.Remotes.TutorialAction`, `ServerStorage.TutorialDebug` (Studio only).

**Profile:** `Tutorial { CompletedVersion, LastCompletedAt, ProgressVersion, Checkpoint, Milestones }`.

### Acceptance criteria (from the brief)

| # | Criterion | Status |
|---|---|---|
| 1 | New players can't enter a real shift without the tutorial | ✅ solo; a trainee who misses part is deferred to next match (known limit) |
| 2 | Returning players skip it | ✅ |
| 3 | Intro cinematic intact | ✅ untouched; the gate waits for `IntroPhase = Done` |
| 4 | Tutorial starts only after the arrival | ✅ (+2 s) |
| 5 | Opens the workshop where needed | ✅ (skipped if already open); tested with the debug shutter hook, not the panel |
| 6 | Talks to a real training customer | ✅ |
| 7 | Reviews a real work order | ✅ |
| 8 | Inspects with real tools | ✅ |
| 9 | Completes FIT THE WHEEL | ✅ (real repair reports) |
| 10 | Verifies | ✅ |
| 11 | Calls the customer back | ✅ |
| 12 | Normal Release | ✅ |
| 13 | CCTV-only event | ✅ |
| 14 | Quarantine evidence drill | ✅ |
| 15 | Individual completion tracking | ✅ (stand-in) |
| 16 | One shared scenario, no duplicate customers | ✅ by design; one car and one customer seen in every run |
| 17 | Returning player can't bypass a new player | ✅ (stand-in) |
| 18 | Progress in the existing ProfileStore | ✅ in mock mode; live saving not verified |
| 19 | No real shift statistics | ✅ no shift, log, or `RecordShift` during the tutorial |
| 20 | No money or rewards | ✅ bank and stock unchanged, no coins, no trash bag |
| 21 | Real shift starts at the right state | ✅ Shift 01 |
| 22 | Endless stays Endless | ✅ (stand-in) |
| 23 | Normal 3-customer shift and anomalies after | ✅ shift Total 3, Director seeded at start |
| 24 | No skip or client completion exploit | ✅ by design: no skip button; the client can only report "opened order" and an answer the server checks |
| 25 | No new errors or regressions | ✅ in the paths above; not every system was re-played |

### Brief's test list

| Test | Status |
|---|---|
| 01 first-time solo | ✅ three full runs |
| 02 returning | ✅ |
| 03 mid-tutorial disconnect | ⚠ grace, reattach and restore with stand-ins; not a real lobby rejoin |
| 04 persistence | ⚠ mock store only |
| 05 two new players | ⚠ one real player + a stand-in |
| 06 four new players | ❌ not run (the rotation supports 4) |
| 07 mixed party | ⚠ me as returning + a stand-in |
| 08 shift isolation | ✅ |
| 09 Endless | ⚠ hand-off with a stand-in |
| 10 Night Notice | ✅ |
| 11 cross-platform | ❌ not run |
| 12 regression | ⚠ partial (see above) |

## Not done / not tested yet

- **Co-op:** built and tested with the stand-in (above); a real multi-client session is still needed.
- **Rejoin:** grace, reattach, deferral and restore were tested with stand-ins; a real lobby rejoin wasn't. Two
  known limits:
  - a trainee who rejoins after the real shift started can't be put back into a tutorial;
  - a deferred trainee plays that shift unfinished and finishes next match.
- **Endless:** the hand-off was tested with a stand-in trainee; a full trainee run in Endless wasn't.
- **Persistence:** Studio API access is off, so ProfileStore ran in mock mode. Saving across sessions wasn't
  verified.
- **Other:**
  - Phone and gamepad weren't tested (the evidence card selects RELEASE first on gamepad).
  - Pause menu and reset mid-step weren't tested.
  - The arrival route needs the shop open; a stuck car has no tutorial-specific recovery yet.
- **Lobby place:** profile scripts mirrored 2026-12-05 (hashes match). Save the Lobby place before an end-to-end
  teleport test.
