# Car Repair Shop [ANOMALY] docs

Read in this order:

1. [SESSION_HANDOFF.md](SESSION_HANDOFF.md): the base game (shift loop, anomalies, where everything lives, rules).
2. [LOBBY_MATCHMAKING_HANDOFF.md](LOBBY_MATCHMAKING_HANDOFF.md): lobby place, cars as rooms, rejoin,
   ProfileStore data, monochrome UI, test van, open items.
- [GACHA_SHOP_ENDLESS_PLAN.md](GACHA_SHOP_ENDLESS_PLAN.md): agreed design for the role gacha, lobby item shop and
  Endless Night mode (2026-11-24), with build order.
- [LEADERBOARD_PLAN.md](LEADERBOARD_PLAN.md): the five leaderboards (rules, where the code lives, live tests to do).
  Built 2026-12-23, saved, not published.
3. [GAMEPLAY_SHOP_HANDOFF.md](GAMEPLAY_SHOP_HANDOFF.md): test cars, customer cars with random paint and plates,
   office restored, shop front (shutters, door, control panel, open-the-shop start), paper notice, HUD auto-size fix.
4. [GAMEPLAY_LOOP_HANDOFF.md](GAMEPLAY_LOOP_HANDOFF.md): the full loop from the master implementation prompt
   (arrival, dialogue, bays, battery/radiator repairs, cashier tray, Anomaly Director, tycoon, staff,
   countermeasure), with the tested / not tested / blocked report.
5. [RETAIL_DECOR_HANDOFF.md](RETAIL_DECOR_HANDOFF.md): retail shoppers, backroom / shelf / repair stock, supplier and
   restock, free decoration and build mode, 17 retail anomalies, test results.
6. [PHYSICS_VEHICLE_HANDOFF.md](PHYSICS_VEHICLE_HANDOFF.md): physics customer car prototype (suspension, steering,
   drivetrain, AI driver), test track, results, and the plan for wiring it into arrivals and bays.
7. [BATTERY_MINIGAME_HANDOFF.md](BATTERY_MINIGAME_HANDOFF.md): hands-on battery replacement steps (Steps 01-02:
   wrench, slip, clamp lift; Step 03: carry the battery out level; Step 04: fit the new one from stock with a ghost
   outline; Step 05: clamp + then - onto their posts and torque them), the battery bay model.
   - [BATTERY_ASSET_REVIEW.md](BATTERY_ASSET_REVIEW.md): Creator Store models used in the battery bay (battery, hex nut,
     wrench), the script audit, and the rejected candidates.
8. [CLEANING_AUDIO_HANDOFF.md](CLEANING_AUDIO_HANDOFF.md): optional cleaning chores (broom + dustpan, loose trash,
   ordinary oil spill), MaintenanceService, the asset and audio source lists, ambience mix, NPC footsteps, tests.
   - [ASSET_SECURITY_REPORT.md](ASSET_SECURITY_REPORT.md): security gate decisions for every Toolbox model and audio
     clip used by cleaning.
   - [CREDITS.md](CREDITS.md): CC BY credit lines that must ship with the game (Sketchfab cars Riverside, Kiri,
     Fairheaven).
9. [FIRST_PERSON_CAMERA_HANDOFF.md](FIRST_PERSON_CAMERA_HANDOFF.md): first-person camera at each avatar's eye height,
   head bob, jump off, how close-up cameras and build mode hand the camera over, tests.
10. [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md): mandatory First Night Orientation: startup
    audit, profile `Tutorial` data, shift gate, training flat-tyre job, CCTV demo, evidence drill, tests, what's next.
11. [SUPPLY_COUNTER_HANDOFF.md](SUPPLY_COUNTER_HANDOFF.md): Lobby supply booth as a walk-up shop (rolling shutter, R6
    shopkeeper clips, close-up camera, SHOP / LEAVE / INVENTORY), animation publishing, tests.
12. [SEVEN_SINS_CLASS_HANDOFF.md](SEVEN_SINS_CLASS_HANDOFF.md): the exclusive gacha classes as the Seven Deadly Sins
    (ID mapping, rarity, odds, perks, caps, tests, phase status).
