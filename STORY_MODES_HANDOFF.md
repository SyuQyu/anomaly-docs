# Story nights and difficulty modes (2026-12-16, Pandu + Claude, saved Gameplay v752 + Lobby v528, not published)

The lobby car now picks a difficulty instead of a plain "night shift". Each difficulty is a short run of nights.
Each night has a customer quota, a mistake limit and a closing time. Losing one night ends the run.

## Owner's decisions

- Lobby modes: Easy = 3 nights, Medium = 4, Hard = 5. Endless stays as it was.
- Anomalies are in every night. Numbers per night scale with difficulty.
- Every job type (tire, battery, radiator, polish) can show up from night 1. Nothing unlocks later.
- A wrong call is a strike: releasing an anomaly car, or holding a normal car. Too many strikes and the night is lost.
- Serve at least N customers before closing time, or the night is lost.
- Lost night = NIGHT FAILED report with BACK TO LOBBY. The run starts again from night 1 next time.
- Last night cleared = SHIFT COMPLETE report with BACK TO LOBBY.

## Where things live

| What | Where |
| --- | --- |
| Mode list (contract, must match in both places) | `ReplicatedStorage.Matchmaking.MatchConfig`: `MODES = { "Easy", "Medium", "Hard", "Endless" }`, `MODE_DEFAULT = "Easy"` |
| Lobby button labels | Lobby `ReplicatedStorage.Matchmaking.LobbyCopy` `Hud.Modes` |
| Per-night numbers, fault weights, all story wording | Gameplay `ReplicatedStorage.Shop.StoryConfig` |
| Night logic (quota, strikes, closing, verdict) | `ShopSystem.ShiftService` |
| Story notices (strike, closing, failed, passed, won) | `ShiftShared.COPY.Notices.Story*` |
| HUD and report | `ShopClient.ShiftController` (countdown tick `ShopClientConfig.STORY_TICK`) |

An old match record with mode `"Shift"` is not a valid mode any more, so it falls back to `MODE_DEFAULT` (Easy).
`MatchConfig` hash after the edit: 2028148158 in both places.

## Night table (StoryConfig.DIFFICULTIES)

Customers / quota / strikes allowed / anomaly cars (min-max) / minutes open

| Night | Easy | Medium | Hard |
| --- | --- | --- | --- |
| 1 | 5 / 5 / 2 / 1 / 20 | 5 / 5 / 2 / 1 / 20 | 6 / 6 / 1 / 1-2 / 20 |
| 2 | 5 / 5 / 2 / 1 / 20 | 6 / 5 / 2 / 1-2 / 22 | 6 / 6 / 1 / 2 / 22 |
| 3 | 6 / 5 / 1 / 1-2 / 22 | 6 / 6 / 1 / 1-2 / 22 | 7 / 7 / 1 / 2 / 24 |
| 4 | | 7 / 6 / 1 / 2 / 25 | 7 / 7 / 1 / 2-3 / 25 |
| 5 | | | 8 / 7 / 1 / 2-3 / 26 |

One player alone gets 5 more minutes than the table (`StoryConfig.SOLO_MINUTES`).

Updated 2026-12-29 (+2 customers, +2 quota, same minutes as before). If the planned cars are done and the quota is not full, more cars come until closing. The anomaly count is for the first `Core` cars (customers - 2);
the last 2 cars are each an anomaly 25% of the time. When the quota is full the crew votes: end the night or keep going
until closing (`NightVoteShared`, `NightVoteService`).

"Strikes" is the limit: reaching it loses the night. Fault weights per difficulty are in `Faults`
(Hard leans on radiators).

## Other changes that came with it

- Radiators no longer need Parts Rack II (`RepairConfig.FAULTS` and `TycoonConfig.PARTS` MinRack 1). Start stock has
  2 radiators, Rack I holds 8 parts (was 6).
