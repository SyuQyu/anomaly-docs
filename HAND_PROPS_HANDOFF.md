# Things you hold: service order, toolbox, case folder, scanner, job card, item bag, shift report

Built 2026-12-25 (Aizu + Claude), owner decision from two screenshots. Newest part: scanner v1141, job card v1147, item bag v1151 and new hands v1157 (2026-12-27), flashlight hand v1159 and its light beam v1160 (2026-12-28). Not published.

## The plan

1. **Done:** hands, clipboard and paper, with the same text as the old popup. Then the owner asked for better hands: new gloves and a paper that moves (v1034).
2. **Done:** the pencil hand draws the check marks and writes the findings. A real stamp for Release / Quarantine (v1040).
3. **Done:** the tool wheel (Q) is a metal toolbox: the lid opens, every tool has its place, the hand takes the tool. Keys 1 to 4 stay instant (v1053). Then the owner asked for tools that everybody recognises: new models for all tools and the box (v1065).
4. **Done:** the case files are a real folder (v1076).

Second plan (owner decision 2026-12-27, from four screenshots):

5. **Done:** the diagnostic screen is a real scanner (v1141).
6. **Done:** the repair steps are on a small job card that the pencil ticks (v1147). Battery, radiator and paint. The tire change still has its own flat box.
7. **Done:** the items are in a real bag (v1151): one BAG button (key T), the items as 3D models inside, a card in the lid. Keys 5 to 9 stay instant.

The gloves are the same for everybody. The fingers don't bend one by one, each hand is one fixed pose.

## Where things are

| What | Where |
|---|---|
| Model (hands, pencil, stamp, board, clip, paper) | `ReplicatedStorage.Shop.HandProps.ServiceOrder` |
| Text and buttons on the paper | `StarterGui.WorkOrderPaper` (SurfaceGui, 1200 x 800) |
| Lift, sway, walking, fit to the screen | `ShopClient.HandPropView` (used by the paper and the toolbox) |
| What the paper says, J, putting away | `ShopClient.WorkOrderController` |
| Release / Quarantine / Not yet | `ShopClient.DecisionController` |
| What the pencil still has to draw, and drawing it | `ShopClient.OrderPencil` |
| How the stamp hovers, slams and lifts | `ShopClient.OrderStamp` |
| Moves a hand step by step (used by both) | `ShopClient.HandPath` |
| Numbers to tune | `ShopClientConfig.HAND_PROPS` (movement) and `ORDER_VIEW` (size on screen), `ORDER_PENCIL`, `ORDER_STAMP`, `DECISION_PRINT` |
| Tab button, X for touch, sounds | `StarterGui.WorkOrderUI` |
| Toolbox model | `ReplicatedStorage.Shop.HandProps.Toolbox` |
| Names on the front, card in the lid | `StarterGui.ToolboxTray` (1500 x 120), `StarterGui.ToolboxLid` (1300 x 260), both SurfaceGuis |
| The tool in your hand | `ReplicatedStorage.Shop.ToolModels` (also the icons), `ShopClient.HeldToolView`, `ShopSystem.ToolService` (what others see) |
| The hands on the tool in your hand | `ReplicatedStorage.Shop.ToolHands.<tool>` |
| Q, touch, controller, when it may open | `ShopClient.ToolWheelController` (kept its old name) |
| Lid, lifting tools, finger, card text | `ShopClient.ToolboxView` |
| Toolbox numbers and texts | `ShopClientConfig.TOOLBOX`, `ToolShared.COPY.Toolbox` |
| Toolbox sounds, click area, X for touch | `StarterGui.ToolWheelUI` |
| Case folder model | `ReplicatedStorage.Shop.HandProps.CaseFolder` |
| Texts in the folder | `StarterGui.CaseIndex`, `CaseEvidence`, `CaseRecords`, `CaseNotes`, `CasePhoto` (SurfaceGuis) |
| Which case and page, keys, mouse, touch | `ShopClient.CaseFileController` (kept its old name) |
| Cover, sheets and finger moving | `ShopClient.CaseFolderView` |
| Writing the texts and the photo | `ShopClient.CaseFolderPaper` |
| Car models for the photo | `ShopSystem.CasePhotoService` puts them in `ReplicatedStorage.Shop.CasePhotos` |
| Folder numbers and texts | `ShopClientConfig.CASE_FOLDER`, `CASE_PHOTO`, `CASE_STATUS`, `ShiftShared.COPY.Cases` |
| Folder sounds, click area, X for touch | `StarterGui.CaseFileUI` |
| Scanner model | `ReplicatedStorage.Shop.HandProps.CarScanner` |
| What is on its screen | `StarterGui.ScannerScreen` (SurfaceGui), filled by `ShopClient.ScannerController` |
| Finger, caps, click areas | `ShopClient.ScannerView`, `ShopClientConfig.SCANNER_VIEW` |
| Scanner click area and sounds | `StarterGui.DiagnosticUI` |
| Job card model | `ReplicatedStorage.Shop.HandProps.JobCard` |
| Text on the card | `StarterGui.JobCard` (SurfaceGui, 720 x 480), pencil sound in `StarterGui.ProcedureUI` |
| Place on screen, pencil, ticks, red notes | `ShopClient.JobCardView`, `ShopClientConfig.JOB_CARD` |
| Which steps are on the card | `ShopClient.ProcedureController`, texts in `ProcedureShared` (`Card`, `Short`, `Last`, `CARD`) |
| Bag model with the 9 items | `ReplicatedStorage.Shop.HandProps.ItemBag` |
| Card in the lid, name tags | `StarterGui.BagLid` (1100 x 380), `StarterGui.BagTray` (1420 x 130), both SurfaceGuis |
| T, BAG button, click, tap, controller | `ShopClient.BagController`, button `MainHUD.BottomRight.Tools.Bag` |
| Lid, items, finger, card text | `ShopClient.BagView` |
| What you carry, keys 5 to 9 | `ShopClient.ItemController` |
| Bag numbers and texts | `ShopClientConfig.BAG`, `ShiftShared.COPY.Bag`, item texts in `PlayerData.ItemConfig` |
| Bag click area, X for touch, sounds | `StarterGui.BagUI` |
| Shift report model (board, left hand, stamp) | `ReplicatedStorage.Shop.HandProps.ShiftReport` |
| Page of the report | `StarterGui.ShiftReportPaper` (SurfaceGui, 1200 x 800), sounds and free mouse in `StarterGui.ShiftReportUI` |
| What the page says | `ShopClient.ReportPaper`, texts in `ShiftShared.COPY.Report` |
| When it shows, keys, stamp | `ShopClient.ReportController` |
| Report numbers | `ShopClientConfig.REPORT_VIEW` (size, keys, stamp speed), `REPORT_PAPER` (colours, rows, notes) |

