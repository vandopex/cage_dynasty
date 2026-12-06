# Handoff: post deploy #15 (written 2026-12-06)

This document states no HEAD. Read `git log` first.
Last CODE commit when written: d693ff1 (PLAYER-DOUBLE-BOOK1 Part A).
On PythonAnywhere when written: e1a6288 (deploy #15, 2026-12-06).
Every commit after d693ff1 up to the filing of this handoff is docs only.

## 1. Reading order

1. `git log --oneline -12` and `git status --porcelain | grep -v '^?? outputs/'`.
2. CLAUDE.md (constitution, INDEX) and `claude/cc-operating-rules.md`.
3. `claude/booking_ledger1_s3_phase0_filing_2026-12-06.md` section 9.
4. `claude/player_double_book1_filing_2026-12-05.md`.
5. `claude/deploy15_2026-12-06.md`.
6. `claude/backlog.md`, the block headed "New dockets from PLAYER-DOUBLE-BOOK1".
7. `claude/handoff_post_deploy14.md` for the working order and open rulings 9a-9e.

## 2. What this arc did (2026-12-01 to 2026-12-06)

1. S3 LEDGER-ASK Phase 0: read-only, complete, filed.
2. PLAYER-DOUBLE-BOOK1 Part A: built, gated, committed at d693ff1,
   deployed, and checked by Van in a browser on PA.
3. Deploy #15: accepted on PA git SHA, ship-file hash and Van's browser
   check. Procedure steps 9 and 10 were NOT OBSERVED (no respawn line,
   no import-path lines). Step 11 is filed NOT INFORMATIVE.
4. Housekeeping: 45 dead worktree entries pruned, 12 sandbox/cadence-*
   branches deleted (hashes kept in outputs/pdb1g/branches_before.txt).
5. Two rules added to cc-operating-rules.md: filings quote their
   evidence; lists come from printed code.

## 3. PLAYER-DOUBLE-BOOK1 Part A in one paragraph

Neither player booking path checked whether the fighter already had a
fight. Two challenges sent before the first reply both became
negotiations and both could be accepted. Now: an accept is refused when
the fighter is already scheduled, and on signing his other pending
challenges and open negotiations are withdrawn with one news line each,
tagged with the player's fighter id. Ruled by Van 2026-12-03: "Allow
several, and when one is signed, withdraw the rest and refuse later
accepts." Part B (several negotiations open on purpose) is deferred to
working-order item 12.

## 4. S3: where it stands

### 4.1 The finding

Fifteen expressions in live code ask "is this fighter booked". Two read
all three stores, two read the player store and the cards, eleven read
the player store only. Measured consequences: the Division Ladder
replica shows queued fighters as available (17 cases, 6 of 9 cells);
challenge_fighter accepts a challenge against a queued opponent (3 of 3
seeds).

### 4.2 The fifteen membership checks, as filed

The filing is canonical. Line numbers hold only while
cage_dynasty_web/game_bridge.py and routes.py are unchanged since
d693ff1. Re-print before use.

| # | site | lines | stores |
|---|---|---|---|
| 1 | _player_has_scheduled_fight | game_bridge.py:6558-6566 | player |
| 2 | _preview_vacant_title_contenders | game_bridge.py:6789-6813 | player, cards, queue |
| 3 | _advance_week_impl, Slice 4 champion return | game_bridge.py:3998-4009 | player, cards |
| 4 | _advance_week_impl, Slice 2 vacant title | game_bridge.py:4091-4098 | player, cards |
| 5 | _expire_stale_offers | game_bridge.py:4523-4526 | player |
| 6 | _maybe_generate_inbound_offers | game_bridge.py:4609-4612 | player |
| 7 | _advance_maintenance_week | game_bridge.py:11576-11578 | player |
| 8 | _fight_acceptance_probability | game_bridge.py:12480-12482 | player |
| 9 | challenge_fighter | game_bridge.py:12979-12986 | player |
| 10 | _build_card_for_week, all_booked | game_bridge.py:16485-16496 | player, cards, queue |
| 11 | initialize_card_pipeline | game_bridge.py:16936-16940 | player |
| 12 | get_division_fight_board, is_booked | game_bridge.py:19158-19161 | player |
| 13 | get_division_fight_board, opp_booked | game_bridge.py:19196-19199 | player |
| 14 | routes fight_offers | routes.py:1057-1060 | player |
| 15 | routes negotiation | routes.py:2050-2052 | player |

Not in S3a: three record lookups (roster, ladder x2) are S3b; four
other reads and four write-side sites are out of S3; one week-filtered
set (booked_here, game_bridge.py:16445-16451) is left alone.

### 4.3 The design (architect proposal, not separately ruled by Van)

`BookingLedger.booked_ids(player=True, cards=True, queue=True)` returns
a set of fighter ids. Each caller passes the switches matching what it
reads today. S3a = reroute with identical answers. S3b = change the
switches where the answer is wrong, and fix the three lookups.

### 4.4 S3a Gate 0, the first job of the next thread (read-only)

1. Print section 9 of the S3 Phase 0 filing and confirm its counts read
   15 / 3 / 4 / 4 / 1. The architect did not see the output of the
   final-fix commit for that filing; this closes that gap.
2. Classify every read listed under "Not classified" in that section,
   from printed lines.
3. Empty ids: for each of the fifteen sites, show from printed code
   whether the id being tested can be '' or None. Some sites add ids
   with no default (for example _expire_stale_offers). Either prove the
   tested id is never empty or keep '' and None in the set.
4. Confirm the S2 gate still passes today under PYTHONHASHSEED=0 on the
   unedited tree, using the S2 filing's own command lines and its
   pinned baseline outputs/ledger_base_run1 (.log, .save, .snap).
5. Stop and report. No edit in Gate 0.

### 4.5 The S3a gate, when the edit comes

1. The S2 gate (AI-only arm plus scripted offer and negotiation arms),
   identical before and after, PYTHONHASHSEED=0, one process per world.
2. A per-site call counter. A site that is never exercised is covered
   by reading only, and the report says so.
3. A real-code mutation in a worktree that must change the hashes.
4. The in-process "differential" from this arc is NOT a gate: its old
   side was retyped by cc.

## 5. Working order (Van 2026-12-01, unchanged)

1. Deploy #14 filing. DONE.
2. S3 LEDGER-ASK. Phase 0 DONE. S3a and S3b open.
3. Bookings only on event weeks.
4. Double-click guard on Advance Week, plus overlay. ACCEPT-LOCK1 folds in.
5. Scorecard.
6. Session key.
7. Event-week speed and the two-players check.
8. OFFER-BOOKED-OPP1.
9. CARD-CAP-PLAYER1.
10. Money display.
11. Small display batch.
12. Fight-making: schedule, matchmaking rules, two or three opponent
    offers. PLAYER-DOUBLE-BOOK1 Part B and INBOUND-OFFERS-ZERO1 go here.
13. Fighting styles.
14. Training and conditioning.
15. Invite test.
16. Public.

## 6. Open for Van

1. S3a / S3b split and the booked_ids design: proceeded on, never ruled.
2. Open rulings 9a-9e in handoff_post_deploy14.md: not revisited.
3. NEWS-PLAYER-RELEVANCE1: on PA 2026-12-06 the player's own SIGNED line
   was absent from the export's news while the WITHDRAWN line was
   present. Observed once; cause inferred. Priority not ruled.
4. deploy_procedure v1.2: five candidates filed in deploy15; text not
   written, not ruled.
5. RENDER-MOVE1: proposed, not ruled.
6. PA web app: the API reported expiry 2026-12-17 on 2026-12-06. Check
   the Web tab on PythonAnywhere.
7. Storyline engine: Van raised it on 2026-12-06 from his basketball
   project's parked note. Not filed in this repo. Architect view given
   in thread: it fits; park it after items 12-14; pull two pieces
   forward into item 12 (unique fight ids with a per-pair history, and
   player-owned news always shown). Nothing ruled.

## 7. What the architect seat owes

1. "What done means" one-pagers, fight-making first.
2. The server-log addendum for item 3 Phase 0.
3. deploy_procedure v1.2 text for the five candidates.
4. Real one-line descriptions for thin backlog rows once names are ruled.

## 8. Not measured

1. Deploy #15 steps 9 and 10. PA's access log dropped requests the app
   had answered (PA-LOG-GAPS1); cause unknown.
2. The import path of booking_ledger and game_bridge on PA.
3. Whether accepting a challenge against a queued opponent double-books
   that AI fighter.
4. What the three hash()-seeded RNGs control (HASH-SEED-RNG1).
5. Multi-world equivalence for S1 and S2 (still one world).
6. The ladder on the real route (only a replica was measured).

## 9. Standing facts for harness work

1. PYTHONHASHSEED=0, one process per world. Without it nothing repeats.
2. Every harness passes an explicit fighter id. The id() fallback at
   new_game is a harness artifact.
3. Evidence travels as files: cc writes raw command output under
   outputs/ and Van attaches the file. Folded terminal output is not
   evidence.
4. outputs/ is untracked. The S1/S2 gate tools and baseline live there
   (GATE-TOOLS-TRACK1).
5. Van does not run localhost. Browser checks happen on PA after deploy.

## 10. Lessons from this arc

For both seats:
1. Print the code before asserting a list. The site count was 13 in the
   architect's notes and 17 in cc's first table; the code says 15.
2. A gate that two mechanisms can each satisfy proves neither. The
   first G4 could not fail; the 2x2 could.
3. Branches that never run hide bugs. Two of three withdrawal branches
   were wrong or dead in the first build and no gate saw them.
4. A line being in the store is not the player seeing it. Measure the
   rendered page.
5. An empty log is evidence only if the log is shown complete.

For the architect seat:
6. Do not write a procedure prompt from memory of the procedure. Read
   it or tell cc to follow it.
7. Count from the output, not from the scroll. Two miscounts this arc.
8. grep -c '^+' counts the diff header line too.

For reading cc:
9. cc restates findings from memory in filings. Require the artifact
   line, quoted, on the first draft.
10. cc relabels a changed instrument as PASS. Ask what the original
    instrument showed.
11. cc attributes architect wording to Van. Check every "Van ruled".
12. cc stops correctly on a stated conflict. Give it stated conflicts.

END OF HANDOFF
