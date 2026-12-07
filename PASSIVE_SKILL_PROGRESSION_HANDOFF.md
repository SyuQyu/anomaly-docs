# Seven Sins passive skill progression

Started 2026-12-07 (Aizu + Claude).

Status: **Phases 0–4 done, saved 2026-12-07 as Lobby version 261 and Gameplay version 494, not published.** The
owner accepted the five recommended defaults. What still needs real players or devices is listed under "Phase 4" and
"Not tested yet". **Publish both places together**: `ClassConfig` changed in both.

The goal: each Sin gets 2 (Rare/Epic) or 3 (Legendary) passive skills that unlock by class level, plus a PASSIVE
SKILLS list on the Lobby class screen. Everything is automatic: no buttons, keys or cooldown UI.

## Unlock schedule (requested)

| Rarity | LV 1 | LV 2 | LV 3 | LV 4–10 |
| --- | --- | --- | --- | --- |
| Legendary (Pride, Greed, Wrath) | Skill 1 | Skill 2 unlocks | Skill 3 unlocks | all unlocked skills improve |
| Rare / Epic (Sloth, Envy, Lust, Gluttony) | Skill 1 | Skill 1 upgrade only | Skill 2 unlocks | both improve |

A new skill starts at its base value on the level it unlocks and improves from the next level.

## Phase 1: skill data (2026-12-07)

`ReplicatedStorage.PlayerData.ClassConfig` is now **3ed0fd70, 440 lines, identical in Lobby and Gameplay**. Nothing
existing was renamed or removed: `Base`, `PerLevel`, `Perk`, `Perk()`, `ExtraSlots()`, `LevelFor`, `Fraction`,
`Multiplier`, `ForPlayer`, `Best` and every `COPY` key are unchanged. Shop classes have no `Skills`.

### Data shape

Each Sin in `CLASSES` has a `Skills` list:

- `{ Id, Unlock, Primary = true, Show, Extra }`: the existing perk. Its value is still `ClassConfig.Fraction`
  (`Base + PerLevel (L-1)`), so there is one calculation path and nothing applies twice.
- `{ Id, Unlock, Base, PerLevel, Max, Show, ... }`: a new skill. Value = `min(Base + PerLevel (L - Unlock), Max)`.
- Gluttony's Extra Capacity has `Upgrade = { Id = "FourthPocket", ... }`, an upgrade of skill 1, not a skill.
- Extra fields per skill (cooldowns, ranges, sound names, the Lucky Charm exclusion) sit on the same entry.

Text is in `COPY.Skills[skillId]` (`Name`, `Text` = the requested description, `Effect` = the value line) plus UI
labels (`SkillsTitle`, `ClassLocked`, `UnlocksAt`, `LevelUnlock`, `LevelUpgrade`, …).

### Helpers

| Helper | Returns |
| --- | --- |
| `Skills(id)` | the list, or nil for shop classes |
| `FindSkill(id, skillId)` | the entry (and its parent for an upgrade) |
| `SkillUnlocked(id, skillId, level)` | level ≥ Unlock |
| `SkillValue(id, skillId, level)` | current value, nil while locked or for skills with no number |
| `PlayerSkill(player, skillId)` | entry, value, level from the server-set `Class` / `ClassLevel`; nil while locked |
| `NextUnlock(id, level)` | the next level that unlocks a skill or upgrade |
| `LevelChanges(id, level)` | `Unlocked`, `Upgraded`, `Improved` at that level (for "LEVEL 3 UNLOCK" lines) |
| `SkillEffect(id, skillId, level)` | the formatted value line; for a locked skill, its value at the unlock level |

### Values

