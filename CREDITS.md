# Credits and third-party licences

Anything that needs credit in the game description or a credits screen goes here. Keep this list complete before
publishing.

## Voice of the shop owner (opening speech)

The owner's speech at the start of the first night is spoken by **Damos** from our team. Used as `ReplicatedStorage.Shop.VoiceLines.Opening` in Gameplay.

- Credit line: Shop owner (opening) voiced by Damos

## Voice lines (ElevenLabs, paid plan)

All other voices in Gameplay and in the Lobby, except the grandma (below), were made with [ElevenLabs](https://elevenlabs.io) on a paid plan (Starter, December 2026). That plan includes commercial use. A credit is not required, but nice to have.

- Used as: `ReplicatedStorage.Shop.VoiceLines` in Gameplay and `ReplicatedStorage.Voice.VoiceLines` in the Lobby. Details: [VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md)
- Credit line: Voices by ElevenLabs (elevenlabs.io)
- Do not use the older recordings in `TemplateBackups["2026-12-26_VoiceLinesFreePlan"]`: they are from the free plan (non-commercial).

## Grandma customer voice (Google Gemini)

The grandma customers were made with [Google AI Studio](https://aistudio.google.com), model `gemini-3.8-flash-tts`, ready-made voice "Lumi", on the free tier (December 2026). Used as `ReplicatedStorage.Shop.VoiceLines.Female_Grandma` in Gameplay.

- No credit line is asked for. The terms do not clearly say that free-tier results may be used commercially: check this before publishing.

## Battery charger (CC BY 4.0)

"Battery Charger" by Henry Vu (@03HenryV04), licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Credit is **required**.

- Source: https://sketchfab.com/3d-models/battery-charger-d0bf5baae52b45d6b44db4dfe21b729c
- Uploaded model (group 225192202): 126633735873780 (box, red clamp and black clamp split in Blender; coiled cables
  and power cord removed)
- Used as: the look of `ServerStorage.RepairTemplates.BatteryCharger` (Shell* parts, PosLead, NegLead).
- Credit line: "Battery Charger" by Henry Vu is licensed under Creative Commons Attribution (CC BY 4.0)

## Warehouse shelving (CC BY 4.0)

"Warehouse Shelving Unit" by jimbogies, licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Credit is **required**.

- Source: https://sketchfab.com/3d-models/warehouse-shelving-unit-788cc9b477684951934ff8b1ebb978e1
- Uploaded model (group 225192202): 112019572219818
- Used as: the frame and boards of the Fluids, Parts and Tools shelf templates (`ReplicatedStorage.Shop.DecorTemplates`);
  the full unit with boxes is kept in `ServerStorage.ImportedAssets.WarehouseShelvingUnit`.

## Car models (CC BY 4.0)

All seven are by Daniel Zhabotinsky, licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Commercial use is allowed, but
credit is **required** wherever the game is presented (game description or an in-game credits screen).

| In game | Source model | URL | Uploaded mesh (group 225192202) |
|---|---|---|---|
| Riverside | Riverside '88 | https://sketchfab.com/3d-models/8509a7f82665442592627940b7a1cfab | 119885072805510 |
| Kiri | Kiri '10 | https://sketchfab.com/3d-models/7fd6e15785fa4aa9bfd6e31eb7c97ba6 | 91941772342929 |
| Fairheaven | Fairheaven SW '84 | https://sketchfab.com/3d-models/aa0becb6e854422596cac6b21bf79787 | 123839725025114 |
| Negotiator | Negotiator '80 | https://sketchfab.com/3d-models/892b2684fb37442299bfad9222cf331c | 105074723114089 |
| Murphy | Murphy '92 | https://sketchfab.com/3d-models/bae7fbb58bc04de1ab2d62cd056a4652 | 104927468588687 |
| Milano | Milano '95 | https://sketchfab.com/3d-models/122a22d210234596ad23623588d0d166 | 119838437203400 |
| Urban | Urban '10 | https://sketchfab.com/3d-models/2866efdfa943484391ef8313768e074d | 115979703476864 |

Credit lines to paste:

- "Riverside '88" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)
- "Kiri '10" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)
- "Fairheaven SW '84" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)
- "Negotiator '80" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)
- "Murphy '92" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)
- "Milano '95" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)
- "Urban '10" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)

Changes we made (CC BY asks for this to be stated): badges and their atlas material removed, number-plate texture
dropped, all textures stripped and recoloured with Roblox materials, doors / hood / trunk cut into separate panels,
wheels split into tyre and rim, rescaled.

### Recovery truck (CC BY 4.0)

