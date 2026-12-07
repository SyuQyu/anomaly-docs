# Seven Deadly Sins class rework

Started 2026-12-07 (Aizu + Claude).

Status: **Phases 0–4 done in both places, saved 2026-12-07 (Lobby version 248, Gameplay version 473), not
published.** Ready for the owner to save and publish **both**
places together. Open items are at the end.

> **Update 2026-12-07:** each Sin now has 2 (Rare/Epic) or 3 (Legendary) passive skills unlocked by class level, and
> the class screen lists them. The perks in the table below are each Sin's skill 1 and work as before. See
> [PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md). `ClassConfig` is now 3ed0fd70 in both
> places (Lobby version 261, Gameplay version 494).

> **Save and publish Lobby and Gameplay together.** The shared modules changed in both. A player who loads into a
> place with the old `ClassConfig` loses ownership of Envy, Gluttony and Wrath, because the profile cleanup keeps
> only the classes it knows.

## Roster and data mapping

| Internal ID (kept forever) | Shown as | Rarity | Gacha weight in tier | Chance | Perk |
| --- | --- | --- | --- | --- | --- |
| `NightOwl` | SLOTH, the night owl | Rare | 3 / 10 | 9 % | Night vision, own client only (unchanged) |
| `Envy` (new) | ENVY, the copycat | Rare | 3 / 10 | 9 % | Echo charge after a teammate's repair: next hold 3 % shorter (+0.2 %/level, 4.8 % at LV 10), expires after 45 s |
| `Medium` | LUST, the medium | Epic | 2 / 5 | 6 % | Whisper (unchanged) |
| `Gluttony` (new) | GLUTTONY, the quartermaster | Epic | 2 / 5 | 6 % | 4th supply slot while worn |
| `Inspector` | PRIDE, the inspector | **Legendary** (was Epic) | 1 / 3 | 1.667 % | Order check + lowest wheel + reads 10 % faster (+2 %/level) (unchanged) |
| `Regular` | GREED, the regular | Legendary | 1 / 3 | 1.667 % | Team tips +10 % (+1 %/level, 19 % at LV 10), was 25 % + 3 %/level. Bonus coins for each correct quarantine: 10 + 1/level, capped at 50 per Night Shift and 150 per Endless Night |
| `Wrath` (new) | WRATH, the warden | Legendary | 1 / 3 | 1.667 % | Adrenaline: +8 % speed (+0.2 %/level) for 3 s (+0.1 s/level) when a threat hunts them, 75 s cooldown, range 35 |

- The perk numbers live in `ClassConfig.CLASSES.<id>` (`Base`, `PerLevel`, `Perk = {...}`).
- New helpers: `ClassConfig.Perk(id)`, `ClassConfig.ExtraSlots(id)`.
- `ClassConfig.ORDER` (the card order): Mechanic, Diagnostic, Security, Clerk, NightOwl, Envy, Medium, Gluttony,
  Inspector, Regular, Wrath.
- The four shop classes are unchanged: prices, products, perks.

## Gameplay perks (Phase 3)

| Sin | How it works | Where |
| --- | --- | --- |
| Sloth | Unchanged: `Lighting.NightVision` is switched on only on the owner's client | `ShopClient.ClassController` |
| Envy | See "How Envy works" below | Server: `ItemService.grantEcho`; client: `ClassController.apply` |
| Lust | Unchanged: the whisper notice | `ItemService.onAnomaly` |
| Gluttony | See "How Gluttony works" below | `PlayerDataService`, Lobby supply screens, `ShopClient.ItemController` |
| Pride | Unchanged: ORDER CHECK row, gauge LOWEST line, `ReadTime` | `WorkshopService` |
| Greed | See "How Greed works" below | `CoinPickupService.RewardAnomaly` / `GreedBonus`; `ShiftService` passes the mode |
| Wrath | See "How Wrath works" below | `AnomalyCatalog` (Lurker loop) calls `ItemService.Hunted` |

### How Envy works

- **Getting a charge:** when a **different** player finishes a repair, every Envy player gets one charge,
  `Player.EchoUntil` = server time + 45 s. Repairs counted:
  - `ProcedureService.OnFinished`: procedures, and the Jump Pack;
  - new `WorkshopService.OnRepaired`: the tyre swap.
