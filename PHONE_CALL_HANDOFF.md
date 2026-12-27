# The phone call (customer clue A14, `WrongCaller`)

Built 2026-12-24 (Aizu + Claude). Saved Gameplay v975, not published.

## What the player sees

1. A customer sits down. 10 to 25 s later the phone on the service counter rings (24 s). If the customer is called to the window first, it rings right then.
2. Answer it. The caller says a name and that they are running late.
3. Compare it with the work order:
   - **Same name:** the one in the shop is fake. Quarantine.
   - **Other name:** just another customer. It means nothing.
4. After a matching call the fake stops every small movement. Only its head turns, slowly, to the nearest player, from anywhere in the shop.
5. Missed call: the red light blinks and the prompt says "Play message". After it was heard: "Play last call". The message is gone once you decide.
6. Since v1137 the same phone calls Dispatch when nobody is ringing and no message is waiting: [PLATE_CHECK_HANDOFF.md](PLATE_CHECK_HANDOFF.md).

## Where it lives

| What | Path |
| --- | --- |
| Phone (base, handset, lamp, sounds, prompt) | `Workspace.ShopSetup.Office.Phone` |
| Numbers and all texts | `ReplicatedStorage.Shop.PhoneShared` |
| Calls, messages, decoys | `ServerScriptService.ShopSystem.PhoneService` |
| Rattling handset, blinking light, voice | `ShopClient.PhoneController` |
| The clue and the freeze (`expose`) | `AnomalyDefinitions`, entry `WrongCaller`, hook `Exposed` |
| Freeze numbers | `AnomalyConfig.EXPOSED_*` |
| Blackboard line | `BlackboardShared.SIGNS.WrongCaller` |
| Notices | `ShiftShared.COPY.Notices.PhoneRinging`, `PhoneMissed` |

`CustomerService` tells the phone three things: `PhoneService.Seated`, `Called` (walks to the window) and `Left` (you decided, or the customer is removed).

## Rules

- **Decoys:** 50% of the other customers get a call when the clue is on tonight's board, 15% on other nights (`DECOY_TONIGHT`, `DECOY_OTHER`). Never set them
  to 0: then a ringing phone would give the answer away.
- The decoy caller never shares the first or the last name with the customer. Keep it like that, it is the whole test.
- All calls use the same lines (`COPY.Calls`). A new line must work for real and decoy calls, and the first line must contain the name (`%s`).
- No calls for `Training` customers (tutorial) or dancing guests.
- Only players within 34 studs of the phone, and the one who picked up, hear the call (`HEAR_RANGE`).
- The voice must be started by each client (attribute `Voice`). `PlaybackRegion` did not play when the server started the sound.
- This is a quiet clue, not a jumpscare, so it does not ask `ScareDirector`.
- `customer.Exposed` also stops the waiting acts (`CustomerWaitService.Begin`).

## Try it

Admin panel (F2 or ADM), "FORCE ANOMALY CUSTOMER", **Next customer: same name on the phone**. Accept the job, wait for the customer to sit.
The blackboard only lists the clue on nights that picked it, so a forced one may not be on the board.
