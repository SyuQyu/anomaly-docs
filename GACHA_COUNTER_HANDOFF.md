# Gacha counter (Lobby): The Scriptwriter, close-up camera and physical 3D tokens

Written 2026-12-10 (Aizu + Claude). Lobby place 111351856377896 only. Saved as Lobby version 358. Nothing published.
Gameplay was not changed.

The gacha is no longer a full-screen reel. Pressing E on The Scriptwriter (the seller in the ANMU shop truck) starts
a short scene at his counter. The reward is still decided by the server first, then shown as a real metal token that
is tossed, lands and takes the colour of what you actually got.

## The flow, from E to LEAVE

1. **E** on `GachaBoard.GachaKeeper` ("Gacha / Classes, coins, supplies"). Walking past does nothing; there is no
   walk-in pad.
2. **Entering.** The HUD, topbar, CREW list, admin button and prompt overlay hide. Walk speed and jump are saved and
   set to 0. The camera eases from the player's view to `CounterCameras.Close` (1.25 s, FOV 70 → 50) while the
   keeper waves. The player's own character fades when the camera passes near it.
3. **Idle.** "Some things are better left to chance." types in, then the two yellow buttons rise in:
   **PULL ×1 · 400 COINS** and **PULL ×10 · 3,600 COINS**.
   - The top row (coin plate, ODDS, COSMETICS, LEAVE) slides down from above the screen.
   - The odds panel slides in from the left 0.06 s later (`CHROME_IN`, 0.4 s).
   - A slow handheld sway keeps the shot alive.
4. **Pull.** The buttons and LEAVE dim (LEAVE can't be pressed until the result is shown), the keeper says his line, and exactly one `GachaPull` request goes to the server.
   - Not enough coins: no request, "Not enough. Come back when you have 400 coins.", NEED n MORE, a refusal thunk.
   - No answer within 6 s (the server says nothing when it refuses): "Nothing happened. Try again."
5. **Reveal.** The camera glides to `CounterCameras.Reveal` (FOV 55). The keeper flicks one token (×1) or deals ten
   with both hands (×10). Each token arcs from his hand, flips, lands on its marker, hops, wobbles and lies flat,
   turning its reward colour as it lands. After the last one settles: the reveal accent, the keeper's presenting
   gesture, his line, and the summary panel on the right.
6. **After.** Pull again straight away (the summary slides out and the tokens are cleared), or press OK (camera back
   to Close, "Well... what are you looking for tonight?").
7. **LEAVE.** As soon as it is pressed:
   - the top row slides up and the odds panel slides left off screen (`CHROME_OUT`, 0.22 s);
   - the pull buttons drop and fade, and the summary and wardrobe close.
   - Only the dialogue line stays, for his "Until the next time." (shown in compact mode too).
   - The line then fades (`LINE_OUT`, 0.3 s) while the camera flies back to exactly where it was, so the screen is
     already empty when the camera arrives.
   - Everything hidden comes back and the controls are restored. A respawn at any point ends the visit cleanly and
   never repeats a pull.

Everything here is per player: camera, keeper animations, tokens and sounds run on that player's client only. Other
players see the keeper idling as usual, and two players can use the counter at the same time (not yet tested with two
clients).

## Where things live

| What | Path |
| --- | --- |
| Truck, keeper, sign, name tag, prompt (unchanged) | `Workspace.GachaBoard.Truck / GachaKeeper / Sign / NameTag`, `GachaKeeper.HumanoidRootPart.PromptAttachment.GachaPrompt` |
| The prompt box beside the keeper (since v624) | `StarterGui.PromptHud.Fit.Prompt`, `LobbyClient.PromptController`; attribute `Side` on `GachaPrompt` = studs to the right |
| Camera markers (invisible 0.4 parts) | `Workspace.GachaBoard.CounterCameras.Close`, `.Reveal` |
| Token markers (invisible 0.2 parts) | `Workspace.GachaBoard.TokenStage.Spawn`, `.Landing`, `.Slot01`-`.Slot10` |
| Token model (2 parts, no scripts) | `ReplicatedStorage.GachaAssets.TokenTemplate` |
| Every tunable, colour table, text | `ReplicatedStorage.GachaCounter.GachaCounterConfig` |
| Keeper keyframe clips | `ReplicatedStorage.GachaCounter.Keyframes` (CoinFlip, TenPull, Reveal); editor copies in `ServerStorage.RBX_ANIMSAVES.GachaKeeper` |
| UI | `StarterGui.GachaScreen.Content` (`TopRight`, `Odds`, `Menu`, `Summary`, `Wardrobe`) |
| Screen controller (states, UI, remote) | `StarterPlayerScripts.LobbyClient.GachaScreen` |
| World presentation (camera, controls, keeper tracks, tokens) | `StarterPlayerScripts.LobbyClient.GachaCounter` |
| Gacha sounds | `SoundService.UISounds.GachaFlick / GachaToss / GachaLand / GachaBuild / GachaReveal / GachaRevealRare / GachaRevealBoom` |
| Backups | `ServerStorage.ScriptBackups.2026-12-10_BeforeGachaCounterRework` (old GachaBoard, old GachaScreen UI with the reel, old controller as `GachaScreen_Controller`, `LobbyClient_Source`, GachaConfig) |

`LobbyClient` still calls `bindBoard("GachaBoard", "GachaPrompt", ...)` and `GachaScreen.Start(...)`. The only
change there is a `CanOpen` option: no lobby car, and the Role screen, Supply screen and supply counter closed.

## Camera

- The camera is driven by a render step `GachaCounterCamera` at `Enum.RenderPriority.Camera + 1`. It eases with
  `TweenService:GetValue`, and every move starts from where the camera is, so an interrupted move stays smooth. The
  sway is blended in and out.
- It is the same design as the supply counter's, with its own step name. It is unbound on LEAVE and on respawn.
- Before entering, `CameraType`, `CFrame`, `FieldOfView` and `CameraSubject` are saved, and they are put back on
  exit.
  - **Fix 2026-12-14 (Lobby v448):** `GachaCounter.Finish` and `SupplyCounter`'s `finish` put back the saved
    `CameraSubject` only if it is still in `Workspace`; otherwise they use the current character's Humanoid. Before,
    a respawn with the counter open put the camera back on the *dead* character's Humanoid (its model still has a
    parent for a moment), so the camera froze and no ProximityPrompt showed any more, the keepers included.
    Backup `ScriptBackups.2026-12-14_BeforeRespawnCameraFix`. Details: ENVY_AWAKENING_BRIEF.md §18.
