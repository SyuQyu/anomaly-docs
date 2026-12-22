# Leaderboard plan (2026-12-22, Aizu + Claude)

Status: **proposed, nothing built yet.** Waiting for the owner's go-ahead.
Checked for this plan: the Lobby place (code and boards) and this repo. The Gameplay place was not open, so everything
said about its code comes from PROGRESS.md and must be read again before editing.

## What already exists

| Piece | State |
| --- | --- |
| Endless score, all time | OrderedDataStore `ANOM_EndlessBest_v1` (`MatchConfig.ENDLESS_BOARD_STORE`), key = UserId, keeps the best |
| Writer | Gameplay `ShopSystem.EndlessBoardService.Submit`, called by `ShiftService` when a run ends |
| Lobby board | `Workspace.EndlessBoard`, top 5, refreshed every 60 s by `ServerScriptService.EndlessBoard.EndlessBoardService` |
| Story results | `Workspace.EndingBoard` (personal, 5 endings) and badges. Not a ranking |
| Saved per player | `Endless.Best/Runs`, `Shift.Completed/BestCash/TotalCash/Xp/Level`, `Endings`. No anomaly count |

**Bug to fix first:** the lobby board says "Most **nights** survived" and "12 **NIGHTS**", but the saved number is
**cars served** in one Endless run (`RecordEndless(player, served)`; the original design also says customers served).

## What we rank

| Board | Score | Why |
| --- | --- | --- |
| **ENDLESS NIGHT** (main) | Most cars served in one run | It is the mode made for records, and the data already exists |
| **ANOMALIES CAUGHT** | Real anomalies you quarantined, all modes | It is what the game is about, and Easy players can climb too |

Each board has **THIS WEEK** and **ALL TIME**. The week resets Monday 00:00 UTC, so new players have a chance.

Not ranked, on purpose:
- **Level, cash, coins:** the 2x XP / 2x Coins passes and big tips would let players buy a rank.
- **Story runs:** every player has the same few nights, so scores would tie. Endings and badges already cover it.
- **Speed:** it would push players to skip inspecting cars.

## Rules for a fair score

- Only the server writes scores, once per run, and only if the new score is higher (weekly and all time).
- In co-op every player gets credit only for cars finished **while they were in the server**, so joining for the last car
  gives 1, not the crew's total. An anomaly counts for everyone present.
- Leaving or disconnecting still submits what that player had. Today only a finished run is known to submit.
- Not counted: cars with the `Training` attribute, and any run where an admin command (skip, force anomaly, grants)
  was used.
- Endless "served" should count only right calls, as story nights do since 2026-12-20. **Check in Gameplay first**: if
  wrong calls count today, old all-time scores can be up to 2 or 3 cars too high. Keep them.
- Studio uses its own `DEV_` store names, so tests never reach the real board.

## What players see (Lobby)

1. **Wall board** (the existing one, dark panel): top 5 of Endless this week, top 3 discs orange, score "12 CARS".
2. **Press E / tap the board** to open a full panel in the lobby panel style (151515, Builder Sans, wave pattern, red X):
   - tabs ENDLESS / ANOMALIES and a THIS WEEK / ALL TIME switch;
   - top 50 in a scrolling list: rank, avatar picture, name, score;
   - **your own row pinned at the bottom** ("YOU  #23  14 CARS", or "100+" when outside the top 100);
   - "Resets in 3d 4h" on the weekly view, and an empty state that says how to get on the board.
3. **After an Endless run** (Gameplay shift report): "NEW BEST" and the weekly rank, if there is one.

Roblox now has built-in Friends / Global leaderboard tabs, but they live in Roblox's player list, which the lobby hides
in favour of our crew list. So we keep our own panel. The Endless store already has the format Roblox needs, so
the owner can still register it in Creator Hub later.

## Technical outline

| Part | Where |
| --- | --- |
| Store names, week maths, board list, sizes | new `ReplicatedStorage.Matchmaking.LeaderboardConfig`, identical in both places. `MatchConfig` stays unchanged |
| Weekly stores | `ANOM_EndlessWeek_v1_<week>`, `ANOM_AnomalyWeek_v1_<week>`; all time `ANOM_AnomalyTotal_v1`; key = `tostring(UserId)` |
| Anomaly total | new profile field `Stats.Anomalies` in `PlayerDataConfig.TEMPLATE` + `sanitize`, both places |
| Writing | Gameplay `EndlessBoardService` grows into `LeaderboardService`; hooks in `ShiftService` settle / run end / player leaving |
| Reading | Lobby service reads top 100 per list, caches it, and sends it to clients. One reader per server, never per player |
| Panel | `StarterGui.LeaderboardUI` + `LobbyClient.LeaderboardScreen`, one row template, `PanelFit` / `PanelKit`, tag `UISound` |

- Every DataStore call is in `pcall`; on failure the last good list stays up.
- Phones: rows are created once and reused, avatar pictures load only while the panel is open, no per-frame work.

## Build order

1. **Lobby panel + label fix.** Fix "nights" to "cars", build the panel with Endless / All time from the store we already
   have. No Gameplay change.
2. **Scoring in Gameplay.** Shared config, weekly Endless, anomalies caught, fairness rules, "NEW BEST" on the report.
   Then turn on the other tabs. Both places must be published together.
3. **Later, if wanted.** Friends filter, a name title for last week's top 3 (cosmetic, no coins).

## Tests

- Studio has no DataStore access here, so: a fake in-memory store for ties, week change, lower score, empty list and
  read failure; long names; 100 rows; the iPhone and Galaxy A06 simulators (text 12 px or more).
- Needs a live server: real writes and reads, two players where one joins late and one leaves early, a full Endless run
  to 3 strikes.

## Owner decisions (default in bold)

1. Boards: **Endless + Anomalies caught**, or Endless only.
2. Weekly reset: **yes**, or all time only.
3. Reward for the weekly top 3: **none at first, a cosmetic title later**. Coins are not recommended: they invite cheating.
