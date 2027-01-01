# Car Repair Shop [ANOMALY]: rules for every AI working on this game

Several people work on this game from different computers, each with their own AI account. This folder is the
shared memory, kept in sync with https://github.com/SyuQyu/anomaly-docs. Read [README.md](README.md) first.

## Sync

- `.claude/settings.json` runs `tools/sync-docs.sh`: **pull** when a session starts, **commit + push** after every
  reply. Nothing to do by hand while it works.
- If it reports a failure (offline, login, or a teammate edited the same lines), fix it before other work:
  `git pull --rebase`, resolve the conflict keeping BOTH people's entries, then `git push`.
- No Claude Code, or a different AI? Run `git pull` before you start and `git add -A; git commit; git push` after.
- Never force-push and never delete another person's entry.

## Writing progress

- After any piece of work, add a dated entry at the **top** of [PROGRESS.md](PROGRESS.md): what changed, where
  (Studio paths), what was tested and what was not. Put your name or handle in the heading, e.g.
  `## 2026-11-21 (Aizu): ...`.
- Bigger systems get their own handoff file (`*_HANDOFF.md`), linked from README.md.
- Update the "open items" lists when you finish or find something.
- No secrets in this repo (webhook URLs, API keys, cookies). It is public.

## Game rules (short; details in SESSION_HANDOFF.md and the other handoffs)

- Built live in Roblox Studio through the Roblox MCP. Nobody publishes except the owner.
- Never write code comments. Make GUI and other instances as real instances in Studio; code clones templates.
- Tunables go in config ModuleScripts. Server is authoritative. Phones are the limiting device.
- Read a script right before editing it: teammates edit the same place.
- The real shift is started only by `TutorialService` (mandatory First Night Orientation). Never call
  `ShiftService.Start` yourself.
  - Anything that pays money, uses stock, spawns per-car effects or rolls anomalies must skip cars with the
    attribute `Training`.
  - Details: [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md).
- **Admin visitors (since 2026-12-29):** an admin can enter a running match. In Gameplay, count, pay or ask the crew with `ServerScriptService.Matchmaking.CrewList.Players()`, not
  `Players:GetPlayers()`. Details: [ADMIN_PANEL_HANDOFF.md](ADMIN_PANEL_HANDOFF.md).
- The Gameplay place is first person (`ShopClient.FirstPersonCameraController`).
  - For a close-up, set `CameraType = Scriptable` and restore what you saved.
  - For a third-person mode, call `FirstPersonCameraController.Hold(key, on)`.
  - Never set `CameraMode` or `Humanoid.CameraOffset` yourself.
  - Details: [FIRST_PERSON_CAMERA_HANDOFF.md](FIRST_PERSON_CAMERA_HANDOFF.md).
- **Scares (since 2026-12-23):** every scare asks `ShopSystem.ScareDirector` first (`Take`, `Scene`) and uses its `Visitor()`. No own
  timers, no random figures. Numbers live in `Shop.ScareConfig`. Details: [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md).
- **Figures (since v905):** camera figures, the door ram and neck scares only happen with an anomaly customer. A new camera figure needs
  `AnomalyPresent = true` in its `Requires`.
- **Calm with normal customers (since 2026-12-26):** nothing weird happens while a normal car customer is there. A new weird random event needs `NotWithNormal = true` in its
  `Requires`. Scares that ask `ScareDirector` get this for free. Details: [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md).
- **A new customer clue** needs an entry in `AnomalyDefinitions`, a line in `BlackboardShared.SIGNS`, and something similar but harmless on normal customers.
  Examples: [PHONE_CALL_HANDOFF.md](PHONE_CALL_HANDOFF.md), [CAR_SITTER_HANDOFF.md](CAR_SITTER_HANDOFF.md),
  [WRONG_CAMERA_HANDOFF.md](WRONG_CAMERA_HANDOFF.md),
  [TIRE_FEET_HANDOFF.md](TIRE_FEET_HANDOFF.md).
