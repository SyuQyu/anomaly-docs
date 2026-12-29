# Scare director: one visitor per night, a scare budget, and the new scares

Gameplay place, built 2026-12-23 (Aizu + Claude). Saved v907, **not published**. This is package A + B + C of
[JUMPSCARE_PLAN.md](JUMPSCARE_PLAN.md), plus two scares the owner asked for: the **door ram** on the cameras and the
**rat** at the trash.

## The rule for every scare

**Ask `ServerScriptService.ShopSystem.ScareDirector` first.** Don't roll your own timer and don't pick your own figure.

```lua
if ScareDirector.Take(player, "Medium") then
	Remote:FireClient(player, "MyScare", ScareDirector.Visitor())
end
```

| Call | What it does |
| --- | --- |
| `Visitor()` | Tonight's figure. Also on `ReplicatedStorage.Shop.State`, attribute `Visitor`. |
| `Can(player, level, kind)` | May this scare happen now? |
| `Take(player, level, kind)` | `Can` plus `Spend`. |
| `Spend(player, level, kind)` | Counts a scare that already happened. |
| `Scene(player)` | Takes a medium scare and returns its ending, or nil. |
| `Ending(player)` | Picks an ending. Never the same one twice in a row. |
| `Calm(player)` / `Alone(player, radius)` / `Active()` | In the quiet time after a loud scare / nobody near / a real shift is running. |

It always says no during the tutorial and when no shift is running.

## The budget (`ReplicatedStorage.Shop.ScareConfig`)

| Level | Per night | Gap | From customer | Used by |
| --- | --- | --- | --- | --- |
| Quiet | 8 to 12 | 40 s | 1 | Watcher, footsteps behind you |
| Critter | 2 | 120 s | 1 | the rat |
| Medium | 3 to 4 | 180 s | 1 | box, bin, door, generator, ceiling drip, under the car, window peek, NPC scares, three blinks, closer on camera |
| Loud | 1 (2 on the last night of Hard) | 240 s | 1 | the lunge, the camera stare, the door ram |

- **Night 1 is soft** (`FIRST_NIGHT`, since v907): loud only on 15% of first nights, medium 0 to 1, quiet 2 to 4, random events 40% as
  often. Customer clues are not reduced.
- At least 25 s between any two scares. After a loud one: 90 s of nothing.
- The loud scare is picked at random each night from `PLAN = { "Ram", "Lunge" }` (since v906). If the planned one has not happened by 75% of the
  customers, either may play.
- `Payoff` (wrong release), `Prank` (paid) and `Cctv` are free: they don't count. `Prank` and the admin panel keep a random
  figure.
- Endless mode counts four customers as one night.

**Endings:** Lunge 30, Nothing 35, Late 20, Passer 15 (weights). Lunge only while the loud one is left.
- `Nothing`: silence for 2 s, then the shop comes back.
- `Late`: a dusty handprint on a wall you are looking at, or a lamp that sputters.
- `Passer` (replaced `Stand` on 2026-12-29, see below): the visitor walks across, 13 to 22 studs ahead.

**No pop-ups (owner, 2026-12-29).** `Stand` made a figure appear out of nothing, fade out, and play `HorrorSounds.Cut`, which sounds like a
toy gun. It is gone, and no script uses `Cut` any more. Don't bring it back. A figure must come from somewhere and leave to somewhere.
- `ShopClient.PasserController` (numbers in `ScareConfig.PASSER`): it looks for a place you can't see (behind a wall or a car), walks from there
  through your view and leaves behind another wall. Lamps near it go out and come back. It turns its head to you halfway. Come within 9 studs
  and it runs away. When there is no hidden route, the ending is `Nothing`.
- The main strike (`HorrorController`, `HorrorShared.LUNGE`): the screen goes dark for 0.45 s with a low sound, then the face is there. The figure
  waits under the floor before that, so it never shows too early. The camera aims at the face mark (attributes on the template), and the HUD is
  hidden with `HudCover.Set("Scare", ...)`.

## Figures only with an anomaly customer (owner decision 2026-12-23)

- Camera figures, the door ram and the neck scares only happen while an anomaly customer is there and not decided yet.
- **A new camera figure:** put `AnomalyPresent = true` in its `Requires`. Other code asks `AnomalyDirector.AnomalyPresent()`, or
  `AnomalyDirector.IsAnomaly(model)` for one customer.
