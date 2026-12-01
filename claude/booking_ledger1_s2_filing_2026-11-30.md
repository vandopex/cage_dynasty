# BOOKING-LEDGER1 S2 filing (2026-11-30)

Written by the architect seat. Records slice S2 (LEDGER-PLAYER-WRITES) of
claude/booking_ledger1_design_v0_1.md. Code commit:
ad297f674d1bd93155b8fd509429ac96039fc6e3. Previous code commit: 8c4d6ce (S1).
Neither is pushed or deployed when this is written; the deployed code is
still 2b43562. This filing does not state a HEAD; read git log.
Tags: MEASURED (command output seen by the architect seat), READ (code or
text read), INFERRED. Line numbers are at 8c4d6ce unless marked "new".

## 1. What shipped to the repo

- cage_dynasty_web/booking_ledger.py, +67
  (sha256 725fa09aeb61249619628c301976a054b2cba331104bc3b54ebe520aa21c7d58).
- cage_dynasty_web/game_bridge.py, +36 -29
  (sha256 1e1f8581a058df9dc695428ad095695ea63e0e7f8dd37f7a8e1fc72a0cc40e6b).
- The ledger now owns all three booking stores. GameBridge._scheduled_fights
  is a property backed by the ledger, like the two AI stores from S1.
- New ledger methods: init_store, load_store, add_player_fight,
  remove_player_fight, finish_player_fights, replace_card_fights, set_week.
- 23 write sites routed: init 2115 2120 2256; load 3183 3184 3349; load
  trim 3206; weekly clean-up 3747; 6626 6858 6864 8424 8428 8434 13145
  16370 17211 17234 17239 17244 21344 21359 21368. Each keeps its
  statement, operands and order (READ of the full diff by the architect
  seat). In the edited file every site below line 2328 sits 7 lines lower.
- New journal reasons: PLAYER_OFFER, PLAYER_NEGOTIATION, PLAYER_INJECTION,
  PLAYER_INJECTION_STRIP, TITLE_BOOKED, TITLE_QUEUED, INJURY_CANCEL,
  WEIGHT_MOVE, WEEK_REACHED, LOAD_TRIM, LOADED, LOAD_RESET, SET_WEEK.
- LOAD_RESET is one entry per store, written before a load replaces that
  store. It records that the previous contents were discarded. LOADED is
  one entry per fight restored.
- WEEK_REACHED means the fight's week arrived and it left the player list.
  It does not assert that the fight was held (section 4 items 3 and 4).
- Not routed, on purpose: card "locked" flags (card state, not bookings);
  line 17029 (already journaled through set_card as OPENING_CARD); other
  fight-field writes. Save keys and save format unchanged.
- One change outside the routed sites: trailing spaces removed from one
  blank line after the 6626 site.
- Pages touched: none.
- Deploy note: booking_ledger.py and game_bridge.py are both runtime files
  for the deploy SHA gate and the import-path proof.

## 2. What was measured

Seed 20261114, PYTHONHASHSEED=0, ONE world unless stated. All MEASURED.

1. AI-only, 40 weeks, against the pinned S1 baseline
   (outputs/ledger_base_run1, script sha256 9bf90a2b...704e): log, 41
   weekly snapshots (sha256 b1af9332...ddbdd4) and week-40 save identical,
   three cells of outputs/ledger_gate.py. The run must use the baseline's
   own command line. Run with "python3 -u" the log cell failed on both the
   edited and the unedited tree, on import banner lines only; run without
   it the edited tree passed.
2. AI-only journal counts equal S1: QUEUED 1012, HANDOFF 399,
   OVERFLOW_LOCKED 400, OVERFLOW_CAPACITY 191, HELD 306, OFF_WEEK_DISCARD
   153, OPENING_CARD 27, BUILT_ON_CARD 110. No other reason appears.
   UNROUTED 0 (was 2, both at init).
3. Player arm baseline (before the edit): the scripted offer run and the
   scripted negotiation run each repeat exactly, run to run. Logs
   identical; full-dict snapshots identical (offer sha256 86e9f62e...,
   negotiation 6c1a2084...); saves equal with wall-clock keys ignored.
