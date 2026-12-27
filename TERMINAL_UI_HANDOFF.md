# Terminal UI: the look of the Gameplay place

Built 2026-12-24 (Aizu + Claude), owner decision from two screenshots. Saved v926 to v928, not published. It replaces the rounded "new panel" look
**in the Gameplay place only**. The lobby keeps the rounded look.

## Text that floats over the game (since 2026-12-27, v1127)

Owner decision, from a screenshot of a `[F] Search` prompt: everything that floats over the game is clean and has no boxes. Menus, papers, camera
screens, dialogue boxes and the repair cards keep the terminal look below.

- **Font:** Titillium Web (`UITheme.Fonts.Hud`, `HudBold`). White or yellow text with `TextStrokeTransparency` 0.2, normal case, no end period.
- **A key or button** is a round ring with the key inside and one short text next to it. Copy `MainHUD.BottomRight.Tools.ToolPlate`: `Ring`
  (`Stroke` colour `UITheme.Colors.HudRing`, `Key`, `Tap` or `Icon`) and `Label`.
- **Prompts** (`MainHUD.PromptAnchor.Prompt`, `PromptController`) show **one line: the ActionText**. The ObjectText isn't shown, so put everything
  the player needs in the ActionText.
  - Exceptions are in `ShopClientConfig.PROMPT.JOIN`: "Open", "Close", "Take" and "Restock" get the ObjectText behind them ("Open service window").
  - A Robux price in the ObjectText is always shown.
  - While a key is held, the ring fills up in yellow (`Ring.Right` and `Ring.Left`).
- **The objective** is one short line: `ShiftShared.COPY.ObjectiveLines` (and `TutorialConfig.Hints` in the first night). Keep it under about 45 letters.
  `ObjectiveWords` and `ObjectiveHints` are gone.
- **Longer messages** (notice, waiting, tutorial steps) sit on a soft dark plate: 101010, transparency 0.35, corner 8, no line.
- **Don't run `TerminalSkin` on `MainHUD` or `WorkOrderUI`.** It skips them now (`TerminalSpec.SKIP_GUI`), together with the paper screens.
- Old version: `ServerStorage.ScriptBackups.2026-12-27_BeforeCleanHud` (scripts, `MainHUD`, the order tab).

## The look of menus and screens

- The whole UI looks like an old security monitor: near-black panels, thin grey lines, square corners, one typewriter-like font.
- **Font:** Roboto Mono (`UITheme.Fonts`). One letter is about 0.6 x its text size wide. Check long texts.
- **Colours** (`UITheme.Colors`): panel 0D0E0D, line 8E8F8A, text F1F1EC, quiet text ACADA7. Green 6BE585 = good, amber F2C14E = hint,
  red FF4A3F = bad. Use them by name, don't type colours.
- **Lines:** 2 px, no rounded corners, no 3D button edges.
- **Keys** are written `[E]`: use `UITheme.Key(text)`.
- **Patterns** stay faint. Strong ones made the owner dizzy.
- **Exception:** things you hold are real objects, not terminal panels. The service order is a paper clipboard and Q opens a metal toolbox instead of the tool wheel, the case files are a cardboard folder ([HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md)).
- HUD text needs a design size of 16 or more.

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

- **Scanner:** on small screens the HUD and the service order step aside while it is open (`HudCover`). The prompt hides on every screen.
- **Laptop:** the camera moves closer until the screen fills `LAPTOP_SCREEN_FILL` (0.88) of the height.
- **Procedure card:** sits under the clock and shrinks to fit (`PROCEDURE_CARD`).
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

Since 2026-12-24 the HUD, the tool wheel, the item slots, the SERVICE ORDER tab and the hints show no keyboard keys when
`UserInputService.PreferredInput` is `Touch`. It follows the device live, both ways.

- **A key label on a button:** give the label the tag `Keycap`. `KeycapController` hides it on touch.
- **The icon that takes its place:** tag `TouchIcon`. It only shows on touch: a tapping finger, or a small 3D model in a `ViewportFrame`
  (`ModelIcon.Fill`, used for Tools and Light).
- **Another size or place on touch:** tag `TouchLayout` and set the attributes `TouchPosition`, `TouchSize` (UDim2) or `TouchTextSize` (number) in
  Studio. The normal values come back on PC. Don't set the `Rest...` attributes by hand, the script writes those while playing.
- **A key inside a sentence:** pass the text through `InputHint.Plain(text)`. On touch it removes `[X]`.
- **A sentence that says "Press ...":** write a second line for touch, like `InspectWheelTouch` in `TutorialConfig`.
- **Controls list in the pause menu:** `ShiftShared.COPY.Menu.Controls` for the keyboard, `ControlsTouch` for phones. Update both when a control changes.
- **Menu and Players (top right):** only on touch, shown by `PauseController` and `CrewController`. They are `Visible = false` in Studio on purpose.

`InputHint` and `KeycapController` are in `ShopClient`. The tag names are `KEYCAP_TAG`, `TOUCH_ICON_TAG` and `TOUCH_LAYOUT_TAG` in `ShopClientConfig`.

## Small known leftovers

- The admin-only `ADM` button covers other text on phones. Players don't see it.
- A short message can cover part of the procedure card on phones.
- On the Galaxy A06, three dialogue choices with a long one among them reach up over the objective's second line.

Backup of all screens and scripts: `ScriptBackups.2026-12-24_BeforeTerminalUI`.
