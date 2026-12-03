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