| In game | Source model | URL | Uploaded mesh (group 225192202) |
|---|---|---|---|
| TowTruck (`ServerStorage.VehicleTemplates.TowTruck`) | Lightbody '90 MD Tow Truck | https://sketchfab.com/3d-models/5cba208001c64e8ea164f89e4dde91e7 | 108551614186741 |

- "Lightbody '90 MD" by Daniel Zhabotinsky is licensed under Creative Commons Attribution (CC BY 4.0)

Changes: badges and number plates removed, textures dropped and parts recoloured by material, parts merged into
eight body meshes plus four wheels, rescaled (x1.38) and rotated to face -Z. Prep script:
`assets/vehicles/sketchfab_prep_towtruck.py`.

### Lockdown sounds (`ReplicatedStorage.Shop.LockdownSounds`)

| Sound | ID | Name | Creator |
|---|---|---|---|
| Pound | 9114147946 | Door Pound 1 (SFX) | ProSoundEffects (Roblox library) |
| Knock | 9114141162 | Door Knock 6 (SFX) | ProSoundEffects (Roblox library) |
| Steps | rbxasset://sounds/action_footsteps_plastic.mp3 | built-in footsteps | Roblox |
| Whisper | 9126213995 | clone of `HorrorSounds.Whisper` | already in the game |

## Ghost NPC models (Sketchfab)

Fifteen folklore ghosts are in Gameplay `ServerStorage.GhostCharacters`. Fourteen are licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/), so credit is **required** wherever
the game is presented. Kuntilanak uses the Sketchfab Free Standard licence, which does not require credit; it is listed
anyway. Each template also carries its credit in its `Source` attribute.

| In game | Source model | Author | Licence | URL | Uploaded mesh (group 225192202) |
|---|---|---|---|---|---|
| Kuntilanak | Kuntilanak | fdhlan21 | Free Standard | https://sketchfab.com/3d-models/fc7c59c2c7414e37b66698dd8cfe2236 | 90881776811439 |
| KuntilanakMerah | Kuntilanak Merah (Scary) | fdhlan21 | CC BY 4.0 | https://sketchfab.com/3d-models/f403d41cda214c06ab6044d780463b7e | 90369730619848 |
| KuntilanakPale | Kuntilanak_Indonesian ghost | udi_kreasindo3D | CC BY 4.0 | https://sketchfab.com/3d-models/747c8d863b344ee09505f0d0ccd679f8 | 119043627595307 |
| WeweGombel | Wewe gombel - Indonesian ghost | udi_kreasindo3D | CC BY 4.0 | https://sketchfab.com/3d-models/a8cee601a6fe40f18c774262e3363461 | 139139969293780 |
| Rangda | RANGDA | udi_kreasindo3D | CC BY 4.0 | https://sketchfab.com/3d-models/d0dd0e0e2e19480693c8e86f8b8053fe | 85180781830261 |
| WhiteLady | White Lady (Phillippines) | 97burzummayhem | CC BY 4.0 | https://sketchfab.com/3d-models/361b63e37d1c487a9011db92b54ea31c | 131344032361958 |
| Jiangshi | Chinese Zombie | KiezarLynne | CC BY 4.0 | https://sketchfab.com/3d-models/02a5a89531ec4959833190d707bbde19 | 81729109866796 |
| Genderuwo | Genderuwo | alterego.visual | CC BY 4.0 | https://sketchfab.com/3d-models/c5c82cc4787e4e039230b9c5488f6e72 | 134158759995737 |
| Tuyul | Tuyul | alterego.visual | CC BY 4.0 | https://sketchfab.com/3d-models/56561e49dc8f433e83bdf599de65b183 | 101355597417467 |
| Tikbalang | Tikbalang | ronjonathanrivero | CC BY 4.0 | https://sketchfab.com/3d-models/8df96139d47e4be7a1d37693ab95a8b7 | 126906625559747 |
| Pocong | Pocong (Scary) | fdhlan21 | CC BY 4.0 | https://sketchfab.com/3d-models/d67d45b786cb4b69b345aef43ea4f59b | 73386360927624 |
| PocongGrey | Pocong | alterego.visual | CC BY 4.0 | https://sketchfab.com/3d-models/d84121c5b6084c72851113afbdbd5b99 | 129691955499490 |
| PocongStained | pocong for game | PKU_PROJECT | CC BY 4.0 | https://sketchfab.com/3d-models/f553b9bde6b1464c91eec65a59c00af4 | 83870194473567 |
| Krasue | Krasue | PixelDynamix | CC BY 4.0 | https://sketchfab.com/3d-models/a0042ecfa4ee43969ab19aa779a644ec | 102036144448624 |
| Manananggal | Free Manananggal | reckdev27 | CC BY 4.0 | https://sketchfab.com/3d-models/8eee8d6d7eae418cbfb18e281ddc5cf5 | 84286276257162 |

