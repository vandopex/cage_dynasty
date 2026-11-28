# BOOKING-LEDGER1 Gate 0 filing, 2026-11-27 to 2026-11-28

Written by the architect seat. Covers the read-only Gate 0 for BOOKING-LEDGER1
(three rounds: Gate 0, 0b, 0c), what it measured about where a booked fight
lives and who can change or ask about it, the defects it surfaced in the
shipped game, and the false-as-written list for all three rounds.

Nothing shipped. No tracked file changed. Code at HEAD equals the deployed SHA
2b4356232b511752a2d5720e0a304a4d93667c7a (git diff --stat 2b43562 HEAD over
py, html and js was empty in every round). Read git log for the tip.

Every number here is from ONE world: seed 20261114, PYTHONHASHSEED=0, 40 weeks
unless stated. Treat each as a TREND, not a conclusion about all saves.

Evidence levels:
- MEASURED: script output over run data, in the named outputs/ file.
- READ: taken from code lines printed into an evidence file.
- INFERRED: architect or cc reasoning that no measurement or printed line shows.

Line numbers are for cage_dynasty_web/game_bridge.py at code 2b43562 unless a
file is named. Re-grep by symbol before editing.

## 1. Rulings and decisions

1. Van, 2026-11-28, standing rule: when the game's pages or systems change,
   the UI is updated to match and connect cleanly. Pages are not left behind
   the mechanics. Every scope and filing from here carries a "pages touched"
   section.
2. Van, 2026-11-28: left the order of the next fixes to the architect seat
   ("whatever you think is the right move").
3. Architect decision under item 2, open to reversal by Van: after the ledger
   (step 1), the booked-opponent fix (OFFER-BOOKED-OPP1, section 7 item 1)
   ships next as its own commit, before the schedule rebuild (CADENCE1).
4. Plan of record for step 1: the ledger first reproduces today's behavior
   exactly, including the defects in section 7, so equivalence can be proven.
   Each defect is then fixed in its own commit with its own before and after.

## 2. Instruments

1. Harness base: outputs/cadence_harness.py
   sha256 0fb8f1a984177c78baf5b695614ac88f6e24abd156277fb6c885ab82fc0d858e.
   Fighter ids are made reproducible by replacing uuid.uuid4 with a seeded
   generator. Monte Carlo odds precompute is wrapped, not disabled (READ).
2. Mutation trace (final form, 0b): every add, remove and week change on the
   three booking stores, attributed to the innermost GameBridge method. It
   wraps the lists, the card dict, each card, and attribute rebinds.
3. Discrimination proof (0b): seven planted changes from a non-booking
   method, 7 of 7 caught: add, remove, in-place week change, remove through a
   local alias of a nested list, pop of a whole card holding two fights,
   assignment of a pre-filled card, replacement of a card with one missing a
   fight. Evidence outputs/booking_ledger1_gate0b_plant.jsonl.
4. Determinism: two fresh processes produced identical event files and
   identical weekly snapshots in Gate 0 and again in 0b.
   Gate 0 jsonl b29ebcad41c936ab7bb25c7622cb71d0e2c7a2fc52706c87e621f89f742013e3
   (architect re-hashed both uploads), snapshots
   f1115bed2f55362ed58c2eafe0d5fa275bfa8a835b50264a01d78c726199d8df.
   0b jsonl 2e6cd2a4f0db8cb4373767bd5dfe9aeb1f37b2feedd714e54ab01dcf692bbd9c,
   snapshots 54ae268e5f6a7edf35af2499e54e809df217a9d36a488f30b2d22261a960effc
   (as reported by cc; not re-hashed by the architect).
5. Independent cross-checks of the trace. The expected values were fixed by
   the architect from the Gate 0 snapshots and log BEFORE the 0b run:
   queue adds 1012 = LEAD-TIME QUEUE log lines 1012;
   hand-offs 399 = LEAD-TIME HANDOFF log lines 399;
   overflow drops 591 = LEAD-TIME OVERFLOW log lines 591;
   fights leaving cards 459 by snapshot = 306 held + 153 discarded;
   held 306 = 303 result lines + 3 draw lines in the log;
   opening-card adds 27 (weeks 1 to 3, nine each).
   All seven matched in 0b.
