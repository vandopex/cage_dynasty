# Handoff: post deploy #14 (written 2026-12-01 Pacific)

This document does not state a HEAD. Run `git log --oneline -8` and
`git status --porcelain -- claude/ CLAUDE.md` first and trust those.

Tags used below: MEASURED, READ, INFERRED, STATED (Van said it).

## 1. Anchors that do not move when this file is committed

a. Last code commit: `ad297f6` (BOOKING-LEDGER1 S2).
b. On PythonAnywhere (PA): `8639f6f`, deploy #14, proven by SHA match,
   ship-file hashes through the Files API, respawn inside the reload
   window. Filing: `claude/deploy14_2026-11-30.md`.
c. Docs commits made after the deploy, local and NOT pushed when this
   was written: `a3c8c5c` (playtest notes), `23aa117` (deploy #14
   filing). Whether they have been pushed since: check
   `git status -sb`. PA does not need them.
d. `outputs/` holds well over a thousand untracked files (MEASURED,
   status listing 2026-12-01). Every `git add` names its paths.

## 2. Reading order for the next thread

a. `CLAUDE.md` (constitution and index).
b. `claude/cc-operating-rules.md`.
c. `claude/backlog.md`.
d. `claude/deploy14_2026-11-30.md`.
e. `claude/playtest_notes_2026-11-30.md`.
f. `claude/booking_ledger1_s2_filing_2026-11-30.md`.
g. This file.

## 3. Where the work stands

a. BOOKING-LEDGER1: S1 (AI booking writes) and S2 (player and remaining
   writes) are on PA. All three booking stores are written only through
   `BookingLedger`. S3 LEDGER-ASK (reads) and S4 LEDGER-PAGES remain.
b. Deploy #14 browser check PASS: new game to week 24, a ladder
   challenge fight at week 16, save and load, an incoming offer accepted
   one advance after the load, a fight at week 24, no error page.
c. Playtest notes filed with eighteen observations and seventeen
   proposed backlog row names. None of the names is ruled.

## 4. Next step

S3 LEDGER-ASK, starting with a read-only Phase 0. No edits in Phase 0.

a. Question for Phase 0: every place that READS the three booking
   stores, and which of them ask the ledger versus reading a store
   directly.
b. First test case: the Division Ladder shows opponents as available
   who are already booked (playtest notes; OFFER-BOOKED-OPP1 in the
   backlog is the same family).
c. Gate shape: behavior should not change, so a mechanical-equivalence
   gate, expectations derived from the pre-state before any edit.
d. Known limit carried from S1 and S2: equivalence was shown on one
   world. Do not write it up as more.

## 5. Working order (Van 2026-12-01: "keep the order as is")

Van will not go public until fight-making, training and conditioning,
and fighting styles work. He accepts an invite-test stage between
private and public. He wants the step in hand finished before the
order changes.

1. Deploy #14 filing and playtest notes. DONE.
2. S3 LEDGER-ASK.
3. Bookings only on event weeks (includes: no title fight on a
   no-event week). Van: "lets go with your rec" - count first, then the
   rule, after S3. Re-ask after S3 whether the rule is still right.
4. Double-click guard on Advance Week, and a "simulating week" overlay.
5. Scorecard (split decision shows two judges for the listed loser).
6. Session key setting (server log warns SECRET_KEY is unset).
7. Event-week speed and the two-players check. Now a public blocker,
   see section 7.
8. OFFER-BOOKED-OPP1.
9. CARD-CAP-PLAYER1.
10. Money display.
11. Small display batch.
12. Fight-making (schedule, matchmaking rules, two or three opponent
    offers).
13. Fighting styles and types (commentary position mix-ups fold in).
14. Training and conditioning.
15. Invite test with three to five people.
16. Public.

After public: contract page (CONTRACT-PAGE1), title tournament, big
cards, S4 and remaining plumbing.

## 6. What the architect seat owes

a. A one-page "what done means" for each of the three systems before
   any of them is built. Fight-making first.
b. A short addendum with the server-log totals from the browser check,
   to be filed with the Phase 0 of item 3. Figures (MEASURED, one
   session, `pa_server_deploy14.log`):
   - 8 off-week lines (weeks 3, 6, 9, 12, 15, 18, 21, 24); 93 fights
     built and discarded against 172 run.
   - 328 LEAD-TIME OVERFLOW lines, 21 DISPLACED, 237 HANDOFF, 589 QUEUE.
   - Week 4 had no event and no off-week line. Cage Dynasty 63 never
     ran. Cause not measured.
   - Both player fights logged `[GAMEPLAN WIRE] f1=None aggr=0 range=0`
     and `fatigue=0 -> stamina=100`.
