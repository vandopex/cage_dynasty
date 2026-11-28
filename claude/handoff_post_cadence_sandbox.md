# Handoff: after the cadence sandbox (written 2026-11-27)

For the next architect thread. Read this, then read git log and
claude/backlog.md before acting. This file is history the moment it is
committed; if it disagrees with the repo, the repo wins.

## 1. Where things stand

1. Last code commit and deployed SHA: 2b4356232b511752a2d5720e0a304a4d93667c7a.
   Everything after it is docs. Read git log for the tip; do not take a HEAD
   from this file.
2. Nothing from the cadence work shipped. All of it is in sandbox branches
   (sandbox/cadence-B through -K) and untracked files under outputs/.
3. The full record is claude/cadence_sandbox_filing_2026-11-27.md. It holds
   the numbers, the code reads, the defects found in the shipped game, Van's
   rulings, and the false-as-written list.
4. Local docs commits may be unpushed. Pushing waits on Van's word.

## 2. What Van has decided

1. No off week. Weekly cards of 8, a big card of 12 every 5 weeks, big cards
   with their own names and numbering.
2. Standing rule for every fix: copy realism, stay flexible, judge on
   evenness and not on exact dates.
3. A missed title fight takes the next available title shot.
4. Matchmaking and schedule are designed together.
5. HYBRID SYSTEM: the matchmaker proposes, the fighter answers, and AI
   fighters get the same options as the player. He wants it smart.
6. He accepted the architect's order of work (section 3 below).

Six architect defaults stand until he changes them; they are listed in
section 2 of the filing. Ask him to rule on them early.

## 3. The order of work

Rebuild from the shipped game. One piece per release, each with its own
before-and-after measurement.

1. A single booking ledger (no behavior change, prove equivalence).
2. Schedule: no off week, 8 and 12, big card every 5 weeks.
3. Rest by rank.
4. The title scheduler.
5. Rematch and matchmaking rules.
6. The proposal step, then the hybrid.

Separate read-only diagnoses: roster supply, the rematch gate order, the
week-4 dead slot.

The first job of the next thread is step 1: a read-only Gate 0 that lists
every site that books, removes, or asks about a booked fight, with file and
line, before any design of the ledger.

## 4. Lessons to carry

1. Do not stack changes in one candidate. J and K each carried five or six and
   could not be debugged. One change, one measurement.
2. Keep the 40-week pre-check before any long run. It caught every bad build
   in under an hour.
3. The harness needs PYTHONHASHSEED=0 or runs are not comparable.
4. The harness player never fights. Anything about the player's experience is
   unmeasured until that changes.
5. cc's prose summaries of code were wrong often. Require the lines printed
   with sed and reason only from them. Require evidence files to be command
   output, not typed text.
6. When cc is told to stop on a design question, check that it stopped. In the
   last round it patched instead.
7. A check that passes on missing data is not a check. Several analyzer rows
   printed 0 or PASS for "not recorded".
8. Before saying a rule over-demands or a slot is full, do the arithmetic:
   nine divisions, two title slots every five weeks, 22.5 weeks per division.

## 5. Open items outside the cadence work

1. The 2026-11-26 scheduler filing (claude/sched_diag_2026-11-26.md): never
   confirmed as written or committed. Check whether the file exists. Its
   findings are folded into section 3 of the cadence filing.
2. Design draft document, section 9b update.
3. Ground-game sandbox measurement (needs a player-fight arm).
4. Styles design conversation; SUB-FINISH-TAP-WORDING1; GAMEPLAN-SUB-FLOOR1;
   STYLE-MOD-REMOVE1; PAIRED-HARNESS1 into the repo; Sambo.
5. Name-pool review (NAME-POOL-REVIEW1).
6. Stale /tmp worktrees: prune only on Van's word. Do not delete the
   sandbox/cadence-* branches.

END OF HANDOFF handoff_post_cadence_sandbox
