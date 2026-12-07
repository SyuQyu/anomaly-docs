# Seven Deadly Sins class rework

Started 2026-12-07 (Aizu + Claude).

Status: **Phases 0–2 done in both places (not saved, not published).** Phase 3 (gameplay perks) and Phase 4 (class
collection UI) are not started.

> **Do not publish either place until Phases 3–4 are done.** Envy, Gluttony and Wrath can already be pulled but have
> no gameplay effect yet. Greed lost its double anomaly coins; its capped coin bonus comes in Phase 3. The Lobby
> collection still lays out 4 cards per row, so the 7 Sins overflow it.

## Roster and data mapping

| Internal ID (kept forever) | Shown as | Rarity | Gacha weight in tier | Chance | Perk |
| --- | --- | --- | --- | --- | --- |
| `NightOwl` | SLOTH, the night owl | Rare | 3 / 10 | 9 % | Night vision, own client only (unchanged) |
| `Envy` (new) | ENVY, the copycat | Rare | 3 / 10 | 9 % | Echo charge after a teammate's repair: next hold 3 % shorter (+0.2 %/level, 4.8 % at LV 10), expires after 45 s *(Phase 3)* |
| `Medium` | LUST, the medium | Epic | 2 / 5 | 6 % | Whisper (unchanged) |
| `Gluttony` (new) | GLUTTONY, the quartermaster | Epic | 2 / 5 | 6 % | 4th supply slot while worn *(Phase 3)* |
| `Inspector` | PRIDE, the inspector | **Legendary** (was Epic) | 1 / 3 | 1.667 % | Order check + lowest wheel + reads 10 % faster (+2 %/level) (unchanged) |
| `Regular` | GREED, the regular | Legendary | 1 / 3 | 1.667 % | Team tips +10 % (+1 %/level, 19 % at LV 10), was 25 % + 3 %/level. Bonus coins for each correct quarantine: 10 + 1/level, capped at 50 per Night Shift and 150 per Endless Night *(Phase 3)* |
| `Wrath` (new) | WRATH, the warden | Legendary | 1 / 3 | 1.667 % | Adrenaline: +8 % speed (+0.2 %/level) for 3 s (+0.1 s/level) when a threat hunts them, 75 s cooldown, range 35 *(Phase 3)* |

- The perk numbers live in `ClassConfig.CLASSES.<id>` (`Base`, `PerLevel`, `Perk = {...}`).
- New helpers: `ClassConfig.Perk(id)`, `ClassConfig.ExtraSlots(id)`.
- `ClassConfig.ORDER` (the card order): Mechanic, Diagnostic, Security, Clerk, NightOwl, Envy, Medium, Gluttony,
  Inspector, Regular, Wrath.
- The four shop classes are unchanged: prices, products, perks.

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
- **Not tested yet:** a real pull in a Lobby playtest (the profile does not load in Studio without API access);
  Robux receipts; anything in a shift.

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
