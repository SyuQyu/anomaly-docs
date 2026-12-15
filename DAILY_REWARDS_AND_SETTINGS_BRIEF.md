# Daily rewards and settings: brief

Two new lobby screens for Car Repair Shop [ANOMALY], lobby place "Mechanic [ANOMALY]" (111351856377896). This is the
plan only; nothing is built yet. Written 2026-12-15 by Aizu + Claude from two reference screenshots the owner sent.

- **Daily Rewards:** a 7-day login calendar with one CLAIM button.
- **Settings:** a tabbed list of options, each row with an icon, a title, a one-line description and a control.

Both screens share one look, so they feel like one family. The look follows the owner's references and the lobby
button rule from earlier today ([UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md) "Paint button rule").

## Latest Settings visual revision: workshop control sheet (Lobby v498, 2026-12-16)

Owner-approved direction: Settings is now a flat 2D printed workshop control sheet in the same print family as the
Weekly Allowance register (paper, ink, rust, Montserrat, thin rules, hazard stripes). It supersedes the v491 dark
scratched Settings look. Layout differs on purpose: three tabs on a dark ink band and full-width control rows.

- **Hierarchy (`StarterGui.SettingsScreen.Content.Panel`, 1400 x 720):** `Edge`, `Grain`, `InnerRule`, `Identity`,
  `IdentityRule`, `Title`, `Subtitle`, `Stamp` (rust oval, `Ring`), `CloseButton` (ink fill, `Inner` line), `HeaderHazard`,
  `Sheet` (`Tabs`, `TabRule`, `List`), templates, `FooterRule`, `FooterLeft`, `FooterHazard`, `FooterRight`.
- **Phone (`StarterGui.SettingsScreen.PhonePanel`, 900 x 340, own `Fit`):** shown when `Content.Fit.Scale < 0.5`.
  Header, CLOSE, hazard, tab band, scrolling list (80-tall rows). Galaxy A06: scale 0.76, text >= 13.7 px, touch
  targets about 46 px.
- **Rows and keys (unchanged):** Audio: Ambience `MusicVolume`, Sound effects `SfxVolume`, Interface and scenes
  `UiVolume` (sliders). Display: Reduce motion `ReduceMotion`. Gameplay: Awakening scenes `AwakeningScenes`
  (PLAY 0 / SKIP 1), Daily reward pop-up `DailyPopup`. Same `SetSetting` remote and server clamp/rate limit.
- **Behaviour added:** Esc and gamepad B close the screen; the CLOSE label reads `CLOSE [ESC]`, `CLOSE [B]` or
  `CLOSE` from `PreferredInput`; an unconfirmed save rolls back to the saved attribute after `CONFIRM_SECONDS`.
- **Tokens:** `SettingsConfig.LOOK` (tab, choice, icon ids, close keys, phone margin); instance colours: row
  `2C2A26`, row rule `4A473F`, tile `1B1A17`, slider track `4A4740`, thumb `F2EEE3`, light text `E8E2CF`, muted
  `B5AE98`.
- **Tested / not tested:** see PROGRESS 2026-12-16.

## Latest visual revision: Weekly Allowance register (Lobby v494, 2026-12-15)

Owner-approved direction: a flat 2D printed workshop allowance register. It replaces every earlier Daily Rewards
look (v476 light smoky, v489 dark scratched, v491 rust). Settings moved to the same print family in v498 (section above). Functionality is unchanged.

- **Hierarchy (`StarterGui.DailyScreen.Content.Panel`, 1240 x 740):** `Edge` (UIStroke 3 px ink), `Grain`
  (`99310308346139` tinted `5C5647`, 0.86), `InnerRule`, `Identity`, `Title`, `Subtitle`, `RecordLabel`, `DayOf`
  (record value `01/07`), `Stamp` (rotated text with a rust UIStroke), `CloseButton` (ink outline), `HeaderRule` +
  `HeaderRuleThin`, `Days` (UIListLayout, no padding), `CardTemplate`, `ClaimButton` (flat rust, Sheen removed),
  `Countdown`, `Note` (rotated paper note), `HazardRule`, `Hazard` (tiled stripe `123872035931035`).
