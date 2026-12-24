# Player profile in the lobby (2026-12-24, Pandu + Claude)

Click a name in the CREW list and that player's profile opens: stats, level and achievements. Saved Lobby v601, not published.

## What the player sees

Second design (v2, same day), because the first one looked plain. Three columns:

- **Middle:** the player's own character in 3D with its idle animation. Drag to turn it. The head sticks out over the top edge. Behind it are the
  player's banner and a glow in their class colour (gold without a class). Tag pill (ADMIN, NIGHT OWL, YOU) at the feet.
- **Left:** name in the player's name style, @username, level badge, class, XP bar. Below that the achievements as round medals: unlocked ones first
  with a gold ring, locked ones as `?`, and a count (`4/9`). Hover or tap a medal to read its title and text in the card below.
- **Right:** a ring with the share of right calls (`89%`, `143/161`; `-` when there are none yet), then 7 rows: shifts, anomalies, nights, cars
  fixed, perfect runs, time on shift, best endless.
- The ring and the XP bar fill up when the screen opens. With Reduce Motion they are full at once.
- **Ideas came from:** the Dribbble shot "Game Character Data Dashboard Web UI" by Visual Data Kev and the YouTube video "Roblox Profile UI Showcase"
  by RYVN Studios. Only the layout idea was used, no assets.
- **Close:** the X, Escape or gamepad B. It also closes when the player on screen leaves the server.

## Where (lobby place)

| What | Where |
|---|---|
| Which stats, wording, timings | `ReplicatedStorage.ProfileConfig` (`STATS`, `COPY`, `LOOK`) |
| Screen code | `LobbyClient.ProfileScreen` |
| 3D character (copy, camera, drag, idle) | `LobbyClient.AvatarStage`. Numbers are attributes on `Panel.Avatar`: `FieldOfView`, `Turn`, `Rise`, `Room`, `DragSpeed` |
| Screen | `StarterGui.ProfileScreen`: `RowTemplate` per stat, `MedalTemplate` per achievement |
| Colours | Class colour from `ClassAwakeningConfig` through `NamePlate.Accent`; the colour without a class is the attribute `Accent` on `Panel` |
| Glow picture | `rbxassetid://128011698655271`, drawn by us (`art/profile-v2/make_glow.py`) |
| Click on a row | `PlayerListUI.Panel.RowTemplate.Open`, handled in `PlayerListClient` |
| Banner, class and tag text, shared with the crew list | `LobbyClient.NamePlate` |
| Another player's badges | `ServerScriptService.Achievements.BadgeLookupService`, remote `PlayerData.Remotes.GetPlayerBadges` |
| The achievements | `ReplicatedStorage.AchievementConfig`, the same list as the Awards screen |

- The 3D character is a copy that exists only while the screen is open. Scripts, sounds, tools and name tags are removed from it. If the character has
  not loaded, the Roblox avatar picture is shown instead.
- The camera inside the ViewportFrame is made by code: a camera saved in `StarterGui` does not arrive at the player.
- `UITextSizeConstraint` does not shrink with `UIScale`. Keep `MinTextSize` at 8 on this screen, or text is cut off on phones.
- The screen only reads. Stats are attributes that `PlayerDataService.render` puts on every player, so other clients can see them.
- Badges of another player have to be read on the server. The remote takes a Player who is in the server, has a time gap per caller, and the
  service keeps the answer for a while. Numbers: `AchievementConfig.LOOKUP`.

## New saved data: right and wrong calls (both places)

- `PlayerDataConfig.TEMPLATE.Calls = { Right, Wrong }`, attributes `CallsRight` and `CallsWrong`. Also new as attributes: `Shifts`, `EndlessRuns`.
- The only writer is `PlayerDataService.RecordCall(player, right)`. Gameplay calls it from `LeaderboardService.CarSettled`, for everybody in the crew.
- Right = an anomaly that was not released, or a normal car that was released (`ShiftShared.RightCall`). Declined cars do not count, and nothing
  counts after an admin command that switches the scores off.
- **Story nights only.** Endless calls are not counted, the same as the leaderboards (`NightStarted` only runs when the mode is not Endless).
- **Everybody starts at 0.** Old calls were never saved, so they cannot be filled in.
- `PlayerDataConfig` and `PlayerDataService` differ between the two places. Make the same edit in each, never copy the whole file over.

## Add a stat

Add one line to `ProfileConfig.STATS`: `Attribute` (a number on the player), or `Board` (a leaderboard key), plus `About` (short, one line) and `Icon`. There is
room for seven rows. For an eighth you need to make room first. The right calls ring is separate: `ProfileConfig.CALLS`.

## Medals

- `Panel.Who.Awards.List.UIGridLayout`: cells of 48 with a gap of 8 x 14, so 5 per row and **room for 10**. With 11 the list starts to scroll.
- It was 58 with 13 x 11 (4 per row, room for 8) until there were 9 achievements. A medal is about 25 px on the Galaxy A06 now, so do not make
  them smaller.

## Tested in Play (2026-12-24, with test values)

- PC (v2): a click on the row opens it, dragging turns the character, hover on a medal changes the card, X closes it and the copy is removed.
- With class Wrath and Gluttony, with the ANOMALY banner, and without a character (picture instead).
- Galaxy A06 size (705 x 338, v2): opens from the CREW button and the row, tap on a medal, drag, X. All text fits, normal text is 12 px or more. Very long
  names and very big numbers shrink below that.
- 9 medals, on PC and on the A06 size: 5 + 4, no scrolling, each tap selects the right medal.
- Gameplay: `RecordCall` through `CarSettled` in all four cases (two right, two wrong), and nothing is counted before the night starts.
- **Clicks in the A06 simulator land 47 px too far left** when a test tool sends them. Add 47 to X. It is not a bug in the UI.

**Not tested:** opening another player's profile and the close when they leave (needs two players), a real phone, a real gamepad, saving in a live
server, a whole night that ends with the counts in the lobby.

Backup: `ServerStorage.ScriptBackups.2026-12-24_BeforeProfile` (both places; also for the Night Owl car). The first design is in
`2026-12-24_BeforeProfileV2` (lobby).
