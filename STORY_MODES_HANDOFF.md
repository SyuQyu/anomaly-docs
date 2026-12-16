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
| 1 | 3 / 3 / 3 / 1 / 20 | 3 / 3 / 3 / 1 / 20 | 4 / 4 / 2 / 1-2 / 20 |
| 2 | 3 / 3 / 3 / 1 / 20 | 4 / 3 / 2 / 1-2 / 22 | 4 / 4 / 2 / 2 / 22 |
| 3 | 4 / 3 / 2 / 1-2 / 22 | 4 / 4 / 2 / 1-2 / 22 | 5 / 5 / 2 / 2 / 24 |
| 4 | | 5 / 4 / 2 / 2 / 25 | 5 / 5 / 1 / 2-3 / 25 |
| 5 | | | 6 / 5 / 1 / 2-3 / 26 |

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

Car customers wait for retail shoppers to leave (`RetailCustomerService.WaitUntilEmpty`, up to 200 s). In one test a
shopper took over 2 minutes in LeavingStore. That time comes out of the night's closing clock.