- `AnomalyDebug` and the admin panel skip this rule, so you can still test at any time.
- Scares in the room (door, box, window, watcher, blinks) don't need an anomaly customer, but since 2026-12-26 they stay away from normal ones. See the next section.
- Since v906 medium and loud scares can start with customer 1 (owner decision). They used to start with customer 2.

## Calm while a normal customer is there (Aizu's rule, 2026-12-26, saved v1057)

Everything weird belongs to the anomaly. A player who sees something ghostly next to a normal customer would blame that customer.

| Who is on the lot | Weird events and scares |
| --- | --- |
| Nobody | allowed |
| Anomaly car customer | allowed |
| Normal car customer, not decided yet | **held back** |
| Normal car customer, released or quarantined (`Leaving`) | allowed again |
| Normal car customer, turned away in the talk | held back until the car is gone |

- `AnomalyDirector.NormalPresent()` is the only place that knows. It is server only. Never put it in an attribute or send it to a client, it would give the answer away.
- `ShiftService.serve` calls `AnomalyDirector.Expect(spec)` before the car drives in, so the calm starts on the road and not at the parking spot. `Expect(nil)` clears it.
- **Scares:** `ScareDirector.Can`, `Take` and `Scene` answer no by themselves (`ScareDirector.Hushed()`). Nothing to do for a new scare.
  - Levels in `ScareConfig.ORDINARY` (the rat) are not held back.
  - `Can(player, level, kind, true)` asks only for the budget. The jack uses it: it slips, but `HorrorService.Scare` shows no figure.
- **Random events:** put `NotWithNormal = true` in the `Requires` of every new weird event. It is not picked with a normal customer, and it ends when one arrives.
  Leave it out only for ordinary bad luck (`PowerFailure`, `CeilingDrip`, `FalseAlarm`).
- `ScareService.Settle()` clears what a player already sees or hears: footsteps, waiting blinks, the watcher, the handprint. It is sent for **every** arriving customer, so it tells nothing.
  A three blinks scare that already started plays to its end (a few seconds).
- `AnomalyDebug`, `ScareDebug` and the admin panel skip the rule.
- Walk-in shoppers are not covered.

## The new scares

| Scare | When | What happens |
| --- | --- | --- |
| **Door ram** (loud) | Watching the cameras for 3 s or more, back door closed, back lot empty, power on. 65%, and always on the second try. | The monitor switches to the back lot. The visitor walks out of the dark, stops, stares, then sprints and hits the back door three times. On the last hit the door flies open and **the power goes out**. The feed dies, the laptop closes, it screams from the open door, footsteps run through the dark shop, and something pounds on the office door. |
| **Rat, bin** | Throwing a bag in a bin. 50% every time (owner decision 2026-12-24), with a much louder bang. | The bin rattles, goes silent, and a rat leaps at your face, drops and runs away. |
| **Rat, bag** | Picking up a bag after you met the rat. 25%. | Two rats shoot out from under it. |
| **One step too many** (quiet) | You stop walking while alone. | One step behind you. Later two, then three, and closer. |
| **Three blinks** (medium) | Alone, looking down a long space. | Lights sputter, then go out: it stands far away. Out again: heavy steps in the dark, and it is halfway. Out a third time: it runs past you and is gone, or it runs at you and strikes (`HorrorShared.KINDS.Rush`). It only moves while the lights are out. |
| **Closer every time** (medium) | The fourth look at the `UnknownFigure / CloserEachTime` camera. | The monitor switches to the office and turns to you: it stands behind your chair. Close the laptop: silence, then breath right behind you. If the night's strike is still left (`ScareDirector.Strike`), it hits. If not, heavy steps walk away and something knocks. |
| **Don't stare** (loud, v1022) | Looking too long at the customer who crawls to you at the tire. Always. | The customer jumps at your face. Never the visitor. It does not ask first, it only tells the director (`Claim`). Details: [TIRE_FEET_HANDOFF.md](TIRE_FEET_HANDOFF.md). |
| **Generator chase** (medium, v966) | Holding "Repair generator" the first time after it broke. 30%. | It roars far away, then runs at you with heavy steps. It grabs you or you shove it away. Always `Lurker`, not the visitor. Only the generator calls it (`AnomalyConfig.DIRECTOR.ON_CALL`). |

