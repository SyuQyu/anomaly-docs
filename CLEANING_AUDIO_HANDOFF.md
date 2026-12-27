# Workshop cleaning + audio atmosphere: handoff

Built 2026-12-03 (Aizu + Claude) in the Gameplay place 82609083848662. Nothing is published.
Backups of every script that was changed: `ServerStorage.ScriptBackups.2026-12-03_BeforeCleaning`.

## 1. What a player can do

Cleaning is optional. It never blocks a customer job, and the objective only says **CLEAN** when nothing else is
waiting.

| Task | How | Pay |
|---|---|---|
| **Sweep** (dirt pile) | Take a broom from the rack by the trash bins → E on the pile → drag left/right (mouse, finger, A/D or ←/→, right stick) → E **Dustpan** | $5 |
| **Loose trash** (paper or an empty oil can) | E **Pick up** → carry it to the existing bins → E **Throw out** | $4 |
| **Oil spill** (ordinary, not the anomaly) | Take the oil kit from the rack → E **Absorbent** and hold click / Space to pour → E **Scrub** and drag → E **Bag it up** → carry the bag to the bins | $10 |
| Bag of old parts (existing) | Unchanged: spawns after a repair, +$5 at the bins, 40 % Bin scare | $5 |

- The broom is held like a push broom, with its head on the floor in front of the player. A dustpan hangs in the
  left hand while the broom is equipped.
- Picking up any trash puts the cleaning tool away. It comes back to the hand after the trash is thrown out.
  Choosing a hotbar tool (1–4) also puts it away, and putting the hotbar tool away brings the cleaning tool back.
- The rack prompt says **Take broom / Take oil kit**, or **Put back** when you hold that tool. Taking one tool puts
  the other one back.
- The rack has 2 brooms and 1 oil kit. A taken tool disappears from the rack and reappears when it is returned,
  when the player dies, or when the player leaves.
- While sweeping, scrubbing or pouring:
  - Movement is locked and the camera frames the mess from the side.
  - The player snaps to a stance where the tool touches the mess.
  - A card shows the title, the reward, the hint, a progress bar with a percentage, and the stop key.
  - It is built like the procedure card (same brushed frame, grain, header strip, rules, bar, Josefin Sans and
    Special Elite) and sits in the same place on the left.
  - Backspace, B or the STOP button exits; progress is kept.
  - The hint and key text change for gamepad; on touch the key line is hidden and the STOP button stays.

## 2. Where things live

### Shared, `ReplicatedStorage.Shop`

- `MaintenanceConfig`: every tunable.
  - Rewards, strokes and pour ticks, weights, per-type cooldowns.
  - `MAX_ACTIVE` 3, spawn gaps 55–95 s, `SPOT_COOLDOWN`, `EXPIRE_SECONDS` 900.
  - `REACH` 7, `CLAIM_TIMEOUT` 20, rate limits.
  - Camera and stance, echo chance, and all player-facing copy.
- `AmbienceConfig`: bed volumes inside/outside, fade time, ducking.
- `CleaningSounds`: Sweep, SweepAlt, Scrub, Pour, Collect, Pickup, BinDrop. Each has a `Source` attribute.
- `Remotes.Maintenance` (RemoteEvent).
- `ShiftShared.COPY`:
  - `ObjectiveWords.Clean` and `ObjectiveHints.Clean`.
  - Notices `CleanDone`, `CleanBusy`, `CleanNeedTool`, `CleanRackEmpty`.

### Server, `ServerScriptService.ShopSystem`

- **`MaintenanceService`** (new, started in `ShopServer` after HorrorService):
  - Task director, claims, server-validated strokes and pours, rack tools, one payout per task.
  - Each task has an Id, a Kind, a Spot, a State (Available / InProgress / Completed / Expired), an Owner, a
    Progress/Stage and a Reward. These are mirrored as attributes on the task model in `Workspace.Maintenance`.