- **Stacking:** a new repair only refreshes the expiry; the charge never stacks.
- **Which prompts it shortens:** only repair-hold prompts, marked `EchoHold` by `ProcedureService.Refresh` (plain
  hold steps) and `WorkshopService.Refresh` (tyre change, not pressure checks).
- **How much:** the hold is scaled by `min(RepairHold, Echo)`. Envy can't also be a Mechanic, so the stronger bonus
  is used and nothing multiplies. Minigame steps have no hold, so they are untouched.
- **Spending it:** the charge is cleared by the server only after a hold succeeds (`ProcedureService.Advance`
  returned true, or a tyre change started).

### How Gluttony works

- **Slot count:** `ItemConfig.LoadoutSize(classId)` = 3 + `ClassConfig.ExtraSlots`, capped by
  `ItemConfig.MAX_LOADOUT` 4.
- **Server checks:** `PlayerDataService` uses it in `sanitize`, `onSetLoadout` and the debug `GiveItem`.
- **Changing class:** `fitLoadout` drops the extra entries whenever the class changes (`SetClass`, `BuyClass`, a
  class receipt, the debug `SetClass`). Items stay in the inventory.
- **Lobby screens:** `SupplyScreen` (4 slot rows built, the 4th shown only for Gluttony; panel 240 → 256 px),
  `SupplyCounter`, and the van-panel "TAKING n/m" line.
- **In the shift:** `ItemController` builds 4 slots, and the 4th only shows when the loadout has 4 entries. Key 8 was
  added to `ItemConfig.KEYS`.

### How Greed works

- **Bonus:** each correct quarantine of an anomalous car still gives every player 25. A Greed player gets
  10 + 1/level more, logged as reason "Greed" and shown as `CoinGreed`.
- **Cap:** the bonus is limited per player per shift: 50 on a Night Shift, 150 on an Endless Night. The ledger
  resets in `CoinPickupService.Begin`.
- **What it doesn't touch:** Lucky Charm, pickups, shift rewards. Tips use the existing best-of-team `Tip`
  multiplier.

### How Wrath works

- **Trigger:** each Lurker loop tick, if its nearest target is a Wrath player within `Perk.Range` 35, the Lurker
  calls `ItemService.Hunted(player, event.Key)`.
- **Server checks:** once per event, a 75 s cooldown, alive, and not grabbed.
- **Boost:** +8 % (+0.2 %/level) for 3 s (+0.1 s/level).
- **Speed boosts:** they now share one helper in `ItemService` (`boostSpeed` / `settleSpeed`). The strongest active
  boost wins, so the Energy Drink (×1.3) and Wrath never multiply.
  - It compares speeds within `PerkConfig.SPEED_TOLERANCE` 0.01. The old exact `==` check never matched after a
    boost, because `WalkSpeed` is stored at lower precision, so speed could stay boosted. This fix also applies to
    the Energy Drink.
  - A drink while grabbed (speed 0) is now refused instead of saving 0 as the base speed.

New notices (`ShiftShared.COPY.Notices`): `CoinGreed`, `Echo`, `Adrenaline`. New constants: `RepairShared.ECHO_UNTIL_ATTRIBUTE`, `ECHO_HOLD_ATTRIBUTE`.

## Lobby UI (Phase 4)

### Class collection layout

`StarterGui.RoleScreen.Content.Right.Grid` is now a horizontal **ScrollingFrame** (was a Frame + UIGridLayout):

| Setting | Value |
| --- | --- |
| Size | 510 × 216 (was 200, so the 1.05 hover grow is not clipped) |
| Layout | UIListLayout, horizontal, gap 11 (was 14) |
| Padding | 4 left / 4 right / 6 top |
| Scrollbar | 4 px, colour 6E6962 at 0.2 transparency, copied from the gacha odds list |
| Canvas | `AutomaticCanvasSize` X |

- The 4 shop cards still fit exactly (510 / 510), so the Shop tab has no scrollbar. The 7 Sins scroll.
- The grid's `SelectionGroup` is on, so gamepad selection scrolls a card into view on its own.
- `RoleScreen.scrollTo` centres the selected card when the screen opens (it opens on the worn class) and when the tab
  changes.