- The Lobby has no player control module to switch off, so movement is frozen by saving and zeroing `WalkSpeed`,
  `JumpHeight` and `JumpPower`, as at the supply counter.
- **Cinematic API (2026-12-10, used by the Lust Awakening):**
  - `Frame(cf, fov, info, sway)`: a quiet move to any CFrame, with no whoosh.
  - `Cut(cf, fov, sway)` and `CutTo(markerName)`: instant moves.
  - `HideSelf(on)`: keeps the player's own character locally hidden while the camera is away from the counter.
  - All of them run through the same render step. Details: [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).
- `Close`: the keeper's face and upper body, 6.6 studs out, the same distance as the supply counter's close-up.
  `Reveal`: higher and steeper, so his face and all ten tokens are in frame. Move the marker parts to reframe either
  shot.

## Token

- `TokenTemplate` has two parts:
  - `CoinBody`: a 0.5 × 0.1 metal disc with a raised rim and a recessed face on both sides.
  - `Star`: a raised five-point star on both sides.
- Both are UnionOperations built in Edit with GeometryService, with `UsePartColor` on. They are anchored, with no
  collisions or touch or query, and massless. The pivot is at the centre, with its up vector along the face.
- Tokens are cloned into a client-only `Workspace.GachaTokens` folder. Nothing is built with `Instance.new` except
  that folder.
- The motion is calculated every frame, with no physics:
  - flight: a parabola from `Spawn` while the token flips 3-4 times end over end and turns once;
  - a hop on landing;
  - a decaying wobble, like a coin settling;
  - finally it lies exactly on its marker.
- The token is lifted by its tilt so it never sinks into the counter (tested: its lowest point never went below the
  counter top). It runs off the counter's camera render step, so there's no second loop.
- ×1 uses `Landing`. ×10 uses `Slot01`-`Slot10` in the order the server returned the results, 0.22 s apart. From the
  player's view, Slot01-05 is the back row, read left to right.
- Timings and sizes are in `GachaCounterConfig.TOKEN`.

## Token colours (one table: `GachaCounterConfig.TOKEN_COLORS`, function `TokenColor(result)`)

| Class ID | Shown as | Colour |
| --- | --- | --- |
| `NightOwl` | SLOTH | 788C96 |
| `Envy` | ENVY | 2E8A4C |
| `Medium` | LUST | 966EA0 |
| `Gluttony` | GLUTTONY | E8821E |
| `Inspector` | PRIDE | 3FC8E8 |
| `Regular` | GREED | D9A93A |
| `Wrath` | WRATH | D8392E |
| everything else | coins, supplies, banners, name styles, shop classes, anything unknown | 858585 (grey) |