- **Card template (163 x 330):** `Edge`, `Head` (46 tall, with `DayLabel`), `Icon` (64), `Amount`, `Unit`, `Bonus`
  (rust strip, Day 7 only), `StatusRule`, `Status` (TODAY / LOCKED), `Strip` (CLAIMED, slides up), `Frame` (today
  outline), `Motion`.
- **States:** claimable today = rust head, rust outline, TODAY. Claimed = darker paper, faded ink, icon 0.6, `Strip`.
  Today claimed = claimed look with a faint rust outline. Future = ink head, LOCKED. Day 7 = WEEKLY BONUS strip.
- **Icons:** our own line art, `art/daily-register/make_daily_icons.py` (Coins `88961369173508`, EnergyDrink
  `99311806328370`, Flare `127765514487258`, FreePull `113638586714285`, Hazard `123872035931035`). No Toolbox assets.
- **Font:** Montserrat only (ExtraBold title/amount/record, Bold labels/buttons, SemiBold subtitle/countdown).
- **Tokens:** all in `DailyRewardConfig.LOOK` (PaperBase `C5BEA8`, Ink `24221D`, InkSecondary `5C5647`, FadedInk
  `8E8672`, Rust `B4472C`, CardPaper `CEC7B1`, ClaimedPaper `BBB49D`, ClaimedHeader `7D7562`, ClaimedStrip `3A3631`,
  DoneButton `5C5647`, Icons, StripIn, Compact). Copy in `DailyRewardConfig.COPY` (new: Identity, Subtitle, Record,
  Today, Locked, ItemAmount, Stamp, Note). Reward table untouched.
- **Controller (`LobbyClient.DailyScreen`):** draws icons and states from config, slides the CLAIMED strip and punches
  the amount after a claim, both skipped when `Setting_ReduceMotion` is on.
- **Phone (Lobby v495):** when `Content.Fit.Scale < LOOK.CompactFit` (0.5) the controller hides `Content` and shows
  `StarterGui.DailyScreen.PhonePanel` instead. It is its own 860 x 330 paper panel sized to the real screen (its `Fit`
  UIScale = the free width/height after the topbar inset and `LOOK.Phone.Margin`), so it is not squeezed into the
  1600 x 900 canvas. Layout: header (identity, title, RECORD NO., CLOSE), a large `TodayCard` on the left (today's
  reward, rust TODAY head, WEEKLY BONUS on Day 7, CLAIMED strip), a row of seven `MarkerTemplate` day markers (number,
  icon, rust outline on today, faded when claimed), a 552 x 70 CLAIM REWARD button and the countdown. Galaxy A06
  (705 x 338): scale 0.79, amount 36 px, unit 15 px, CLAIM 435 x 55, CLOSE about 46 px tall; every label at least 13 px.
- **Tested (Studio, `TestOffsetSeconds`):** claim Day 1 (+100), duplicate refused, missed day restarts at Day 1,
  Days 2-7 (Energy Drink no coins, +200, +250, Flare, Day 7 FreePulls 0 -> 1), cycle restart to Day 1, all card
  states and button text, strip slide + punch. **Not tested:** Reduce Motion path, free pull spent at the gacha after
  this change, respawn with the screen open, gamepad, real UTC midnight, live server.

## As built (Lobby v476, 2026-12-15)

The first build used the lobby's dark paint skin. The owner said to copy the reference instead, design **and font**,
so both screens were rebuilt in the reference look. Where this section and the plan below differ, this section wins.

- **Look:** light smoky panel, Montserrat (ExtraBold title and amounts, Bold labels), black CLOSE plate, wide red CLAIM,
  light grey day cards, a dark `CLAIMED` strip on claimed days, a red outline on today. Settings uses the same skin:
  black icon tiles, red open tab and chosen option, a white box with a red fill for checkboxes, a red slider fill.
  Tokens: [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md) "Exception: Daily Rewards and Settings".
