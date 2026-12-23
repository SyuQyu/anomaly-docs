# Terminal UI: the look of the Gameplay place

Built 2026-12-24 (Aizu + Claude), owner decision from two screenshots. Saved v926 to v928, not published. It replaces the rounded "new panel" look
**in the Gameplay place only**. The lobby keeps the rounded look.

## The look

- The whole UI looks like an old security monitor: near-black panels, thin grey lines, square corners, one typewriter-like font.
- **Font:** Roboto Mono everywhere (`UITheme.Fonts`). One letter is about 0.6 x its text size wide. Check long texts.
- **Colours** (`UITheme.Colors`): panel 0D0E0D, line 8E8F8A, text F1F1EC, quiet text ACADA7. Green 6BE585 = good, amber F2C14E = hint,
  red FF4A3F = bad. Use them by name, don't type colours.
- **Lines:** 2 px, no rounded corners, no 3D button edges.
- **Keys** are written `[E]`: use `UITheme.Key(text)`.
- **Patterns** stay faint. Strong ones made the owner dizzy.
- Text that floats over the world: white or yellow with `TextStrokeTransparency` 0.15, design size 16 or more.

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

## Small known leftovers

- The admin-only `ADM` button covers other text on phones. Players don't see it.
- `[Q]`, `[F]` and `[J]` still show on touch.
- A short message can cover part of the procedure card on phones.

Backup of all screens and scripts: `ScriptBackups.2026-12-24_BeforeTerminalUI`.
