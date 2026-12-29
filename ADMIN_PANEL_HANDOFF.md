# Admin panel + announcements (Lobby and Gameplay)

Built 2026-12-09 (Syu + Claude). Both places have the same shape. Saved as Gameplay v598 and Lobby v307, not published.

## Since 2026-12-29: new Lobby panel and match visits

- **Lobby panel:** `StarterGui.AdminScreen` + `LobbyClient.AdminScreen` (a side screen like Settings). Tabs, wording, colours and buttons are in the Lobby's `AdminConfig` (`TABS`, `SECTIONS`
  with a `Tab`, `COPY`, `LOOK`). `AdminUI` holds only the ADMIN button. `AdminClient` no longer exists in the Lobby. Parts of this file that describe the old look
  (`<` `>`, one long list) are only true for Gameplay.
- **MATCHES tab:** lists running matches from every server. ENTER takes the admin in as a visitor.
  - `MatchSessionService` (Gameplay) publishes its match through `MatchStore.SetLive`: on join, on leave and every 60 s. It expires after 150 s.
  - `Admin.MatchVisitService` (Lobby) reads the list (5 s cache), checks that the match is still running and teleports with `visit = true`. The access code never goes to a client.
  - `admitVisitor` (Gameplay) lets the player in only if they come from the Lobby, the match is the one running there and `AdminAccess.IsAdmin` says yes on that server.
  - The visitor gets `AdminVisitor = true`. Everything that counts, pays or votes uses `Matchmaking.CrewList.Players()`, which leaves visitors out. Do the same in new code.
  - The visitor is a normal visible player: they can walk, help and be scared. They leave with Return to Lobby, or are sent back 3 s after the last crew member left.
- `Admin.AdminAccess` (who is an admin) is identical in both places.

## Who can open it

- Members of group 225192202 (Jothem Studio) with rank **253 or higher**: Admin, Co-Owner, Head Admin, Lead
  Developer, Founder.
- Everyone in Studio Play (`STUDIO_ALLOWED = true`).
- The server checks rank once on join and keeps its own `admins` table. The `Admin` player attribute only shows the
  button; the server never trusts it.
- Open with **F2**, or the small `ADM` button on the left edge (phones). It only appears for admins.
- Works in live servers. Every action prints `[Admin] <admin> ran <Id> <Arg> on <target> (<amount>) -> <result>` to
  the server log.

## Where things live (each place)

| What | Path |
| --- | --- |
| Config (rank, key, cooldowns, wording, button list) | `ReplicatedStorage.Admin.AdminConfig` |
| Remotes | `ReplicatedStorage.Admin.AdminAction` (RemoteFunction), `ReplicatedStorage.Admin.Announcement` (RemoteEvent) |
| Server | `ServerScriptService.Admin.AdminServer` (Script) |
| Panel UI template | `StarterGui.AdminUI` (styled like `ProcedureUI.Panel`: brushed frame, header paint, plate buttons) |
| Banner UI template | `StarterGui.AnnouncementUI` (dark strip, red name, verified glyph `U+E000`, Fredoka One with outline) |
| Clients | `StarterPlayerScripts.AdminClient`, `StarterPlayerScripts.AnnouncementClient` |
| Data writes | `PlayerDataService.AdminGrant(player, kind, id, amount)` (new, both places) |

- `AdminConfig` is **different per place** (different buttons). Only `ANNOUNCE_TOPIC` (`AnomalyAdminAnnounce`) must
  stay the same in both.
- The panel holds one `SectionTemplate` and one `ButtonTemplate`. The server builds the button list (`Catalog`) from
  `AdminConfig.SECTIONS`. Sections with `Expand` are filled from the game configs: items, classes, anomalies, scare
  kinds, decor, lifts, parts.
- The server only runs an `Id`/`Arg` pair that is in its own catalog. It re-checks the target player and clamps the
  amount to ±10,000,000. There is one action per 0.15 s per admin.

## Buttons

**Both places:** pick the target with `<` `>` and type an amount. A negative amount takes away.