- **Cards** show `+amount` and the unit (`+100 COINS`, `+1 ENERGY DRINK`, `+1 FLARE`, `+1 FREE PULL`); day 7 has the
  red line `BIG DAY`. Day 7 is one free-pull credit (`Daily.FreePulls`, max 99); the next single pull at the gacha
  costs 0 coins. No banner cosmetic.
- **Settings rows:** Audio: Ambience, Sound effects, Interface and scenes (sliders, new `Ambience` and `Effects`
  SoundGroups). Display: Reduce motion. Gameplay: Awakening scenes (PLAY / SKIP), Daily reward pop-up. Dropped: Film
  grain, Camera sensitivity, Hide lobby HUD, the "Short" awakening option.
- **Code:** `DailyRewardConfig` / `SettingsConfig` (`LOOK` holds the colours), `LobbyClient.DailyScreen` /
  `SettingsScreen`, `ServerScriptService.DailyRewards.DailyRewardServer`, `PlayerData.Remotes.ClaimDaily`.
  Backups: `ScriptBackups.2026-12-15_BeforeDailyAndSettings`, `..._BeforeReferenceSkin`.
- **Tested in Studio Play:** claim days 1–7 (clock offset), same-day refusal, missed day and day 8 reset, free pull at
  the gacha, pop-up rules, every settings control saving, Reduce Motion, SKIP awakening; after the reskin, both screens
  looked at again, a real claim (+100 coins, card flips, COME BACK TOMORROW), tabs and choices recolour.
- **Not tested:** phone layout (Device Simulator), the real UTC midnight rollover, respawn with a screen open, a live
  server. `PlayerDataConfig` and `PlayerDataService` are **not yet copied to the Gameplay place** (they must stay
  identical; the old Gameplay copy ignores the new keys, so nothing breaks meanwhile).

## 1. What the references show

### Daily Rewards reference

- A light panel with a smoky white paper texture. Thin dark frame around it.
- Top left: a big bold title `DAILY REWARDS`, and under it a small red line `DAY 3 OF 7`.
- Top right: a dark `CLOSE` plate with white bold text.
- A row of **7 equal cards**, small even gaps between them:
  - `DAY n` at the top in bold, then a big `+3`, then a small grey unit word (`REROLLS`).
  - An optional red bonus line under it (`+1 CLAN` on days 3 and 7).
  - **Claimed days** are faded grey and have a dark `CLAIMED` strip along the bottom.
  - **Today** has a red outline.
  - **Future days** are plain light cards.
- A wide **red CLAIM** button centred under the cards.
- A small grey countdown at the bottom: `Day resets in 07:51:58`.
- Everything is uppercase bold sans serif except the countdown.

### Settings reference

- Tabs across the top, each with an icon and a word (`Audio`, `Display`, `Other`). The open tab is filled with the
  accent colour, the others are light.
- A scrolling list of rows. Each row is a light rounded plate with:
  - a square coloured **icon tile** on the left;
  - a bold **title** and a smaller grey **description** under it;
  - a **control** on the right: a checkbox, or a small segmented choice (`Off` / `4:3` / `Cinema`), where the chosen
    option is filled.
- A thin scrollbar on the right.

We take the **layout and components** of both references. We draw them in **one skin** (the Daily Rewards look: light
paper, dark bold text, one red accent). The glossy blue of the settings reference would clash with the rest of the
lobby, so it is not used (decision D1).

## 2. Shared look

All sizes are design px on the lobby's 1600 × 900 canvas (`Content` + `Fit` UIScale, like `GachaScreen`).

