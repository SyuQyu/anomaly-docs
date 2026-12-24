# Monster motion: how the 23 monsters move

Gameplay place, built 2026-12-24 (Aizu + Claude). Saved v915 and v928, not published. Same method as the NPC clips in
[NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md), with own poses and gaits for monsters.

## What there is

- **21 scare figures** in `ReplicatedStorage.Shop.AnomalyCctv.Monsters`: six new clips each (126 in total): `Idle`, `Stalk`, `Walk`,
  `Run`, `Hit`, `Jumpscare`. `Sit` uses the idle.
- **`Lurker` and `BackLotMonster`** in `ServerStorage.AnomalyTemplates`: same bodies as `Monster_06` and `Monster_08`, so they share those
  clips. They also have their own `Creep`, `Roar`, `Stumble`, `Twitch` and (Lurker) `Rush`.
- All clips are generated and uploaded to group 225192202. The IDs are attributes on `NpcMotionAuthoring.MonsterClipIds`.

## Where things are (`ServerStorage.NpcMotionAuthoring`)

| Module | Job |
| --- | --- |
| `MonsterSpec` | **The feel of every monster.** Change this, not keyframes. `LIST` (per figure), `ACTS` (Creep, Rush, Roar, Stumble, Twitch). |
| `MonsterPose` | Turns numbers (Lean, Hunch, HeadDown, arm Flex / Out / Elbow, Curl) into a pose. |
| `MonsterGait`, `MonsterIdle`, `MonsterShot` | Walks and runs, standing, and one-time moves (hit, jumpscare, roar). |
| `MonsterOdd` | Bodies that don't walk normally: `Wrapped` (Pocong, hops), `Hanging` (Krasue), `Crawling` (Tuyul), `Flying` (Manananggal). |
| `BuildMonsterMotion` | `Clip(model, clip)` and `Act(model, cast, act)`. Both return the sequence, its speed reference and its step length. |
| `MotionPreview` | Draws poses side by side in Edit. Call `Clear()` when done. |

## To change a monster

1. Edit `MonsterSpec`.
2. Build from a fresh `:Clone()` of the folder (modules are cached) and look at it with `MotionPreview.Sheet`.
3. Upload as a **new** asset. `UpdateTarget` would change the live game before a publish.
4. Put the ID on the model's `Animations` (or `Acts`), and the returned numbers on `<Clip>Reference` and `<Clip>Step`.

**Reference** is the speed (studs per second) at which the feet don't slide. **Step** is the distance between two footsteps.
`RunnerController` and `DoorRamController` read both, so a new run with an old reference makes the feet slide.

## Tested in Play (solo, PC)

- All 126 clips load. All 21 figures run at the player and scare at the screen. Door ram with `Monster_08`, camera stare, camera chase.
- `Lurker` and `BackLotMonster`: all 21 tracks load. `Lurker` was moved by hand at 13 (`Rush`) and 9 (`Creep`) studs/s: playback 0.96 and
  a reference of 9.02, so the feet match the floor.

## Not tested / open

- Phones, co-op, a full night, the camera stare with every figure.
- `BackLotWatcher` is off (`AnomalyConfig.DIRECTOR.DISABLED`, team decision v704), so its real event was not run. `Lurker` is off too, except
  for the generator chase (`ON_CALL`, v966). That chase was tested in Play.
- **Found on the way:** the generator chase (`GeneratorService`, `CHASE_CHANCE`) calls `Force("Lurker")`. Because `Lurker` is off, nothing
  happens, and it also uses up that generator's one scare. **Fixed 2026-12-24:** while `Lurker` is off,
  the normal generator scare plays instead. **Since v966 the chase itself is back** (owner decision). See
  [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md).

Backups: `ScriptBackups.2026-12-24_BeforeMonsterMotion`, `2026-12-24_BeforeLurkerMotion`.
