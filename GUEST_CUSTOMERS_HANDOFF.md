# Special guests: customers who dance and are not anomalies

Built 2026-12-24 (Pandu + Claude), Gameplay place. Idea from the staff thread "event2 unik untuk bengkel": famous-looking
people drive in as normal customers, dance, and **are not anomalies**. Players who quarantine them get a strike.

## What the player sees

- Radio line when the guest is on the way (only if the waiting room radio is on). It says the dancing visitor is harmless.
- The guest always drives in (never towed), talks with their own lines, and dances:
  - while they stand outside and wait for you to talk,
  - now and then while they wait inside (instead of the normal phone or stretch acts),
  - for 8 seconds after you release the car, with confetti.
- Music plays from the guest while they dance outside and in the finale. It stops when you talk to them. Each guest has their own song (see "Songs").
- Every player within 45 studs gets a notice, once per server per guest (see "Achievement").
- They tip more than other customers.

| Guest | Name in game | Dance | Tip | State |
|---|---|---|---|---|
| `Streamer` | Bang Windah | `LiveShow`: palms-up "huh?" shrug, hand chops, crab squat hops with kicks | x2 | own body, supplied by the owner |
| `BigSpender` | MrBeast | `Jackpot`: wide stance with arm swaps, chicken flap with crossed steps, side sway, arms-up "TADA" | x3 | own body, supplied by the owner |
| `Speed` | IShowSpeed | `SpeedRush`: sprint on the spot, big "Siu" jump and landing, low shimmy | x2 | own body, supplied by the owner |
| `BananaCat` | Banana Cat | `BananaBounce`: side waddle, bouncy hops, low twist | x2 | own body, supplied by the owner |
| `PotatoCat` | Ubi | not made yet | x2 | off, needs its own model |

**Real names and models (owner decision, Pandu, 2026-12-24).** The guests were parody characters first (Bang Nitro, Mister Jackpot). The owner
then chose the two supplied models and the real names, knowing the likeness, copyright and moderation risk. No permission from the
two creators or from the makers of the models is on file. IShowSpeed and Banana Cat were added later the same day on the same terms: the texture
names in the IShowSpeed file show that it was taken from Fortnite, and the Banana Cat file has no licence. A Spider-Man model was not added
(character owned by Marvel and Sony, in a game that sells passes). To go back: see "Go back to the parody versions".

## Rules

- Story: 60% of nights have one guest, from customer 2 on, only on a customer that is not an anomaly.
- Endless: 12% per customer, at least 5 customers apart.
- A guest never gets anomaly clues, decoy signs or the oil leak complaint. `AnomalyDirector.Trigger` returns nothing for them.
- A guest without a template, or whose `Acts.Dance` has no `AnimationId`, is skipped. Four guests have a dance now, so all four are live once the place is published.
- Guests use their own random numbers, so the rest of the night is the same as before.

## Achievement

- `GuestService.meet` runs each time a dance outside or a finale starts or stops. It greets every player within `MEET_RADIUS` (45 studs).
- `Badge` in `GuestConfig.GUESTS.<id>` is the Roblox badge id. Made on 2026-12-24 (free, enabled):

| Guest | Badge | Id | Icon |
|---|---|---|---|
| `Streamer` | Met Bang Windah | 2041460329136668 | 102485397336050 |
| `BigSpender` | Met MrBeast | 319555524931412 | 133435566695525 |
| `Speed` | Met IShowSpeed | 1496229862745500 | 111214806557676 |
| `BananaCat` | Met Banana Cat | 153171553881511 | 87243923612883 |
| `PotatoCat` | none yet (`Badge` is 0, the guest has no body yet) | | |

- The names and icons of the first two were changed on the live badges the same day (first: Met Bang Nitro 118079641291741, Met Mister Jackpot 94033356771209).
- **A Play test in Studio gives the real badge** to the account that is logged in. All four badges have 1 owner now: the Studio test account.
- The icons are our own screenshots from the game. The lobby lists all four: [ACHIEVEMENTS_HANDOFF.md](ACHIEVEMENTS_HANDOFF.md).

| Case | Notice (`ShiftShared.COPY.Notices`) |
|---|---|
| Badge is 0, or the award failed | `GuestSeen`: "Special guest: %s! Enjoy the show." |
| Badge awarded now | `GuestMet`: "Achievement unlocked: you met %s!" |
| Player already had the badge | `GuestBack`: "%s is back for another dance." |

- A failed award is tried again at the next dance start or stop.
- New guest: the owner approves, create a badge (public, cannot be deleted), put the id in `Badge` and add a line to the lobby's `AchievementConfig.LIST`.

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
| Uploaded clips (group 225192202) | see "Bodies and clips" |
| Music and confetti | `Guest_*.HumanoidRootPart.PartyMusic` (Sound) and `PartyPoint` (emitters `Gold`, `Mint`, `Sky`) |
| Notice text | `ReplicatedStorage.Shop.ShiftShared` `COPY.Notices` (`GuestMet`, `GuestSeen`, `GuestBack`) |

