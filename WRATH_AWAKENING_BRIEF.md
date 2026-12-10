# Wrath awakening: brief (approved 2026-12-11) and Phase 0 audit

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — WRATH: THE WARDEN'S OATH
LOBBY CINEMATIC, SECOND CLASS

Status: written 2026-12-11 by Aizu + Claude. The owner approved it unchanged, including the default for the
Lust + Wrath x10 (play both, Wrath first). Phase 0 audit is in §12. Nothing is built yet.

This is the second class awakening. It reuses the system built for Lust
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md)): trigger, Awakening state, View/camera handoff, player
proxy, cleanup, title card, phone scale, preview panel, `CanPlay` gate. Do not rebuild any of it. Add Wrath as data
plus one new sequence.

## 1. The concept

Wrath is sitting on the edge of the bench, fists on his knees, seething. When he senses the player has bound him,
he **stands up and walks straight at them**. He stops face to face, too close. He grabs the player's shoulder with
one heavy hand and stares into their eyes. His rage turns into **red embers and heat haze that run down his arm into
the player**. The player's fists clench, their breathing gets heavy, and Wrath is gone. His fury is theirs now, and it
points outward.

It should feel **intense, intimidating, protective and a little frightening**.

- Lust came from behind, playful and sneaky. Wrath comes **from the front, in plain sight**. The contrast is the point.
- He is furious, but **not at the player**. He's choosing them. The grab is a claim, not an attack.
- It must NOT be violence against the player: no punch, choke, shove, headbutt, lifting, blood or wound.
- It must NOT be a generic fire-power-up: no explosion, flame tornado, full-screen red flash or big aura.

It ties to his perk (Adrenaline: faster when a threat hunts you; Threat Awareness: a heartbeat when a threat hunts a
teammate; Last Stand: a shorter grab). The heartbeat and the "run" energy belong in the scene.

## 2. Existing facts (checked in Studio 2026-12-11, Lobby)

| What | Value |
| --- | --- |
| Internal ID | `Wrath` (shown as WRATH, the warden), Legendary, 1.667 % |
| Showcase model | `Workspace.RoleBoard.Showcase.Wrath`, R6, attribute `Sin = Wrath` |
| Where | bench seat 4, pivot (-71.49, 0.5, 80.18), facing +X toward the class pad |
| Showcase pose | **sitting** on the edge, fists on knees, glaring (`WrathSeethe`, 39 keyframes) |
| Showcase animation | `77183846910039`, 6 s loop: heavy breathing, knee bounce, a snapped glare. Do not overwrite it |
| Look | Very Angry 3D face, black buzz cut, heavy black chain, punk spike shoulder pads, red torn jacket, dark red-tag jeans with work boots |
| Colour | `#D8392E` (name tag and gacha token) |
| Neighbours | Pride at bench centre (z 76.01), Sloth asleep on the floor (z 83.2), Envy standing (z 86.0), Greed seat 1 (z 71.96) |
| Lust stage | `Workspace.RoleBoard.Awakening.Stage` / `.Cameras`, built around z 66. Leave it as it is |

Wrath is **already sitting**. Unlike Lust, his first move is standing up. Start from his real seated showcase pose,
never from a default standing pose or a T-pose.

## 3. Trigger (strict)

- `result.Kind == "Role"`, `result.Id == "Wrath"`, `result.New == true`.
- Same rules as Lust: at most once per batch, after all tokens land, not for duplicates, not for any other reward,
  visual only. No grant, no auto-equip, no new data.
- Add `Wrath` to `ClassAwakeningConfig.CLASSES` with all animation IDs at 0 until the owner publishes, so live keeps
  skipping it through `CanPlay`.

**Open decision: one x10 with both a new Lust and a new Wrath.** Proposed default: play both, one after the other,
the higher rarity first (Wrath, then Lust), with a short fade between, so neither first-time moment is lost. The
alternative is to play only the higher rarity one. The owner picks.

## 4. Scenes (target 8–10 s, plus the existing fade in and out)

### A — Transition

Same as Lust: the token settles, the UI hides, a fade, the background ducks.