### Rarity, ownership and text

- **Rarity rings:** Sin cards and the detail card use the gacha screen's rarity colours.
  - Rare 788C96, Epic 966EA0, Legendary D9A93A.
  - Attributes `RareRing` / `EpicRing` / `LegendaryRing` were copied from `GachaScreen…ReelCard` onto
    `CardTemplate`.
  - Locked Sins show their ring at 0.55 transparency (`LockedRingTransparency`), the same as the gacha reel.
  - The card label (LOCKED / OWNED / WEARING) is unchanged. Shop classes keep their old ring colours.
- **Detail rarity line:** the detail panel's bottom line reads e.g. "LEGENDARY  LV 4" for Sins. That label
  (`Detail.StateText`) was widened to the perk text's width, 256 px.
- **Shorter perk lines** (`ClassConfig`, identical in both places, hash 52894d18), so they fit on one line:
  - Envy "Echo: next hold %d%% shorter"
  - Gluttony "4 supply slots instead of 3"
  - Pride "Reads %d%% faster, order check"
  - Greed "Tips %d%% bigger, anomaly bonus"
  - Wrath "Runs %d%% faster when hunted"
  - Every Sin's rarity line, perk lines and card name were measured against the real label at LV 10; all fit.
- **Gacha screen:** no layout change was needed.
  - The reel, results and odds rows already read the Sin names and rarities.
  - The Legendary result keeps the existing frame; the reveal sound is the metal clang.

## Gacha odds (Phase 2)

| Tier | Reward | Chance |
| --- | --- | --- |
| Common 50 % | 150 coins | 14.286 % |
| | Tire Patch, Diagnostic Chip, Jump Pack, Energy Drink, Flare | 7.143 % each |
| Rare 30 % | Sloth, Envy | 9 % each |
| | 500 coins, Salt Pouch, Pocket Watch, Lucky Charm | 3 % each |
| Epic 15 % | Lust, Gluttony | 6 % each |
| | 1500 coins | 3 % |
| Legendary 5 % | Pride, Greed, Wrath | 1.667 % each |

- The listed chances add up to 100 %.
- Unchanged: costs (400 / 3600), Robux products, pity 40, duplicate +300 XP, rate limit.
- The gacha screen's odds list is built from these weights when it opens, so it no longer shows The Regular at 5 %.
- **With pity on**, the long-run Legendary rate is about 5.8 % (the 40-pull guarantee adds the rest).

## Tests run (Studio Edit, 2026-12-07)

- **Contract:** `ClassConfig` 9ae89838 and `GachaConfig` 7c10c320 are identical in Lobby and Gameplay.
  `PlayerDataConfig`, `ItemConfig`, `CoinConfig` and `PlayerDataService` were not changed (still 3e461990 /
  11591500 / 78841868 / 16b8bcb0 in both).
- **Every class has config and text:** all 11 have data, text and a working Detail format at LV 1 and LV 10.
- **Profile cleanup (the real `sanitize`, run on a throwaway copy of `PlayerDataService` that was then deleted):**
  - All four legacy classes owned with XP and Inspector equipped: all ownership, XP and the equipped class kept.
  - Night Owl only: kept.
  - The three new Sins owned with XP: kept.
  - Unknown class, non-boolean ownership, NaN / infinite / negative XP: removed or zeroed.
  - A missing class table: rebuilt empty.
- **Odds simulation, 100,000 pulls, seed 20261207:**
  - Without pity, every reward is within 2.21 standard errors of its listed chance.
  - With pity, the rarity split was 49.7 / 29.7 / 14.8 / 5.8 %; pity fired 772 times and the longest run without
    a Legendary was 39.
  - A forced Legendary split 33.5 / 33.5 / 33.1 % between Pride, Greed and Wrath.
- **Duplicates (the real `grantPulls`):**
  - For each of the 7 Sins: a legacy owner gets +300 XP and is not granted the class again.
  - A new Sin is granted on the first pull and gives +300 XP on the second.
  - Pity at 39 gave a Legendary and reset pity.
  - The equipped class never changed.
