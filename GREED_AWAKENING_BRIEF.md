# Greed awakening: brief (approved 2026-12-14) and Phase 0 audit

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — GREED: THE DEAL
LOBBY CINEMATIC, FOURTH CLASS

Status: written 2026-12-14 by Aizu + Claude. The owner approved it unchanged. Phase 0 audit is in §12. Nothing is built
yet.

This is the fourth class awakening. It reuses everything built for Lust, Wrath and Pride
([LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md), [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md),
[PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md)):

- the trigger, `FindAll` and chaining;
- the per-class stage and config;
- the View/camera handoff and the player proxy;
- `glide` and `standAt` for rising from the bench, and walk routes scaled to the player (`ReferenceScale`);
- cleanup, the title card, phone scale, the preview panel and the `CanPlay` gate;
- Pride's hand-held prop code (`holdCrown`, `crownOn`), which the coin can reuse.

Greed needs data, a stage, 12 clips, one coin prop and one new sequence.

Order of the remaining Sins (one brief, approval and Phases 0–6 each): **Greed** (Legendary), then Gluttony (Epic), Envy
and Sloth (Rare). The owner can change the order.

## 1. The concept

Greed sits on the end of the bench leaning forward, elbows out, hands over his knees, drumming like a man waiting for a
deal. When the player binds him, he **looks up with a sly grin**, pulls a **gold coin** from the pouch on his hip and
**flips it**. He catches it, stands up easy, and **swaggers over** like a salesman who already knows you'll say yes. He
**offers his hand**. The player hesitates, then **takes it**. Two firm pumps, his other hand clasps over the top: the
deal is sealed. When he lets go, **the coin is in the player's palm**. He gives a two-finger salute, steps back, and
**spills away into falling gold**. The coin melts into gold light that runs up the player's arm into their chest. The
player closes their fist on it and settles into a loose, confident stance.

It should feel **smooth, charming, a little shady, and in the end generous** (to the player, at least).

- Lust came from behind, playful. Wrath came straight at you. Pride circled and judged you. Greed **makes you an
  offer**, relaxed and friendly, and you shake on it.
- The handshake is the defining moment. It's a contract: the player is now in on the deal.
- It must NOT be humiliating or a robbery: no picking the player's pocket, no money thrown at them, no bribe pushed
  into their shirt, no counting money in their face.
- It must NOT be a generic power-up: no money rain filling the screen, no dollar signs, no beam, no halo, no screen
  flash.

