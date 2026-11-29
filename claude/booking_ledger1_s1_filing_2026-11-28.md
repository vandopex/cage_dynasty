# BOOKING-LEDGER1 S1 filing (2026-11-28)

Written by the architect seat. Records slice S1 (LEDGER-AI-WRITES) of
claude/booking_ledger1_design_v0_1.md. Code commit:
8c4d6ced492dfe2385539a11bad721265faaecc8. Not pushed and not deployed when
this was written; the deployed code is still 2b43562. Tags: MEASURED (command
output seen by the architect seat), READ (code or text read), INFERRED.

## 1. What shipped to the repo

- New file cage_dynasty_web/booking_ledger.py, class BookingLedger
  (sha256 6f50c063077952a97c1e46671bc761960007cd15703137455a018bc7cd060e36).
- cage_dynasty_web/game_bridge.py, +42 -12
  (sha256 38ea16aa011416651aa671e8f5bff0522e4027ebb2de66a47a43a2ffaa0cfbba).
- GameBridge._ai_deferred_bookings and GameBridge._upcoming_cards are
  properties backed by the ledger. The player's list (_scheduled_fights) is
  untouched. Save format and save keys unchanged.
- Eleven AI-side write sites call ledger methods: queue, place_on_card,
  hand_off, drop_from_queue, apply_drain, rebuild_queue, set_card, take_card.
- The journal is in memory only, capped at 5000 entries, with cumulative
  counts by reason that are never trimmed.
- Any write that bypasses the ledger by reassigning a store is journaled as
  UNROUTED with the calling line.
- Deploy note: this adds a second runtime file. The deploy SHA gate and
  import-path proof must cover booking_ledger.py as well as game_bridge.py.
- Pages touched: none.

## 2. What was measured

Seed 20261114, PYTHONHASHSEED=0, 40 weeks, ONE world. Baseline script
outputs/ledger_s1_phase0_run.py
(sha256 9bf90a2b64f558951d502bad142504e59c97b3faaf5c6c71499a95a4a07e704e).

1. Baseline stability (MEASURED). Two runs of unmodified code: game log
   identical, 41 weekly snapshots identical
   (sha256 b1af9332d1d92404000e1cbe4ea5910e37567a86bba03b151ccbd143ebddbdd4),
   save identical apart from 1079 wall-clock values (1078 rivalry dates,
   1 saved_at).
2. The Gate 0 trace did not change the game (MEASURED). Plain run and both
   traced runs print the same tag counts (QUEUE 1012, HANDOFF 399, OVERFLOW
   591, DISPLACED 58, CANCEL 0), and the logs differ in four lines that come
   from script setup (coach name) and the end-of-run save.
3. Modified code equals unmodified code in AI-only play (MEASURED): log,
   snapshots and save all pass outputs/ledger_gate.py.
4. Journal equals the independent trace (MEASURED): QUEUED 1012, HANDOFF 399,
   OVERFLOW_LOCKED 400, OVERFLOW_CAPACITY 191, HELD 306, OFF_WEEK_DISCARD
   153, OPENING_CARD 27, BUILT_ON_CARD 110, BROKEN_PAIR 0, REPLACED_LOST 0,
   UNROUTED 2. Total 2600 entries.
5. Conservation (MEASURED): queue 1012 - 990 = 22; cards 536 - 459 = 77;
   both equal the week-40 snapshot.
6. The gates can see a change (MEASURED). Gate tool: three altered copies
   each failed only their own cell. Plant 1 (queue removal disabled):
   snapshot and save differ, queue 142 vs 22. Plant 2 (hand-off journal entry
   skipped): snapshot and save identical, HANDOFF absent, conservation
   broken (421 vs 22).
7. Player paths (MEASURED). The accepted-offer script and the negotiation
   script, with trace wrapping removed, give identical logs on unmodified
   and modified code. The known defects still reproduce: the accepted offer
   is a 13th fight on the week-8 card; Travis Grant fights in weeks 7 and 8.
8. Load (MEASURED). The week-40 save loads to queue 22 and 77 card fights
   on 8 cards, same per-week counts, on both code versions. Modified code
   then advanced 3 weeks and saved. In two separate loaded runs the journal
   balanced against the printed store sizes (queue 18 both; cards 80 and
   82). The two load assignments appear as UNROUTED at game_bridge.py:3184
   and :3349.