- A result gets a Sin colour only if `Kind == "Role"` (the server's name for a class reward) and its `Id` is one of
  the seven above. Everything else is grey, including `nil` and unknown kinds.
- Rarity is never used, so Pride (cyan), Greed (gold) and Wrath (red) stay different even though all three are
  Legendary. A duplicate keeps its Sin's colour.
- Tokens fly dark (3A3836) and take their colour in 0.3 s on landing. The summary dot uses the same function.

## UI

- **Menu** (cloned from the supply counter's menu): the keeper's line with a typewriter (`MaxVisibleGraphemes`),
  the two yellow pull buttons (from the old gacha screen; prices from `GachaConfig`) and the pity line.
- **TopRight:** coin plate, ODDS, COSMETICS (the cosmetics wardrobe; it is the only place to equip banners and name
  styles, so it stayed) and LEAVE. All three buttons are small and non-yellow.
- **Odds:** the exact chance of every reward, built from `GachaConfig.RATES`, `POOL` and `Chance` when the screen
  starts. 4 rarity rows plus 33 reward rows, summing to 100 %. ODDS shows or hides it. It is open by default on
  larger screens and closed on phones.
- **Summary** (cloned from the supply counter's brushed shop panel): "YOUR PULL" / "YOUR PULLS", OK, and one row
  per result. Each row has the token-colour dot, the name, a "RARITY · KIND · STATE" line (NEW, DUPLICATE or STACK
  FULL) and the actual tag ("NEW", "+300 XP", "+1", "+1500", "+250 COINS" for a converted supply). Its height
  follows the number of rows, and it scrolls if needed.
- **Phones and small screens** (`Fit.Scale < COMPACT_FIT` 0.5):
  - the top row is ×2, the menu ×1.6 and the odds ×1.9;
  - the summary is ×1.7 at the right screen edge, clear of the tokens;
  - the menu steps aside while the summary is up and comes back with OK.
- **Larger touch screens:** the rows scale toward a 44 px target, capped by the `MaxTouchScale` attributes.
- **Removed** (copies in the backup): the horizontal reel and its 34 cards, `Info`, the green Robux buttons, the old
  10-card result grid, the title, subtitle and backdrop.

## Keeper animations

Remastered 2026-12-22 (Lobby v574): Idle 6.76 s, Greet 2.0, Talk 4.8, Bye 1.85, CoinFlip 2.3, TenPull 4.2, Reveal 1.95.
They are generated from `ServerStorage.ClassAwakeningAuthoring.KeeperClipSpec` + `BuildKeepers`. The token release at
0.45 s is unchanged. `GachaCounter.Play` fades out other clips of the same priority. The lengths and publish notes below
the table are about the first version (2026-12-10).

| Clip | Source | ID | When |
| --- | --- | --- | --- |
| Idle | the keeper's own `IdleAnimation` | 85366583594033 | always (started by `LobbyClient.playKeeperIdle`, untouched) |
| Greet | own clip (since 2026-12-22) | 75664275183908 | on E |
| Talk | own clip (since 2026-12-22) | 113708153265353 | while a line types |
| Bye | own clip (since 2026-12-22) | 135318116742844 | on LEAVE |
| CoinFlip | new, `Keyframes.CoinFlip` | 112642268689430 | PULL ×1; the flick at 0.45 s matches the token's release |
| TenPull | new, `Keyframes.TenPull` | 71985944647941 | PULL ×10 |
| Reveal | new, `Keyframes.Reveal` | 80186515421934 | after the last token settles |

- The new clips start and end on the keeper's measured idle pose, and the fade is 0.4 s, so the idle takes over
  without a snap. The largest change between frames was 0.15 rad.
- An ID of 0 plays in Studio playtests through `KeyframeSequenceProvider:RegisterKeyframeSequence` and **plays
  nothing on live servers**.
- **Published 2026-12-10** by the owner (Lobby v361).
  - Each ID loads on the keeper in Studio Play. Lengths are 1.30 s, 1.70 s and 1.40 s, the same as the keyframe
    clips.
  - To change a clip: edit it in `Keyframes`, publish it again ("Save to Roblox…" on the KeyframeSequence), then
    replace the ID in `GachaCounterConfig.ANIMATIONS`.

## Sound (client only, group `SoundService.Interface`)

Reworked 2026-12-10 (Lobby v359). Every clip is from Roblox's licensed Pro Sound Effects / APM libraries and is
listed in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md) ("Gacha counter audio").

| Sound | Clip | Vol / speed | When |
| --- | --- | --- | --- |
| `GachaFlick` | Tuning Fork 5, 9120288724, first 0.7 s | 0.35 / 1.6 | each token leaves the hand (bright metal ting) |
| `GachaToss` | Wood Swish Ruler Whoosh 17, 9126283592 | 0.3 / 1.15 | just after release |
| `GachaLand` | Coin Throws 4 (single quarter, bounce and roll), 9113849910 | 0.55 / 1.05 | each landing |
| `GachaBuild` | REVERSE HARD STOP-Metal Build 02, 1837834352 (4.0 s) | 0.4 / 1 | starts with the toss, offset so its hard stop lands exactly on the reveal (×1 starts 2.4 s in, ×10 0.42 s in) |
| `GachaReveal` | Sting Striking Metal Spoke 1, 9126007075 | 0.55 / 1 | after the last token, no Sin |
| `GachaRevealRare` | Sting Striking Metal Spoke 5, 9126007790 | 0.7 / 0.95 | after the last token, any Sin |
| `GachaRevealBoom` | Deep Hits Big Reverberant Boom 2, 9125484367 (the Gameplay jumpscare boom) | 0.6 / 1 | layered on `GachaRevealRare` |

- Token clips (`GachaFlick`, `GachaToss`, `GachaLand`, `GachaBuild`) are played by `GachaCounter.playClip`.
  - Each plays as its own clone in `Workspace.GachaTokens`, with ±6 % pitch jitter (`SOUND_JITTER`), and is
    destroyed when it ends.
  - So the ten landings of a ×10 overlap instead of cutting each other off. The old version restarted one shared
    Sound through `UISound.Play`.
  - `ClearTokens` stops any still ringing.
- `GachaCounter.Start` preloads the gacha clips, so the build-up length is known on the first pull.
- Cue times are in `GachaCounterConfig.TOKEN_SOUND_AT`.
- The whoosh on camera moves, the typewriter ticks and the refusal thunk are still the supply counter's shared clips.
- The old `TokenFlick / TokenSpin / TokenClink / TokenRattle` sounds and the pre-change scripts are in
  `ServerStorage.ScriptBackups.2026-12-10_BeforeGachaSounds`.

## Server and gacha logic: unchanged

- `ReplicatedStorage.PlayerData.GachaConfig` is byte-identical to the backup taken before the rework. That covers
  rates, pool, weights, prices, pity 40, duplicate XP 300 and rate limit 1 s.
- `PlayerDataService` (pull, grant, receipts) was not edited.
- The developer products One 3735713171 and Ten 3735713219, `ProcessReceipt` and the PolicyService rules are
  untouched. The Robux buttons are simply not shown in this screen.
- Results that arrive while the counter is closed (admin free pulls, a Robux receipt retried on join) are ignored on
  screen, as before. They are already granted.
- The client never picks a result or a colour. It waits for the server's `GachaResult` and animates exactly that
  list.

## Tested (Studio, solo Play, 2026-12-10)

- **E prompt and entry:** frame samples showed the eased camera move and the FOV change, the frozen controls, the
  faded player and the hidden overlays.
- **×1:**
  - 400 coins charged, one token on `Landing` with no position error, and its colour matched the summary.
  - The CoinFlip peak matched the release, and the sounds came in order.
- **×10:** 10 tokens on 10 separate slots, with every token and summary row matching `TokenColor` in server order.
- **Real colours in Play:** Greed D9A93A, Sloth 788C96, Pride 3FC8E8, Gluttony E8821E and Lust 966EA0, plus grey
  for coins, supplies and cosmetics. All seven Sins plus the grey cases (coins, item, banner, style, a shop class,
  an unknown class, an unknown kind, nil, and the wrong kind "Class") were also checked directly against the colour
  function.
- **Every class owned and every stack full, then ×10:**
  - 4 supply rolls converted ("STACK FULL · +250 COINS" and so on);
  - a duplicate Lust gave exactly +300 XP;
  - final coins exactly 50,000 − 3,600 + 1,500 + 530.
- **Three ×1 requests sent at once:** one result and one charge (the server's 1 s limit). A quick triple click on
  PULL ×10 also charged once.
- **Not enough coins:** the refusal line, no request sent.
- **Server refuses a pull** (client showed coins the server didn't have): after 6 s, "Nothing happened. Try again."
  and the buttons came back.
- **LEAVE:** the camera, controls, CREW list, admin button, prompt and HUD came back. Reopening starts clean.
- **Respawn during the entry, and during a ten-token toss:** clean recovery, the tokens were removed, and there was no
  second pull.
- **Odds:** 33 rows summing to 100 %, the same as before.
- **Device Simulator, Galaxy A06 (705×338):** the compact layout fits and the summary sits clear of the tokens.

## Not tested / open items

1. **Two players** using the counter at once, and the counter on another player's screen. It should be correct
   because everything is client-local, but it hasn't been run with two clients.
2. **Real touch and gamepad.** In the simulator the MCP mouse tool's clicks on the small top-row buttons and the
   summary OK did not land, while the big pull button did. On a 705×338 phone the top buttons are 33 px tall (under
   44 px) and the summary's second line is about 6 px.
3. **Live server:** the keeper clips are published but not yet seen on a live server.
4. **Legendary pity** was not driven to 40 in a test. The server code is unchanged.
5. **The sound mix** has not been listened to by a person.
6. **Supply counter:** it still leaves the CREW list and admin button on screen. If wanted, the same fix is
   `HIDE_GUIS` in its controller.
