# Terminal UI: the look of the Gameplay place

Built 2026-12-24 (Aizu + Claude), owner decision from two screenshots. Saved v926 to v928, not published. It replaces the rounded "new panel" look
**in the Gameplay place only**. The lobby keeps the rounded look.

## The look

- The whole UI looks like an old security monitor: dark panels, one typewriter-like font. The boxes have their own rules since v1138, see "The boxes".
- **Font:** Roboto Mono everywhere (`UITheme.Fonts`). One letter is about 0.6 x its text size wide. Check long texts.
- **Colours** (`UITheme.Colors`): panel 0D0E0D, line 8E8F8A, text F1F1EC, quiet text ACADA7. Green 6BE585 = good, amber F2C14E = hint,
  red FF4A3F = bad. Use them by name, don't type colours.
- **Keys** are written `[E]`: use `UITheme.Key(text)`.
- **Patterns** stay faint. Strong ones made the owner dizzy.
- **Exception:** things you hold are real objects, not terminal panels. The service order is a paper clipboard and Q opens a metal toolbox instead of the tool wheel, the case files are a cardboard folder, the scanner is a real scanner and the repair steps are on a small job card ([HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md)).
- Text that floats over the world: white or yellow with `TextStrokeTransparency` 0.15, design size 16 or more.

## The boxes (since 2026-12-27, v1138)

Owner decision from a screenshot: the squares changed, the rest stayed.

- A dark grey plate (2D2F34, a bit darker at the bottom) with a 1.5 px light edge (565A62), corners of 5 px, a dark lip of 5 px under it and faint grain. Boxes inside a box are sunk: darker (1B1C20), corners of 4 px.
- The numbers are in `ServerStorage.UIAuthoring.TerminalSkin.BoxSpec`. `BoxSkin.Dress(root)` puts the style on a panel, in Edit only. It is safe to run again. What it has done has the attribute `Box`.
- **The lip is a `UIShadow`** without blur. **A `UIGradient` also darkens the text and pictures of the same object**, so labels with their own text get the lighter `SHADE_TEXT`.
- `SKIP_GUI` and `SKIP` list what it must leave alone: paper, things in the hand, the map, the laptop desktop.
- Backup of all screens before this: `ScriptBackups.2026-12-27_BeforeBoxStyle`.

## The prompt is different (since 2026-12-27, v1130)

Owner decision: **only the proximity prompt** (`MainHUD.PromptAnchor.Prompt`, `PromptController`) has a clean look without a box. The rest of the HUD
keeps the look above. Don't use the ring for other UI unless the owner asks.

- The key sits in a round ring with one short text next to it, in Titillium Web. On touch the ring shows a tapping finger, on a controller the button picture.
- While a key is held, the ring fills up in yellow (`Ring.Right` and `Ring.Left`).
- It shows **one line: the ActionText**. The ObjectText isn't shown, so put everything the player needs in the ActionText.
  - Exceptions are in `ShopClientConfig.PROMPT.JOIN`: "Open", "Close", "Take" and "Restock" get the ObjectText behind them ("Open service window").
  - A Robux price in the ObjectText is always shown.
- It stays below the yellow objective line (`PROMPT.OBJECTIVE_GAP`), also on small phones.
- `TerminalSkin` skips the prompt (`TerminalSpec.SKIP`) and the paper screens (`SKIP_GUI`).
- Backups in `ServerStorage.ScriptBackups`: `2026-12-27_BeforeCleanHud` (old prompt) and `2026-12-27_CleanHudEverywhere` (a version with the whole HUD in
  this style, saved as v1127. The owner chose the prompt only).

## Transitions (since 2026-12-28, v1187)

`ShopClient.UiMotion` fades and slides panels in and out. It watches the panels listed in `ShopClientConfig.UI_MOTION.WATCH`, so scripts still only set `Visible` or `Enabled`.

- New panel: add its path to `WATCH`. `Rise` = how many pixels it slides, `In` / `Out` = own times, `Pad` = a `UIPadding` to move when a layout holds the panel.
- In 0.2 s, out 0.15 s. Closing never delays the game: a copy of the panel fades out while the real one is already hidden.
- Off when the player uses Reduce Motion (Roblox setting or ours).
- The shift report is not in `WATCH` any more: since v1197 it is paper in the hand ([HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md)).
- The answer buttons in the dialogue come in one after the other (`STAGGER`).

## Where things are

