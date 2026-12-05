# Asset Security Report: cleaning equipment and audio

Gameplay place 82609083848662. Re-inspected 2026-12-03 (Aizu + Claude) under the Jothem Studio third-party asset
security gate (the full rules are in [CLAUDE.md](CLAUDE.md)).

## Method

- Every candidate was inserted into `ServerStorage.AssetReview.Cleaning`. Scripts in ServerStorage never run.
- For each candidate, and for each production copy in `ServerStorage.CleaningAssets` and
  `Workspace.ShopSetup.CleaningRack`, a recursive walk of every descendant recorded:
  - the class counts;
  - every `LuaSourceContainer` (Script, LocalScript, ModuleScript), with its full path, whether its `Source` can
    be read, and its `LinkedSource`;
  - `PackageLink` instances;
  - `StringValue` / `ObjectValue` contents;
  - string attributes;
  - every external content reference (mesh, texture, decal, SurfaceAppearance maps).
- Readable script sources were searched statically for `require`, `loadstring`, `getfenv`, `setfenv`,
  `HttpService`, `GetAsync`/`PostAsync`/`RequestAsync`, `InsertService`, `MarketplaceService`, `TeleportService`,
  `DataStore`, `string.char`, `\x` escapes, `game:GetObjects` and `LinkedSource`. **No third-party code was run.**
- The Studio insert tool's own script flag ("sandboxed" on insert) was also recorded. When it disagrees with what
  the walk found, the asset is treated as not fully inspected.
- No-keyword-found is never taken as proof of safety. The term "guaranteed safe" is not used.

