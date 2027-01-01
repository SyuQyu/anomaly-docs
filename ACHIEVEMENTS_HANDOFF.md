# Achievements in the lobby (2026-12-24, Pandu + Claude)

The lobby has an Achievements screen. Open it with the **Awards** button (medal) in the bottom bar. Saved Lobby v601, not published.

The same list is also in every player's profile (click a name in the crew list): [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md).

## What the player sees

- One card per achievement, a count ("2/9") and a progress bar.
- Unlocked: icon, name and a gold edge. Locked: a "?", the name as "? ? ?", and the description as a hint.
- The line at the bottom says that each achievement is also a badge, or that the badges did not load.

## The list

| Achievement | Badge id | Unlocked when |
|---|---|---|
| Met Bang Windah | 2041460329136668 | The player owns the badge |
| Met MrBeast | 319555524931412 | The player owns the badge |
| Met IShowSpeed | 1496229862745500 | The player owns the badge |
| Met Banana Cat | 153171553881511 | The player owns the badge |
| Clean Books | 3535020283331750 | `Endings` has `CleanBooks`, or the player owns the badge |
| Still Standing | 3356488590052634 | `Endings` has `StillStanding`, or the badge |
| It Got Out | 2637051806582681 | `Endings` has `ItGotOut`, or the badge |
| Taken | 1071268284996922 | `Endings` has `Taken`, or the badge |
| Off Air | 2731273205118255 | `Endings` has `OffAir`, or the badge |
| The Last Goodbye | 3986505218343114 | `Endings` has `LastGoodbye`, or the badge |

## Where (lobby place)

| What | Where |
|---|---|
| List, wording, timings | `ReplicatedStorage.AchievementConfig` |
| Names of the endings | `ReplicatedStorage.EndingBoardConfig.TITLES` (the ending wall board uses the same names) |
| Screen code | `LobbyClient.AchievementScreen` |
| Screen | `StarterGui.AchievementScreen`, made from `LeaderboardScreen`. One `CardTemplate`, cloned per line in the list |
| Button | `LobbyHud.BottomBar.AwardsButton`, icon `109936212824402` (drawn by `art/guest-event/make_awards_icon.py`) |

- The screen only shows things. It gives no badge and no reward, so there is no server code and no remote.
- Badges are read with `BadgeService:GetUserBadgesAsync` when the screen opens, at most once per 30 s (8 s after a failure).
- Ending badges are awarded in Gameplay (`StoryConfig.ENDING_BADGES`), guest badges in Gameplay (`GuestConfig`). The ids are written in both places,
  so change both.

## Add an achievement

1. The owner approves, because badges are public and cannot be deleted. Create the badge.
2. Award it in the Gameplay code.
3. Add one line to `AchievementConfig.LIST`: `Badge`, `Title`, `About`, `Icon` (and `Ending` if it is an ending). The card, the count and the bar follow.
   Keep `About` under about 55 characters, so it fits on two lines.
4. Look at the medals in the profile too: there is room for 10. [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md), "Medals".

## Tested in Play (2026-12-24)

- PC: a real click opens it. 2/7, which matches the two badges the test account owns (It Got Out, Off Air). All 7 icons load.
- Endings that change while the screen is open: 2/7 to 5/7 and back. An unknown ending key is ignored.
- Closes with X and with the gamepad B key. The HUD, coins and crew list come back.
- After a respawn: still one screen and 7 cards.
- Badges that fail to load (wrong id on purpose, put back after the test): the line says so, and endings still count.
- Galaxy A06 size (705 x 338): opens from the button, all text fits (12.7 px and up), the list scrolls to the end. The X is 32 px, the same as on Leaderboard.
- The bar labels on the A06 are 11.5 px now (seven buttons instead of six).
- All ids, names, descriptions and icons in the config match the badges on Roblox. No errors from this code in the console.
- After the guest badges got their new names and icons (same day, PC): the test account owns both, the screen shows 4/7, both cards are open with the
  new icons.
- With IShowSpeed and Banana Cat (9 achievements): 4/9 on PC with the two new ones locked, 6/9 on the Galaxy A06 size after the test account got
  them. All four guest icons show, all text fits, 9 cards. Roblox approved both new icons.

**Not tested:** a badge awarded by a live server, a real phone, a real gamepad (there is no gamepad focus on the button), the Rejoin button in the wider bar.

Backup: `ServerStorage.ScriptBackups.2026-12-24_BeforeAchievements` (`LobbyClient`, `LobbyHud`).