| Token | Value | Notes |
| --- | --- | --- |
| Panel surface | brushed frame `97262305096663` (Slice) tinted `E6E3DC`, grain tile `99310308346139` at 0.85 transparency | the light paper look; both assets are already in the lobby |
| Panel edge | thin `191916` outline, 2 px | like the reference frame |
| Card / row plate | `D9D6CF` at 0.15 transparency, corner 6 | light grey cards and rows |
| Text, main | `161514` | |
| Text, secondary | `6B6964` | units, descriptions, countdown |
| Text, faded (claimed) | `8F8F8C` | |
| Accent red | `B8322A` | today outline, bonus lines, CLAIM, open tab, chosen option, ticks |
| Dark plate | `191916` with `E6E3DC` text | CLOSE, CLAIMED strip |

**Fonts** (through `ReplicatedStorage.TypeSheet` tags, `FontFace` left at default):

| Use | Tag | Size |
| --- | --- | --- |
| Screen title (`DAILY REWARDS`, `SETTINGS`) | `TypeButton` (Josefin Sans Bold) | 52 |
| Sub line (`DAY 3 OF 7`) | `TypeButton` | 22, red |
| Card day (`DAY 1`) | `TypeButton` | 26 |
| Card amount (`+3`) | `TypeDisplay` (Special Elite, big numbers) | 56 |
| Card unit (`COINS`) | `TypeButton` | 17, secondary |
| Card bonus (`+1 BANNER`) | `TypeButton` | 18, red |
| Row title | `TypeButton` | 24 |
| Row description | `TypeBody` (Josefin Sans Regular) | 17, secondary |
| Countdown | `TypeBody` | 18, secondary |
| Buttons | per the Paint button rule (left aligned, margin 0.45 × height) | |

Screen titles are Josefin Bold like the reference, not Special Elite. This differs from the current rule "titles are
Special Elite" (decision D2).

**Buttons** use the existing tiers:
- CLOSE: Medium (190 × 60), dark plate.
- CLAIM: Hero height (92), 420 wide, red paint `B8322A`, `E6E3DC` text 34. **Centred text** here, as in the reference.
  It is the one exception to the left-align rule, because it sits alone under a centred row (decision D3).
- Tabs: Small (50), with an icon.
- Segmented options: Compact (42).

**Touch:** every control is at least 44 × 44 design px (`Content.MinTouch`).

**Motion:** open with the existing `PaintPanel` slide (`PaintUIConfig.OPEN_INFO`); buttons use `PaintButton` hover and
press. With Reduce Motion on (Settings), both are skipped.

## 3. Daily Rewards screen

### Layout (design px)

```
+----------------------------------------------------------------------------------------------+
|  DAILY REWARDS                                                               [  CLOSE  ]     |
|  DAY 3 OF 7                                                                                  |
|                                                                                              |
|  +-------+ +-------+ +=======+ +-------+ +-------+ +-------+ +-------+                       |
|  | DAY 1 | | DAY 2 | | DAY 3 | | DAY 4 | | DAY 5 | | DAY 6 | | DAY 7 |                       |
|  |  100  | |  150  | |   1   | |  200  | |  250  | |   1   | |   1   |                       |
|  | COINS | | COINS | | DRINK | | COINS | | COINS | | FLARE | | PULL  |                       |
|  |       | |       | |       | |       | |       | |       | |+BANNER|                       |
|  |CLAIMED| |CLAIMED| |       | |       | |       | |       | |       |                       |
|  +-------+ +-------+ +=======+ +-------+ +-------+ +-------+ +-------+                       |
|                                                                                              |
|                               [          CLAIM          ]                                    |
|                                 Day resets in 07:51:58                                       |
+----------------------------------------------------------------------------------------------+
```

- **Panel:** 1060 × 640, centred. Padding 44 left and right, 40 at the top.
- **Title block:** title at (44, 40), sub line 6 under it.
- **CLOSE:** top right, 40 from the top and the right edge.
- **Cards:** 7 × 128 wide, gap 12 (total 968), 290 tall, starting 150 from the top.
  - Inside a card: day label 22 from the top; amount centred at 40 % of the height; unit 8 under the amount; bonus
    line 14 under the unit.
  - **Claimed:** card at 0.5 transparency, text faded; a 36-tall dark strip at the bottom with `CLAIMED` (17).
  - **Today, claimable:** 3 px red outline (`UIStroke`), full colour.
  - **Today, already claimed:** like claimed, plus a red outline 1 px.
  - **Future:** full colour, no outline.
  - **Day 7** is the big day: same size, red bonus line.
