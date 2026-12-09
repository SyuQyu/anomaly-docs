# Game passes

Added 2026-12-09 (Syu + Claude). Lobby + Gameplay, saved Gameplay v600 + Lobby v310, not published.

## The passes (universe 10777476810)

| Key | Pass | Id | Price | Effect |
| --- | --- | --- | --- | --- |
| DoubleCoins | 2x Coins | 2114845393 | 299 R$ | Coins from `Pickup`, `Anomaly`, `Greed`, `Endless` and the end-of-shift reward are doubled |
| DoubleXp | 2x XP | 2114707340 | 249 R$ | Level XP and class XP from `RecordShift` are doubled |
| ExtraSlot | +1 Item Slot | 2113397379 | 199 R$ | One more loadout slot (3 → 4, or 5 with a class that already gives +1) |
| BiggerStacks | Bigger Stacks | 2113821454 | 149 R$ | `ItemConfig.MaxStack(passes)`: 40 of each item instead of 20 (buy, gacha, admin, sanitize) |
| FastHands | Fast Hands | 2114779293 | 249 R$ | Hold-to-repair prompts (those with `BaseHold`) take 0.75x, in `ShopClient.ClassController.apply`, on top of the class scale. Interactive minigames (wheel, battery) are not sped up |
| SecondWind | Second Wind | 2115085385 | 349 R$ | Endless only: if anyone in the server owns it, the first wrong call of the run is not a strike (`shift.Forgiven`, notice `SecondWind`). Nothing in the game kills players, so a revive would do nothing; this replaced it |
| WorkshopTycoon | Workshop Tycoon | 2113223421 | 299 R$ | `EconomyService.PayMultiplier()` (1.5 when the workshop host owns it) scales customer pay in `ShiftService.serve` and retail sales in `RetailCustomerService.finishPaid` |
| NightOwl | Night Owl | 2114507340 | 99 R$ | Gold `[NIGHT OWL]` chat tag (`StarterPlayerScripts.PassChatTag`, sole owner of `TextChatService.OnIncomingMessage`, both places) and the lobby car you host painted with `workspace.LobbyCars` attribute `NightOwlPaint` (parts named `*_Paint`, restored when you stop hosting) |
| VipCar | VIP Car | `MatchConfig.BIG_CAR_PASS_ID` (2114779270) | existing | Unchanged, still handled by `CarService`; only listed in the shop |

All eight new passes use Roblox's default icon. Matching icons are drawn (yellow paint stroke, `2x` / `+1`, Special Elite label)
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

## Second batch tested (Studio, owner account)

- Lobby: all `Pass_*` true; `MaxStack` 20 / 40; hosting CAR 02 paints it night blue, leaving restores the beige;
  a chat message arrives with the gold `[NIGHT OWL]` prefix.
- Gameplay: `EconomyService.PayMultiplier()` = 1.5 for the host; a test prompt with `BaseHold = 2` became 1.5 s.

## Admin grants (both places)

- Admin panel section **GAME PASSES (TARGET, NEGATIVE AMOUNT REMOVES)** lists all nine passes. A positive amount
  gives the pass to the target, a negative amount takes the admin grant away.
- Granted passes are saved in `profile.Data.GrantedPasses` (key → true), separate from `Passes`, because the join
  check (`UserOwnsGamePassAsync`) rewrites `Passes`. `sanitize` adds every granted key back into `Passes`, so a grant
  survives rejoins and works in both places.
- Removing re-checks real ownership: a pass the player bought stays on.
- Code: `PlayerDataService.AdminGrant(player, "Pass", key, amount)`, `AdminServer` expander `Passes` + handler `Pass`,
  wording `AdminConfig.COPY.PassGiven` / `PassRemoved`. Lobby `CarService` now also treats `Pass_VipCar` as owning
  the VIP car (attribute change → `onPassGranted` / `refreshPass`).
- Tested in Studio: catalog lists 9 passes in both places, give / remove / unknown key, `GrantedPasses` written.
  Not tested: a rejoin with a granted pass (Studio does not save), and a non-owner (the owner account owns every pass,
  so removing never turns it off here).

## Not tested

- A real purchase by a non-owner (live), and the purchase prompt itself.
- `RecordShift` XP doubling was only reasoned, not run.
- Second Wind was not run (needs an Endless run with a wrong call).
- Workshop Tycoon on a real customer payment (only the multiplier was read).
- Five items on a phone HUD.
- The inventory hint still says "up to 3 items" (from `SupplyCounterConfig.COPY.InventoryHint`).
