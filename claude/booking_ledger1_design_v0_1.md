# BOOKING-LEDGER1 design note v0.1 (2026-11-28)

Written by the architect seat. Section 2 ruled by Van 2026-11-28: all eight
adopted as the architect seat recommended; any can be reopened. Built on
claude/booking_ledger1_gate0_filing_2026-11-28.md ("the filing"). Code base
is 2b43562. Nothing here is built.

## 1. What step 1 is, in one paragraph

Today a booked fight can sit in three places, about a dozen pieces of code
add or remove fights by reaching into those places directly, and 32 functions
each answer "is he booked" their own way. Step 1 puts one doorway in front of
all of it: every add, removal and question goes through one object, the
ledger, which also writes down what happened and why. Step 1 does NOT change
what the game does. Every flaw the filing lists stays exactly as it is, on
purpose, so that we can prove nothing moved. The flaws are then fixed one at
a time, each as a one-line change at the doorway with its own before and
after number.

## 2. Decisions (architect calls; Van can reverse any of them)

D1. Wrap, do not rebuild. The three stores keep their shape and their place
    in the save file. The ledger owns them and is the only code allowed to
    change them. A new data model (one record per booking with a status) is
    the better end state but cannot be proven equivalent in one step; it is
    deferred until the schedule rebuild needs it.
D2. Every question keeps its current blind spots, written down as a named
    scope. Example: the inbound-offer generator will ask
    booked_ids(scope=PLAYER_LIST), because that is all it looks at today.
    The fix for OFFER-BOOKED-OPP1 is then changing that one word to ALL.
    The inconsistency stops being hidden in 32 places and becomes a visible
    list of scopes.
D3. Every removal carries a reason. Reasons in step 1: HELD,
    OFF_WEEK_DISCARD, HANDOFF, OVERFLOW_LOCKED, OVERFLOW_CAPACITY,
    BROKEN_PAIR, PLAYER_INJECTION_STRIP, INJURY_CANCEL, WEIGHT_MOVE,
    LOAD_TRIM. Every add carries one too: OPENING_CARD, BUILT_ON_CARD,
    QUEUED, HANDOFF, TITLE_BOOKED, TITLE_QUEUED, PLAYER_OFFER,
    PLAYER_NEGOTIATION, PLAYER_INJECTION.
D4. The journal (the written record) lives in memory only in step 1. It is
    not saved and no page shows it. That keeps the save file byte-identical,
    which is one of the proofs. Saving it and showing it to the player
    ("your opponent's bout was cancelled because ...") is a later step with
    its own page work.
D5. Fight ids do not change in step 1. They are used as keys for stored
    commentary and media reactions, and changing them changes saved data.
    FIGHT-ID-FORMAT1 is decided when moves are introduced (title scheduler).
D6. Offers, challenges, negotiations and champion holds stay outside the
    ledger in step 1. They are "spoken for", not booked. HYBRID-OFFERS1
    brings them in.
D7. Whether a pairing in the waiting queue counts as booked does not change
    in step 1. QUEUE-CHURN1 reopens it under CADENCE1.
D8. Four commits, in this order, each engine-tier with the full
    stop-before-commit sequence: S1 AI writes, S2 player writes, S3
    questions, S4 pages. Then OFFER-BOOKED-OPP1 as the first behavior change.

## 3. The ledger

New file cage_dynasty_web/booking_ledger.py, class BookingLedger, owned by
GameBridge as self._ledger. The three stores become attributes of the ledger.
GameBridge keeps read-only properties with the old names so that readers not
yet moved, and old save and load code, keep working during the slices.

Write methods (each performs exactly the list operation the site performs
today, then records one journal entry: sequence number, week, fight id, the
two fighter ids, store, reason, calling site):
- queue(fight, reason)
- place_on_card(week, fight, reason)
- hand_off(fight, week)            queue to card
- drop_from_queue(fight, reason)
- set_card(week, card, reason)     whole-card assignment
- take_card(week, reason)          pops the week's card; HELD or
                                   OFF_WEEK_DISCARD per fight
- add_player_fight(fight, reason)
- finish_player_fights()           the weekly rebuild at :3721
- cancel_for_fighter(fighter_id, reason)
- strip_card_for_pair(week, id1, id2)
- set_week(fight, week)            the write at :17204

Question methods:
- booked_ids(scope) with scope one of PLAYER_LIST, PLAYER_AND_CARDS, ALL
- fights_for(fighter_id, scope)
- card(week), cards(), queue_items(), player_fights()   read-only views

The journal: journal(), journal_counts() by reason. Capped length. Not saved.

Rule after S4: no code outside booking_ledger.py mutates a booking store. A
test greps for it (with a positive control) and fails the gate if it finds
one.