- Retail shoppers come from night 1 (`ShiftConfig.RETAIL_UNLOCK_SHIFT = 1`).
- Each night opens with an owner radio line (`StoryConfig.COPY.Radio`).
- `AnomalyService.AnomalousIndices(rng, customers, min, max)` takes optional per-night limits.
- Admin Skip still works while the shop is closed (it used to wait for the shutter).
- The tutorial Note no longer says the retail shop opens in Shift 02.

Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeDifficultyModes` in both places.

## Delayed payoff for a wrong release (2026-12-16, saved v755, not published)

From JUMPSCARE_RESEARCH.md point 2. If an anomaly car was released this night, the night does not end quietly.
- When the night ends (closing, quota, or failed on strikes), every player gets the `Payoff` scare before the report.
- The figure from the released anomaly stands about 3 studs behind you. The room goes almost silent and a whisper
  plays.
- When you turn and look at it, it lunges. If you don't turn within 9 s, it lunges anyway.
- Then the notice reads "<customer>'s car came back. Something was still in it." and the normal night verdict follows.
- Wrong quarantines stay scare-free (they only cost a strike).

**Code and config**
- `ShiftService`:
  - `settle` sets `shift.Escaped = order.Customer` on a released anomaly.
  - `run` fires `HorrorService.Scare(player, Config.PAYOFF_KIND)` and waits `PAYOFF_SECONDS` (13) before the
    verdict notice.
  - Admin Skip turns the payoff off.
- `ShiftConfig.PAYOFF_KIND`, `ShiftConfig.PAYOFF_SECONDS`.
- `ShiftShared.COPY.Notices.StoryEscaped`.
- `HorrorShared`:
  - `KINDS.Payoff` (`Behind = true`, no tell, no slow approach).
  - `PAYOFF`: `DISTANCE` 3.2, `MIN_DISTANCE`, `FOLLOW`, `LOOK_DOT` 0.6, `WAIT` 9, `SOUND`, `DUCK`.
- `HorrorController.behindStage`:
  - Places the figure behind the camera. It pulls in if a wall is there, and follows if you walk away while it is
    behind you.
  - Breaks when you look at it, then runs the normal lunge.
- Backup: `ServerStorage.ScriptBackups.2026-12-16_BeforeDelayedPayoff`.

**Tested** in Play after skipping the tutorial, by firing `HorrorService.Scare(player, "Payoff")` from a temp Script:
- The figure (Killer_08) appeared 3.2 studs behind the camera.
- After 2.5 s it was moved into view, and the lunge started that frame (0.5 s on screen, then black).
- The first try, without skipping the tutorial, placed it in front, because the tutorial camera looked at the
  player. Placement now uses the camera position.
- No new console errors.

**Not tested:**
- The server path: a real wrong release followed by the end of the night. It is compile-checked only, because the
  only debug command (Skip) turns the payoff off.
- The 9 s timeout lunge.
- Co-op: every player gets the scare, even ones who did not make the call.

## Tested (Studio, solo)

- Gameplay: skipping the tutorial started Easy night 1 with 3 customers, quota 3, 3 strikes and 20 minutes. The HUD
  showed `EASY · NIGHT 1/3` and `SERVED 0/3 · STRIKES 0/3 · 19:47 LEFT`, counting down.
- Admin Skip ended night 1 as Passed: the report said NIGHT 1 CLEARED with a NEXT NIGHT button. NEXT NIGHT started night 2.
  A car customer arrived on night 2.
- A Failed state written by hand showed NIGHT FAILED, the note QUOTA MISSED 1/3 and a BACK TO LOBBY button.
- Lobby: the car's mode button cycles EASY · 3 NIGHTS, MEDIUM · 4 NIGHTS, HARD · 5 NIGHTS, ENDLESS NIGHT, and the
  text fits.
- No new console errors.

- Lobby to gameplay teleport (after saving): picked Medium and pressed START. Gameplay arrived with `Mode = Medium`,
  and night 1 of 4 started with quota 3 and 3 strikes.

## Not tested yet

- The teleport with Easy, Hard and Endless (only Medium was run).

- Reaching the strike limit for real, a real quota miss at closing time, the SHIFT COMPLETE ending, and BACK TO LOBBY
  firing the return.
- Co-op.

## Known risk

Car customers wait until no shopper is waiting or buying (`RetailCustomerService.WaitUntilEmpty`, up to 200 s). That time
comes out of the night's closing clock. Since 2026-12-24 a shopper who is already leaving no longer counts, so a shopper
stuck on the way out cannot hold up the night.