Attribution lines for the description or credits screen (CC BY models):

- "Kuntilanak Merah (Scary)" by fdhlan21 is licensed under Creative Commons Attribution (CC BY 4.0)
- "Kuntilanak_Indonesian ghost" by udi_kreasindo3D is licensed under Creative Commons Attribution (CC BY 4.0)
- "Wewe gombel - Indonesian ghost" by udi_kreasindo3D is licensed under Creative Commons Attribution (CC BY 4.0)
- "RANGDA" by udi_kreasindo3D is licensed under Creative Commons Attribution (CC BY 4.0)
- "White Lady (Phillippines)" by 97burzummayhem is licensed under Creative Commons Attribution (CC BY 4.0)
- "Chinese Zombie" by KiezarLynne is licensed under Creative Commons Attribution (CC BY 4.0)
- "Genderuwo" by alterego.visual is licensed under Creative Commons Attribution (CC BY 4.0)
- "Tuyul" by alterego.visual is licensed under Creative Commons Attribution (CC BY 4.0)
- "Tikbalang" by ronjonathanrivero is licensed under Creative Commons Attribution (CC BY 4.0)
- "Pocong (Scary)" by fdhlan21 is licensed under Creative Commons Attribution (CC BY 4.0)
- "Pocong" by alterego.visual is licensed under Creative Commons Attribution (CC BY 4.0)
- "pocong for game" by PKU_PROJECT is licensed under Creative Commons Attribution (CC BY 4.0)
- "Krasue" by PixelDynamix is licensed under Creative Commons Attribution (CC BY 4.0)
- "Free Manananggal" by reckdev27 is licensed under Creative Commons Attribution (CC BY 4.0)

Changes we made: blood recoloured to grime on eight models, cloth added to Wewe Gombel and to White Lady's neckline,
White Lady's dress stains desaturated, meshes decimated to 15k triangles, materials baked into one texture, rescaled,
re-rigged to a Mixamo skeleton, and animated with our own retargeted and procedural clips.

**IP risk, check before publishing:**
- The three udi_kreasindo3D models (KuntilanakPale, WeweGombel, Rangda) contain textures ripped from other games and
  films.
- Krasue may come from the game *Eyes*.
- Several models look AI-generated (Meshy rigs).

## NPC animations (Adobe Mixamo)

Mixamo clips are retargeted in-house onto the 26 civilian characters and the 2 sheriffs in Gameplay
`ServerStorage.NpcCharacters`, and the staff templates (Mechanic, Security) carry copies. Since 2026-12-23 **Walk and Idle are
our own generated clips** (`ServerStorage.NpcMotionAuthoring`), not Mixamo. The other clips still are. Mixamo animations are royalty-free for use in games, and
credit is not required. The licence does forbid redistributing the raw FBX files on their own, so keep
`assets/mixamo_clips/raw/` out of any public repository.

- **Clips:** Bored, Crouching Idle, Head Nod Yes, Looking Around, Running, Scared, Shrugging, Sitting Idle, Talking On A Cell
  Phone, Talking, Terrified, Texting and Walking.
- **Monster clips:** Mutant Roaring, Mutant Walking, Zombie Idle (Upright Twitching) and Zombie Reaction Hit (Stumble
  Back), retargeted onto the six monsters and killers (`Roar`, `Creep`, `Twitch`, `Stumble`). Raw files in
  `assets/mixamo_clips/raw_monster/`, same redistribution rule.
- **Uploads:** each clip is uploaded per character to group 225192202. Five of them also have an upper-body seated
  version (Sitting Idle is seated only, as `SitRest`).
- **Animation ids:** listed in `assets/mixamo_clips/manifest.json` (local tool folder, not in this repo).

## Player footsteps (CC0, Kenney)

- **Source:** "Impact Sounds" by Kenney (www.kenney.nl), https://kenney.nl/assets/impact-sounds, released 2019-12-19.
- **Licence:** Creative Commons Zero (CC0). Credit is optional; we credit Kenney anyway.
- **Uploaded** as audio to group 225192202 on 2026-12-15. All 13 passed moderation (Approved).
- **In game:** `ReplicatedStorage.Shop.FootstepSounds`.

| Sounds | Asset ids | Kenney file |
| --- | --- | --- |
| Concrete1-5 | 93800531989580, 76196071828630, 108412607123732, 101992414185225, 87686653344583 | footstep_concrete_000-004 |
| Metal1-4 | 73949560409043, 74803741570464, 105305693420218, 129133659893872 | impactMetal_light_000-003 |
| Grass1-4 | 121579066631440, 130061168200904, 71514545772346, 123869445757283 | footstep_grass_000-003 |
