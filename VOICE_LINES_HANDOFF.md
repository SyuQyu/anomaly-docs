# Voice lines: customers, shoppers, phone, radio, owner and the Lobby keepers

Places: Gameplay (82609083848662) and Lobby (111351856377896). Built 2026-12-26 by Pandu + Claude.

**State:** almost everything that is said in the game has a recording now. It is saved in both places: Lobby v617 and Gameplay v1110 (the new grandma voice is in there since v1109).
The new grandma is not published. Voices are ElevenLabs recordings, except the owner's opening speech (**Damos** from the team) and the grandma (Google Gemini, voice "Lumi").

## What players hear

- **Every character sounds like they look:** old customers have an old voice, young ones a young voice, and two people with the same voice still differ in pitch and pace. See "One voice per character".
- **Car customers:** every line, including "Name's Dewi Santoso", the complaint with the extra oil sentence, being locked out, waiting outside, the angry lines and the gibberish.
- **Walk-in shoppers:** the order ("Can I get one oil filter and two coolant?"), the thanks, leaving, and the lines of the strange ones.
- **Phone:** the caller, with his name, from the phone itself. Hanging up or the customer leaving stops the voice.
- **Radio:** all night event reports, warnings, calm lines, the lines with a player name (the voice leaves the name out, a bit of static covers the gap) and missing cars with the **plate spelled letter by letter**.
- **Owner:** the opening speech on the first night (Damos), the tutorial, the start of each night, the endings (Bill).
- **Guests:** Bang Windah and Banana Cat speak all their lines. Stock voices, not imitations. The lines of Ubi are recorded too, for when that guest is in the game.
- **The stranger:** the voice behind the back door, the whispers on the cameras, the escaped customer in the ending, and lines whose text already gives an anomaly away.
- **Lobby:** the supply keeper (2 lines) and the gacha keeper (10 lines). The typing sound is silent while they talk.
- Subtitles stay and wait for the voice.

## Who has which voice

| Role | Male | Female |
|---|---|---|
| Tired | Brian (**rejected, not used**) | Sarah |
| Nervous | Liam | Jessica |
| Chatty | George | Alice |
| Curt | Callum (**rejected, not used**) | Lily |
| Shopper | Chris | Matilda |
| Phone | Eric | Laura |
| Grandpa / Grandma | Spuds Oxley | **Lumi (Google Gemini)**, since 2026-12-27 |

Radio is Daniel, the owner is Bill (his opening speech is Damos), the stranger is River. Guests: Bang Windah is Liam, the cats are Jessica. Lobby: supply keeper Roger, gacha keeper Callum.

**Two voices were rejected by Roblox moderation:** `Male_Tired` and `Male_Curt`. The texts are the same as in the approved female versions, so it looks like a mistake, but we do not know which clip it was.
On Pandu's request they were uploaded once more on 2026-12-26 and **rejected again**, without a reason. Do not upload them a third time. Men are Chatty, Nervous or Grandpa for now. If an appeal works:

1. Copy a template in `VoiceLines`, name it `Male_Tired` or `Male_Curt` and set the sound id (in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)). The clip times are already in `VoiceClips`.
2. Add the personality to `VoiceConfig.CAST.Male` and to the `Cast` of the men who should have it in `VoiceConfig.LOOKS`.

## One voice per character

`VoiceConfig.LOOKS` has one row for each of the 26 characters: `Age`, `Speed` and `Cast` (the personalities this person can have). `Speed` is the `PlaybackSpeed` of the sound, so it changes pitch **and** pace:
below 1 is deeper and slower, above 1 is higher and faster. Keep it between about 0.9 and 1.1, or it sounds like a tape.

| Voice | Characters (speed) |
|---|---|
| Grandma | 38 (1.05), 43 (0.97) |
| Tired woman, young voice | 34 (0.98), 41 (1.05), 42 (1.01), 46 (1.02) |
| Nervous woman, young voice | 36 (0.96), 40 (1.04), 42 (1.01), 45 (1.06) |
| Chatty woman, middle-aged voice | 35 (0.96), 37 (1.04) |
| Curt woman | 39 (0.95), 44 (1.06) |
| Grandpa | 33 (0.98), 34 (1.02), 42 (1.06), 43 (0.94) |
| Nervous man, young voice | 36 (1.04), 39 (0.93), 41 (1), 45 (0.97) |
| Chatty man, middle-aged voice | 35 (0.92), 37 (0.98), 38 (1.05), 40 (1.01), 44 (0.95), 45 (0.97) |

