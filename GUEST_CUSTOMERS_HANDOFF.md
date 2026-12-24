# Special guests: customers who dance and are not anomalies

Built 2026-12-24 (Pandu + Claude), Gameplay place. Idea from the staff thread "event2 unik untuk bengkel": famous-looking
people drive in as normal customers, dance, and **are not anomalies**. Players who quarantine them get a strike.

## What the player sees

- Radio line when the guest is on the way (only if the waiting room radio is on). It says the dancing visitor is harmless.
- The guest always drives in (never towed), talks with their own lines, and dances:
  - while they stand outside and wait for you to talk,
  - now and then while they wait inside (instead of the normal phone or stretch acts),
  - for 5 seconds after you release the car.
- They tip more than other customers.

| Guest | Name in game | Dance | Tip | State |
|---|---|---|---|---|
| `Streamer` | Bang Nitro | `Chop`: forearm held flat, small bounce, hand chops | x2 | stand-in body (copy of `Character_Male_34`) |
| `BigSpender` | Mister Jackpot | `Straddle`: wide low stance, arms swap across the chest, then side steps | x3 | stand-in body (copy of `Character_Male_36`) |
| `PotatoCat` | Ubi | not made yet | x2 | off, needs its own model |

**They are original parody characters.** Do not model a real streamer or YouTuber, and do not use their name: that is a likeness
and moderation risk on Roblox.

## Rules

- Story: 60% of nights have one guest, from customer 2 on, only on a customer that is not an anomaly.
- Endless: 12% per customer, at least 5 customers apart.
- A guest never gets anomaly clues, decoy signs or the oil leak complaint. `AnomalyDirector.Trigger` returns nothing for them.
- A guest without a template, or whose `Acts.Dance` has no `AnimationId`, is skipped. So the feature is silent until the dances are uploaded.
- Guests use their own random numbers, so the rest of the night is the same as before.

## Where

| What | Where |
|---|---|
| Chances, names, lines, tip, radio text | `ShopSystem.GuestConfig` |
| Who comes, the dancing, the finale (single owner) | `ShopSystem.GuestService` |
| Look, name, lines | `CustomerService.Board` and `Arrive` ask `GuestService` first |
| Acts while waiting | `CustomerWaitService` (`habits`) reads `GuestConfig.WATCH_*` |
| Invite and tip | `ShiftService` (`serve`, `run`, `runEndless`, `settle`) |
| Admin button "Next customer is a dancing guest" | `AdminConfig`, `AdminServer` (`NextGuest`), voids the leaderboards like the other cheats |
| Bodies | `ServerStorage.NpcCharacters.Guest_*` (attribute `Dance` = name in `DanceSpec`) |
| Dances | `ServerStorage.NpcMotionAuthoring.DanceMotion` and `DanceSpec` |

`LeaderboardConfig` got `NextGuest` in **both places** (it must stay identical).

## Add or change a guest

1. Put the body in `ServerStorage.NpcCharacters.Guest_<Name>`: same bones and children as the other characters.
2. Pick a dance in `DanceSpec` (keys per beat, tempo, stance) or write a new one.
3. `BuildNpcMotion.Dance(model, danceName)` returns the clip for that body. Upload it as a **new** asset and put the id in `Acts.Dance`.
4. Add the row in `GuestConfig.GUESTS`.

## Models (Meshy, not in the game yet)

Made 2026-12-24 in Pandu's Meshy account from generated images of invented characters. Nothing is downloaded or uploaded to Roblox yet.

| Model | State |
|---|---|
| Calico cat in green overalls (`PotatoCat`) | textured 3D, 10K triangles version made |
| Baked sweet potato (prop for the cat) | textured 3D, 3K triangles version made |
| Streamer: curly hair, glasses, white t-shirt, jeans, blue flip-flops, headset | image only, waiting for the owner's choice |
| Game show host: red hair, moustache, purple blazer | image only, waiting for the owner's choice |

Next: download, rig to the same bones as the other characters, upload, make a dance for the cat.

## Tested in Play (2026-12-24, story Easy, night 1, dances registered for the test only)

- Both guests came, one per run: `Streamer` as customer 1 (forced), `BigSpender` as customer 2 with the admin button. After the admin button the
  first customer was an anomaly, so the guest waited for the next normal one, as planned.
- Both: radio line, drove in, not an anomaly, danced outside, stopped when talked to, own name and lines, paid, danced again before leaving.
- `BigSpender` danced four times while waiting inside for about two minutes.
- Tips: $62 (Streamer) and $63 (BigSpender). The shift report shows the guest as NORMAL, Released, RIGHT.
- No script errors from the game.

**Not tested:** the real uploaded dances (ids are still empty, so players see no guests yet), the 60% chance over many nights, Endless, a guest that
gets quarantined, co-op, phones.
