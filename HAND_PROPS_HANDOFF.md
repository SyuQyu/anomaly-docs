# Things you hold: the service order as real paper, the tools in a real toolbox

Built 2026-12-25 (Aizu + Claude), owner decision from two screenshots. Saved Gameplay v1053 (toolbox), not published.

## The plan

1. **Done:** hands, clipboard and paper, with the same text as the old popup. Then the owner asked for better hands: new gloves and a paper that moves (v1034).
2. **Done:** the pencil hand draws the check marks and writes the findings. A real stamp for Release / Quarantine (v1040).
3. **Done:** the tool wheel (Q) is a metal toolbox: the lid opens, every tool has its place, the hand takes the tool. Keys 1 to 4 stay instant (v1053).
4. Later: the case file as a real folder.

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
| Labels in the box, card in the lid | `StarterGui.ToolboxTray`, `StarterGui.ToolboxLid` (SurfaceGuis, 1000 x 1000) |
| Q, touch, controller, when it may open | `ShopClient.ToolWheelController` (kept its old name) |
| Lid, lifting tools, finger, card text | `ShopClient.ToolboxView` |
| Toolbox numbers and texts | `ShopClientConfig.TOOLBOX`, `ToolShared.COPY.Toolbox` |
| Toolbox sounds, click area, X for touch | `StarterGui.ToolWheelUI` |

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
- `TerminalSkin` skips `WorkOrderUI` and `WorkOrderPaper` (`TerminalSpec.SKIP`).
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
  goes down. `Lid` is a group too: the left hand is part of it, so the fingers never go through the lid.
- **`HandPropView:Aim(position, sheet)`** tells which spot of a sheet (`Tray` or `LidFace`) is under the mouse, in the 1000 x 1000 pixels of that sheet. `TOOLBOX.SLOTS` says which area belongs to
  which tool (`FROM`, `TO`), where the hand grabs (`GRAB`), and how far the finger reaches (`PULL`, 0 is the resting hand, 1 is on the tool). The areas are bigger than the tools on purpose.
- **Only one thing in the hands:** if the paper is still going down, the box waits until it is almost gone (`HAND_PROPS.MAKE_ROOM`), and the other way around.
- **When it closes by itself:** a camera shot, a repair game, a full screen cover or a respawn takes it away at once. Opening the paper or pressing 1 to 4 closes it normally.
- The HUD, the crosshair and the held tool come back when the box is gone, not earlier. Then the held tool comes up (`HELD_VIEW.RISE_SECONDS`).
- `START_PIXELS` (14): the mouse has to move this far before a tool is picked. That is why a short press on Q changes nothing.
- **New tool:** put a copy of the model in `Toolbox` with a new `Group`, cut a place in `Foam`, add a label in `ToolboxTray` with the same name and a line in `SLOTS`.
- **Lamp:** `Shell.Glow.PointLight`, brightness 0.75, range 2.2. At 0.3 the box was too dark in a dark room.
- The model stays loaded in `ReplicatedStorage` and is only in the world while you see it.

## Meshes

The gloves and the pencil are our own, built by script in Blender: [art/hands](art/hands). `build.sh` makes everything again in about three minutes (fingers, texture, preview pictures,
`WorkGloves.glb`). The pose is in `make_hands.py`, the colours are in `texture.py`. `box_view.py s=P` (or `s=G`) makes a preview picture of the two toolbox hands. The clip and the board come from Roblox Studio's mesh generator. Not Toolbox assets.

| Part | Mesh | Texture | Triangles |
|---|---|---|---|
| `HandLeft` | 81729610535098 | 76734259086638 | 2,993 |
| `HandRight` | 122639420761381 | 122594712264659 | 3,368 |
| `Pencil` | 105468109128798 | 127997104225327 | 116 |
| `HandStamp` | 81626305445651 | 107896225247877 | 2,991 |
| `HandPoint` (toolbox) | 86243367815938 | 110407288424285 | 3,004 |
| `HandGrab` (toolbox) | 121705457373030 | 85805157319075 | 3,006 |
| `Clip` | 83684872240269 | 131209759811265 | 383 |
| `Board` | 130746764317116 | 131209759811265 | 325 |

**Bringing in a new version:** upload `WorkGloves.glb` as a new version of model 106184572935823 (group 225192202) and insert it. The parts arrive 10 times too big and turned around.
Copy each MeshPart into `ServiceOrder`, set the size and centre that `export.py` prints, and turn it with `CFrame.Angles(0, math.pi, 0)`. The left hand sits 0.012 further left and 0.002 lower than its printed centre, so the thumb stays off the text. Then give the parts their attributes again and delete the inserted model.

The stamp itself (`StampKnob`, `StampHandle`, `StampCollar`, `StampBlock`, `StampBand`, `StampRubber`) is made of normal parts.

An open left hand from the first try is still uploaded (73782286178167), not used.
