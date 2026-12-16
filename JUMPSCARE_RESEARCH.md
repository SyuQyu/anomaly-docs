# Jumpscare research: how anomaly / observation games scare you (2026-12-16, Pandu + Claude)

Research only. Nothing in the game was changed. The question was how the jumpscares in games like ours are built,
studied beat by beat, so our scares (SCARE_REWORK_HANDOFF.md, NPC_SCARES_HANDOFF.md, SCARE_CUES_HANDOFF.md) stop
feeling cheap.

## Method

- **Written sources:** a web sweep of dev interviews, GDC talks, Game Developer articles and wikis. The sources are
  listed at the bottom. Some pages blocked automated reading (Fandom, TV Tropes, Destructoid), so those details come
  from search summaries.
- **Frame-by-frame:** four YouTube compilations, studied in the browser and never downloaded.
  - Every decoded frame was sampled at 64x36 for mean brightness and the change from the frame before. That finds the
    cuts, flashes and fades to the frame.
  - Then the video was paused and stepped around each event, with a screenshot at every step.
  - Times below are video times. The numbers are brightness 0-255 and the change between frames. Screenshots stay out
    of this repo.

## Frame-by-frame findings

### That's Not My Neighbor (2D desk game, punishment for letting a doppelganger in)

Video: https://www.youtube.com/watch?v=zHbPoIBzmXQ (first scare, 2.0 s to 5.6 s)

| Time | What happens |
| --- | --- |
| 0 to 2.0 s | The normal desk view, completely still. |
| 2.0 to 2.8 s | Two clawed hands rise from the bottom edge into view. The scene darkens smoothly from 83 to 68 brightness while they rise. |
| 2.8 to 3.2 s | Hold. The hands are still, filling the bottom two thirds. Nothing moves for about 0.4 s. |
| 3.23 s | Snap: the hands cross over the camera, filling the frame. |
| 3.38 s | Hard cut to pure black. The grab frame is on screen for only 0.15 s, about 4 frames. |
| 3.4 to 3.9 s | Black hold, 0.5 s. |
| 3.9 to 5.5 s | Slow fade back in, about 1.6 s. |