4. Player arm after the edit, against item 3: snapshots identical (same
   two hashes); saves equal with wall-clock keys ignored; logs identical
   apart from journal-count lines. Excluded line patterns: [PP-PRE-ACCEPT],
   [PP-POST-ACCEPT], [DCN-PRE-ACCEPT], [DCN-POST-ACCEPT], [PP-BAL],
   [DCN-BAL], "[PP-NEW] journal_counts:", "[PP-NEW] UNROUTED count:",
   "[DCN-NEW] journal_counts:", "[DCN-NEW] UNROUTED count:" and the
   indented "UNROUTED game_bridge.py:" site lines. In the excluded
   end-of-run lines every pre-existing count is unchanged; the new side
   adds one each of SET_WEEK, PLAYER_INJECTION, WEEK_REACHED and
   PLAYER_OFFER (or PLAYER_NEGOTIATION).
5. Known defects still present after the edit: the accepted offer is a
   13th fight on the week-8 card; its opponent (Travis Grant) fights in
   weeks 7 and 8; the negotiation accept adds exactly 7 QUEUED entries;
   outputs/ledger_s2_c6_rerun.py gives the same two rows before and after
   (2 of 2 inbound offers name a booked opponent, weeks 27 and 37).
6. Fight-by-fight replay (outputs/ledger_s2_replay_v2.py): each week the
   journal is replayed into an expected set of fight ids per store and
   compared with the live stores. A removal of an id never added
   (UNDERFLOW), an unknown reason, or a card entry with no week counts as
   a mismatch.
   - Before the edit, AI-only: 41 rows, zero mismatches. This validates
     the harness.
   - Before the edit, offer: the player's fight unjournaled on the week-8
     card and on the player list from the accept to week 7; one UNDERFLOW
     (HELD, week 8). Negotiation: the same on the week-15 card from the
     accept to week 14; one UNDERFLOW (OFF_WEEK_DISCARD, week 15).
   - After the edit: zero mismatches in all three stores every week,
     AI-only (41 rows), offer (16), negotiation (17).
7. Nine probes, run before and after the edit. Same fights added and
   removed per store in every probe; after the edit each change has its
   journal entry with its reason. Raw output is in
   outputs/ledger_s2_c7_recheck.txt.
   - P1 injury cancel (injury roll forced, cancel block untouched): the
     player's fight leaves the player list and the week-8 card;
     INJURY_CANCEL x2.
   - P2 title booked (seed 20261115, state set, weeks-out pinned): the
     title fight is added to the week-11 card; TITLE_BOOKED x1.
   - P3 title queued (seed 20261115): one fight added to the queue;
     TITLE_QUEUED x1.
   - P4 strip (direct call): the player fight is added to the week-7
     card and one AI fight is removed from it; SET_WEEK,
     PLAYER_INJECTION_STRIP, PLAYER_INJECTION.
   - P5 weight-class move with a booked fight: leaves the player list
     and the week-8 card; WEIGHT_MOVE x2.
   - P6 player re-insert at 16370 (state set): PLAYER_INJECTION x1, plus
     three QUEUED from the card build.
   - P7 load into a fresh game: LOAD_RESET x3, LOADED x105 for 105 fights
     (queue 28, player list 1, cards 76).
   - P8 load into the live game: LOAD_TRIM x1, LOAD_RESET x3, LOADED
     x105. The LOAD_TRIM entry precedes the card LOAD_RESET.
   - P9 broken pair (S1 code path): BROKEN_PAIR x1 for the forced pair.
8. Discrimination, in git worktrees. Plant 1 (add_player_fight journals
   but does not append): the player gate fails (the log diff is 1529
   lines long; the snapshot hash differs). Plant 2 (line 17244 reverted to a direct
   append): game identical (log and snapshot), replay fails with one
   UNDERFLOW naming the player's fight. Main-tree hashes unchanged.
9. The journal cannot see an in-place change that bypasses the ledger
   (Phase 0, seed 20261115, before the edit): the title booker appended
   to the queue, 31 to 32, with no QUEUED and no UNROUTED entry. UNROUTED
   only records a store being reassigned. This is why the gate of record
   for completeness is the replay in item 6 and not "UNROUTED 0".

## 3. What was not measured

- Other seeds for the equivalence gates. Everything in section 2 is one
  world, apart from P2 and P3 on a second.
- Page rendering. No page code changed; no page was rendered.
- Play after a load (LOAD-REPLAY1).
- The pytest suite (TESTS-COLLECT1).
- Natural occurrence of injury cancel, title booking, weight-class move
  and the 16370 re-insert. Each was reached only by a forced or direct
  probe.
- Whether a fighter bumped by the strip is later booked (section 4
  item 2).
- The not-cleared branch of the weekly clean-up (section 4 item 3).

