# Class preview models: the Seven Sins on the class screen pedestal

Status: **done in the Lobby, saved 2026-12-07 (Lobby version 256), not published.** Gameplay is unchanged.

When a player selects a Seven Sins card on the class screen (`StarterGui.RoleScreen`), the left pedestal shows that
Sin as a full R6 character. The four shop classes (Mechanic, Diagnostic, Security, Clerk) still show the player's own
avatar. The preview follows the **selected** card, not the worn class, so locked Sins can be inspected too. It never
equips anything.

Related: [SEVEN_SINS_CLASS_HANDOFF.md](SEVEN_SINS_CLASS_HANDOFF.md) (the classes themselves),
[UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md).

## Where things live (Lobby place 111351856377896)

| Path | What |
|---|---|
| `ReplicatedStorage.UIAssets.ClassPreviewModels` | Seven R6 Models named by internal class ID: `NightOwl`, `Envy`, `Medium`, `Gluttony`, `Inspector`, `Regular`, `Wrath`. |
| `ReplicatedStorage.UIAssets.ClassPreviewConfig` | All tuning: framing, fade, idle frame rate, and each Sin's pose and idle motion. |
| `StarterPlayer.StarterPlayerScripts.LobbyClient.RoleScreen` | The only script changed. |
| `StarterGui.RoleScreen.Content.Left.Avatar` | The existing ViewportFrame (unchanged; still uses its `Turn`, `FieldOfView`, `Distance` attributes). |

The models are in ReplicatedStorage so the client can clone them. They are never put in Workspace.

## How the models are built

Each Sin is a **standard Roblox R6 avatar dressed only in Roblox marketplace items** (the owner asked for this; no
custom geometry). It was made in Edit with `Players:CreateHumanoidModelFromDescription(description, R6)`. The
`HumanoidDescription` stays inside each model's Humanoid, so the item list can be read or changed later.

After creation each model was cleaned:

- Roblox's default `Animate` LocalScript (added by the rig builder) and the `Animator` were removed. **No catalog
  item contained a script.**
- Only `HumanoidRootPart` is anchored. Accessories hang on their `AccessoryWeld`s, which only solve inside a
  WorldModel. Anchoring every part froze the accessories where they were spawned.
- No collision, query, touch or shadows; name and health display off; `EvaluateStateMachine` off.
- `PrimaryPart = HumanoidRootPart` with `PivotOffset (0, -3, 0)`, so the pivot is at the feet. The rig builder puts
  the pivot on the head by default.

| ID | Sin | Parts | Face | Items |
|---|---|---|---|---|
| NightOwl | Sloth (Rare) | 9 | Sad Zombie 7131361 | Dark Hood 7491687596, Aviator Goggles 12308093858, olive jacket shirt 74055344196789, dark grey cargo pants 17217402523 |
| Envy | Envy (Rare) | 10 | Stare 8560971 | White Cracked Mask 73711484903977, Messy Black Hair 5064651922, Black Left Shoulder Pad 14254754272, green mechanic jumpsuit 10497498921, dark green cargo pants 120191945120447 |
| Medium | Lust (Epic) | 10 | Hmmm... 7076076 | Wavy Long Black Hair 133190795440518, Layered Pendant Necklace 7290247829, Black Turtleneck High Collar 115466614969439, burgundy trench coat 11864906112, black dress pants 16604905528 |
| Gluttony | Gluttony (Epic) | 10 | Chubs 7076110 | Distressed Knit Beanie 12092086350, Big Black Backpack 9120660502, Mechanic's Tool Belt 11891988050, black utility vest 6726929330, work pants with boots 110607811535531 |
| Inspector | Pride (Legendary) | 10 | I Am Not Amused 7131886 | Golden Crown 1081300, Slicked Back Black Hair 13743108491, Fancy Golden Monocle 5618226026, black suit and tie 15501862708, black suit pants 16419869728 |
| Regular | Greed (Legendary) | 10 | Slickfang 7317765 | Flat Cap 122399223678023, double gold money chain 136348472295789, Money Bag (Hip) 120344523337646, suit vest with rolled sleeves 6848851663, dark cargo pants 98963273737500 |
| Wrath | Wrath (Legendary) | 11 | none (decal removed) | Very Angry 3D Face 107800089738008, Black Buzz Cut 15280407842, Heavy Black Chain 95265754187551, Punk Spike Shoulder Pads 8267356834, red torn leather jacket 107000751055070, work jeans with boots 108815392922897 |