## How it works

- **The model's pivot is the player's eye.** Every frame the model goes to the camera. It is drawn at 45% size and very near, so it looks the same but walls and cars can't cut through it.
  To move a hand, move the part inside the model and keep the pivot at 0, 0, 0.
- **The SurfaceGui stays in PlayerGui** and points at the paper with `Adornee`. Buttons don't work if you move it into the part. `Paper` needs `CanQuery` on.
- **Free mouse while deciding:** `WorkOrderUI.Clipboard.Cursor` is an invisible Modal button. `FirstPersonCameraController` only looks at Modal buttons in a ScreenGui, not on the paper.
- **`WorkOrderUI.Clipboard` is an empty frame** with the size of the paper on the screen. `DialogueController` uses it to put the talk box beside the paper on phones, and
  `TutorialCinema` waits while it is visible.
- **`HudCover.Set(key, true, true)`** is a light cover: the HUD hides, but `IsCovered()` stays false. So reading the order doesn't hold back scares.
- **Text size:** every text on the paper has a `UITextSizeConstraint`, so Roblox's Text Size setting can't push it out of its box. New texts need one too.
- **Light:** `WorkOrderPaper.LightInfluence` 0.55. Higher is darker in a dark room.
- `TerminalSkin` skips `WorkOrderUI`, `WorkOrderPaper`, `CaseFileUI` and the five `Case...` pages (`TerminalSpec.SKIP`).
- Weight: about 7,200 triangles on screen, only while the paper is up. The glove that is not in use (about 3,000) waits behind the camera. The model leaves the world when it is put away.

## How the paper moves

Every part in the model can have an attribute. `HandPropView` reads them once, so a new part only needs the right attribute.

| Attribute | On | What it does |
|---|---|---|
| `Grip` = `Pencil` or `Stamp` | right hand and what it holds | follows the board a moment later. Only one grip is in view, the other waits behind the camera |
| `Ink` = true | `StampBlock`, `StampBand` | gets the colour of the choice. `Plain` is its normal colour |
| `Page` = 0 to 1 | `Paper` (1), `PaperUnder` (0.4) | how much this sheet lifts. The hinge is the top edge of `Paper` |
| `Curl` = 1, 2 | `PaperCurl1`, `PaperCurl2` | the two strips that bend up at the bottom edge, in this order |

- One number from 0 (flat) to 1 (fully lifted) drives the page. Turning, walking, every step, arriving and putting away push it, a spring pulls it back.
- Numbers: `ShopClientConfig.HAND_PROPS.PAGE`. `LIFT` is how far it opens (5.2 degrees), `SIDE` the twist, `TURN` / `WALK` / `STEP` / `ARRIVE` how hard each thing pushes.
  Keep `SIDE` small: at 3.6 degrees the page covered the metal clip.
- `SWAY`, `BOB_...` and `BREATH` in `HAND_PROPS` move the whole board. `OVERSHOOT` is the small swing past the end when it comes up.
- `CALM` (0.25) is what is left of all this when the player turned on Reduce Motion.
- The strips have their own colour (`Tint.Sheet`). It matches the yellow bottom of the page, so change both together.

## The right hand: pencil and stamp

- **Where it touches the paper:** an attachment called `Tip`, one in `Pencil` (the point) and one in `HandStamp` (the middle of the rubber). It is turned like the paper.
- **`HandPropView:Hold(grip, driver)`** puts something in the hand. `driver(dt)` gives back x, y, lift and weight. x and y are pixels on the paper (1200 x 800), lift is how far above it,
  weight 0 is the resting hand and 1 is exactly on that spot. So the tip stays on the paper while the page and the board move.