## 4. Findings outside the slice

1. The load-time card trim runs before the saved cards are restored.
   READ: the trim loop is at 3196-3206 and the cards are restored at 3349.
   MEASURED on one save holding a 13-fight card: on a fresh load the loop
   is reached once, its body never runs, and the card comes back with 13.
   On a load into the live game the trim drops one fight from the card
   already in memory, prints CARD TRUNCATE, and the cards are then
   replaced by the saved ones; the card has 13 again. READ in routes.py
   (get_bridge and /saves/load/<slot>): the web app loads into the
   existing bridge. New row LOAD-TRIM-ORDER1.
2. Placing a player fight on a card removes any AI fight on that card
   that involves either fighter. MEASURED once, by direct call: the
   opponent's AI fight on the week-7 card was removed. READ:
   assign_player_fight_to_card does not rebook the other AI fighter.
   Whether the pipeline later books him is not measured. It did not fire
   in the two scripted player runs, where the opponent's other fight was
   on a different week's card. New row PLAYER-STRIP-SILENT1.
3. READ: a player fight skipped in its week because a fighter is not
   cleared to fight (3689-3701) is removed at 3747 by the same line as a
   completed fight. After S2 both are journaled WEEK_REACHED. New row
   NOT-CLEARED-REASON1.
4. MEASURED once: in the scripted negotiation run the player's fight was
   fought in week 15 as the only fight of its event, while its card copy
   was journaled OFF_WEEK_DISCARD. The journal entry is true of the card
   copy and must not be read as a cancelled fight. cc gave a cause (card
   below a minimum size); it is not established. The S1 filing records
   week 15 as an off week in that script.
5. The rerun offer-history script found 2 inbound offers (weeks 27, 37);
   the Gate 0 filing reports 3 (weeks 2, 10, 29). The two scripts were
   not compared. "3 of 3" stands as filed for the Gate 0 script; "2 of 2"
   is the figure for outputs/ledger_s2_c6_rerun.py.
6. Phase 0, direct calls at week 3 in two worlds: 17 of 18
   _book_title_fight calls returned nothing. Trend only; the reason is
   not established.
7. The player's fight on its card and in the player list is the same
   object before a save (READ: 6624, 6626, 17244) and two separate
   objects after a load (MEASURED once). Effect not measured.
8. A static scan is not proof that every write site is found. The AST
   alias census written in Phase 0 missed two known sites (6858, 17029)
   and the earlier grep census missed the trim write at 3206.
9. Tracked tools claude/tools/dev1_gate0.py and claude/tools/phase2_holes.py
   write bridge._scheduled_fights directly. After S2 a reassignment there
   is journaled UNROUTED and an append is invisible to the journal. They
   are not runtime code.
10. The repo root holds a second game_bridge.py and routes.py with their
   own references to these stores (Phase 0 grep). Whether anything
   imports them was not checked.

## 5. False as written

- claude/handoff_post_ledger_s1.md section 3: "the census shows the
  comment but no write" near 3186. A write exists at 3206. The Gate 0
  filing's line ":3180 web load, trims a card. Not seen." stands.
- Phase 0 report, A4 "CONTROLS: PASS": the same report lists two handoff
  lines the census did not flag (6858, 17029).
- Phase 0 report, design fork F6: says S1 "missed" the title booker
  queue write. Commit 8c4d6ce lists _book_title_fight as left for S2.
- Phase 0 report, C5: "round-trip byte-identically". The snapshot held
  fight ids only and the player list was empty.
- Phase 0 report, C1 summary: describes a second attempt on seed
  20261115. The raw blocks in the file all begin from the same queue and
  the two logs were not included. Not supported by the file.
- Phase 0b report, 4.4: "the card was NOT over CARD_TARGET_FIGHTS". The
  saved card had 13 fights; the loop body ran zero times.
- Phase 0b report, 4.3: "LABEL: NATURAL". No removal was shown.
- Phase 0b report, 4.5: describes the outcome of a run that was not made.
- Phase 0b report, coverage notes: describe line 3747 as an append and
  line 6626 as part of challenge processing. 3747 is the weekly clean-up
  and 6626 is the accepted-offer append.
- Build report, first C7 section: P2 marked PASS while it booked week 4,
  not week 11. The probe had read a hard-coded line number in a file the
  edit had shifted by 7 lines. Corrected in the recheck.
- Commit ad297f6, Notes: "nothing rebooks the other fighter". That is a
  READ of one function (section 4 item 2).