- **Body clues (since v1357):** ten customer anomalies bend the body for a few seconds (`BodyClueService`). Before you move or send away a customer, call `BodyClueService.Settle(customer)`. Cars with people in them have the attribute `Passengers`: don't put anything else on the seats. A new clue must be visible within a few seconds without a tool (owner rule). Details: PROGRESS.md, 2026-12-31.
- **The Last Goodbye (since v1366):** secret ending 6 since v1372: on 25% of last nights a second Earth comes closer beside the moon; look at it 5 s and win (`LastGoodbyeService`, numbers in `Shop.LastGoodbyeConfig`). It runs after all night systems have stopped and before the report: anything new that ends a night goes before `LastGoodbyeService.Finish`. A screen that can be open then goes into `COVER`. Details: PROGRESS.md, 2027-01-01.
- **Crew jobs (since v1320):** with 2 players a car has 2 jobs, with 3-4 players 3 (tire, engine, paint). Never write `Diagnosed`, `Repaired` or `Verified` on a car yourself: call `JobService.Found / Fixed / Checked`,
  and ask for one job with `JobShared.Is`. A new repair needs a slot in `JobShared.SLOT_OF`. Details: PROGRESS.md, 2026-12-30.
- **Towed cars (since v1326):** the owner asks first, the car stays on the hook until the crew says yes. Release must stay possible for every finished car, also for anomalies (locked till = no pay).
- **Night rules and hurry (since v1339):** one rule per story night (`NightTwistService`), about 1 in 3 customers is in a hurry (`HurryService`, not a clue). Numbers in `NightTwistConfig`. A clue that needs the scanner goes into `SkipClues`. Write `%%` for a percent sign in notice texts.
  The hired Mechanic is removed: don't bring back staff type `Mechanic` (the player class stays). Details: PROGRESS.md, 2026-12-30.
- **Flat tires (since v1120):** a flat tire is soft (pump air, no part) or damaged (change the wheel). Anything that needs the wheel to come off must make it damaged first.
  Details: [TIRE_PUMP_HANDOFF.md](TIRE_PUMP_HANDOFF.md).
- **Dispatch never lies (since v1137):** the office phone and the radio must say the same about a car. A radio line that names a car asks `PlateCheckService.OnAir` for the plate. Both plates of a car always show
  the same text. Details: [PLATE_CHECK_HANDOFF.md](PLATE_CHECK_HANDOFF.md).
- **Rain puddles (since v1243):** the reflection is a small copy of the garage in `Shop.WeatherAssets.Mirror`, drawn by `ShopClient.PuddleMirror`. If you move or rebuild the garage front, change that copy too. Details: PROGRESS.md,
  2026-12-28.
- **NPCs and cars (since 2026-12-23):**
  - Move cars only through `VehicleService.DriveAlong` with a route from `BayRoute`, `ExitRoute` or `ParkRoute`. Turn NPCs with
    `NpcPath.Turn`, never by setting the root's CFrame while they walk.
  - A new car template needs the driver attachments, the `WalkBlock` and a `RadiatorMount` (place: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md), "The radiator repair"): checklist in
    [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md).
  - An anomaly that should look stiff sets the Model attribute `Rigid`.
  - NPC Walk and Idle are generated in `ServerStorage.NpcMotionAuthoring`. Don't hand-edit keys. In every clip for a skinned
    character the `mixamorig:Hips` pose must sit under a pose named `Body`, or the body stays frozen. A new walk needs its
    `WalkReference` too. Details: [NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md).
  - Monster clips are generated too, from `MonsterSpec` in the same folder. A new run needs its `RunReference` and `RunStep`. Details:
    [MONSTER_MOTION_HANDOFF.md](MONSTER_MOTION_HANDOFF.md).

## New UI must match the game's UI

Every new screen, panel, label or button copies the look that is already in the game. Don't invent a new style.

- **Two looks (owner decisions):** the **Gameplay place uses the terminal look** (since 2026-12-24), the **lobby uses the "new panel" family**
  below. The other fonts, colours and brushed surfaces in this section are the old look. They only still apply to world signs. Don't build new UI
  with them.