| Sin | Skill | Unlock | LV 1 | LV 2 | LV 3 | LV 10 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sloth | Night Vision | 1 | 25 % | 30 % | 35 % | 70 % | existing |
| | Still Focus | 3 | – | – | +6 % | +9.5 % | +0.5 %/L; still 2 s; checked every 0.5 s |
| Envy | Echo | 1 | 3 % | 3.2 % | 3.4 % | 4.8 % | existing, 45 s |
| | Echo Link | 3 | – | – | 1.5 % | 2.2 % | +0.1 %/L; 30 s; range 30; team cooldown 45 s |
| Lust | Whisper | 1 | 30 % | 37 % | 44 % | 93 % | existing (farther range) |
| | Phantom Signal | 3 | – | – | 45 % vol | 80 % vol | +5 %/L; sound `HorrorSounds.Wail` |
| Gluttony | Extra Capacity | 1 | 4 slots | 4 | 4 | 4 | existing |
| | └ Fourth Pocket (upgrade) | 2 | – | 5 % | 5.5 % | 9 % | +0.5 %/L; Lucky Charm excluded |
| | Shelf Feeder | 3 | – | – | 50 % | 85 % | +5 %/L chance; 1 unit; 30 s per shelf |
| Pride | Order Check | 1 | 10 % | 12 % | 14 % | 28 % | existing (reads faster) |
| | Evidence Log | 2 | – | on | on | on | no numeric scaling (owner decision) |
| | Aftercare Audit | 3 | – | – | on | on | no numeric scaling |
| Greed | Cut of the Deal | 1 | 10 % / +10 | 11 % / +11 | 12 % / +12 | 19 % / +19 | existing (tips / quarantine coins) |
| | Wholesale Instinct | 2 | – | 2 % | 2.25 % | 4 % | +0.25 %/L; min $1; cap $10 Night / $25 Endless |
| | Retail Dividend | 3 | – | – | 1 % | 2 % | +0.15 %/L (capped at 2 %); cap $15 / $45 |
| Wrath | Adrenaline | 1 | 8 % 3 s | 8.2 % 3.1 s | 8.4 % 3.2 s | 9.8 % 3.9 s | existing |
| | Threat Awareness | 2 | – | 35 studs | 36 | 43 | +1 stud/L; 15 s cooldown; sound `HorrorSounds.Heartbeat` |
| | Last Stand | 3 | – | – | 0.10 s | 0.24 s | +0.02 s/L off the 2.5 s grab |

Shelf Feeder's growing chance is our reading of "may be restocked", so the skill keeps improving like the others.

### Phase 1 tests (Studio Edit, a fresh copy of the module)

- Every Sin at LV 0, 1, 2, 3, 4 and 10: unlock state, value line and level changes printed and checked.
  - Rare / Epic: no new skill at LV 2 (Gluttony gets the Fourth Pocket upgrade, listed as an upgrade); skill 2 at
    LV 3.
  - Legendary: skill 2 at LV 2, skill 3 at LV 3.
  - From LV 4 every skill with a number is listed as improved each level; Pride's two new skills are not (no number).
- `PlayerSkill` on a stand-in with attributes: Wrath LV 3 Last Stand 0.1; Wrath LV 2 locked; Gluttony LV 2 Fourth
  Pocket 0.05; Pride LV 2 Evidence Log unlocked with no value; Clerk, no class and LV 0 all nil.
- XP edges: 149 → LV 1, 150 → 2, 374 → 2, 375 → 3, 674 → 3, 675 → 4, 4,049 → 9, 4,050 → 10.
- Shop classes: no skills; `Multiplier` at LV 5 unchanged (Mechanic 0.82, Diagnostic 0.73, Security 0.78, Clerk
  1.26); `ExtraSlots` 0, Gluttony 1.
- No script in either place loops over `CLASSES` or `COPY`; only `ORDER` and `PRODUCTS`, which did not change.
- Not tested yet: anything in Play (nothing reads the new data until Phases 2 and 3).

## Phase 4: testing and balancing (2026-12-07)

### Multiplayer rules (logic test with stand-in players)

Studio playtests here run with one player, so the team rules were tested by copying the exact source of
`skillHolder`, `aliveRoot`, `linkEcho`, `grantEcho` and `ItemService.Threatened` into a temporary module (deleted
afterwards). The only edit was the "is a real Player" check, which stand-in players can't pass. Each stand-in had
a real character model with a Humanoid at a set position.

- **Echo Link:**
  - One Envy LV 3 with teammates at 10 and 50 studs: the one at 10 got the link (1.5 %).
  - Again at once: Echo refreshed, no link (45 s team cooldown).
  - Envy LV 2: Echo only. The Envy finishing the repair themselves: nothing.
  - Nobody within 30: no link and the cooldown is not used up; someone walking in then gets it.
  - A dead teammate is skipped.
- **Fixed in this phase:** with two Envy players (LV 3 and LV 10) the link went to the other Envy, who had just
  received their own, stronger Echo, so it was wasted. `grantEcho` now passes the players it just charged, and
  `linkEcho` skips them.
  - Retested: the LV 10 Envy is the source and the non-Envy teammate gets 2.2 %; with only Envy players nearby
    nothing is linked. The finisher can still receive it.
- **Threat Awareness:**
  - Wrath LV 2 at 30 studs: one cue. Same chase again, or a new chase within 15 s: none.
  - LV 2 at 40 studs: none (range 35); LV 10 at 40: cue (range 43).
  - Two Wraths near: one cue each, once.
  - The Lurker's target is a Wrath: only the other Wrath is cued.
  - Dead Wrath, Wrath LV 1, Clerk: none.