- **Contract after Phase 3** (identical in both places): `ItemConfig` bde19388, `PlayerDataService` 95736ba6
  (`PlayerDataConfig`, `ClassConfig`, `GachaConfig`, `CoinConfig` unchanged since Phase 2).

### Phase 3 tests (Studio playtests, 2026-12-07)

The perks were called on the live server through a temporary test script that only existed during the playtest.

- **Greed:**
  - Clerk: 25 per correct quarantine.
  - Greed LV 1 on a Night Shift, 7 quarantines: 35 ×5, then 25 (cap 50).
  - Endless, 17 quarantines: 35 ×15, then 25 (cap 150).
  - Greed LV 10: 44, 44, 37, 25 (cap 50 reached).
  - Tip multiplier: Greed LV 10 1.19, Clerk LV 10 1.46.
- **Gluttony:**
  - In the shift: 4 slots with keys 5–8; key 8 used the Flare in slot 4.
  - Switching to Clerk dropped slot 4, the Flare stayed in the inventory, and the hotbar went back to 3.
  - A 3-slot class can't get a 4th item.
  - A forced use of an item outside the loadout was refused by the server.
  - Lobby supply screen: "TAKING 4/4" with 4 rows, nothing clipped; as Clerk "3/3", and the server refused a
    4-item `SetLoadout`.
  - Data cleanup: 5 saved → 4 for Gluttony, 3 otherwise; duplicates and unknown IDs removed.
- **Envy** (client, test prompt): a repair hold went from 2.00 to 1.94 s (3 %) while charged, back to 2.00 at
  expiry. A non-repair prompt was unchanged.
- **Wrath:**
  - Direct call: 16 → 17.28 for 3 s, then 16. Same event refused, cooldown refused.
  - Energy Drink then Wrath: 20.80 (×1.3, no stacking), back to 16 after 20 s.
  - A forced Lurker chase triggered once at 34.9 studs: 3 s boost, then the grab (speed 0) released back to 16.
- **Sloth:** night vision on the owner's client only (off on the server); badge "SLOTH  LV 1".
- **Real Lobby pull** (profile loaded this session):
  - x10 for 3600 coins, coins add up;
  - Envy and Lust granted new, an owned Gluttony gave XP;
  - odds rows show Sloth / Envy 9.0 %, Lust / Gluttony 6.0 %, Pride / Greed / Wrath 1.7 % each.
- **Not tested:**
  - Envy getting a charge from a real teammate's repair (needs two players), and the charge being spent on a
    real repair hold;
  - Lust's whisper and Pride's hints (code unchanged);
  - two or four players at once;
  - a full Night Shift / Endless run;
  - phone and gamepad;
  - Robux receipts.
- **Gamepad note (existing gap):** the item hotbar has no gamepad binding, only keys and tap / click.

### Phase 4 tests (Lobby playtest, 2026-12-07)

- **Before the change:** the Gacha tab showed only Sloth / Envy / Lust / Gluttony.
- **After:**
  - All 7 Sins are in one scroll row. It opened scrolled to the worn Wrath (the 7th card), counting "4/7".
  - The rings show rarity: gold Pride / Greed / Wrath (Greed dimmed as locked), purple Gluttony.
  - The detail line reads "LEGENDARY  LV 1"; screenshot checked.
- **Gamepad:** selecting Sloth scrolled to 2, selecting Wrath scrolled back to 211.
- **Shop tab:** 4 cards, canvas 510 = window 510, no scroll.
- **Real x10 pull:** results showed PRIDE as a Legendary duplicate (+300 XP) with the Legendary frame; the reel
  showed WRATH / LUST / ENVY cards.

## Open items

1. **Sin emblems:** the prompt suggests one per Sin (clock, cracked mirror, eye, mouth, crown, coin, fist). They
   are not made: they need image assets (drawn, or uploaded by the owner). Today each Sin is told apart by its name,
   tagline, lore and rarity ring.
2. **Not tested yet:**
   - Envy getting a charge from a real teammate, and spending it on a real repair hold;
   - 2–4 players at once, several Greed or Wrath players;
   - a full Night Shift and Endless run;
   - a real phone (the screens scale with `ScreenFit`; touch scrolling of the row is standard but not tried);
   - Robux receipts.