- **CLAIM:** 420 × 92, centred, 30 under the cards.
  - When today is claimed it turns into a dark plate reading `COME BACK TOMORROW` and does nothing.
- **Countdown:** centred, 14 under CLAIM. Ticks once a second while the screen is open (a single `task.delay`
  loop that stops when the screen closes).

### Phone

Compact mode (the same check `GachaScreen` uses, scaled like `GachaCounterConfig.COMPACT_SCALE`): the cards go to **two rows** (4 + 3), 150 wide,
so the amounts stay readable; the panel grows to 760 tall. Text never under 14 design px after scaling.

### How it opens

- **On join to the lobby:** if today's reward isn't claimed, the screen opens by itself 2 s after the lobby HUD
  appears. Not during a gacha, class or supply screen; it waits until they close.
  - Not on a player's very first lobby visit before the First Night tutorial is done
    (`Tutorial.CompletedVersion == 0`), so it doesn't stack on top of onboarding (decision D4).
- **HUD button:** a small calendar plate left of the coins in `TopbarHud`, with a red dot while a reward is waiting.
- CLOSE, or clicking outside the panel, closes it. Claiming doesn't close it; the card flips to claimed.

### Claim feedback

On a successful claim:
- the card's `CLAIMED` strip slides up (0.2 s);
- the amount does a short punch (UIScale 1 → 1.12 → 1, 0.25 s);
- the existing coin counter counts up;
- one sound already in `UISoundConfig` (no new audio IDs).

### Reward table (draft, decision D5)

Kept in a new config module, `ReplicatedStorage.PlayerData.DailyRewardConfig`:

| Day | Reward | Bonus line |
| --- | --- | --- |
| 1 | 100 coins | |
| 2 | 150 coins | |
| 3 | 1 Energy Drink (`EnergyDrink`) | |
| 4 | 200 coins | |
| 5 | 250 coins | |
| 6 | 1 Flare (`Flare`) | |
| 7 | 1 free gacha pull | + a banner cosmetic, first cycle only |

For scale: one pull costs 400 coins, and ten cost 3600. A full week is worth about 700 coins plus two items and a
pull. After day 7 the cycle starts again at day 1.

### Rules (server)

- **Day boundary:** UTC midnight. Day index = `os.time() // 86400`. The countdown shows the time to the next UTC
  midnight.