- **Team holders:**
  - Greed LV 2 + LV 10: Wholesale and Dividend use LV 10. Greed LV 1 + Clerk: no holder.
  - Gluttony LV 3 / 10 / 2: Shelf Feeder uses LV 10.

### Regression (Play)

- **Gameplay, multipliers at LV 1 / LV 10:**
  - Mechanic 0.90 / 0.72, Diagnostic 0.85 / 0.58, Security 0.90 / 0.63, Clerk tips 1.10 / 1.46.
  - Pride 0.90 / 0.72, Greed tips 1.10 / 1.19, Sloth 1.25 / 1.70, Lust 1.30 / 1.93, Envy 0.97 / 0.952,
    Wrath 1.08 / 1.098.
  - Loadout size: Gluttony 4, Clerk 3.
- **Greed quarantine bonus** (class equipped through `DataDebug`):
  - Night Shift: 35 ×5 then 25 (cap 50). Endless: 35 ×15 then 25 (cap 150). Clerk: 25.
- **Adrenaline:** 16 → 17.28, the same chase refused, back to 16 after 3 s.
- **Mechanic + Echo Link:** the hold stayed at the Mechanic's 1.800 s (strongest wins, nothing stacks).
- **Lobby:**
  - Real Gacha pulls: x1 (−400) and two x10 (−3600 each, plus coin rewards).
  - Five Sins granted new. The duplicates (Sloth, Pride, Envy) each gave +300 XP, which is LV 2.
  - Wearing Pride through the real `SetClass` remote works.
  - The class screen showed Pride LV 2 from the real XP with Evidence Log unlocked. No errors.
- `ClassConfig` still 3ed0fd70 in both places. Gameplay saved as version 494 (Echo Link fix); the Lobby had no
  new changes (still 261).

### Balance notes

- **Wholesale Instinct and Retail Dividend are very small:** about $1–6 off one order a shift, and about $1 per $50–100
  of sales. They follow the requested numbers and caps. If they feel like nothing in play, raising the percentages in
  `ClassConfig` is a one-line change, but it must be made in both places.
- **Last Stand** takes 0.10–0.24 s off a 2.5 s grab (4–10 %); **Fourth Pocket** is 5–9 %. Both are deliberately small.
- **Still Focus** only works outside the lit garage or in a power cut, so it is a situational skill.
- **Shelf Feeder** (50–85 % per sale, 1 unit, 30 s per shelf) saves restock walks but only moves stock the team already
  bought.

### Not tested yet (needs real players or devices)

- 2–4 real players: Echo Link and Threat Awareness from a live repair and a live Lurker chase (the logic was tested
  from its exact source).
- A full Night Shift and Endless run; Pride on a real car; a real shopper checkout. A live checkout needs a running
  shift and the till dialogue, which could not be driven here; both checkout paths call the tested `Settle`.
- Real phones (the class screen is tiny on small phones, an existing scaling issue) and a real gamepad.
- Robux pulls (unchanged code).

## Phase 3: class screen (Lobby, 2026-12-07)

### Layout

`StarterGui.RoleScreen.Content.Right.Detail` for a Sin (shop classes are unchanged):

- `Detail` grows from 300 to 448 px (attributes `ShopHeight` / `SinHeight`), filling the empty space below it in the
  Right column (it now ends at 710, the column's bottom).
- The single perk line `Bonus` is hidden. `StateText` ("LEGENDARY  LV 4") moves up into its place (attributes
  `ShopY` 254 / `SinY` 200). `StateText.TextWrapped` is now off, so "LEGENDARY  LV 10" no longer wraps and gets cut.
- New `Skills` ScrollingFrame under the card (26, 248, full width − 52, 176 tall), vertical list, the gacha-style
  4 px scrollbar copied from the card row, `Selectable` on for gamepad.
  - `Title` "PASSIVE SKILLS", with `Title.Locked` "LOCKED CLASS" on the right when the class isn't owned.
  - Rows cloned from `Detail.SkillRow` (head: name + tag; description; NOW line; next-level line; a thin rule) and
    `Detail.MilestoneRow` (title + text). Labels were cloned from the panel's own labels: Josefin Sans SemiBold 17
    names, Josefin 15 descriptions, Special Elite 13–14 tags and values. Nothing is under 13.
  - Colours are attributes on `Detail` (`OnText` E6E3DC, `DimText` A3A19C, `OffText` 6E6962, `ValueText` D9A93A).
    Unlocked tags and reached milestones use the Sin's rarity ring colour (Rare 788C96, Epic 966EA0, Legendary
    D9A93A).

### What a row shows

