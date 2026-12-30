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
| Prank scream (`PrankScream`) | 9043346594 | APMOfficial | yes | licensed library |
| Prank hit (`PrankHit`, no longer layered on Prank) | 9041752524 | APMOfficial | yes | licensed library |
| Scare sting (`Sting`, `PrankSting`) | 1837950656 | Roblox library | yes | licensed library |
| Scare boom (`Boom`, low hit on every jumpscare) | 9125484367 | Pro Sound Effects ("Deep Hits Big Reverberant Booms Rumbling Tail 2") | yes (4.4 s) | licensed library |

- `Boom` (2026-12-09, Syu + Claude) was inserted into `ServerStorage.AssetReview` first: 0 descendants, a plain
  Sound, `PreloadAsync` status Success. It was then moved to `ReplicatedStorage.Shop.HorrorSounds.Boom`
  (SoundGroup `Horror`, Volume 0.9).

## Night Owl sports car (2026-12-24, Pandu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| SLK55 | [85429185513685](https://create.roblox.com/store/asset/85429185513685) | Jothem Studio (our own group, 225192202) | 68 MeshParts in Models | 0 / 0 / 0 | none | meshes only; no textures, PackageLinks, remotes, value objects or attributes | mesh content checked by eye only | **STATIC ASSET** |

- Inspected in `ServerStorage.AssetReview` in both places before any Play test, then deleted there.
- Our copy is `ServerStorage.NightOwlCar`: engine meshes removed, our own colours, plates, lights and hub caps added. Walked again: 0 scripts.

