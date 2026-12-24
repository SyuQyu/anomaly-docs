# Jumpscare plan: from "something popped up" to "I don't want to turn around"

Written 2026-12-23 (Aizu + Claude). **Steps A, B and C are built** (v881, see
[SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md)); D to H are still a plan. It builds on
[JUMPSCARE_RESEARCH.md](JUMPSCARE_RESEARCH.md) and on the scares that already work
([SCARE_REWORK_HANDOFF.md](SCARE_REWORK_HANDOFF.md), [NPC_SCARES_HANDOFF.md](NPC_SCARES_HANDOFF.md),
[SCARE_CUES_HANDOFF.md](SCARE_CUES_HANDOFF.md)).

## The short version

The hit itself is already good. What is missing is **dread before it** and **variety after it**. So:

1. Give each night **one visitor** that the player gets to know and fear.
2. Give each night a **scare budget**: many quiet moments, a few medium ones, one loud one.
3. Give scares **four different endings**, so nobody can predict the next one.
4. Add new scares at the moments when the player is **busy and can't look away**: changing a tyre, closing the shutter,
   watching the cameras.

## Why the current scares wear off (read from the live code)

| What the game does now | Why it stops being scary |
| --- | --- |
| There are 13 scare kinds in `HorrorShared.KINDS`. Nearly all end the same way: a figure snaps to your face, then black. | After two or three, the player knows the ending and just waits for it. |
| Each scare picks a random figure out of 21 (`HorrorShared.PickFigure`). | A Pocong now and a killer next: no story, nobody to be afraid of. |
| The only limit is time: 70 s between scares (`MIN_GAP`), and nothing per night. A night lasts 20 to 26 minutes. | Loud scares can come often, so loud becomes normal. |
| Most scares are a dice roll when you open a box, a door or a bin. | The player learns "boxes are dangerous", not "I am being watched". |
| Only one scare is tied to a choice: the `Payoff` after releasing an anomaly car. | That is the strongest idea in the game, and it is used once. |

## Part 1: the foundation (do this first)

### 1. One visitor per night
- Pick one figure when the night starts. **Every** scare, shadow, camera picture and sound that night is that figure.
- The player meets it in steps: first a sound, then a shadow or a handprint, then a shape far away, then the face.
- Each night of a run has a different visitor. The last night can bring back the first one.
- **Where:** `HorrorService.monster()` and the anomaly modules that call `HorrorShared.PickFigure` (`AnomalyCatalog`,
  `AnomalyDefinitions`) use the night's pick instead of a random one. The paid Prank and the admin panel stay random.
- **Bonus for phones:** `preloadFigures` loads all 21 figures today. It would only need tonight's one.

### 2. A scare budget per night
One small service decides if a scare may happen, instead of each system checking its own timer.

| Level | Examples | Per night | Gap |
| --- | --- | --- | --- |
| Quiet | one extra footstep, a creak, a light that dips | 8 to 12 | 40 s or more |
| Medium | Neck, Turn, Watcher, window peek, fingers on the car | 2 to 4 | 3 min or more |
| Loud | the lunge with the big sound | **1** (2 on the last night of Hard) | the rest of the night |

- After a loud scare: 90 seconds of nothing at all. The calm is what makes the next one work.
- The `Payoff` for a wrong release does not count. The player earned it.
- **Where:** `HorrorService.Ready`, `Opportunity` and `Claim` get a `level`. `NpcScareService` and the anomaly director ask
  the same service.

### 3. Four endings instead of one
The build-up stays the same, but the player never knows which ending comes. Never use the same one twice in a row.

| Ending | What happens | Share |
| --- | --- | --- |
| Lunge | What we have now. | 30% (only if the loud one is still left) |
| Nothing | Silence, a hold of 2 s, then the sound of the shop comes back. | 35% |
| Too late | You look, and there is only a wet handprint, a swinging lamp or an open door. | 20% |
| It just stands there | No sound at all. It looks at you for 0.4 s. Then the light blinks and it is gone. | 15% |

### 4. Repair the monsters' bodies
- **Built.** It turned out that all 21 figures plus `Lurker` and `BackLotMonster` had the fault, not six.
- The figures have the same fault the customers had until today: their hips never move, so the
  legs slide under a frozen body. The fix is known (see "Walk and idle clips" in
  [NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md)).