3. **Item hotbar on gamepad:** no gamepad binding (this was missing before this work).
4. **The odds display rounds to one decimal**, so the three Legendary Sins show 1.7 % each (5.1 % total on screen).
   The real chance is 1.667 % each.

## Backups

`ServerStorage.ScriptBackups.2026-12-07_BeforeSevenSins` in both places:
- **Lobby:** the 6 contract modules, `RoleScreen`, `GachaScreen`, `SupplyScreen`, `SupplyCounter` and their
  ScreenGuis.
- **Gameplay:** the 6 contract modules, `ClassController`, `ItemController`, `ItemService`, `PerkConfig`,
  `CoinPickupService`, `ShiftService`, `ProcedureService`, `WorkshopService`, `AnomalyCatalog`, and
  `MainHUD.BottomRight.Items`.

## Phase 0 audit (2026-12-07, before any change)

Both places were open for the Lobby part: the contract modules were byte-identical, the gacha odds list is a
ScrollingFrame filled from the weights, and the class collection (`RoleScreen.Content.Right.Grid`, 510 × 200, cells
117 × 196, gap 14) fits exactly one row of 4 cards.

### Contract modules (Gameplay hashes, FNV-1a 32 of `Source`)

| Module | Hash | Lines |
| --- | --- | --- |
| `ReplicatedStorage.PlayerData.PlayerDataConfig` | 3e461990 | 71 |
| `ReplicatedStorage.PlayerData.ClassConfig` | f92e0450 | 201 |
| `ReplicatedStorage.PlayerData.GachaConfig` | 8edebcea | 165 |
| `ReplicatedStorage.PlayerData.ItemConfig` | 11591500 | 77 |
| `ReplicatedStorage.PlayerData.CoinConfig` | 78841868 | 19 |
| `ServerScriptService.PlayerData.PlayerDataService` | 16b8bcb0 | 790 |

These still need to be compared with the Lobby copies.

### Status of each feature

| Feature | Status | Where / note |
| --- | --- | --- |
| Class data: `Class.Selected`, `Class.Owned[id]`, `Class.Xp[id]` | IMPLEMENTED AND VERIFIED (earlier entries) | `PlayerDataService.sanitize` rebuilds `Owned` from `ClassConfig.ORDER` only |
| Levels: MAX 10, `XpForLevel = 150 + 75(L-1)`, `Base + PerLevel(L-1)` | IMPLEMENTED AND VERIFIED | `ClassConfig.LevelFor` / `Fraction` / `Multiplier` |
| Gacha roll, pity 40, rate limit 1 s, server side | IMPLEMENTED AND VERIFIED | `GachaConfig.Roll`, `PlayerDataService.onGachaPull` |
| Duplicate class gives +300 XP | IMPLEMENTED AND VERIFIED (Night Owl) | `grantPulls`. There is no max-level policy: XP keeps adding past LV 10, and the level stays 10. |
| Robux pulls (3735713171 / 3735713219), receipt idempotency | IMPLEMENTED BUT NOT FULLY VERIFIED | Tested through the debug `Receipt` hook, not with a real purchase |
| Exact odds per reward | IMPLEMENTED | `GachaConfig.Chance` is worked out from the weights at runtime, so the rows follow the pool automatically. The UI still needs a look in the Lobby. |
| Night Owl night vision | IMPLEMENTED AND VERIFIED | `Lighting.NightVision` (ColorCorrection), switched on only on the owner's client by `ShopClient.ClassController` |
| Medium whisper | IMPLEMENTED AND VERIFIED (forced anomaly) | `ItemService.onAnomaly` hooks `AnomalyDirector.OnEvent`: 40 studs × class bonus, "Whisper" notice to that player only |
| Inspector hint + faster reads | IMPLEMENTED AND VERIFIED | `WorkshopService`: scanner `Hint` = Plate / Mileage / Both / Match, gauge = lowest wheel; `ReadTime` 10 % + 2 %/level (Diagnostic is 15 % + 3 %/level) |
| Regular tips + double anomaly coins | IMPLEMENTED BUT NOT FULLY VERIFIED | Tip: `ShiftService.settle` uses `ClassConfig.Best(all players, "Tip")`: one team-wide tip multiplier, the best one wins, no stacking. Coins: `CoinPickupService.RewardAnomaly` gives every player 25 × `AnomalyCoins` (2 for Regular). |
| Loadout size 3 | IMPLEMENTED AND VERIFIED | `ItemConfig.LOADOUT_SIZE` is used by `sanitize` (trims on load), `onSetLoadout`, the debug `GiveItem` and `ShopClient.ItemController` (builds exactly 3 slots, keys 5/6/7) |
| Item use | IMPLEMENTED AND VERIFIED | `ItemService.onUse` checks `PlayerDataService.Loadout`; `UseItem` spends one |
| Class change only in the Lobby | IMPLEMENTED | Gameplay has only the `SetSetting` remote; `SetClass` / `BuyClass` / `GachaPull` / `SetLoadout` exist only in the Lobby |
| Repair finished event | IMPLEMENTED | `ProcedureService.OnFinished(callback(car, player))`. A flat tyre finishes through `WorkshopService.markRepaired` instead. |
| Threat chase event | NOT IMPLEMENTED | The only chasing threat is `AnomalyCatalog` "Lurker" (variants Stalker speed 9, Rusher 13). Its `Run` loop knows its target but emits no event. |
| Shared movement-speed system | NOT IMPLEMENTED | Speed is written directly in several places: `ItemService.boostSpeed` (Energy Drink), the Lurker grab (saves and restores `WalkSpeed`), `NightSignService` (`*= SLOW_FACTOR`), `HorrorController` (client). |
| Lobby RoleScreen collection (4 cards per tab) and GachaScreen | UNKNOWN / NEEDS INSPECTION | Lobby not open |

