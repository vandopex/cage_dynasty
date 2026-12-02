# Playtest notes 2026-11-30 (deploy #14 browser check)

Written by the architect seat from Van's pastes and PA logs. All dates
Pacific unless marked UTC. Build on PA: 8639f6f. One fresh save created in
this session, one player fighter, played from new game to week 24; pages
were pasted from week 9 on. ONE world: every pattern below is a trend to
check, not a rule.

Version 2 of this file. Version 1 (sha256 c1e955f9...0b207a) was written
before the PA logs were read and is superseded; it was never committed.

Sources: Van's page pastes and screenshots in the architect thread; two
exports he made (cage_dynasty_week16.json, cage_dynasty_week24.json), NOT
in the repo; and outputs/deploy14_post.txt section 1f plus
pa_access_deploy14.log (PA access log and server.log, read by cc through
the Files API). Log lines quoted here have emoji and long dashes replaced
with ASCII. Nothing here was read from code.

Tags: MEASURED = visible in a paste or export. INFERRED = architect's
reading. STATED = Van said it.

---

## 1. Observations

### 1.1 Fights booked onto weeks with no event, then never run

MEASURED. Events in the two exports: Cage Dynasty 67 wk 10, 68 wk 11,
69 wk 13, 70 wk 14, 71 wk 16, 73 wk 19, 74 wk 20, 75 wk 22, 76 wk 23.
No event at weeks 12, 15, 18, 21. (72 is not in either export.)

MEASURED. Ladder pages label bookings on those no-event weeks with the
previous event's number:
- wk 9 Featherweight ladder: "Cage Dynasty 70 (Wk 15)" for Eduardo Diaz vs
  Min Soo Kang and for Carlos Machado vs Jacob Thompson; "Cage Dynasty 68
  (Wk 12)" for Joshua Robinson vs Thomas Evans.
- wk 20 ladders: "Cage Dynasty 74 (Wk 21)" (Featherweight x3, Heavyweight,
  Light Heavyweight x2, Middleweight x2), "Cage Dynasty 76 (Wk 24)",
  "Cage Dynasty 78 (Wk 27)".

MEASURED. Diaz vs Kang did not happen at week 15: Cage Dynasty 70 (wk 14)
results do not list it; Diaz is 5-1 at wk 9, wk 16, wk 20 and wk 24; Kang is
4-1 at wk 9, wk 16 and wk 20. At wk 20 the same pair is booked again for
"Cage Dynasty 76 (Wk 24)". Both show as unavailable throughout.

MEASURED. Week 24. The wk 21 dashboard shows "Cage Dynasty 76, 3w away"
with 12 fights, including Pedro Ribeiro (C) vs Dmitri Makhachev (#4) at
Light Heavyweight, Eduardo Diaz vs Min Soo Kang, Carter Hill vs Andrei
Kovalev, and the player fight. The wk 24 export lists TWO events named
"Cage Dynasty 76": week 23 with 12 fights (none of the above) and week 24
with exactly one fight, the player's. At wk 24 Ribeiro is still 4-0, Diaz
still 5-1, Carter Hill still 7-3 (same as wk 16).

MEASURED (server.log, week 6 of this save, 2026-12-01 01:41:57 UTC):
"[OFF WEEK] Week 6 - no Cage Dynasty event this week (pre-built card of 12
fights discarded; training and other weekly systems still run)".
The game builds a 12-fight card for a no-event week and then discards it.

MEASURED (server.log, weeks 5 to 7). The card listing prints two cards
under one number: "Cage Dynasty 68 (Wk 11)" and "Cage Dynasty 68 (Wk 12)".
Week 12 is a no-event week. At week 7 its card held 12 fights.

NOT MEASURED: the server.log lines for weeks 12, 15, 21 and 24 themselves
(only weeks 5-7 and 19 were pulled); whether Machado vs Thompson and
Robinson vs T. Evans ran; whether the build before S1 printed the same
line on PA. Filed row OFF-WEEK-DISCARD1 describes the class.

INFERRED. Part of "nearly everyone is unavailable" on the ladder is
bookings that will not happen. Featherweight wk 20: about half the listed
bookings sit on weeks 21 and 24.

### 1.1b Title fights placed on no-event weeks

