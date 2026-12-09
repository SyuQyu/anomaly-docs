# Game passes

Added 2026-12-09 (Syu + Claude). Lobby + Gameplay, not published, not saved yet when written.

## The passes (universe 10777476810)

| Key | Pass | Id | Price | Effect |
| --- | --- | --- | --- | --- |
| DoubleCoins | 2x Coins | 2114845393 | 299 R$ | Coins from `Pickup`, `Anomaly`, `Greed`, `Endless` and the end-of-shift reward are doubled |
| DoubleXp | 2x XP | 2114707340 | 249 R$ | Level XP and class XP from `RecordShift` are doubled |
| ExtraSlot | +1 Item Slot | 2113397379 | 199 R$ | One more loadout slot (3 → 4, or 5 with a class that already gives +1) |
| VipCar | VIP Car | `MatchConfig.BIG_CAR_PASS_ID` (2114779270) | existing | Unchanged, still handled by `CarService`; only listed in the shop |

The three new passes use Roblox's default icon. Matching icons are drawn (yellow paint stroke, `2x` / `+1`, Special Elite label)
but could not be uploaded because the folder they are in is not approved for MCP uploads. Upload them, or set icons in the
Creator Dashboard.

## Where it lives (same in both places)

- `ReplicatedStorage.PlayerData.PassConfig`: ids, `ORDER`, effects, `COIN_REASONS`, all shop wording, and the helpers
  `KeyFor`, `Owned(player)`, `CoinMultiplier`, `XpMultiplier`, `ExtraSlots`. **Keep it identical in both places.**
- `ReplicatedStorage.PlayerData.ItemConfig`: `LoadoutSize(classId, passes)` now takes the owned-pass table.
  `MAX_LOADOUT = 5`, key 9 added to `KEYS` and `COPY.Keys`. **Keep it identical in both places.**
- `ServerScriptService.PlayerData.PlayerDataService`:
  - `profile.Data.Passes` (key → true) is the record. `checkPasses` runs `UserOwnsGamePassAsync` before the session
    starts; a successful check sets or clears a key, a failed check keeps what was saved. Then `sanitize` keeps only
    known keys.
  - `PromptGamePassPurchaseFinished` grants on purchase without a rejoin.
  - `render` writes `Pass_<Key>` attributes (a view only; clients read them, the server reads `data.Passes`).
  - `AddCoins` multiplies positive amounts whose reason is in `COIN_REASONS`. `RecordShift` multiplies the shift coin
    reward, level XP and class XP. Admin and debug grants are not multiplied.
  - Every `LoadoutSize` call passes `data.Passes`.

## Shop UI (Lobby)

- `StarterGui.CounterScreen.Content.Panel.Tabs` (preplaced) holds `ItemsTab` and `PassesTab`, clones of `BackButton`
  with the `Ink/Text/IdleInk/IdleText` attributes of the row button. They sit where the Inventory `Header` sits and only
  show in the shop.
- `LobbyClient.SupplyCounter`: pass rows are clones of `RowTemplate`. The button shows the live price from
  `GetProductInfoAsync` (`R$ 299`) or `OWNED` in the taken colour, and opens `PromptGamePassPurchase`. A new
  `Pass_*` attribute says "Unlocked …" with the buy sound. Opening the shop always starts on the item tab.
- `SupplyScreen` and the lobby supply button also count the extra slot.

## Tested (Studio, owner account, so every pass reads as owned)

- Lobby: all four `Pass_*` attributes true on join; tabs switch title, hint and list; OWNED vs live price (by
  clearing attributes on the client); inventory header 0/4 with the slot pass, 0/3 without.
- Gameplay: `AddCoins(10, "Pickup")` gives +20, `AddCoins(10, "Debug")` gives +10; HUD builds 5 item slots.
- Pure checks: `LoadoutSize` 3 / 4 / 5, `KeyFor`, multipliers.

## Not tested

- A real purchase by a non-owner (live), and the purchase prompt itself.
- `RecordShift` XP doubling was only reasoned, not run.
- Five items on a phone HUD.
- The inventory hint still says "up to 3 items" (from `SupplyCounterConfig.COPY.InventoryHint`).