### Odds today (from the weights)

- **Common 50 %** (weights 2/1/1/1/1/1):
  - 150 coins 14.29 %;
  - each of the 5 items 7.14 %.
- **Rare 30 %** (Night Owl 3, other 4 rewards 1 each):
  - Night Owl 12.86 %;
  - 500 coins, Salt Pouch, Pocket Watch, Lucky Charm 4.29 % each.
- **Epic 15 %** (2/2/1):
  - Medium 6 %, Inspector 6 %, 1500 coins 3 %.
- **Legendary 5 %:**
  - The Regular 5 %.

### Risks and conflicts found

1. **The data contract must change in both places together.** `sanitize` rebuilds `Class.Owned` from
   `ClassConfig.ORDER`. If one place has the new `ClassConfig` and the other the old one, a player who owns Envy,
   Gluttony or Wrath loses that ownership the next time they load into the old place.
   - Both places must be updated and saved together, and published together by the owner.
2. **Greed vs Clerk.**
   - Tips are team Workshop cash (`EconomyService.Deposit`), and the best tip multiplier on the team wins.
   - The Regular today is 25 % + 3 %/level (52 % at LV 10). Clerk is 10 % + 4 %/level (46 % at LV 10).
   - So The Regular is better at tips than the purchasable tip class at every level.
3. **Gluttony.**
   - `sanitize` trims the loadout to 3 on every load, and the hotbar builds 3 slots once at start.
   - Item keys and text are fixed at 3: `KEYS` 5/6/7, `COPY.Keys`, and the strings "You can take 3 items" and
     "Take up to 3 items".
   - The hotbar has no gamepad binding today (keys 5–7, click and tap only).
4. **Envy.** Hold times are applied on the client, the same way as Mechanic's `RepairHold`.
   - Minigame steps have `HoldDuration` 0, so an Echo can only shorten plain hold steps.
5. **Wrath.**
   - There is no chase event, so one needs to come out of the Lurker `Run` loop.
   - The Lurker grab saves the victim's current `WalkSpeed` and restores it 2.5 s later, so a boost active at
     the grab would be put back after it should have ended (Energy Drink has the same problem today).
6. **Pride.** Its ORDER CHECK row flags plate and mileage mismatches.
   - A mileage mismatch is only ever created by an anomaly definition (`AnomalyDefinitions:166`, odometer rolled
     back). So "MILEAGE" on the row means that car carries that anomaly.
   - Any player can find the same thing by comparing the scanner odometer with the work order. Pride saves that
     step, but it still covers only those two tells.