## 4. Slices

S1 LEDGER-AI-WRITES. Route the sites that fired in AI-only play:
   _build_card_for_week (:16672, :16682), _top_up_pipeline (:17044, :17063,
   :17111, :17115, :17130), initialize_card_pipeline (:16813),
   _advance_week_impl card pop (:3788). OVERFLOW becomes two explicit drops
   with reasons instead of a shared id set; the printed log lines stay
   character for character.
S2 LEDGER-PLAYER-WRITES. _accept_fight_offer_impl (:6600),
   _book_fight_from_neg_impl (:13119), assign_player_fight_to_card (:17181,
   :17204, :17209, :17214), _build_card_for_week player insert (:16344),
   _advance_week_impl (:3721), apply_training_week (:8398-8408),
   move_weight_class (:21314-21338), _book_title_fight (:6832, :6838), web
   load (:3157, :3158, :3180, :3323).
S3 LEDGER-ASK. Replace every booked-set builder in game_bridge.py with a
   scoped question that reproduces today's scope exactly (filing section 6).
   Each replaced site is listed in the commit with its scope.
S4 LEDGER-PAGES. routes.py stops reading bridge._scheduled_fights (:953,
   :1058, :1251, :2052, :3329) and bridge._upcoming_cards (:1635) directly
   and calls bridge read methods. The read-only compatibility properties on
   GameBridge are then removed for writers and kept for save and load.

## 5. Proof that nothing changed (the gates)

Derived from the pre-state BEFORE any edit, same seed 20261114,
PYTHONHASHSEED=0, 40 weeks:

G1 Baseline stability first: two unmodified runs give the same stdout log
   (Gate 0 showed the two logs differ only in the elapsed-time lines), the
   same weekly snapshots, and the same week-40 save file apart from named
   timestamp fields. If the save differs elsewhere, that is a finding and
   the save is dropped from the gate, said out loud.
G2 After each slice: stdout log identical to baseline apart from elapsed
   lines; weekly snapshots identical; save identical per G1.
G3 Journal against the independent trace numbers from the filing: QUEUED
   1012, HANDOFF 399, OVERFLOW (both reasons) 591, HELD 306,
   OFF_WEEK_DISCARD 153, OPENING_CARD 27, BROKEN_PAIR 0. The journal is a
   new instrument; this proves it against the old one.
G4 The known defects must still be there (S2 onward). Replay the three
   scripted player runs: the accepted offer still lands as a 13th fight and
   the opponent still fights in weeks 7 and 8; the negotiation accept still
   adds exactly 7 queue pairings; 3 of 3 inbound offers still name a booked
   opponent. A "fix" appearing here is a FAIL.
G5 Forced probes for paths that never fired, written and run on the
   unmodified tree first, expectations recorded, then rerun after S2:
   injured player fighter with a booked fight; weight-class move with a
   booked fight; a vacated belt reaching _book_title_fight; a queued fighter
   made inactive (broken pair); save and load round trip with all three
   stores populated.
G6 Discrimination: on a scratch copy, widen one scope from PLAYER_LIST to
   ALL at the inbound-offer site. G2 or G4 must fail. If neither fails, the
   gates cannot see a behavior change and nothing is accepted.
G7 S4 only: rendered HTML of dashboard, offers, fight camp, ladder,
   negotiation and weekend recap identical before and after, at two states:
   week 5 AI-only, and the week with the player fight booked.
G8 The grep rule of section 3, with its positive control.

A gate that fails stops the slice. If cc wants to adjust a gate, the adjusted
gate must pass G6 again before its result counts.

## 6. Pages touched

Step 1: none visible. S4 repoints six page reads; G7 is the proof.
OFFER-BOOKED-OPP1 (next): offers page, the ladder's challenge control, the
negotiation page. A booked opponent is not offered; a challenge to one is
refused with a plain reason naming the event he is on.
Later, not scoped: a booking log the player can read.

## 7. After step 1

1. OFFER-BOOKED-OPP1: scopes at the inbound-offer generator, challenge, the
   acceptance odds and the negotiation page go from PLAYER_LIST to ALL.
   Before and after: booked-opponent offers 3 of 3 to 0 of N; the back-to-back
   case gone; offer count per 40 weeks reported, since excluding booked
   opponents may shrink the pool.
2. CARD-CAP-PLAYER1 if it survives item 1.
3. CADENCE1 (step 2 of the order of work).

## 8. Not decided here

- The end-state data model (D1).
- Whether the journal is saved and shown (D4).
- Fight identity (D5).
- Whether the queue is a booking (D7).

END OF DESIGN NOTE booking_ledger1_design_v0_1