Faces are classic Roblox faces (made by Roblox). Wrath has no classic face: its head's default `face` decal was
deleted so only the 3D angry face shows. Skin tones differ per Sin (stored in the description's body colours).

### Changing a Sin's items

Build a new model in Edit with the same recipe, then replace the library entry:

1. Copy the old model's `HumanoidDescription`, change the fields, and call
   `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`.
2. Delete any `LuaSourceContainer` (only `Animate` should exist) and the `Animator`. Reject the item if anything else
   is a script.
3. Unanchor everything except `HumanoidRootPart`, and turn off collision and shadows.
4. Set `PrimaryPart` and the `PivotOffset (0, -3, 0)`, `PivotTo(CFrame.new())`, name it by the class ID, and parent it
   to `ClassPreviewModels`.
5. Check it in Play. Clothing and accessories take a moment to load the first time they are shown.

## Viewport integration (`LobbyClient.RoleScreen`)

- `render()` ends with `showPreview(selected)`. The preview key is the class ID when `ClassPreviewConfig.MODELS` and
  the library both have it, otherwise `"Avatar"`. Nothing is rebuilt when the key is unchanged.
- **Sin:** the model is cloned into a WorldModel inside `Avatar`, turned by `π − Turn`, and framed with a fixed
  height (`FRAME_HEIGHT 6.2`, `LOOK_HEIGHT 0.47`, `CAMERA_RISE 0.05`, distance from the viewport's `Distance`). All
  seven share one scale, so hats and crowns do not shrink a character.
- **Avatar fallback:** the same clone-and-frame code as before (bounding-box framing), parented to the viewport.
- The viewport fades in over `FADE_TIME 0.15` on every change.
- The WorldModel and Camera are created at runtime once and reused. A Camera saved in the GUI never reaches the
  client, which was tested: the WorldModel saved in StarterGui also did not appear in PlayerGui.
- `RoleCaption` under the pedestal follows the preview. An owned Sin shows "PRIDE  LV 1", a locked one
  "WRATH  LOCKED". Shop classes still show the worn class as before. It never says WEARING for a preview.
- `Close()` calls `clearPreview()`: it disconnects the idle loop and destroys the model.
- On `Start`, all seven models are preloaded in the background (`ContentProvider:PreloadAsync`), so clothing does
  not pop in.

### Pose and idle

There are no animation uploads. `ClassPreviewConfig.MODELS[id]` holds:

- `Pose`: degrees per R6 Motor6D (`Neck`, `Left Shoulder`, `Right Shoulder`, ...), applied as `Motor6D.Transform`.
  R6 axes: Neck X = nod (positive = chin down), Z = turn; Shoulder Z = swing (right +forward, left +back), Shoulder X =
  sideways.
- `Idle`: a list of `{ Joint, Axis, Amount, Period, Phase }` sine waves added on top of the pose.

| Sin | Pose | Idle |
|---|---|---|
| Sloth | Head drooped, shoulders slumped forward | Slow nodding |
| Envy | Head tilted | Slow head tilt |
| Lust | Glancing aside | Slow look around |
| Gluttony | Arms out | Heavy breathing |
| Pride | Chin up, arms back | Small head turn |
| Greed | Head down, one arm forward | Quick "counting" arm tick |
| Wrath | Head down, arms tense | Fast shoulder tension |

One `RenderStepped` connection drives the active model, throttled to `FRAME_RATE 30`. It only exists while a Sin is
on screen and the class screen is open.

## The Sins by the Christmas tree (Lobby world, 2026-12-07)

The class board moved to the Christmas tree, where the owner placed a bench, and the seven Sins now sit and stand
there in the world.

### Class pad

- The owner's new pad (`Workspace.Zone`, 5 × 7.5, at -68.6, 76.2 in front of the bench) is now
  `Workspace.RoleBoard.Zone`. Walking onto it opens the class screen; walking off closes it (tested in Play).
- `RoleBoard.RoleKeeper` (the R15 figure by the old pad) and the old pad were removed.
- The class prompt was kept and moved to `RoleBoard.Zone.Trigger.PromptAttachment.RolePrompt` (still disabled).
  `LobbyClient.bindBoard` waits for that prompt, so deleting it would stop the pad from working.
- `RoleBoard.Sign` (the CLASS banner) now hangs above the bench centre at (-72.3, 10, 76.0), facing the pad, in
  front of the tree's branches and above the name tags (Pride's tag tops out near y 7.3).
- **Name tags (2026-12-08):** fixed 128 x 38 px on screen, visible up to 34 studs, Pride 3.4 studs above the head and
  the rest 1.7. Earlier version below.
- **Name tags (first version):** each Sin has `Head.NameTag` (BillboardGui, 3.1 × 0.9 studs, 1.6 above the head and 2.6 for Pride
  so the three bench tags don't run together, visible up to 70 studs, not lit, not always on top). Plate ZIndex 1,
  text ZIndex 2. `Title` and `Tagline` use `TextScaled`, so the text always fits its plate at any zoom (a fixed
  pixel size was tried and made the tags pile up from a normal viewing distance).
  - The torn-paint plate from the Lobby buttons (79113488936779, 2B2B2D).
  - `Title`: the Sin's name in Special Elite, in its own colour, set on the instance: Pride 3FC8E8 (cyan blue), Greed D9A93A (gold), Wrath D8392E (red), Envy 2E8A4C (dark green), Gluttony E8821E (orange), Sloth 788C96, Lust 966EA0 (Lobby v268).
  - `Tagline`: e.g. "The inspector." in Josefin Sans, A3A19C.
  - `SinShowcase` refills both texts from `ClassConfig.COPY.Classes` at start, so they follow any rename.
- The four `Seat` parts in the bench (`Workspace.Map.Garage.Seat` by the tree) were set `Disabled`, because the Sins
  occupy them.

### Layout (`Workspace.RoleBoard.Showcase`, models named by class ID, attribute `Sin`)

All face the pad (+X). Copies of the `ClassPreviewModels` avatars with an `Animator` and shadows on.

| z | Sin | Pose (`Showcase` sequence, title attribute) | Idle movement |
| --- | --- | --- | --- |
| 65.9 | Lust | standing, hip cocked, hand up to the hair (LustPose) | slow hip sway |
| 68.6 | Gluttony | sitting on the floor, hand to mouth, hand on belly (GluttonyFeast) | eating, chewing nod |
| 71.96 | Greed | seat 1, leaning in, hands rubbing, looking up slyly (GreedScheme) | hands rub |
| 76.01 | Pride | bench centre, leaning back, chin up, knees apart, arm along the backrest (PrideThrone) | breathing, head surveys |
| 80.06 | Wrath | seat 4, on the edge, fists on knees, glaring (WrathSeethe) | heavy breathing, tense arms |
| 83.2 | Sloth | sitting on the floor, slumped asleep, head down (SlothSnooze) | slow breathing |
| 86.0 | Envy | standing, arms crossed, turned to glare at Pride (EnvyGlare) | foot tapping |

### Animations (uploaded 2026-12-07)

| Rig | Sin | AnimationId | Loop |
| --- | --- | --- | --- |
| Inspector | Pride | 79409056386312 | 8 s |
| Regular | Greed | 114367107137510 | 6 s |
| Wrath | Wrath | 100441343554383 | 6 s |
| Gluttony | Gluttony | 129491477788754 | 7 s |
| Medium | Lust | 78736472773442 | 8 s |
| NightOwl | Sloth | 116486552447867 | 10 s |
| Envy | Envy | 85888398720287 | 7 s |

- All seven are group-owned (group 225192202, same as the game), asset type Animation. Right after upload Studio
  still answered "AnimationClip loaded is not valid" for every one (asset still processing / in review); they
  should start playing once Roblox finishes. Re-check in Play.
- Sequences: per-joint keys (breathing, head looks, gestures, fidgets, offset timing), priority Action, looped.
  Legs and resting hands are counter-rotated to keep their world angle; the torso shifts so it pivots at the hips.
  - Editor copy: `ServerStorage.RBX_ANIMSAVES.<Rig>.Showcase` (the Animation Editor keeps saves here and moves
    rig-local `AnimSaves` here when a rig is opened).
  - Runtime copy: `<Rig>.ShowcasePose` (replicated; the editor does not touch it). Never inside the Animation object.
- **`LobbyClient.SinShowcase`:** sets the first keyframe's pose on the joints, then, if `AnimationId` is set, asks
  `ContentProvider:PreloadAsync` for it, loads the track and waits up to `LOAD_TIMEOUT` for it to have a length. An
  empty or broken clip is destroyed and the pose is kept (a loaded broken track makes the Animator reset the joints).
- **2026-12-08: the 7 IDs above are broken uploads** (the Animation object was published, not the sequence). How to
  publish correctly, per rig:
  1. Animation Editor > select the rig in `RoleBoard.Showcase` > `...` > Load > `Showcase`. The timeline must show
     keyframes and play.
  2. `...` > Publish to Roblox, owner = the group. (Or right-click `ServerStorage.RBX_ANIMSAVES.<Rig>.Showcase`, the
     KeyframeSequence, > Save to Roblox.)
  3. Put the new ID in `<Rig>.ShowcaseAnimation.AnimationId`. Check: `KeyframeSequenceProvider:GetKeyframeSequenceAsync`
     on the ID must return keyframes.
- Tunables: `ReplicatedStorage.UIAssets.SinShowcaseConfig` (names, fade 0.4 s).
- To change one: edit it in the Animation Editor from `RBX_ANIMSAVES`, republish under the group, and replace the
  ID (and copy the sequence into `ShowcaseAnimation` so the fallback pose matches).

### R6 joint directions (Motor6D.Transform, degrees)

- RootJoint and Neck: X+ leans / nods forward, Y rolls sideways, Z+ turns to the rig's right.
- Shoulders: Z swings (right + forward, left − forward); right X+ moves the arm outward, left X+ inward.
- Hips: like the shoulders (right Z+ forward, left Z− forward; right X+ out, left X− out).
- Seated rigs are lifted 0.46 so they sit on the 2.0-high bench; floor sitters are lowered 1.46.

### Tests

- Play: all seven posed from their keyframes (joint values read back), no errors. The pad opens and closes the
  class screen.
- A screenshot from the street showed the group by the tree; close-up captures of the final poses came back black
  (Studio's 3D view), so **the final arm poses of Envy, Greed, Gluttony and Pride were not checked by eye yet**.
- Not tested: the uploaded animations (none yet), phones.
- Backups: `ServerStorage.ScriptBackups["2026-12-07_BeforeSinShowcase"]` (the whole old `RoleBoard` with the keeper,
  and the owner's `Zone`).
- Saved as Lobby version 265; the sign move and name tags as version 266. Not published.
- Name tags and sign checked in Play: all 7 names and taglines right, the sign reads CLASS, no errors.
  - Screenshots (once the 3D view was back): readable plates and rarity-coloured names, the CLASS banner over the
    tree.
  - The first size made "WRATHPRIDEGREED" run together; fixed by narrowing the tags and raising Pride's. A
    projection from the front then found no overlapping tags. Saved as Lobby version 267.
- Envy's and Lust's turn direction was flipped so both face Pride (`RootJoint` Z+ turns a rig to its right).
  Seen in a screenshot before the flip; the corrected turn was checked from the values only.

## Tests (Studio Play, 2026-12-07)

Checked by logging the viewport's contents after each step, plus screenshots where noted.

- All 11 cards by mouse: each Sin showed its own model with matching detail panel and caption; the four shop classes
  showed the player's avatar (cloned once, not on every click).
- Shop ↔ Gacha tab switching in both directions; scrolling to the last Sin.
- 10 fast clicks with no pauses: exactly one model and one Camera afterwards, viewport fully faded in.
- 3 close / reopen cycles: the WorldModel is empty after each close, and no Sin model exists outside the library.
- Opening while wearing Pride, Wrath, Lust (screenshots) and Clerk (avatar fallback): opens on that card with WEARING
  and "NAME  LV 1".
- Equipping a class while the screen is open does not change the previewed card.
- The idle runs (the Neck transform changes between samples).
- Keyboard: focusing a card through GuiService and pressing Enter switched the preview.
- Device Simulator, iPhone 7 (666×374, the smallest phone in the list): Pride readable on the pedestal (screenshot).
- The Gacha screen still opens. No new console errors in any run.

## Not tested

- A real gamepad. Simulated ButtonA did not activate the focused card (the test tool cannot send gamepad input). The
  gamepad uses the same `Activated` path as Enter.
- Real phones and tablets, portrait orientation, several players in the lobby.

## Known limitations

- **Avatar fallback (unchanged, existing behaviour):** the player's avatar is copied in whatever pose it is in
  (mid-walk if they walked in) and framed by its bounding box, so big hats or accessories make it float above the
  pedestal.
- With no class worn, reopening the screen lands on the last selected card; if that is a Sin, its model shows rather
  than the player's avatar. This follows the "preview matches the selected card" rule.
- R6 has no elbows, so poses are shoulder, neck and head only.
- Catalog items belong to their creators. If one is taken off sale or deleted it may stop loading; rebuild that Sin
  with another item.

## Backups

`ServerStorage.ScriptBackups["2026-12-07_BeforeClassPreview"]`: `RoleScreen` (before this work), `RoleScreen_Left`
(the Left frame), and three rejected Pride and Wrath versions (`Inspector_Blocky`, `Inspector_R6Parts`,
`Wrath_WeldingMask`).