`LeaderboardConfig` got `NextGuest` in **both places** (it must stay identical).

## Add or change a guest

1. Put the body in `ServerStorage.NpcCharacters.Guest_<Name>`: same bones and children as the other characters.
2. Pick a dance in `DanceSpec` (keys per beat, tempo, stance) or write a new one.
3. `BuildNpcMotion.Dance(model, danceName)` returns the clip for that body. Upload it as a **new** asset and put the id in `Acts.Dance`.
4. Copy `PartyMusic` and `PartyPoint` from another guest into the new `HumanoidRootPart`, then give `PartyMusic` its own song (see "Songs").
5. Add the row in `GuestConfig.GUESTS`.

A new body needs its own clip: build and upload the dance again for that body.

## Songs (since 2026-12-24)

Each guest has their own song from the Roblox audio store, set on `Guest_*.HumanoidRootPart.PartyMusic`. No script changed.

| Guest | Song | Artist | ID | Volume | Loop (seconds) | Why this one |
|---|---|---|---|---|---|---|
| `BigSpender` | MrBeast Theme Song (CG5 Remix) | CG5 | 140254667076250 | 0.35 | 13.22 to 66.186 | the official release of the song itself |
| `Streamer` | Pargoy Cenat Cenut | DJ FUNKOT | 111530724718992 | 0.65 | 3.58 to 67.58 | Indonesian party music, in place of "Aur-auran" |
| `Speed` | ¡SIUUU! | Arena Legends | 133718220733134 | 1 | 14.91 to 74.91 | football song with his catchphrase, in place of "World Cup" |
| `BananaCat` | Hapi Cat | KiChi | 113978834841336 | 1 | 9.25 to 60.314 | cat song at almost the same tempo as "My Happy Song" |

- **The original songs of the last three are not in the store.** Recordings from YouTube are not ours to upload, so don't upload them.
- **The loop skips the quiet intro.** `PlaybackRegionsEnabled` is on, and `PlaybackRegion` and `LoopRegion` hold the same range. It starts on a beat and
  is a whole number of bars long, so the repeat stays in time. A new song needs its own range.
- **Volumes are set by measured loudness**, so no guest is much louder than another.
- The song goes on where it stopped: the finale continues from the point where the dance outside ended.
- Old song for all four: "Rhythm Of Your Soul" (9044694300, volume 0.5). Backup: `ScriptBackups.2026-12-24_BeforeGuestMusic`.

Tested in Play on stand-ins, all four: own song while dancing outside, stops at `Dialogue`, plays again in the finale, stops after it, and repeats at the
end of the range. The client loaded and played every song.

**Not tested:** nobody has listened to the songs or checked the lyrics yet (chosen by title, tempo and loudness). Also a real customer with the new
songs, a phone, a live server.

## Bodies and clips (since 2026-12-24)

Both models were re-rigged in Blender to the bones of our own customers (`Character_Male_34` and `Character_Male_36`), so all code for walking, sitting,
driving and talking works unchanged. Mesh, texture and clips are uploaded under the group.

| | `Streamer` | `BigSpender` |
|---|---|---|
| Source file | `windah.glb` | `MrBeastfbx.fbx` |
| Model / mesh / texture | 73212687866781 / 114967207052912 / 125013889457979 | 76088387548882 / 103522425143757 / 106497713601716 |
| Triangles | 18,784 | 18,798 |
| Dance (`Acts.Dance`) | 102265206764104 | 73153950823265 |
| Idle (`Animations.Idle`) | 129609421381525 | 133794090983493 |
| Walk (`Animations.Walk`, `Acts.WalkAlt`) | 134661006703246 | 134653055859485 |
| `WalkReference` | 4.83 | 5.69 |

- The other clips (Sit, Run, Reach, the other Acts) are the ones the old bodies used.
- Source files, the rig script (`tools/rig_guest.py`) and previews are on Pandu's PC: `game general/assets/guest_characters/`.
- Asset check: [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md), "Guest characters".

### IShowSpeed and Banana Cat (added later on 2026-12-24)

| | `Speed` | `BananaCat` |
|---|---|---|
| Source file | `ishowspeed-fortnite-skin.zip` | `banana-cat.zip` |
| Model / mesh / texture | 122489323973555 / 106220974028731 / 106040547170552 | 73341529532834 / 138415111466021 / 77037489604370 |
| Triangles | 18,950 | 11,000 |
| Dance | 89269185172714 | 81823114512356 |
| Idle | 83229804814245 | 82722284564264 |
| Walk (also `Acts.WalkAlt`) | 94908775901866 | 76029408583363 |
| Sit / rest while seated | shared clips | 114577571794439 / 74805591448663 (also `Acts.SitLook`) |
| `WalkReference` | 6.26 | 3.7 |