MEASURED (server.log, weeks 5 to 7). The "Cage Dynasty 68 (Wk 12)" card
listed four title fights: Pedro Ribeiro (C) vs Dmitri Makhachev, Alejandro
Martinez (C) vs Juan Quiambao, Joseph Quinn (C) vs Andrei Nogueira, Jacob
Morris (C) vs Justin Brown. No event ran at week 12 (exports).

MEASURED (exports). What happened to those four afterwards:
- Light Heavyweight: Ribeiro is 4-0 at wk 16 and still 4-0 at wk 24. The
  wk 19 card listing and the wk 21 dashboard show Ribeiro vs Makhachev
  again, on "Cage Dynasty 76 (Wk 24)", another no-event week. It did not
  run. The champion has no fight in 24 weeks.
- Lightweight: Quiambao def. Martinez at Cage Dynasty 75, week 22.
- Bantamweight: Quinn def. Nogueira at Cage Dynasty 75, week 22.
- Middleweight: Morris 7-0 at wk 16; def. Vitor Cardoso at Cage Dynasty 76,
  week 23. Morris vs Brown is in no exported result.
Van's 2026-11-27 leaning (a missed title fight goes to the next available
slot) is not what the game does today.

### 1.1c Booking queue re-queues and drops the same pairs

MEASURED (server.log, weeks 5, 6, 7, 19). Each weekly pass prints many
"[LEAD-TIME OVERFLOW] A vs B dropped (Cage Dynasty N locked)" or "(... at
capacity)" lines: about 21 in the week-5 pass, 12 in week 6, 18 in week 7,
14 in week 19 (architect's hand count from the pulled windows; cc to
recount). The same pairs recur across passes: Sofiane Benlahfid vs Harry
Williams and Kamaru Adesanya vs Jung Woo Byun are dropped in each of weeks
5, 6 and 7; Chen Jingliang vs Khamzat Nikolaev is queued in week 5, dropped
in weeks 6 and 7, and queued again in week 7.
"[LEAD-TIME QUEUE]" lines carry offsets such as "(-3w)" and "(-1w)" next
to events that the following pass reports as locked.
NOT MEASURED: what the negative offset means; how much of the week's run
time this takes.

### 1.2 Split-decision scorecard contradicts the result

MEASURED. Week 24, Erik Evans vs Jordan Edwards. Result line: Jordan
Edwards defeats Erik Evans, SPLIT DEC. Scorecard (Evans left, Edwards
right): Judge 1 28-30 Edwards; Judge 2 29-28 Evans; Judge 3 29-28 Evans.
Two judges for the listed loser. Round summaries: R1 clearly Edwards,
R2 clearly Evans, R3 edged Edwards.

INFERRED. Score columns may be swapped on screen. Either the display or
the winner is wrong. Not measured which.

### 1.3 Export prints a draw with blank names

MEASURED. wk 24 export, Cage Dynasty 76 week 23: `" def.  (Draw R3)"`.

### 1.4 Player fight ran alone on a no-event week, with a duplicate name

MEASURED. See 1.1. The week-24 one-fight event is named "Cage Dynasty 76",
same as week 23's. Its commentary opens "Kicking off the night with an
early prelim."

### 1.5 Money that does not add up on screen

MEASURED. Weekly Cost shown: -$125.
- wk 10 balance $29,750. wk 16 balance $80,000 with "+$62,400 earned in
  purses this week" ($12,400 purse + $50,000 Fight of the Night).
  29,750 - 6x125 + 62,400 = 91,400. Shown 80,000. Gap $11,400.
- wk 16 $80,000 to wk 21 $69,875. Five weeks of $125 = $625. Gap $9,500.
- wk 24 balance $81,337 (second purse amount not captured).
NOT MEASURED: what the two gaps are. No line item shown. Not a cap
(balance exceeds 80,000 at wk 24). Both gaps fall around fight-camp time.

MEASURED. After one debut loss the camp shows 640 weeks of runway.
Fight of the Night ($50,000 each) went to an early-prelim bout whose
round summary reads "clearly won by Chen Jingliang".

### 1.6 Card size

