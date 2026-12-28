# Leaderboards (built 2026-12-23, Aizu + Claude)

Status: **built in both places, saved, not published.** Lobby v579, Gameplay v829. Publish both together.
Real DataStore reads and writes are not tested: Studio has no API access here.
Since 2026-12-28 (Lobby v633) all five are on real boards in the lobby, not only Nights.

Owner decisions: use all five leaderboards, and the story nights only. Endless mode is not made yet, so nothing here
depends on it. `Workspace.EndingBoard` is personal (which endings you found) and is not a ranking.

## The five leaderboards

| Id | Name | +1 when |
| --- | --- | --- |
| `Nights` | Nights Survived | a story night is cleared and you were there from its start to its end |
| `Anomalies` | Anomalies Caught | a real anomaly is quarantined while you are in the server |
| `Perfect` | Perfect Runs | the whole run is won with no strike and no failed night, and you were there for every night |
| `Cars` | Cars Fixed | a normal car is released while you are in the server |
| `Playtime` | Playtime | each minute of a running night while you keep moving (stops after about 3 minutes standing still) |

Each has THIS WEEK and ALL TIME. The week resets Monday 00:00 UTC.

## Fairness rules

- Only the Gameplay server counts and writes. The player's profile is the source of truth; the stores are a copy of it.
  The profile is saved with ProfileStore (a community module on top of Roblox's DataStore). It cannot sort players, so the ranking copy is Roblox's `OrderedDataStore`.
- Since v633 the lobby also corrects that copy: on each read it compares the list with the profiles of the players in that server (`matchProfiles`).
- Tutorial cars (attribute `Training`) never count.
- Once an admin action from `LeaderboardConfig.TAINT_ADMIN` is used, that server stops counting.
- Leaving early keeps the cars already counted, but not the unfinished night.
- Everyone starts at 0: older nights were never saved.
- Not ranked on purpose: level, cash and coins (the 2x passes would sell a rank).

## Where it lives

| Part | Path |
| --- | --- |
| Shared config, **identical in both places** | `ReplicatedStorage.PlayerData.LeaderboardConfig` |
| Counting and writing (Gameplay) | `ServerScriptService.ShopSystem.LeaderboardService`, called by `ShiftService` and `Admin.AdminServer` |
| Saved totals | `PlayerDataService.AddScore` in the profile |
| Reading (Lobby) | `ServerScriptService.Leaderboard.LeaderboardService`: top 100, cached 90 s, retry 20 s; last good list stays up |
| Panel (Lobby) | `StarterGui.LeaderboardScreen` + `LobbyClient.LeaderboardScreen`; colours, icons and wording in `ReplicatedStorage.PlayerData.LeaderboardLook` |
| Wall boards (Lobby) | `Workspace.Leaderboards.<Id>`: tag `LeaderboardWall`, attribute `Board`; run by `LobbyClient.LeaderboardWall` since v666: scroll with the wheel or a finger, week / all time are buttons, own rank at the bottom (`LeaderboardLook.WALL`). The board part needs `CanQuery = true` |
| Ways in | the boards themselves (no prompts since v666) and `LobbyHud.BottomBar.RanksButton` for the big panel |
| Test hook | `LeaderboardService.SetStore(read, write)`: call it from a script inside Play, the command bar has its own copy of the module |

- Stores: `ANOM_LB_v1_<Id>_All` and `ANOM_LB_v1_<Id>_W<week>`, key = UserId. In Studio every name starts with `DEV_`.
- The panel shows the top 50 and your own row at the bottom.
- Icon source: `art/leaderboard-icons/`.

## Needs a live test after publishing

1. Clear a night, go back to the lobby: is the score on the list and on the wall board?
2. Two players: one joins in the middle of a night, one leaves early.
3. The weekly reset on a Monday.

## Later

- An Endless leaderboard when the mode is made, a "what this night added" line on the shift report, a friends filter.
