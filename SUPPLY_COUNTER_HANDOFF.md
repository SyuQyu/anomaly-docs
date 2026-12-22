# Supply counter (Lobby): rolling-door shop with a shopkeeper

Written 2026-12-05 (Aizu + Claude). Lobby place 111351856377896 only. Nothing published.

The Lobby's supply booth (`Workspace.SupplyBoard`, the window under the SUPPLIES sign) is now a walk-up shop:

1. A player walks onto the yellow zone (or presses E, "Enter Shop", on the keeper).
2. Their movement is frozen, the rolling shutter rolls up and the keeper waves.
3. While the shutter is still rising, the camera flies from the player's view into a close-up of the keeper
   (about 1.2 s, eased, FOV 70 → 50). The greeting types itself out, and SHOP / LEAVE / INVENTORY rise in one after
   another.
4. **SHOP:** the buttons drop away, the keeper points, and the camera glides right. A panel slides in from off-screen
   right, listing every item with its price, owned count and BUY button, plus the player's coins.
5. **INVENTORY:** the same panel lists only owned items, with TAKE / TAKEN for the 3-slot loadout ("TAKING n/3").
6. **BACK:** the panel slides out, the camera glides back, and "Anything else?" types in with the buttons.
7. **LEAVE:** the keeper waves goodbye, and the camera flies back to exactly where the player's camera was while the
   shutter rolls down (bounce). Control and the HUD come back when the camera arrives.

While at the counter the camera has a slight handheld sway. The player's own character fades out when the camera
passes near it, so it never blocks the close-up.

Everything at the counter is **per player** (local): each player sees their own door, keeper animation and camera.
Buying and the loadout still go through the existing server remotes (`BuyItem`, `SetLoadout`); the server stays
the judge.

## Where things live

| What | Path |
| --- | --- |
| Shopkeeper (R6, anchored root, body colours kept from the old R15 keeper) | `Workspace.SupplyBoard.SupplyKeeper` |
| Prompt (E, "Enter Shop") | `SupplyKeeper.HumanoidRootPart.PromptAttachment.SupplyPrompt` |
| Rolling shutter (closed in Edit; the client tweens it) | `Workspace.SupplyBoard.Shutter` |
| Camera markers (`Close`, `Shop`; invisible parts, move them to reframe) | `Workspace.SupplyBoard.CounterCameras` |
| Config: names, animation IDs, timings, FOVs, all text | `ReplicatedStorage.SupplyCounter.SupplyCounterConfig` |
| R6 keyframe clips: Idle, Greet, Talk, Point, Bye | `ReplicatedStorage.SupplyCounter.Keyframes` |
| UI (cloned from `SupplyScreen` pieces: Special Elite + Josefin Sans, paint buttons, brushed panel, coin plate) | `StarterGui.CounterScreen` |
| Client controller | `StarterPlayerScripts.LobbyClient.SupplyCounter` |
| Hook-up (replaces the old `bindBoard` call for the supply board) | `StarterPlayerScripts.LobbyClient`, last lines |

- Item names, prices, groups and the loadout size come from `ItemConfig` (shared with Gameplay; **not changed**).
- The old full-screen `SupplyScreen` is still used by the SUPPLIES button in the van panel.
- Backup of the earlier booth, `LobbyClient`, `SupplyScreen` and `Map.RollingDoor`:
  `ServerStorage.ScriptBackups.2026-12-05_BeforeSupplyCounter`.

## Animations (remastered 2026-12-22, Lobby v574)

| Clip | Animation ID | Loops | Priority |
| --- | --- | --- | --- |
| Idle (8.0 s) | 83498996566913 | yes | Idle |
| Greet (1.9 s) | 126111638054211 | no | Action |
| Talk (6.4 s) | 90248712062480 | yes | Movement |
| Point (2.0 s) | 101849643776961 | no | Action |
| Bye (1.7 s) | 125179637079815 | no | Action |

- The IDs are in `SupplyCounterConfig.ANIMATIONS`. Old IDs: `PreviousAssetId` on each KeyframeSequence.
- These clips are generated: poses in `ServerStorage.ClassAwakeningAuthoring.KeeperClipSpec`, built by `BuildKeepers`.
  `R` / `L` rest poses solve the arm angle so the hands touch the counter. The `RBX_ANIMSAVES` copies are the OLD clips.
- Sources:
  - the R6 `KeyframeSequence`s in `ReplicatedStorage.SupplyCounter.Keyframes`;
  - copies the editor can load in `ServerStorage.RBX_ANIMSAVES.SupplyKeeper` (`SupplyKeeper_<Clip>`).
- **To change a clip:**
  1. Edit it in the Animation Editor.
  2. Publish it again (overwrite the same asset, or put the new ID in the config).
  3. Update the copy in `Keyframes` too.
- If an ID is 0, Studio playtests fall back to `RegisterKeyframeSequence`; live servers then play nothing.
- **Animation Editor gotcha:** it reads saves only from the `RBX_ANIMSAVES` ObjectValue it created itself for the
  rig. Keep one `SupplyKeeper` entry there.

## How the motion works

- **Camera:** a render step bound just after the camera module (`Enum.RenderPriority.Camera + 1`, name
  `CAMERA_STEP`) eases between shots with `TweenService:GetValue`.
  - Each new shot starts from wherever the camera is, so interrupting a move stays smooth.
  - The sway is blended in and out with the shots.
  - It is unbound on LEAVE or respawn.
- **Character fade:** `LocalTransparencyModifier` on the player's own parts, from the camera's distance to their head
  (`HIDE_NEAR` / `HIDE_FAR`).
