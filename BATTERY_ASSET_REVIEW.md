# Battery replacement: Creator Store asset review (2026-11-30, Aizu + Claude)

Gameplay place 82609083848662. Nothing published. This covers the brief "Battery Replacement: real 3D toolbox asset
integration": replace the placeholder battery, nut and wrench with free Creator Store models, after a script audit.

## 1. How the search was done

- The Roblox Studio MCP has no Toolbox panel. It has `search_asset` (searches the Creator Store, filter `free`) and
  `insert_asset` (inserts an asset by ID). Both were used. The Toolbox's own "contains scripts" badge is not exposed
  through the MCP, so it could not be read.
- Every candidate was inserted into `ServerStorage._BATTERY_ASSET_REVIEW`, where scripts never run. Nothing from a
  third-party asset was `require`d, `loadstring`ed or executed. No `InsertService` / `LoadAsset` code was written.
- Queries run (Creator Store, free):
  - Model: `car battery`, `12v battery`, `battery terminal clamp`, `ratchet wrench`, `socket wrench`, `spanner`,
    `low poly wrench`, `hex nut bolt`.
  - MeshPart: `car battery`, `battery`, `wrench`, `ratchet`, `hex nut`.
- Not searched: "battery hold-down bracket", "battery tray", "10mm ratchet", "automotive ring spanner".
- `battery terminal clamp` returned no clamp at all (engines, guns, unrelated props).

## 2. Security audit

For each inserted asset, all descendants were walked recursively. The scan counted `LuaSourceContainer` (Script,
LocalScript, ModuleScript), checked for remotes, bindables, values, tools, packages, ClickDetectors, ProximityPrompts
and sounds, and listed every class.

- **Script found in 1 of 22 assets:** 117368020896562 (3 ModuleScripts, a procedural generator). It was rejected and
  deleted. No script was stripped to "clean" an asset.
- **No other runtime objects:** none of the 22 contained remotes, bindables, values, tools, packages, ClickDetectors,
  ProximityPrompts or sounds.
- **The insert tool's sandbox flag:**
  - The insert tool said "sandboxed" on 11 assets.
  - In this batch, every flagged asset contained `UnionOperation`s, and no unflagged one did. Only one flagged asset
    (117368020896562) had scripts.
  - So the flag tracks unions here, not scripts. That is an observation from this batch only, not a guarantee.
- After integration, the bay template, the new wrench and the 3 kept originals were scanned again: **0 scripts**.
- What this does and does not show: the checks above were run. They do not prove an asset is "completely secure".
- Triangle counts: not available through the MCP, so not measured.

## 3. Candidates

### Selected

