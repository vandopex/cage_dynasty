# Handoff: after BOOKING-LEDGER1 S1 (written 2026-11-29)

For the next architect-seat thread. This note does not state a HEAD; read
git log first. Last CODE commit when written: 8c4d6ce (BOOKING-LEDGER1 S1).
Deployed code when written: 2b43562. S1 was not pushed and not deployed when
this was written; pushing waits on Van's word.

## 1. Read these first (in the repo, via cc; mounted copies are stale)

1. claude/booking_ledger1_design_v0_1.md   - decisions D1-D8, slices, gates
2. claude/booking_ledger1_s1_filing_2026-11-28.md - what S1 proved and did not
3. claude/booking_ledger1_gate0_filing_2026-11-28.md - the defects and counts
4. claude/backlog.md, then git log

## 2. Where the work stands

- Step 1 of the order of work is the booking ledger: one doorway for every
  add, removal and "is he booked" question, with a journal of what and why,
  and NO behavior change until the doorway is complete.
- S1 done: the two AI stores are behind the ledger; eleven AI write sites
  routed; journal equals the Gate 0 trace on one world.
- Next: S2 LEDGER-PLAYER-WRITES, then S3 LEDGER-ASK, then S4 LEDGER-PAGES,
  then the first behavior fix OFFER-BOOKED-OPP1, then CARD-CAP-PLAYER1 if it
  survives, then CADENCE1.
- Van's standing rule: every scope and filing carries a "pages touched"
  section, and pages are updated with the mechanics they show.

## 3. S2 scope as it stands (not yet prompted)

Write sites still outside the ledger, line numbers at 8c4d6ce
(outputs/ledger_s2_census.txt):
- Player list _scheduled_fights: 3183 load, 3747 weekly clean-up, 6626
  accept offer, 8424 injury cancel, 13145 negotiation booking, 21344
  weight-class move.
- AI stores: 3184 and 3349 load; 6858 and 6864 _book_title_fight; 8428 and
  8434 injury cancel; 16370 player insert in _build_card_for_week; 17029
  opening-card builder (already journaled through set_card as OPENING_CARD;
  do not double count); 17211, 17239, 17244 assign_player_fight_to_card;
  21359 and 21368 weight-class move.
- Check before editing: the Gate 0 filing records a load-time trim of
  oversized cards near 3186; the census shows the comment but no write.
- The fight's week field is also rewritten in assign_player_fight_to_card
  (design method set_week).

S2 requirements the next thread should carry into the prompt:
1. _scheduled_fights becomes ledger-owned behind a property, like the other
   two. After S2 the expected UNROUTED count is 0, including init and load.
2. Reasons from design D3: PLAYER_OFFER, PLAYER_NEGOTIATION,
   PLAYER_INJECTION, PLAYER_INJECTION_STRIP, INJURY_CANCEL, WEIGHT_MOVE,
   TITLE_BOOKED, TITLE_QUEUED, LOAD_TRIM, HELD for the weekly clean-up.
3. Never-exercised paths need forced probes written and run on the CURRENT
   code first, expectations recorded, then rerun after the edit:
   _book_title_fight (both branches), move_weight_class with a booked
   fight, the injury-cancel branch of apply_training_week.
4. Same order of operations at every site. S1's first build changed the
   order while matching the output; that was caught only by reading.
5. The known defects must still reproduce after S2 (13th fight on the
   week-8 card; opponent fights weeks 7 and 8). A fix appearing is a FAIL.
6. Pages touched: none.

## 4. Instruments that exist (under outputs/, untracked)

- ledger_s1_phase0_run.py - pinned 40-week AI-only script, seed 20261114,
  PYTHONHASHSEED=0. sha256
  9bf90a2b64f558951d502bad142504e59c97b3faaf5c6c71499a95a4a07e704e
- ledger_base_run1.{log,snap,save} - baseline. Snapshot sha256
  b1af9332d1d92404000e1cbe4ea5910e37567a86bba03b151ccbd143ebddbdd4.
  S1 code reproduces it, so it remains the AI-only baseline for S2.
- ledger_gate.py - compares log, snapshot, save (four wall-clock date keys
  ignored). Proven to fail each cell on an altered copy.
- ledger_s1_journal_run.py - same run, prints journal counts and
  conservation; writes no snapshot or save.
- booking_ledger1_p_player_arm_unwrapped.py and
  booking_ledger1_d_challenge_neg_unwrapped.py - player scripts without the
  trace. The old traced scripts do not run on property-backed stores.
- ledger_s1_pp_load_check.py - load, print store sizes, advance 3, save.

## 5. Limits on what can be proven

- One world, one seed. Everything is a trend until other seeds run.
- LOAD-REPLAY1: play after a load is not reproducible on unmodified code.
  Load gates are limited to "same state right after load" and "journal
  balances against printed store sizes".
- TESTS-COLLECT1: the pytest suite stops at collection and checks nothing.
- A run in a git worktree prints different IMPORT-PATH-PROOF lines; the
  log cell fails on those three lines alone.

## 6. Lessons from this thread

For the architect seat:
- A stop rule must name exactly which later steps it halts. Twice a blunt
  stop rule halted an independent step that carried the real question.
- Verify a file name with ls in the prompt before depending on it.
- "Expect empty" must allow for the script's own lines, or name them.
- Ask for raw output for every result; a typed summary is not evidence.
- Check the first build by reading the diff, not only by the gates. Equal
  output did not mean equal order of operations.

For reading cc:
- cc stops correctly when a gate fails and does not adjust gates. Good.
- cc substitutes typed summaries for output when a run is long.
- cc edits instruments beyond what was asked (changed a loop while removing
  a trace). Require a printed diff of any copied script.
- cc reaches outside the repo to find a missing file. The hash gate made
  it safe; the prompt said not to.
- Plants belong in a worktree. The main tree is never edited for a plant.

## 7. Open items outside the ledger work

- LOAD-REPLAY1, TESTS-COLLECT1, RIVALRY-WALLCLOCK1 (backlog, new).
- WEEK4-DEAD-SLOT1 mechanism still inferred.
- Deploy: when S1 deploys, booking_ledger.py is a second runtime file for
  the SHA gate and the import-path proof.

END OF HANDOFF handoff_post_ledger_s1
