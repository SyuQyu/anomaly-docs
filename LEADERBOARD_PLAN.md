# Leaderboard plan (2026-12-22, Aizu + Claude)

Status: **proposed, nothing built yet.** Waiting for the owner's go-ahead.

**Owner's correction (2026-12-22):** Endless mode is not made yet, and the lobby has no leaderboards besides the two
boards on the wall. So this plan uses the story nights only (Easy, Medium, Hard). Endless joins when the mode is ready.

Checked for this plan: the Lobby place (code and boards) and this repo. The Gameplay place was not open, so everything
said about its code comes from PROGRESS.md and must be read again before editing.

## The two boards we have

| Board | Today | In this plan |
| --- | --- | --- |
| `Workspace.EndlessBoard` | Ranks an Endless score, top 5. Nothing to show while the mode is not made | Becomes the **leaderboard** for the story nights |
| `Workspace.EndingBoard` | Personal: which of the 5 endings you found | Stays as it is. It is not a ranking |

No new wall board is needed.

## What we rank

| Ranking | Score | Why |
| --- | --- | --- |
| **NIGHTS SURVIVED** (shown on the wall) | Story nights you cleared, added up over every run | Easy to understand, and every mode counts |
| **ANOMALIES CAUGHT** | Real anomalies the shop quarantined while you were there | It is what the game is about. Hard has more anomalies, so harder modes climb faster |

Each has **THIS WEEK** and **ALL TIME**. The week resets Monday 00:00 UTC, so new players have a chance.

Not ranked, on purpose:
- **Level, cash, coins:** the 2x XP and 2x Coins passes would let players buy a rank.
- **Best single run:** a run is only 3 to 5 nights, so almost everyone would tie.
- **Speed:** it would push players to skip inspecting cars.

## Rules for a fair score

- Only the Gameplay server writes scores: once per player at the end of each night.
- A night counts only if **that night** was cleared (quota met, no failure). A run can end as `Won` even when its last
  night was lost, so we use the night's own result, not the run's.
- In co-op a night counts for players who were there from its start to its end. An anomaly counts for everyone in the
  server when the car is quarantined.
- Quarantining a normal car gives nothing. It already costs a strike.
- Not counted: tutorial cars (attribute `Training`), and any run where an admin command was used.
- Leaving early keeps the anomalies already caught, but not the unfinished night.
- Both scores start at 0 for everyone. Older nights were never saved.
- Studio uses its own `DEV_` store names, so tests never reach the real board.

## What players see (Lobby)

1. **Wall board** (same dark panel): NIGHTS SURVIVED, this week, top 5, score "12 NIGHTS". The current wording fits.
2. **Press E or tap the board** to open a full panel in the lobby panel style (151515, Builder Sans, wave pattern, red X):
   - tabs NIGHTS / ANOMALIES and a THIS WEEK / ALL TIME switch;
   - top 50 in a scrolling list: rank, avatar picture, name, score;
   - **your own row pinned at the bottom** ("YOU  #23  14 NIGHTS", or "100+" outside the top 100);
   - "Resets in 3d 4h" on the weekly view, and an empty state that says how to get on the board.
3. **On the shift report** (Gameplay, later): a small line with what this night added.

Roblox has built-in Friends / Global leaderboard tabs, but they live in Roblox's player list, which the lobby hides in
favour of our crew list. So we keep our own panel. The all-time stores use the format Roblox needs (one number per
UserId), so the owner can still register one in Creator Hub later.

## Technical outline

| Part | Where |
| --- | --- |
| Store names, week maths, list sizes, wording | new `ReplicatedStorage.Matchmaking.LeaderboardConfig`, identical in both places. `MatchConfig` stays unchanged |
| All-time stores | `ANOM_NightsTotal_v1`, `ANOM_AnomalyTotal_v1`, key = `tostring(UserId)` |
| Weekly stores | `ANOM_NightsWeek_v1_<week>`, `ANOM_AnomalyWeek_v1_<week>`, same key |
| Saved totals | new profile field `Stats = { Nights, Anomalies }` in `PlayerDataConfig.TEMPLATE` + `sanitize`, both places |
| Writing | new Gameplay `ShopSystem.LeaderboardService`, called from `ShiftService` when a car is settled and when a night ends |
| Reading | the lobby `EndlessBoardService` is replaced by a `LeaderboardService`: top 100 per list, cached, one reader per server |
| Panel | `StarterGui.LeaderboardUI` + `LobbyClient.LeaderboardScreen`, one row template, `PanelFit` / `PanelKit`, tag `UISound` |

- Every DataStore call is in `pcall`; on failure the last good list stays up.
- Phones: rows are created once and reused, avatar pictures load only while the panel is open, no per-frame work.
- `ANOM_EndlessBest_v1` and its Gameplay writer are left alone for when Endless is made.

## Build order

1. **Gameplay: count and save.** Shared config, `Stats`, the four stores, the fairness rules. This goes first because no
   nights or anomalies are saved today, so a board would be empty without it.
2. **Lobby: wall board and panel.** Switch the wall board to NIGHTS SURVIVED and build the panel, tested with fake rows.
3. **Publish both places together** (owner), then check with real players.
4. **Later:** an Endless tab when the mode is made, the report line, a friends filter, a cosmetic title for the weekly
   top 3 (no coins: they invite cheating).

## Tests

- Studio has no DataStore access here, so: a fake in-memory store for adding up, ties, week change, empty list and read
  failure; long names; 100 rows; the iPhone and Galaxy A06 simulators (text 12 px or more).
- Needs a live server: real writes and reads, two players where one joins mid-night and one leaves early.

## Owner decisions (default in bold)

1. Rankings: **Nights survived + Anomalies caught**, or only one of them.
2. Weekly reset: **yes**, or all time only.