| Asset | ID | Creator | Scripts | What it is | Used as |
|---|---|---|---|---|---|
| Car Battery | [5925343657](https://create.roblox.com/store/asset/5925343657) | BMWM3Competition | 0 | 1 textured MeshPart ("MAX POWER", grey lid, real posts) | `BatteryBay.Battery.Body`, scaled x1.58 to 1.30 x 0.80 x 0.65 studs |
| Spanner/Wrench | [8467636587](https://create.roblox.com/store/asset/8467636587) | Oskarster | 0 (sandbox flag: unions) | Combination wrench: 12-point ring + open end, union + 44 MeshParts | `RepairAssets.BatteryWrench`, union only, x0.75, 1.34 studs long; the 44 MeshParts (engraved text "NEDSON / BUILT BY OSKARSTER") were removed |
| its a nut | [14712768880](https://create.roblox.com/store/asset/14712768880) | caesuicat | 0 | 1 hex nut MeshPart | `NegNutHex` / `PosNutHex`, 0.133 x 0.07 x 0.115 |

The selected parts carry `SourceAssetId` / `SourceCreator` attributes, so the credit stays with them.

### Not selected

| ID | Name | Creator | Scripts | Why not used |
|---|---|---|---|---|
| 117368020896562 | Car Battery | cube3D | **3 ModuleScripts** | **Rejected: contains scripts** |
| 174885833 | Bosch Car Battery | MIK0_San | 0 | Real brand logo |
| 103077976168581 | Car Battery | tycoonlover7 | 0 | 10 primitive parts, no better than ours |
| 10481515946 | Used Car Battery | PixelTraitor | 0 | Blocky, wrong proportions (3.7 studs) |
| 945971321 | Car battery | Mister_Thomas | 0 (flag: unions) | Look |
| 13083376506 | Car battery | Droopyquail3943 | 0 | Runner-up (black case, red/blue caps, 10 parts) |
| 14118876661 | Car Battery | DerAKinga | 0 | Plain white block |
| 119782455838223 | 12V Battery | Thatboatguy_Jaxen | 0 (flag: unions) | Marine battery label |
| 120256966323498 | 65Ah BATTERY | Ulanovskk | 0 (flag: unions) | Look |
| 12189971975 | Verity Battery | Dev_Jar | 0 (flag: unions) | Bright yellow branding |
| 221836526 | Miyazu Garage Socket Wrench Set | Shutokou | 0 (flag: unions) | Its ratchet is built from primitive cylinders and looked stubby |
| 2794645256 | Socket Wrench Set | Vxntrue | 0 (flag: unions) | Same style as Miyazu |
| 6204239765 | Wrench | turohabaneero | 0 | Listed as a Fallout 4 game rip (IP risk) |
| 13381192905 | torque wrench | 3Poloskiii | 0 (flag: union) | Blocky |
| 14333053 | First realistic spanner | FfHarryDude | 0 | Primitive, white |
| 11028531835 | Wrench | BamBaLailok | 0 (flag: union) | Plain union |
| 8385804934 | Wrench | SANDEMC | 0 | Runner-up (plain double open-end) |
| 3468493997 | Wrench | BuilderDemo7 | 0 | "From DPL": source unclear |
| 13755568644 | Bolt | TroVe_b0ii | 0 | Hex bolt with shank; a nut fits the clamp better |

All were removed from `_BATTERY_ASSET_REVIEW`. Only the 3 selected originals are kept there, for reference.

## 4. What was not found or not replaced

- **Terminal clamps:** no free model exists. The clamps are still our parts (clamp ring, ear, boot), recoloured to dull
  lead grey (Metal) and moved onto the mesh posts.
- **Positive cap:** the battery mesh has none, so the red cover is still our box.
- **Hold-down bracket:** not added. It would have to be removed in Step 03, which is not built yet.
- **Battery tray:** kept as it was (diamond plate tray + lips).

## 5. Integration (what changed in Studio)

- `ServerStorage.RepairTemplates.BatteryBay`:
  - `Battery.Body` (the mesh) is welded to `Battery.Case`. `Case` is now invisible but keeps `CaseJoint`, so Steps 03-04
    can move the whole battery.
  - `Label`, `NegPost` and `PosPost` are hidden; the posts were moved under the mesh posts at (±0.51, -, -0.165).
  - `Lid` is invisible, cut to the mesh top (y 0.767). Its +/- marks sit beside the posts.
  - Clamps, ears, boots, nut slots and the red cover moved (±0.09, -0.095, +0.035) onto the mesh posts. Weld `C0`s were
    recomputed, so the server/client poses use the new home.
  - `CameraNeg` / `CameraPos` moved by the same offset.
  - `NegNut` / `PosNut` stay as invisible pose drivers. Each has a welded hex nut `*NutHex` that turns and rises with it.
  - `PosCable` now sags like the black cable.
- `ReplicatedStorage.Shop.RepairAssets.BatteryWrench`:
  - The wrench union, plus an invisible `Socket` (PrimaryPart): ring centre, local X = nut axis, handle along +Z.
  - The tire game keeps its own `Wrench`.
- **Scripts:**
  - `ProcedureShared.BATTERY.NUT_LOOK = "%sNutHex"`.
  - `ShopClientConfig.BATTERY_GAME.WRENCH_ASSET = "BatteryWrench"`. The dial is smaller: `DIAL_MIN/MAX_SCALE` 0.8 / 1.15
    (was 1 / 1.6).
  - `BatteryGameController` uses that wrench and glows the hex nut. Nothing else changed in the logic: server rules,
    stock, work order and scanner are untouched.
- **Backups:** `ServerStorage.ScriptBackups.2026-11-30_BeforeRealAssets` (bay template + the 4 scripts).

## 6. Test results (solo Studio Play, mouse; forced Saloon + DeadBattery, restored after)

| # | Test | Result |
|---|---|---|
| 01 | Battery fits the tray | Pass (1.30 x 0.65 on a 1.5 x 1.0 tray; also checked visually) |
| 02 | Clamps fit their posts | Pass (clamp centres on the mesh posts, checked top-down with markers) |
| 03 | Wrench aligns with the nut | Pass (ring around the hex nut; screenshots) |
| 04 | Rotation about the nut axis | Pass (wrench pivots on the nut; the hex stays centred on the nut, offset 0) |
| 05 | Clamp separates after loosening | Pass (- and + clamps ended exactly on `NegRest` / `PosRest`) |
| 06 | Cable moves when disconnected | Pass (beams follow the clamps; not judged for "natural" look) |
| 07 | Old battery lifts out without clipping | Pass on the Saloon (2026-12-01, Step 03 built): clears the tray, wing and wheel; set down flat on the floor. Other cars not tested |
| 08 | New battery aligns with the tray | Pass (2026-12-01, Step 04 built): set in exactly at the tray home (offset 0, yaw 0); wrong turn refused |
| 09 | No duplicate or lost battery | Pass: stock 2 -> 1 once, taken when the new battery is set in, not again by the step advance; cancel takes nothing and removes the new battery; repaired car resets to one battery |
| 10 | Polarity correct | Pass (2026-12-02, Step 05 built): - clamp on the + post refused, - before + refused, + then - accepted |
| 11 | Tightening feedback | Pass: torque gauge with green zone; under keeps going, over refused until backed off, green locks |
| 12 | Camera framing | Pass in the two close shots; normal gameplay camera only glanced at |
| 13 | Car appearance preserved | Pass (only the bay template changed) |
| 14 | No executable scripts | Pass by recursive scan (see 2) |
| 15 | Full procedure end to end | Pass for each step on its own; Step 05 ran through the real step advance to `Repaired`. A full shift with all five hands-on steps in a row is not yet run |
| 16 | Work order and scanner | Pass: diagnosis before, rescan after shows Electrical OK. The customer hand-over after that was not run |
| 17 | PC and mobile | PC mouse only. Touch, gamepad and phone **not tested** |

## 7. Open

- Steps 03-05 are built (2026-12-01 / 12-02). All five run as one by hand in a real shift, and BatterySignal shows
  inside the game (2026-12-02, see BATTERY_MINIGAME_HANDOFF.md).
- Roadster has a `BatteryMount` (2026-12-02; stowed when the hood shuts, clamp rests lifted). Estate stays on
  Hold E (no engine compartment in the van model), and Sedan isn't spawned.
- The positive cap and the clamps are still our own parts.
- Look on a real phone (dial size 0.8-1.15), and a second player.