## Production assets (in use)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Push Broom (MeshPart) | [11446379589](https://create.roblox.com/store/asset/11446379589) | glli | 1 (+model) | 0 / 0 / 0 | none | mesh 11446379503, texture 11446379539; no PackageLink | see below | **APPROVED FOR TESTING** |
| Dustpan | [111680843](https://create.roblox.com/store/asset/111680843) | Section2B | 19 | 0 / 0 / 0 | none | none (Parts + CylinderMesh); no PackageLink | see below | **APPROVED FOR TESTING** |
| Crumpled Paper | [8769884136](https://create.roblox.com/store/asset/8769884136) | Peejeeweej | 1 | 0 / 0 / 0 | none | mesh 8769097839, texture 7039414863; no PackageLink | see below | **APPROVED FOR TESTING** |
| Motor Oil Cans (one can used) | [10494007452](https://create.roblox.com/store/asset/10494007452) | logoffkid | 15 | 0 / 0 / 0 | none | meshes 1133663692, 2506689303; decal 4978644650; no PackageLink | see below | **APPROVED FOR TESTING** |
| Iridescent Oil Puddles (one decal used) | [16160820536](https://create.roblox.com/store/asset/16160820536) | Paradigm Games | 17 | 0 / 0 / 0 | none | 8 decals 16160421903…16160807984 (only 16160482371 used); no PackageLink | see below | **APPROVED FOR TESTING** |
| Cement Bag (absorbent sack) | [444599361](https://create.roblox.com/store/asset/444599361) | Krown0s | 2 | 0 / 0 / 0 | none | mesh 435153911, decal 444598975; no PackageLink | see below | **APPROVED FOR TESTING** |
| Low-Poly Traffic Cone | [13766464029](https://create.roblox.com/store/asset/13766464029) | TheFakeNitro | 4 (a Camera removed in our copy) | 0 / 0 / 0 | none | meshes 13766423421, 13766423277; no PackageLink | see below | **APPROVED FOR TESTING** |

- **Our production copies:** `CleaningAssets.Broom`, `Dustpan`, `OilKit`, `Paper`, `OilCan`, `Debris`,
  `WorkshopOilSpill` and `Cone`, plus `Workspace.ShopSetup.CleaningRack`.
  - Walked again: 0 scripts of any class, no PackageLink, no value objects, no suspicious attributes.
  - Everything they hold (Tool, Attachment, WeldConstraint, ProximityPrompt, ParticleEmitter, and the debris base
    and bolt Parts) was made by us.
  - All behaviour is in our own reviewed scripts: `MaintenanceService` and `CleaningController`.
- **"Approved for testing" means** the static inspection is complete, the asset fits the game (scale, collision off,
  muted look), and it has been used in solo Studio Play. It still needs the multiplayer test before publishing.

## Rejected (removed from the place)

| Asset | ID | Creator | Finding | Decision |
|---|---|---|---|---|
| Stylized Push Broom | 117766724597218 | cube3D | 3 ModuleScripts (readable): `…Stylized Push Broom.PrimitiveGen.DSL`, `.Runtime`, `.Generator`. Runtime and Generator call `require`. Executable third-party code. | **REJECTED — suspicious or executable third-party content found** |
| Cement Bag | 109979031971092 | misterandrei_1 | 1 Script `…Model.Credits` (readable, 30 chars, a text credit). An executable class all the same. | **REJECTED — suspicious or executable third-party content found** |
| Broom | 133913041096885 | monstredeleon | The insert tool flagged scripts; the walk found 0. The mismatch can't be explained. | **REJECTED — incomplete security inspection** |
| Broom-Dustpan | 5020588735 | Kaoklongzoza | Same mismatch (also 506 parts and 760 welds). | **REJECTED — incomplete security inspection** |
| Bucket | 90317123492081 | Solvyra | Same mismatch (75 primitive parts). | **REJECTED — incomplete security inspection** |

All five were deleted from `ServerStorage.AssetReview.Cleaning` on 2026-12-03. A place-wide check of every copy
these inserts made found **0 scripts left**.

## Static but not used (kept in the review folder)

All of these were walked: 0 scripts, no PackageLink. Each is classed **STATIC ASSET** and is not integrated.

| Asset | ID | Creator | Why it isn't used |
|---|---|---|---|
| Straw Broom | 12989682013 | Melliowse | Cartoon style. Has a `Credits` StringValue holding a sketchfab URL, which is not code. |
| broom and dustpan | 166523010 | Vincenzina | Toy look |
| Oil Can | 14497673630 | Tails_2019 | Too big (5-stud drum) |
| Cement Bag | 136725500094220 | Wish Game | Re-upload of 444599361 |
| Janitor's Broom | 580859456 | N7_Marshall | Spare |
| Crumpled Paper | 14552697109 | SirViltree | Spare |

## Inspection limits

- **What was inspected:** the copy inserted into this place. Assets without a PackageLink are frozen copies, so a
  later change by the creator does not reach the game.
- **Not inspectable:** mesh and image content is binary. It cannot hold Luau, but its pixels and geometry were
  checked only by eye in screenshots.
- **Not available through the MCP:** the Creator Store's version history and any hidden capabilities settings.
- **A rule broken earlier, now fixed:** during the first build, Play tests ran while the five rejected candidates
  were still in `ServerStorage.AssetReview`. ServerStorage scripts do not run and nothing required them. Under the
  new rule, Play must not run while assets are under review, so they have now been removed.

## Audio assets

Audio cannot contain scripts.

- **Identity:** the ID, name and creator come from the Creator Store search results.
- **Availability:** each loads in Studio (`IsLoaded`, `TimeLength`).
- **Playback permission in a live server:** cannot be confirmed through the MCP.
  - The Pro Sound Effects and APM clips are Roblox-licensed.
  - The two community uploads are **unverified for live playback**.

| Sound | ID | Creator | Loads in Studio | Live permission |
|---|---|---|---|---|
| Sweep stroke | 93860596430492 | MrDoombringer_007n7 | yes (2.3 s) | **unverified** (community upload) |
| Fluorescent hum | 136271631723876 | TheAngelMake | yes (1.3 s) | **unverified** (community upload) |
| Scrub / SweepAlt | 9118768772 / 9118768776 | Pro Sound Effects | yes | licensed library |
| Pour | 9118770347 | Pro Sound Effects | yes | licensed library |
| Dustpan collect | 9116900331 | Pro Sound Effects | yes | licensed library |
| Trash pickup | 9120258581 | Pro Sound Effects | yes | licensed library |
| Bin drop | 9120256662 | Pro Sound Effects | yes | licensed library |
| Outdoor bed | 9112777807 | Pro Sound Effects | yes | licensed library |
| Compressor / machine | 9112838931 | Pro Sound Effects | yes | licensed library |
| Distant traffic | 9112784654 | Pro Sound Effects | yes | licensed library |

## Lobby UI and supply counter audio (2026-12-05, Aizu + Claude)

Audio only, so there are no scripts. Each clip was created as a `Sound` by ID through the MCP (no Toolbox model
was inserted). Each loaded in Studio (`ContentProvider:PreloadAsync` success, `TimeLength` read). Regions were
measured with an `AudioAnalyzer`. Live playback permission cannot be checked through the MCP.

| Sound (Lobby) | ID | Name / creator | Loads | Live permission |
|---|---|---|---|---|
| `UISounds.Hover`, `.Type` | 9120300134 | Typewriter Key 2 / Pro Sound Effects | yes (0.54 s) | licensed library |
| `UISounds.Click` | 9120300066 | Typewriter Key 1 / Pro Sound Effects | yes (0.99 s) | licensed library |
| `UISounds.Open` | 9113840096 | Cloth Whooshes Pass Bys 3 / Pro Sound Effects | yes (2.41 s) | licensed library |
| `UISounds.Whoosh` | 9113840530 | Cloth Whooshes Pass Bys 1 / Pro Sound Effects | yes (2.20 s) | licensed library |
| `UISounds.Deny` | 9120490110 | Wall Switch Clicking Thunks 4 / Pro Sound Effects | yes (0.43 s) | licensed library |
| `UISounds.Buy` | 9113728049 | Cash Register 2 / Pro Sound Effects | yes (1.72 s) | licensed library |
| `UISounds.Coins` | 9117246569 | Pay Phone Dropping Quarters 5 / Pro Sound Effects | yes (1.66 s) | licensed library |
| `UISounds.Take` | 9113562640 | Box Grab Department Store Type 8 / Pro Sound Effects | yes (0.49 s) | licensed library |
| `UISounds.Tick` | 9116785204 | Metal Ratchet Small Ratchet Clicks 13 / Pro Sound Effects | yes (0.77 s) | licensed library |
| `UISounds.Reveal` | 9114773735 | Hands Table 1 / Pro Sound Effects | yes (1.11 s) | licensed library |
| `UISounds.RevealRare`, `Shutter.SlamSound` | 9120256662 | Trash Can Kick Metal 8 / Pro Sound Effects | yes (1.77 s) | licensed library |
| `Shutter.OpenSound` | 117109460511300 | Garage Door Opening 3 / Zelgraz (verified creator filter) | yes (4.44 s) | **unverified** (community upload) |
| `Shutter.CloseSound` | 98761099805810 | Garage Door Opening 2 / Zelgraz (verified creator filter) | yes (4.39 s) | **unverified** (community upload) |

- The two garage-door clips are the only community uploads. If they are silent on a live server, swap them for Pro
  Sound Effects "Boxcar Door" 9113561317 (loads, 7.15 s, roll from 1.9 s).

## Trash bag (2026-12-03, Syu + Claude)

Same method as above. Candidates were inserted into `ServerStorage.AssetReview.TrashBag`, and no Play ran while they
were there.

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| Garbage Bag | [107197703837401](https://create.roblox.com/store/asset/107197703837401) | DD8083101316 | 3 (Model, Model, 1 MeshPart) | 0 / 0 / 0 | none | mesh 76710641728831, no texture; no PackageLink, no values, no attributes. The insert tool did not flag scripts. | **APPROVED FOR TESTING** |
| Trash Bag Garbage Rubbish Litter Bin Waste City | [110079984141350](https://create.roblox.com/store/asset/110079984141350) | Content Deleted - 158552482 | 411 | 1 Script / 1 LocalScript / 0 | `Trash bag.GarbageBagWhite.Runtime` (Script, 5634 chars); `…Runtime.RuntimeInput.RuntimeInputContext.MovementElevateAction.InputBinding.ScreenBuilder` (LocalScript, 35631 chars) | 1 RemoteFunction `InputBindingPlatform`, 1 Sound 112503411915717, a full ScreenGui (56 Frames, 6 TextButtons, 1 TextBox) | **REJECTED — suspicious or executable third-party content found** |
| Garbage Bag | [9415763448](https://create.roblox.com/store/asset/9415763448) | holymolyjeansrich | 2 (UnionOperation + Weld) | 0 / 0 / 0 found | none found | none found | **REJECTED — incomplete security inspection** |

- **110079984141350:** its store listing says "No scripts". It hides a Script that only runs in Studio
  (`if RunService:IsStudio() then task.wait(1 + math.random() * 2) else return end`). That Script drives a LocalScript
  that builds an overlay "procedure page and code sample" window with a text box. This is the shape of a lure aimed
  at developers. Read statically only, never run. Deleted.
- **9415763448:** the insert tool reported it sandboxed scripts, but the walk found none. The mismatch can't be
  explained, so it is treated as not fully inspected. Deleted.
- **Production copy:** `ServerStorage.TrashBag`.
  - It is made only of the approved mesh, renamed `Bag` and recoloured 2B2B29.
  - The store mesh's own `PivotOffset` was reset, so the bag rests on the floor.
  - Our own `Grip` and `PickPrompt` attachments sit on it, and the source is recorded as attribute
    `SourceAssetId`.
  - Walked again: 0 scripts.
  - The old primitive bag is in `ServerStorage.ScriptBackups.2026-12-03_BeforeBagModel`.
- **Cleanup check:** after deleting `AssetReview.TrashBag`, a place-wide search found no copy of `Runtime`,
  `ScreenBuilder`, `InputBindingPlatform` or `GarbageBagWhite`.
