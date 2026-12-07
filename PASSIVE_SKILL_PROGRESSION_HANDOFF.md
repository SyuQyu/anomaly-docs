# Seven Sins passive skill progression

Started 2026-12-07 (Aizu + Claude).

Status: **Phase 0 (audit) and Phase 1 (skill data in `ClassConfig`) done, not saved, not published.** The owner
accepted the five recommended defaults. Phase 1 adds data and helpers only; no gameplay or UI behaviour has changed
yet. Lobby and Gameplay must be saved together at the end.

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

`ServerStorage.ScriptBackups["2026-12-07_BeforePassiveSkillProgression"]` in both places. So far it holds the old
`ClassConfig` (52894d18); later phases add each script before they edit it.