- `ReplicatedStorage.Shop.UITheme`: colours, fonts, `Key`.
- `ReplicatedStorage.PaintUI` + its `PaintUIConfig` (`LOOK`): flat buttons. **Only in Gameplay.** `PaintUI` used to be identical in both places. It
  isn't any more, so don't copy it over the lobby's (or back).
- `ShopClientConfig`: `CCTV_LOOK` and `CCTV_COPY` (camera screen), plus the phone numbers below.
- `ServerStorage.UIAuthoring.TerminalSkin`: the tool that dressed all 25 screens. It runs in Edit only.
  - Exceptions per screen go in `TerminalSpec.TerminalOverrides`.
  - Run it from a fresh clone: `require(clone.TerminalSkin).All()`. It returns what it could not place. It is safe to run again.
  - `Overflow(name)` lists texts that don't fit.
  - `All()` lists two items that are fine: the `Fit` scales on `RepairUI.Coach` and `RepairUI.FinishButton`.
- Pictures: `art/terminal-ui/` (the script `make_terminal_art.py` makes them).

**A new screen:** clone a matching panel, use `UITheme`, then run `Overflow` on it and look at it on the Galaxy A06 simulator.
A tall panel gets too small there if you only shrink it. The Night Notice (`BriefingController`, `BRIEFING_SHORT`) shows the other way: wide and short below 480 px height.

## Phone rules

- **Scanner:** a real scanner in the hands. The HUD steps aside while it is up (`HudCover`), the talk box goes beside it on phones.
- **Laptop:** the camera moves closer until the screen fills `LAPTOP_SCREEN_FILL` (0.88) of the height.
- **Job card:** bottom left, beside the movement stick while walking (`JOB_CARD.LEFT_WALK_TOUCH`). The stick is hidden during a hands-on repair.
- **Hands-on repair:** small screens get their own layout: card top left, hint top right, turn buttons at the sides (`WHEEL_COMPACT`).
- **Tutorial film bars** cover the whole screen, also beside the notch.

## Testing on the phone simulator

- Switch with `StudioDeviceSimulatorService:SetDeviceAsync("samsung_galaxy_a06")`. Always reset with `StopSimulationAsync()`.
- Simulated taps land 47 px too far left there: send `AbsolutePosition.X + half the width + 47`.

## Tested in Play (solo, Studio)

- **PC:** HUD, cameras with log and NO SIGNAL, laptop, pause menu, crew list, tool wheel, restock, talking, notices, service order, tire gauge,
  scanner, radiator card, tire change steps 1 and 2.
- **Galaxy A06 simulator:** the tutorial from the start to the tire change, cameras, laptop, parts shop, service order, scanner, paint polish by
  touch, payment, shift report, case files (empty).
- **iPhone 17 Pro simulator:** HUD, talking, scanner.
- No script errors.

## Not tested

- Real phones, co-op, gamepad texts, a case file with a real case, build mode, admin and announcement screens in use, the battery and
  radiator mini-games after the change.

## Keys on touch

Since 2026-12-24 the HUD, the tool wheel, the BAG button, the SERVICE ORDER tab and the hints show no keyboard keys when
`UserInputService.PreferredInput` is `Touch`. It follows the device live, both ways.

- **A key label on a button:** give the label the tag `Keycap`. `KeycapController` hides it on touch.
- **The text or icon next to it:** set the attributes `TouchPosition` and `TouchSize` (UDim2) on it in Studio. They are used on touch, and the normal
  position comes back on PC. Don't set `RestPosition` or `RestSize` by hand, the script writes those while playing.
- **A key inside a sentence:** pass the text through `InputHint.Plain(text)`. On touch it removes `[X]`.
- **A sentence that says "Press ...":** write a second line for touch, like `InspectWheelTouch` in `TutorialConfig`.
- **Controls list in the pause menu:** `ShiftShared.COPY.Menu.Controls` for the keyboard, `ControlsTouch` for phones. Update both when a control changes.
- **MENU and PLAYERS (top right):** only on touch, shown by `PauseController` and `CrewController`. They are `Visible = false` in Studio on purpose.

`InputHint` and `KeycapController` are in `ShopClient`. The tag name is `ShopClientConfig.KEYCAP_TAG`.

## Small known leftovers

- The admin-only `ADM` button covers other text on phones. Players don't see it.
- On the Galaxy A06, a long prompt text in the middle of the screen can run under the SERVICE ORDER button (seen with "Check the paint again").
- On the Galaxy A06, three dialogue choices with a long one among them reach up over the objective's second line.

Backup of all screens and scripts: `ScriptBackups.2026-12-24_BeforeTerminalUI`.