- Model 105766687859901 is a first upload of the IShowSpeed body that came out too dark (vertex colours). It is not used.
- **Banana Cat has short legs** (4.5 studs tall, hips 1.1 studs above the ground). The file had no bones, so `rig_guest.py` (`bare`) builds them, and
  makes the legs and arms a little longer. Its template is scaled down so that the root part and `HipHeight` fit the legs.
- **`Model:ScaleTo` also shrinks the talk prompt distance, sound range, confetti and `WalkSpeed`.** After scaling a guest, copy those values from another
  guest. Without that, the Talk prompt only showed from 4.8 studs.
- **Seated pose for short legs:** `BuildNpcMotion.Sit(model)` makes `Animations.Sit` and `Acts.SitRest` from the `Sit` table of the style in `NpcMotionSpec`
  (new module `SitMotion`). Only `BananaCat` uses it. The shared clip left the cat floating above the bench.
- `SitPhone`, `SitTexting` and the standing phone acts are still the human clips for `BananaCat`. Not looked at yet.

### Go back to the parody versions

1. Take both guest models and `GuestConfig` from `ServerStorage.ScriptBackups.2026-12-24_BeforeGuestModels` (old names, bodies and dances
   92366647065500 and 86565835464521).
2. Rename both badges and put the old icons back.
3. Change the two lines in the lobby's `AchievementConfig.LIST`.

### Cat guest (Meshy, not in the game yet)

A calico cat in green overalls (`PotatoCat`, 10K triangles) and a baked sweet potato prop (3K) exist in Pandu's Meshy account. Not downloaded or
uploaded. Next: rig to our bones, upload, make a dance.

## Tested in Play (2026-12-24, IShowSpeed and Banana Cat, story Easy, night 1)

- Both as a customer (a test script forced a normal, not anomalous, customer): drove in, got out, danced with music, notice on screen, stopped when
  talked to, own name and lines.
- `BananaCat` also: job accepted, walked back, drove into bay 1, walked to the waiting room and sat down.
- Seated: both on the bench side by side on stand-ins, with the final clips.
- Finale: called directly on stand-ins. Dance, music and confetti ran, then stopped. **Not a real release.**
- Badges (made later that day): the game code awarded both on the finale, with the notice "Achievement unlocked: you met ...!". Stand-ins again.
- No errors from the guest code.

**Not tested:** `Speed` driving into the bay, the finale after a real release, both dancing inside, co-op, Endless, phones, a live server.

## Tested in Play (2026-12-24, new bodies, story Easy, night 1)

- `BigSpender` was the first customer: drove in, danced with music, stopped when talked to, said his own name and lines.
- `Streamer` as a customer (a test script forced a normal, not anomalous, customer): radio line, drove in, danced with music, took the job, parked, sat on the
  bench, stood up, walked, looked around and danced inside.
- Both badges were awarded by the game code and are owned by the Studio test account.
- Finale: called directly on stand-ins with both bodies. Dance, music and confetti ran, then stopped. **Not a real release.**
- Driving pose checked in Edit mode in the Murphy and the Roadster: hands at the wheel, head under the roof.
- No errors from the guest code.

**Not tested:** the finale after a real release, `BigSpender` waiting inside with the new body, a guest that gets quarantined, the 60% chance over many
nights, Endless, co-op, phones, a live server.

## Tested in Play (2026-12-24, guest party, old bodies, story Easy, night 1)

- `BigSpender` (forced) came as the first car customer. Outside: `Jackpot` clip and music play, the client got `GuestSeen` from about 37 studs away.
- Talking to him: state `Dialogue`, dance and music stop at once.
- Finale: called directly on a stand-in customer with the `Streamer` body. Dance, music and confetti ran for 8 s, then all stopped. **Not a real release.**
- The `GuestMet` notice was sent by hand and shows on screen on a PC. No errors from the guest code.

## Tested in Play (2026-12-24, first version, story Easy, night 1, old dances registered for the test only)

- Both guests came, one per run: `Streamer` as customer 1 (forced), `BigSpender` as customer 2 with the admin button. After the admin button the
  first customer was an anomaly, so the guest waited for the next normal one, as planned.
- Both: radio line, drove in, not an anomaly, danced outside, stopped when talked to, own name and lines, paid, danced again before leaving.
- `BigSpender` danced four times while waiting inside for about two minutes.
- Tips: $62 (Streamer) and $63 (BigSpender). The shift report shows the guest as NORMAL, Released, RIGHT.
- No script errors from the game.

What is still not tested: see the first list ("new bodies").