- With another grip the hand dips out of view, changes and comes back. `Knock` shakes the board, `Carry` smooths a jump.
- **`OrderPencil` remembers what is drawn** for this order number. `Mark` and `Write` put new things in a waiting list and the pencil works through it when the paper is up. All of it
  together takes at most about 2.6 seconds (`BATCH_SECONDS`). `Finish` fills in everything at once: it runs when the paper goes down, when the choice starts and with Reduce Motion.
- The X is two thin frames in `LineTemplate.Box` (`StrokeA`, `StrokeB`), the text uses `MaxVisibleGraphemes`.
- **The stamp:** the printed boxes are pale guides, `Ink` in each button is the real ink and shows when the rubber hits. `DECISION_STAMP_HOLD` (1.2 s) is the time from the click until the
  choice is sent. It runs on its own clock, so an interruption doesn't lose the choice. Keep it longer than the press (about 0.6 s).
- The hand stays below the boxes while you choose, so it never covers the other option. On paper pixels that is `REST` and `AIM_Y`.
- `Lighting.DepthOfField.NearIntensity` is 0 while the paper is up. Without that the glove gets blurry.
- The model is put under the camera for 3 seconds after joining (`WARM_SECONDS`), so the first open doesn't show the sheet without the board.

## The toolbox

- **Groups:** a part with the attribute `Group` can move on its own. `HandPropView:Offset(group, cframe)` moves it, `Veil(group, true)` hides it, `Take(group)` puts it in the right hand while the box
  goes down.
- **`HandPropView:Aim(position, sheet)`** tells which spot of the invisible sheet `Reach` is under the mouse. The sheet stands upright through the tools, `TOOLBOX.CANVAS` (1800 x 900) is its size in
  pixels. `TOOLBOX.SLOTS` says which area belongs to which tool (`FROM`, `TO`), where the hand grabs (`GRAB`) and where the finger points (`POINT`: x, y, and how far in front of the sheet). The finger points
  from the right of each tool, so it never covers the name. The areas are bigger than the tools on purpose.
- **The lid** turns around the attachment `Base.Hinge` (`LID_SHUT` 100 degrees, a small spring). While it is shut the tools are lowered (`SINK`) and hidden (`PEEK`: how far open the lid must be before you see
  them), because the tools are taller than the box.
- **Touch:** `HELD_VIEW.TOUCH_SHIFT` moves the tool in your hand to the left, so the TOOLS and LIGHT buttons don't cover it.
- **Only one thing in the hands:** if the paper is still going down, the box waits until it is almost gone (`HAND_PROPS.MAKE_ROOM`), and the other way around.
- **When it closes by itself:** a camera shot, a repair game, a full screen cover or a respawn takes it away at once. Opening the paper or pressing 1 to 4 closes it normally.
- The HUD, the crosshair and the held tool come back when the box is gone, not earlier. Then the held tool comes up (`HELD_VIEW.RISE_SECONDS`).
- `START_PIXELS` (14): the mouse has to move this far before a tool is picked. That is why a short press on Q changes nothing.
- **New tool:** put its MeshPart in `Toolbox` with a new `Group`, add a label in `ToolboxTray` with the same name and a line in `SLOTS`.
- **How others see it:** `ToolModels.<tool>` has the attribute `Grip` (place in the hand) and `View` (place on your own screen). `ToolService` only uses the position of the hand's grip attachment, not its
  rotation, because our worker body has it turned differently than normal avatars. The bucket is a normal Roblox Tool: its `Grip` is set so it hangs from the handle.
- **Lamp:** `Base.Glow`. Without it the box is too dark in a dark room.
- The model stays loaded in `ReplicatedStorage` and is only in the world while you see it.

## Hands on the carried tools

- `ToolHands.<tool>` is a folder with one or two gloves. Their place is measured from the pivot of `ToolModels.<tool>`. `HeldToolView` copies them onto the tool. Don't put hands inside `ToolModels`: the toolbox icons and what other players see use
  that model too.
- **Attributes on the folder** (all optional): `ViewScale` (bigger on your own screen only, the jack has 1.2), `TouchShift` (replaces `HELD_VIEW.TOUCH_SHIFT` on phones), `BothHands` (hides the flashlight body, the light stays on).
- **New tool:** `HandFist` fits a handle, `HandHold` fits a flat thing the size of the scanner. `art/hands/held_view.py tool=<name>` makes a picture and prints the place of the hand; the numbers are in `held.json`.
- After changing `View` of a tool, look at it again with the hand: the arm must run off the screen, or you see where the sleeve ends.

## The four straight-thumb hands (2026-12-28, in the game since v1191)

Made in `art/hands`. Mesh and texture numbers are in the table at the end.

