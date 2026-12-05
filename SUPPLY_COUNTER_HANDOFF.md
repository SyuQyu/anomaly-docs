# Supply counter (Lobby): rolling-door shop with a shopkeeper

Written 2026-12-05 (Aizu + Claude). Lobby place 111351856377896 only. Nothing published.

The Lobby's supply booth (`Workspace.SupplyBoard`, the window under the SUPPLIES sign) is now a walk-up shop:

1. A player walks onto the yellow zone (or presses E, "Enter Shop", on the keeper).
2. Their movement is frozen, the rolling shutter rolls up and the keeper waves.
3. The camera cuts to a close-up of the keeper. A greeting line and three buttons appear: SHOP, LEAVE, INVENTORY.
4. **SHOP:** the keeper points, the camera moves right, and a panel on the right lists every item with its price,
   owned count and BUY button, plus the player's coins.
5. **INVENTORY:** the same panel lists only owned items, with TAKE / TAKEN for the 3-slot loadout ("TAKING n/3").
6. **BACK** returns to the close-up and the menu.
7. **LEAVE:** the keeper waves goodbye, the camera and HUD return to the player, and the shutter closes.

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

## Animations: the owner must publish them for live servers

- The five clips are R6 `KeyframeSequence`s. Roblox's animation generator makes R15 only, so they were keyed by
  hand.
- **In Studio** the controller registers them on the fly (`KeyframeSequenceProvider:RegisterKeyframeSequence`), so
  playtests work with no upload.
- **On live servers** that doesn't work. The owner has to:
  1. Open each clip in the Animation Editor on `SupplyKeeper` and publish it.
  2. Put the five IDs into `SupplyCounterConfig.ANIMATIONS` (Idle, Greet, Talk, Point, Bye).
- Until then the live keeper stands still, but the shop itself works.
- Priorities: Idle = Idle (loop), Talk = Movement (loop at the counter), Greet / Point / Bye = Action.

## Notes for whoever touches this next

- The Lobby has no `PlayerModule` in `PlayerScripts`, so the counter freezes the player by setting `WalkSpeed`,
  `JumpHeight` and `JumpPower` to 0 and restores the saved values on LEAVE. A respawn at the counter aborts cleanly.
- **Testing tip:** the MCP `screen_capture` tool sets the camera back to `Custom` when it captures. A screenshot
  of the close-up therefore shows the player's view even though the game is correct. To see the close-up, pass
  `camera_position` / `look_at_position` from the `Close` marker. Tweened camera moves (SHOP) capture fine.
- Keep the shutter's Edit state **closed**: the client reads its closed size and position at start.

## Tested (Studio playtest, 2026-12-05)

- Walk-in opens the door and cuts to the close-up.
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
3. The live keeper animations, which need the published IDs.
4. The shelves behind the keeper are empty, and the keeper has no clothing. Either needs models or clothing from the
   Toolbox, which must go through the security gate.
5. Saved 2026-12-05 as Lobby version 234 (Team Create). Not published.
