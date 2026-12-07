# Seven Deadly Sins class rework

Started 2026-12-07 (Aizu + Claude). Status: **Phase 0 audit only. Nothing in Studio has changed.**

## Phase 0 audit (Gameplay place 82609083848662, read only)

The Lobby place (111351856377896) was not open, so its screens and its copies of the contract modules are still to
be checked.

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