| Glove | Side letter | For |
|---|---|---|
| `HandBoard` (left) | B | service order, case folder, job card: thumb flat on the paper, hand behind the board |
| `HandDevice` (left) | V | scanner close-up: thumb on the front, bigger hand |
| `HandGrip` (right) | K | scanner while walking: four fingers around one side, thumb on the other |
| `HandPole` (right, mirrored for left) | O | broom with two hands, cleaning bucket with one |
| `HandPress` (right) | U | polishing pad and cloth: fingers over the top, palm down on it |
| `HandCan` (left) | N | polish tin, held from below |

- **Thumbs stay straight** (owner, 2026-12-28: "the thumb is bending"). Keep all three thumb pieces within about 10 degrees of each other as seen by the player. In `make_grip` these are `ta`, `tb`, `tc`; in `make_board` and `make_device` the tip bend is 0.
- Quick look in about 10 seconds: `q.sh <name> scene=board|device|held|broom|down|bucket`. Add `tex=1` for the finished glove, `old=1` with `held` for the old scanner hand.
- Finished glove: `rb.sh bake.py vox=0.13 side=B tris=3000`, then `rb.sh texture.py side=B`, then `export.py only=HandBoard`.
- `HandBoard` and `HandDevice` are measured from the eye, `HandGrip` from the pivot of the scanner tool, `HandPole` from the middle of the grip. In Studio every part gets `CFrame.Angles(0, math.pi, 0)`.
- `CarScanner.HandPoint` is 1.2 times its normal size, scaled around its `Tip`. At 1.45 it covered half of the screen when you point at a tab.
- `report_mock.py` drew the example of the shift report as paper. Aizu said yes, it is in the game since v1197.

## Broom and bucket in your own view

- `ReplicatedStorage.Shop.CleaningViews.Broom` and `.OilKit` are models with `Body` and the gloves. The model's pivot is the eye. `HeldToolView` shows one when the attribute `CleaningTool` is set, no other tool is selected and the real Tool is in the character. It also hides your own real Tool in first person.
- The server still gives the real Tool (`MaintenanceService.giveTool`, `holdBroom`). That is what other players see.
- **Arms must look short** (owner, 2026-12-28: "really long and look weird and scary"). Keep the hands low and near, so the sleeves leave the screen at the bottom after a short piece. Check it looking ahead, halfway and straight down.
- **Attributes on the model:** `Hold` (point of the tool that the hands hold), `Ahead` and `Down` (where that point is from the eye when you look ahead and when you look down, it glides between them), `Slant` (degrees the broom leans to the side), `Reach` (lowest point, stands on the floor; leave it out for things that are carried), `Follow` (carried things only: how much they tilt with looking up and down), `TouchShift` (phones), `BothHands` (hides the flashlight body).
- **Numbers** in `ShopClientConfig.HELD_VIEW`: `SWEEP_*` for the swing, `LOOK_DOWN` (angle where the tool is fully at `Down`), `LOOK_UP` (how much it follows upwards), `LEAN` (the pole never stands steeper than this), `FLOOR_GAP`.
- `CleaningController` calls `HeldToolView.Sweep(side)` for every press on a dirt spot.

## The flashlight hand

- `ToolHands.Flashlight.HandTorch` is measured from the pivot of `Shop.HandFlashlight` (light along +X). `FlashlightController` copies it into the flashlight on your own screen. Other players don't see the glove, they see the flashlight in the avatar's own hand.
- **Place on the screen:** attribute `ViewOffset` on `HandFlashlight`. The light goes straight out of the barrel, so a new `ViewOffset` also moves the light. Now the barrel points at a spot 20 studs ahead in the middle of the screen: keep that when you move it. `TouchShift` on the
  folder moves it on phones only (not used now).
- **For other players:** attribute `Hold` says how the flashlight lies in the left hand compared to the body. `FlashlightService` works out `Grip` from it, so it also fits avatars whose hand attachment is turned another way.
- **The beam** is the `Beam` object `Shaft` between `ShaftStart` and `ShaftEnd`. Color, strength and picture are set on the object. On your own screen the controller looks how far the first wall is and sets the length and width (`FlashlightShared.SHAFT`: `LENGTH`, `SPREAD`, `GAP` before the wall).
  For other players it keeps the length it has in Studio (7 studs). `LensGlow` is the bright lens, visible only while the light is on.
- **It hides** with `BothHands` (jack), `HeldToolView.Covered()` and `JobCardView.Shown()`. A new thing for the left hand: call `HeldToolView.Cover(key, on)`, then the flashlight goes away by itself.

## The case folder

- **Groups:** `Back`, `Cover`, `Evidence`, `Records`, `Notes` and `Left` (the left hand). `CaseFolderView` moves them every frame. The cover turns around the attachment `Back.Spine` (`SHUT` 169 degrees, a small
  spring: `STIFFNESS`, `DAMPING`, `BOUNCE`).
- **Turning a page:** the sheet slides to the right (`SLIDE`), goes on top of the stack half way, and slides back (`TURN_SECONDS`). With a new case all three sheets go together and the texts change while they
  are out.
- **Texts of covered sheets are hidden.** Roblox draws a SurfaceGui a little in front of its part, so the text of a lower sheet would shine through the sheet on top. That is why each page has a `Page`
  frame that `CaseFolderPaper.Cover` switches off. The tab label is outside that frame and stays.