13. [CLASS_PREVIEW_MODELS_HANDOFF.md](CLASS_PREVIEW_MODELS_HANDOFF.md): the Seven Sins as R6 preview characters on the
    class screen pedestal (marketplace items per Sin, pose and idle config, viewport integration, tests).
14. [PASSIVE_SKILL_PROGRESSION_HANDOFF.md](PASSIVE_SKILL_PROGRESSION_HANDOFF.md): level-based passive skills for the
    Seven Sins (unlock schedule, Phase 0 audit of every hook, open decisions).
15. [ADMIN_PANEL_HANDOFF.md](ADMIN_PANEL_HANDOFF.md): F2 admin panel in both places (grants, tycoon install,
    force anomaly / jumpscare, shift skip) and filtered cross-server announcements.
16. [GAME_PASSES_HANDOFF.md](GAME_PASSES_HANDOFF.md): 2x Coins, 2x XP, +1 Item Slot passes, how they are stored and
    applied, and the SHOP / PASSES tabs at the supply counter.
17. [GACHA_COUNTER_HANDOFF.md](GACHA_COUNTER_HANDOFF.md): the Lobby gacha as a counter scene with The Scriptwriter
    (close-up camera, two coin pulls, physical 3D tokens coloured by the real reward, keeper clips, sounds).
18. [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md): local-only cinematic when a player first gets LUST
    from the gacha (stage markers at the RoleBoard, player proxy, trigger rule). Final report (Indonesian):
    [LUST_AWAKENING_FINAL_REPORT_ID.md](LUST_AWAKENING_FINAL_REPORT_ID.md).
19. [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md): the second class awakening, WRATH "The Warden's
    Oath" (brief and audit: [WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md)). Done, clips uploaded.
    Final report (Indonesian): [WRATH_AWAKENING_FINAL_REPORT_ID.md](WRATH_AWAKENING_FINAL_REPORT_ID.md).
20. [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md): the third class awakening, PRIDE "The Appraisal"
    (brief and audit: [PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md)). Done, clips uploaded.
    Final report (Indonesian): [PRIDE_AWAKENING_FINAL_REPORT_ID.md](PRIDE_AWAKENING_FINAL_REPORT_ID.md). Planned
    order after it: Greed, Gluttony, Envy, Sloth.
21. [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md): the fourth class awakening, GREED "The Deal" (a coin
    flip and a handshake; brief and audit: [GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md)). Done, clips uploaded.
    Final report (Indonesian): [GREED_AWAKENING_FINAL_REPORT_ID.md](GREED_AWAKENING_FINAL_REPORT_ID.md). Next:
    Gluttony, Envy, Sloth.
22. [GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md): the fifth class awakening, GLUTTONY "One More
    Pocket" (he presses a burger into your hand, then dissolves and possesses you like the other Sins; you take a bite
    and keep it as his gift; the pouch was replaced in v467; brief, audit and phase notes:
    [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md)). Done (Lobby v467, not published), clips uploaded. Final report (Indonesian):
    [GLUTTONY_AWAKENING_FINAL_REPORT_ID.md](GLUTTONY_AWAKENING_FINAL_REPORT_ID.md). Next: Envy (item 25), then Sloth.
23. [SCRATCHED_CARS_HANDOFF.md](SCRATCHED_CARS_HANDOFF.md): the scratched-paint job (inspect the paint, rub each
    scratch off in a close-up, Polish compound stock). 3D since v1203: dip the pad in the tin, rub, wipe with the cloth. Not published.
24. [ARRIVAL_VARIETY_HANDOFF.md](ARRIVAL_VARIETY_HANDOFF.md): customers now arrive three ways (drive in, stay in
    the car and honk, or get towed in by the tow truck); anomalies lean slightly to the new two. Play-tested. Saved v715, not published.
25. [SCARE_CUES_HANDOFF.md](SCARE_CUES_HANDOFF.md): box, bin and generator jumpscares now warn from the object itself
    (3D knock / rattle / sputter, the object shakes, only nearby lights flicker). Play-tested by server call. Saved v727.
