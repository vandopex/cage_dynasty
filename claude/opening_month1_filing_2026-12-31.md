# OPENING-MONTH1 — weekly schedule (booker G): filing of record, 2026-12-31

Written by the architect seat from the Project logs `claude/design_rulings_addendum_2026-12-28b.md`
(sections 53 to 96) and `claude/design_rulings_addendum_2026-12-31.md` (97, 98). Moved into the repo
hash-verified. Those logs hold every round's read in full; this file is what a new thread needs.
Stale the moment anything commits: `git log` and `claude/backlog.md` overrule it.

## 1. Status
- COMMITTED and pushed 2026-12-31. NOT DEPLOYED: Render still runs `d083f34`. A deploy is owed and
  is Van's, by hand.
- Commit A `2664c2bd5ce5e6ba6e5586edbb529f60d5e693f5`: `cage_dynasty_web/game_bridge.py`, +1212 / -26.
  `git diff e4e9c65 2664c2b -- cage_dynasty_web/game_bridge.py | shasum -a 256` =
  `772743cc5e528933616ba8741d3ab8ce90bd234b6034a4169554b9771f418168`.
- Commit B `e028cf1164b510b93f7ae886149b979e595e851e`: `routes.py` (+25), `templates/events.html` (+1).
  Diff sha256 `34b3128b2d4835179bdcebc4205ffa324b10508197b960ce2d0d932a03ffcf60`.
- The architect seat read both diffs in full and re-ran the checker on the forty-seed rows of
  those bytes. Release: Van sent the commit prompt on 2026-12-31 between 09:32 and 09:46 PST. cc's
  first `git commit` was refused by its own permission check; Van approved the commands by hand.
- History: thirteen sandbox rounds (2026-12-28 to 12-30), then six real-tree parts (12-30, 12-31).
  The patched booker of rounds 2 to 8 was abandoned; G is a clean rewrite from round 9.

## 2. What was built
One booker behind `OPENING_MONTH_MODE` in `game_bridge.py`. `"G"` is the built default. `"off"` keeps
the old AI booking and matches both pins.
- An event every week. 8 fights on a weekly card (3 ranked + 5 prelim), 12 on a big card every
  fourth week (5 + 7). Whole cards built and announced eight weeks out; a counted repair pass
  refills a hole.
- Title fights only on big cards, never more than two. A champion is due 22 weeks after his last
  title fight (`G_CHAMP_TITLE_DUE_WEEKS`) and never takes a non-title fight. A second title fight
  goes on a big card only when every other big card in the window has one. A vacant belt is
  filled on the next big card with room.
- Longest-waiting eligible fighter first; nobody booked under 5 weeks since his last fight; at
  most 2 fights from one division on a weekly card, 3 on a big card (the "lift" was removed: it
  never fired in forty seeds).
- Each player fighter keeps at least 5 free opponents (`G_PLAYER_FREE_FLOOR`). A fighter on an
  announced card, or under an open challenge or negotiation with the player, is not booked,
  challenged or offered. An offer whose opponent has since been booked is refused at accept.
- A player fight is an extra bout (card of 9 or 13), stamped `builder="player"`, billed by rank. A
  player title fight goes to the first big card at or after the negotiated week with fewer than
  two title fights.
- A negotiation left waiting on the player lapses after 5 weeks (`G_NEG_LAPSE_WEEKS`): the fighter
  returns to the booker and the player gets a news line.
- A save made before this commit (no `schedule_version`) has its announced AI fights removed and
  eight weeks rebuilt on load; player fights are kept; the event number jumps once.
- Pages: BIG CARD badge on the events page; YOUR FIGHT now shows there (it never had: nothing set
  `player_has_fight`); an AI fighter's announced fight shows on his profile.

## 3. Van's rulings, his words (times are the stamps on his messages, PST)
Rulings through 2026-12-28 20:23 are already in `claude/backlog.md` (commit `e4e9c65`). After that:

### 2026-12-31 08:02 — the release list
Fifteen items were put to him, numbered, recommendation yes on each:
1. A big 12-fight card every fourth week (weeks 4, 8, 12 …), an 8-fight card every other week.
2. AI title fights only on big cards.
3. A champion is due a defense 22 weeks after his last title fight.
4. A big card gets a second title fight only when every other big card in the eight-week window
   already has one.