6. Known limits of the trace:
   a. Event week labels are the pre-advance week. A label can lag the true
      week by one.
   b. The week change written by the player injection (:17204) is not
      captured; the fight dict is not wrapped before that write. MOVE events
      recorded: 0 in every run.
   c. The first Gate 0 trace recorded no card removals and no whole-card
      assignments. Gate 0 numbers for the queue side stand; card-side numbers
      come from 0b and from the snapshots.
7. The harness player never fights unless a script makes him. Player-path
   findings come from three scripted fights only (section 5).

## 3. Where a not-yet-held fight lives

MEASURED by walking the live bridge object at weeks 0, 5 and 20, and from the
save file on disk:

| Store | Holds | Saved |
|---|---|---|
| _ai_deferred_bookings | AI pairings waiting for a card (the queue) | yes |
| _upcoming_cards[week]["fights"] | fights on a built card | yes |
| _scheduled_fights | the player's fights only | yes |

1. _scheduled_fights was empty in all 41 weekly snapshots of the AI-only run.
2. A player fight is in two stores at once for its whole life: the same fight
   is put on a card and appended to _scheduled_fights (MEASURED, two fights).
3. Fight ids: an AI fight id is fight_<target week>_<id8>_<id8>. A player
   fight id is fight_<player id>_<opponent id> with no week (READ :6578,
   :13101). An AI fight re-queued for another week gets a new id. A second
   player fight against the same opponent would reuse the first id (INFERRED).
4. Not discovered as stores because they were empty or hold a different
   shape: _fight_offers, _pending_challenges, _pending_negotiations,
   _champion_holds, _pending_title_promises, _title_shot_pledges. These hold
   a fighter who is spoken for but not booked. Whether the ledger covers them
   is a design question for step 1.
5. _pending_negotiations is not in the save file's key list, and web load
   sets it to an empty dict (:3338). READ plus one MEASURED key list. A
   reload was not tested.

## 4. What changes a booking store in normal AI play

MEASURED, 0b trace, 40 weeks:

| Method | Queue | Cards |
|---|---|---|
| _build_card_for_week | 1012 adds | 106 adds |
| _top_up_pipeline | 990 removes (399 hand-off, 591 drop) | 399 adds |
| initialize_card_pipeline | none | 27 adds |
| _advance_week_impl | none | 459 removes (306 held, 153 discarded) |

Readings:
1. 1012 pairings were queued. 399 reached a card. 591 were dropped at
   hand-off because the target card was locked or at capacity. 22 were still
   queued at the end. Every drop came with the target card 5 to 7 weeks away
   by event label.
2. The 591 drops cover 292 distinct pairings; 172 were dropped once, the most
   was 10 times. After a drop: the same pair later reached a card in 181
   cases; both fighters later appeared on a card against others in 261; one
   of them in 78; neither in 71. The window ends at week 40, so "neither" is
   an upper bound.
3. No title fight was dropped. 33 title fights were handed off.
4. 13 off-week cards holding 153 fights were built and discarded: one third
   of every fight that left a card.
5. No fighter was in two live bookings at any of the 41 week-end snapshots of
   the AI-only run. Mid-week states were not checked.
6. 58 LEAD-TIME DISPLACED log lines are pairings discarded before they
   entered any store. They are not in the trace.
7. Observation for WEEK4-DEAD-SLOT1: at week 0 the cards for weeks 4 and 5
   exist with 0 fights. The week-5 card received 12 fights under label 0. The
   week-4 card never received one. Every traced card add in the Gate 0 run
   was at a label lead of 5 weeks or more. Mechanism INFERRED, not traced.

## 5. The player path (three scripted fights)

### 5.1 Inbound offer, accepted (Gate 0 rerun and 0b C4)

1. Week 0: challenge to Lewis Hardy accepted as "sent" while Hardy was on the
   week-3 card. Declined at week 1 (news item printed in the 0c run, which
   has the same seed and the same first action).
2. Week 2: the game generated an inbound offer against Travis Grant. Grant had
   been on the week-7 card against Charlie Edwards since week 0.
3. The offer generator called _is_available for Grant at week 1. That check
   reads cooldown, signing delay and overseas trips. It reads no booking
   store (READ, printed in full).
4. Accepting put the fight on the week-8 card and into _scheduled_fights
   (method _accept_fight_offer_impl). The week-8 card already held 12 fights;
   it then held 13 (MEASURED by snapshot before the event).
5. Grant lost by submission in week 7 and fought the player in week 8. The
   log shows fatigue 0 and stamina 100 for both before the player fight.