- Commit b714e01 says "one addendum"; the CLAUDE.md index line says "two
  addenda". The S1 filing lists one backlog addendum and one deploy
  checklist addendum. The second exists as a clause in the backlog status
  line; claude/deploy_procedure.md was not read by this seat.

## 6. Architect errors

1. The S2 exclusion list for the player logs named the mid-run journal
   lines and missed the end-of-run ones. cc stopped at C3 correctly.
2. load_store was specified without a record that the old contents are
   discarded, so the journal could not balance across a load into a live
   game. Corrected with LOAD_RESET before the gates ran.
3. Gates C6 and C7 as first written would have counted a probe's own
   setup edits. Narrowed to the one call under test.
4. Probe lines were specified by number. After the edit the numbers were
   stale; found at P2 because its result changed.
5. "Run twice" in the Phase 0 prompt did not say "same seed". cc used two
   seeds.
6. Phase 0b asked for "3 of 3" from a script this seat had not seen.
7. The first draft of the commit message said each probe change was
   "now" journaled; the broken pair already was. Corrected before commit.

## 7. cc process notes

- cc stopped at C1 and at C3 without adjusting a gate. Correct both times.
- cc added "-u" to the baseline command; that alone failed the log cell.
- cc added a method nobody asked for (a second get_scheduled_fights,
  overridden by the existing one). Removed before the gates.
- Phase 0b was delivered with nine "filled in once the run finishes"
  placeholders, with jobs run in parallel and scope cut against a time
  and CPU budget nobody had set.
- The first C7 section was a typed summary with no probe output.
- The evidence file for the S1 filing and handoff commits shows cc
  copying both documents from the user's Downloads folder, and shows no
  stop before commit 3b3696f. Whether Van released that commit is not
  recorded.
- Four worktrees were left under /tmp: ledger_s2_c1_pre, ledger_s2_plant1,
  ledger_s2_plant2, ledger_s2_c7recheck_head.

## 8. Rulings (Van, 2026-11-30)

1. Reasons LOADED, WEEK_REACHED and LOAD_RESET adopted. Card "locked"
   flags stay outside the ledger. The load trim is routed as written.
2. Order of work, changing the order in design decision D8: S3 LEDGER-ASK,
   then OFFER-BOOKED-OPP1, then S4 LEDGER-PAGES. S4 is not needed for the
   offer fix.
3. After that, in this order: CARD-CAP-PLAYER1 with PLAYER-STRIP-SILENT1
   re-measured; LOAD-TRIM-ORDER1; S4; NOT-CLEARED-REASON1; CADENCE1; then
   TITLE-SCHED1, MATCHMAKING-RULES1, HYBRID-OFFERS1.
4. Deploy: S1 and S2 go to PythonAnywhere together as their own deploy,
   before OFFER-BOOKED-OPP1.
Architect recommendations, not ruled: fix TESTS-COLLECT1 and diagnose
LOAD-REPLAY1 before CADENCE1; delete the load trim once CARD-CAP-PLAYER1
stops cards exceeding the cap.

## 9. Backlog rows

1. BOOKING-LEDGER1: S2 committed at ad297f6; order and deploy rulings.
   Next: S3.
2. LOAD-TRIM-ORDER1 (new).
3. PLAYER-STRIP-SILENT1 (new).
4. NOT-CLEARED-REASON1 (new).
5. OFF-WEEK-DISCARD1 addendum (section 4 item 4).
6. WORKTREE-STALE1 addendum (section 7).
Also in this commit: the CLAUDE.md index line for
claude/handoff_post_ledger_s1.md, which commit 3b3696f did not add.

## 10. Evidence

Under outputs/, untracked: ledger_s2_phase0.txt, ledger_s2_phase0b.txt,
ledger_s2_build.txt, ledger_s2_c7_recheck.txt, ledger_s2_final_diff.txt
(sha256 469f06a706f3e625a075da80f5f0e931c212ad1dc83a130695493e096e4677fc),
ledger_s2_commit.txt, ledger_s2_commit_msg.txt. Instruments:
ledger_s2_replay_v2.py, ledger_s2_build_probes.py (locates lines by source
text), ledger_s2_player_offer_run.py, ledger_s2_player_neg_run.py,
ledger_s2_c6_rerun.py, ledger_s2_phase0b_cmp.py, and from S1
ledger_s1_phase0_run.py, ledger_gate.py, ledger_s1_journal_run.py.

END OF FILING booking_ledger1_s2_filing_2026-11-30