- **Mouse and touch** use the invisible sheets `FaceIndex` and `FaceEvidence`: `TABS` and `ROW_FROM` / `ROW_STEP` say where the tabs and rows are, from 0 to 1. Move a row in the UI and you have to change these too.
- **The `Tip` of the pointing hand must be turned the same way as `Reach`**, or the hand is twisted and you look into the sleeve.
- **Photo:** when a car is held or refused, the server copies the car model once, only the visible parts without scripts (`VehicleConfig.PHOTO_SKIP` leaves the underbody out). The client paints it in the
  colour of the case. The log entry needs `Template` for it. `UIAssets.SedanPhoto` is not used any more.
- **It is a full cover** (`HudCover.Set("CaseFolder", true)`), so scares wait, like with the old screen. A camera shot or a respawn takes it away at once.
- **Ink colours:** keep them dark. On the phone simulator the paper is brighter and light brown text was hard to read.
- Weight: about 1,400 triangles and two textures, plus the hands and the car in the photo. Only in the world while you see it.

## The scanner

- **The main face of a hand prop must be at z = -1** in the model, else the size on screen is wrong.
- **`COMPACT`** in a view's config is a second layout for low screens (`BELOW` 480 px): the scanner comes closer and lower, so the screen stays readable.
- `SPOTS` are the click areas on the invisible sheet `Reach` (1400 x 1600), `Point` is where the finger goes. A cap and the text above it do the same thing.
- `ScannerScreen` is not a ScreenGui: hide and show it through `ScannerView`, not with `Enabled`.

## The job card

- It has its own view, not `HandPropView`, because it must also be there during a hands-on repair with its own camera. It runs after those cameras (`PRIORITY`) and goes away while anything else is in the hands
  (`HandPropView.Busy()`).
- **The model's pivot is the middle of the paper**, not the eye. `LEFT`, `BOTTOM`, `SHARE`, `MIN_PIXELS` and `MAX_PIXELS` say where it sits and how big it gets.
- Three rows are visible (`ROWS`). They scroll with the current step.
- **A new hands-on repair:** call `ProcedureController.SetGame(car, { rows = ... })` with rows `{ Id, Text, Done }`. A row that turns `Done` gets a pencil tick. `SetGame(car, nil)` at the end. `ProcedureController.Note(text)`
  writes a red note for 2.4 seconds.
- **Never more than two hands, one left and one right (owner, 2026-12-28).** If the repair shows its own gloves, pass `hands = true` too: `SetGame(car, { rows = ..., hands = true })`. Then the card's thumb slides away (`HOLDER_AWAY`, `HOLDER_SECONDS`) and the ticks come without the pencil hand (since v1218).
- **Keep the texts short:** one line, about 24 letters ("Red clamp on +").
- `ProcedureUI.Panel` is an empty invisible frame with the place and size of the card. `BatteryGameKit.ClearOfPanel` needs it to keep the parts out from behind the card. Don't delete it.
- **Yellow clamp:** a copy of the real clamp, `BATTERY_CHARGE.GHOST`. It gets green when the real one is close enough.

## The item bag

- Works like the toolbox: `Group` for every item, lid on the attachment `Hinge` (`LID_SHUT` 99 degrees), items hidden until the lid is open far enough (`PEEK`), `Reach` + `SPOTS` for the mouse.
- **Left hand:** `HandLeft` has the group `Hold`. It comes from the left (`HOLD_FROM`, `HOLD_TURN`) and reaches the edge of the lid (`HOLD_SPOT`) when the lid is fully open.
- **Places:** every item model stands on the attachment `Stand`. `BagView` moves it to `Slot1` to `Slot5`. `BAG.PLACES` says which slots are used for 1, 2, 3, 4 or 5 items, so a half empty bag still looks tidy.
- **Order and keys:** the first item of the loadout is key 5, always. Don't sort the bag: the Gluttony skill looks at the place in the loadout.
- **`ItemController` has only the data** (what you carry, how many, keys 5 to 9, `Use`). `BagController` says when the bag may open and what a click does, `BagView` moves things. To use an item from other code call `ItemController.Use(index)`:
  if the bag is open, the hand takes the item and the bag goes down.
- **`BagController.PutAway()`** closes it for something else that wants the hands. The toolbox calls it. The order board and the scanner have their own way: the bag closes when the board shows, and the scanner lets T through.
- **Touch:** `armed` in `BagController` is the item of the first tap. `LID_AREA` is the lid, taps there do nothing.
- **New item:** model from `art/bag` into `HandProps.ItemBag` with `Group` = the item id, standing on `Stand`. Name, short name and text come from `ItemConfig.COPY.Items` (shared with the lobby: change both places).
- `BagLid` and `BagTray` are SurfaceGuis in the paper look. `BagUI` has the click area, X and sounds.
- Weight: up to about 15,000 triangles with hands and 5 items, two textures of 1024, only in the world while you see it.