c. deploy_procedure v1.2 candidates, to be written into the procedure
   when its turn comes: paste transport (Van ruling 2026-11-24), where
   the template sweep runs, a second error-log read after the browser
   check.
d. Thin backlog rows from the playtest notes commit ("Growth; see
   filing", "Labels; see filing", the three coach rows) get real
   one-line descriptions when Van rules on the names. Fix forward, no
   separate commit now.

## 7. RENDER-MOVE1 (name proposed, not ruled)

a. STATED by Van 2026-12-01: he wants to move hosting to Render, on a
   paid instance, as the public home. His reasons: a proper address,
   no monthly refresh, and releasing as a website rather than through
   app stores.
b. Proposed slot: after item 3, before item 7. Speed numbers taken on
   PA do not carry over, and the session key is host configuration.
   Not ruled.
c. Facts from Render's own pages, read 2026-12-01: free services sleep
   after 15 minutes idle and lose their files on restart; keeping files
   needs a persistent disk, paid plans only; a disk means one instance
   and a few seconds down on each deploy. The entry price of about $7 a
   month comes from a third-party page and is not confirmed.
d. Not measured: where the game writes saves (INFERRED: server disk);
   whether Render's entry instance is faster or slower than PA.
e. Shape of the move: read-only inventory of everything the game
   writes and every setting PA supplies; a trial alongside PA with the
   same browser check and a timing table; the deploy procedure rewritten
   for Render with proof-not-narration kept; cutover on Van's release
   with PA as fallback for one full proven deploy.
f. Why item 7 became a blocker: the game simulates on the server, 8 to
   40 seconds per event week on one worker (MEASURED on PA). Whether a
   second player waits behind the first is not measured, and the answer
   sizes the Render instance.

## 8. Open questions (none of these is settled)

a. Split-decision scorecard: is the display wrong or the winner?
b. `f1=None` on the gameplan line in both player fights. Test: Van
   picks a clearly non-balanced plan in his next fight; read the
   `[GAMEPLAN WIRE]` line.
c. Condition percent on screen against `fatigue=0` in the engine log.
d. About $10,000 leaves the balance around fight camp with no line
   item. An earlier architect guess that $80,000 was a cap was wrong.
e. Week 4 blank and Cage Dynasty 63 missing.
f. Whether the offer after the load was caused by the load. One advance
   sat between them (MEASURED); cause not probed.
g. Which copy of `booking_ledger` the server imports. One copy exists
   on PA (MEASURED); the import path itself is not measured.

## 9. Open rulings for Van

a. The seventeen proposed row names in the playtest notes.
b. Which part of the contract screen he wanted noted.
c. Whether money having no stakes blocks going public.
d. RENDER-MOVE1 name and slot.
e. Whether to push `a3c8c5c`, `23aa117` and this handoff's commit.

## 10. Lessons from this thread, for the architect seat

a. Three architect errors are on file in the deploy #14 filing: an
   expected file count measured against the wrong base; a browser-check
   line written from memory that the access log contradicted; a deploy
   prompt that lacked the game_bridge copy check.
b. Telling cc to stage two commits' edits in one working tree mixed two
   index lines in CLAUDE.md. The repair was a split plus a patch-hash
   equivalence check. Next time: one commit's edits at a time.
c. Instructing "see filing" for backlog rows produced rows that say
   nothing alone.
d. What worked: rebuilding cc's edited filing from the reviewed draft
   plus cc's diff, matching cc's hash, then pre-registering the final
   hash before cc committed. A shown diff is only complete if the
   rebuild matches.

## 11. Lessons for reading cc

a. cc's commit counts were wrong three times in one deploy and right
   only once measured with `git log A..B`.
b. cc typed a diff instead of generating it. Ask for the command and
   its raw output.
c. cc labelled a commit time as a push time.
d. cc continued past a stated stop condition at the pull. The outcome
   was correct; the stop rule was not followed.
e. cc also caught its own error unprompted (where deploy #13 ran the
   template sweep) and reported a borderline stop condition instead of
   deciding it. That is the process working.

END OF HANDOFF handoff_post_deploy14