25. [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md): the sixth class awakening, ENVY "The Echo" (he copies
    your gestures, a beat late, then in sync, then possesses you; his cracked mask goes last; brief, audit and phase
    notes: [ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md)). Done (Lobby v448, not published), clips
    uploaded. v448 also fixes the camera sticking to the dead character after a respawn at the gacha or supply counter.
    Final report (Indonesian): [ENVY_AWAKENING_FINAL_REPORT_ID.md](ENVY_AWAKENING_FINAL_REPORT_ID.md). Next: Sloth
    (item 26).
26. [SLOTH_AWAKENING_HANDOFF.md](SLOTH_AWAKENING_HANDOFF.md): the seventh and last class awakening, SLOTH "The Long
    Watch" (he never gets up: he looks, nearly rises, points at you, then dissolves where he sits and drifts into your
    chest in a slow arc; brief, audit and phase notes: [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md)). Done
    (Lobby v460, not published), clips uploaded. Final report (Indonesian):
    [SLOTH_AWAKENING_FINAL_REPORT_ID.md](SLOTH_AWAKENING_FINAL_REPORT_ID.md). All seven Sins now have an awakening.
27. [DAILY_REWARDS_AND_SETTINGS_BRIEF.md](DAILY_REWARDS_AND_SETTINGS_BRIEF.md): two lobby screens, a 7-day Daily
    Rewards calendar and a tabbed Settings list. **Built in Lobby v476**; since v494 / v498 both are flat 2D printed workshop documents (earlier: dark scratched v489, light smoky
    panel, Montserrat, red accent); see the brief's "As built" section. Gameplay copy of the contract modules still
    to sync.
28. [NPC_SCARES_HANDOFF.md](NPC_SCARES_HANDOFF.md): customers scare one player without being anomalies (neck
    stretches when you look, head turns to follow you, a copy stands behind you). Since v905 only anomaly customers do them. Play-tested with Force.
    Saved v740.
29. [SCARE_REWORK_HANDOFF.md](SCARE_REWORK_HANDOFF.md): jumpscares lunge in from a distance, face you, twitch,
    and scream in a ghost or monster voice from licensed APM / Pro Sound Effects sounds. Play-tested by server call.
    Saved v745.
30. [NPC_PATH_HANDOFF.md](NPC_PATH_HANDOFF.md): customers and staff walk without stopping at every waypoint,
    line up with doors and walk around the open office door leaf instead of getting trapped. Saved v747.
31. [FIRST_NIGHT_TUTORIAL_HANDOFF.md](FIRST_NIGHT_TUTORIAL_HANDOFF.md) "Cinematic step shots": each
    First Night step opens with a short letterboxed camera shot of its target, skippable. Saved v749.
32. [STORY_MODES_HANDOFF.md](STORY_MODES_HANDOFF.md): lobby picks Easy / Medium / Hard (3 / 4 / 5 nights). Each
    night has a customer quota, a strike limit and a closing time, and a lost night sends the crew back to the lobby. Saved v752 / lobby v528.
33. [JUMPSCARE_RESEARCH.md](JUMPSCARE_RESEARCH.md): frame-by-frame study of jumpscares in anomaly games, with
    timings and recommendations for our scares. Research only.
34. [JUMPSCARE_PLAN.md](JUMPSCARE_PLAN.md): plan for scarier nights: one visitor per night, a scare budget, four endings,
    eight new scares and a build order. Steps A to C are built (item 35), D to H are not.
35. [SCARE_DIRECTOR_HANDOFF.md](SCARE_DIRECTOR_HANDOFF.md): the scare director (one visitor per night, scare budget, endings),
    the door ram and the stare on the cameras, the rat, and three small scares. **Read it before you add a scare.** Saved v907, not published.
36. [MONSTER_MOTION_HANDOFF.md](MONSTER_MOTION_HANDOFF.md): how all monsters move (generated clips, how to change one). Saved v928, not published.
37. [TERMINAL_UI_HANDOFF.md](TERMINAL_UI_HANDOFF.md): the security-monitor look of the whole Gameplay UI, with phone rules.
    **Read it before you add Gameplay UI.** Saved v928, not published.