- **Gameplay UI, terminal look (v928):** an old security monitor. Details, phone rules and tools: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md).
  - **Boxes (owner decision 2026-12-27, v1138):** dark grey plates with small round corners (5 px), a thin light edge, a dark lip under them and faint grain. Roboto Mono only, no wave pattern.
    Build the panel as before, then run `BoxSkin.Dress(root)` on it. Details: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md), "The boxes".
  - **Things you use are real objects in the hand, not flat panels:** service order, toolbox, case folder, scanner, job card with the repair steps, item bag (key T), shift report, paint polish (tin, pad, cloth), radiator repair (cap, hoses, radiator, coolant). Details: [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md). Never more than two hands on screen, one left and one right: a repair with its own gloves passes `hands = true` to `ProcedureController.SetGame`.
  - **Only the proximity prompt is different (owner decision 2026-12-27, v1130):** a key in a round ring with one short text, no box. It only shows the
    ActionText, so put everything the player needs there. Details: [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md), "The prompt is different".
  - Colours and fonts come from `ReplicatedStorage.Shop.UITheme` and `ShopClientConfig`; use those instead of typing colours. Keys are written
    with `UITheme.Key("E")`, which gives `[E]`.
  - Clone a matching panel for new UI. Exceptions for `ServerStorage.UIAuthoring.TerminalSkin` go in its `TerminalOverrides`, or the next run
    puts the old value back.
  - `PaintUI` and `PaintUIConfig` differ between the two places now. Don't copy them over each other. Scripts still only set `.Text` and
    `.BackgroundColor3` on a button.
  - HUD text that floats over the world needs white or yellow text with `TextStrokeTransparency` 0.15.
  - Phone fit: `ShopClientConfig.PANEL_FLOOR` lets panels shrink enough for the Galaxy A06.
    An `AutomaticSize` text box stops growing at the screen height: measure long texts with `TextService:GetTextBoundsAsync`.
    The HUD never goes below `HUD_MIN_SCALE` 0.76, so HUD text needs a design size of 16 or more (about 12 px there).
- **Old look, fonts:** only two. Special Elite is for things you *look at*; Josefin Sans is for things you *read*.
  - **Special Elite:** titles, big numbers, tags, signs and plates.
  - **Josefin Sans:** SemiBold for headings and names, Regular for lines, hints and descriptions, Bold for every
    button label.
  - **Buttons** (owner decision 2026-12-15): dark Josefin Sans Bold, uppercase, no letter spacing, left-aligned with a
    left margin of 0.45 × height, one of the size tiers in [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md) "Paint button
    rule". Use `PaintUI.Button(text)` for the label text.
  - **Lobby screens:** the font comes from the shared stylesheet `ReplicatedStorage.TypeSheet`.
    - Tag the label `TypeDisplay`, `TypeTitle`, `TypeBody`, `TypeQuote` or `TypeButton`.
    - Leave `FontFace` at its default.
    - Details: [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md), "Lobby type rule".
- **Colours:** D3D3D0 title, 898986 / 9E9E9B secondary, 191916 plates.
- **Surfaces:**
  - The brushed dark frame (`97262305096663`, the same Slice as `ProcedureUI.Panel.Frame`) and the grain tile
    (`99310308346139`).
  - The header paint strip.
  - Thin 9A9A97 rules.
  - A 373734 / 8F8F8C progress bar.
  - Small plates use `79113488936779`.
- **Start from an existing piece:** clone or copy from a matching panel (the procedure card
  `StarterGui.ProcedureUI.Panel` for small cards) and keep its sizes and spacing.
- Details: [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md), section "Hands-on repair overlays".
- **Lobby "new panel" family (owner decision 2026-12-16, replaces the old print/paint looks in the lobby):** Daily
  Reward, the Gacha side panel, Settings, the Supply Shop and the supply counter panel all share one look, copied from
  the owner's reference screenshots. The owner wants every lobby UI moved to it over time.
  - Dark rounded panel (151515, corner 20, 2C2C2C edge), our wave-scale `Pattern` fading in at the bottom, red X.
    Pattern = `rbxassetid://104751091160115`, tile 192 x 96, `UIGradient` transparency 1 / 0.986 at 0.35 / 0.96. Keep it
    that faint: at the old 12-15% white it made the owner dizzy (owner decision 2026-12-23).
  - Builder Sans only: ExtraBold headings and numbers, Bold labels, Medium grey captions. White text; black outline
    on text that sits on colour cards.
  - Colour-gradient cards and 3D buttons (a darker `Edge` frame 5-7 px under the `Face`), blue pill toggles, pill
    dropdowns and tabs, an "i" info line at the bottom.
  - Shared code: `LobbyClient.PanelFit` (fit + use the space beside the Roblox topbar) and `LobbyClient.PanelKit`
    (press effect, pop-in, title case, Reduce Motion). Shared styles: `TypeSheet` rules `.PanelHeavy/.PanelStrong/
    .PanelSoft/.PanelSurface/.PanelRaised/.PanelMuted/.PanelEdge`.
  - Config: `DailyRewardConfig.LOOK`, `GachaCounterConfig.SHOP`, `SettingsConfig.LOOK`, `PlayerData.SupplyLookConfig`
    (item icons, group colours, buy/take colours).
  - Since v530 the HUD car panel, Rejoin, server list, toast, VIP prompt, Class screen, crew list, Gacha Odds and the
    dealer line plate use it too. PaintUI `PaintButton` TextButtons keep their API: the paint `Frame` was replaced
    by `Edge` + `Face` frames under the `PaintLabel`, so scripts still set `.Text` / `.BackgroundColor3`.
  - Since v624 the proximity prompt (`PromptHud`, at the NPC or board, not in the corner) and the top bar coins use it too.
    Prompts closer than about 10 studs to each other: set `Exclusivity` to `AlwaysShow` and check `PromptController.IsCurrent(prompt)` in `Triggered` (v633).
  - **HUD sizes per device (v628):** lobby HUD parts get their phone and tablet sizes from attributes (`SmallPhone_Size`, `Phone_Size`, `Tablet_Size`, any property), applied by `LobbyClient.HudSetup`. New HUD UI: call `HudSetup.Bind(gui)`
    and add those attributes. Don't write your own "is it a phone" check. The big screens keep `PhoneLayout` / `PanelFit`.
  - Phone HUD (v626): small touch buttons go in the top row `TopbarHud` (a `UIListLayout`, `LayoutOrder` from right side 2 = CREW, 1 = coins), never in the middle of the right side: the jump button and the
    CREW list need that space.
  - Where a script fades an image (`LineShade`, `Odds.Paint`), the image is our rounded 9-slice
    `rbxassetid://135616909607116` (SliceCenter 24,24,72,72; source `art/panel-slice/`), so the fade still works.
  - Class `ActionButton`: face/edge colours per state come from its attributes `<State>Ink` / `<State>Edge`.
    Class rings are round frames; `paintRing` copies the ring colour to its `Edge` stroke.