## Lobby UI smoke and scuff images (2026-12-15, Aizu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Transparent Smoke Texture (Decal) | [82905265171097](https://create.roblox.com/store/asset/82905265171097) | AverageRobloxDev2 | 0 (the Decal) | 0 / 0 / 0 | none | image 77913340854192; no PackageLink, no attributes, no values | image only looked at in Studio | **STATIC ASSET** |
| png-klev-club-p-tekstura-potertosti-png-3 (Decal, scuffs) | [129061109989998](https://create.roblox.com/store/asset/129061109989998) | KrampusDemo30 | 0 (the Decal) | 0 / 0 / 0 | none | image 128917415075592; no PackageLink, no attributes, no values | image only looked at in Studio | **STATIC ASSET** |
| Cloud2 (Decal) | [18867803115](https://create.roblox.com/store/asset/18867803115) | C3N0 | 0 | 0 / 0 / 0 | none | image 18867803065 | not used: opaque image, no alpha | **STATIC ASSET** |
| scratches on surface (Decal) | [16054234783](https://create.roblox.com/store/asset/16054234783) | totaroki1010 | 0 | 0 / 0 / 0 | none | image 16054234737 | not used: opaque image, no alpha | **STATIC ASSET** |

- Inserted into `ServerStorage.AssetReview.UiTextures`, walked, no Play during the review. Image ids read from
  `game:GetObjects` on the decal (not guessed); all four load (`PreloadAsync` Success).
- Only the smoke image is in use, on our own ImageLabels `SmokeLow` / `SmokeHigh` in `StarterGui.DailyScreen` and
  `StarterGui.SettingsScreen`. The scuff image was used in Lobby v478 and removed in v479 (owner preferred no
  scratches); nothing references it now. All four review copies were deleted.

## Footstep audio (2026-12-15, Pandu + Claude)

- **Toolbox search first.** "footstep concrete / metal / grass" in the Creator Store returned community uploads
  ripped from other games: Half-Life 2, CS:GO, SCP: Containment Breach, Gorilla Tag, Day of Defeat, Minecraft and
  Mini World. All were **REJECTED — suspicious or executable third-party content found** (unclear rights). None
  was inserted.
- **No licensed alternative.** The licensed libraries (ProSoundEffects, APMOfficial, Roblox) have no human
  footsteps on concrete, asphalt or metal, only creatures, robots and music.
- **What we used instead:** our own uploads of Kenney "Impact Sounds" (CC0), downloaded from kenney.nl with the
  owner's OK.
  - 13 `.ogg` files, uploaded through Open Cloud to group 225192202.
  - Audio files only, so there are no scripts or instances to inspect. All are moderation Approved and all load
    in Play (13/13 `IsLoaded`).
  - Asset ids are in CREDITS.md, "Player footsteps".
  - **Decision: STATIC ASSET.**

## Scare cue audio (2026-12-15, Pandu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Apartment Bumps 1 (SFX), 3.4 s | [9113134439](https://create.roblox.com/store/asset/9113134439) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId only | inserted as a bare Sound into ServerStorage, then moved | **STATIC ASSET** |
| Metal Drum Drag 5 (SFX), 4.2 s | [9116624884](https://create.roblox.com/store/asset/9116624884) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId only | same as above | **STATIC ASSET** |

- Both load (`ContentProvider` Success).
- They live in `ReplicatedStorage.Shop.HorrorCues` as `BoxKnock` and `BinRattle`.
- `GenSputter` there reuses the generator's existing FailSound id (114199296929959). That is not a new asset.

## Driver horn audio (2026-12-15, Pandu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Ferrari 308 Car Honking Dual Air Horns 2 (SFX), 1.2 s | [9114402205](https://create.roblox.com/store/asset/9114402205) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId rbxassetid://9114402205 only | it was inserted straight into `ServerStorage.CustomerTemplates` as a bare Sound, not into `AssetReview` | **STATIC ASSET** |

- It loads (`ContentProvider` status Success, TimeLength 1.23 s).
- It is used as `ServerStorage.CustomerTemplates.DriverHorn` (Volume 0.8, roll-off 12–140), cloned by
  `CustomerService.honk`.

## Lockdown siren audio (2026-12-30, Aizu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Air Raid Siren Old Fashioned 1 (SFX), 29.6 s | [9113073742](https://create.roblox.com/store/asset/9113073742) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId rbxassetid://9113073742 only | the ID was set on our own Sound, nothing was inserted, so not through `AssetReview` | **STATIC ASSET** |

- It loads (`IsLoaded` true, TimeLength 29.57 s) and plays in Studio. The first second is almost silent, so it starts at 1 s (attribute `From`).
- Used as `Workspace.ShopSetup.Office.LockdownLever.Box.Siren` (Volume 0.9, roll-off 24-420).

## Scratch decal (2026-12-14, Pandu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Scratches 3 (Decal) | [7540518319](https://create.roblox.com/store/asset/7540518319) | ropeccool | 1 (the Decal) | 0 / 0 / 0 | none | texture image 7540518297; no PackageLink, no attributes | the image itself was only looked at in Studio | **STATIC ASSET** |

- It was inserted into `ServerStorage.AssetReview` and walked. It held one Decal and nothing else.
- Only the image id 7540518297 is used, on our own `ServerStorage.RepairTemplates.ScratchPatch`.
- The review copy was deleted.

## Gacha counter audio (2026-12-10, Aizu + Claude)

- Audio only, no models: nothing was inserted.
- Each ID was set on a plain `Sound` in `SoundService.UISounds`.
- Each clip was checked in Edit with `ContentProvider:PreloadAsync`: status Success, `IsLoaded` true.
- All are from licensed libraries. Live playback permission can't be confirmed through the MCP.
- Decision: **STATIC ASSET** (audio).

| Sound | ID | Creator | Length |
|---|---|---|---|
| `GachaFlick` (Tuning Fork 5) | 9120288724 | Pro Sound Effects | 1.24 s |
| `GachaToss` (Wood Swish Ruler Whoosh 17) | 9126283592 | Pro Sound Effects | 0.66 s |
| `GachaLand` (Coin Throws 4) | 9113849910 | Pro Sound Effects | 1.08 s |
| `GachaBuild` (REVERSE HARD STOP-Metal Build 02) | 1837834352 | APMOfficial | 4.00 s |
| `GachaReveal` (Sting Striking Metal Spoke 1) | 9126007075 | Pro Sound Effects | 2.67 s |
| `GachaRevealRare` (Sting Striking Metal Spoke 5) | 9126007790 | Pro Sound Effects | 2.98 s |
| `GachaRevealBoom` (Deep Hits Big Reverberant Boom 2) | 9125484367 | Pro Sound Effects | 4.44 s |

Community re-uploads of sounds from other games (for example "Limbus Company coin flip" and "ULTRAKILL coin flip")
came up in the search and were not used.

## Carried flashlight (2026-12-09, Syu + Claude)

Same method as above. Candidates were inserted into `ServerStorage.AssetReview.Flashlight`; no Play ran until the
folder was deleted.

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| PBR flashlight | [15056418026](https://create.roblox.com/store/asset/15056418026) | portalj123 | 4 (2 MeshPart, SurfaceAppearance, WeldConstraint) | 0 / 0 / 0 | none | meshes 15056360212, 15056360341; SurfaceAppearance maps 15056360115 / 15056359622 / 15056359190 / 15056359778; no PackageLink, no values, no attributes. Insert tool: not sandboxed (no scripts). | static walk only | **APPROVED FOR TESTING** |
| Flashlight Mesh | [116110979](https://create.roblox.com/store/asset/116110979) | SupermanBlast | 2 (Part, SpecialMesh) | 0 / 0 / 0 | none | mesh 115955313, texture 115984370 | low detail | **STATIC ASSET** (not used, deleted) |
| Realistic Flashlight | [516522664](https://create.roblox.com/store/asset/516522664) | tucann | 8 (Tool, Part, SpotLight, Sound, 2 LocalScript, 1 ModuleScript) | 0 / 2 / 1 | `Flashlight.LocalScript` (265 chars), `Flashlight.LocalScript` (6298 chars, calls `require`), `Flashlight.ScreenSpace` (ModuleScript) | insert tool sandboxed its scripts | scripts not run | **REJECTED — suspicious or executable third-party content found** |

- **Production copy:** `ReplicatedStorage.Shop.HandFlashlight`, built from the approved meshes only.
  - Scaled to 0.55, re-oriented so the lens points along the handle's +X, all parts massless with no
    collide/query/touch/shadow.
  - Our own `Grip` and `Muzzle` attachments, `Beam` SpotLight, `Spill` PointLight and `HandMount` RigidConstraint.
  - Walked again: 0 scripts.
- `AssetReview.Flashlight` (all three candidates) deleted after recording.

## Tycoon decor models (2026-12-09, Pandu + Claude)

Replaces the block-built decor in `ReplicatedStorage.Shop.DecorTemplates`. Gameplay place. Every candidate was
inserted only into `ServerStorage.AssetReview.Tycoon`, then walked descendant by descendant:
- counts by class;
- every script, with its path, length and `require`/`loadstring`/`HttpService`/`MarketplaceService`/`string.char` hits;
- `PackageLink`s;
- value objects and attributes;
- mesh, texture and SurfaceAppearance ids.

No third-party code was run. Any script, or any mismatch between the insert tool's "has scripts" flag and the walk,
rejected the asset.

**Play while under review:** other sessions held Studio in Play several times while candidates sat in the review
folder. Round 3 was walked read-only in the Play Server DataModel (same ServerStorage content). Scripts in
ServerStorage do not run, and no candidate was ever under Workspace or ReplicatedStorage.

| Asset | ID | Creator | Descendants | Scripts | Used for | Decision |
|---|---|---|---|---|---|---|
| Realistic Autoservice Props Pack | [130967743753364](https://create.roblox.com/store/asset/130967743753364) | NyrexBLX | 176 (103 MeshPart, 72 SurfaceAppearance, Model) | 0 | `ToolChest` (Toolchest parts), `IndustrialLight` (Work Light Stand + Led Work Light.003) | **STATIC ASSET** |
| Old Couch | [9639517553](https://create.roblox.com/store/asset/9639517553) | Yl5gg | 4 (MeshPart, 2 Seat, SurfaceAppearance) | 0 | `Sofa` | **STATIC ASSET** |
| Bunker light | [128240327263707](https://create.roblox.com/store/asset/128240327263707) | lemec_2509 | 3 (MeshPart, Part, SpotLight) | 0 | `WallLight` | **STATIC ASSET** |
| Realistic wooden crate | [8419520099](https://create.roblox.com/store/asset/8419520099) | TicTacimabigmac | 2 | 0 | `Crate` | **STATIC ASSET** |
| File Cabinets 3 (Mesh) | [4141567668](https://create.roblox.com/store/asset/4141567668) | bearduckmonkey | 1 | 0 | `Cabinet` | **STATIC ASSET** |
| Barrel Metal | [14452389275](https://create.roblox.com/store/asset/14452389275) | JSCHRISP | 2 | 0 | `OilDrum` | **STATIC ASSET** |
| Chinese Bamboo Flower Plant Pot | [86998905812806](https://create.roblox.com/store/asset/86998905812806) | staticleelee | 18 (7 MeshPart, 7 Model, 4 SurfaceAppearance; `RBX_AI_GENERATED` attributes) | 0 | `Plant` | **STATIC ASSET** |
| Trash can | [7492027100](https://create.roblox.com/store/asset/7492027100) | TacoMcRocco | 2 (Part + SpecialMesh) | 0 | `TrashBin` | **STATIC ASSET** |
| Old Retro CRT TV | [12156451086](https://create.roblox.com/store/asset/12156451086) | Dani's Productions | 13 (9 MeshPart, 3 SurfaceAppearance) | 0 | `CctvMonitor` | **STATIC ASSET** |
| Painting | [12495678950](https://create.roblox.com/store/asset/12495678950) | ITyopL | 9 (7 Part, Decal 3153100811) | 0 | `Painting` | **STATIC ASSET** |
| Desk lamp | [14124602261](https://create.roblox.com/store/asset/14124602261) | dynos6765 | 6 (MeshPart, Part, SpecialMesh, PointLight, Camera) | 0 | `DeskLamp` | **STATIC ASSET** |
| Industrial pendant ("Model") | [12868067874](https://create.roblox.com/store/asset/12868067874) | Crimson924 | 5 (3 MeshPart, SpotLight) | 0 | `CeilingLamp` | **STATIC ASSET** |
| Metal Shelf | [15036301289](https://create.roblox.com/store/asset/15036301289) | Thetijdmjd | 2 | 0 | `StorageShelf` | **STATIC ASSET** |
| Metal Table | [12470604445](https://create.roblox.com/store/asset/12470604445) | xhauntedfr | 30 (25 Part, 5 Model) | 0 | `EquipmentTable`, `SmallTable` | **STATIC ASSET** |
| Office Desk | [6953148218](https://create.roblox.com/store/asset/6953148218) | Paradoxcited | 13 (12 Part) | 0 | `OfficeDesk` | **STATIC ASSET** |
| Plastic Chair | [18606560823](https://create.roblox.com/store/asset/18606560823) | vlokxn | 1 (MeshPart) | 0 | `WaitingChair` | **STATIC ASSET** |
| Rusted Metal Shelf | [14379014554](https://create.roblox.com/store/asset/14379014554) | zzz_1551 | 1 | 0 | not used, deleted | **STATIC ASSET** |
| Plastic Chair | 107536184269322 | Content Deleted - 158552482 | 410 | Script `Runtime`, LocalScript `ScreenBuilder` | none | **REJECTED — suspicious or executable third-party content found** (fake "Roblox Studio Recovery" GUI; attributes hold an `HttpService:GetAsync` + `require(tonumber(id))` command-bar lure) |
| Wet Floor Sign | 130408424592329 | Gearbyte4131 | 411 | same `Runtime` + `ScreenBuilder` pair | none | **REJECTED — suspicious or executable third-party content found** |
| Gun Locker | 72379164010280 | XxEmmaHunterxX202070 | 14 | Script `CoreSkyboxSystem` (calls `require`) | none | **REJECTED — suspicious or executable third-party content found** |
| Warehouse Shelf | 110606431019161 | AquaVenom6590 | 5 | Script `Constant`, ModuleScript `TextureConfiguration` (both `require`) | none | **REJECTED — suspicious or executable third-party content found** |
| CRT monitor | 89472673274552 | Pliksp0754 | 7 | Script `qPerfectionWeld`; attributes spell MarketplaceService / PromptPurchase | none | **REJECTED — suspicious or executable third-party content found** |
| Trash can | 105936122837346 | Gearsto6481 | 179 | Script `CoreValidation` (`require`) + 5 LocalScripts (`string.char`) | none | **REJECTED — suspicious or executable third-party content found** |
| Clock (Mesh) | 98915878816009 | XxMichael_StarryxX65 | 24 | 2 Scripts `PoseTexture`, 2 ModuleScripts `TextureConfiguration` (`require`) | none | **REJECTED — suspicious or executable third-party content found** |
| Potted Plant | 84077809042208 | EaglePixel202025 | 40 | Script `Constant`, ModuleScript `TextureConfiguration` (`require`) | none | **REJECTED — suspicious or executable third-party content found** |
| Folding Chair | 720605235 | JayRSwoosh | 9 | Script `Seat.OperationScript` (3017 chars) | none | **REJECTED — suspicious or executable third-party content found** |
| Pegboard | 124633148706136 | cube3D | 20 | ProceduralModel with ModuleScripts `DSL`, `Runtime`, `Generator` (`require`) | none | **REJECTED — suspicious or executable third-party content found** |
| Wall Clock | 116789605263815 | User727116306 | 15 | Script `Script` (893 chars) | none | **REJECTED — suspicious or executable third-party content found** |
| Picture | 12939886335 | Puppet_S3S | 5 | 0 found, insert tool flagged scripts | none | **REJECTED — incomplete security inspection** |
| Industrial Sconce M783 | 8397037141 | AliskaSelesneva | 9 | 0 found, flagged | none | **REJECTED — incomplete security inspection** |
| Office Desk | 367499679 | strangeweegee105 | 62 | 0 found, flagged | none | **REJECTED — incomplete security inspection** |
| Clock | 1458859072 | CanadianPancake613 | 8 | 0 found, flagged | none | **REJECTED — incomplete security inspection** |
| Wet Floor Sign | 16077627106 | SillyGoofyDumb | 19 | 0 found, flagged | none | **REJECTED — incomplete security inspection** |
| Table | 839550130 | ShortenedWire | 10 | 0 found, flagged | none | **REJECTED — incomplete security inspection** |

- The Autoservice pack failed in the insert tool ("loadCachedAssetAsync returned nil"). It was loaded with
  `game:GetObjects` into the review folder instead, so the insert tool's script flag is not available for it. The
  walk found 0 scripts.
- **Production copies:** only BaseParts went into the templates (with SurfaceAppearance, SpecialMesh and Decal
  children). Lights, Cameras, joints, Seats and every non-visual child were stripped. All parts are Anchored, with
  CanQuery/CanTouch off.
- The couch mesh carried two Seats as its own children. They were removed, so `Sofa` keeps only its own
  `CustomerSeatL/R`.
- Walked again after the swap: 0 scripts in `DecorTemplates`. A place-wide search found none of the rejected script
  names left.
- `AssetReview.Tycoon` (every candidate) was deleted after recording.
- Backup of the old templates: `ServerStorage.TemplateBackups.TycoonModelsBefore_2026-12-09`.
- Tested in Play after the review folder was deleted: all 18 swapped items were placed through the real
  `DecorAction` "Place" remote and spawned from the new templates. The candidates themselves never ran in Play.

## Lust Awakening audio and effects (2026-12-10, Aizu + Claude)

Nothing was inserted from the Toolbox. Nothing went into `AssetReview`.

| Asset | ID | Creator | Use | Decision |
|---|---|---|---|---|
| Whisper | 9126213995 | Pro Sound Effects (Roblox licensed library) | Was `Lust.Audio.Whisper` and `Audio.Breath`. **Removed from the Lobby the same day on the owner's request** (sound quality); copies are in `ServerStorage.ScriptBackups.2026-12-10_RemovedLustWhisper`. Still used in Gameplay `HorrorSounds.Whisper`. | **STATIC ASSET** (not in use in the Lobby) |
| Particle texture | `rbxasset://textures/particles/smoke_main.dds` | Roblox engine content | Mist, motes, trail core, chest pulse | **STATIC ASSET** |

- **Laugh: none added.**
  - Searched the Creator Store audio for a short female laugh or giggle, verified creators first.
  - The only licensed-library hit was Pro Sound Effects 9119957449, "Teen Laughter Interior Small Group" (a group,
    with stomping). It doesn't fit.
  - Every single-voice result was a user upload with unclear rights, several named after anime or game characters.
    None was inserted. The brief forbids unverified voice clips.
- **Effects are our own instances:** ParticleEmitters, a Trail and a PointLight built through MCP, with no external
  meshes or decals.

### Cinematic sound effects (added later the same day, Lobby v379)

The owner asked for sound effects. The rules for this set:
- No voices.
- Only Roblox's licensed libraries: creators `ProSoundEffects` (Pro Sound Effects) and `APMOfficial` (APM Music),
  found with the verified-creator filter.
- Every candidate was inserted only into `ServerStorage.AssetReview.LustAudio`, with no Play during review.
- Each one is a bare `Sound`: 0 descendants, 0 scripts, 0 attributes, no PackageLink.
- Each was preloaded in Edit: `IsLoaded = true` with the length below.
- Then each was moved to `ReplicatedStorage.ClassAwakeningAssets.Lust.Audio`, with a `Source` attribute, and the
  review folder was deleted.

| Sound (`Lust.Audio`) | ID | Name / creator | Length | Use | Decision |
|---|---|---|---|---|---|
| `Drone` | 9043358232 | AIR DRONE 02 / APMOfficial | 53.42 s | Looped bed under the whole scene, fades in and out | **STATIC ASSET** |
| `Open` | 1835336214 | Creep Next Door Dark Whoosh / APMOfficial | 6.24 s | As the screen goes black | **STATIC ASSET** |
| `Step` | 9125965053 | Snow Impact Big Hits Semi-Deep Stomping Jumping 1 / ProSoundEffects | 0.78 s | Each of Lust's footfalls (the floor is snow), soft and pitch-varied | **STATIC ASSET** |
| `Grab` | 9113837941 | Cloth Rustle 5 / ProSoundEffects | 2.75 s | At the hug | **STATIC ASSET** |
| `Beat` | 9125402735 | Boom Impact Deep Distant Thumping Hits Booming 1 / ProSoundEffects | 2.88 s | Heartbeat: a sped-up, cut lub-dub that quickens from the hug to the pulse | **STATIC ASSET** |
| `Wisp` | 9125647212 | Magic Whooshes Pass Bys Metallic Shimmering 12 / ProSoundEffects | 2.94 s | The purple trail flying into his chest | **STATIC ASSET** |
| `Pulse` | 9125404320 | Boom Impact Deep Distant Thumping Hits Booming 36 / ProSoundEffects | 2.96 s | The trail hitting his chest | **STATIC ASSET** |
| `Shimmer` | 9116418035 | Magic Tone Falling Shimmer Flanged 3 / ProSoundEffects | 3.29 s | Lust dissolving | **STATIC ASSET** |
| `Title` | 9125484367 | the game's existing `UISounds.GachaRevealBoom` (copy) | 4.44 s | Title card | already in use |

- **Rejected without insert:**
  - Every heartbeat and footstep result from community uploaders: unclear rights. Several are named after other
    games (Hyper Light Drifter, Minecraft's Warden, Mini World).
  - The heartbeat is built from a licensed boom instead.
- **Limits:**
  - The sounds have not been listened to; the choice is by library name and description.
  - Owners can change or moderate assets later.

### Gluttony food models (2026-12-15, burger in use)

For the owner's request to replace Gluttony's pouch gift with food. Free Creator Store models, inserted only into
`ServerStorage.AssetReview.GluttonyFood`, inspected recursively in Edit, no Play during review. Scripts were read as
text and never run.

| Candidate | ID / URL | Creator | Descendants | Scripts | Dependencies | Decision |
|---|---|---|---|---|---|---|
| Burger mesh | 10850988173, https://create.roblox.com/store/asset/10850988173 | Hexacade | 2: MeshPart, Weld (Part1 empty) | none | mesh 16646125, texture 16432575 (Roblox's classic burger mesh); no attributes, values or PackageLink | **STATIC ASSET** |
| Chicken Drumstick | 16201587672, https://create.roblox.com/store/asset/16201587672 | erwen2009 | 2: Model, MeshPart | none | mesh 16201587484, texture 16201587288; nothing else | **STATIC ASSET** |
| Sub Sandwich | 88893493861475, https://create.roblox.com/store/asset/88893493861475 | WoIverineF35 | 3: MeshPart, 2 Sound | none | mesh 606289140, texture 606289147; sounds 12544690 / 12517136 (not to be used) | **STATIC ASSET** |
| Cheese Burger | 299269617, https://create.roblox.com/store/asset/299269617 | CaptainZane01 | 79: Tool, Part, SpecialMesh, 73 Weld, 2 Sound, Script | 1 Script: `Cheezburger.SandwichScript` (readable, 907 chars) | a Tool that plays a sound and adds 1.6 health on use; no `require`, `loadstring` or HttpService | **REJECTED — suspicious or executable third-party content found** (executable script), deleted |
| Stylized Chicken Drumstick | 101693030838444, https://create.roblox.com/store/asset/101693030838444 | cube3D | 34: ProceduralModel, 2 MeshPart, 26 Part, Folder, GeneratedFolder, 3 ModuleScript | 3 ModuleScripts: `PrimitiveGen.DSL` (49,647 chars), `PrimitiveGen.Runtime`, `PrimitiveGen.Generator` | procedural generator code and colour attributes | **REJECTED — suspicious or executable third-party content found** (executable scripts), deleted |

The insert tool flagged scripts in the two rejected models (it set `Sandboxed` on them); the walk found the same scripts.
The owner picked the **burger**. Only its MeshPart was copied (no Weld, no tags) into
`ReplicatedStorage.ClassAwakeningAssets.Gluttony.Effects.Burger` (a Model, `Body` scaled to 0.73 × 0.49 × 0.77,
non-colliding, massless, a `Grip` attachment, `Source` attribute). The drumstick and the sub sandwich were deleted, and
so was the `AssetReview` folder.

**Limits:** the meshes and textures were looked at once in Edit (scaled copies in open air, deleted straight after).
Owners can change or moderate assets later.

### Sloth awakening sound effects (2026-12-15, Lobby v459)

Same rules as the other Sins: no voices, only `ProSoundEffects` library sounds, insert only into
`ServerStorage.AssetReview.SlothSnow`, no Play during review.

No library sound is described as a hand pressing into snow. Searches for snow crunch / press / compress / impact
returned mostly community uploads (rejected unseen by the library rule, none inserted) and a few `ProSoundEffects`
items. Two were inserted, each a bare `Sound`:

- 0 descendants, 0 scripts, 0 attributes, no PackageLink;
- only the insert tool's own tag, which was removed from the production copy.

Both were preloaded in Edit and reported `IsLoaded = true`.

| Candidate | ID | Name / creator | Length | Decision |
|---|---|---|---|---|
| `Snow` (used) | 9119310193 | Snowball Hit Nylon Jacket 5 (SFX) / ProSoundEffects, category Snow, "thuddy" | 1.20 s | **STATIC ASSET** |
| (not used) | 9118770616 | Sand Silt 1 (SFX) / ProSoundEffects, soft falling with clumps | 1.97 s | **STATIC ASSET**, not used, deleted from the place |

The used sound was copied to `ReplicatedStorage.ClassAwakeningAssets.Sloth.Audio.Snow` (volume 0.3, speed 0.85,
`Source` attribute, SoundGroup `Interface`). The review folder and the then-empty `AssetReview` folder were deleted.

Everything else in `Sloth.Audio` is a copy of an already gated sound: `Pad` (the ticking bass hum at speed 0.72),
`Glint` (Large Metal Triangle 6, speed 0.9), `Settle` (Cloth Flap 17, Gluttony's `Pat`), `Point` (Cloth Rustle 5),
`Dissolve` (Cloth Whooshes Soft, speed 0.8), `Wisp` (speed 0.85), `Beat`, `Pulse`, `Title`.

**Limits:** the sounds haven't been listened to; the choice is by library name and description. Owners can change or
moderate assets later.

**Effects** (`Sloth.Effects`): `ChestPulse`, `SlothMist` (from `EnvyPuff`), `SlothTrail` (from `EnvyTrail`) and
`Glint` (from Gluttony's), recoloured grey-blue and cool white; `BreathPuff` and `SnowPuff` are new emitters made in
Edit. All use only Roblox's built-in particle textures. No third-party content, 0 scripts.

### Envy awakening sound effects (2026-12-14, Lobby v443)

Same rules as the other Sins: no voices, only `ProSoundEffects` library sounds, insert only into
`ServerStorage.AssetReview.EnvyAudio`, no Play during review.

One new candidate, a bare `Sound`:

- 0 descendants, 0 scripts and 0 attributes;
- no PackageLink;
- only the insert tool's own tag, which was removed.

It was preloaded in Edit and reported `IsLoaded = true`. Then it was moved to
`ReplicatedStorage.ClassAwakeningAssets.Envy.Audio` with a `Source` attribute and SoundGroup `Interface`. The review
folder and the then-empty `AssetReview` folder were deleted.

| Sound (`Envy.Audio`) | ID | Name / creator | Length | Use | Decision |
|---|---|---|---|---|---|
| `Mask` | 9118760378 | Rust Crumbles 2 (SFX) / ProSoundEffects | 3.72 s | His cracked mask crumbling to dust (speed 1.1, volume 0.35, cut after 0.9 s) | **STATIC ASSET** |

Everything else is a copy of an already gated sound:

- `Pad`: the ticking bass hum, sped up to 1.08 for a thinner bed, volume 0.26;
- `Dissolve`: Gluttony's `Pack` (Cloth Whooshes Soft);
- `Rustle` (also the echo swish, played twice), `Step` (also the last foot tap), `Wisp`, `Beat`, `Pulse`, `Title`.

Not used: the other crumble results were glass, celery or bone cracks (too violent for this scene) and community uploads
named after other games. None was inserted.

**Limits:** the sound hasn't been listened to, and owners can change or moderate it later.

**Effects** (`Envy.Effects`): `ChestPulse`, `EnvyTrail` (from `PackTrail`), `EnvyPuff` and `MaskDust` (both from
`PackPuff`). They are copies of our own Gluttony templates, recoloured dark green 2E8A4C, pale green and the mask's
grey-white. They use only Roblox's built-in particle textures. No third-party content, 0 scripts.

### Gluttony awakening sound effects (2026-12-14, Lobby v431)

Same rules as the Lust, Wrath, Pride and Greed sets:

- No voices.
- Only `ProSoundEffects` library sounds.
- Each was inserted only into `ServerStorage.AssetReview.GluttonyAudio`, with no Play during review.

All four candidates were bare `Sound`s:

- 0 descendants, 0 scripts and 0 attributes;
- no PackageLink;
- only the insert tool's own tag, which was removed.

Each was preloaded in Edit and reported `IsLoaded = true` with the length below. Then each was moved to
`ReplicatedStorage.ClassAwakeningAssets.Gluttony.Audio` with a `Source` attribute and SoundGroup `Interface`, and the
review folder (and the then-empty `AssetReview` folder) was deleted.

| Sound (`Gluttony.Audio`) | ID | Name / creator | Length | Use | Decision |
|---|---|---|---|---|---|
| `Notice` | 9117415041 | Plastic Bag Jerk Quick Yank Papery 6 (SFX) / ProSoundEffects | 2.26 s | The snack lowered (cut after 0.5 s, volume 0.35) | **STATIC ASSET** |
| `Pat` | 9113819837 | Cloth Flap 17 (SFX) / ProSoundEffects | 0.62 s | Pats on the pack and the pouch (volume 0.45) | **STATIC ASSET** |
| `Clip` | 9113243990 | Bag Buckle Clip 2 (SFX) / ProSoundEffects | 3.05 s | Unclipping and clipping the pouch (cut after 0.35 / 0.7 s, volume 0.5) | **STATIC ASSET** |
| `Pack` | 9113842150 | Cloth Whooshes Soft Whooshing Pass Bys 1 (SFX) / ProSoundEffects | 3.18 s | Him and the pack dissolving (volume 0.45; until v431 it was him and the pack being pulled into the pouch) | **STATIC ASSET** |

These are copies of already gated sounds:

- `Pad`: Greed's pad (Pride's ticking bass hum), slowed to 0.8 and at volume 0.28.
- `Rustle`, `Step`, `Wisp`, `Beat`, `Pulse`, `Title` and `Glint`.

Not used:

- **A warm pad:** the only long library result was a choral tone, and choral counts as voices, so the brief's fallback
  (Greed's pad, slowed down) is used instead.
- **A candy wrapper:** the "wrapper" results were community uploads named after other games. None was inserted.

**Limits:** the sounds haven't been listened to, and owners can change or moderate them later.

**Effects** (`Gluttony.Effects`):

- `ChestPulse`, `Glint`, `PackTrail` (from `CoinTrail`) and `PackPuff` (from `GoldSpill`, drifting up) are copies of
  our own Greed templates, recoloured orange E8821E and warm white.
- `Pouch` is our own model of 5 Parts (leather body, flap, orange strap, brass buckle, belt loop), welded with
  WeldConstraints, with a `Clasp` attachment. Its `Glow` PointLight was removed in v433 (unused after the ending
  changed to a possession).
- They use only Roblox's built-in particle textures. No third-party content, 0 scripts.

### Greed awakening sound effects (2026-12-14, Lobby v417)

Same rules as the Lust, Wrath and Pride sets:

- No voices.
- Only `ProSoundEffects` library sounds.
- Each was inserted only into `ServerStorage.AssetReview.GreedAudio`, with no Play during review.

Both candidates were bare `Sound`s:

- 0 descendants, 0 scripts and 0 attributes;
- no PackageLink;
- only the insert tool's own tag, which was removed.

Each was preloaded in Edit and reported `IsLoaded = true` with the length below. Then each was moved to
`ReplicatedStorage.ClassAwakeningAssets.Greed.Audio` with a `Source` attribute and SoundGroup `Interface`, and the
review folder (and the then-empty `AssetReview` folder) was deleted.

| Sound (`Greed.Audio`) | ID | Name / creator | Length | Use | Decision |
|---|---|---|---|---|---|
| `Shake` | 9114771586 | Handshakes 2 (SFX) / ProSoundEffects | 1.40 s | The handshake grip (volume 0.5) | **STATIC ASSET** |
| `Spill` | 9113849583 | Coin Throws 2 (SFX) / ProSoundEffects | 2.21 s | Greed spilling away into falling gold (volume 0.4) | **STATIC ASSET** |

These are copies of already gated sounds:

- `Pad`: Pride's pad, slowed to 0.88 and a little quieter (0.3).
- `Flip`: Pride's `Glint` (the triangle hit), pitched up to 1.35, for the coin flick.
- `Glint`: Pride's `Glint`, for the glint on the player's fist.
- `Catch`: Pride's `Crown` (keys with metal clinks), for the coin landing in a hand.
- `Step`, `Rustle`, `Wisp`, `Beat`, `Pulse` and `Title` (Lust's originals, via Pride).

Not used:

- **A coin flip:** every "coin flip" result was a community upload, several named after other games. None was
  inserted. The pitched-up triangle hit stands in.
- **A lounge pad:** the library searches returned dark rumbles and brown noise. Pride's ticking bass hum, slowed down,
  is used instead.

**Limits:** the sounds haven't been listened to, and owners can change or moderate them later.

**Effects** (`Greed.Effects`: `GoldSpill`, `ChestPulse`, `Glint`, `CoinTrail`) are copies of our own Pride
templates, recoloured gold D9A93A; `GoldSpill`'s sparks fall instead of rising. The `Coin` is our own cylinder part.
They use only Roblox's built-in particle textures. No third-party content, 0 scripts.

### Pride awakening sound effects (2026-12-11, Lobby v400)

Same rules as the Lust and Wrath sets:

- No voices.
- Only `ProSoundEffects` library sounds.
- Each was inserted only into `ServerStorage.AssetReview.PrideAudio`, with no Play during review.

Every candidate was a bare `Sound`:

- 0 descendants, 0 scripts and 0 attributes;
- no PackageLink;
- only the insert tool's own tag, which was removed.

Each was preloaded in Edit and reported `IsLoaded = true` with the length below. Then each was copied to
`ReplicatedStorage.ClassAwakeningAssets.Pride.Audio` with a `Source` attribute and SoundGroup `Interface`, and the
review folder (and the then-empty `AssetReview` folder) was deleted.

| Sound (`Pride.Audio`) | ID | Name / creator | Length | Use | Decision |
|---|---|---|---|---|---|
| `Pad` | 9125674114 | Metallic Glow Constant Deep Ticking Bassy Hum 2 (SFX) / ProSoundEffects | 18.52 s | Looped resonant bed under the whole scene (volume 0.35) | **STATIC ASSET** |
| `Glint` | 9116223893 | Large Metal Triangle Single Ringing Hits 6 (SFX) / ProSoundEffects | 1.37 s | The monocle glint and the glint in the player's eye (volume 0.25) | **STATIC ASSET** |
| `Crown` | 9125616884 | Keys Handling Small Ring With Metal Clinks Grab 3 (SFX) / ProSoundEffects | 0.49 s | Lifting the crown and setting it on the player's head | **STATIC ASSET** |

These are copies of the gated Lust sounds:

- `Step`: pitched up to 1.25–1.45 for a crisper, lighter step.
- `Rustle`: Lust's `Grab` (Cloth Rustle 5), for the jacket tug and the chin lift.
- `Shimmer`: breaking into glass.
- `Wisp`: the crown turning to light.
- `Beat`, `Pulse` and `Title`.

Not used:

- **A dress-shoe step:** no library result. The search found only community uploads (some named after other
  games), so nothing was inserted. The pitched-up Lust step is used instead.
- **"Glass ting" searches** returned mostly anvil hits and community instrument samples. The triangle hit was the
  closest library sound.

**Limits:** the sounds haven't been listened to, and owners can change or moderate them later.

**Effects** (`Pride.Effects`: `GlassBurst`, `ChestPulse`, `Glint`, `CrownTrail`) are copies of our own Wrath
templates, recoloured cyan 3FC8E8 and gold. They use only Roblox's built-in particle textures. No third-party
content, 0 scripts.

### Wrath awakening sound effects (2026-12-11, Lobby v388)

These follow the same rules as the Lust set:

- No voices.
- Only `ProSoundEffects`, found with the verified-creator filter.
- Each was inserted only into `ServerStorage.AssetReview.WrathAudio`, with no Play during review.

Every candidate turned out to be a bare `Sound`:

- 0 descendants, 0 scripts and 0 attributes;
- no PackageLink;
- only the insert tool's own tag, which was removed.

Each was preloaded in Edit and reported `IsLoaded = true` with the length below. Then each was moved to
`ReplicatedStorage.ClassAwakeningAssets.Wrath.Audio` with a `Source` attribute and SoundGroup `Interface`, and the
review folder was deleted.

| Sound (`Wrath.Audio`) | ID | Name / creator | Length | Use | Decision |
|---|---|---|---|---|---|
| `Rumble` | 9112824733 | Low Rumble 2 (SFX) / ProSoundEffects | 46.01 s | Looped low bed under the whole scene, fades in and out (volume 0.4) | **STATIC ASSET** |
| `Creak` | 9120881979 | Wood Groan Creak Opening Wood Chest Coffin 9 (SFX) / ProSoundEffects | 0.82 s | The bench as Wrath pushes off it | **STATIC ASSET** |
| `Grab` | 9113482967 | Body Grabs 8 (SFX) / ProSoundEffects | 1.33 s | The shoulder grab | **STATIC ASSET** |
| `Ignite` | 9114446852 | Fire Whoosh 15 (SFX) / ProSoundEffects | 0.83 s | Embers lifting off his body (volume 0.35) | **STATIC ASSET** |
| `Surge` | 9114446277 | Fire Whoosh 6 (SFX) / ProSoundEffects | 1.50 s | The ember trail running down his arm into the player | **STATIC ASSET** |

These four are copies of the gated Lust sounds:

- `Step`: volume 0.42, pitched down to 0.72–0.86 for heavy boots.
- `Beat`
- `Pulse`
- `Title`

Not used:

- **Fire crackle and sizzle searches** returned only community uploads with unclear rights, so nothing was inserted.
- **Heavy-footstep results** included sounds named after other games, so nothing was inserted.
- **The Gameplay place's `HorrorSounds.Heartbeat`** isn't in the Lobby. The gated Lust `Beat` is used instead.

**Limits:** the sounds haven't been listened to, and owners can change or moderate them later.

**Ember effects** (`Wrath.Effects`: `EmberBurst`, `ChestPulse`, `EmberTrail`) are copies of our own Lust templates,
recoloured. They use only Roblox's built-in particle textures, `smoke_main.dds` and `sparkles_main.dds`. No
third-party content, 0 scripts.

Replaces the block-built props. Gameplay place. Every candidate was inserted only into
`ServerStorage.AssetReview.PropSwap`, with no Play while anything was under review. Each got a recursive walk of
every descendant (classes, every LuaSourceContainer with its path, PackageLink, value objects, attributes, external
content IDs), and the insert tool's script flag was recorded. Nothing was run. The review folder was deleted
afterwards.

### Used

| Where | Asset | ID / URL | Creator | Descendants | Scripts | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| `Products.EngineOil` | Motor Oil Bottle Mesh | [12854787798](https://create.roblox.com/store/asset/12854787798) | Toolman1333337 | 1 MeshPart | 0, insert flag clean | mesh 12854782320, texture 12854782559 | **STATIC ASSET** |
| `Products.Coolant` | bleach | [18739598611](https://create.roblox.com/store/asset/18739598611) | a_1qua | 3 (Tool, MeshPart, Attachment) | 0, insert flag clean | mesh 472447329, texture 472447343; only the MeshPart is used | **STATIC ASSET** |
| `Products.SparkPlugs` | Small Cardboard Box | [4971442457](https://create.roblox.com/store/asset/4971442457) | Czzuk | 1 MeshPart | 0, insert flag clean | mesh 2530850466, texture 2563598695 | **STATIC ASSET** |
| `Products.OilFilter` | Oil filter | [114574703400948](https://create.roblox.com/store/asset/114574703400948) | Allexis_ru | 4 (MeshPart, SurfaceAppearance, 2 Model) | 0, insert flag clean | mesh 78248038627480, colour map 109115129143808 | **STATIC ASSET** |
| `Products.HeadlightBulb` | Light Bulb | [1241619528](https://create.roblox.com/store/asset/1241619528) | Xysanth | 5 (3 MeshPart, PointLight, Model) | 0, insert flag clean | meshes 1241601677, 1241602063; PointLight dropped, Neon part set to Glass | **STATIC ASSET** |
| `Products.WiperBlades` | Wind shield Cleaner | [1085055904](https://create.roblox.com/store/asset/1085055904) | dyllev | 21 (18 Part, 3 Model) | 0, insert flag clean | none | **STATIC ASSET** |
| `ShopSetup.Router.Body` | Wifi Router | [5684526020](https://create.roblox.com/store/asset/5684526020) | marsmeloalown | 2 (MeshPart, Weld) | 0, insert flag clean | mesh 5684454314; Weld dropped | **STATIC ASSET** |
| `WaitingProps.Radio.Shell`, `DecorTemplates.OldRadio.Shell` | Vintage Radio | [128362687936997](https://create.roblox.com/store/asset/128362687936997) | crptkol | 4 (MeshPart, Camera, 2 Model) | 0, insert flag clean | mesh 73022466843914, texture 99189004004908; attribute `RBX_ReimportId` only | **STATIC ASSET** |
| `CleaningAssets.OilKit.Handle`, `CleaningRack.OilKitSlot1` | bucket (prop) | [167950180](https://create.roblox.com/store/asset/167950180) | moderndemon84 | 2 (Part, SpecialMesh) | 0, insert flag clean | mesh 25078175, texture 77954097 | **STATIC ASSET** |

- Only the BaseParts and their meshes, SurfaceAppearances and decals were copied. Cameras, Welds, Tools and lights
  were dropped. Every copy is anchored, with no collision, query or touch. A walk of every changed model after
  building found **0 scripts**.
- Each copy has a `Source` attribute (or `SourceAssetId` / `SourceCreator` / `SourceURL` on the oil kit).

### Rejected (deleted from the place)

| Asset | ID | Creator | Finding | Decision |
|---|---|---|---|---|
| 1970s Old Radio Vintage Retro Radios Mesh Model | 109800927572699 | Content Deleted - 158552482 | **Same backdoor shape as the car jack above.** Description says "No scripts". It holds a Script `Meshes/OldRadio.Runtime` and a LocalScript `ScreenBuilder` (35 KB) inside an InputBinding, plus a RemoteFunction, a ScreenGui, about 400 UI objects and about 47 attributes with random letter names. Sources not read; deleted unrun. | **REJECTED — suspicious or executable third-party content found** |
| ATOM X-Series Wireless WiFi Routers | 137339870717142 | ATOM Technologies Inc. Of Relcot | 19 Scripts (`Power`, `Operate` and a readme Script), 115 BoolValues | **REJECTED — suspicious or executable third-party content found** |
| Wifi Router | 13830825283 | crastydude4634 | Script `Weld` | **REJECTED — suspicious or executable third-party content found** |
| Windshield Wiper | 130752944541862 | cube3D | 3 ModuleScripts (`DSL`, `Runtime`, `Generator`, ProceduralModel generator) | **REJECTED — suspicious or executable third-party content found** |
| Antifreeze | 13885576170 | XNDUIW Group | Insert tool flagged scripts, the walk found 0 | **REJECTED — incomplete security inspection** |
| spark plug | 71067309593936 | dsryti3 | Same mismatch | **REJECTED — incomplete security inspection** |
| Spark Plug | 18172997060 | MonkeyDohKami | Same mismatch | **REJECTED — incomplete security inspection** |
| Spark Plug | 8851810674 | LapperOP | Same mismatch | **REJECTED — incomplete security inspection** |
| Spark plug | 280547564 | CrewAutoLive | Same mismatch | **REJECTED — incomplete security inspection** |
| Oil filter | 18184090015 | MonkeyDohKami | Same mismatch | **REJECTED — incomplete security inspection** |
| Oil Filter | 5559286648 | ifyouaremethaniamyou | Same mismatch | **REJECTED — incomplete security inspection** |
| WiFi Router | 732570860 | EliteLemonGames | Same mismatch | **REJECTED — incomplete security inspection** |
| Windshield wipers | 768994943 | BarleySnoww | Same mismatch | **REJECTED — incomplete security inspection** |
| Bucket | 90317123492081 | Solvyra | Same mismatch | **REJECTED — incomplete security inspection** |

- Static but not used (deleted): Motor Oil 3355493121 (Ben123654), Wifi Router 12636212883 (Fluffed_Spongy, has a
  cartoon logo), Small Cardboard Box 10770406825 (Nissalia).
- Observation, not a rule change: every "flagged, walk found 0" candidate in this batch contains a
  `UnionOperation`, and none of the clean ones do. The flag may be reacting to unions. They stay rejected under the
  gate until that is confirmed.

## Hand tool models (2026-12-07, Aizu + Claude)

For the held-tool models and the tool wheel icons. Gameplay place. Same method as above: every candidate inserted only
into `ServerStorage.AssetReview.HandTools`, no Play while anything was under review, a recursive walk of every
descendant (classes, every LuaSourceContainer with path and readability, PackageLink, value objects, string
attributes, external content IDs), sources read statically only, and the insert tool's script flag recorded.

### Used (production copies in `ReplicatedStorage.Shop.ToolModels`)

| Tool | Asset | ID / URL | Creator | Descendants | Scripts | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| Scanner | Hondata FlashPRO Mini OBDII | [135119466521927](https://create.roblox.com/store/asset/135119466521927) | dre6755 | 4 (MeshPart, SurfaceAppearance, Camera, Model) | 0 / 0 / 0, insert flag clean | mesh 118407895970760; maps 104979568838730, 99883190184624, 128672444774709, 126902985063379; no PackageLink | **APPROVED FOR TESTING** |
| Gauge | Multimeter | [71612144461638](https://create.roblox.com/store/asset/71612144461638) | idk stuf | 3 (MeshPart, 2 Model) | 0 / 0 / 0, insert flag clean | mesh 114343888937690, texture 122860766332188; no PackageLink | **APPROVED FOR TESTING** |
| Wrench | Wrench | [13627131687](https://create.roblox.com/store/asset/13627131687) | xXDECEBALXx | 2 (MeshPart, Model) | 0 / 0 / 0, insert flag clean | mesh 13627131531; no PackageLink | **APPROVED FOR TESTING** |
| Jack | our own `RepairTemplates.CarJack` | - | Jothem Studio | 12 Parts + 4 Sounds (sounds removed in the copy) | 0 | none | own asset |

- Our copies: the Camera was removed, every part is unanchored, no collision / query / touch, massless, welded to a
  `Handle`, scaled to hand size, attributes `Grip` / `View` (our offsets) and `SourceAssetId` / `SourceCreator`.
  Walked again after building: **0 scripts**. All behaviour is in our scripts (`ToolService`, `HeldToolView`,
  `ToolWheelController`).
- Note: the scanner's texture shows a real product brand ("FLASHPRO"). Consider a retexture before release.

### Rejected (deleted from the place)

| Asset | ID | Creator | Finding | Decision |
|---|---|---|---|---|
| Car Jack Park Cars Hydraulic Lift Tire | 91100598642813 | Gearfr9834 | **Backdoor.** Description says "No scripts", but it holds a Script `Hi.Jack.Runtime` and a LocalScript `ScreenBuilder` (35 KB) that build a fake "Roblox Studio Recovery" screen telling the developer to paste a Command Bar snippet: `HttpService.HttpEnabled = true`, `HttpService:GetAsync("https:/...")`, `require(tonumber(id))`. Remote code execution through social engineering. Also a RemoteFunction, ScreenGui and 400+ UI objects. | **REJECTED — suspicious or executable third-party content found** |
| Dosimeter | 14871307302 | Hamzah2549 | Tool with 2 Scripts (`CompassEffect`, `CompassScript`) | **REJECTED — suspicious or executable third-party content found** |
| Scissor Jack | 125819828589900 | cube3D | 3 ModuleScripts (`DSL`, `Runtime`, `Generator`, ProceduralModel generator) | **REJECTED — suspicious or executable third-party content found** |
| Pressure Gauge | 124190938677048 | Quantum Innovative Corporation | 2 Scripts (`SpinPartScript`, `RandomValueJitter`) | **REJECTED — suspicious or executable third-party content found** |
| 1970's multimeter | 14799334232 | Sadra_Washington | Insert tool flagged scripts, the walk found 0 | **REJECTED — incomplete security inspection** |
| Tire Iron | 252353442 | Underdogger | Same mismatch | **REJECTED — incomplete security inspection** |
| Tire Jack | 252355539 | Underdogger | Same mismatch | **REJECTED — incomplete security inspection** |
| Car Jack | 2274887047 | bartman900 | Same mismatch (58 parts) | **REJECTED — incomplete security inspection** |
| Spanner/Wrench | 8467636587 | Oskarster | Same mismatch (45 MeshParts) | **REJECTED — incomplete security inspection** |

Static but not used (deleted): Wrench Made in blender 14054018803 (MKCleo), Pressure Gauge! 1186213426 (Phosphorost, a
9-stud wall dial). A place-wide search after deleting found none of the rejected scripts left. Nothing was run.

## Class preview avatar items (2026-12-07, Aizu + Claude)

Lobby place 111351856377896. These are Roblox avatar marketplace items (faces, accessories, classic clothing), not
Toolbox models. They dress the seven Sin preview avatars in `ReplicatedStorage.UIAssets.ClassPreviewModels`; see
[CLASS_PREVIEW_MODELS_HANDOFF.md](CLASS_PREVIEW_MODELS_HANDOFF.md).

**Method:**

- Each item was loaded through a `HumanoidDescription` and `Players:CreateHumanoidModelFromDescription(..., R6)`.
  Nothing was inserted from the Toolbox. Names, creators and asset types come from
  `MarketplaceService:GetProductInfo`.
- **Deviation from the gate:** the candidates were not held in `ServerStorage.AssetReview`. Play was run while
  choosing between them (test copies built on the server in Play, shown in the class screen). The full inspection
  below was done afterwards, on the saved models, in Edit.
- Recursive walk of all 515 descendants of the seven saved models:
  - classes: Accessory 21, AccessoryDescription 21, Attachment 154, BodyColors 7, BodyPartDescription 42, Decal 13,
    Humanoid 7, HumanoidDescription 7, Motor6D 42, Pants 7, Part 70, Shirt 7, SpecialMesh 28, Status 7,
    StringValue 19, Vector3Value 42, Weld 21;
  - **scripts: 0 Script / 0 LocalScript / 0 ModuleScript; PackageLink: 0.**
- The rig builder added Roblox's own default `Animate` LocalScript to each avatar. It was deleted before saving.
  No catalog item brought a script.
- The only value objects and attributes are Roblox's standard avatar-scaling data on each accessory handle:
  `OriginalSize`, `OriginalPosition`, `AvatarPartScaleType`, `RBXRefinementScale`.
- 55 external content references (SpecialMesh meshes and textures, face decals, shirt and pants templates), all
  loaded through the catalog items above. Every item rendered in Play.
- **Limits:** the items are owned by their creators and can be changed, taken off sale or moderated later. Several
  Roblox-made faces and the Golden Crown are off sale but still load. No ownership is needed to display them.

| Item | ID | Creator | Type | Used on | Decision |
|---|---|---|---|---|---|
| Sad Zombie (face) | 7131361 | Roblox | Face | Sloth | **STATIC ASSET** |
| Dark Hood | 7491687596 | tapwat4r | Hat | Sloth | **STATIC ASSET** |
| Aviator Goggles | 12308093858 | Urbanshade: Hadal Division | Face accessory | Sloth | **STATIC ASSET** |
| Olive green jacket | 74055344196789 | katakory128 | Shirt | Sloth | **STATIC ASSET** |
| dark grey cargo pants | 17217402523 | Chasm UGC | Pants | Sloth | **STATIC ASSET** |
| Stare (face) | 8560971 | Roblox | Face | Envy | **STATIC ASSET** |
| White Cracked Mask | 73711484903977 | Magical & Stylized UGC | Face accessory | Envy | **STATIC ASSET** |
| Messy Black Hair | 5064651922 | Kiouhei | Hair | Envy | **STATIC ASSET** |
| Black Left Shoulder Pad | 14254754272 | The Lightforge | Shoulder | Envy | **STATIC ASSET** |
| Original Green Mechanic Jumpsuit | 10497498921 | True Villain! | Shirt | Envy | **STATIC ASSET** |
| Dark Green Cargo Pants | 120191945120447 | Stormycoreme | Pants | Envy | **STATIC ASSET** |
| Hmmm... (face) | 7076076 | Roblox | Face | Lust | **STATIC ASSET** |
| Wavy Long Black Hair | 133190795440518 | Hair Haven | Hair | Lust | **STATIC ASSET** |
| Layered Pendant Necklace | 7290247829 | Ayzria | Neck | Lust | **STATIC ASSET** |
| Black Turtleneck High Collar | 115466614969439 | Manjushaka | Neck | Lust | **STATIC ASSET** |
| Burgundy Long Trench Coat Black Shirt Tie | 11864906112 | idea.exe | Shirt | Lust | **STATIC ASSET** |
| Black Dress Pants | 16604905528 | Vineyard Group | Pants | Lust | **STATIC ASSET** |
| Chubs (face) | 7076110 | Roblox | Face | Gluttony | **STATIC ASSET** |
| Distressed Knit Beanie | 12092086350 | GENK | Hat | Gluttony | **STATIC ASSET** |
| Big Black Backpack | 9120660502 | dvdko | Back | Gluttony | **STATIC ASSET** |
| Mechanic's Tool Belt | 11891988050 | Blox Studiо | Waist | Gluttony | **STATIC ASSET** |
| Black Utility Vest w Accessories | 6726929330 | Tiger ® | Shirt | Gluttony | **STATIC ASSET** |
| Work Pants + Brown Boots | 110607811535531 | Guardia del $eriecito | Pants | Gluttony | **STATIC ASSET** |
| I Am Not Amused (face) | 7131886 | Roblox | Face | Pride | **STATIC ASSET** |
| Golden Crown | 1081300 | Roblox | Hat | Pride | **STATIC ASSET** |
| Slicked Back Black Hair Realistic Hairline | 13743108491 | DawsonDelRey | Hair | Pride | **STATIC ASSET** |
| Fancy Golden Monocle | 5618226026 | tarabyte | Face accessory | Pride | **STATIC ASSET** |
| Federal Agent Suit Black Tie | 15501862708 | [US] Exchange Service | Shirt | Pride | **STATIC ASSET** |
| Black suit pants | 16419869728 | Bobelgomy | Pants | Pride | **STATIC ASSET** |
| Slickfang (face) | 7317765 | Roblox | Face | Greed | **STATIC ASSET** |
| Flat Cap | 122399223678023 | Crooner | Hat | Greed | **STATIC ASSET** |
| double gold money chain | 136348472295789 | WhoseTrade | Neck | Greed | **STATIC ASSET** |
| Money Bag (Hip) | 120344523337646 | Vinsulla. | Waist | Greed | **STATIC ASSET** |
| Suit vest w/ sleeves rolled up | 6848851663 | Vostorne | Shirt | Greed | **STATIC ASSET** |
| dark cargo pants | 98963273737500 | naow | Pants | Greed | **STATIC ASSET** |
| Very Angry 3D Face | 107800089738008 | Dremer's UGC Store | Face accessory | Wrath | **STATIC ASSET** |
| Black Buzz Cut Hair | 15280407842 | Buzz Cut Boutique | Hair | Wrath | **STATIC ASSET** |
| Heavy Black Chain | 95265754187551 | za'am ha'el | Neck | Wrath | **STATIC ASSET** |
| Punk Spike Shoulder Pads | 8267356834 | Reverse_Polarity | Shoulder | Wrath | **STATIC ASSET** |
| red torn tattered jacket | 107000751055070 | lETERNITYl | Shirt | Wrath | **STATIC ASSET** |
| [-] Dark RedTag Jeans w/ Work Boots | 108815392922897 | Leaf Outfitters | Pants | Wrath | **STATIC ASSET** |

Test copies of candidates that were not chosen were deleted before the Lobby was saved (version 256).

The old Wrath kept as a backup, `ServerStorage.ScriptBackups["2026-12-07_BeforeClassPreview"].Wrath_WeldingMask`,
still holds catalog items: Sinister face 8329686 (Roblox), Welding Mask 10832141 (Roblox), Black Firefighter Bunker
Jacket 6580043476 (Code 99 Emergency Service Clothing), and the same jeans 108815392922897. Same walk: 0 scripts
(its `Animate` was removed), no PackageLink. **STATIC ASSET**. ServerStorage never reaches clients.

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

## NPC scare audio (2026-12-15, Pandu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Limits | Decision |
|---|---|---|---|---|---|---|---|---|
| Bow Stretches Wood Creaking Ripping Tearing 5 (SFX), 2.4 s | [9125405388](https://create.roblox.com/store/asset/9125405388) | ProSoundEffects | 0 (SoundId only) | 0 / 0 / 0 | none | none | not inserted; the id is set on our own Sound | **STATIC ASSET** |
| Bone Cracks 10 (SFX), 0.6 s | [9113542363](https://create.roblox.com/store/asset/9113542363) | ProSoundEffects | 0 (SoundId only) | 0 / 0 / 0 | none | none | same | **STATIC ASSET** |
| Bone Cracks 2 (SFX), 1.7 s (loads as 1.1 s) | [9113540587](https://create.roblox.com/store/asset/9113540587) | ProSoundEffects | 0 (SoundId only) | 0 / 0 / 0 | none | none | same | **STATIC ASSET** |

- All three load in Play (`IsLoaded`).
- They live in `ReplicatedStorage.Shop.NpcScare.Sounds` as `Stretch`, `Snap` and `Turn`.
- `Sting` there reuses the existing horror Sting id (1837950656). That is not a new asset.
- Bone-crack sound only: no blood or gore visuals.

## Jumpscare rework audio (2026-12-16, Pandu + Claude)

None of these were inserted. Each ID is set on our own `Sound`, cloned from `HorrorSounds.Sting`, so there are no
descendants or scripts to inspect. Every one loads (`ContentProvider` Success, `IsLoaded`). Decision for all:
**STATIC ASSET**.

| Name in `HorrorSounds` | ID | Creator | Library name | Length |
|---|---|---|---|---|
| Rise1 | 9043343896 | APMOfficial | REVERSE NOISE HARD END 17 | 2.1 s |
| Rise2 | 9043344078 | APMOfficial | REVERSE NOISE HARD END 21 | 2.5 s |
| Rise3 | 9043342825 | APMOfficial | REVERSE NOISE HARD END 01 | 2.5 s |
| Impact1 | 9043338036 | APMOfficial | BIG IMPACT HIT 11 | 1.9 s |
| Impact2 | 9043338951 | APMOfficial | FEAR HIT 10 | 7.6 s |
| Impact3 | 9043338954 | APMOfficial | FEAR HIT 12 | 6.8 s |
| Impact4 | 9043341682 | APMOfficial | DRY BOOM 01 | 1.3 s |
| GhostScream1 | 9043346099 | APMOfficial | HORROR SCREAM 10 | 6.5 s |
| GhostScream2 | 9043346336 | APMOfficial | HORROR SCREAM 14 | 7.5 s |
| GhostScream3 | 9125474505 | ProSoundEffects | Creature Screech Pterodactyl Vocals Screams 6 | 0.8 s |
| MonsterScream1 | 9125478014 | ProSoundEffects | Creature Vocal Spider Screech Low To Midrange 1 | 2.1 s |
| MonsterScream2 | 9113987787 | ProSoundEffects | Creature Vocal Huge Groan Spider Screech 3 | 3.4 s |
| MonsterScream3 | 9113987655 | ProSoundEffects | Creature Vocal Huge Groan Spider Screech 1 | 4.0 s |
| After1 | 9043349874 | APMOfficial | HORROR BREATH OUT 03 | 7.1 s |
| After2 | 9043350339 | APMOfficial | HORROR BREATH OUT 10 | 8.0 s |
| Braam (spare, unused) | 9043342758 | APMOfficial | DARK BRAAM 11 | 3.8 s |
| StareWhisper | 9043347318 | APMOfficial | DISTURBED WHISPERS 09 ("Someone is here") | 4.6 s |

- All the APM entries come from the Epic Score album "Horror Tools: Impacts, Noises, Reverses and Vocal Elements".
- One candidate, 9113980644 (Creature Mix Giant Crab Monster Roar Growl 4), was not used: it loaded with a length of
  only 0.1 s.
- Community uploads that turned up in the same searches were not used. Some were ripped from other games, such as
  SCP: CB and Left 4 Dead 2, or had unclear rights.

## Retail products and the wrench tool (2026-12-16, Pandu + Claude)

Replaces the hand-built Part props the owner flagged ("use real 3D models, not ones you build yourself"). Candidates
were inserted into `ServerStorage.AssetReview.PropAudit`, walked recursively (classes, every LuaSourceContainer with
path and source length, mesh/texture/decal/SurfaceAppearance ids, PackageLinks), and Play was not run while they sat
there. No third-party code was run. The folder was deleted afterwards; only the static meshes we used live on.

### In use

| Asset | ID | Creator | Descendants | Scripts | Dependencies | Used in | Decision |
|---|---|---|---|---|---|---|---|
| Wrench (Mesh) | [2563228951](https://create.roblox.com/store/asset/2563228951) | 980246 | 2 (Part + SpecialMesh) | 0 | mesh 473315979, texture 473316678 | `ToolModels.Wrench`, `NightDetails.Wrench`, `Products.WrenchSet` (rebuilt as MeshParts via `AssetService:CreateMeshPartAsync`) | **STATIC ASSET** |
| Screwdriver (Mesh) | [2563229540](https://create.roblox.com/store/asset/2563229540) | 980246 | 1 (MeshPart) | 0 | mesh 473579309, texture 473316678 | `Products.ScrewdriverSet` (x4 on the old blue card) | **STATIC ASSET** |
| Bosch Car Battery | [174885833](https://create.roblox.com/store/asset/174885833) | MIK0_San | 25 (Parts + Block/CylinderMesh + 1 Decal + Camera) | 0 | decal 123109793 | `Products.Battery` (ThumbnailCamera removed) | **STATIC ASSET** |
| Tyre (Tire) Prop | [88930780236876](https://create.roblox.com/store/asset/88930780236876) | Regole_CKC | 4 (MeshPart + SurfaceAppearance + Camera) | 0 | mesh 108012964876445; SurfaceAppearance ColorMap 74688436015872 **failed to load** (rendered white), so the SurfaceAppearance was removed and the mesh is tinted rubber | `Products.Tire` | **STATIC ASSET** |
| Pressure Gauge! | [1186213426](https://create.roblox.com/store/asset/1186213426) | Phosphorost | 38 (Parts + 1 CylinderMesh + 1 SpecialMesh) | 0 | none | `Products.PressureGauge` (dial inside the old card + blister) | **STATIC ASSET** |

Note: the battery decal carries a real brand name (BOSCH). Swap the decal if the owner does not want real brands.

### Rejected (deleted from the place)

| Asset | ID | Creator | Finding | Decision |
|---|---|---|---|---|
| Realistic Tires | 131247677717086 | healiattel | 2 Scripts, 2 ModuleScripts, 1 LocalScript (`LightConfig`, `VFXParticles.FXBuilder.Material`, a LocalScript in a hidden ScreenGui) | **REJECTED — suspicious or executable third-party content found** |
| Floor Jack (Tune Side reupload) | 123917818454263 | Silv3rVvTurboPvEpic1 | Script + 2 ModuleScripts `LightConfig` hidden under `Body.Union.Weld` | **REJECTED — suspicious or executable third-party content found** |
| Miyazu Garage Socket Wrench Set (reupload) | 122374277468079 | Storbe0937 | Script `Runtime` and a 35 KB LocalScript `ScreenBuilder` hidden under a SpecialMesh / InputBinding, plus a RemoteFunction, a ScreenGui and InputActions | **REJECTED — suspicious or executable third-party content found** |
| Stylized Pressure Gauge | 97433720793452 | cube3D | 3 ModuleScripts (`PrimitiveGen.DSL` 49 KB, `Runtime`, `Generator`) | **REJECTED — suspicious or executable third-party content found** |
| Floor Jack - Tune Side | 5340384297 | BERcarros_545 | Insert tool flagged scripts (sandboxed) but the walk found none | **REJECTED — incomplete security inspection** |
| Car battery | 945971321 | Mister_Thomas | Insert tool flagged scripts (sandboxed) but the walk found none | **REJECTED — incomplete security inspection** |

Static but not used (deleted): Wrench 116843599 (RevySquared), Electric Car Spare Tire 4848099800 (DabMemeMLG), Tyre
13214374641 (TheMars_1231), Garage Tool Box 9684113113 (nahchao).

### Not replaced

- `ServerStorage.RepairTemplates.CarJack` (37 parts + 4 unions, animated sub-models Arm/Handle/SaddleSet). Both
  floor jack candidates were rejected; a static replacement must keep the Arm/Handle pivots, so it stays hand-built.
- `ReplicatedStorage.Shop.RepairAssets.Wrench` (socket wrench for the lug nut / battery terminal minigames,
  primary `Socket`). Swapped and then restored, because the minigames line the socket up on the nut.

Backups of every template touched: `ServerStorage.TemplateBackups.2026-12-16_BeforePropAudit`.

## Story fail scars (2026-12-17, Pandu + Claude)

Reviewed in `ServerStorage.AssetReview.StoryScars` / `StorySky`, with no Play run while they sat there. Every descendant
was walked and the script sources were read statically.

### In use (`ServerStorage.StoryScars`)

| Asset | ID | Creator | URL | Descendants | Scripts | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| Garbage mess | 11722246523 | NOtotheAhtothenono | https://create.roblox.com/store/asset/11722246523 | 3 (2 MeshPart, 1 Weld) | none | meshes 3441819076, 475494048; textures 3441995074, 468931099 | **STATIC ASSET** |
| Planks pile | 1166372762 | IHateMyOwnExistence | https://create.roblox.com/store/asset/1166372762 | 41 Parts | none | none (recoloured to dark wood) | **STATIC ASSET** |
| Boards | 12359695873 | chipo123456x | https://create.roblox.com/store/asset/12359695873 | 11 Parts, 1 CornerWedge, 9 Models | none | none (recoloured) | **STATIC ASSET** |
| Third Trumpet (skybox) | 110724951702798 | shraknoid145 | https://create.roblox.com/store/asset/110724951702798 | 0 (a bare `Sky`) | none | 6 skybox images (bk 84069215563549, ft 80619306376769, up 118109273866274, dn 88947767293930) | **STATIC ASSET** |

### Rejected (deleted from the place)

| Asset | ID | Creator | Finding | Decision |
|---|---|---|---|---|
| Wood junk pile | 80376736440910 | SilverAqua59667 | Script `PoseTexture` + ModuleScript `TextureConfiguration`, plus AlignPosition/PlaneConstraint | **REJECTED — suspicious or executable third-party content found** |
| Solid Modeled Broken Window Glass Shards | 121365341079628 | Cod3Orb1t5976 | Script `PoseTexture` + ModuleScript `TextureConfiguration` | **REJECTED — suspicious or executable third-party content found** |
| Smashed Window Broken Glass Messy Shard | 82933069442827 | ChaosZoomGalaxy2007 | Script `CoreValidation` + 5 LocalScripts | **REJECTED — suspicious or executable third-party content found** |
| Scary Red Skybox Horror Atmosphere | 106975492956331 | DriftKnWraithQ1637 | Scripts `SpinningScript`, `LightConfig`; ModuleScripts `Type`, `EasyConfiguration` | **REJECTED — suspicious or executable third-party content found** |

Static but not used (deleted): Rubble 66544001 (armydude199, 5 sphere Parts, looked bad), skyboxes Last Days
122671671955705 (Spetument) and Red Galaxy 127430940898506 (VerticalAscent), both too dark to read as red at night.
The crack decals 12969168833 / 10057558767 are Decal ids whose images did not load (`AssetFetchStatus.Failure` on the
-1 image ids too), so no image was checked and they were deleted.

Limits: image content of the skybox was judged from Studio captures only (dark red horizon, stars, no text, no gore).
The figure is our own `Character_Monster_08`, not a store asset.

## Jumpscare audio mix (2026-12-17, Pandu + Claude)

These are audio-only ids, set as `SoundId` on Sound templates in `ReplicatedStorage.Shop.HorrorSounds`. No model was
inserted, so there are no descendants or scripts to inspect. For each id, `GetProductInfoAsync` gave the creator, and
the clip loaded in Studio (`IsLoaded = true`, `TimeLength` read). Its loudness envelope was then measured in Play with
an unwired `AudioPlayer` and `AudioAnalyzer`. Only Roblox-licensed library creators were used (ProSoundEffects,
APMOfficial). User uploads named after other games (FNAF, Doors, Granny, L4D2) were skipped as likely rips.

| Template | Asset id | Name | Creator | Length | Decision |
|---|---|---|---|---|---|
| Stab1 | 1846902250 | Showdown At The Docks 18 | APMOfficial | 2.93 s | STATIC ASSET |
| Stab3 | 1846885889 | Help 1 | APMOfficial | 3.39 s | STATIC ASSET |
| Stab4 | 1846885475 | Help 2 | APMOfficial | 3.70 s | STATIC ASSET |
| Sub2 | 9125484709 | Deep Hits Big Reverberant Booms Rumbling Tail 2 | ProSoundEffects | 4.54 s | STATIC ASSET |
| Sub3 | 9125484700 | Deep Hits Big Reverberant Booms Rumbling Tail 1 | ProSoundEffects | 4.40 s | STATIC ASSET |
| Shriek1, Growl1 | 9125474229 | Creature Screech Pterodactyl Vocals Screams 1 | ProSoundEffects | 0.92 s | STATIC ASSET |
| Shriek2, Growl2 | 9125475148 | Creature Screech Pterodactyl Vocals Screams 17 | ProSoundEffects | 1.19 s | STATIC ASSET |
| Shriek3 | 9125474866 | Creature Screech Pterodactyl Vocals Screams 14 | ProSoundEffects | 1.07 s | STATIC ASSET |
| Growl3 | 9125652443 | Male Scream Short Yelling Bursts Death Cries 4 | ProSoundEffects | 0.69 s | STATIC ASSET |

Also checked and not used: 9125484526 (Deep Hits 1, slower peak), 9125474511 and 9125474235 (quiet screeches),
9120431936 (violin scrape, too quiet) and 9120335850 (metal squeal, peaks at 0.46 s) were all checked but not used,
as was 1846887425 (Evil Mind 9, peaks at 0.40 s). The review folder was emptied.

Limits: nobody has listened to these by ear yet. They were chosen from their library descriptions and measured peak
timing only.

## Supplies keeper outfit (2026-12-22, Aizu + Claude)

Loaded into `ServerStorage.AssetReview.SupplyKeeperOutfit` as one avatar with
`Players:CreateHumanoidModelFromDescriptionAsync`, inspected, then only the clothing and accessories were moved to
`Workspace.SupplyBoard.SupplyKeeper`. The avatar itself was deleted. No Play test ran while it was in review.

| Name | ID | Creator | URL | Descendants | Scripts | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| Blacksmith Apron Shirt | 120752279339078 | Koolest Ugcs | https://www.roblox.com/catalog/120752279339078 | 0 | none | template 73924604394204 | STATIC ASSET |
| Apron Pants | 7911943861 | BakerBoys | https://www.roblox.com/catalog/7911943861 | 0 | none | template 7911943851 | STATIC ASSET |
| Flat Cap | 122399223678023 | Crooner | https://www.roblox.com/catalog/122399223678023 | 7 | none | mesh 75524315038135, texture 134396739829147 | STATIC ASSET |
| Full Beard [GREY] | 17813922288 | Midnight Customs | https://www.roblox.com/catalog/17813922288 | 7 | none | mesh 13932574104, texture 17812829995 | STATIC ASSET |
| Round Glasses | 123919372344525 | Simpletons Swagger | https://www.roblox.com/catalog/123919372344525 | 7 | none | mesh 126916621288753, texture 119270807827842 | STATIC ASSET |
| Skeptic (face) | 31117267 | not recorded | https://www.roblox.com/catalog/31117267 | 0 | none | texture 31117192 | STATIC ASSET |

Script paths: none in the items. The review avatar had one LocalScript, `Candidate.Animate`, which Roblox's own avatar
builder adds; it was deleted with the avatar and never reached the keeper. No PackageLink, LinkedSource or attributes that
load code were seen; the value objects are Roblox's scaling values (`OriginalSize`, `OriginalPosition`,
`AvatarPartScaleType`).

Limits: mesh and texture content was judged from Studio captures only.

## Door ram and rat audio, rat models (2026-12-23, Aizu + Claude)

**Audio.** Each ID was set on our own `Sound` in `ServerStorage.AssetReview`, checked, then moved to
`ReplicatedStorage.Shop.ScareSounds`. No Play test ran while they were in review. Creator of all seven: ProSoundEffects
(7462895450). All are public and load (`IsLoaded`).

| Name in `ScareSounds` | ID | Library name | URL | Length | Descendants | Scripts | Decision |
|---|---|---|---|---|---|---|---|
| RatScreech | 9118053909 | Rat Squeaks 40 (SFX) | https://create.roblox.com/store/asset/9118053909 | 2.21 s | 0 | none | STATIC ASSET |
| RatSqueakA | 9118058012 | Rat Squeaks 15 (SFX) | https://create.roblox.com/store/asset/9118058012 | 1.46 s | 0 | none | STATIC ASSET |
| RatSqueakB | 9118058248 | Rat Squeaks 18 (SFX) | https://create.roblox.com/store/asset/9118058248 | 0.76 s | 0 | none | STATIC ASSET |
| RatSqueakC | 9118055004 | Rat Squeaks 10 (SFX) | https://create.roblox.com/store/asset/9118055004 | 1.34 s | 0 | none | STATIC ASSET |
| DoorRam | 9114129501 | Door Bang Rattle 7 (SFX) | https://create.roblox.com/store/asset/9114129501 | 1.70 s | 0 | none | STATIC ASSET |
| DoorRamDeep | 9116700296 | Metal Impacts 15 (SFX) | https://create.roblox.com/store/asset/9116700296 | 3.45 s | 0 | none | STATIC ASSET |
| DoorRamLow | 9116700611 | Metal Impacts 18 (SFX) | https://create.roblox.com/store/asset/9116700611 | 3.41 s | 0 | none | STATIC ASSET |

Limits: nobody has listened to these by ear yet.

**Models.** Not from the Toolbox. Both rats were made with Roblox Studio's own mesh generator and uploaded to group 225192202.
The handprint image is drawn by us. No scripts, no package links.

| In game | Mesh | Texture |
|---|---|---|
| `Shop.ScareRat` | 118858457743029 | 74417256119607 |
| `Shop.ScareRatFace` | 87246572737809 | 87673577538445 |
| `Shop.ScareHandprint` | none (a part with a decal) | 92764432773943 |

## Power cut audio (2026-12-23, Aizu + Claude)

Set on our own `Sound` in `ServerStorage.AssetReview.PowerCut`, checked in Edit mode, then moved to `Shop.ScareSounds`. Creator of all:
ProSoundEffects (7462895450). All are public and load.

| Name | ID | Library name | URL | Length | Descendants | Scripts | Decision |
|---|---|---|---|---|---|---|---|
| PowerClunk | 9119727134 | Switch Impact On Flip Up Large Metal 2 (SFX) | https://create.roblox.com/store/asset/9119727134 | 0.44 s | 0 | none | STATIC ASSET |
| PowerZap | 9116277954 | Lightning Flashes Quick Electrical Bursts 32 (SFX) | https://create.roblox.com/store/asset/9116277954 | 1.97 s | 0 | none | STATIC ASSET |
| PowerHum | 9119997638 | Thermal Blaster Gun Electrical Hum Buzz 1 (SFX) | https://create.roblox.com/store/asset/9119997638 | 18.02 s | 0 | none | STATIC ASSET |

`PowerHum` was already in the game (`RepairAssets.SignalHum`). Checked but not used, and deleted: 9116277062 (Quick Electrical
Bursts 23) and 9114236059 (Electric Arcing 2), both STATIC ASSET.

Limits: chosen from library descriptions and measured loudness.

## Camera break audio (2026-12-23, Aizu + Claude)

Only the audio ID was used, set on our own `Sound` instances in `Shop.ScareSounds` (no Toolbox insert, so nothing went through
`ServerStorage.AssetReview`). Creator of both: ProSoundEffects. Both are public and load.

| Name | ID | Library name | URL | Length | Descendants | Scripts | Decision |
|---|---|---|---|---|---|---|---|
| LensBurnout | 9114237705 | Electric Arcing 6 (SFX) | https://create.roblox.com/store/asset/9114237705 | 1.58 s | 0 | none | STATIC ASSET |
| LensSmash | 9120369181 | Vehicle Crash 2 (SFX) | https://create.roblox.com/store/asset/9120369181 | 2.43 s | 0 | none | STATIC ASSET |

Measured but not used (too thin): 9114236191, 9117069171, 9117073104, 9114236564.

Limits: chosen from library descriptions and measured loudness.

## Guest party music (2026-12-24, Pandu + Claude)

Only the audio ID was used, set on our own `PartyMusic` Sound in `NpcCharacters.Guest_Streamer` and `Guest_BigSpender` (no Toolbox insert, so
nothing went through `ServerStorage.AssetReview`). Creator: APMOfficial. Free, and it loads in Studio.

| Name | ID | Library name | URL | Length | Descendants | Scripts | Decision |
|---|---|---|---|---|---|---|---|
| PartyMusic | 9044694300 | Rhythm Of Your Soul | https://create.roblox.com/store/asset/9044694300 | 17.06 s | 0 | none | STATIC ASSET |

Limits: loading was checked in Studio only, not on a live server.

**Replaced the same day** by one song per guest, see the next section.

## Guest songs (2026-12-24, Pandu + Claude)

One store song per guest, set on our own `PartyMusic` Sounds. The four Sounds were first made by ID in `ServerStorage.AssetReview.GuestMusic` (no Toolbox
model, no Play while they were there), checked, and deleted again.

| Guest | ID | Name / artist | Creator | URL | Length | Descendants | Scripts | Loads | Decision |
|---|---|---|---|---|---|---|---|---|---|
| `BigSpender` | 140254667076250 | MrBeast Theme Song (CG5 Remix) / CG5 | TooLostOfficial | https://create.roblox.com/store/asset/140254667076250 | 158.07 s | 0 | none | yes | STATIC ASSET |
| `Streamer` | 111530724718992 | Pargoy Cenat Cenut / DJ FUNKOT | DistrokidOfficial | https://create.roblox.com/store/asset/111530724718992 | 211.60 s | 0 | none | yes | STATIC ASSET |
| `Speed` | 133718220733134 | ¡SIUUU! / Arena Legends | DistrokidOfficial | https://create.roblox.com/store/asset/133718220733134 | 168.32 s | 0 | none | yes | STATIC ASSET |
| `BananaCat` | 113978834841336 | Hapi Cat / KiChi | DistrokidOfficial | https://create.roblox.com/store/asset/113978834841336 | 126.32 s | 0 | none | yes | STATIC ASSET |

Limits: all four are marked free for public use and load in Studio. Live playback permission cannot be checked through the MCP. Nobody has listened to the
lyrics yet.

## Guest characters (2026-12-24, Pandu + Claude)

Four character files supplied by the owner as zips, not from the Creator Store. They were opened in Blender, cut down to one mesh and one texture each,
re-rigged to our own bones, and uploaded under the group. The uploaded models were inspected in Studio before they went into
`ServerStorage.NpcCharacters`.

| Name | ID | Creator | URL | Descendants | Scripts | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| Guest_Streamer body (`windah.glb`) | 73212687866781 | group 225192202 (upload), original author unknown | https://create.roblox.com/store/asset/73212687866781 | 1 MeshPart, 52 Bones, 201 CFrameValues, 1 AnimationController, 1 Folder, 1 Model | none | mesh 114967207052912, texture 125013889457979 | APPROVED FOR TESTING |
| Guest_BigSpender body (`MrBeastfbx.fbx`) | 76088387548882 | group 225192202 (upload), original author unknown | https://create.roblox.com/store/asset/76088387548882 | same as above | none | mesh 103522425143757, texture 106497713601716 | APPROVED FOR TESTING |
| Guest_Speed body (`ishowspeed-fortnite-skin.zip`) | 122489323973555 | group 225192202 (upload), original author unknown | https://create.roblox.com/store/asset/122489323973555 | 1 MeshPart, 52 Bones, 201 CFrameValues, 1 AnimationController, 1 Folder, 1 Model | none | mesh 106220974028731, texture 106040547170552; no PackageLink | APPROVED FOR TESTING |
| Guest_BananaCat body (`banana-cat.zip`) | 73341529532834 | group 225192202 (upload), original author unknown | https://create.roblox.com/store/asset/73341529532834 | 1 MeshPart, 20 Bones, 201 CFrameValues, 1 AnimationController, 1 Folder, 1 Model | none | mesh 138415111466021, texture 77037489604370; no PackageLink | APPROVED FOR TESTING |

Limits: the files came without a licence or an author, and three of them show real people (one, IShowSpeed, is a skin taken from Fortnite). This check covers scripts and
dependencies only, not rights. The owner decided to use them anyway (see [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md)).

## Counter phone (2026-12-24, Aizu + Claude)

**Model:** not from the Creator Store. Made with Roblox's mesh generator in Studio, inspected, then placed as `Workspace.ShopSetup.Office.Phone`: 2 MeshParts, no scripts,
no PackageLinks, no remotes. Meshes 107056167379060 and 79709617398451, textures 96668610829184 and 129702721108645 (owner: the user account of Aizu, not the group).

**Sounds:** made by ID in `ServerStorage.AssetReview.Phone` (no Toolbox model, no Play while they were there), checked, then set on the phone's own Sounds. The review folder was
deleted again. Creator of all four: ProSoundEffects.

| Use | ID | Library name | URL | Length | Descendants | Scripts | Loads | Decision |
|---|---|---|---|---|---|---|---|---|
| `Ring` | 9114566172 | German Phone Rings Constant Ringing 5 (SFX) | https://create.roblox.com/store/asset/9114566172 | 3.57 s | 0 | none | yes | STATIC ASSET |
| `PickUp` | 9126096294 | Telephone Pick Up Receiver Tap Buttons Brisk (SFX) | https://create.roblox.com/store/asset/9126096294 | 1.30 s | 0 | none | yes | STATIC ASSET |
| `HangUp` | 9119962391 | Telephone Hit Handset On Body 4 (SFX) | https://create.roblox.com/store/asset/9119962391 | 2.58 s | 0 | none | yes | STATIC ASSET |
| `Voice` | 9113733793 | Cb Radio Broadcast 8 (SFX) | https://create.roblox.com/store/asset/9113733793 | 12.01 s | 0 | none | yes | STATIC ASSET |

Also checked and not used: 9114567026 (another ring), 9119452916 and 9119452434 (speaker phone tones).

Limits: loading was checked in Studio only, not on a live server.

## Coat and horn for the parked car clue (2026-12-24, Aizu + Claude)

**Coat:** not from the Creator Store. Made with Roblox's mesh generator in Studio, inspected, then placed as `ServerStorage.AnomalyTemplates.DriverCoat`: 1 MeshPart and 1
WeldConstraint, no scripts, no PackageLinks, no remotes. Mesh 79209860566554, its texture was removed (owner: the user account of Aizu, not the group).

**Horn:** no new audio. `SitterHorn` is a copy of `CustomerTemplates.DriverHorn`, sound 9114402205, already in the game.

Limits: checked in Studio only, not on a live server.

## Pencil sound for the service order (2026-12-25, Aizu + Claude)

Only the audio ID is used, on our own Sound `WorkOrderUI.PencilSound`. No Toolbox model was inserted. Creator: ProSoundEffects.

| Use | ID | Library name | URL | Length | Descendants | Scripts | Loads | Decision |
|---|---|---|---|---|---|---|---|---|
| `PencilSound` | 9113781512 | Chalkboard 8 (SFX) | https://create.roblox.com/store/asset/9113781512 | 3.10 s | 0 | none | yes | STATIC ASSET |

Also checked and not used: 9120980667 (Writing Soft Scraping Movements 1, almost silent), 9117187720 (Paint Canvas 11), 9118839359 (Scraping Brisk Plastic Wood 13) and
135232107264478 (pencil writing, uploaded by a normal user, quiet and only 1.2 s).

Limits: chosen by measuring loudness and pitch, nobody has listened to it yet. Loading was checked in Studio only, not on a live server.

## Toolbox sounds (2026-12-26, Aizu + Claude)

Only the audio IDs are used, on our own Sounds in `StarterGui.ToolWheelUI`. No Toolbox model was inserted. Creator: ProSoundEffects. Both are public.

| Use | ID | Library name | URL | Length | Descendants | Scripts | Loads | Decision |
|---|---|---|---|---|---|---|---|---|
| `OpenSound` | 9116439227 | Mailbox Opening Closing 23 (SFX) | https://create.roblox.com/store/asset/9116439227 | 1.50 s | 0 | none | yes | STATIC ASSET |
| `ShutSound` | 9116438440 | Mailbox Opening Closing 13 (SFX) | https://create.roblox.com/store/asset/9116438440 | 2.21 s | 0 | none | yes | STATIC ASSET |

`FallSound` (a tool dropping back) is 9113134439, already in the game. Also checked and not used: 9116822963 (Metal Scrapes Metal Lid Movements Over Box 6, 2.15 s).

The two new glove poses are our own meshes, not Toolbox assets. The box is made of parts and unions in Studio. The tools in it are copies of the tool models that were already in the game.

Limits: chosen by measuring loudness and timing, nobody has listened to them yet. Loading was checked in Studio only, not on a live server.

## New tools and toolbox (2026-12-26, Aizu + Claude)

**Not from the Toolbox.** All tools and the box are our own models, made with the Blender scripts in [art/tools](art/tools) and uploaded to group 225192202 as model 124250128796444. The inserted import was
inspected: only Models, MeshParts and one PackageLink, no scripts. The import was deleted after the parts were copied. No new sounds. Textures 79928612492360 (tools) and 120301008125131 (box) come from the same
upload and load in Studio. Loading was not checked on a live server.

## Case folder (2026-12-26, Aizu + Claude)

**Not from the Toolbox.** The folder is our own model, made with the Blender scripts in [art/folder](art/folder) and uploaded to group 225192202 as model 138085218571135. The inserted import had only Models,
MeshParts and one PackageLink, no scripts. It was deleted after the parts were copied. No new sounds: the folder uses 9125723307, already in the game, at three speeds. Textures 76501275397596 (folder) and
130021643651887 (papers) come from the same upload and load in Studio. Loading was not checked on a live server.

## Tire pump sounds and models (2026-12-27, Aizu + Claude)

Only the audio IDs are used, on our own Sounds in `ServerStorage.RepairTemplates.AirPump`. No Toolbox model was inserted. Creator: ProSoundEffects (7462895450). All are public.

| Use | ID | Library name | URL | Length | Descendants | Scripts | Loads | Decision |
|---|---|---|---|---|---|---|---|---|
| `RunSound` | 9119194321 | Slee Air Compressor 1 (SFX) | https://create.roblox.com/store/asset/9119194321 | 20.93 s | 0 | none | yes | STATIC ASSET |
| `AirSound` | 9120066422 | Tire Deflate 3 (SFX) | https://create.roblox.com/store/asset/9120066422 | 7.52 s | 0 | none | yes | STATIC ASSET |
| `BlastSound` | 9120066240 | Tire Deflate 2 (SFX) | https://create.roblox.com/store/asset/9120066240 | 0.80 s | 0 | none | yes | STATIC ASSET |
| `PopSound` | 9119236749 | Small Explosion 1 (SFX) | https://create.roblox.com/store/asset/9119236749 | 2.25 s | 0 | none | yes | STATIC ASSET |
| `HissSound` | 9113046623 | Aerosol Spray Can 4 (SFX) | https://create.roblox.com/store/asset/9113046623 | 1.14 s | 0 | none | yes | STATIC ASSET |

`HissSound` was already in the game (the tire gauge uses it).

The pump, the gauge, the nail and the cut are **not from the Toolbox**. They are our own models, made with `art/tools/pump.py` and `pump_export.py` and uploaded to group 225192202 as model 78763878034057. The inserted import had no scripts.
It was deleted after the parts were copied. Meshes: 132482092374350 (pump), 73896518438611 (gauge), 126548233807911 (needle), 128577450987965 (nail), 137258489119040 (cut). Texture: 110860279741547.

Limits: the sounds were chosen by measuring loudness and timing, nobody has listened to them yet. Loading was checked in Studio only, not on a live server.

## Courier sounds (2026-12-28, Aizu + Claude)

| Asset | ID / URL | Creator | Descendants | Scripts by class | Script paths | Dependencies | Decision |
|---|---|---|---|---|---|---|---|
| Trailer door 3 (`DoorUp`) | [9120273070](https://create.roblox.com/store/asset/9120273070) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId only | **APPROVED FOR TESTING** |
| Trailer door 5 (`DoorDown`) | [9120273047](https://create.roblox.com/store/asset/9120273047) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId only | **APPROVED FOR TESTING** |
| Carton 2 (`PickUp`) | [9113578867](https://create.roblox.com/store/asset/9113578867) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId only | **APPROVED FOR TESTING** |
| Box slide 18 (`PutDown`) | [9113721413](https://create.roblox.com/store/asset/9113721413) | ProSoundEffects | 0 (one Sound) | 0 / 0 / 0 | none | SoundId only | **APPROVED FOR TESTING** |

- All four load (`ContentProvider` Success) and are public. They were inserted into `ServerStorage.AssetReview.CourierSounds`, checked, and that folder was deleted afterwards.
- They live in `ReplicatedStorage.Shop.CourierSounds`. Only a short part of each file is played.

Limits: the parts were chosen by measuring loudness and timing, nobody has listened to them yet. Loading was checked in Studio only, not on a live server.

## Voice recordings (2026-12-26, Pandu + Claude)

**Not from the Toolbox.** Made by us with a paid ElevenLabs plan (see [CREDITS.md](CREDITS.md)) and uploaded to group 225192202. They are plain sounds, so there are no scripts or descendants to inspect.

| Voice | ElevenLabs voice | Sound id | Length | Clips in it | Moderation | Decision |
|---|---|---|---|---|---|---|
| `Male_Tired` | Brian | 130335088991399 | 172.6 s | 69 | Rejected | not used in the game |
| `Female_Tired` | Sarah | 114737704098789 | 178.2 s | 69 | Approved | STATIC ASSET |
| `Male_Nervous` | Liam | 83093375034271 | 171.8 s | 70 | Approved | STATIC ASSET |
| `Female_Nervous` | Jessica | 129395585847365 | 179.3 s | 69 | Approved | STATIC ASSET |
| `Male_Chatty` | George | 113376172359972 | 174.2 s | 69 | Approved | STATIC ASSET |
| `Female_Chatty` | Alice | 75225490619032 | 182.8 s | 69 | Approved | STATIC ASSET |
| `Male_Curt` | Callum | 126535397846607 | 175.0 s | 69 | Rejected | not used in the game |
| `Female_Curt` | Lily | 109857303250287 | 172.5 s | 69 | Approved | STATIC ASSET |
| `Male_Shopper` | Chris | 87682967400909 | 100.7 s | 62 | Approved | STATIC ASSET |
| `Female_Shopper` | Matilda | 130331568453224 | 109.2 s | 62 | Approved | STATIC ASSET |
| `Male_Phone` | Eric | 110678738651080 | 48.9 s | 30 | Approved | STATIC ASSET |
| `Female_Phone` | Laura | 126816472584473 | 50.6 s | 30 | Approved | STATIC ASSET |
| `Radio` | Daniel | 136404933117653 | 296.0 s | 90 | Approved | STATIC ASSET |
| `Owner` | Bill | 118097106610572 | 66.3 s | 21 | Approved | STATIC ASSET |
| `Stranger` | River | 126721485310048 | 59.0 s | 35 | Approved | STATIC ASSET |
| `Supply` | Roger | 74936355505986 | 4.7 s | 2 | Approved | STATIC ASSET |
| `Gacha` | Callum | 130123502024464 | 26.3 s | 10 | Approved | STATIC ASSET |
| `Opening` | none, recorded by Damos (team) | 88852302380205 | 42.2 s | 11 | Approved | STATIC ASSET |
| `Guest` | Liam and Jessica | 129251491971178 | 60.2 s | 18 | Approved | STATIC ASSET |
| `Female_Grandma` | Lumi (Google Gemini, not ElevenLabs), since 2026-12-27 | 95744666697795 | 143.2 s | 59 | Approved | STATIC ASSET |
| `Female_Grandma`, old | Grandma Rachel | 135718158884664 | 111.8 s | 44 | Approved | only in `TemplateBackups["2026-12-27_BeforeGeminiGrandma"]` |
| `Male_Grandpa` | Spuds Oxley | 101437344341204 | 73.7 s | 39 | Approved | STATIC ASSET |

**Two files were rejected by moderation** (`Male_Tired`, `Male_Curt`). The words are the normal customer lines, the same as in the approved female versions. We do not know which clip it was. On
Pandu's request both were uploaded once more (104669944060839 and 111901996109954) and rejected again without a reason. Do not try a third time. Nothing in the game uses them. Only the group owner can appeal.

`Radio` was uploaded twice: 74327384383138 (Approved) misses four calm lines and is not used any more.

The earlier free-plan recordings (six long files and 28 short ones, all Approved) are out of the game. Their ids are on the sounds in `ServerStorage.TemplateBackups["2026-12-26_VoiceLinesFreePlan"]`.

Limits: loading was checked in Studio only, not on a live server.