38. [GUEST_CUSTOMERS_HANDOFF.md](GUEST_CUSTOMERS_HANDOFF.md): special guests (Bang Windah, MrBeast, IShowSpeed, Banana Cat) who dance and are not anomalies. Saved v951, not published.
39. [ACHIEVEMENTS_HANDOFF.md](ACHIEVEMENTS_HANDOFF.md): the Achievements screen in the lobby (Awards button), how to add one. Saved Lobby v601, not published.
40. [PROFILE_HANDOFF.md](PROFILE_HANDOFF.md): the player profile in the lobby (click a name in the crew list), and the saved right/wrong calls.
    Saved Lobby v601, not published.
41. [NIGHT_EVENTS_HANDOFF.md](NIGHT_EVENTS_HANDOFF.md): ten special events, one per night from night 2 (fog, stranger car, lights out, inspection, knock, false call, box, radio,
    pale light, doors). Saved v997, not published. The idea and research: [NIGHT_EVENTS_PLAN.md](NIGHT_EVENTS_PLAN.md).
42. [PHONE_CALL_HANDOFF.md](PHONE_CALL_HANDOFF.md): the phone on the service counter and the clue "a caller has the same name as the customer here".
    Saved v975, not published.
43. [CAR_SITTER_HANDOFF.md](CAR_SITTER_HANDOFF.md): the clue "somebody sits at the wheel of a parked car" and the coat that looks like it.
    Saved v980, not published.
44. [WRONG_CAMERA_HANDOFF.md](WRONG_CAMERA_HANDOFF.md): the clue "on CAM 02 you turn around and look into the camera" and the harmless picture cut.
    Saved v984, not published.
45. [TIRE_FEET_HANDOFF.md](TIRE_FEET_HANDOFF.md): the clue where the customer walks up, crouches and crawls to you while you change a tire (don't stare), the empty boots that look like it, and the low tire camera.
    Saved v1008, not published.
46. [HAND_PROPS_HANDOFF.md](HAND_PROPS_HANDOFF.md): the service order as a real clipboard in gloved hands, with a pencil that writes and a real stamp, the metal toolbox on Q, the case files as a cardboard folder, the scanner, the job card with the repair steps, the item bag on T, the shift report as paper with a stamp, the tin, pad and cloth of the paint polish, and the radiator repair under the hood.
    Saved v1076, not published. The glove models are in [art/hands](art/hands), the tools and the box in [art/tools](art/tools), the folder in [art/folder](art/folder).
47. [CAR_CLUES_HANDOFF.md](CAR_CLUES_HANDOFF.md): four clues on the car and the papers (writing on the glass, seat belts on the scanner, a crew name as signature,
    plates in the trunk) and their harmless look-alikes. Saved v997, not published.
48. [VOICE_LINES_HANDOFF.md](VOICE_LINES_HANDOFF.md): all spoken lines (customers, shoppers, phone, radio, owner, guests, the Lobby keepers), which character has which voice, how sentences are built from pieces, how to add one.
    Paid ElevenLabs recordings, the grandma is Google Gemini. Saved: Gameplay v1109 and later (with the new grandma), Lobby v617. The new grandma is not published.
49. [TIRE_PUMP_HANDOFF.md](TIRE_PUMP_HANDOFF.md): soft tires get air from the red pump, damaged tires get a new wheel. Saved v1122, not published. The models are in [art/tools](art/tools).
50. [PLATE_CHECK_HANDOFF.md](PLATE_CHECK_HANDOFF.md): read the plate on the car, call Dispatch from the office phone, the clue "stolen car or dead owner", and the $30 for a full check.
    Saved v1137, not published.

Also here (added 2026-11-21):

- [PROGRESS.md](PROGRESS.md): dated log of every change, newest first. **Add your entry at the top.**
- [VERTICAL_SLICE_PLAN.md](VERTICAL_SLICE_PLAN.md), [UI_PRD.md](UI_PRD.md),
  [UI_DESIGN_SYSTEM.md](UI_DESIGN_SYSTEM.md), [UI_REVIEW_2026-11-19.md](UI_REVIEW_2026-11-19.md),
  [PLAYTEST_M5.md](PLAYTEST_M5.md).

## Working together

Rules for people and their AI: [CLAUDE.md](CLAUDE.md). With Claude Code, `.claude/settings.json` pulls when a
session starts and commits + pushes after every reply (`tools/sync-docs.sh`). Clone this repo and open it as the
project folder (or a parent folder with the same hooks) to get that.