It ties to his perk (bigger tips, "Cut of the Deal" anomaly coins, "Wholesale Instinct" cheaper parts, "Retail
Dividend"). The coin, the handshake and the pouch belong to that. His lore line is "Always after a better deal.
Customers trust a familiar face. So do the things that are not customers."

## 2. Existing facts (checked in Studio 2026-12-14, Lobby, Edit mode, read only)

| What | Value |
| --- | --- |
| Internal ID | `Regular` (shown as GREED, "The regular."), Legendary, gacha weight 1 (the same odds as Pride and Wrath) |
| Perk | tips +10 % (+1 % per level); skills `CutOfTheDeal` (anomaly quarantine coins), `WholesaleInstinct`, `RetailDividend` |
| Showcase model | `Workspace.RoleBoard.Showcase.Regular`, R6, attribute `Sin = Greed` |
| Where | bench seat 1, pivot (-71.49, 0.5, 72.08), facing +X, the same height as Pride's and Wrath's seats |
| Showcase pose | `ShowcasePose`, 17 keyframes, 6 s loop: **seated, leaning forward**, head tilted 24°, legs out, both arms forward with the hands over his knees, the arms bobbing in turn (drumming or counting) |
| Showcase animation | `72895171736917`. Do not overwrite it |
| Look | "Slickfang" grin face (decal, not a 3D face); hair on **`HatAttachment`**; gold **chain necklace** (`NeckAttachment`); **money pouch** on his left front hip (`WaistCenterAttachment`); shirt and pants |
| Colour | `#D9A93A` gold (name tag `Title`, `GachaCounterConfig`) |
| Name tag | `Head.NameTag`, 1.7 studs above the head |
| Neighbours | Pride seat 2 (z 76.13), Gluttony on the floor at (-69.87, 68.72), Lust's stage around z 66 |
| Other stages | Lust `RoleBoard.Awakening.Stage` (z 65.4–66), Wrath `.Wrath` (z 79.6–80.2), Pride `.Pride` (z 72.9–79.1). Leave all three as they are |

Greed is **already sitting forward** with his hands near his knees, so pushing off his knees to stand is his natural
move. Start from his real seated showcase pose.

## 3. Trigger (strict)

- `result.Kind == "Role"`, `result.Id == "Regular"`, `result.New == true`.
- Same rules as before: after all tokens land, not for duplicates, visual only. No grant, no auto-equip, no new data.
- Add `Regular` to `ClassAwakeningConfig.CLASSES` with all animation IDs at 0, so live keeps skipping it through
  `CanPlay` until the owner publishes.
- **Batches:** already handled by `FindAll`. Greed, Pride and Wrath are all Legendary, so they play in batch order;
  Lust (Epic) plays after them. No new decision needed.

## 4. Scenes (target about 13 s, shorter than Pride's 17 s)

### A — Transition

Same as before: the token settles, the UI hides, a fade, the background ducks.

- Sound: a low, smoky lounge-style pad (slow bass and soft brushes, no voices) instead of Pride's regal pad.

### B — The pitch from the bench

1. The local clone starts from his showcase pose, mid-drum.
2. The drumming stops. His head comes up to the player: the grin.
3. His left hand pats the pouch on his hip; a **gold coin** appears in his right hand.
4. He **flips it** (the coin spins up about 1.5 studs with a thumb "ting") and catches it. Clip markers `Flip` and
   `Catch`; the coin itself is a scripted local prop, not part of the clip.

### C — He rises

1. Hands on his knees, a small rock back, then he pushes up easily and stands. Relaxed, no effort, no strain.
2. A quick tug of his chain or collar, a roll of the shoulders.
3. `glide` and `standAt` like Wrath and Pride, so his legs clear the bench lip.

### D — The approach

1. A loose, confident swagger straight to the player, the coin still in his hand, his head a little to one side.
2. One more short flip on the way (optional; cut it if the walk is short).
3. Unlike Pride he doesn't circle. A straight walk keeps the scene short and reads as "coming to make you an offer".
4. A dedicated in-place R6 walk on a short local path, scaled to the player (`ReferenceScale`). Keep clear of
   Gluttony's feet and Pride's.

### E — The deal (the defining moment)

1. He stops at arm's length and **offers his right hand**, the coin hidden in it.
2. The player hesitates: looks at the hand, then at him.
3. The player takes it. **Two firm pumps**, then his left hand clasps over the top (a salesman's two-handed shake).
4. He lets go. **The coin stays in the player's palm.** The player looks down at it.

Paired authoring, like Lust's hug, Wrath's grab and Pride's chin lift: the two right hands must meet palm to palm on
the owner's avatar, default R15 and the R6 dummy, without passing through each other or meeting in the air.

- R6 arms are straight, so the meeting point is set by both arm lengths. The handshake point scales with the player,
  like Wrath's grab point.
- Fallback if the paired check can't make it clean: a no-contact version. The player holds out an open hand and he
  presses the coin into it, then pats their hand twice.

### F — The line

One short caption, no voice, in the same caption style:

- Primary: "Pleasure doing business."
- Alternatives: "Keep the change." / "Don't spend it all in one place."

It should read as smooth and a little sly. Not cold like Pride, not angry like Wrath.

### G — Transfer

1. He gives a **two-finger salute** from his brow and steps back half a pace.
2. He **spills away into falling gold**, like coins pouring out of a pocket: hands and feet first, the chain and
   the grin last. The particles fall downward (unlike Pride's glass, which bursts out).
3. The coin in the player's palm glows and melts into a gold trail that runs up their arm into their chest.
4. One short pulse in the chest. The player closes their fist on it, rolls their shoulders and settles into a loose,
   confident stance, weight on one leg.
5. Last beat: a **small gold glint** on the player's closed fist.

Visual direction:

- Gold `#D9A93A` as the base, with a little warm white for the glints.
- Low particle counts, short and controlled, in the PS1 low-poly look. The falling gold stays at his body, not over
  the whole screen.
- No dollar signs, no money rain, no beam, no halo, no screen flash, no glowing outline.

### H — Title

1. Hold the player's confident stance for about 0.5 s.
2. Show the existing title card in `#D9A93A`:
   - `LEGENDARY CLASS ACQUIRED`
   - `GREED`
   - `THE REGULAR`
   - `EVERYTHING HAS A PRICE.` (alternative: `YOU'RE GOOD FOR IT.`)
3. Then cleanup and the normal summary, exactly like the others: `GREED / LEGENDARY · CLASS · NEW`.

## 5. Animation set

Built with the PoseBuilder pipeline in `ServerStorage.ClassAwakeningAuthoring` (new `GreedClipSpec`,
`GreedReactionSpec`, `BuildGreedClips`; reuse `ReactionRig`) into
`ReplicatedStorage.ClassAwakeningAssets.Greed.Clips`.

| Clip | Rig | Notes |
| --- | --- | --- |
| `GreedAwakeningRise` | R6 | showcase pose → head up → pouch pat → coin flip and catch → push off the knees → stand → chain tug. Markers `Flip`, `Catch`, `Push`, `Up` |
| `GreedSwaggerWalk` | R6 | loose in-place loop, coin hand low, head tilted |
| `GreedDeal` | R6 | stop, offer the hand, two pumps, left hand over the top, let go. Markers `Offer`, `Grip`, `Line`, `Release` |
| `GreedCoinFade` | R6 | two-finger salute, step back, hold. Markers `Spill`, `Pulse` |
| `PlayerDealWait` R15 / R6 | both | wary, weight shifting, a glance at his hands |
| `PlayerHandshake` R15 / R6 | both | hesitate, take the hand, two pumps, look down at the palm. Starts at Greed's `Offer` |
| `PlayerGreedReaction` R15 / R6 | both | pulse, close the fist, roll the shoulders, loose confident stance. Markers `Pulse`, `Settle` |
| `PlayerGreedIdle` R15 / R6 | both | loop under the title: weight on one leg, a slow breath, a small toss of the fist |

12 clips, the same as Lust and Wrath (Pride needed a 13th for his side-step).

## 6. Stage and props

- Add `Workspace.RoleBoard.Awakening.Greed` with `Stage` (GreedStart, StandMark, a waypoint if needed, DealMark,
  PlayerMark) and `Cameras` (Establish, Pitch, Rise, Approach, Deal, Transfer, Final).
- Markers anchored, invisible, collision, touch and query off. Colours like the others, with stage parts in D9A93A.
- Proposed start: PlayerMark on open floor in front of Greed, about (-64.5, 0, 72.08), facing -X. Phase 0 checks the
  floor and Gluttony's feet nearby.
- **The coin:** our own small gold cylinder (about 0.5 × 0.08, Metal, D9A93A) made in Edit as a template in
  `Greed.Effects`. No Toolbox asset needed. It rides his right hand, then the proxy's right hand, on this client only.

## 7. Local only (same as before)

- Clone `Showcase.Regular` locally and hide the original on this client only.
- The coin exists only in the local holder. The real Greed is untouched for everyone else.
- The player proxy clones the player's own avatar; the real character stays at the counter.
- Clean up on respawn, LEAVE, failure and anything else that ends the scene.

## 8. Sound (through the asset gate)

| Cue | Idea |
| --- | --- |
| Pad | low, smoky lounge pad (soft bass, brushes), no voices |
| Flip | a coin flicked off a thumb, a short metal "ting" |
| Catch | a soft slap of the coin into a palm |
| Rise | reuse the cloth rustle (`Lust.Grab` / Pride's `Rustle`) |
| Step | relaxed loafer steps, softer than Pride's clicks (Pride's `Step` at a lower pitch is the fallback) |
| Shake | a firm palm clasp |
| Spill | a short, quiet spill of coins as he breaks apart |
| Heartbeat | reuse Lust's Beat |
| Pulse | reuse Lust's Pulse |
| Title | the existing reveal boom |

Only Roblox, APM or ProSoundEffects library sounds that load, gated and recorded in `ASSET_SECURITY_REPORT.md`.
Never invent IDs. No voice. A cash-register "cha-ching" was considered and left out: it tips the scene into comedy.

## 9. Preview panel

Add a **GREED** section to `AwakeningPreviewConfig`:

- Fake pulls: new x1, x10, duplicate, a Greed + Pride x10 and a Greed + Wrath + Lust x10.
- The "no scene" check row moves from Greed to Gluttony (Epic).
- Every Greed clip and player clip, R15 and R6.

## 10. Phases

0. **Audit:** Greed's model and seated pose (hands, pouch and chain positions), the floor and neighbours around the
   route, the hand meeting point on R15 and R6, existing sounds.
1. **Stage:** markers, cameras, config entry.
2. **Animations:** the 12 clips, with the handshake checked numerically on the owner's avatar, default R15 and the R6
   dummy (palm to palm distance, overlap, faces apart).
3. **Sequence:** `Sequences.TheDeal`, the coin prop and its hand-off, effects and sounds.
4. **Gacha and preview panel.**
5. **Regression:** Lust, Wrath and Pride unchanged; Greed new / duplicate / x10; Greed chained with the others;
   respawn, LEAVE, server isolation, phone.
6. **Docs:** `GREED_AWAKENING_HANDOFF.md`, PROGRESS, README, final report in Indonesian.

Same rules: never publish, no code comments, instances made in Edit, tunables in config, back up before edits, and
don't claim untested things.

## 11. Alternatives (if the owner prefers another direction)

- **The toss:** Greed stays seated, flips the coin across to the player, who catches it, and he fades on the bench
  with a wink-like nod. The cheapest version (no rise, no walk, about 10 s), but there's no contact moment and it
  feels less personal than the others.
- **The ledger:** he pulls a small notebook from his jacket, writes the player's name, tears out the page and tucks it
  into their pocket. Distinctive, but it needs a notebook and page prop, and a pocket tuck is harder to make clean on
  every avatar.

## 12. Phase 0 audit (2026-12-14, Lobby, Edit mode, read only)

Nothing was changed. Two measuring steps parented a temporary clone of Greed to Workspace and destroyed it in the same
call.

### Greed showcase model

- `Workspace.RoleBoard.Showcase.Regular`, R6 with Motor6D joints, HipHeight 0, `Animator` present, name display off.
  Only `HumanoidRootPart` is anchored, at (-71.49, 3.5, 72.08), facing +X. Only the Torso has CanCollide on. No
  scripts.
- The pivot is at y 0.5 and the floor at y 0, so standing up drops the clone 0.5 (the same as Wrath and Pride; `glide`
  already does it).
- Three accessories, none with scripts:

| Accessory | On | Attachment | Seated position | Notes |
| --- | --- | --- | --- | --- |
| `Meshes/Hair2 final ver1Accessory` | Head | `HatAttachment` | (-71.19, 5.53, 72.08) | stays on him |
| `cash money bling chain necklace` | Torso | `NeckAttachment` | (-71.34, 3.95, 72.08) | the chain he tugs as he stands |
| `MoneyPouchAccessory` | Torso | `WaistCenterAttachment` | (-71.20, 2.08, 71.23) | 0.47 × 0.59 × 0.50; on his **left** front hip, 0.85 to his left and 0.29 forward |

- The face is a decal ("Slickfang" 7317591), not a 3D face, so face gaps are measured from the head.
- `Head.NameTag` is a BillboardGui (Title "GREED" D9A93A, Tagline "The regular." A3A19C).
- Both arms have `RightGripAttachment` / `LeftGripAttachment` at the hand end (0, -1, 0).

### Showcase pose

`ShowcasePose`: 17 keyframes, 6 s loop, priority Action, Cubic easing, no markers. Solved to world space at t = 0:

- torso leaning **forward** 18°; the head tilted back 24° against it, so he looks straight out, a little up (6°);
- thighs angled down 36°, feet ending at x -70.18, y 1.37 (just past the seat lip, off the floor);
- both arms forward and down 31°, the hands out wide over his knees: right (-69.98, 3.47, 73.72), left (-70.15, 2.94,
  70.89);
- the arms bob forward in turn (72° ↔ 80°) every 0.3 s, like counting bills;
- the head glances to one side at 2.3–2.9 s and the other side at 3.4–4.0 s, as if checking nobody's watching.

Rising is easy for him: he is already leaning forward with his hands near his knees. Unlike Pride (leaning back), the
stand needs no sit-up first. The first frame of `GreedAwakeningRise` must match this pose exactly.

### The bench and the floor

- At his seat (z 72.08) the seat front is at x -70.51 (y 1.5–1.7). His feet end 0.33 past it. A stand point at
  x -69.55 (the Wrath and Pride rule) is 0.96 clear.
- Raycast grid x -70..-56, z 64..80, every 0.5, colliding parts only: the floor is flat at y 0.007 everywhere
  (`Workspace.Map.Garage.Outside.Folder.Part`). Only invisible, non-colliding parts are in the area (the class pad,
  the snow drop volume, one map trigger). The proxy has CanTouch off and the real player stays at the counter.

### Gluttony, the close neighbour

Gluttony sits on the floor next to Greed's seat. His nearest parts:

| Part | x | z | y |
| --- | --- | --- | --- |
| Right Arm | -70.37..-69.37 | 69.72..70.72 | 0.58..2.58 |
| Tool belt | -70.40..-69.10 | 67.35..69.75 | about 0.7 |
| Shoulder bag | ..-69.19 | ..70.31 | about 1.2 |

Greed standing at (-69.55, 72.08) with his arms hanging, at each player scale (box test, so it overstates):

| Greed scale | Left arm box | Against Gluttony's right arm |
| --- | --- | --- |
| 0.95 (smallest) | z 70.18..71.13, from y 1.90 | overlaps by 0.54 |
| 1.159 (your avatar) | z 69.76..70.92, from y 2.32 | overlaps by 0.26 |
| 1.40 (largest) | z 69.28..70.68, from y 2.80 | clear by 0.22 |

Moving the stand point to z 72.6 clears the smallest scale (0.02 short) but not 1.159, because of the height overlap.
**Plan for Phase 1 and 2:** `StandMark` at about (-69.55, 72.6), still inside his own seat's width, and the rise clip
keeps his left hand on the pouch (arm in front, not hanging) until he walks off toward +X, away from Gluttony. Phase 2
checks it with the real clip. Pride's real showcase is 3.4 or more away on the other side.

### Where the player stands, and the handshake

Two people shaking right hands stand a little offset, so their right shoulders are closer together. Facing each other
here, Greed's right is +Z and the player's right is -Z, so he stands toward the player's right (toward -Z).

Solved with the real joint positions (Greed R6: shoulder joint at 3.5 × scale, straight arm 1.58 × scale to the grip;
default R15 rig: shoulder joint 3.98, reach 1.86 to the grip, used at 80 % with a bent elbow; your avatar is the
default R15 × 1.113; R6 dummy: straight arm like Greed's). Greed's arm 25° down and 20° inward, the player standing
half a shoulder offset:

| Player | Greed scale | Hands meet at (height, share of player height) | Player's arm | Greed's distance in front | Greed's offset to the player's right |
| --- | --- | --- | --- | --- | --- |
| Your R15 avatar | 1.159 | 3.28, 49 % | 44° down | 2.62 | 1.12 |
| Default R15 | 1.042 | 2.95, 49 % | 44° down | 2.35 | 1.01 |
| R6 dummy | 0.95 | 2.69, 54 % | 31° down | 2.54 | 0.97 |

- The hands meet at waist height on everyone, which reads as a real handshake.
- For R15 both numbers are 2.26 and 0.97 × Greed's scale, so one `DealMark` with `ReferenceScale` fits every R15
  size. An R6 player at the same spot shakes a little lower (Greed's arm about 37° down, theirs about 43°), still at
  48 % of their height. The per-rig reaction clips cover the difference.
- Heads end up about 2.8 apart: close, but not crowding.
- **The two-handed clasp doesn't fit.** Greed's left hand would have to reach across to the shake point: it falls
  about 0.65 short on your avatar (2.48 needed, 1.83 reach), and turning his torso to help pulls the right hand out of
  place. R6 arms can't bend. **Replacement:** after the two pumps, his left hand comes up in a small "it's a deal"
  point at the player (no contact). Phase 2 can try a short lean-in pat on the back of the player's hand if the
  numbers allow it.
- **The coin:** Greed's right arm, both preview rigs and every player avatar have a `RightGripAttachment`, so the coin
  seats at the grip on both sides.

### Pouch and coin flip

- The pouch is on his **left** hip. A straight right arm can't cross to it (1.85 needed, 1.58 reach), but his left
  hand reaches it naturally (the arm hangs to y 2.0 right beside it).
- So the flip becomes a flourish: the **left hand** takes the coin from the pouch and flips it up and across, and the
  **right hand** catches it. It suits a hustler and leaves the right hand ready for the shake.

### Proposed marks (confirmed in Phase 1)

| Mark | Position (floor) | Notes |
| --- | --- | --- |
| `GreedStart` | his showcase pivot (-71.49, 72.08) | seated |
| `StandMark` | about (-69.55, 72.6) | clear of the seat lip; see Gluttony above |
| `DealMark` | `PlayerMark` + (-2.26, -0.97) × scale, facing +X | `ReferenceScale` like Pride's waypoints |
| `PlayerMark` | about (-63.0, 72.6), facing -X | open floor; Lust's and Wrath's players stand at x -62.5 and -62 |

- The walk from `StandMark` to `DealMark` is about 4.1 studs on your avatar: about 1.1–1.4 s at Wrath's or a slower
  swagger pace. That is a few steps, which suits "coming over to make an offer". No waypoint needed.
- **Length estimate:** fade in 1 + pitch and flip 2.5 + rise 1.5 + walk 1.5 + deal 3.5 + fade 2 + title 3 ≈
  **14–15 s**, against Lust 13.7, Wrath 12.5 and Pride 17.1. The brief's 13 s target needs a tight deal beat; Phase 3
  tunes it.

### What the shared code already covers

- **Reusable as it is:**
  - `prepare` (per-class stage, `Marks.Player`, `Marks.Meet`, `Marks.Stand`, the clip list, the clone and proxy);
  - `route` with `ReferenceScale` (from Pride) for `DealMark`;
  - `glide` and `standAt`;
  - `walk` with step sounds and the final turn;
  - `say`, `heartbeat` and `calm`, `chestPulse`, `setEmitters`, `glint` (with Greed's own `Glint` template), the
    `FadeOut` groups, the title, cleanup;
  - `FindAll`, `Hold`, `Release`, `PreviewSets`, `CanPlay`.
- **New for Greed:**
  - the coin: a template in `Greed.Effects`, and small helpers to weld it to a grip, flip it along an arc, and pass
    it to the proxy's grip. Pride's crown helpers are crown-specific (`CrownHome`, hat hiding), so the coin gets its
    own few lines rather than bending them;
  - the falling gold: a recoloured copy of Pride's `GlassBurst` with the particles falling. `glassBurst` and
    `crownTrail` look up their templates by fixed name, so either Greed's copies use those names or the helpers take
    the name from the config (a two-line change, decided in Phase 3);
  - `Sequences.TheDeal` and `GreedPreviews`;
  - the config entry `CLASSES.Regular` with `Stage` "Greed" and `Assets` "Greed".
- **Preview panel:** the "no scene" row `OtherSin` ("PULL x1 NEW GREED (NO SCENE)", `Regular`) moves to Gluttony
  (Epic) when Greed gets a scene.
- **The gacha:** `GachaScreen` has nothing class-specific, so it needs no change.

### Sounds

- **Reusable, already gated:**
  - `Pride.Crown` (Keys Handling Small Ring With Metal Clinks Grab 3): a good coin catch;
  - `Pride.Glint` (Large Metal Triangle Single Ringing Hits 6): the fallback coin flip "ting";
  - `Lust.Grab` / `Pride.Rustle` (Cloth Rustle 5): the rise;
  - `Wrath.Grab` (Body Grabs 8): the fallback handshake clasp;
  - `Lust.Shimmer`, `Lust.Wisp`, Step, Beat, Pulse, Title.
- **To find and gate in Phase 3:**
  - Pad: a low lounge-style pad, no voices (fallback: `Pride.Pad`);
  - Flip: a coin flick;
  - Shake: a palm clasp;
  - Spill: a short, quiet spill of coins.
- Note: every Step so far is the same snow stomp at different pitches. Greed's swagger can use it lower, or a softer
  shoe step if one passes the gate.

### Risks for later phases

- **Gluttony:** the rise and the first step stay clear of his right arm only if the stand point and the left-hand
  pose hold up in the paired check.
- **The handshake:** palm to palm on three rigs, through two pumps. The fallback (coin pressed into an open hand) stays
  ready.
- **The coin size:** it has to read on a phone at the `Deal` shot but not look like a dinner plate in Greed's hand.
  Size it from the grip's arm width.
- **Length:** about 14–15 s. If the owner wants it shorter, the flip on the bench can be cut to a single toss.