- **TypeSheet fonts are Builder Sans since v521** (Title Bold, Button ExtraBold, Body Medium, Quote Medium Italic,
  Display ExtraBold). Crew list player names keep their cosmetic name-style font on purpose.
- **Lobby text size rule (v535):** check text on the Galaxy A06 sim at its real size (TextSize x every UIScale
  above it). Aim for 12 px or more there. Panels are scaled down a lot on phones (Daily 0.37, Supply 0.51, Settings
  0.53, Counter 0.58, Class 0.65), so design sizes must be large: e.g. Settings details 27, Daily captions 32-34.
  Gacha shop on phones: `GachaCounterConfig.SHOP.PhoneGridZoom` (1.5) zooms the card grid to 2 columns through
  `Shop.Grid.Zoom` (UIScale) and the `HomeSize` attribute.
- **3D shop panels (v540):** the Counter shop `Panel` and the Supply `Backdrop` + `Content` are moved at runtime
  into SurfaceGuis `StarterGui.CounterSurface` / `SupplySurface`. Each is drawn on a clone of
  `ReplicatedStorage.PanelSurfacePart` held 0.25 stud in front of the camera and sized to cover the ScreenGui, so
  layout, tweens and fit code work unchanged. `LobbyClient.PanelTilt.Bind(gui, key, panel, moved)` turns the
  plane in 3D toward the mouse (pushed back so the near edge never grows), plays a pop-out entrance. Keep each
  `Pattern` at its panel's size (a bigger one shows past the rounded edge), so `PARALLAX` stays 0. Tunables: `PlayerData.PanelTiltConfig`. Mouse only for tilt; phones get the entrance only.
  Do not use 2D `Rotation` on panels with a ScrollingFrame: it breaks the scroll clipping and input (hidden cards
  ate tab clicks in v537). `AlwaysOnTop` SurfaceGuis did not render in Studio captures, so it is off. PC size
  is capped at 0.9 by the `MaxScale` attribute.
- **Awakening animation IDs (lobby, v561, remastered v567):** all 85 Sin awakening clips and the 7 RoleBoard showcase
  idles are uploaded under group 225192202. Clip IDs sit in `ClassAwakeningConfig.CLASSES[*].Animations`, showcase IDs
  in `RoleBoard.Showcase.<Model>.ShowcaseAnimation`; each KeyframeSequence has an `AssetId` attribute (the old ID is
  `PreviousAssetId`). A 0 in the config falls back to the Studio-only KeyframeSequence.
  - The clips are generated. Don't hand-edit keys: change the pose in `<Sin>ClipSpec` or the feel in `LifelikeSpec`, then
    rebuild with `BuildLifelike` (all in `ServerStorage.ClassAwakeningAuthoring`; require it from a fresh `:Clone()` of
    the folder, modules are cached). Keep clip lengths and markers: camera, sound and effects are timed to them.
  - Re-upload with `AssetService:CreatePlatformContentAsync(seq, Enum.AssetType.Animation, {...})`. A new asset
    (Name, CreatorId, CreatorType) needs the new ID in the config but leaves the live game alone; `UpdateTarget =
    "rbxassetid://" .. AssetId` keeps the ID but may change the live game before a publish.