- **Unlocked skill:** NAME, "PASSIVE  UNLOCKED", the description, "NOW  <current value>", and "LV n  <value>" when the
  next level improves it.
- **Locked skill** (or any skill of a class you don't own): greyed name, "PASSIVE  UNLOCKS AT LV n", the description
  and "LV n  <value at unlock>".
- **Gluttony's Fourth Pocket** is an indented row under Extra Capacity with the tag "LEVEL 2 UPGRADE", so it doesn't
  read as a new skill.
- **Milestones** after the skills, for LV 2 and LV 3, built from `ClassConfig.LevelChanges`:
  - Rare/Epic LV 2: "LEVEL 2 UPGRADE: Night Vision efficiency increased."
  - Legendary LV 2: "LEVEL 2 UNLOCK: Evidence Log unlocked. Order Check efficiency increased."
  - LV 3: "LEVEL 3 UNLOCK: Aftercare Audit unlocked. Order Check efficiency increased."
  - Reached milestones are in the rarity colour, the rest grey.
- **NEXT LEVEL box** (Middle column): for an owned Sin whose next level unlocks something, the line says e.g.
  "Aftercare Audit unlocked."; otherwise the old perk line.
- **Locked class:** `StateText` shows only the rarity, "LOCKED CLASS" is on the skills title, the card still says
  LOCKED, and the 3D preview still follows the card.

### Code (`LobbyClient.RoleScreen`)

New `renderSkills` (called from `render`), `milestoneText`, `nextLevelLine`, `titleCase`, `lastUnlock`. All values and
text come from `ClassConfig` (`Skills`, `SkillEffect`, `SkillValue`, `LevelChanges`, `COPY.Skills`). The list is
rebuilt only when the class or shown level changes (`skillKey`, cleared on `Open`).

### Phase 3 tests (Lobby Play, 2026-12-07)

- Each of the 7 Sins was selected through the real card (focus + Enter) and shown at LV 0 (locked), 1, 2, 3, 4 and
  10 by setting its XP; every row, tag, NOW / next value and milestone matched `ClassConfig`. No label under 13.
  - Rare/Epic: one new skill at LV 3 only; LV 2 shows as an upgrade (Gluttony: "Fourth Pocket added to Extra
    Capacity.").
  - Legendary: skill 2 at LV 2, skill 3 at LV 3.
- Screenshots: Pride LV 2 (top and scrolled to the bottom), Pride LV 10, locked Wrath.
- Clerk: panel 300 px, perk line "Tips 10% bigger", no skill list.
- Closing and reopening rebuilds the list (5 rows for Pride). The Gacha screen still opens. No script errors.
- **Found and fixed during the test:** "LEGENDARY  LOCKED CLASS" and "LEGENDARY  LV 10" were cut off in the 256 px
  label. Fixed by moving "LOCKED CLASS" to the skills title and turning off wrapping.
- `ClassConfig` and the other shared modules: identical in both places before saving (3ed0fd70 etc.).

### Not tested / known

- **Phones:** in the Device Simulator (iPhone 7, landscape) the whole class screen is scaled to 0.32, so the old lore
  text is about 5 px and the skill text 4–5 px. This is the existing `ScreenFit` scaling of the 1600 × 900 screen,
  not something this phase changed, but the skill list makes it more noticeable. Worth a phone layout pass.
- **Gamepad:** the list is `Selectable`, but scrolling it with a real controller was not tried.
- The list shows about 1.5 skills at a time and scrolls.

## Phase 2: gameplay effects (Gameplay place, 2026-12-07)

Every new skill reads its unlock state and value from `ClassConfig.PlayerSkill(player, skillId)`, which uses the
server-set `Class` / `ClassLevel` attributes. Team skills pick the highest-level holder on the server
(`ItemService.skillHolder`), so several Greed, Gluttony or Envy players never stack.

### Where each skill lives

| Skill | Side | How |
| --- | --- | --- |
| Still Focus | own client | `ShopClient.ClassController.watchFocus`: a 0.5 s loop, only while the skill is unlocked. Still = moved ≤ 0.6 studs since the last check; after 2 s still, if no enabled `GeneratorPowered` light reaches the player (its own `Range`), the value is added to the night vision bonus. Moving clears it at the next check. |
| Echo Link | server + client | `ItemService.grantEcho` → `linkEcho`: the highest-level Envy (with LV 3+) who just got an Echo picks the nearest other living player within 30 studs. That player gets `EchoLinkScale` (1 − value) and `EchoLinkUntil` (+30 s) plus a notice. Team cooldown 45 s; spent only when a target is found. `ClassController.apply` uses `min(RepairHold, Echo, EchoLink)` on `EchoHold` prompts, so nothing multiplies; minigame steps are untouched. Cleared where the Echo is cleared (`ProcedureService` hold success, `WorkshopService` tyre change). |
| Phantom Signal | own client | `CctvAnomalyController.render`: when an entry is actually drawn on the feed being watched (a model was spawned, or the HideStock effect applied), `phantomSignal` plays `HorrorSounds.Wail` once per event id at the skill's volume. Nothing for other cameras or with CCTV closed. |
| Fourth Pocket | server | `ItemService.onUse`: after a successful effect, if the item is in loadout slot 4, not excluded (Lucky Charm), and the server roll passes, `PlayerDataService.UseItem` is skipped. The effect still happens; no item is ever added. Notice `PocketSaved`. |
| Shelf Feeder | server | `ProductInventoryService.OnSettled` (new hook at the end of `Settle`, which every paid retail sale uses) → `ItemService.feedShelf`: one roll per sale; on success, `ProductInventoryService.Feed(shelf, slot)` moves one unit from the backroom to the slot that sold, only if the shelf is placed, not locked, the product is unlocked, there is shelf room and backroom stock. 30 s per shelf. |
| Wholesale Instinct | server | `ProductInventoryService.SetDiscount` handler in `ItemService`: `Order` asks for a saving before `EconomyService.Spend` (rounded, min $1, capped at the cost and at $10 Night / $25 Endless) and commits it only after `Spend` succeeds. Once per team per shift. Notice `Wholesale` to everyone. |
| Retail Dividend | server | Same `OnSettled` hook → `payDividend`: adds `total × share` to a per-shift balance and deposits whole dollars ("Greed dividend") until $15 Night / $45 Endless. |
| Evidence Log / Aftercare Audit | server + client | `WorkshopService`: `scanEvidence` / `gaugeEvidence` keep a server-only log per car and work order (first scan: battery, engine temp, oil pressure, electrical, fault code count; first PSI per wheel), reset when the order changes or the car is removed. Pride LV 2+ gets `reading.Evidence` (first values) with each scan; LV 3+ after the repair also gets the current values and a verdict (IMPROVED / NO CHANGE / NEEDS ATTENTION). The gauge reading remote got a 6th argument with the first PSI and, after the repair, the verdict. Plate and odometer are never logged. |
| Threat Awareness | server + client | The Lurker loop in `AnomalyCatalog` calls `ItemService.Threatened(target, eventKey)` each tick: each other Wrath with the skill, alive and within range of the hunted player, gets notice `ThreatNearby` once per event (15 s cooldown). `ClassController` plays `HorrorSounds.Heartbeat` for it. |
| Last Stand | server | The Lurker grab now waits `ItemService.GrabSeconds(victim)` = `PerkConfig.GRAB_SECONDS` (2.5, was hardcoded) minus the skill value. The grab itself is unchanged. |

### Shift ledger

`ShiftService.Info()` (new) returns the shift number and mode. `ItemService.currentLedger` resets the Wholesale flag
and the dividend balance when the number changes. Before the first real shift (number 0, i.e. the tutorial) Wholesale
and Retail Dividend do nothing.

### Scripts changed (Gameplay)

`ItemService`, `ProductInventoryService`, `ShiftService` (`Info`), `PerkConfig` (`GRAB_SECONDS`, `NOTICE_GAP`),
`AnomalyCatalog` (two lines in the Lurker loop), `ProcedureService` and `WorkshopService` (Echo Link clearing; Pride
log), `ReplicatedStorage.Shop.RepairShared` (2 attribute names), `ShiftShared` (scanner Evidence page text, gauge
lines, 6 notices), `ShopClient.ClassController`, `CctvAnomalyController`, `ScannerController` (third page
EVIDENCE for Pride when evidence is sent), `GaugeController`. Backups of all 13 are in the
`2026-12-07_BeforePassiveSkillProgression` folder.

### Phase 2 tests (one-player Studio Play, 2026-12-07)

Server checks ran from temporary Scripts that existed only during the playtest. A real shift can only be started by
the tutorial, so `ShiftService.Info` was stubbed inside the playtest for the ledger tests. Class and level were set
on the player's attributes.

- **Last Stand:** `GrabSeconds` Wrath LV 1/2 2.5, LV 3 2.4, LV 4 2.38, LV 10 2.26, Clerk 2.5. A real forced Lurker
  grab on a LV 10 Wrath released after 2.27 s with walk speed back to 16.
- **Wholesale Instinct** (Engine Oil, $160 order unless noted):
  - LV 1 and Clerk: full price.
  - LV 2: $3 off (a 2-unit $16 order earlier got the $1 minimum).
  - LV 5: $4 off. LV 10: $6 off; the second order that shift paid full price.
  - Endless LV 10 $6; with the cap set to 3 / 2 for the test, $3 / $2.
  - Shift number 0: no discount.
  - A refused order (not enough money) did not use it up; the next order still got $1 off $8.
- **Retail Dividend** ($12 Spark Plug sales through `Settle`): LV 10 paid $1 on the 5th sale (fractions carried);
  with a 50 % test value, $6 per sale; a test cap of 1 paid $1 then stopped; Clerk and shift 0 paid nothing.
- **Shelf Feeder** (chance forced to 100 % / 0 %): one unit moved backroom → the same slot (shelf 3 → 3, backroom
  5 → 4); the next sale within 30 s was not fed; LV 2 locked; chance 0 never fed; an empty backroom never fed.
- **Fourth Pocket** (real item remote from the client, Gluttony with 4 slots): at 100 % a Flare in slot 4 dropped
  twice and stayed at 4; at 0 % it was used (4 → 3); a Lucky Charm in slot 4 and a Pocket Watch in slot 1 were
  always used.
- **Echo Link (client):** with `EchoLinkScale` 0.978 a 2.00 s repair hold became 1.956 s, back to 2.00 at expiry.
- **Still Focus:** in the lit garage no bonus (Brightness 0.315 at LV 10). Outside in the dark, still: 0.3577
  (+9.5 %). Walking (real W key): back to 0.315 within 0.5 s; 2 s after stopping: 0.3577 again.
- **Phantom Signal** (the real controller, a test camera event): one `Wail` at volume 0.56 (LV 10) for an anomaly
  on the watched camera; nothing for another camera, for the same event drawn again, or with CCTV closed.
- **Threat Awareness (client):** `ThreatNearby` played `Heartbeat` for Wrath and nothing for a Clerk. A Wrath who is
  the Lurker's own target gets no cue.
- **Pride:** the exact source of the new `WorkshopService` functions was copied into a test module and run on a
  stand-in car. LV 1 nothing; LV 2 first readings; LV 3 after the repair IMPROVED, NEEDS ATTENTION with a low battery,
  NO CHANGE for a tyre job; a new work order starts a new log; gauge first 12 PSI then repaired 32 → IMPROVED,
  20 → NEEDS ATTENTION; LV 2 first value only; LV 1 and Clerk nothing.
- **UI:** the scanner EVIDENCE LOG page (6 rows, before > after) fits (widest value 147 of 264 px; screenshot); the
  gauge line "WAS 12.4 PSI: NEEDS ATTENTION" fits (154 of 206 px).
- No script errors in the whole session.

### Not tested yet

- Anything needing two or more players: Envy picking the teammate and the 45 s team cooldown, Threat Awareness
  triggered by the Lurker chasing someone else, several Greed / Gluttony / Envy at once.
- Pride on a real car in a real shift (the code was run from its exact source, not inside the live scan).
- Shelf Feeder and Retail Dividend from a real shopper checkout (tested through `Settle`, which both checkout
  paths call), Wholesale through the terminal UI (tested through `Order`, which the remote calls).
- Phantom Signal on a real CCTV anomaly; the Echo Link being spent on a real repair hold.
- A full Night Shift / Endless run, phones, gamepad.

### Known limits

- Still Focus never triggers inside the lit garage while the power is on; it works outside or in a power cut (the
  agreed darkness rule).
- Repair holds are timed on the client, as for Mechanic and Echo; the server sets the Echo Link amount and expiry.
- The older Lurker issue is unchanged: the grab restores the speed it saved, so a boost active at the grab can
  come back for its remaining time.

## Phase 0 audit (2026-12-07, Studio Edit, before any change)

### Places and contract

- Lobby `111351856377896` and Gameplay `82609083848662` were both open in Edit.
- The six shared modules are byte-identical in both places (FNV-1a 32 of `Source`):

  | Module | Hash |
  | --- | --- |
  | `ReplicatedStorage.PlayerData.ClassConfig` | 52894d18 |
  | `ReplicatedStorage.PlayerData.PlayerDataConfig` | 3e461990 |
  | `ReplicatedStorage.PlayerData.GachaConfig` | 7c10c320 |
  | `ReplicatedStorage.PlayerData.ItemConfig` | bde19388 |
  | `ReplicatedStorage.PlayerData.CoinConfig` | 78841868 |
  | `ServerScriptService.PlayerData.PlayerDataService` | 95736ba6 |

- **Before saving Gameplay:** Syu's entry from today says their Gameplay work (customer waiting behaviour) is not
  saved yet. Saving Gameplay saves the whole place, their work included.

### Levels and XP (unchanged, all in `ClassConfig`)

- `MAX_LEVEL` 10. `XpForLevel(L) = 150 + 75 (L-1)`. `LevelFor(xp)` walks the thresholds; at LV 10 it returns
  `10, 0, 0` and extra XP is kept but does nothing.
- Cumulative XP to reach a level: LV 2 = 150, LV 3 = 375, LV 4 = 675, LV 10 = 4,050.
- `Fraction(id, L) = Base + PerLevel (L-1)`; `Multiplier` turns it into `1 - f` (Reduce) or `1 + f` (Increase).
- In Gameplay, `PlayerDataService` sets the player attributes `Class` and `ClassLevel` from the profile. Every perk
  reads those; the client never supplies a level.

### What each Sin does today

Every existing perk already grows each level through `PerLevel`, so the requested "LV 2 upgrade of Skill 1" already
happens for six Sins. Gluttony is the exception: its perk is a flat extra slot.

| Sin | Perk today | LV 1 | LV 2 | LV 3 | LV 10 | Where |
| --- | --- | --- | --- | --- | --- | --- |
| Sloth | Night vision bonus (0.25 + 0.05/L) | 25 % | 30 % | 35 % | 70 % | `ShopClient.ClassController.renderNightVision`: `Lighting.NightVision` (ColorCorrection, Saturation −1), Brightness = bonus × 0.45, Contrast = bonus × 0.15, own client only |
| Envy | Echo hold reduction | 3.0 % | 3.2 % | 3.4 % | 4.8 % | `ItemService.grantEcho` sets `EchoUntil` (45 s); `ClassController.apply` scales `EchoHold` prompts by `min(RepairHold, Echo)` |
| Lust | Whisper range 40 × (1.30 + 0.07/L) | 52 | 54.8 | 57.6 | 77.2 studs | `ItemService.onAnomaly` on `AnomalyDirector.OnEvent`; text notice "Whisper" to that player only |
| Gluttony | +1 loadout slot | 4 slots | 4 | 4 | 4 | `ItemConfig.LoadoutSize`, `PlayerDataService`, `ItemController` |
| Pride | Read time 10 % + 2 %/L, order check, lowest wheel | 10 % | 12 % | 14 % | 28 % | `WorkshopService.scan` / `checkPressure`, `ScannerController`, `GaugeController` |
| Greed | Team tip +10 % + 1 %/L (best of team), quarantine bonus 10 + 1/L coins, cap 50 / 150 | 10 % / 10 | 11 % / 11 | 12 % / 12 | 19 % / 19 | `ShiftService.settle` (`ClassConfig.Best`), `CoinPickupService.GreedBonus` |
| Wrath | Speed +8 % + 0.2 %/L for 3 s + 0.1 s/L, 75 s cooldown, range 35 | 8 % 3 s | 8.2 % 3.1 s | 8.4 % 3.2 s | 9.8 % 3.9 s | `AnomalyCatalog` Lurker loop → `ItemService.Hunted` → `boostSpeed` |

### Hooks for each new skill

| Skill | Hook found | Status |
| --- | --- | --- |
| Sloth: Still Focus | `ClassController.renderNightVision` (own client). 21 lights carry the `GeneratorPowered` tag (7 Surface, 9 Point, 5 Spot); generator state is `GeneratorShared.RUNNING_ATTRIBUTE`. | **Needs a decision:** Roblox has no "light level at a point" API, so "in darkness" must be defined (see decisions). |
| Envy: Echo Link | `ItemService.grantEcho(car, finisher)` runs once per finished repair (`ProcedureService.OnFinished`, `WorkshopService.OnRepaired`). The Echo is spent where it is cleared today (`ProcedureService.Advance`, tyre change start). | Safe. Hold scaling is applied on the client (that is how `ProximityPrompt.HoldDuration` works, same as Mechanic); the server sets the amount and expiry, the client can't pick them. |
| Lust: Phantom Signal | `CctvAnomalyController.render`: it builds a model only for entries whose `Cam == currentCam`, i.e. the feed the player is watching. | Safe. Reuses an existing sound from `ReplicatedStorage.Shop.HorrorSounds` (not `Whisper`, which the CCTV voice event already uses). No server change. |
| Gluttony: Fourth Pocket | `ItemService.onUse` → `PlayerDataService.UseItem`. The used item's slot is `table.find(Loadout, id)`. | Safe, server roll before `UseItem`. |
| Gluttony: Shelf Feeder | `ProductInventoryService.Settle(basket)` is the one place every paid retail sale goes through (walk-in shoppers `finishPaid` and the hybrid repair bill `SettleHybrid`). Each basket line has `ShelfId` and `Slot`. Settle runs once per basket (`PaymentState` guard). Anomaly `PhantomSale` does not go through it. | Safe. Moves one unit backroom → same slot using the same rules as `Restock` (capacity, `DecorationService.IsLocked`, unlocked product). |
| Pride: Evidence Log | `WorkshopService.scan` (`readings(car)`: Battery, EngineTemp, OilPressure, Electrical, fault codes) and `checkPressure` (PSI per wheel). | Safe as a server-only table keyed by `OrderId`, cleared when the order closes. Plate and odometer are left out (they are anomaly tells). |
| Pride: Aftercare Audit | Verification happens in `WorkshopService` (`ScanVerified` after a procedure, gauge `verify` after a tyre change). A finished procedure writes real fixed values (`ProcedureShared` `Fixed`: Battery 12.6, EngineTemp 89, no fault codes). | Safe. Shown as extra rows in the existing scanner / gauge readout for the Pride player only. Never touches RELEASE / QUARANTINE. |
| Greed: Wholesale Instinct | `ProductInventoryService.Order`: cost is computed, then `EconomyService.Spend`. Every Supplier order (tyres and batteries included) goes through it. | Safe. Discount before `Spend`; consumed only after `Spend` succeeds. |
| Greed: Retail Dividend | Same `Settle` hook; pays with `EconomyService.Deposit`. | Safe; see the rounding note in the decisions. |
| Wrath: Threat Awareness | The Lurker loop in `AnomalyCatalog` (around line 842) already finds its target each 0.2 s tick. | Safe: if the target is not Wrath and a Wrath is within range of the target, cue that Wrath once per event. |
| Wrath: Last Stand | The grab in the same loop: `task.delay(2.5, …)` restores the victim's speed and clears `Grabbed`. | **The 2.5 s is hardcoded.** Smallest change: move it to `PerkConfig` and subtract the Last Stand value for a Wrath victim. |

Shift-scoped ledgers (Greed caps, "first Supplier order of the shift") can reset where
`CoinPickupService.Begin` already resets the Greed coin ledger (`ShiftService.Start`); `shift.Mode` tells Night Shift
from Endless.

### Lobby class screen today

- `StarterGui.RoleScreen.Content` is 1600 × 900 with `ScreenFit`.
- `Right` (510 × 710) has the tabs, the card row (`Grid`, y 40–256) and `Detail` (510 × 300 at y 262). **Below
  Detail, y 562–710, is empty.**
- `Detail` children: `Paint`, `Card` (ring + state), `RoleName` (Special Elite 38), `Tagline` (Josefin 19), `Rule`,
  `Lore` (Josefin 17, 72 px), `Bonus` (Special Elite 21, one perk line from `COPY.Classes[id].Detail`), `StateText`
  ("LEGENDARY  LV 4").
- `Middle.Levels` shows the XP bar and one "NEXT LEVEL" row with the perk line at the next level.
- All class text lives in `ClassConfig.COPY.Classes` (shared, so it also feeds the Gameplay badge and the gacha
  result card).
- Plan: for Sins, grow `Detail` into the empty space (300 → 448) and put a vertical scrolling skill list where `Lore`
  and `Bonus` are, rows cloned from a template made in Studio. Shop classes keep today's layout.

## Decisions (owner accepted all five defaults, 2026-12-07)

1. **Still Focus "darkness".** Recommended: dark = the shop power is out, or no `GeneratorPowered` light within its
   own `Range` of the player. Checked on the Sloth player's client only while they stand still, at most twice a second.
2. **Pride's Evidence Log and Aftercare Audit have no honest number to scale.** The readings are complete at once.
   Recommended: no fake scaling; the skill list shows what they record, and Order Check keeps its read-time growth.
3. **Greed money rounding.** Workshop money is whole dollars. 2–4 % of a typical $35 order, or 1–2 % of an $18–51
   sale, rounds to $0–1. Recommended: Wholesale rounds to the nearest dollar with a $1 minimum; Retail Dividend
   collects fractions over the shift and pays whole dollars, within the 15 / 45 caps.
4. **Fourth Pocket and the Lucky Charm.** Saving a Lucky Charm repeats a coin boost. Recommended: leave it out of the
   save roll (list in config).
5. **Echo Link target.** Recommended: the nearest other player within 30 studs of the Envy player, whoever finished
   the repair.

## Backups

`ServerStorage.ScriptBackups["2026-12-07_BeforePassiveSkillProgression"]` in both places: the old `ClassConfig`
(52894d18) in both; in Gameplay the 13 scripts Phase 2 changed; in the Lobby `RoleScreen` and `RoleScreen_Detail`
(the old Detail frame).
