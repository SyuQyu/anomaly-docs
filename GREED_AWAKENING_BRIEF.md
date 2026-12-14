# Greed awakening: brief (waiting for approval)

CAR REPAIR SHOP [ANOMALY]
EXCLUSIVE CLASS AWAKENING — GREED: THE DEAL
LOBBY CINEMATIC, FOURTH CLASS

Status: written 2026-12-14 by Aizu + Claude, **waiting for the owner's approval**. Nothing is built yet. The Phase 0
audit will be added as §12 after approval.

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

## 12. Phase 0 audit

Not done yet. Starts after approval.