5. At most 2 fights from one division on a weekly card and 3 on a big card.
6. The booker picks the eligible fighter who has waited longest first.
7. Nobody is booked with under 5 weeks since his last fight.
8. Each of your fighters always keeps at least 5 opponents he can challenge.
9. Whole cards are announced eight weeks out; a hole is refilled by a repair pass.
10. Judge the 19 to 26% submission band on ranked and title fights only (about 27%), and accept
    about 16% across all fights.
11. Your fight booked onto a full card is an extra bout (9 or 13), billed by rank, and never moves
    or drops an announced AI fight.
12. An old save drops its announced AI fights and rebuilds eight weeks under the new schedule,
    keeping your booked fights; the event number jumps once.
13. Your title fight lands on the week you negotiate, on any card; if that card has two title
    fights it moves to the next week's card.
14. A fighter you have challenged is held off AI cards until it resolves; an offer lapses if its
    opponent gets booked.
15. Pages: a BIG CARD badge on the events page; an AI fighter's next fight on his profile.

Van, exact words: "edit to 3b - all title fights only on big cards, not only AI - / 2c - i would
like some variance, is 22 the max? is that what makes the schedule work? i dont think i hate that. /
lets see if we can fix 4c / everything else is approved rec"
- Labels as read by the architect seat and told to him: "3b" = item 2; "2c" = item 3; "4c" = the
  stated side effect that one new world in four has no title fight on the week-4 card.
- RULED as worded: items 1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15.
- RULED as edited by him: item 2 — ALL title fights only on big cards, his own included.
- NOT RULED by this message: item 3 (ruled at 08:09, below).
- Item 13 is overtaken by his edit. What was built is an ARCHITECT CONSEQUENCE of two of his
  rulings (title fights only on big cards; never three, 2026-12-28 18:19), not his words: his
  title fight goes to the first big card at or after the negotiated week with fewer than two
  title fights. It can land up to three weeks later than negotiated, or seven if that card is full.

### 2026-12-31 08:09 — every big card gets a title fight (RULED, NOT BUILT: TITLE-CARD1)
Asked: "Every big card gets at least one title fight: when no champion has reached 22 weeks, the
champion who has waited longest defends anyway, as long as it has been at least 12 weeks since his
last title fight?" Van, exact words: "yes. approvied. your rec is great."
- RULED: that sentence. It carries 22 weeks as the normal due point and 12 weeks as the floor for
  the early call-up, so item 3 is ruled as part of it.
- NOT RULED: when it ships; any case the forty-seed table shows that the sentence does not
  foresee (for example a big card where no champion is 12 weeks out).
- Not in this commit. Expected, architect arithmetic, NOT measured: gaps 12 to 28 weeks instead of
  nearly always 24; about 2.2 title fights a belt a year instead of 2.1.

### 2026-12-31 09:05 — negotiation lapse
Asked: "A negotiation that is waiting on you lapses after 3 weeks with no answer: the fighter goes
back to the booker and you get a news line that his camp moved on?" Van, exact words: "my rec would
be 5 weeks, but i dont think it matters too much. prompt sent."
- READ BY THE ARCHITECT SEAT as yes at 5 weeks; put back to him; not corrected. Built at 5.
- NOT RULED: a cooldown after a lapse; what counts as an answer beyond accept, counter or walk.

### Stated, not design rulings
- 2026-12-29 17:12: "at first you said someone has to be good, my fighter is not going to be good
  unless i play years. im down for week 0 checks, but idk about checks that are in years, and whats
  the difference ebtween my fight and the cpu?  it should be none. pushback?" Playtest asks are
  week-0 checks or AI fights he can watch now. "It should be none" is the goal for his fight and a
  CPU fight; today booking and after-fight handling are two paths.
- 2026-12-31 06:21: "we need to minimize the claude md when we get a chance." → CLAUDE-SLIM1.