- Women are `Character_<n>_Female`, men are `Character_Male_<n>`. 45 (man) is the training customer: keep `Nervous` in his `Cast`, the tutorial asks for it.
- **Phone and shoppers** have one voice for each gender, so `ROLE_SPEED` makes the young ones a bit higher and the old ones deeper, on top of the character's own `Speed`.
- **Grandma and Grandpa have their own words** in `CustomerConfig.PERSONALITIES`: `Complaints` for each fault, `Leaks`, and `Answers` for "What" and "HowLong". Any personality can have these. Without them the shared lines are used.
- **They never come as walk-in shoppers** (`CustomerConfig.NOT_SHOPPERS`), because the shopper voices are not old. Use `CustomerLooks.PickShopper` for shoppers.
- **It gives nothing away.** The voice follows the look, and normal and strange customers have the same looks. On the phone, a caller with the customer's name has the customer's voice, and a harmless caller with another name has the voice of a random character.
- **New character:** add a row in `LOOKS`. Without a row it gets a random personality of its gender at normal speed.

## Still silent

| What | Why |
|---|---|
| The guests MrBeast and IShowSpeed | nobody chose a voice for them yet. A stock voice is fine, never a cloned or imitated one |
| Grandpa: "That's not my name on the order...", "It has always been...", "I already paid...", "Why is it closed?..." | not recorded, the ElevenLabs credits are used up |
| Grandpa: waiting outside a closed shop and the angry lines | same reason |
| Dispatch on the phone: "Registered to ... Nothing on file." and "The registered owner is dead. They died in that car." | new in v1137, not recorded yet. The other Dispatch answers have a voice |
| Orders of three or more of the same thing | cannot happen now (`RetailCustomerConfig.FETCH`), so not recorded |
| The old lines of browsing shoppers (`LINES.Total`, `Checkout`, `OutOfStock`, `Blocked`, `Nothing`, `Hollow`) | not used while `FETCH.Enabled` is on |

## Where it lives

| Part | Gameplay | Lobby |
|---|---|---|
| All clips: text, start, seconds, per voice | `ReplicatedStorage.Shop.VoiceClips` | `ReplicatedStorage.Voice.VoiceClips` |
| Finds the clips for a sentence | `Shop.VoiceBook` | `Voice.VoiceBook` (same code) |
| Names and the gap between pieces | `Shop.VoiceShared` | `Voice.VoiceShared` (same) |
| One `Sound` per voice: id, volume, distance | `Shop.VoiceLines` (17) | `Voice.VoiceLines` (2) |
| Plays them | `ShopSystem.VoiceService` (server) | `LobbyClient.KeeperVoice` (client) |
| Settings, and who has which voice | `ShopSystem.VoiceConfig` | `VOICE` in `GachaCounterConfig` and `SupplyCounterConfig` |

Volume: the effects slider in both places. Change loudness or distance on the `Sound` in `VoiceLines`, not in a script.

Source files are on Pandu's PC in `assets/voice` (`done/paid` = one WAV per clip, `upload` = what was uploaded, `scripts` = how it was cut and packed).

## How it works

- **One sound file per voice.** Each clip is a part of it (`PlaybackRegion`), half a second apart. 1010 clips in Gameplay, 12 in the Lobby.
- **`VoiceBook.Find(voice, text)`** ignores capitals and punctuation. First it looks for the whole sentence. If there is none, it builds the sentence from recorded pieces, longest first.
  The pieces must cover the **whole** text, otherwise it stays silent. So a sentence is never cut off halfway.
- Single letters and numbers only match plates (capital letters).
- **`VoiceService.Speak(anchor, voice, text, speed)`** plays the pieces one after another and returns the real length at that speed, or 0. `VoiceOf` and `SpeedOf` give the voice and speed of a customer. A new line on the same anchor replaces the old one. `VoiceService.Stop(anchor)` ends it.
- Customers, shoppers and callers fall back to the stranger, then to `Guest`, when their own voice does not have the line (always at normal speed). The radio and the owner do not.
- **The opening speech** is the voice `Opening`: 11 clips, same texts as `COPY.Opening` in `TutorialConfig`. It starts in the van scene (`TutorialConfig.OPENING.PHASES`) and runs through the first two steps. Skipping the tutorial stops it.
- **Text with a changing part that is not recorded** (player names, the finding at the counter): the caller passes the raw text, for example `"%s, are you still at the shop?"`, as the recorded one.
- `VoiceService.Recorded(voice, list)` keeps only the lines that voice has.
- The radio waits for customers (`VoiceService.Talking()`, `TALK_HOLD`). Night event reports do not wait.
- Loading at join is one voice after another: radio and owner first (`LoadOrder` on the sounds).

## Add or change a line