In co-op, only the player at the monitor sees the door ram figure. Everybody hears it and loses the power.

## Camera stare (`ScareConfig.LENS`)

The example for every later scare: **cause, warning, way out, real place, result**. Only an anomaly starts it
(`UnknownFigure`, variant "Standing", `Lens = true` in `AnomalyCatalog`).

| Step | Time after you start watching | What the player sees |
| --- | --- | --- |
| Back | 0 s | A figure far away with its back to the camera. |
| Turn | 3.2 s | It slowly turns its head. The camera follows it, the shop goes quiet, a heartbeat starts. |
| Closer | about 7 s | The picture breaks up and it walks toward you. |
| Empty | about 10.7 s | Nobody there. Last moment to leave. |
| Hand | about 11.7 s | A hand covers the lens, then slides off. A figure without hands gets a blackout instead. |
| Face | about 13.8 s | Its lit face is right there. Loud ending: it screams and hits the camera. Quiet ending: it only stares. |
| After | | That camera is dead for `BROKEN` (45 s). |

- The server decides (`armStare`, `reachLens`, `breakCamera` in `AnomalyDirector`). The client only plays `LensTurn` and
  `LensHand` from the `Scare` remote. Loud needs `ScareDirector.Take(player, "Loud", "Lunge")`, otherwise the ending is quiet.
- Leaving after the turn counts as escaped: that figure won't start again for that player.
- Figure spots per camera are in `LENS.SPOTS`. If a camera moves, check that its spots are still in view and not behind the
  site map panel (bottom right).
- Sounds use the `Slam` channel. `ScareStage.OpenChannel` turns its effects on, `CloseChannel` turns them off after `STAGE.TAIL`.
- Each jump closer plays one entry of `BURST_MIX` (four, growing) over the static bed `BED`. The camera dies with `BREAK`.
- **Electric sound only in `BREAK`, once** (owner decision 2026-12-23). The jumps are static and a low hit, no zap.
- `Kit.Glitch` turns on a grey, high-contrast filter that makes dark faces black. Keep it short at the hit (`GLITCH`).
- Don't use `HorrorSounds.Cut` for a camera: it is a cartoon "losing a life" sound, and the owner heard a toy gun.
- The old `HorrorShared.KINDS.CctvStare` pop-up is not used any more.

### Ending two: it runs at you (`LENS.CHASE`, `ScareConfig.RUNNER`)

On `CHASE.CHANCE` (55%) of the loud endings the scene goes on after the camera breaks. Times are after the scream on the camera.

| Step | Time | What the player sees |
| --- | --- | --- |
| Close | about 1 s | The laptop closes by itself. |
| Silence | `HUSH` 1.7 s | All ambience is off. Prompts are off for this player. |
| Run | about 1.7 s | Heavy steps from the far end of the garage, louder each step. The player can still walk. |
| Door | `LOCK_LEAD` before the door | The office door slams open and the view snaps to the figure. |
| Hit | `CATCH` 5.6 studs away | The face fills the screen and keeps coming closer. Scream, hit. `HOLD` 0.85 s. |
| Gone | | Black for `BLACK`, then a heartbeat. The door stays open. |

- **Server:** `planChase` finds a path from one of `CHASE.STARTS` to the player when the figure turns its head. No path, or a lockdown:
  the normal ending plays. `burstDoor` opens the real office door for everyone, timed from the route length and `RUNNER.SPEED`.
- **Client:** only the watching player sees and hears the runner. After the last path point it goes straight to where the player is.
- If the office door or the garage layout moves, update `CHASE.GATE` and `CHASE.STARTS`.
- **Loudness:** the channel's limiter squeezes everything to about the same level, so steps start low (`STEP_FAR`) and the hit gets
  `LIFT` (1.35) on the channel. It peaks at about 90%. Don't go above 1.5.
- A second scare with a runner should call `RunnerController.Run(monster, route)`, not copy it.

### Faces right at the screen

`ScareStage.FaceAt(actor)` gives the face as a CFrame and `FaceGap(actor, fill)` the distance where `fill` of the face height fits on the
screen, never so close that the camera cuts into it. Each figure in `AnomalyCctv.Monsters` has these attributes:

| Attribute | Meaning |
| --- | --- |
| `Face` | CFrame of the middle of the face, relative to the bone. Its front looks out of the face. |
| `FaceBone` | The bone that really moves the face. Mostly `Head`, but Pocong uses `Spine2` and Tuyul `Spine1`. |
| `FaceTall` | Height from brow to chin in studs. Bigger = the face stays further away. |
| `FaceClear` | How far the nose or snout sticks out in front of `Face`. |
| `FaceLight` | Brightness factor. Dark figures need more (Manananggal 5), white ones less. |

- **A new figure needs these too.** Without them the code guesses from the Head bone.
- The face light (`RUNNER.NEAR_LIGHT`) is switched on when the view locks on the door, not at the hit: the engine needs a moment to
  update a light that moves, and the face stayed black. Keep its range short.

## Where the code is

| Script | Job |
| --- | --- |
| `ReplicatedStorage.Shop.ScareConfig` | All numbers. |
| `ShopSystem.ScareDirector` | Visitor, budget, endings. |
| `ShopSystem.ScareService` | Rat, footsteps, blinks (server side), test hook. |
| `ShopSystem.DoorRamService` | When the ram may start, door and generator timing. |
| `ShopClient.ScareController` | Endings, footsteps, blinks, closer, rat (client side). |
| `ShopClient.PasserController` | The figure that walks by (`Run`) or runs off (`Leave`). |
| `ShopClient.DoorRamController` | The whole ram sequence. |
| `ShopClient.LensController` | The camera stare. |
| `ShopClient.RunnerController` | The figure that runs at the player (ending two of the camera stare). |
| `ShopClient.ScareStage` | Shared helpers: loud channel, sound layers, actor, lamp, head aim, face position, floor. |
| `HorrorController.Kit` | Shared pieces: `Prepare`, `Stand`, `Duck`, `Flicker`, `Shake`, `Fade`, ... |
| `CCTVController` | New: `Track` / `Release` (camera follows a point), `Lock`, `Cut`, `Alert`, `SwitchTo`, `View`. |

Instances: remote `Shop.Remotes.Scare`, sounds `Shop.ScareSounds`, models `Shop.ScareRat` (runs), `Shop.ScareRatFace` (leaps) and
`Shop.ScareHandprint` and `Shop.ScareLamp` (light in front of a face).

**Sound of the door ram** (`ScareConfig.RAM.MIX`)
- Everything plays on its own SoundGroup, `SoundService.Slam` (equalizer, hall reverb, limiter). `DoorRamController` turns those
  effects on when a ram starts and off when it ends, so they cost nothing the rest of the night.
- Each line is `layer(folder, sound, volume, speed, start)`. `start` skips the silence at the beginning of a file, so the loud
  part lands on the hit.
- Too loud or too quiet overall: change `Slam.Volume`. The last bang peaks at 97% of the maximum, so don't raise
  `Limiter.GainMakeup` above 6.5: it was over 100% at 8, and that crackles.
- Never put a ram sound on `Ambience` or `Mechanical`. Those are muted during the ram.

**Power cut sound** (`ScareConfig.POWER_CUT`, `ShopClient.PowerCutController`)
- Plays on every client when the generator's `Running` attribute turns false: zap, breaker clunk, dying hum.
- The ram calls `Hold(true)` and plays it itself on the `Slam` channel, after the last bang.

**Good to know**
- Hovering figures (Krasue, Manananggal) use the attribute `FloatStuds` on their template.
- `HorrorController.Kit.LightFace` puts the light **inside** the head, so on a dark camera the face stays black. The door
  ram moves the light in front of the face (`RAM.LIGHT.FRONT`).
- Garage walls have a see-through decal sheet in front of them. A decal on a wall must check for the solid wall behind it
  (`backed` in `ScareController`).
- `GeneratorService` now also turns the lamp tubes dark in a blackout (`GeneratorConfig.TUBE_OFF`). They used to keep glowing.

## Monster bodies

**Since v915 all their clips are new.** See [MONSTER_MOTION_HANDOFF.md](MONSTER_MOTION_HANDOFF.md). The notes below are history.