- **Counter NPC animations and Sin labels (lobby, v574):** the gacha and supplies keepers each have their own clips, generated
  from `KeeperClipSpec` + `BuildKeepers` in `ServerStorage.ClassAwakeningAuthoring` (same rules as the Sin clips above). The
  class reveal card is tinted at runtime from `ClassAwakeningConfig.CLASSES[*].Color` through `TINT`, so don't colour its
  parts by hand. The RoleBoard name tags have that colour baked in: change it on each `NameTag` too.
  Backgrounds stay dark (151515, owner decision 2026-12-22); Sin colour is an accent only (name, pill, thin edge).
- **Studio intro (lobby, v673):** `ReplicatedFirst.StudioIntro` plays the studio logo on a fresh join. A window that opens by itself on join must wait until the player attribute `StudioIntroPlaying` is gone. Timings: `StudioIntroConfig`.
- **Update log (lobby, v734):** for each update, add an entry at the top of `ReplicatedStorage.UpdateLogConfig.UPDATES` with `Version` one higher. It opens by itself once per player.
- **UI sounds (lobby, v543):** every new button gets tag `UISound` (or `PaintButton`) for hover + click; give
  templates the tag so clones inherit it. Attribute `Sound` picks another clip from `SoundService.UISounds`, `"None"`
  when the script plays its own sound. Tag a panel `PaintPanel` for the open sound; it plays when the panel or its
  ScreenGui/SurfaceGui turns on. No new audio IDs without the asset gate.
- **Text size lock (lobby):** `ReplicatedStorage.TextLock` caps every PlayerGui text at its design size so Roblox's
  Text Size setting cannot overflow fixed layouts. New text is covered automatically; set attribute `TextFree = true`
  only where the box can grow. Tunables in `TextLock.TextLockConfig`.
- **Phone layouts (lobby):** Class and the counter's dealer menu switch to a 920 x 380 phone layout through
  `LobbyClient.PhoneLayout`: put `Phone_<Property>` attributes on the UI (never `Desk_*`, those are runtime). When
  you add UI to these screens, give it phone values too and check it on the iPhone and Galaxy A06 simulators.
  New-family panels (Daily, Settings, Supply Shop, `CounterScreen.Panel`) use one canvas scaled by `PanelFit` or
  their own `Fit` UIScale instead; check them on the Galaxy A06 simulator (text should stay about 11 px or more).

## Third-party asset security gate (Toolbox / Creator Store)

No free asset is assumed safe. Before anything from the Toolbox reaches the game:

1. Insert it only into `ServerStorage.AssetReview.<Topic>`, and **don't run Play while assets are under review**.
2. Recursively inspect every descendant.
   - List every Script, LocalScript and ModuleScript with its full path, and whether its source is readable.
   - Check PackageLinks, LinkedSource, value objects, attributes, and external mesh/texture/decal references.
3. Read script sources statically (never run them). Look for `require(id)`, `loadstring`, `getfenv`/`setfenv`,
   HttpService, remote module loading, obfuscation, generated code, and Network/DataStore/AssetRequire capabilities.
4. **Reject any asset with an executable script, whatever its purpose.**
   - Also reject an asset with unreadable source, or any inspection the MCP can't complete (including the insert
     tool flagging scripts that the walk can't find).
   - Never strip the scripts out and call it safe.
5. Production assets are static only: Model, MeshPart, Part, Attachment, Decal, Texture. All behaviour comes from our
   own scripts.
6. Audio: record the ID, name, creator, availability, and whether it loads. Never invent IDs.
7. Write the result in an Asset Security Report (example: [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)).
   - Fields: name, ID, creator, URL, descendant count, scripts by class, script paths, dependency findings, limits,
     decision.
   - Use exactly these decisions:
     - REJECTED — suspicious or executable third-party content found
     - REJECTED — incomplete security inspection
     - STATIC ASSET
     - APPROVED FOR TESTING
   - Never write "guaranteed safe".
8. Delete rejected candidates from the place once they are recorded.