6. _is_available was called with the player's id 0 times in 5,718 calls.

### 5.2 Inbound offers, none accepted (0b C6)

Three offers in 40 weeks. All three named an opponent who was on a card at
that moment: week 2 Travis Grant (card week 7), week 10 Donald Brown (card
week 11), week 29 Donald Brown (card week 33). Each row names the conflicting
fight id. Offers lapse after three weeks (news item at week 5).

### 5.3 Challenge, negotiation, booking (0c)

1. Target 1 (Hardy): declined, roll 0.6407.
2. Target 2 (Caleb Rivera, new champion): refused by the title-shot gate.
3. Target 3 (Jack Lewis, rank 3, rating 82): challenged week 3, accepted week
   5 with roll 0.7685, negotiation status AI_ACCEPTED, 10 weeks out.
4. Finalized at week 6 through respond_to_negotiation. The fight was added to
   the week-16 card by assign_player_fight_to_card and to _scheduled_fights
   by _book_fight_from_neg_impl. Both copies were removed by
   _advance_week_impl when the fight was held at week 16.
5. The week-16 card did not exist, so the injection called
   _build_card_for_week(16). That call added 7 AI pairings to the queue in
   the middle of a week (trace seq 654 to 660, immediately before the player
   add at 661).
6. Lewis held no other live booking between signing and the fight. The card
   was filled around the player fight and ended at 12. The AI builder reads
   the player's list; the player-side code does not read AI bookings.
7. The negotiation named the event "Cage Dynasty 70". The card built for
   that week is "Cage Dynasty 71". The fight takes its event name from the
   card (READ :13116-13117).
8. The computed acceptance chance was not captured, only the rolls.

## 6. Who asks "is he booked"

Built by the architect from cc's raw function-level rows (0c D4: 32 functions
in game_bridge.py reference a booking store) and from lines printed in Gate 0.
R = reads, W = writes, - = no reference.

| Function | Player list | Cards | Queue |
|---|---|---|---|
| _build_card_for_week | R | W | W |
| _preview_vacant_title_contenders | R | R | R |
| _advance_week_impl (champion-return block near :3966, vacant-title block near :4058) | R | R | - |
| initialize_card_pipeline | R | W | - |
| _maybe_generate_inbound_offers | R | - | - |
| challenge_fighter | R | - | - |
| _fight_acceptance_probability | R | - | - |
| _expire_stale_offers | R | - | - |
| send_overseas, release_fighter | R | - | - |
| _apply_weekly_training, _advance_maintenance_week, _advance_ai_fighter_training, get_weekly_digest | R | - | - |
| routes.py negotiation page stale check (:2050) | R | - | - |
| routes.py offers page (:1058 region) | R | - | - |

1. 18 of the 32 functions reference only the player's list.
2. Two deciders consult all three stores: the AI card builder and the
   vacant-title contender preview.
3. _is_available and _cooldown_weeks reference none of the three.
4. Limits: the rows are per function, so an R may be for display and not for
   a booking decision. The training rows are from the raw rows only; their
   bodies were not printed. routes.py was not in the raw rows; the two page
   rows are from Gate 0 search output and the 0c route print. cc's scanner
   shows _book_title_fight as only reading the cards, but the printed body
   appends to one (:6832).

## 7. Static sites (READ; exercised = seen in a trace)

BOOK
- :6600 _accept_fight_offer_impl, player list. Exercised (5.1).
- :13119 _book_fight_from_neg_impl, player list. Exercised (5.3).
- :17214 assign_player_fight_to_card, card. Exercised (5.1, 5.3).
- :16344 _build_card_for_week, inserts a player fight from the player list
  into a card. Not seen.
- :16672 _build_card_for_week, card. Exercised.
- :16682 _build_card_for_week, queue. Exercised.
- :17003 _build_card_for_week_planned, local card; assigned at :16813 by
  initialize_card_pipeline. Exercised (27 adds).
- :17111 _top_up_pipeline, card (hand-off). Exercised.
- :6832 and :6838 _book_title_fight, card or queue. Not seen in any run.
- Whole-card assignment: :16813, :17130, :17181; empty card at :17063.

REMOVE
- :3721 _advance_week_impl, player list rebuild. Exercised (5.1, 5.3).
- :3788 _advance_week_impl, card popped for the week, held or discarded.
  Exercised (459). The off-week branch discards the card.