- Make them a new **stalk walk** with the same generator: slow, arms still, head perfectly level and always turned to the
  player. A body that moves *too* smoothly is creepier than one that shakes.

## Part 2: new scares

Best first. "Size" is the amount of work: S = config and one script, M = a new scene with props, L = a new system.

| # | Name | Level | Size | Why it works |
| --- | --- | --- | --- | --- |
| 1 | Fingers on the fender | Medium | M | You are busy with the nuts and can't look away. |
| 2 | Feet under the shutter | Medium, can turn loud | M | You close the door on it. It is still there. |
| 3 | Three blinks | Loud | S | The player counts along and knows what the third one means. |
| 4 | Somebody is still in the car | Medium | M | The customer stands next to you. So who is driving? |
| 5 | One step too many | Quiet | S | Cheap, works everywhere, no figure needed. |
| 6 | It forgot to breathe | Quiet, a real clue | S | Turns today's new animations into a tell. |
| 7 | Closer every time you check | Medium, ends loud | S | Makes the player afraid of their own tool. |
| 8 | The Quiet Minute | Loud | L | The one moment of a run everybody talks about. |

### 1. Fingers on the fender
- **When:** during the wheel nuts or the jack, from customer 2 on.
- **Beats:** the ambience fades over 2 s. Four fingers slowly curl over the top of the fender (1.5 s) and stay there. If the
  player stops working, the fingers stop too. After 3 s they slide back without a sound.
- **Ending:** 3 times out of 4 nothing follows. Once, the car dips on that side as if something let go.
- **Needs:** one hand mesh (from a figure we already own), one client script. The camera is already fixed there.

### 2. Feet under the shutter
- **When:** the player closes a bay shutter at night.
- **Beats:** the shutter stops 1 stud above the floor. Two bare feet stand behind the gap, toes toward you. They stay still
  for 1.5 s. Then they turn and walk away, slowly, along the wall **toward the office door**. The footsteps go on after the
  feet are out of view.
- **Ending:** normally the office door handle rattles once. If the loud scare is still left: open the shutter again and it
  is standing there.
- **Needs:** the stalk walk from Part 1.

### 3. Three blinks
- **When:** the player is alone in a bay and looks down its length.
- **Beats:** the light dies for 0.4 s, and when it returns the visitor stands at the far end. Second blink: halfway. Third
  blink: **it is not there**. 2 s of silence.
- **Ending:** picked from the four endings.
- **Light rule:** slow blinks only, at least 1.2 s apart. No strobe.

### 4. Somebody is still in the car
- **When:** the customer is at the counter and the car stands in the bay.
- **Beats:** a dark shape sits in the driver's seat, both hands on the wheel. When you come within 12 studs its head turns to
  you (30 degrees per second). Look straight through the window and the seat is empty, but the seat still springs back and
  the horn gives one short beep.
- **Needs:** almost nothing new. The driver pose with hands on the wheel exists since v855, and the head turn exists in
  `NpcScareController`.
- Not a clue. It must not change the verdict (same rule as the NPC scares).

### 5. One step too many
- When you stop walking, one extra footstep sounds behind you. Later in the night it is two, then three, and closer.
- It never plays while you move, so the player starts stopping on purpose to listen. That is exactly what we want.
- **Needs:** the footstep sound we have and one counter. The broom already has a similar echo (`ECHO_CHANCE`).

### 6. It forgot to breathe
- Normal customers now shift their weight, breathe and look around. A copy of a person does **none** of that.
- Set the existing `Rigid` attribute and freeze the idle on some anomaly customers, with a head tilt of 12 degrees that you
  only notice up close.
- This one **is** a real clue, so it belongs in the anomaly catalog and the evidence list.

### 7. Closer every time you check
- `UnknownFigure / CloserEachTime` already shows a figure on the cameras that comes nearer. Today it only bites if you stare
  at it for 6 seconds (`CctvStare`). A player who looks away quickly never gets an ending.
- Add one: at the fourth look it is on the camera **of the office, behind your chair**. Close the laptop and nothing is there.
  The laptop screen stays black for 1 s first, with a faint shape in it.