MEASURED. Cage Dynasty 71 (wk 16) ran 13 fights; 67, 68, 69, 70, 73, 74,
75 and 76 (wk 23) ran 12. The 13th on 71 is the player fight.
Matches filed row CARD-CAP-PLAYER1.

### 1.7 Fight commentary

MEASURED, two fights of two:
- Position and actor mix-ups. Fight 1 R1: "Erik Evans punishes Chen
  Jingliang from behind" / "Erik Evans maintains position excellently"
  then "Short shots connect from Chen Jingliang with the back taken".
  Fight 2 R1: "Short shots connect from Erik Evans with the back taken",
  "Erik Evans punishes Jordan Edwards from behind", "Erik Evans protects
  the head well despite the bad position" in one sequence, in a round
  summarised as controlled by Edwards. Fight 2 R2: "Jordan Edwards is in
  Erik Evans's full guard" while Evans lands "from inside the guard".
- Fight 1 R2: "Big escape from Chen Jingliang - that Von Flue Choke was a
  problem!" (Chen was the attacker).
- Fight 1 R2: about ten "secures / locks up / has ... locked in" lines for
  Chen across four holds before the finish.
- "Championship-level fighting here!" in an early prelim between two
  unranked fighters.
- "a Armbar", "a Arm Triangle", "a Americana" (filed:
  FIGHT-COMMENTARY-ARTICLE1).
- Fight 2 corner between R2 and R3: "You're in shape. Outwork him." Fighter
  condition was 48 that week.

### 1.8 Coach and fighter page

MEASURED.
- Fight camp coach quote: "their bjj specialist will exploit your
  submissions (62). Your guard work is at 62". Same screen: Submissions 65,
  Guard 62.
- wk 10: condition 40%, coach's corner tag "Tired", recommended camp
  intensity Moderate. wk 21: condition 28%, tag "Fatigued", assignment line
  still "Moderate - Fight Camp", quote "A tired fighter makes emotional
  decisions."
- Fighter page: trait "Cardio Machine - Could go five rounds at championship
  pace" beside weakness "Cardio (58)".
- Fighter page: weakness "Wrestling (62)"; no stat named Wrestling is shown.
- Fighter page: reach prints as `72""`.
- Contract block: mood "Content" at 0-1 and at 0-2; no reason shown.
- Export: career_phase is "" for every fighter.

### 1.9 Labels

MEASURED.
- Week recap abbreviates Light Heavyweight as "Lig", same as Lightweight.
- Player fight row in the recap has no division label.
- Dashboard training log: "takedown +1.02"; recap for the same week:
  "Takedown Defense +1.0". TD Defense rose 64 to 66; Takedowns stayed 59.
- Fighter records print "3-3" on the offer page and "3-3-0" elsewhere.
- wk 20 ladder: "Injured - 1w out - Severe concussion".

### 1.10 Watch page shows the fight length before it starts

STATED + MEASURED. Before pressing Watch Live, three round boxes are
visible; the page text already holds all three rounds. A three-round
layout tells the player there is no finish.

### 1.11 Growth

MEASURED. One fighter, coach rated 79.
- Overall: 62 at signing, 65 at wk 9, 66 at wk 16, 67 at wk 20 and wk 24.
  Ceiling shown 86.
- wk 10 to wk 16 (six camp weeks, focus Guard): Guard 62 to 69,
  Submissions 65 to 70, Top Control 60 to 63.
- Camp weeks 18-19, focus Top Control, Moderate: top control +2.04 per week.
STATED. Van asked: "is overall climbing too fast?" No ruling.

### 1.12 Error log during the session: the browser stopped waiting

MEASURED (deploy14_post.txt 1b, 1f). Three `OSError: write error` lines at
2026-12-01 01:41:57, 01:42:31, 01:57:45 UTC. Each matches a
POST /advance-week with status 499 in the access log and a server.log line
"SIGPIPE: writing to a closed pipe/socket/fd (probably the client
disconnected) on request /advance-week". Same message as three pre-deploy
error-log lines. Nothing in them names booking code.

### 1.12b A second click on Advance Week advances a second week

