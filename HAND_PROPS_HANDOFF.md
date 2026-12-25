# Things you hold: the service order as real paper

Built 2026-12-25 (Aizu + Claude), owner decision from two screenshots. Saved Gameplay v1034 (new gloves and paper movement), not published.

## The plan

1. **Done:** hands, clipboard and paper, with the same text as the old popup. Then the owner asked for better hands: new gloves and a paper that moves (v1034).
2. The pencil hand draws the check marks and writes the findings. A real stamp for Release / Quarantine.
3. The tool wheel (Q) becomes a metal toolbox: the lid opens, every tool has its place, the hand goes to the tool. Keys 1 to 4 stay instant.
4. Later: the case file as a real folder.

The gloves are the same for everybody. The fingers don't bend one by one, each hand is one fixed pose.

## Where things are

| What | Where |
|---|---|
| Model (hands, pencil, board, clip, paper) | `ReplicatedStorage.Shop.HandProps.ServiceOrder` |
| Text and buttons on the paper | `StarterGui.WorkOrderPaper` (SurfaceGui, 1200 x 800) |
| Lift, sway, walking, fit to the screen | `ShopClient.HandPropView` (made to be used again for the toolbox) |
| What the paper says, J, putting away | `ShopClient.WorkOrderController` |
| Release / Quarantine / Not yet | `ShopClient.DecisionController` |
| Numbers to tune | `ShopClientConfig.HAND_PROPS` (movement) and `ORDER_VIEW` (size on screen) |
| Tab button, X for touch, sounds | `StarterGui.WorkOrderUI` |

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
- Weight: about 7,200 triangles, only while the paper is up. The model leaves the world when it is put away.

## How the paper moves

Every part in the model can have an attribute. `HandPropView` reads them once, so a new part only needs the right attribute.

| Attribute | On | What it does |
|---|---|---|
| `Late` = true | `HandRight`, `Pencil` | follows the board a moment later |
| `Page` = 0 to 1 | `Paper` (1), `PaperUnder` (0.4) | how much this sheet lifts. The hinge is the top edge of `Paper` |
| `Curl` = 1, 2 | `PaperCurl1`, `PaperCurl2` | the two strips that bend up at the bottom edge, in this order |

- One number from 0 (flat) to 1 (fully lifted) drives the page. Turning, walking, every step, arriving and putting away push it, a spring pulls it back.
- Numbers: `ShopClientConfig.HAND_PROPS.PAGE`. `LIFT` is how far it opens (5.2 degrees), `SIDE` the twist, `TURN` / `WALK` / `STEP` / `ARRIVE` how hard each thing pushes.
  Keep `SIDE` small: at 3.6 degrees the page covered the metal clip.
- `SWAY`, `BOB_...` and `BREATH` in `HAND_PROPS` move the whole board. `OVERSHOOT` is the small swing past the end when it comes up.
- `CALM` (0.25) is what is left of all this when the player turned on Reduce Motion.
- The strips have their own colour (`Tint.Sheet`). It matches the yellow bottom of the page, so change both together.

## Meshes

The gloves and the pencil are our own, built by script in Blender: [art/hands](art/hands). `build.sh` makes everything again in a little over a minute (fingers, texture, preview pictures,
`WorkGloves.glb`). The pose is in `make_hands.py`, the colours are in `texture.py`. The clip and the board come from Roblox Studio's mesh generator. Not Toolbox assets.

| Part | Mesh | Texture | Triangles |
|---|---|---|---|
| `HandLeft` | 81729610535098 | 76734259086638 | 2,993 |
| `HandRight` | 122639420761381 | 122594712264659 | 3,368 |
| `Pencil` | 105468109128798 | 127997104225327 | 116 |
| `Clip` | 83684872240269 | 131209759811265 | 383 |
| `Board` | 130746764317116 | 131209759811265 | 325 |

**Bringing in a new version:** upload `WorkGloves.glb` as a new version of model 106184572935823 (group 225192202) and insert it. The parts arrive 10 times too big and turned around.
Copy each MeshPart into `ServiceOrder`, set the size and centre that `export.py` prints, and turn it with `CFrame.Angles(0, math.pi, 0)`. The left hand sits 0.012 further left and 0.002 lower than its printed centre, so the thumb stays off the text. Then give the parts their attributes again and delete the inserted model.

An open left hand from the first try is still uploaded (73782286178167), not used.