- **Spare Fuse, Door Wedge, Instant Camera (2026-12-29):** made by `art/bag/extras.sh`, uploaded as model 84578889436506, one texture 100815869448999. Meshes: fuse 109647704459011 (1,152 triangles), wedge 132411543847195 (814), camera 117251870564257 (1,332). The file is 10 times bigger than the bag, so the size is `MeshSize` x 0.1.
  The wedge at the door is the same mesh at 0.39 in `ServerStorage.ItemAssets.DoorWedge`: thin end under the door (+Z of the spot), rope end toward the player. Its one part is the PrimaryPart and holds `PlaceSound`.

## The shift report

- It is the service order board with its own page. `HandProps.ShiftReport` has no pencil and no pencil hand, only the stamp.
- **When it shows:** `ShiftController` calls `ReportController.Update(shift, log)`. The board is up while the night is ended, nothing else covers the HUD (`HudCover.IsCovered("ShiftReport")`) and the camera is normal. So the pause menu, the case folder or a camera shot take it down, and it comes back after.
- While it is up, prompts and touch controls are off and it is a full cover (scares wait). It puts everything back when the next night starts.
- Keys work after 1.6 seconds (`KEY_DELAY`), so a held E doesn't skip the report.
- **Stamp:** texts in `COPY.Report.Stamps`, colour from the verdict. Only `StampRubber` and `StampBand` have the attribute `Ink`. The block stays dark: painted green it looked like a toy.
- **Layout:** `LOOSE` up to 4 customers (`ROWS_LOOSE`), `TIGHT` above that. The notes take the first size of `NOTE_SIZES` that fits, else they scroll. Keep new note texts short, they are handwriting.
- **Test it without a night:** set the State attributes `ShiftLog` and `Shift` (`Ended = true`) on the server. Every finding needs `Short`, `Text` and `Kind`, every entry `Fault`, `Arrived` and `Closed`, else the case folder gives an error.

## The radiator repair

In the game since v1214. An Overheating car: six hand steps under the open hood, all from above. It is a repair close-up like the battery, not a prop held in front of the screen.

| What | Where |
|---|---|
| Steps, speeds, limits, where hoses and tank are | `ReplicatedStorage.Shop.RadiatorShared` (server and client) |
| Session, progress, stock, putting the set in the car and away | `ShopSystem.RadiatorBayService` |
| Camera, hands, input, steam, drops, sounds | `ShopClient.RadiatorController`, numbers in `ShopClientConfig.RADIATOR` |
| What stands in the car | `ServerStorage.RepairTemplates.RadiatorBay` |
| Hands, jug, steam, drops | `ReplicatedStorage.Shop.RadiatorProps` |
| Step names and card notes | `ProcedureShared` (`Overheating`, `CARD.Notes`) |
| Sounds | `StarterGui.ProcedureUI.Game` (`SteamSound`, `BurstSound`, `PourSound`, `HoseOffSound`, `HoseOnSound`, `LiftSound`) |

- **Progress stays on the car:** attributes on `RadiatorBay` (`CapOff`, `HoseLeftOff`, `HoseRightOff`, `OldOut`, `NewIn`, `FillShare`). The coolant level is saved when you stop.
- **The client sends shares, the server limits the speed** (`RATE`) and decides when a step is done. Every "move" message carries the step number; an old one is ignored, so a slow phone can't finish the next step by accident.
- **New car:** add an Attachment `RadiatorMount` to its `Root`, turned 180 degrees around y, at the middle of the radiator's top edge just behind the grille (existing cars: y 1.2 to 2.05, z -7.2 to -9.8). Look at it with the hood open: the tank (`RadiatorShared.TANK`) must be free down to the MIN line.
- **Move the tank:** change `RadiatorShared.TANK`, the `Joint.C0` of `CoolantTank`, `TankLiquid`, `TankCap` and `TankMarks`, and the views `CapOff` and `FillUp` by the same amount.
- **MAX and MIN** are a SurfaceGui on the invisible part `TankMarks`. The mesh version was blurry.
- **Grip on the radiator:** `onPole` wants the direction from the little finger side to the thumb side turned DOWN, like at the hoses. With the direction up the hand is upside down and the fingers close on the outside.
- **Lift:** keep it almost straight up (`LIFT_FORWARD`, `LIFT_TILT`). Tipping it forward pushes the lower half through the front of the car.
- **Pouring:** done between `FILL_LOW` 0.93 and `FILL_HIGH` 1.2, spills at `SPILL_AT` 1.24 back to `SPILL_TO` 0.72. Keep `SPILL_AT` a bit above `FILL_HIGH`.
- **Test it without a customer:** same way as the paint polish (temporary server script around the live `OrderService`), car attribute `Fault = "Overheating"`, then `CarBodyService.Watch(car)` and `ProcedureService.Watch(car)`. `ProcedureStep` 6 with `PartTaken` starts at the pouring.
- Models: `art/radiator` (`radiator.py` draws, `export.py` writes `out/CarRadiator.glb`, scale 10; sizes and centres in `out/info.json`). Group model 71942857973467. No new gloves.