### 8. The Quiet Minute (once per run, last night only)
- Now also event 3 in [NIGHT_EVENTS_PLAN.md](NIGHT_EVENTS_PLAN.md). Build it once, as an event.
- The radio cuts out. The owner's voice: "Turn the light off. Don't move while it's inside." The power dies.
- For 60 seconds tonight's visitor walks through the shop on its own route. You hear every step.
- **The rule is simple:** stand still while it faces you, move when it looks away. The office is safe if the door is closed.
- **Get caught:** the loud scare, and the current repair loses progress. **Survive:** a small bonus and the light comes back
  slowly.
- We switched off the wandering figures earlier because they had no point (`Lurker`, `Apparition`, `BackLotWatcher`,
  `DoorPeek`). This one is different: it has a rule, a reason and an end.

## What one night could feel like (20 minutes, visitor: the White Lady)

| Clock | What happens | Level |
| --- | --- | --- |
| 0 to 4 min | Normal work. One creak from the back. Nothing else. | Quiet |
| 6 min | You stop walking. One step too many. | Quiet |
| 9 min | Changing a tyre: fingers on the fender. Then nothing. | Medium |
| 11 min | On the camera: a white shape at the end of the parking lot. | Quiet |
| 13 min | Closing the shutter: bare feet, walking toward the office. | Medium |
| 14 to 16 min | Silence. The player checks every corner. **This is the scariest part, and it costs nothing.** | none |
| 17 min | Three blinks. The loud one. | **Loud** |
| after | 90 s of calm, then closing time. If you released an anomaly car: she is standing behind you. | Payoff |

## Rules for every scare

- **Fair:** there is always a sign first. A player should think "I knew it", not "that was random".
- **Never during** the tutorial, a dialogue, a purchase or a menu.
- **Co-op:** scare the player who is alone, and only show it to them. "Did you see that?" is part of the fun.
- **Light:** no strobe, no long white flash, no blood.
- **Comfort setting:** add "Scares: Full / Soft" to the gameplay menu. Soft keeps the figures but halves the volume and drops
  the camera shake and the lunge. Today Gameplay has no such setting.
- **Phones:** one figure at a time, moved on the client, with short sounds that are loaded before the night starts. No new
  lights.
- **Sounds:** use the library we have. New ones go through the asset gate first.
- **Age label:** Roblox rates fear content (Mild or Moderate) and separates "scary" from "horrifying". The owner should
  answer the maturity questionnaire again when Part 2 is in
  ([Roblox docs](https://create.roblox.com/docs/production/promotion/content-maturity)).

## Build order

| Step | What | Size | Needs |
| --- | --- | --- | --- |
| A (**built**) | One visitor per night, scare budget, four endings | M | nothing |
| B (**built**) | Monsters' bodies and the stalk walk | S | new uploads |
| C (**built**) | One step too many, Three blinks, Closer every time | S | A |
| + (**built**) | Owner request: door ram on the cameras with a power cut, rat at the trash | M | A and B |
| D | Fingers on the fender, Somebody is still in the car | M | A |
| E | Feet under the shutter | M | A and B |
| F | It forgot to breathe (as a real clue) | S | nothing |
| G | Comfort setting | S | A |
| H | The Quiet Minute | L | A, B and a playtest of C to E |

**First package: A + B + C (built 2026-12-23).** Small differences from the plan: the "swinging lamp" is a lamp that sputters, and
Three blinks counts as medium and can end in the loud lunge. It changes how every scare in the game feels and adds three new ones, without
new models.

## How we know it works

- Let 3 to 5 people play one full night without telling them anything. Watch for the moments when they **stop walking and
  look around**. That is dread. A scream only tells you the sound was loud.
- Ask afterwards: "Which one do you remember?" and "When were you most nervous?" If the answer to the second is a quiet
  part, the plan works.
- Listen with headphones. So far no scare sound has been judged by ear, only checked for loading.

## Decisions for the owner

1. ~~Is one loud scare per night all right?~~ Built that way with package one.
2. Should the Quiet Minute **cost something** when you are caught? (Recommended: lose repair progress, never a strike.)
3. Do you want the **comfort setting** next? It is not in the first package.