- :17044 _top_up_pipeline phase 1, broken-pair cancel. Not seen: 0
  LEAD-TIME CANCEL lines in 40 weeks.
- :17115 _top_up_pipeline phase 2, one rebuild that removes both hand-offs
  and overflow drops. Exercised (990).
- :17209 assign_player_fight_to_card, strips any AI fight on the SAME card
  that involves either fighter. Ran; removed nothing in either player fight.
- :8398, :8402, :8408 apply_training_week, cancels a player fight when the
  player's fighter is injured in training. Not seen: 0 INJURY CANCEL lines.
- :21314, :21329, :21338 move_weight_class. Not seen.
- :3180 web load, trims a card. Not seen.

MOVE
- :17204 assign_player_fight_to_card writes the fight's week. Not captured.

## 8. Defects found in the shipped game

None fixed. Each needs its own scope.

1. Player-side code cannot see AI bookings. Inbound offers, challenges, the
   acceptance odds and the negotiation page consult only the player's list.
   MEASURED: 3 of 3 inbound offers named a fighter already on a card; one
   accepted case produced fights in back-to-back weeks for the opponent.
2. A player fight injected into a full card makes it 13. MEASURED once.
3. Negotiations are probably lost on save and reload. READ (section 3.5).
4. An open negotiation blocked new challenges from week 2 to at least week
   30 in one 0b run. No expiry site was found other than the load reset; a
   rebind at :12922 was not printed. Partly READ, partly not established.
5. The negotiation's event name can differ from the card's. MEASURED once.
6. Accepting a negotiation for a week with no card runs AI matchmaking for
   that card as a side effect. MEASURED once (7 queue adds).
7. A debut prospect rated about 54 and unranked had a challenge accepted by
   the number 3 contender on a roll of 0.77. The chance was not captured.
   By the formula as cc described it the chance is near 0.9 for a Warrior
   coming off a loss. INFERRED. Belongs to HYBRID-OFFERS1.
8. Training and maintenance functions decide by the player's list only, so
   an AI fighter on a card may look unbooked to them. READ of raw rows only.
9. Queue churn: 58 percent of queued pairings are dropped at hand-off, and a
   queued fighter counts as booked to the AI builder meanwhile. MEASURED.
   Whether a queued pairing should count as a booking is a design call that
   the schedule rebuild will reopen.
10. Fight id formats differ between AI and player fights and neither is
    stable under a move or a rematch. READ and INFERRED (section 3.3).

## 9. False as written

cc, Gate 0:
1. "0 census gaps". The trace could not see card removals; :3788 was in
   neither census.
2. "9 REMOVAL sites" and "11 lines across 5 methods".
3. The whole R5 fate table, including "re-added 0". 49 fight ids were
   queued, dropped, queued and dropped again in the same trace.
4. "_build_card_for_week_planned unexercised". It ran at new game.
5. "_completed_events ABSENT from save blob". The key list printed above
   that line shows completed_events present.
6. Line numbers 15733 and 15484 for _is_available and _cooldown_weeks. They
   are at :15500 and :15459.
7. Process: the first trace runs recorded 0 events and "passed" determinism
   on two empty files before being rerun; the summary was delivered with
   sections marked pending; the first player-arm attempt failed on a wrong
   argument name and the script continued for 15 weeks.

cc, 0b:
8. Section 4 table row "_advance_week_impl | - | W | -". It reads and
   rewrites the player's list (:3633, :3640, :3721).
9. "method: GameBridge._book_fight_from_neg_impl" for the C4 add. The raw
   event names _accept_fight_offer_impl.
10. "Three of these WERE exercised in Part C4" as far as it lists
    _book_fight_from_neg_impl.
11. The C1 table's pre-booked column for targets 2 and 3. Those are bookings
    at attempt time, weeks 16 and 30, not at selection time.
12. "declined silently" for attempt 1 of the three-attempt run is
    UNVERIFIED. The same run reports an open negotiation afterward, which an
    accepted challenge creates. Neither branch was printed for that run.