- All 21 figures plus `Lurker` and `BackLotMonster` had the frozen-hips fault, not only the six `Monster_*` / `Killer_*`. All
  are repaired with new uploads. Old IDs are in the backup (`Ids_*`).
- 13 figures with legs have a new `Stalk` walk (attribute `StalkReference` holds its speed). Pocong, Jiangshi, Krasue,
  Manananggal, `Kuntilanak` and `KuntilanakMerah` don't; they use their normal walk.

## Testing in Studio

`ServerStorage.ScareDebug` is a BindableFunction that only works in Studio Play, on the server (`player` may be nil):

```lua
local d = game.ServerStorage.ScareDebug
d:Invoke("Ram")
d:Invoke("Steps")
d:Invoke("Blinks")
d:Invoke("Rat", nil, "Bin", position, object)
d:Invoke("Ending", nil, "Face", "Passer")
d:Invoke("Go", nil, "Nothing")
d:Invoke("Go", nil, "Lunge")
d:Invoke("Closer")
d:Invoke("Visitor")
d:Invoke("Can", nil, "Medium")
d:Invoke("Book")
d:Invoke("Plan", nil, "Lunge")
game.ServerStorage.AnomalyDebug:Invoke("CctvStare", "Killer_08")
game.ServerStorage.AnomalyDebug:Invoke("CctvChase", "Killer_08")
```

`Go` plays the three blinks at once with the ending you give. `Blinks` only arms it: it still asks the budget, so at the start of a night nothing happens.
`Ram`, `Steps`, `Go` and `Rat` skip the budget. For the ram, first open the cameras on the laptop and close the back door.
`CctvStare` puts the figure on the camera you are watching (cashier camera if none) and always plays the loud ending. The admin
panel button "Scare: Cctv Stare" does the same.
`CctvChase` is the same with the run at the end ("Scare: Cctv Chase"); `CctvStare` never runs.

**Studio goes silent while you test? That is not a game bug.** Studio has "Only Play Audio from Window in Focus" on, so it mutes
the game as soon as another window is in front. The Studio log shows it as `muteAllChannels(true)`.

## Tested (solo, Play in Studio)

- Ram: started by itself from watching the cameras; pictures of the walk, stare, hits and blackout; leaving the laptop
  halfway; a player who is not at the laptop; refused in the tutorial. Power and door change exactly on the last hit.
- Blackout: all lamps and tubes dark, and back to normal when the power returns.
- Rat: a real bag from a car, carried and thrown in the bin. Pays once, second rat blocked by the gap. Bag rats clean up.
- Budget: nothing before customer 1, medium and loud from customer 2 (customer 1 since v906), all blocked for 90 s after a loud one, 400 endings
  without a repeat.
- Closer: four looks at customer 1 do nothing; at customer 2 it moves to the office camera. (The final camera angle and
  the laptop shape were checked by sending the scare directly.)
- All endings, the ceiling drip and the look under the car, checked by picture or log. Nothing left behind, no script errors.
- Camera stare: both endings, all five cameras, a figure without hands, switching away in time, camera recovery, clean-up.
- The run ending: killer, ghost, floating head, door open and closed, player walking into the garage, dying during the run.
- The face at the screen: pictures with all 21 figures.

- 2026-12-29: Passer (a route in 19 of 28 spots of the shop), coming close (it runs and is gone in about 1 s), blinks with both endings, laptop
  closing quiet and loud, the strike with all 21 figures, the run. The strike is 3 to 5 dB louder than the steps before it.

## Not tested

- **Only the door ram was heard by the owner** (the first version: "good", but too quiet). The other scares were only checked for
  loading and timing. They still use the quieter `Horror` channel.
- Two or more players, real phones, and a full night from start to finish.
- The second loud scare on the last night of Hard, and Endless mode.
- The Roblox maturity questionnaire: the owner should answer it again before publishing, since the scares are stronger now.

Backups: `ServerStorage.ScriptBackups.2026-12-23_BeforeScarePackage1` , `2026-12-23_BeforeLouderRam`,
`2026-12-23_BeforePowerCut`, `2026-12-23_BeforeLensStare`, `2026-12-23_BeforeLensChase`, `2026-12-23_BeforeChaseFast` `2026-12-26_BeforeNormalCalm` and
`2026-12-29_BeforePasser`.
