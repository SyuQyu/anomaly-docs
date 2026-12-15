# Scare cues: jumpscares warn from the object that causes them

Gameplay place, built 2026-12-15 (Pandu + Claude). Overhaul backlog Phase 1 item 3, second half ("make the built-in
jumpscares clearer about where they happen"). Not saved and not published at the time of writing.

## Problem

The object jumpscares (opening a delivery box, dumping a trash bag in the bin, fixing the generator) all warned the
same way. The ambience ducked, a general `Warn` sound played, and every light within 40 studs of the player
flickered. The player could not tell what the scare came from.

## What changed

Before the figure appears, the object now gives its own cue. The build-up lasts 1.4–2.2 s (it was 0.6–1.8 s, and
Generator had none).

| Kind | Where | Cue |
| --- | --- | --- |
| Box | the delivery box that was just opened | `BoxKnock`: muffled wooden knocks, played in 3D at the box |
| Bin | the trash bin the bag went into | `BinRattle`: a hollow metal drum rattle, played in 3D at the bin; the bin shakes |
| Generator | `Workspace.Generator` | `GenSputter` (the generator's own FailSound id): played in 3D; the generator shakes |

In every case:

- The flicker only reaches lights within `CUE.RADIUS` (16 studs) of the object, not the whole room. The outdoor bin
  has no light that close, so the sound and the shake carry it there.
- The general `Warn` sound is skipped.
- The figure still pops in front of the camera, so it is always seen.

Scares fired with no source (the paid "Jumpscare Everyone" perk, the admin panel) keep the old room-wide build-up.

## Code

Backups are in `ServerStorage.ScriptBackups.2026-12-15_BeforeScareCues`.

- **`HorrorShared`**:
  - `KINDS.Box/Bin/Generator.Build = {1.4, 2.2}`.
  - New `CUE` table: `FOLDER`, `SOUNDS` per kind, `RADIUS`, `JITTER` 0.1, `JITTER_TURN` 2.5°, `JITTER_STEP`.
- **`ReplicatedStorage.Shop.HorrorCues`**: new folder of three preplaced Sounds (roll-off 6–60, InverseTapered).
- **`HorrorService`**:
  - `Scare(player, kind, monster, source)` and `Opportunity(player, kind, source)`.
  - `sourceOf` turns a Model, BasePart, Attachment or Vector3 into a position, and keeps the instance so the client
    can shake it.
  - The bin passes the bin Model. `DeliveryService` passes the box model, which is often removed right after
    opening, so only its position is used. `GeneratorService` passes its model.
- **`HorrorController`**:
  - `cue(kind, at, object, seconds)` puts a temporary Attachment under Terrain with a clone of the cue sound. It
    shakes the object's parts around the source point, puts them back at their exact CFrame (and zeroes the velocity
    of unanchored ones), and then destroys the Attachment.
  - `flicker` now takes `false` as its sound, meaning "no Warn sound".

## Tested (Play, 2026-12-15, server-fired scares on one client)

| Scare | Result |
| --- | --- |
| Bin | Cue sound at the bin, which shook up to 0.156 studs. Figure 2.1 s later. Bin back within 0.0003 studs. |
| Generator | Cue sound at the generator. The light within 16 studs flickered and the generator shook. Figure 1.5 s later. Parts back exactly. |
| Box (source given as a position) | Knock at that point. Figure 1.5 s later. No Attachments left behind. |

No new console errors.

## Not tested / open

- The real triggers in a shift: opening a box, dumping a bag, and holding the generator repair. Only the server call
  was fired.
- How loud the cues are next to the real ambience, judged by ear.
- Multiplayer: the cue only plays for the scared player, like the scare itself.
- A sourceless scare (perk/admin) after this change. That path is unchanged code.