13. Process: typed prose inside an evidence file (the "acceptance roll
    inputs captured" block).

cc, 0c:
14. The computed acceptance chance was requested and not captured.
15. routes.py rows were requested in the raw table and are absent.

Architect seat:
16. The Gate 0 prompt's four planted changes did not include removing or
    assigning a whole card, so the first instrument passed a test that could
    not catch its largest blind spot.
17. "The challenge was declined is not supported ... points the other way",
    said of the accepted-offer run. The 0c news item shows that challenge
    was declined.
18. The Gate 0 prompt asked for the ASK table as something cc would type,
    not something a script would generate. It took three rounds, and the
    architect built the final table from raw rows.

## 10. Not measured

1. Any world other than seed 20261114. Anything past week 40.
2. How often inbound offers name a booked opponent beyond n = 3.
3. A reload with an open negotiation.
4. Whether negotiations ever expire.
5. The injury-cancel, weight-move, broken-pair and title-booker paths.
6. Mid-week double booking in AI-only play.
7. The acceptance chance for any challenge.
8. Whether the training functions' use of the player's list changes any AI
   fighter's training.
9. What the pages render for a double-booked opponent.

## 11. Pages touched (for step 1 and the fix after it)

Step 1 changes nothing a player sees. The gate is that these render
identically before and after: dashboard (routes.py :615, :953), offers
(:1058), fight camp (:1251), division ladder (:1622, :1635), negotiation
(:2052), weekend recap (:3329, :3367), and the bridge readers they call
(get_scheduled_fights, get_upcoming_events, get_card_for_week,
get_division_fight_board, get_weekly_digest, get_universe_export).

The booked-opponent fix changes the offers page, the ladder's challenge
control and the negotiation page: a booked opponent is not offered, and a
challenge to one is refused with a reason.

## 12. Backlog rows to add

Names are proposals; use the backlog's own format.

1. BOOKING-LEDGER1: status, Gate 0 complete, this filing; next is the design
   note.
2. OFFER-BOOKED-OPP1: section 8 item 1. Next after the ledger.
3. CARD-CAP-PLAYER1: section 8 item 2.
4. NEG-NOT-SAVED1: section 8 item 3. Read-only reload test first.
5. NEG-NO-EXPIRY1: section 8 item 4.
6. NEG-EVENT-NAME1: section 8 item 5.
7. PLAYER-BOOK-SIDE-EFFECT1: section 8 item 6.
8. CALLOUT-ODDS1: section 8 item 7. Under HYBRID-OFFERS1.
9. TRAINING-BOOKED-VIEW1: section 8 item 8. Read-only first.
10. QUEUE-CHURN1: section 8 item 9. Under CADENCE1.
11. FIGHT-ID-FORMAT1: section 8 item 10. Decided in the ledger design.
12. Addendum to OFF-WEEK-DISCARD1: 13 cards and 153 of 459 fights in 40
    weeks, MEASURED.
13. Addendum to WEEK4-DEAD-SLOT1: section 4 item 7.
14. Addendum to the cadence sandbox filing rows: branches
    sandbox/cadence-J2, -K2 and -K-from-K exist and are not listed in that
    filing; claude/sched_diag_2026-11-26.md does not exist.
15. Note on stale references: _simulate_ai_fights_week does not exist at
    HEAD (0 hits with a positive control). Older backlog text that cites it
    as a live site is history.

## 13. Evidence files (untracked, under outputs/)

Gate 0: booking_ledger1_gate0_static.txt, _runtime.txt, _player.txt,
_summary.md; booking_ledger1_r2_run1.jsonl, _run2.jsonl, _run1.snap,
_run2.snap, _run1.log, _run2.log; booking_ledger1_r3_plant.jsonl;
booking_ledger1_r5_fate.txt; booking_ledger1_p_events.jsonl,
booking_ledger1_p_is_avail.jsonl; the scripts beside them.
0b: booking_ledger1_gate0b_trace.txt, _static.txt, _player.txt, _summary.md,
_plant.jsonl, _c6.jsonl, _c4_events.jsonl, _c4_isavail.jsonl;
booking_ledger1_a4_retag.py. The architect has not seen _trace.txt or
_static.txt from 0b; sections 2.5 and 4 rest on the 0b summary for the card
side and on Gate 0 files for the rest.
0c: booking_ledger1_gate0c.txt, booking_ledger1_gate0c_d_events.jsonl,
booking_ledger1_gate0c_d_ppc_rolls.jsonl, booking_ledger1_d_challenge_neg.py
sha256 014ec95d26d7dfbcc4470abdca21a46770c2f7b34bb76a25dc31b23d8f538ea3.

END OF FILING booking_ledger1_gate0_filing_2026-11-28