- **UI:**
  - the menu buttons slide and fade with a stagger;
  - the line uses `MaxVisibleGraphemes` as a typewriter;
  - the panel slides from just past the screen edge, measured at runtime so wide phones never show it early.
  - The `PaintPanel` tag was removed from `CounterScreen.Content` and `.Panel` so PaintUI's open animation doesn't
    fight these moves. The buttons keep `PaintButton` hover and press.
- **Tuning:** every timing, easing, distance and the sway is in `SupplyCounterConfig` (`ENTER_CAMERA`,
  `CAMERA_MOVE`, `LEAVE_CAMERA`, `MENU_*`, `PANEL_*`, `TYPE_RATE`, `SWAY_*`, `HIDE_*`).
- Input is ignored while a transition runs (`busy`), so double clicks can't break a move.

## Sound (2026-12-05)

Every sound is played by the client, so only that player hears it (`SoundService.RespectFilteringEnabled` is on).

- **Counter:**
  - Shutter: `Workspace.SupplyBoard.Shutter.OpenSound` / `CloseSound` (3D, roll-off 8–60), faded out when the
    door stops. `SlamSound` lands at `SLAM_AT` (0.36) of the bounce close.
  - A whoosh on every camera move.
  - A typewriter key every `TYPE_EVERY` (2) letters of the keeper's line.
  - Cash register + coins when a buy lands, a box grab when the loadout changes in INVENTORY.
  - A dull thunk when the counter refuses (not enough coins, stack full, loadout full, none owned).
- **The whole Lobby UI:**
  - New `ReplicatedStorage.UISound` (+ `UISoundConfig`), started by `LobbyClient` next to PaintUI.
  - Every `PaintButton` and `UISound`-tagged button gets a hover tick (mouse only, not on touch) and a typewriter
    click. Every `PaintPanel` gets a soft whoosh when it opens.
  - Tagged `UISound` (not paint buttons): RoleScreen Shop / Gacha tabs and the PromptHud prompt button.
  - A button attribute `Sound` picks another clip by name; `Sound = "None"` mutes it.
- **Gacha:** a ratchet tick each time a card passes the centre during the spin, then a wood thunk on the reveal
  (a metal clang for Epic / Legendary). A thunk plays if you can't afford a pull.
- **Clips:** `SoundService.UISounds`, all in SoundGroup `SoundService.Interface` (volume 0.8, one place to turn the
  UI down).
  - Each clip has its own `PlaybackRegion` and base speed (`Speed` attribute).
  - `UISound.Play` adds ±5% pitch and drops repeats closer than 0.04 s.
- IDs and creators: [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), "Lobby UI and supply counter audio".
- `PaintUI` was **not** changed: it must stay byte-identical with Gameplay. The sounds live in the Lobby-only
  `UISound` module.
- Backup: `ServerStorage.ScriptBackups.2026-12-05_BeforeSounds`.

## Notes for whoever touches this next

- The Lobby has no `PlayerModule` in `PlayerScripts`, so the counter freezes the player by setting `WalkSpeed`,
  `JumpHeight` and `JumpPower` to 0 and restores the saved values on LEAVE. A respawn at the counter aborts cleanly.
- **Testing tip:** the MCP `screen_capture` and `execute_luau` tools set the camera back to `Custom` when they see
  it changed (the console says "The execute_luau changed camera type. Resetting..."). Screenshots of the close-up
  can therefore show the player's view although the game is correct. Check camera positions with a sampling loop
  instead. The counter's render step still overrides the camera each frame, so the transitions themselves are
  unaffected.
- Keep the shutter's Edit state **closed**: the client reads its closed size and position at start.

## Tested (Studio playtest, 2026-12-05)

- Walk-in opens the door and cuts to the close-up (first version). In the smooth version (also 2026-12-05), samples
  taken every frame showed:
  - entry: the camera eased in over about 1.2 s while the shutter rose; the typewriter ran; the buttons faded in
    staggered; the player's head was hidden at the counter;
  - SHOP: the camera glided to FOV 55 and the panel slid in;
  - BACK: the panel slid out, the camera returned, and "Anything else?" typed in;
  - LEAVE: the camera flew back, the shutter closed during the flight, then control, HUD and prompt returned;
  - respawn in the middle of the entry flight recovered cleanly.
- SHOP: the list, the point and the camera move work. Buying 150 + 80 took 1000 test coins to 770, the "Bought
  ENERGY DRINK." status line showed, and the owned counts updated.
- INVENTORY: only owned items are listed; TAKE → TAKEN and "TAKING 1/3".
- BACK returns to the menu.
- LEAVE: the camera, HUD, walk speed and jump come back, and the shutter closes.
- E on the prompt re-opens the counter.
- `LoadCharacter` while at the counter: the camera, HUD, controls and prompt recover, and the shutter closes.

## Not tested / open items

1. Phones and gamepad: the gamepad focus selects SHOP and then BACK; nothing else is gamepad-specific yet.
2. Two players at the counter at once (each should see only their own visit).
3. Live servers: the uploaded clips played in a Studio playtest. Not yet seen on a live server.
4. The shelves behind the keeper are empty, and the keeper has no clothing. Either needs models or clothing from the
   Toolbox, which must go through the security gate.
5. Saved 2026-12-05 as Lobby version 239 (Team Create, includes the smooth transitions and the animation IDs). Not
   published. The sounds were saved as version 241.
6. Sounds: no one has listened to the mix yet. The levels were set from measured peaks. The garage-door clips are
   community uploads (live permission unverified).
