# Things you hold: the service order as real paper

Built 2026-12-25 (Aizu + Claude), owner decision from two screenshots. Saved Gameplay v1029, not published.

## The plan

1. **Done:** hands, clipboard and paper, with the same text as the old popup.
2. The pencil hand draws the check marks and writes the findings. A real stamp for Release / Quarantine.
3. The tool wheel (Q) becomes a metal toolbox: the lid opens, every tool has its place, the hand goes to the tool. Keys 1 to 4 stay instant.
4. Later: the case file as a real folder.

The gloves are the same for everybody. The fingers don't bend one by one, each hand is one fixed pose.

## Where things are

| What | Where |
|---|---|
| Model (hands, board, clip, paper) | `ReplicatedStorage.Shop.HandProps.ServiceOrder` |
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
- Weight: about 6,900 triangles, only while the paper is up. The model leaves the world when it is put away.

## Meshes

Made with Roblox Studio's own mesh generator and split with its segmenter, uploaded to group 225192202. Not Toolbox assets.

| Part | Mesh | Texture |
|---|---|---|
| Left hand | 78761790540367 | 78981493701029 |
| Right hand with pencil | 71601989582053 | 101297770819155 |
| Clip | 83684872240269 | 131209759811265 |
| Board | 130746764317116 | 131209759811265 |

An open left hand is there too (73782286178167), not used yet. It could be the hand for the toolbox.