| Mesh | ID | Texture |
|---|---|---|
| RadiatorOld | 95445640097158 | 120662259913134 |
| RadiatorNew | 102007912496438 | 120662259913134 |
| RadiatorSeat | 126573664104764 | 120662259913134 |
| HoseLeft / HoseRight | 111053441991792 / 132669066853786 | 120662259913134 |
| CoolantTank | 105448356553480 | 74452317768021 |
| TankCap | 107248155355979 | 74452317768021 |
| TankLiquid | 91129706632282 | none, plain colour |
| Jug | 116962225201286 | 74452317768021 |

## Where the talk box goes

While the bag or the toolbox is up, the talk box (`DialogueGui.Stack`) must not cover the things in it or their names (v1153).

- **Marks:** three attachments on the model. `TalkAbove` = top edge of the open lid. `TalkFrom` and `TalkUntil` = top and bottom of a free strip on the front. The x of `TalkAbove` and `TalkUntil` is half the width of the spot.
- **Frame:** `HandPropView:Talk(gui)` puts the invisible frame `Talk` of that ScreenGui on the free spot each time the prop is laid out, and shows it while the prop is on screen. It takes the space above the lid if that is at least
  `HAND_PROPS.TALK.LEAST` (74 px) high, else the strip on the front (phones).
- **Box:** `DialogueController` looks for a visible `Talk` frame. If there is one, and no service order or scanner, `squeeze` makes the text smaller in steps until it fits (`DIALOGUE_HELD`, never below scale 0.5 = 12 px text).
- **Answer buttons (v1154):** they are hidden while a `Talk` frame is visible (`offer`) and come back after. A new question calls `DialogueController.OnAsked` callbacks: the bag and the toolbox close themselves there.
- **For a new prop:** add the three marks, add an invisible `Talk` frame to its ScreenGui, call `view:Talk(screen)` in its view, add the gui name to `rooms` in `DialogueController`, and connect its close function to `DialogueController.OnAsked`.
- **Text height:** always measured (`measure`, `fillHome`). Don't go back to `AutomaticSize` alone, it sometimes keeps the old height and the last line is lost.

## Meshes: item bag

Our own, built by script in Blender: [art/bag](art/bag). `build.sh` makes everything again in about a minute: labels (`labels.py`), shapes (`bag.py`), `out/ItemBag.glb` (`export.py`) and preview pictures (`view.py`).
Uploaded as model 117862790847357 (group 225192202). `out/info.json` has the size and centre of every part.

| Part | Mesh | Triangles |
|---|---|---|
| `BagBody` | 81579783981155 | 2,720 |
| `BagFlap` | 136501105851973 | 1,476 |
| `TirePatch` | 80969627366824 | 46 |
| `DiagnosticChip` | 113017761690850 | 452 |
| `JumpPack` | 118425463396984 | 1,126 |
| `SaltPouch` | 75162143430186 | 976 |
| `EnergyDrink` | 123065324888097 | 578 |
| `Flare` | 86020108111842 | 868 |
| `PocketWatch` | 139534140008264 | 1,482 |
| `CctvFilm` | 89575977397715 | 114 |
| `LuckyCharm` | 112145530932827 | 1,368 |

Textures: all items share 99270402109920, the bag uses 72783264231069. The hands are the ones of the toolbox.

## Meshes: case folder

Our own, built by script in Blender: [art/folder](art/folder). `build.sh` makes everything again in about 10 seconds (paper pictures with `paper.py`, shapes with `folder.py`, then `out/CaseFolder.glb`).
Uploaded as model 138085218571135 (group 225192202), version 2. `out/info.json` has the size and centre of every part.

| Part | Mesh | Triangles |
|---|---|---|
| `Back` | 124932337231023 | 148 |
| `Cover` | 71417965738709 | 52 |
| `IndexCard` | 140034508105095 | 92 |
| `Stack` | 109561615437817 | 180 |
| `SheetEvidence` | 110628396226568 | 188 |
| `SheetRecords` | 110066049580166 | 188 |
| `SheetNotes` | 132049126224410 | 188 |
| `Photo` | 93074978744028 | 60 |
| `Clip` | 96264395535093 | 320 |

Textures: folder 76501275397596, papers 130021643651887. For another paper colour, change `paper.py`, upload the GLB again with PATCH and only copy the new `TextureID`s.

## Meshes: tools and box

Our own, built by script in Blender: [art/tools](art/tools). `build.sh` makes everything again in about a minute and a half (labels and dial with `decals.py`, tools with `tools.py`, box with `box.py`, then
`out/ShopTools.glb`). Uploaded as model 124250128796444 (group 225192202). `out/info.json` has the size and centre of every part.

| Part | Mesh | Triangles | Used in |
|---|---|---|---|
| `Gauge` | 98086259854671 | 2,070 | hand, box |
| `Scanner` | 119917365407274 | 2,228 | hand, box |
| `Jack` | 135028002593427 | 2,424 | hand, box |
| `Wrench` | 126309804359348 | 1,492 | hand, box |
| `Broom` | 125666780827869 | 1,544 | hand, rack |
| `BroomShort` | 130323504968811 | 1,544 | box, icon |
| `OilKit` | 114963528010368 | 2,552 | hand, box, rack, icon |
| `LugWrench` | 103425574053955 | 862 | wheel mini-game (`RepairAssets.Wrench`) |
| `JackBody` | 97834149073894 | 1,296 | under the car (`RepairTemplates.CarJack`) |
| `JackArm` | 102514542077155 | 176 | under the car |
| `JackSaddle` | 109711273864464 | 480 | under the car |
| `JackHandle` | 134798258917315 | 472 | under the car |
| `Base` | 102338850428709 | 2,800 | box |
| `Lid` | 114633859890621 | 1,688 | box |