- **One claim per UTC day.**
- **Streak:**
  - If yesterday was claimed, today is the next day of the cycle.
  - If a day was missed, the cycle **restarts at day 1** (decision D6: the gentler option is "carry on where you
    stopped").
- Saved in the profile:
  `Daily = { Day = 0, LastClaimDay = 0, Cycles = 0 }`. `Day` is the last claimed day (0–7), `LastClaimDay` is the UTC
  day index of the last claim.
- **Claim flow:**
  1. The client fires `ClaimDaily` (new RemoteFunction).
  2. The server checks the profile is loaded, the rate limit (1 s), and that today isn't claimed.
  3. The server grants the reward through existing profile paths (find the coin grant that shifts use in Phase 1):
     coins to `Coins`, items to the `Items` stack capped at `ItemConfig.MAX_STACK`, and the pull as a free-pull
     counter that the gacha reads (D5).
  4. It writes `Daily`, then mirrors `DailyDay`, `DailyClaimedToday` and `DailyNextReset` as player attributes for
     the client.
- The client never decides what is owed; it only renders the attributes.

## 4. Settings screen

### Layout (design px)

```
+---------------------------------------------------------------------------------------------+
|  SETTINGS                                                                    [  CLOSE  ]    |
|                                                                                             |
|  [ AUDIO ]  [ DISPLAY ]  [ GAMEPLAY ]                                                       |
|  +---------------------------------------------------------------------------------------+ |
|  | [icon]  Music                                              [====|---------]  50%     | |
|  |         Lobby and shift music                                                         | |
|  +---------------------------------------------------------------------------------------+ |
|  | [icon]  Reduce motion                                                         [ v ]   | |
|  |         Fewer animations in menus                                                     | |
|  +---------------------------------------------------------------------------------------+ |
|  | [icon]  Awakening scenes                                    [ PLAY ][ SHORT ][ SKIP ] | |
|  |         The cutscene when you get a new Sin                                           | |
|  +---------------------------------------------------------------------------------------+ |
+---------------------------------------------------------------------------------------------+
```

- **Panel:** 980 × 700, centred, same surface as Daily Rewards.
- **Tabs:** Small tier (50 tall), 180 wide, gap 10, 120 from the top.
  - Each tab: a 26 px icon at the margin, then the word, left aligned.
  - **Open tab:** red paint `B8322A` with `E6E3DC` text. Others: light paint with dark text.
- **List:** a `ScrollingFrame`, 190 from the top to 30 above the bottom. Scrollbar 8 wide, `8F8F8C`. Rows are
  stacked with a `UIListLayout`, gap 10.
- **Row:** full width, 92 tall, plate as in §2.
  - Icon tile 60 × 60, 16 from the left, corner 8, one colour per row.
  - Title 24 at 92 from the left; description 17 under it.
  - The control is right aligned, 20 from the right edge.
- **Controls:**
  - **Checkbox:** 48 × 48 light box with a 2 px `191916` stroke. On: a red tick (an icon image).
  - **Segmented:** Compact paint buttons (42 tall, 96 wide, gap 4). The chosen one is red with light text; the others
    are light with dark text.
  - **Slider:** 300 × 8 track (`373734` and `8F8F8C`, the existing progress-bar colours), a 28 px knob, and the value
    in percent at the right (`TypeButton` 18). The whole row height is the touch area. It saves on release.

### Options (draft, decision D7)

| Tab | Row | Control | Saved key | What it does |
| --- | --- | --- | --- | --- |
| Audio | Music | slider | `MusicVolume` (exists) | volume of a new `SoundService.Music` group |
| Audio | Sound effects | slider | `SfxVolume` (exists) | volume of a new `SoundService.Effects` group |
| Audio | Interface | slider | `UiVolume` (new) | volume of the existing `SoundService.Interface` group |
| Display | Reduce motion | checkbox | `ReduceMotion` (new, 0/1) | no hover or press scale, no panel slide, no counter camera sway (`Config.SWAY`) |
| Display | Film grain | checkbox | `FilmGrain` (new, 0/1) | only if a grain or vignette overlay is added to the lobby; otherwise leave the row out |
| Display | Camera sensitivity | slider | `CameraSensitivity` (exists) | read by the Gameplay place's first-person camera; lobby shows it so it can be set before a shift |
| Gameplay | Awakening scenes | Play / Short / Skip | `AwakeningScenes` (new, 0–2) | Play: as now. Short: skip to the possession beat. Skip: straight to the summary |
| Gameplay | Daily reward pop-up | checkbox | `DailyPopup` (new, 0/1) | turns off the automatic pop-up from §3; the HUD button still works |
| Gameplay | Hide lobby HUD | checkbox | `HideHud` (new, 0/1) | hides the bottom bar, crew list and topbar, for screenshots; the settings button stays |

### Saving

- The existing path stays: client fires `SetSetting(key, value)`, the server clamps it to `PlayerDataConfig.SETTINGS`
  bounds and rate limits it (`SETTING_RATE_SECONDS` 0.25), saves it in `Settings` and mirrors `Setting_<Key>`.
- New keys need entries in `TEMPLATE.Settings` and `SETTINGS`. Checkboxes are 0/1 numbers and choices are 0–n
  numbers, so the server code doesn't change.
- A slider sends at most one value when you let go, not on every move.
- A new client `SettingsController` reads the `Setting_*` attributes (and their changed signals) and applies them.
  Today nothing applies them: `MusicVolume`, `SfxVolume` and `CameraSensitivity` are saved but unused.

### How it opens

A gear plate in `TopbarHud`, right of the coins (and the calendar). Also from the pause menu in the Gameplay place
later; that is out of scope here.

## 5. What has to change (where)

| Where | Change |
| --- | --- |
| `ReplicatedStorage.PlayerData.PlayerDataConfig` | `TEMPLATE.Daily`, new `TEMPLATE.Settings` keys, new `SETTINGS` bounds. **Shared contract module: keep it byte-identical in the Gameplay place** |
| `ServerScriptService.PlayerData.PlayerDataService` | normalise `Daily` on load, mirror the `Daily*` attributes, the `ClaimDaily` handler. **Shared contract module: identical in both places** |
| `ReplicatedStorage.PlayerData.DailyRewardConfig` (new) | reward table, copy, pop-up delay, rate limit |
| `ReplicatedStorage.Remotes` | `ClaimDaily` RemoteFunction (Studio instance, not made in code) |
| `StarterGui.DailyScreen`, `StarterGui.SettingsScreen` (new) | built as instances, `TypeLink` to `TypeSheet`, `PaintButton` / `PaintPanel` tags; card and row templates cloned by code |
| `StarterGui.TopbarHud` | calendar and gear plates |
| `LobbyClient.DailyScreen`, `LobbyClient.SettingsScreen`, `LobbyClient.SettingsController` (new modules) | render, open/close, apply settings |
| `SoundService` | `Music` and `Effects` SoundGroups; existing lobby sounds assigned to them |
| `ClassAwakening` | read `Setting_AwakeningScenes` in `CanPlay` / the sequence start |
| `PaintUI` | skip hover/press scale and panel slide when `Setting_ReduceMotion` is 1 |

**Icons:** the row and tab icons need images. They come from the Creator Store through the asset security gate
(images only, recorded in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)) or are uploaded by the owner. Until
then the icon tiles show a one-letter mark in `TypeButton`. No made-up asset IDs.

