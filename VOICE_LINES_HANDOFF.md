# Voice lines: customers, shoppers, phone, radio, owner and the Lobby keepers

Places: Gameplay (82609083848662) and Lobby (111351856377896). Built 2026-12-26 by Pandu + Claude.

**State:** almost everything that is said in the game has a recording now. It is in Team Create in both places. The last saved versions (Gameplay v1080, Lobby v613) are from **before** this change.
Not published. Voices are ElevenLabs recordings.

## What players hear

- **Car customers:** every line, including "Name's Dewi Santoso", the complaint with the extra oil sentence, being locked out, waiting outside, the angry lines and the gibberish.
- **Walk-in shoppers:** the order ("Can I get one oil filter and two coolant?"), the thanks, leaving, and the lines of the strange ones.
- **Phone:** the caller, with his name, from the phone itself. Hanging up or the customer leaving stops the voice.
- **Radio:** all night event reports, warnings, calm lines, the lines with a player name (the voice leaves the name out, a bit of static covers the gap) and missing cars with the **plate spelled letter by letter**.
- **Owner:** the tutorial, the start of each night, the endings.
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

Radio is Daniel, the owner is Bill, the stranger is River. Lobby: supply keeper Roger, gacha keeper Callum.

**Two voices were rejected by Roblox moderation:** `Male_Tired` and `Male_Curt`. The texts are the same as in the approved female versions, so it looks like a mistake, but we do not know which clip it was.
They were not uploaded a second time. Men are Chatty or Nervous for now. If an appeal works:

1. Copy a template in `VoiceLines`, name it `Male_Tired` or `Male_Curt` and set the sound id (in [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md)). The clip times are already in `VoiceClips`.
2. Add the personality to `VoiceConfig.CAST.Male`.

## Still silent

| What | Why |
|---|---|
| Guests that look like real people | they must not get a voice, and never a cloned one |
| Orders of three or more of the same thing | cannot happen now (`RetailCustomerConfig.FETCH`), so not recorded |
| The old lines of browsing shoppers (`LINES.Total`, `Checkout`, `OutOfStock`, `Blocked`, `Nothing`, `Hollow`) | not used while `FETCH.Enabled` is on |

## Where it lives

| Part | Gameplay | Lobby |
|---|---|---|
| All clips: text, start, seconds, per voice | `ReplicatedStorage.Shop.VoiceClips` | `ReplicatedStorage.Voice.VoiceClips` |
| Finds the clips for a sentence | `Shop.VoiceBook` | `Voice.VoiceBook` (same code) |
| Names and the gap between pieces | `Shop.VoiceShared` | `Voice.VoiceShared` (same) |
| One `Sound` per voice: id, volume, distance | `Shop.VoiceLines` (13) | `Voice.VoiceLines` (2) |
| Plays them | `ShopSystem.VoiceService` (server) | `LobbyClient.KeeperVoice` (client) |
| Settings | `ShopSystem.VoiceConfig` | `VOICE` in `GachaCounterConfig` and `SupplyCounterConfig` |

Volume: the effects slider in both places. Change loudness or distance on the `Sound` in `VoiceLines`, not in a script.

Source files are on Pandu's PC in `assets/voice` (`done/paid` = one WAV per clip, `upload` = what was uploaded, `scripts` = how it was cut and packed).

## How it works

- **One sound file per voice.** Each clip is a part of it (`PlaybackRegion`), half a second apart. 883 clips in Gameplay, 12 in the Lobby.
- **`VoiceBook.Find(voice, text)`** ignores capitals and punctuation. First it looks for the whole sentence. If there is none, it builds the sentence from recorded pieces, longest first.
  The pieces must cover the **whole** text, otherwise it stays silent. So a sentence is never cut off halfway.
- Single letters and numbers only match plates (capital letters).
- **`VoiceService.Speak(anchor, voice, text)`** plays the pieces one after another and returns the length, or 0. A new line on the same anchor replaces the old one. `VoiceService.Stop(anchor)` ends it.
- Customers, shoppers and callers fall back to the stranger when their own voice does not have the line. The radio and the owner do not.
- **Text with a changing part that is not recorded** (player names, the finding at the counter): the caller passes the raw text, for example `"%s, are you still at the shop?"`, as the recorded one.
- `VoiceService.Recorded(voice, list)` keeps only the lines that voice has.
- The radio waits for customers (`VoiceService.Talking()`, `TALK_HOLD`). Night event reports do not wait.
- Loading at join is one voice after another: radio and owner first (`LoadOrder` on the sounds).

## Add or change a line

1. Changing a text in a config makes that line silent, unless the new text can be built from pieces. A new customer name, product or fault needs a recording for **every** voice that says it.
2. Record it, bring it to about -18 LUFS, add it to the **end** of the voice file, upload the file to the group (100 sounds in 30 days, 52 used) and wait for "Approved".
3. Set the new id on the `Sound`, and add the row (text, start, seconds) in `VoiceClips`.
4. **A voice must never tell who is an anomaly.** Normal and strange customers use the same voices. The stranger only says lines whose text already gives it away.

## Licence

Recorded in December 2026 on a **paid ElevenLabs plan (Starter)**, which includes commercial use. The older recordings from the free plan are no longer used by the game. They are only in
`ServerStorage.TemplateBackups["2026-12-26_VoiceLinesFreePlan"]`: do not put them back in the game.

## Tested in Play (solo, PC)

- **Coverage by script:** 8349 sentences (every voice with every line, all 108 customer names, all orders of one or two products, plates) find their clips. The four that were missing were recorded afterwards.
- **Gameplay:** tutorial line, start of night 1, a plate, a line with a player name, calm lines, a real customer from hello to yes, a phone call, the knock event from start to end, a shopper's order.
- **Lobby:** both keepers. Greeting, not enough coins, pull 1, pull 10, both results, goodbye, supply shop and back.
- Measured on the client: the voice starts after about 0.03 s and stops at the end of its clip.
- All 275 scripts (Gameplay) and 88 scripts (Lobby) compile. No errors from the new code.

## Not tested

- **Nobody has listened to all of it.** A computer checked the words. It is worst at names. Listen to the names and to sentences built from pieces first.
- Loudness next to rain and engines, two players, a real phone or tablet (memory: about 30 minutes of sound), a full night, the locked-in event and the ending with the escaped customer.
- First names do not follow the look, so a man can be called Ratna. That was already so, but with a voice you notice it more.

Backups: Gameplay `ScriptBackups["2026-12-26_BeforePaidVoices"]`, Lobby `ScriptBackups["2026-12-26_BeforeKeeperVoices"]`. Older: `2026-12-26_BeforeRobloxVoices`, `2026-12-26_BeforeVoices`.