Textures: all tools share 79928612492360, the box uses 120301008125131. So every tool on screen costs one texture.

The parts arrive 10 times too big and turned around, like the gloves: set the size from `info.json`, turn with `CFrame.Angles(0, math.pi, 0)`. The whole box with tools and hands is only in the world while
you see it.

## Meshes: gloves, pencil and clipboard

The gloves and the pencil are our own, built by script in Blender: [art/hands](art/hands). `build.sh` makes everything again in about four minutes (fingers, texture, preview pictures,
`WorkGloves.glb`). The pose is in `make_hands.py`, the colours are in `texture.py`. `box_view.py s=P` (or `s=G`) makes a preview picture of the two toolbox hands. The clip and the board come from Roblox Studio's mesh generator. Not Toolbox assets.

| Part | Mesh | Texture | Triangles |
|---|---|---|---|
| `HandLeft` | 81729610535098 | 76734259086638 | 2,993 |
| `HandRight` | 122639420761381 | 122594712264659 | 3,368 |
| `Pencil` | 105468109128798 | 127997104225327 | 116 |
| `HandStamp` | 81626305445651 | 107896225247877 | 2,991 |
| `HandPoint` (toolbox) | 86243367815938 | 110407288424285 | 3,004 |
| `HandGrab` (toolbox) | 121705457373030 | 85805157319075 | 3,006 |
| `HandLid` (bag, scanner screen) | 92185553674421 | 138812818836739 | 2,942 |
| `HandTray` (toolbox) | 76485730418218 | 82525997877077 | 2,937 |
| `HandFist` (wrench, jack) | 102301510644186 | 106980527611903 | 2,966 |
| `HandHold` (gauge) | 123474208978246 | 115111401640998 | 2,996 |
| `HandCradle` (jack, left) | 83714092519094 | 84636962442896 | 3,076 |
| `HandTorch` (flashlight, left) | 87913084538384 | 96903935867888 | 3,020 |
| `HandBoard` (service order, case folder, job card, left) | 81672807778407 | 94025527994455 | 2,991 |
| `HandDevice` (scanner close-up, left) | 129340378865780 | 123410993846533 | 3,036 |
| `HandGrip` (carried scanner) | 89983411438841 | 120487169165053 | 3,004 |
| `HandPole` (broom, bucket) | 88495263663103 | 95454769863931 | 3,014 |
| `HandPoleLeft` (broom, mirrored) | 124278645792374 | 95454769863931 | 3,014 |
| `HandPress` (polishing pad, cloth) | 131583954139300 | 70574077524882 | 2,972 |
| `HandCan` (polish tin, left) | 115312934246322 | 81863427288192 | 3,033 |
| `Clip` | 83684872240269 | 131209759811265 | 383 |
| `Board` | 130746764317116 | 131209759811265 | 325 |

**Bringing in a new version:** upload `WorkGloves.glb` as a new version of model 106184572935823 (group 225192202) and insert it. The parts arrive 10 times too big and turned around.
Copy each MeshPart into `ServiceOrder`, set the size and centre that `export.py` prints, and turn it with `CFrame.Angles(0, math.pi, 0)`. The left hand sits 0.012 further left and 0.002 lower than its printed centre, so the thumb stays off the text. Then give the parts their attributes again and delete the inserted model.

**The six newer hands** are one file each: `HandTorch` 125705853239127, `HandLid` 137122179354930, `HandTray` 83408994463952, `HandFist` 133826831456826, `HandHold` 100751185292109, `HandCradle` 85597735839810. `export.py only=<name>` makes one of them. They are measured
from the eye (`HandLid`, `HandTray`) or from the place where the hand touches the tool (the other three).

**The four straight-thumb hands** are one file each too: `HandBoard` 130467208184613, `HandDevice` 139876715420336, `HandGrip` 83478295345011, `HandPole` 138356804216566 (this file also has `HandPoleLeft`, because Roblox can't mirror a mesh).

**Paint polish (v1203):** `HandPress` 97230168395259 and `HandCan` 92456724313847 are one file each. The tin, paste, pad and cloth are one file, `CarPolish` 114119762522950, from [art/polish](art/polish) (`polish.py`, then `export.py`):
meshes `Tin` 96432983140994, `Paste` 132129843467017, `Pad` 77801240224580, `Cloth` 139250559783378, one texture 138385344060388. In the game they are in `ReplicatedStorage.Shop.PaintProps`. How the repair works: [SCRATCHED_CARS_HANDOFF.md](SCRATCHED_CARS_HANDOFF.md).

The stamp itself (`StampKnob`, `StampHandle`, `StampCollar`, `StampBlock`, `StampBand`, `StampRubber`) is made of normal parts.

An open left hand from the first try is still uploaded (73782286178167), not used.