- **Announcement.** Type it in MESSAGE.
  - "this server" fires the banner here.
  - "every server" publishes on MessagingService. Every Lobby and Gameplay server shows it, the sender's server
    included.
  - If publishing fails, the banner shows on this server only and the panel says so.
  - Text is filtered with `TextService:FilterStringAsync(...):GetNonChatStringForBroadcastAsync()`.
  - At most 200 letters. 3 s cooldown per admin. The banner stays up 7 s.
- **Coins + amount, Cash + amount.**
- **All items + amount, Unlock every class**, then one button per item and per class.

**Lobby only:**

- Class XP + amount per class.
- Free gacha pulls (amount, 1-10). These roll through the normal gacha and show the normal result screen.
- Replay the orientation: resets `Tutorial` progress so the First Night runs again.

**Gameplay only:**

- **Shop till + amount** (`EconomyService.Deposit` / `Charge`).
- **Perks + amount** (Jumpscare, Detect).
- **Shift:**
  - Skip current customer (`ShiftService.AdminSkip`, the same flag as the old Studio-only `ShiftDebug "Skip"`).
  - Reset the clock: `ShiftService.ResetClock` sets the waiting room clock back to the current order's time and
    clears a reversed clock.
  - Skip the orientation: `TutorialService.AdminSkip` runs the normal skip path. It never calls `ShiftService.Start`.
- **Jumpscare:** one button per `HorrorShared.KINDS`, shown to the target (`HorrorService.Scare`).
- **Force anomaly:** one button per `AnomalyCatalog` id, `AnomalyDirector.Force(id)`. It can still refuse with
  "requirements not met", for example when an event needs a customer car.
- **Force anomaly customer:** "Next customer is an anomaly" picks one of tonight's clues. "Next customer: same name on the phone" (v975) forces
  the clue `WrongCaller`, "Next customer: somebody in the parked car" (v980) forces `StillInCar`, "Next customer: you turn around on CAM 02" (v984) forces `WrongCamera`, "Next customer: crawls to you at the tire" (v1008, renamed in v1022) forces `TireFeet`. A new clue button is one line in `AdminConfig`: `Id = "NextAnomaly"`, `Arg = <clue id>`.
- **Tycoon:**
  - "Install every upgrade" grants the rack, tools, renovation, mechanic, security and countermeasure levels and a
    lift for every bay.
  - There are also single buttons for each of those, each part and each decor item. Decor arrives by the normal
    delivery van.
  - Grants go through `UpgradeService.Grant`. It deposits `TycoonConfig.ADMIN_GRANT_CREDIT` (1,000,000), runs the
    normal buy, then charges back what is left. The till ends where it started.
  - The game's own rules still apply. Rack III, Pro Tools and Renovation are Endless-only, so outside a run they
    answer "Only during Endless Night".

## Tested (Studio Play, solo)

- **Gameplay:**
  - F2 and the ADM button open and close the panel. Close is `Modal`, so the cursor is free in first person.
  - 109 buttons were built.
  - Coins, Bank, Item, Perk, Class, Part, Lift Bay 2, Install all (7 upgrades), Scare Face and Anomaly CeilingDrip
    all worked. The till stayed at 2000 after the grants.
  - Bad ids were refused.
  - Clock returned false with no shift running (tutorial phase). This is expected.
  - Announcement:
    - An empty message was refused.
    - "every server" reached the banner through the MessagingService subscription.
    - The 3 s cooldown was enforced.
- **Lobby:**
  - Coins, Cash, Item, Class, ClassXp, AllItems, Pulls and Tutorial reset all worked, and the attributes updated.
  - The banner was shown, and the panel was screenshotted over the lobby.

## Not tested

- A non-admin account in a live server: check that the button stays hidden and the remote says "You are not an
  admin". The rank check only runs live.
- An announcement crossing between two real servers. In Studio only the sending server was checked.
- Skip customer and Reset clock during a real running shift.
- The phone layout of the panel and of a long banner message.