**Lesson:** slow approach, then stillness, then a 4-frame hit, then black. The scare itself is almost invisible, and
the dread is in the rise and the hold. (The hands are smeared red. We don't copy that: no blood in ANOMALY.)

### Doors (Roblox, random entity)

Video: https://www.youtube.com/watch?v=iX13JuIMB8I (scare at 56.5 s to 60.3 s)

| Time | What happens |
| --- | --- |
| 56.5 to 57.4 s | A dark corridor, completely static (brightness 28, change 0). |
| 57.50, 57.97, 58.23 s | Three single-frame jitters (change about 30) with no brightness change. This is the tell, a stutter in the image. |
| 58.30 s | Full white flash, 243 brightness, held 0.57 s. |
| 58.87 s | Cut to a black frame covered in white noise blots. |
| 59.27 to 59.67 s | A huge, tilted, grainy close-up of the entity's texture, about 0.4 s. |
| 59.9 to 60.3 s | Back to dark (21). The death screen follows. |

**Lesson:** the whole sting is about 1.4 s. Three image stutters warn you first. The camera never moves; the cut
frames do all the work. The white flash is very harsh, so for us: a short bright frame at most, never 0.5 s of
full white (photosensitivity).

### I'm on Observation Duty (CCTV, punishment for too many missed anomalies)

Video: https://www.youtube.com/watch?v=tHRhrCybw_c (intruder at 42 s to 56 s)

- The intruder stands right in front of the CCTV camera and fills about 40% of the frame: grey and pale, eyes rolled
  back, mouth open, hands raised.
- It is **not** a lunge. It hangs there with a slight sway while the camera feed stays.
- The HUD fades away at about 47.8 s.
- Then a hard cut to black at 52.15 s, black for about 3 s, and a slow fade in.
- The uploader paused part of this, so the hold time in the game itself is unknown.
- The "FIXING ANOMALY, PLEASE STAND BY" glitch card (79.9 s, held 1.2 s) is the *correct-report* feedback, not a
  scare. Its bright screen also makes a relief beat.

**Lesson:** a still, close presence plus the UI disappearing reads as "you lost". Then black.

### Shinkansen 0 (Chilla's Art, an Exit 8-style anomaly train)

Video: https://www.youtube.com/watch?v=WckUpFcPGB0 (blackout anomaly at 123.9 s)

| Time | What happens |
| --- | --- |
| up to 123.8 s | A bright, normal carriage. |
| 123.9 s | The lights die in one frame (63 to 9). |
| 123.9 to 136.8 s | About 13 s of near darkness. Only dim orange emergency light and a green exit sign; the player has to walk through it. |
| 137 to 137.8 s | A door opens onto the next car, and the light ramps back up (15 to 121) over about 0.8 s. |

**Lesson:** half the "scares" in this genre are dread anomalies with no monster at all: the lights go, sound drops,
you keep walking. The relief of light coming back is a beat in its own right.

## What the written sources agree on

- **The threat matters more than the hit.**
  - Thomas Grip (Amnesia) treats the jump scare as a fail state players dread.
  - Philippe Morin (Outlast) says the build-up matters more than the scare.
  - Frictional cut scares in Amnesia and it got scarier.
  - A partial view (a silhouette) beats a close-up.
- **Rare and different.** Use each scare type only 1–2 times per game (Jared Mitchell), or players learn it.
- **Fake-outs are spice.** A dummy scare tells players they can relax for a while (Dion Lay, Alien: Isolation).
- **Silence is the reference for loud.** Duck the ambience before the sting and keep loud moments rare.
- **Hard attack.** A sound with a sharp start (about 5 ms) startles and keeps startling. A soft start (100 ms) wears
  off with repeats (Götz and Janik).
- **Cheap vs fair.** A scare the player had no way to see coming feels cheap. A scare with a tell the player
  ignored makes them blame themselves.
- **Genre structure:**
  - **Punishment scares tied to your call** are the norm in TNMN, Observation Duty, No I'm Not a Human and The Mimic.
  - **TNMN delays the verdict** until the end of the day.
  - **Doors gives a counter-move:** look at Screech and it flees.
  - **Doors also builds in false alarms:** lights flicker with no Rush.

## Recommendations for ANOMALY (for the owner to pick)

Built so far: 1 (lunge recut, saved v753), 4 for Neck/Turn (saved v754), 2 (delayed payoff, not saved yet).

1. **Recut the lunge** (`HorrorController.popMonster`) into this sequence:
   1. **Tell**, 3–8 s before the hit. A random sound from the source object, or 2–3 single-frame image stutters, the
      way Doors does it.
   2. **Duck**, 0.6–1.5 s. The ambience drops to near silence and one diegetic hum stays.
   3. **Approach or hold.** A slow rise or step into view (about 0.8 s), then a still hold (about 0.4 s), the way TNMN
      does it. Don't twitch through the hold.
   4. **Hit**, 0.15–0.4 s. A hard-attack sting, an FOV punch and one big twitch.
   5. **Black**, 0.5–1 s, with silence.
   6. **Fade back**, about 1.5 s, with room tone only.
   - Today the figure twitches the whole time it is on screen. Stillness then one snap is scarier and lasts less long.
2. **Wrong release becomes a delayed payoff.** With the new story nights, a released anomaly car could come back at
   closing or at the NIGHT FAILED moment, behind the player or in the office: "the safe space is invaded". Wrong calls
   now have a strike limit, so this ties the scare to the decision the player made.
3. **Wrong quarantine stays scare-free.** It costs a strike or reputation, and no monster. Scares keep their meaning.
4. **NPC tricks** (Neck, Turn, Behind):
   - Neck and Turn should run at the edge of the view and **stop the moment you look straight at them**, a gradual
     reveal. They should not play as stings.
   - Behind stays rare. Its best use is the payoff in point 2.
5. **Dread anomalies without a monster.** For example, a blackout in the bay: lights die in one frame, then 10–15 s of
   emergency light with the job still to finish. Lights come back over about 0.8 s. It costs no model and fits the
   repair shop.
6. **Fake-outs.** About 1 in 3 tells leads to nothing (a creak, a flicker), so the real one lands.
7. **One loud scare per night at most**, with at least 3–5 minutes between scares of any kind. `HorrorService.Ready`
   already has a 70 s gap; per night the cap would be new.
8. **No long white flash.** Keep any bright frame short and off-white, for photosensitive players.

## Videos for further study

- FNAF 1: https://www.youtube.com/watch?v=zOn_cV5nmYc
- Doors in third person (shows the camera rig): https://www.youtube.com/watch?v=ySCW2_svJrE
- I'm on Observation Duty 7: https://www.youtube.com/watch?v=y7KT0FNVrck
- The Exit 8: https://www.youtube.com/watch?v=FGPG9O4l8pE
- Platform 8: https://www.youtube.com/watch?v=oNbgGI2TykA
- No I'm Not a Human: https://www.youtube.com/watch?v=rFQL1PmmWWQ
- Fears to Fathom ep. 1: https://www.youtube.com/watch?v=G0s4iwGMams
- Night Security: https://www.youtube.com/watch?v=_BdcgZBBGMY
- The Mimic: https://www.youtube.com/watch?v=IIcuFRq--CU
- Mouthwashing: https://www.youtube.com/watch?v=PbQFFkpAWZU
- Iron Lung ending: https://www.youtube.com/watch?v=Kl6cyvokfLI

TikTok was not studied frame by frame: its clips are mostly re-uploads of these same compilations, often cropped.

## Sources

- Game Developer, "The time and place for jump scares according to horror devs":
  https://gamedeveloper.com/design/the-time-and-place-for-jump-scares-according-to-horror-devs
- Game Developer, Mitchell, tension, jump scares and chases:
  https://gamedeveloper.com/design/creating-horror-through-level-design-tension-jump-scares-and-chase-sequences
- Frictional Games, "9 years, 9 lessons on horror":
  https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html
- GDC 2021, Mason Smith (FAITH): https://gdcvault.com/play/1027195/MORTIS-101-FAITH-s-Horror
- Game Developer, horror audio: https://gamedeveloper.com/audio/your-horror-game-sucks-
- Götz and Janik, startle rise time: https://pmc.ncbi.nlm.nih.gov/articles/PMC3101131/
- Doors Screech: https://rblxguide.com/games/doors/entities/screech
- The Exit 8 developer interview:
  https://automaton-media.com/en/interviews/interview-the-exit-8-developer-kotake-create-on-the-perks-of-being-a-solo-dev-and-how-platform-8-came-to-be/
- No I'm Not a Human scares: https://gamerblurb.com/articles/no-im-not-a-human-jump-scares-guide-what-to-expect