## 6. Phases

1. **Audit (no changes):** confirm the Gameplay copies of `PlayerDataConfig` and `PlayerDataService` match the lobby's
   hashes; list every lobby `Sound` for the new groups; check `TopbarHud` room on a phone.
2. **Data and server:** config, `Daily` profile field, `ClaimDaily`, attribute mirror; unit tests for the day and
   streak maths (same day, next day, missed day, day 7 wrap, clock at 23:59:59 UTC). Copy the two contract modules
   to the Gameplay place.
3. **Daily screen:** instances, render, claim, pop-up rules, phone layout.
4. **Settings screen:** instances, tabs, the three control types, `SettingsController`, the hooks in `PaintUI` and
   `ClassAwakening`, the SoundGroups.
5. **Tests:** two days simulated by overriding the clock in Studio, a missed day, claim spam (rate limit), a respawn
   with the screen open, LEAVE, Device Simulator on a phone, console clean.
6. **Docs:** handoff, PROGRESS, README.

## 7. Decisions for the owner

| # | Question | Recommendation |
| --- | --- | --- |
| D1 | One light paper skin for both screens, instead of the glossy blue from the settings reference? | Yes, one skin |
| D2 | Screen titles in Josefin Sans Bold like the reference (the lobby rule says Special Elite)? | Yes for these two screens |
| D3 | CLAIM centred, the one exception to left-aligned buttons? | Yes |
| D4 | No automatic pop-up before the First Night tutorial is done? | Yes |
| D5 | The reward table in §3, and is a free pull OK on day 7 (needs a small gacha change) or 400 coins instead? | Table as drafted; free pull |
| D6 | Missed day: restart at day 1, or carry on? | Restart at day 1 |
| D7 | The settings list in §4. Any rows to add or drop? | As listed; drop Film grain unless an overlay is added |