1. Changing a text in a config makes that line silent, unless the new text can be built from pieces. A new customer name, product or fault needs a recording for **every** voice that says it.
2. Record it, bring it to about -18 LUFS, add it to the **end** of the voice file, upload the file to the group (100 sounds in 30 days, about 59 used) and wait for "Approved".
3. Set the new id on the `Sound`, and add the row (text, start, seconds) in `VoiceClips`.
4. **A voice must never tell who is an anomaly.** Normal and strange customers use the same voices. The stranger only says lines whose text already gives it away.

## The grandma voice (Google Gemini)

Pandu chose this voice from five Gemini samples to replace the ElevenLabs grandma. All her lines were recorded again, so the voice never changes in the middle of a talk. 59 clips, 15 more than before.

- **Where:** [Google AI Studio](https://aistudio.google.com/generate-speech), model `gemini-3.8-flash-tts`, the ready-made voice **Lumi**. Free, no card. "Voice Design", voice copying and the big voice library ask for billing: don't use them.
- **Style text** (use the same one, or she sounds like another person): "A real 78-year-old grandmother from a small American town. Low, worn, naturally aged voice with a soft crackle. Warm, unhurried, everyday conversation. Not acting, not theatrical."
  Added for several lines at once: "Each line is a separate recording: leave a full second of silence after every line."
  For the lines outside the locked shop: "She stands outside a locked garage, annoyed and hurt, raising her old voice so somebody inside hears her."
- **Two takes** of each part. The pauses are not regular, so every clip was cut by the words that were recognised, not by silence.
- **Go back to the old voice:** put `TemplateBackups["2026-12-27_BeforeGeminiGrandma"].Female_Grandma` and `ScriptBackups["2026-12-27_BeforeGeminiGrandma"].VoiceClips` back. Always both: the clip times belong to one sound file.

## Licence

Recorded in December 2026 on a **paid ElevenLabs plan (Starter)**, which includes commercial use. The plan ends on 2027-01-26 and has no credits left: new lines need a new month. The opening speech was recorded by Damos for this game.
The grandma was made with the free tier of Google AI Studio. Google does not claim to own what you make, but the terms do not clearly say that free-tier results may be used commercially. Check that before publishing, or record her again. The older recordings from the free plan are no longer used by the game. They are only in
`ServerStorage.TemplateBackups["2026-12-26_VoiceLinesFreePlan"]`: do not put them back in the game.

## Tested in Play (solo, PC)

- **One voice per character:** all 26 characters say their hello with the right voice, and the sound is as long as expected at its speed. A script checked that every character has a voice for every fault, answer and name.
  Two real talks from hello to yes or no: grandma (0.97) and grandpa (0.94). Also a shopper (1.092) and a phone call (0.884).
- **Grandma (Gemini, 2026-12-27):** both characters, whole talks, paying at the counter, "later", "I already paid", keeping the car and all three angry lines, and the shop closing in front of her.
- **Guests:** Bang Windah and Banana Cat from hello to yes, all sentences with sound. All lines of the three talking guests are found. The two silent ones give no error.
- **Opening speech:** three times, subtitles fit, skipping stops it.
- **Coverage by script:** 8349 sentences (every voice with every line, all 108 customer names, all orders of one or two products, plates) find their clips. The four that were missing were recorded afterwards.
- **Gameplay:** tutorial line, start of night 1, a plate, a line with a player name, calm lines, a real customer from hello to yes, a phone call, the knock event from start to end, a shopper's order.
- **Lobby:** both keepers. Greeting, not enough coins, pull 1, pull 10, both results, goodbye, supply shop and back.
- Measured on the client: the voice starts after about 0.03 s and stops at the end of its clip.
- All 275 scripts (Gameplay) and 88 scripts (Lobby) compile. No errors from the new code.

## Not tested

- **Nobody has listened to all of it.** A computer checked the words. It is worst at names. Listen to the names and to sentences built from pieces first.
- Loudness next to rain and engines, two players, a real phone or tablet (memory: about 30 minutes of sound), a full night, the locked-in event and the ending with the escaped customer.
- First names do not follow the look, so a man can be called Ratna. That was already so, but with a voice you notice it more.
- Grandpa paying at the counter and the car being kept: the clips are there, but only the talk outside was played. The body swap clue with an old voice was not played either.

Backups: Gameplay `ScriptBackups["2026-12-26_BeforeVoicePerCharacter"]`, before that `2026-12-26_BeforeOpeningAndGuestVoices` and `2026-12-26_BeforePaidVoices`, Lobby `ScriptBackups["2026-12-26_BeforeKeeperVoices"]`. Older: `2026-12-26_BeforeRobloxVoices`, `2026-12-26_BeforeVoices`.