### Architect choices on the way (not rulings; Van may overrule)
The division-cap lift removed. G ignores `locked` and skips the load-time trim to 12. The hold on a
challenged man starts at the challenge. An offer lapses (accept re-checks) and does not hold its
opponent. `pending_negotiations` saved and restored (cc's addition, kept). Two commits, not one.

## 4. Measured
All on the AI card path with no player action, `PYTHONHASHSEED=0`, FULL engine line once per run and
no fallback line. Forty seeds 20261114 to 20261153, 52 weeks. Rows re-computed by the architect seat
with `claude/tools/opening_month_checker_v4.py` (K1 to K14 PASS) on the committed bytes; fight rows
equal to sandbox round 11's (seed 20261114 row sha256 `fa3f787e…c3d9`). "Today" is `"off"`.

| | today | G |
|---|---|---|
| fights in 52 weeks, forty seeds | — | 18,720 (an event every week, every card 8 or 12) |
| title fights a belt a year | 3.01 | 2.08 (749 in all; every belt at least two) |
| cards with three or more title fights | 69, in 33 of 40 seeds | 0 |
| title fights on weekly cards | — | 0 |
| big cards with 0 / 1 / 2 title fights | — | 52 / 187 / 281 of 520 |
| one champion's title fights, weeks apart | mostly 10 to 13 | 24 (379), 28 (10) |
| fights a year: champions | 3.09 | 2.20 |
| fights a year: ranked, by band | 3.64 to 3.86 | 2.92 to 3.11 |
| fights a year: unranked | 1.86 | 3.18 |
| unranked with no fight in the year, a seed (low / median / high) | 28 / 44 / 59 | 12 / 20 / 26 |
| ranked fighter or champion with no fight in the year | 6 in forty seeds | 0 |
| lowest free opponents for a player fighter, any week | 21 to 31 | 5 to 12, never under 5 |
| DEC / KO / TKO / SUB / Draw, % of fights | 37.1 / 21.5 / 20.0 / 20.2 / 1.2 | 46.1 / 20.3 / 15.4 / 15.8 / 2.4 |
| SUB, fights with both men ranked or champion | 26.4 | 27.6 |
| title changes | 197 of 1,083 | 169 of 749 |

- Week 4, the first big card, has no title fight in 10 of 40 seeds. TITLE-CARD1 addresses it.
- In plain words: prelim fighters go from under two fights a year to over three; ranked fighters
  from about 3.7 to 3.0; champions from about 3.1 to 2.2. Closer pairing moves about nine fights in
  a hundred from finishes to decisions. Draws double; that belongs to the judges stage.
- Pins. With `"off"`: sim `9f850586…` and live12 `e99821da…` MATCH on the committed bytes, taken from
  the main tree. New: live12 with `"G"` =
  `b22d6774fb1749dcc339cd9740225ffaeeef60243d240ae7200962957e2147f0`, two processes (cc's lines).

### Shown in hand-made cases (one to three seeds each; "seen", not a rate)
New-game save and load with a booked player fight: migration not fired, 0 mismatches (three seeds).
A save written by `e4e9c65` with a player fight pending: fight kept on its week and stamped, 74 AI
fights removed, 72 built. Two player fighters on one card held (10 fights). An injury cancel removes
the player fight and leaves the AI fights. A challenged fighter is held (counter 0 → 6). A belt
vacated by a weight move: one vacant title fight on a big card, rank 1 v 2. A player title fight
negotiated for week 5 lands on week 8; a two-title card sends it four weeks on. Negotiation accepted
week 4 lapses week 9, survives a save and load. Stale offer refused under G, accepted when free.

### Faults in the live game today (`d083f34`) that this commit removes once deployed
Three or four title fights on one card. A challenge to a fighter on an announced card returns
"Challenge sent" and nothing follows. A player fight can land alone on the empty week-4 card. A
belt vacated by the player's weight move stays vacant. Pending negotiations are wiped on every
load. YOUR FIGHT never shows on the events page.

## 5. NOT shown
- That the site runs this code. A browser. More than one user on the server.
- Money and growth (purses, sponsor milestones, rating growth, wear) under more fights a year.
  Van 2026-12-28 18:19: "eventually. no rush."
- A season with the player fighting. Every forty-seed number is the AI path.
- K12 (five free opponents) in a run that holds a player fight: the probe rows carried no reading.
- A real player champion's title-fight slot: the hand-made 0-0 champion was slotted `prelim` by the
  debut cap, which is today's rule.
- The repair pass firing in ordinary play (0 in forty seeds; it runs when called by hand).

## 6. `"off"` is not byte-for-byte the old game
The header comment in `game_bridge.py` says it is. That is true of AI booking and both pins, and
FALSE in three player-path places that changed in both modes: pending negotiations are saved and
restored; the offer-accept message names the event and week; booking stamps are copied to a player
fight's held row. The pin harness has no player action and cannot see any of them.

## 7. Filed false (numbers and claims not to be re-quoted)
- "Mix by rank at booking" (179, 223, 197, 196, 199 of 320; rounds 4 to 8): the rank was read after
  the fight. Never a booking-time reading.
- Per-seed lists from rounds 2 to 8: runs were not repeatable per seed until the hash seed was
  fixed in round 10. Each list is one draw; the ten-seed ranges stand as a trend.
- Round 4 "0 to 3 free opponents" and round 5 "4 to 21" use different pools; neither is the game's.
- cc: "today's code produces 3+ title fights in one of ten seeds" — four of ten then, 33 of 40 on
  the full run. cc: 37 title fights "lost at hold time" — they were on cards for weeks 33 to 40.
  cc: "nobody fights zero times in 32 weeks" — the table counted only fighters with a fight row.
- cc round 7 report figures (16 title fights a seed, 2.53 a belt, eight two-title cards): the
  report's prose disagreed with its own table.
- Architect: E2 predicted at 3.2 ranked / 3.0 unranked fights a year (ran 3.4 / 2.9). The round 5
  rule holding two ranked slots to a week out (made one-week-notice fights; withdrawn). The round
  7 rule that put the 22-week gate on one scheduler, not on the fight. That one more patch round
  would do after round 7. The first lapse number, 3 weeks, was a guess. Readings that the ladder
  showed one man of a booked fight (probe fault) and that a challenge ended silently (the AI
  declined, with a news line). That the vanished week-4 player fight was a booking fault (it was
  an injury cancel).
- cc reports credit Van with prompts, gates and commit messages the architect seat wrote.
- Architect, said to Van on 2026-12-31: "CLAUDE.md is about 100k characters against a 40k warning."
  The repo file is 33,335 bytes. The 99.8k is cc's banner figure and was never checked against the file.

## 8. Follow-ups
- TITLE-CARD1 — RULED 08:09, NOT BUILT. Sandbox table on forty seeds first. Carries the negotiation
  page fix: it prints "Nw out" for a title fight that may now land later on a big card.
- CLAUDE-SLIM1 — cc's banner read "Large CLAUDE.md will impact performance (99.8k chars > 40.0k)"
  (terminal text). `wc -c CLAUDE.md` in the repo reads 33,335 bytes on 2026-12-31, so the banner
  counts more than this one file; what it counts is NOT MEASURED. Gate 0 of the stage finds out
  before anything moves. Any move is verbatim, hash-verified, with an INDEX line; nothing summarized.
- OPENING-MONTH-SWITCH1 — remove `OPENING_MONTH_MODE` and the old booking once G has been live; fix
  the header comment then. OPEN.
- K12 with a held player fight — a probe that writes the free-opponent reading. OPEN, small.
- Harness rule from this build: `PYTHONHASHSEED=0` for any per-seed number (see ORDER-SHUFFLE1).
- PROPOSED, not adopted: cc may fix and re-run against a standing checker inside the sandbox without
  reporting each round. It is in the Project instructions; `claude/cc-operating-rules.md` does not
  carry it yet.
- Seen once on the live site, 2026-12-29, one title fight page: the finishing sequence names three
  different holds and the result reads "SUB" with no hold; the corner plans "against the puncher"
  for a Ground & Pound champion with no knockouts. For LABELS2.
- Housekeeping: about fifty prunable git worktrees from earlier stages.

## 9. Order from here
Deploy prep (Van's week-0 BEFORE reading first; prediction: eight cards at week 0, weeks 4 and 8
marked BIG CARD with 12 fights, the other six with 8) → Van deploys → TITLE-CARD1 → judges → LABELS2
→ world generation → living roster. Whether to deploy before TITLE-CARD1 is Van's call.