- `HorrorService`: the existing bag/bin code was extended, not duplicated.
  - `HorrorService.CarryItem(player, model, info)` uses the same hand weld, `CarryingTrash` attribute, bin prompts
    and Bin scare.
  - When `info` is given: `OnDumped` lets MaintenanceService pay; `OnDropped` puts the item back where it was
    (death or leaving) instead of destroying it.
  - The old-parts bag path is untouched (+$5, destroyed on drop).
  - Also new: `HorrorService.Ready(player)`, which says whether the scare gap and customer gate allow a horror beat.
- `CustomerService`, `StaffService`, `CustomerConfig` (`STEP_*`): service customers and staff now have footsteps.
  - They use the same Roblox footstep loop as retail shoppers, on the NPC's root, and only play while it walks.
  - A gliding WrongBody customer stays silent.
- Studio test hook: `ServerStorage.MaintenanceDebug` (BindableFunction):
  - `Invoke("Spawn", "Sweep" | "Trash" | "OilSpill", spotName?)` spawns a task.
  - `Invoke("Active")` returns the active tasks.

### Client, `StarterPlayerScripts.ShopClient`

- **`CleaningController`** (new):
  - Sweep, scrub and pour input; camera; panel.
  - Local feedback: broom swing, dust, sounds.
  - Everyone hears and sees other players' strokes (driven by the `Progress` attribute).
  - Pickup and bin sounds for every character; the rack prompt text.
  - Disables the CoreGui Backpack, so the Roblox hotbar never appears and keys 1–4 stay with the game's tools.
- **`WorkshopAmbienceController`** (new):
  - Crossfades the beds when the player is inside `Markers.Areas.Interior` (checked twice a second).
  - Ducks the Ambience SoundGroup to 25 % during scares, then restores it over 2.5 s.
- `ObjectiveState`: adds **CLEAN** only in place of the idle WAIT.
  - Target: your claimed task; the nearest bin while you carry cleaning trash; otherwise the nearest available mess.
- `ShopClient` starts both controllers.

### World and assets

- `Workspace.ShopSetup.CleaningRack`: the wall board by the trash bins, with display brooms, a dustpan, the oil kit
  sack, and the two prompts.
- `Workspace.ShopSetup.Markers.Maintenance`: 5 spot parts with an `Allowed` attribute.
  - BackA and BackD: sweep and trash.
  - BackB, BackC and FrontCorner: sweep, trash and oil.
  - All are behind the bays (x ≤ −125) or in the front corner, away from car routes, doors and the look-under
    positions.
- `Workspace.ShopSetup.Markers.Areas.Interior`: the workshop box used by the ambience mix.
- `Workspace.ShopSetup.AmbienceEmitters`: positional loops.
  - LightHum at the ceiling.
  - Compressor at the air compressor by the rack.
  - Traffic at the road (x −45).
- `SoundService` SoundGroups: Ambience, Vehicles, Footsteps, Cleaning, Mechanical, Horror (all volume 1, ready for
  a settings menu). Existing sounds were assigned to their group.
  - New bed `SoundService.NightExterior`.
  - The teammate's `Bug Night` bed is now `Looped`. Before, it played once for 87 s and went silent.
- `ServerStorage.CleaningAssets`:
  - `Broom` and `OilKit` (Tools), `Dustpan`, `Debris`, `Paper`, `OilCan`.
  - `WorkshopOilSpill`: its own template. **`AnomalyTemplates.OilPuddle` was not touched.**
  - `Cone`.
- `ServerStorage.AssetReview.Cleaning`: every candidate, with the attributes AssetId, Creator, AssetName,
  OriginalURL, ScriptCount, ReviewStatus and ReviewNote.

## 3. Creator Store models: review

**Superseded by [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)** (the full re-inspection under the security
gate, with the final decisions). The table below is the first pass.