## 3. What was not measured

- Whether play after a load is identical. Unmodified code differs from
  itself from the first fight after a load, with and without re-seeding
  random and uuid. Cause not established. The claim that S1 is equivalent
  after a load is INFERRED from items 3 and 8, not measured.
- Other seeds.
- Injury cancel, weight-class move, title booker, broken pair: no events.
- The pytest suite: it stops on a collection error in
  tests/test_fight_engine.py before and after the change, so it reports
  nothing about this change.

## 4. Findings outside the slice

1. Rivalries store wall-clock time in date, last_updated and started_date
   (MEASURED in the save). Whether any page shows them: not measured.
2. Play after a load is not reproducible run to run (MEASURED, one save,
   unmodified code). No loaded-game comparison can be used as a gate until
   the cause is found.
3. In the unwrapped negotiation run the player's fight was held in week 15,
   an off week, as the only fight of that event (MEASURED, one case). The
   original Gate 0c run held it in week 16. The two scripts finalize the
   negotiation at different points: the original always advances three
   weeks before checking, the unwrapped copy stops as soon as the AI accepts
   (READ from the two loops). The filing's "held week 16" stands for the
   Gate 0c script. That the earlier finalization causes the earlier week is
   INFERRED.
4. HELD is stamped when a card is popped on a fight week. The journal does
   not verify that each fight on the card was simulated.

## 5. False as written

- cc's typed table in the S1 run said DISPLACED 11. The evidence file says
  58 in all three logs. 58 stands.
- cc's S1 summary cited "D6/F4" for leaving S2 sites unrouted. D6 is about
  offers and negotiations. The governing items are D8 and F4.
- Architect prompt B4 named outputs/booking_ledger1_gate0_r2_run1.snap.
  No such file exists; the file is outputs/booking_ledger1_r2_run1.snap.

## 6. Architect errors

1. Wrong file name in B4 (above), which left the trace question open for a
   round.
2. B3 "expect the filtered diff empty" ignored the script's own lines.
3. C4 "any game-line difference" stopped a correct result on script-setup
   lines.
4. F1 said the ledger "holds the three stores"; S1 scope is two. cc read it
   correctly.
5. R6 required the journal run to pass all three gate cells; that script
   writes no snapshot or save, so it could not.
6. The P4 stop rule halted the load check before the modified code was
   loaded at all.
7. The L3 stop rule also halted L4, an independent step.

## 7. cc process notes

- First build removed queue items inside the hand-off loop instead of once
  at the end. Output matched; the order did not. Fixed before commit.
- First round reported journal counts, conservation and plant 2 as typed
  summary only. Raw output supplied in the second round.
- Plant 2 was first run by swapping the main-tree file. Second round used a
  worktree only; main-tree hashes were verified before and after.
- The unwrapped negotiation script changed the advance loop as well as
  removing the trace. The same copy ran on both sides, so the comparison
  stands.
- When the design note was missing from the repo, cc searched the user's
  Downloads folder unprompted and copied the hash-matching file.
- cc stopped correctly at C4, P4 and L3 without adjusting a gate.

## 8. Backlog rows

1. BOOKING-LEDGER1: S1 committed at 8c4d6ce. Next: S2 LEDGER-PLAYER-WRITES.
2. LOAD-REPLAY1 (new): play after a load is not reproducible on unmodified
   code. Find the cause before any gate relies on a loaded game.
3. TESTS-COLLECT1 (new): pytest stops on a collection error in
   tests/test_fight_engine.py (cannot import FightingStyle from
   simulation.fight_engine). The suite currently checks nothing.
4. RIVALRY-WALLCLOCK1 (new): rivalry date fields hold wall-clock time.
5. OFF-WEEK-DISCARD1 addendum: a player fight was held alone on off week 15
   in one scripted run.
6. Deploy checklist addendum: booking_ledger.py is a runtime file.

## 9. Evidence

outputs/ledger_s1_phase0.txt, outputs/ledger_s1.txt,
outputs/ledger_s1_rev.txt, outputs/ledger_s1_pp.txt,
outputs/ledger_s1_commit.txt, outputs/ledger_gate.py,
outputs/ledger_s1_phase0_run.py, outputs/ledger_s1_journal_run.py.

END OF FILING booking_ledger1_s1_filing_2026-11-28