MEASURED (access log + server.log). Twice in the session a second
POST /advance-week arrived while the first was still running:
- 01:41:44 UTC: first POST, status 499 after 0.8 s; second POST returns
  302 at 01:41:57 after 12.6 s. server.log in that span shows week 5
  processed (Cage Dynasty 64 results, "Game saved to slot 'autosave'
  (Week 5)") and then week 6 processed (the OFF WEEK line).
- 01:57:33 UTC: first POST, status 499 after 28.4 s; second POST returns
  302 at 01:58:08 after 35.6 s. server.log shows week 19 (Cage Dynasty 73)
  processed at 01:57:45.
Both weeks ran on the server; the player saw only the second recap.
The third 499 (01:42:27, after 20.7 s) was followed by GET /, which waited
4.0 s for the same advance to finish.
INFERRED. With no sign that the week is running, the player clicks again.
NOT MEASURED: what happens when the first of two clicks lands on the
player's own fight week.

### 1.13 Offers

STATED. "I tried to test the fight offer, but it never came"; then "I
saved after the first fight. Loaded it right back. Offer came about a week
or two after." First fight came from a ladder challenge at wk 9.
MEASURED (access log). Save 01:51:09 UTC at week 16; load 01:53:34; one
advance at 01:56:43; offer id inbound_..._17_... accepted at 01:56:53.
The offer was there after ONE advance following the load.
NOT MEASURED: whether any offer was generated in weeks 1 to 9 before the
challenge (the offers page was not opened then); whether the load had any
effect. Nothing here points at the load.

### 1.14 Speed: event weeks are slow, no-event weeks are instant

STATED. "Some loads are quick. Some are so much slower." Save and export
are fast ("amazing").
MEASURED (access log, response time of each POST /advance-week, in order;
week numbers are the architect's mapping, anchored by the week-5 autosave
line, the week-6 OFF WEEK line, negotiation id suffix 10, offer id 17, and
the fight-night redirects at weeks 16 and 24):
  wk 1 17.1 s   wk 2 8.4 s    wk 3 0.02 s   wk 4 0.03 s
  wk 5 about 13 s (double click)            wk 6 no event, under 1 s
  wk 7 about 25 s  wk 8 27.7 s   wk 9 no event 0.02 s
  wk 10 28.0 s  wk 11 31.7 s  wk 12 no event 0.06 s
  wk 13 14.1 s  wk 14 13.5 s  wk 15 no event 0.9 s
  wk 16 34.6 s  wk 17 20.7 s  wk 18 no event 0.1 s
  wk 19 about 40 s, wk 20 about 23 s (double click)  wk 21 no event 0.09 s
  wk 22 10.3 s  wk 23 27.0 s  wk 24 no event 1.0 s (player fight only)
Weeks 5, 7, 19 and 20 are server-side times worked out from start and
finish stamps, because the browser had stopped waiting.
Event weeks: 8 to about 40 s. No-event weeks: about 1 s or less. Weeks 3
and 4 were also instant; why is NOT MEASURED.
Other measured times: new game 14.3 s; save 0.7 to 0.8 s; load 0.2 s;
export under 0.1 s.
INFERRED. If no-event weeks are removed (Van's 2026-11-26 leaning), every
week costs 8 to about 40 s on PA unless the event week itself gets faster.
NOT MEASURED: which part of an event week takes the time.

### 1.15 Worked as intended

STATED. Pressing Advance Week from the recap with a fight pending took him
to the fight instead of simming it. "Perfect. Great job."

---

## 2. Van's requests and positions (STATED)

- Wants week-to-week advance to be consistent in time, or shorter, or to
  show a timer / loading screen with a meter.
- Wanted auto conditioning in camp; not sure it works as it should. To be
  discussed with training and resting.
- Asked whether the Division Ladder is still needed once fight-making
  changes. No ruling.
- "There's not many open ... is that what we want?" If the Challenge button
  goes away and the game gives offers, he thinks more options would be
  fine. "At this point it's: you have to fight who is available. We can
  work on that later."
- Contract page: "lacking in details, abilities, probably should have its
  own page." Asked that the direction in section 4 be saved.
- 2026-11-30: "let's go with your rec" on section 3.1.

---

## 3. Architect recommendations (NOT rulings unless marked)

3.1 Off-week bookings. Run the read-only count on existing journals. If
the share is large and predates S1, add a rule right after S3: a fight may
only be booked onto an event week. The ledger owns every booking write, so
the rule has one home. Van agreed to this plan 2026-11-30. CADENCE1 (his
"no off week" leaning) stays where it is in the order.

3.2 Division Ladder. Keep the page (best view of who fights whom and
when). Decide the Challenge button inside HYBRID-OFFERS1.

3.3 Offers. HYBRID-OFFERS1 requirement: offer two or three opponents, not
one.

3.4 Load time. Measured in 1.14. Next: (a) stop a second click from
advancing a second week (1.12b): disable the button on submit and show an
overlay with an elapsed timer, display tier; whether the server should
also refuse a second advance while one runs is an engine-tier question.
(b) find which part of an event week takes 8 to 40 s before changing
anything (SLOW-WEEK1).

3.7 Title fights. A title fight must never be placed on a no-event week
(1.1b). Falls out of 3.1's rule; check it explicitly in that rule's gates.

3.5 Round boxes. Draw each round's box when the round starts.

3.6 Growth and conditioning. Carry the numbers in 1.8 and 1.11 into the
training discussion. No verdict from one fighter.

---

## 4. Contract page direction (architect proposal, saved at Van's request)

Not built, not ruled, not scoped. Proposed row name CONTRACT-PAGE1.

Problem as seen on screen: mood with no cause, fights remaining, one quote,
a personality tag, three lengths (two locked, no reason), "+12%" and "+19%"
with no statement of what they apply to. No pay figures, no demands, no
expiry consequence. Nothing to weigh.

Caution: money has no stakes today (1.5). Build the page around what the
fighter wants other than money; pay is one line.

Proposed contents of a dedicated page:
A. Current deal in plain terms: length, fights left, pay per fight, bonus,
   when it runs out and what happens then.
B. What this fighter wants, by personality. Example: WARRIOR wants activity
   (a minimum number of fights per year the camp meets or breaks). Others:
   a ranked opponent by a date, a main-card slot, a title shot once top
   five. Connects to Van's 2026-11-26 big-card-status idea.
C. Why he feels how he feels: the mood plus its two or three causes.
D. Leverage both ways: his record, streak, rank, age, outside interest;
   the camp's facility, coach, promises kept.
E. Real choices: each length shows cost and commitment; locked options say
   what unlocks them; promises, clauses, counter-offers as actions.

Placement: after the fight-making design (a promise like "ranked opponent
by week 30" needs the game to control offers). First step when its turn
comes: a read-only list of what the contract system already tracks.

---

## 5. Proposed backlog rows (names proposed; Van has not ruled on any)

- SCORECARD-SIDES1: 1.2.
- OFF-WEEK-BOOK1: 1.1, pending the count (addendum to OFF-WEEK-DISCARD1).
- EVENT-NAME-DUP1: 1.4.
- EXPORT-DRAW-BLANK1: 1.3.
- HIDDEN-COST1: 1.5 gaps (addendum to PURSE-PAYOUT1).
- COMMENTARY-POSITION1: 1.7 first three bullets.
- COACH-QUOTE-STAT1: 1.8 first bullet.
- COACH-INTENSITY1: 1.8 second bullet (to the training discussion).
- TRAIT-STAT-CONFLICT1: 1.8 third bullet.
- ROUND-BOX-SPOILER1: 1.10.
- LOAD-METER1: section 2 first bullet, 3.4.
- CONTRACT-PAGE1: section 4.
- GROWTH-PACE1: 1.11 (to the training discussion).
- DOUBLE-ADVANCE1: 1.12 and 1.12b (replaces the v1 name WRITE-ERROR1).
- TITLE-OFFWEEK1: 1.1b (addendum to TITLE-SCHED1).
- LEAD-TIME-CHURN1: 1.1c.
- SLOW-WEEK1 addendum: the table in 1.14.
- LABELS1: 1.9, one row.
- Addenda: CARD-CAP-PLAYER1 (1.6), FIGHT-COMMENTARY-ARTICLE1 (1.7).

---

## 6. Limits

One save, one fighter, one division watched closely, 24 weeks, server.log
pulled for four weekly passes only. Exports are outside the repo. No code
was read. Nothing in this file establishes
that deploy #14 caused or did not cause any item; the deploy filing carries
that question.

END OF FILING playtest_notes_2026-11-30