Each candidate was inserted into `ServerStorage.AssetReview.Cleaning` and every descendant was counted. A candidate
was rejected when the insert tool flagged the Toolbox script indicator, even if no script was left in the copy.

| Use | Asset | Creator | Result |
|---|---|---|---|
| Broom | [11446379589](https://create.roblox.com/store/asset/11446379589) Push Broom (MeshPart, baked AO) | glli | **Accepted**, 0 scripts, scaled ×0.105 |
| Dustpan | [111680843](https://create.roblox.com/store/asset/111680843) Dustpan | Section2B | **Accepted**, 0 scripts, 16 parts |
| Paper trash / debris | [8769884136](https://create.roblox.com/store/asset/8769884136) Crumpled Paper | Peejeeweej | **Accepted**, 1 MeshPart |
| Oil can trash | [10494007452](https://create.roblox.com/store/asset/10494007452) Motor Oil Cans | logoffkid | **Accepted**, one 5-part can |
| Oil spill decal | [16160820536](https://create.roblox.com/store/asset/16160820536) Iridescent Oil Puddles | Paradigm Games | **Accepted**, one decal on our own part |
| Absorbent sack | [444599361](https://create.roblox.com/store/asset/444599361) Cement Bag | Krown0s | **Accepted**, 1 MeshPart |
| Warning cone | [13766464029](https://create.roblox.com/store/asset/13766464029) Low-Poly Traffic Cone | TheFakeNitro | **Accepted**, 2 MeshParts |
| — | 117766724597218 Push Broom | cube3D | Rejected: 3 ModuleScripts |
| — | 133913041096885 Broom | monstredeleon | Rejected: script flag |
| — | 5020588735 Broom-Dustpan | Kaoklongzoza | Rejected: script flag, 506 parts |
| — | 90317123492081 Bucket | Solvyra | Rejected: script flag, 75 primitives |
| — | 109979031971092 Cement Bag | misterandrei_1 | Rejected: script flag |
| — | 12989682013 Straw Broom | Melliowse | Rejected: cartoon style |
| — | 166523010 broom and dustpan | Vincenzina | Rejected: toy look |
| — | 14497673630 Oil Can | Tails_2019 | Rejected: 5-stud drum |
| — | 136725500094220 Cement Bag | Wish Game | Rejected: re-upload of 444599361 |

Not found: a usable rag or absorbent-pad model.

The debris pile no longer shows a square dust patch: its `Base` part is invisible (it only anchors the prompt and
the dust effect). The paper balls and bolts are 1.6–1.7× bigger than before.

The debris pile base (a flat dust patch) and the small bolts are simple Parts, and so is the rack board.

## 4. Audio: sources

All of these load in Studio (`IsLoaded`, `TimeLength` checked). None was judged by ear.

| Sound | Asset | Creator | Length | Where | Volume |
|---|---|---|---|---|---|
| Sweep stroke | 93860596430492 Broom Sweeping | MrDoombringer_007n7 (community upload) | 2.3 s | on the pile (0.45 s slices) | 0.5 |
| SweepAlt (unused, fallback) | 9118768776 Sand Paper Rubbing 1 | Pro Sound Effects | 1.2 s | — | 0.35 |
| Scrub | 9118768772 Sand Paper Rubbing 2 | Pro Sound Effects | 1.2 s | on the spill | 0.4 |
| Pour | 9118770347 Sand Pour Falling On Cement 8 | Pro Sound Effects | 2.5 s | on the spill | 0.45 |
| Dustpan collect | 9116900331 Metal Top Hollow 1 | Pro Sound Effects | 4.1 s (first 1.1 s) | on the pile | 0.45 |
| Trash pickup | 9120258581 Trash Movement 2 | Pro Sound Effects | 2.35 s | the carrier's root | 0.5 |
| Bin drop | 9120256662 Trash Can Kick Metal 8 | Pro Sound Effects | 1.8 s | the nearest bin | 0.4 |
| Outdoor bed | 9112777807 Farmland Presence 1 (wind, distant traffic, insects) | Pro Sound Effects | 36 s loop | SoundService, crossfaded | 0.05 in / 0.40 out |
| Interior bed | 9118747549 (existing teammate sound) | Pro Sound Effects | 36 s loop | SoundService | 0.28 in / 0.06 out |
| Insects (existing) | 1837169889 Bug Night | (teammate) | 87 s, now looped | SoundService | 0.03 in / 0.22 out |
| Fluorescent hum | 136271631723876 Fluorescent Light Hum | TheAngelMake (community upload) | 1.3 s loop | ceiling, roll-off 10–48 | 0.1 |
| Compressor / machine | 9112838931 Oil Refinery Ambience 2 | Pro Sound Effects | 53.5 s loop | by the air compressor, 4–30 | 0.12 |
| Distant traffic | 9112784654 Freeway Traffic 1 | Pro Sound Effects | 56 s loop | road at x −45, 30–230 | 0.22 |

- The two community uploads (broom sweep, fluorescent hum) load for the owner's account in Studio. Whether they
  play for every player in a live server is **not verified**. If either is silent live, swap in
  `CleaningSounds.SweepAlt` or another clip.
- Not found as free licensed sounds: tyre roll, brake, parking-brake. The earlier audio pass also found only hard
  skids. Nothing was added for those.

## 5. Audit of what already existed

- **Vehicle audio** (`VehicleAudioController`):
  - Code path checked: start clip → idle loop → stop clip, speed pitch 1→1.5, volume 0.7→1.25, roll-off 12–160,
    one Heartbeat only while an engine runs, cleanup on removal.
  - `EngineSound` 9113001368 (22.6 s) and the start/stop clips load.
  - Kept as is; only assigned to the Vehicles SoundGroup. **Not heard by ear.**
- **Player footsteps**: Roblox's default `RbxCharacterSounds` is present and every character's root has the
  `Running` sound (`action_footsteps_plastic`). It handles cadence, seated, airborne and dead. No second system was
  added.
  - Per-surface footsteps (concrete, asphalt, metal, grass) are **not implemented**: they would mean replacing
    `RbxCharacterSounds`.
- **NPC footsteps**: retail shoppers had them; service customers and staff now have them too.
- **Bin prompt priority**: already fixed on 2026-12-02 (`HorrorController.focusTrash`). Cleaning trash uses the same
  `CarryingTrash` attribute, so it gets the same fix.

## 6. Horror tie-in

- After a sweep is paid, there is a 12 % chance (`ECHO_CHANCE`), if `HorrorService.Ready(player)` allows it, that
  this player alone hears two broom strokes at the spot 5–11 s later.
- No other new horror system was added. Scares still go through HorrorService and its gap.
- The OilLeak anomaly is untouched:
  - Its puddle is a different template (`AnomalyTemplates.OilPuddle`), spawned under the car by HorrorService.
  - Ordinary spills only spawn on the maintenance spots, so cleaning can't remove or bypass the evidence.

## 7. Tests (solo Studio Play)

Done and passing:

- Took the broom: tool in hand, dustpan in the left hand, the rack slot emptied, the prompt read Put back.
- Swapped to the oil kit at the rack: the broom went back to its slot, the dustpan was removed.
- Sweep with real mouse drags: 6 strokes; then A/D for the rest; the stage became Dustpan and sweep mode closed;
  the dustpan collect paid +$5 once and removed the pile.
- Loose trash while holding the broom: the broom was stowed in the backpack, the item was carried, thrown out at the
  existing bin for +$4, and the broom came back to the hand.
- Oil spill:
  - Pour by holding the mouse: the absorbent layer appeared.
  - Scrub by dragging: the oil faded and the absorbent darkened.
  - Bag it up, then the bin: +$10; the spill and cone were removed and the kit came back to the hand.
- Anti-exploit (strokes fired straight at the remote):
  - 10 strokes from 16 studs (a real move): 0 counted.
  - 6 same-direction strokes: 1 counted.
  - 20 alternating strokes with no delay: 1 counted.
  - Strokes/pours on finished task ids: no money.
- Death mid-task:
  - After respawn, the broom was back on the rack, the task was Available with its progress kept, and the player's
    attributes were cleared.
  - Release on `Died` itself was added afterwards; that path is **not re-tested**.
- The director auto-spawned trash tasks on its own and expired untouched ones after 15 min.
- CLEAN objective: with the shop open and nothing waiting, it showed CLEAN with one highlight on the nearest mess.
- Ambience (volumes read back, not heard by ear):
  - Inside: rumble 0.28, outdoor bed 0.05, insects 0.03. Outside: 0.06 / 0.40 / 0.22. Crossfade 2.5 s.
  - Emitters playing.
  - A Bin scare ducked the Ambience group to 0.25, and it came back to 1.0 over ~2.5 s.
- Screenshots checked: the broom held as a push broom; the sweep camera and stance with the broom head on the pile;
  the rack.

**Not tested:**

- Two players: two people on one task (the claim and Busy notice), the payout going to one player, other players
  seeing the broom swing and hearing strokes. **This needs the multi-client test before publishing.**
- A natural full shift with tasks spawning between real customers.
- Phone and touch drags; gamepad stick strokes.
- NPC footsteps on a real walking customer or staff member. The code is the same as the retail shoppers', but it
  was not watched in Play.
- The echo scare firing.
- Every sound by ear, and the community uploads in a live server.
- The `Died` release path, which was added after the death test.

## 8. Known issues and limits

- There is no sweeping arm animation. The arm uses Roblox's default tool-hold pose and the broom itself swings side
  to side. A real two-hand sweep animation would need an uploaded animation.
- Exclusivity: one E prompt is shown at a time. The rack and spot BackC were too close, so BackC was moved to
  (−128.5, 109). A mess right next to a car prompt could still compete with it.
- Cleanliness value / appeal effect: **not implemented** (optional in the brief; it would interact with
  DecorationService Appeal).
- Volume sliders in the pause menu: not built. The sliders in the lobby Settings do work in a shift since 2026-12-24, see "Volume settings" below.

## Volume settings (2026-12-24, Pandu + Claude)

The lobby saves three volumes. The server sets them as player attributes (`Setting_MusicVolume`, `Setting_SfxVolume`, `Setting_UiVolume`), and
`ShopClient.SoundMix` writes them to three parent SoundGroups. The pairs are in `ReplicatedStorage.Shop.SoundMixConfig`.

| Group in `SoundService` | Lobby slider | What is in it |
| --- | --- | --- |
| `AmbienceBus` | Ambience | `Ambience` group, office radio, guest songs |
| `EffectsBus` | Sound Effects | `Vehicles`, `Footsteps`, `Cleaning`, `Mechanical`, `Horror`, `Slam`, plus repair, scanner and anomaly sounds |
| `InterfaceBus` | Interface & Scenes | paper, menu, buy, cash and camera switch sounds |

- **Only `SoundMix` writes the volume of the three `...Bus` groups.** Scares turn down the groups below them (`Ambience`, `Mechanical`), so the two never clash.
- **Find a group with `SoundMix.Group("Horror")`.** `SoundService:FindFirstChild("Horror")` returns nil now, the groups are one level deeper.
- **Every new sound needs a SoundGroup**, or the sliders don't reach it.
- **Don't use `SoundService:PlayLocalSound`.** Creators report that it ignores SoundGroups. Use `SoundMix.PlayLocal(template)`.

## Broom held steady while walking (2026-12-15, Pandu + Claude)

- **Bug (Aizu, "holding the broom"):**
  - Standing still, the broom head sat on the floor.
  - Walking, the walk animation swung the right arm, and the broom swung with the hand. Its head went down to
    y -1.11, about 1.1 studs into the floor, and 1.4 studs sideways.
  - In first person it looked like a stick poking out of the floor.
- **Fix:**
  - When the broom is equipped, `MaintenanceService.holdBroom` waits up to 2 s for the tool's `RightGrip` weld.
  - It then sets `Part0` to the `HumanoidRootPart` and `C0` to `MaintenanceConfig.BROOM_HOLD.OFFSET`. That offset
    is the idle pose (hand × `RightGrip.C0`) measured relative to the root.
  - The arm still animates, but the broom no longer follows it.
  - The sweep swing (`CleaningController.swing` tweens `Tool.Grip`, which drives `C1`) still works.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-15_BeforeBroomHold` (MaintenanceService, MaintenanceConfig).
- **Tested (solo Play):**
  - The first equip from the rack, an unequip and re-equip from the server, and a re-equip from the client all
    attach to the root.
  - Walking forward and strafing: head y 0.26–0.27, side drift at most 0.46. Before the fix: -1.11..0.28, drift 1.42.
  - A Grip swing moves the head 0.69 studs and returns exactly.
  - No errors.
- **Not tested:**
  - other players watching a sweeper;
  - avatars of very different size (the offset was measured on a 1.04-scale avatar);
  - jumping and climbing stairs with the broom.

## Per-floor player footsteps (2026-12-15, Pandu + Claude)

- **Request (Aizu):** "replace footsteps". Roblox's default `Running` loop (`action_footsteps_plastic`) sounded the
  same on every floor.
- **Sounds:** `ReplicatedStorage.Shop.FootstepSounds`, three folders of Sound templates in the Footsteps SoundGroup
  (roll-off 6–45).
  - `Concrete` ×5, volume 0.55.
  - `Metal` ×4, volume 0.3.
  - `Grass` ×4, volume 0.5.
  - All from Kenney "Impact Sounds" (CC0). Ids are in CREDITS.md and the asset report.
- **Config:** `ReplicatedStorage.Shop.FootstepConfig`.
  - `MATERIALS` maps each floor material to a surface and a pitch. Asphalt plays concrete at 0.88; CorrodedMetal
    and DiamondPlate play metal; Ground and Mud play grass.
  - Any other material uses `DEFAULT_SURFACE` (Concrete).
  - Other tunables: `STRIDE` 4.6 studs per step, `MIN_SPEED` 1.5, pitch jitter ±7 %, volume jitter up to −12 %,
    and a landing step after falling faster than 18.
- **Client:** `ShopClient.FootstepController`, started from `ShopClient`.
  - It tracks every player's character, including other players.
  - It clones the templates into the root, and mutes that root's default `Running` sound (and keeps it at 0).
  - One Heartbeat, connected only while a character is tracked, counts the horizontal distance walked on the
    ground and plays a random, non-repeating sound for the floor under the feet every `STRIDE`.
  - Everything is removed on `CharacterRemoving`.
  - NPC footsteps are unchanged.
- **Backup:** `ServerStorage.ScriptBackups.2026-12-15_BeforeFootsteps` (ShopClient). FootstepController,
  FootstepConfig and FootstepSounds are new.
- **Tested (solo Play):**
  - All 13 sounds load, and the default `Running` volume stays 0.
  - Walking on concrete: one step every 0.27–0.28 s at walk speed 16.6. Stepping stops at once when you stop.
  - Asphalt plays concrete at 0.86–0.93 pitch, and grass terrain plays grass.
  - A temporary DiamondPlate pad and the metal kerb rails play metal.
  - Respawn: one `FootstepSounds` folder on the new root, `Running` still muted.
  - No new errors.
- **Not tested:**
  - Heard by ear: the choice and the volumes are by file name and level only.
  - Two players (another player's steps).
  - Phone.
  - Jumping (jump is off in this game), so the landing step is unexercised.