- Sound: a low rumble swells (instead of Lust's drone).
- No laugh and no voice.

### B — He rises

1. The local Wrath clone starts from his seated showcase pose, mid-breath.
2. His head snaps up toward the player (a short, hard turn, not a slow glance).
3. A beat of stillness. His breathing gets heavier and his shoulders rise.
4. He pushes off his knees and **stands up in one heavy motion**. The bench creaks.
5. His fists stay tight.

### C — The advance

He walks straight at the player.

- Heavy, deliberate steps: shoulders forward, head slightly down, eyes up and locked on the player.
- Faster and more direct than Lust. No hip sway, no detours.
- The steps are loud and low, and the camera can shake very slightly on each one.
- A dedicated in-place R6 walk on the local path, like Lust.
- The route must step off the bench area cleanly and avoid Pride, Sloth (on the floor), Envy, the bench, the tree
  and the gifts. Measure it in Phase 0.

### D — The claim (the defining moment)

1. He stops face to face, about one arm's length away, slightly closer than is comfortable.
2. A half-beat pause. He looms, leaning in a little, chin down, glaring.
3. He **grabs the player's shoulder** with his right hand. It's a firm, heavy grip, not a shove. Sound: a thud plus
   leather or cloth.
4. The player flinches: the shoulder dips under his hand, the head pulls back a little, the chest stiffens.
5. They hold eye contact. The heartbeat starts and speeds up (Threat Awareness).
6. Camera: a slow push-in, an over-the-shoulder of the player toward Wrath's face, then a side two-shot.

Paired authoring, like Lust's hug. No hand through the shoulder, no faces touching, no head intersecting, no
floating hand.

### E — The line

He says one short line, as a caption only, in the Lust caption style, with **no voice sound** (the owner rejected
the voice effect for Lust):

- Primary: "Let them come."
- Alternatives: "You run. I'll be right behind you." / "Don't you dare stop."

Pick one per cinematic. It should read as cold and certain, not shouted and not heroic.

### F — Transfer

1. Heat haze starts around his shoulders. Small **dark red embers** lift off his arms and back.
2. His body darkens and breaks into embers from the feet and back first. The **arm holding the player goes last**.
3. A thin ember trail runs down that arm, through the hand, into the player's shoulder and chest.
4. One short low pulse in the player's chest. The heartbeat hits its fastest, then cuts.
5. The player reacts: fists clench, then a heavy breath with shoulders rising. Their head comes up and the stance
   widens, ready to run.
6. Wrath is gone. The haze and the last embers fade.

Visual direction:

- Muted red to dark orange embers, `#D8392E` as the base.
- Low particle counts, a short pulse and a controlled fade, in the PS1 low-poly look.
- No flames on the player, no explosion, no screen flash, no glowing outline and no magic circle.

### G — Title

1. Hold the player's ready stance for about 0.5 s.
2. Show the existing title card in `#D8392E`:
   - `LEGENDARY CLASS ACQUIRED`
   - `WRATH`
   - `THE WARDEN`
   - `YOUR FURY HAS A KEEPER.` (alternative: `NOTHING HUNTS YOU ALONE.`)
3. Then cleanup and return to the gacha summary, exactly like Lust. The summary must show `WRATH / LEGENDARY · CLASS
   · NEW`.

## 5. Animation set

Build with the existing PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` as KeyframeSequences in
`ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips`. The owner publishes them, so register them locally until then.

| Clip | Rig | Notes |
| --- | --- | --- |
| `WrathAwakeningRise` | R6 | seated pose → head snap → stand up, about 1.6 s |
| `WrathApproachWalk` | R6 | heavy in-place loop |
| `WrathClaimGrab` | R6 | stop, loom, shoulder grab, hold. Markers `Grab`, `Line` |
| `WrathEmberFade` | R6 | grip holds while the body leans in. Markers `Trail`, `Pulse` |
| `PlayerFaceWait` R15 / R6 | both | standing, uneasy, watching him come (not frozen) |
| `PlayerGrabReaction` R15 / R6 | both | flinch under the hand, head back, chest tight |
| `PlayerFuryReaction` R15 / R6 | both | fists clench, heavy breath, ready stance. Marker `Settle` |
| `PlayerFuryIdle` R15 / R6 | both | loop under the title, with breathing and tight fists |

That's 12 clips, the same count as Lust. Support R15 and R6 for the player, as Lust does.

## 6. Stage

- Add `Workspace.RoleBoard.Awakening.Wrath` with `Stage` (PlayerMark, WrathStart, waypoints, GrabMark,
  FadeMark) and `Cameras` (Establish, Rise, Advance, Claim, Transfer, Final).
- Markers are anchored, invisible, and have collision, touch and query off.
- **Do not move Lust's markers.** If the config reads the Lust stage by a fixed path, change it to a per-class stage
  entry without changing what Lust does.
- PlayerMark goes in open floor in front of the bench, facing Wrath, with a clear camera line that doesn't run
  through the tree.

## 7. Local only (same as Lust)

- Clone `Showcase.Wrath` locally and hide the original on this client only. Other players still see him sitting and
  seething.
- The player proxy clones the player's own avatar. The real character stays at the counter.
- Clean up on respawn, LEAVE, failure, and anything else that ends the scene, exactly like Lust.

## 8. Sound (through the asset gate)

| Cue | Idea |
| --- | --- |
| Rumble | low rising rumble under the whole scene (instead of Lust's drone) |
| Creak | wood or bench creak as he stands |
| Step | heavy boot step, lower pitch than Lust's |
| Grab | thud plus leather or cloth |
| Heartbeat | reuse the game's existing `HorrorSounds.Heartbeat` (Threat Awareness) if it fits, otherwise the gated Beat |
| Embers | soft crackle or fire hiss, short and quiet |
| Pulse | one deep low hit |
| Title | the existing reveal boom |

- Only Roblox, APM or ProSoundEffects library sounds that load, gated and recorded in `ASSET_SECURITY_REPORT.md`.
- Never invent IDs. No voice and no screams.

## 9. Preview panel

Add a **WRATH** section to `AwakeningPreviewConfig`:

- Fake pulls: new x1, x10, duplicate, and the Lust + Wrath x10 from §3.
- Every Wrath clip and player clip, R15 and R6.
- Reuse the existing Speed, Loop, Partner and Angle options.

## 10. Phases

Same phases as Lust, each one reported before the next:

0. **Audit:** Wrath model and pose, route from the bench, the Lust-specific parts of `ClassAwakening` and its config,
   existing heartbeat audio.
1. **Stage:** markers, clone, proxy.
2. **Animations:** the 12 clips, with the paired grab checked for clipping.
3. **Sequence:** `Sequences.WardensOath`, effects and sounds.
4. **Gacha integration and preview panel.**
5. **Regression:**
   - Lust must still play exactly as before.
   - Wrath new / duplicate / x10, and the Lust + Wrath batch.
   - Respawn mid-scene, LEAVE, server isolation, phone.
6. **Docs and save:** `WRATH_AWAKENING_HANDOFF.md`, PROGRESS, README link, final report in Indonesian.

Same rules: never publish, no code comments, instances made in Edit, tunables in config, back up before edits, and
don't claim untested things.

## 11. Alternatives (if the owner prefers another direction)

- **The Lurker test:** a shadow of the Lurker steps out behind the player. Wrath charges past the player, slams into
  it, and both burst into embers that settle into the player. More action, but it needs an extra anomaly model and is
  longer.
- **The oath on the bench:** Wrath doesn't walk. He beckons the player to sit beside him, grips their forearm, and
  the embers pass while they both stare ahead. Quieter and cheaper, but less of a contrast with Lust.

## 12. Phase 0 audit (2026-12-11, Lobby, Edit mode, read only)

### Wrath showcase model

- `Workspace.RoleBoard.Showcase.Wrath`, R6 with Motor6D joints, HipHeight 0, `Animator` present.
- Only `HumanoidRootPart` is anchored, at (-71.49, 3.5, 80.18), facing +X.
- `Head.NameTag` is a BillboardGui. Humanoid name display is off.
- Four accessories, all welded:
  - Punk Spike Shoulder Pads: Handle 3.05 × 1.09 × 2.24 on the NeckAttachment. Wide and deep.
  - The big chain, on the NeckAttachment.
  - Accessory (3), the angry 3D face, on the FaceFrontAttachment, about 0.5 in front of the head.
  - BuzzCutBase, on the HairAttachment.
- Seated pose (`ShowcasePose`, 39 keyframes, 6 s loop, no markers):
  - Torso 14° forward, head −8°.
  - Legs 76° forward (R6 "sitting": the legs swing up level, so the torso stays at standing height).
  - Arms 55° out.
- The model pivot is at y 0.5 and the floor is at y 0.0, so standing up must also drop the clone 0.5.

### Space around the bench (raycast grid, x −70..−56, z 70..90)

- The floor is flat at y 0. The bench (`Map.Garage.Seat`) spans x −73.1..−70.2, z 70.7..81.6.
- Directly in front of Wrath (x −70..−58, z 76..84) there is open floor.
  - Only invisible non-colliding parts are there: the class pad (`RoleBoard.Zone`, `Effect`) and the
    `SpawnLocation` at x ≥ −58.
  - The proxy has CanTouch off, and the real player stays at the counter, so the pad can't open.
- The tree (x −87..−71.6), its lights and the gifts (x ≤ −77) are all behind the bench, so the route never reaches
  them.
- Neighbours to keep clear:
  - Pride sits beside him at z 76.1 and Sloth is on the floor at z 83.3.
  - A straight route along z 80.2 stays at least 3 studs from both.
- Proposed marks, to be confirmed in Phase 1:

| Mark | Position (floor) | Notes |
| --- | --- | --- |
| `WrathStart` | his showcase pivot | seated |
| `StandMark` | (−69.8, 0, 80.2) | feet clear of the bench front (−70.2) |
| `GrabMark` | about (−64.3, 0, 80.2), facing +X | about 2.3 studs from the player, scaled like Lust's hug offset |
| `PlayerMark` | (−62.0, 0, 80.2), facing −X | the player faces Wrath |

- The walk is about 5.5 studs, roughly 1.8 s at a heavy pace.
- Camera space: free on the +X side (over the player's shoulder), and on both sides at z ≈ 70 and z ≈ 90 (side
  two-shots, with the lit tree and bench behind).
- The Lust stage (z ≈ 66, x −64..−54) doesn't overlap.

### What in the Lust code is tied to Lust (has to become per-class, Lust behaviour unchanged)

| Where | What |
| --- | --- |
| `ClassAwakening.prepare` | reads one stage `RoleBoard.Awakening.Stage/Cameras` and checks the fixed names `PlayerMark`, `LustHugMark`, `Path[1..2]`; the clip list is a fixed Lust table (Turn, Walk, Hug, Dissolve + 4 player keys); the clone is `scene.Lust` / "LustClone" |
| `walk` / `route` | move `scene.Lust`; the route starts at the showcase pivot (Wrath must first stand up and drop 0.5) |
| `Sequences.PlayfulPossession` | uses the Lust effect names (`PurpleMist`, `SoftTrail`, `ChestPulse`). Fine, because Wrath gets its own sequence |
| Previews, `PARTNER`, `fixedShot`, `reset` | keyed to the Lust clip names and `scene.Lust` |
| `GachaScreen.Content.Awakening.Title...ClassName` | colour 966EA0 is set on the instance, so it needs a per-class `Color` in the config |
| `ClassAwakening.Find` + `GachaScreen.reveal` | return and play only the first new class in a batch; the Lust + Wrath x10 needs an ordered list and a loop |
| `AwakeningPreviewConfig` / `AwakeningPreview` | a single `CLASS = "Medium"`; needs a section per class |
| `ServerStorage.ClassAwakeningAuthoring` | `PoseBuilder` is generic; `LustClipSpec`, `PlayerReactionSpec` and `BuildLustClips` are Lust only; Wrath gets its own spec and build files |

Reusable as is: the trigger and `CanPlay`, the Awakening state and guards, `counterView` / `previewView`, the proxy
(R15 and R6), scaling, blackout, ducking, `say` / `unsay`, the title card, `TouchScale`, `heartbeat` / `calm`,
`sound` and cleanup.

### Sounds already in the Lobby

- **Reusable from `Lust.Audio`** (already gated): Beat (heartbeat), Step (a lower pitch for boots), Pulse and Title.
- **`SoundService` "Rumble Ambience Interior Wind Turbo Shaft 3"** (9118747549) is the lobby ambience. It is ducked
  during the scene, so it can't be the rumble cue.
- **Not in the Lobby:** `HorrorSounds.Heartbeat` exists only in the Gameplay place. Use Lust's Beat instead.
- **Still to find and gate in Phase 3:** Rumble, Creak, Grab (thud plus leather), Embers.

### Risks for later phases

- **The shoulder pads:** they stick out about 0.6 in front of and behind the torso, so the raised grabbing arm can
  pass through them. Check the arm angles, or let the arm clear the pad.
- **The 3D face:** it sits about 0.5 in front of the head, so the face-to-face gap has to be measured from the face
  accessory, not the head.
- **Rise speed:** going from 76° legs to standing in one move can look like a snap, so the rise needs an anticipation
  key (lean forward, push off the knees).
- **The x10 with both classes:** going back to the counter between the two scenes shows the counter for one fade.
  Decide in Phase 4: either chain the scenes inside one blackout, or accept the fade.
