# Jumpscare rework: the figure lunges, twitches and screams in its own voice

Gameplay place, built 2026-12-16 (Pandu + Claude). This is the overhaul backlog Phase 2 item "Jumpscares feel stiff
and not scary; jumpscare sounds are generic". NOT saved yet, and not published.

## What was wrong (seen in Play before the change)

- **Pop, then glued.** The figure appeared 2.2–2.4 studs in front of the camera in one frame. After that it was locked
  rigidly to the camera, so it moved with your head like a sticker.
- **Face often missing.** The figure was only turned on the flat (yaw) axis. When you looked up or down you saw its
  hair, the top of its head or its dress instead of its face.
- **Same sound for every scare.** Almost every scare played `Sting` (APM "Brute Force Sting 3") with `Boom` on top,
  whatever the figure was.
- **Sounds not preloaded.** The first scare of a session could start late.

## What it does now

All of this is in `StarterPlayerScripts.ShopClient.HorrorController`: `popMonster` and `HorrorController.Play`.

**Movement**

- **Lunge.** The figure starts about 5.5 studs away (`From`) and a little to one side. It rushes in over 0.16 s,
  easing in, and overshoots 0.45 studs past its resting distance. Over the next 0.25 s it eases back to rest.
- **Arrival.** The screen punch (FOV), grade and glitch now land when the figure arrives, not when it starts moving.
  The sounds start at the beginning of the lunge.
- **Faces you.** The figure is pitched toward the camera (up to 35°), so its face shows even when you look up or
  down.
- **Twitch.** Once it moves, the head and body snap to a new small random tilt every 0.05–0.14 s (up to 9°).
- **Lag.** The figure follows a smoothed copy of the camera (`FOLLOW` 12), so it keeps a little weight when you turn,
  instead of being glued to the screen.
- **Stare first, sometimes.** In 40% of `Face` scares (`StareChance`), the figure stands still at `From` for 0.5 s.
  During that time the room goes silent, a whisper plays ("someone is here") and the figure plays its Idle clip.
  Then it lunges. `CctvStare` keeps its own reveal timing.

**Sound**

| Moment | Plays |
| --- | --- |
| Lunge starts | `Impact` (a random big hit), plus the figure's own voice |
| Figure's voice, ghosts (Kuntilanak, Pocong, WhiteLady and the others) | `GhostVoice` |
| Figure's voice, monsters and killers | `MonsterVoice` |
| When the figure leaves | The voice fades out over 0.8 s, then `After` (a breath) |
| Box, Bin and Generator build-up | A `Rise` (reverse noise with a hard end), timed to end exactly on the hit |

- Pools are lists of sound names in `HorrorShared.POOLS`. Any `playSound(name)` that gets a pool name picks one entry
  at random. The window peek's yank (`WINDOW.SOUND_OUT`) now uses `Impact` too.
- All horror sounds are preloaded together with the figures.

## Where things are

| What | Where |
| --- | --- |
| Tunables | `ReplicatedStorage.Shop.HorrorShared`: `KINDS` (new `StareChance`, `RiseSound`, and `From` on Grab), `POOLS`, `LUNGE` |
| New sounds | `ReplicatedStorage.Shop.HorrorSounds`, 17 entries, cloned from `Sting` so they keep the `Horror` SoundGroup: Rise1-3, Impact1-4, GhostScream1-3, MonsterScream1-3, After1-2, Braam (spare), StareWhisper |
| Old sounds | Still in the folder. `Prank` still uses `PrankScream`. `Sting`, `Hit` and `Boom` are no longer used by the figure scares. |
| Backup | `ServerStorage.ScriptBackups.2026-12-16_BeforeScareRework` (HorrorController and HorrorShared) |

## Tested (Play, 2026-12-16, fired with `HorrorService.Scare` from a temp Script)

| Scare | Result |
| --- | --- |
| Grab with Kuntilanak | Lunge logged frame by frame: about 4.4 studs at the start, closest at 0.16 s, then it settled back. The face was clearly visible and tilted. The ghost scream played and faded out. |
| Grab with Genderuwo | Horns and fangs show out of the dark. The body is dark by design. |
| Face (Genderuwo, WhiteLady) and Box (Pocong) | Recorded on video. The Box build-up, knock and riser ran, then the lunge. |
| Two scares fired 0.2 s apart (Under, then Grab) | No figure left behind. |

- After the scares no horror sound clones were left, no models stayed in the camera, and the FOV was back to 70.
- No new console errors. The `203785492` asset-type error was already there before this change.

## Not tested / open

- How it feels with headphones, and the volume balance. The new sounds were chosen from their library descriptions
  and checked only by loading, not by ear. Tune the volumes on the `HorrorSounds` entries in Studio.
- The scares that a real shift starts (Box/Bin opportunities, the generator, the ceiling drip, under the car) were
  only fired directly, not reached through gameplay.
- Phones.
