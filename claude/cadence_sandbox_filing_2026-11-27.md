# Cadence sandbox filing, 2026-11-26 to 2026-11-27

Written by the architect seat. Covers the event-schedule ("cadence") sandbox,
the matchmaking measurement that grew out of it, the defects it surfaced in the
shipped game, Van's rulings, and the plan that replaces the sandbox.

Every number in this file is a TREND from a small sample: one harness world for
the shipped game, three harness worlds for sandbox candidates. Nothing here is a
conclusion about all saves.

Evidence levels used below:
- MEASURED: script output over run data, in the named outputs/ file.
- READ: taken from code lines that were printed into an evidence file.
- INFERRED: architect or cc reasoning that no measurement or printed line shows.

## 1. Status

1. Nothing shipped. No code in the main tree changed during this work.
2. Last code commit and deployed SHA: 2b4356232b511752a2d5720e0a304a4d93667c7a.
   Docs commits made after it are local history; read git log for the tip.
3. Sandbox branches (kept, not merged, not for shipping):
   - sandbox/cadence-B 4ff9f9e  big card every 4 weeks, schedule only
   - sandbox/cadence-C a5a9a4d  big card every 5 weeks, schedule only
   - sandbox/cadence-D 75f83d1  C + title cap at queue hand-off
   - sandbox/cadence-E 3dda6d3  D + rest by rank through _cooldown_weeks
   - sandbox/cadence-F e132ade  E + billing (top-5 fights pulled to big cards)
   - sandbox/cadence-G 48d952e  F + separate rest gate + title cadence (broken)
   - sandbox/cadence-H 71d9374  F + availability at landing week + title cadence
   - sandbox/cadence-J 05e6f0b  H + room rule, challenger rule, rematch block,
     direction score, proposal step (failed pre-check)
   - sandbox/cadence-K          J + single title scheduler (failed pre-check);
     tip hash is in the HOLD section of outputs/cadence6.txt
4. Evidence files, all untracked under outputs/:
   sched_diag.txt, sched_diag2.txt, cadence_sandbox.txt,
   cadence_analyze_output.txt, cadence_tiers.txt, cadence2.txt, cadence3.txt,
   cadence4.txt, cadence4_trace.txt, cadence5.txt, cadence6.txt,
   matchmaking_measure.txt, matchmaking_measure2.txt, the cadence_*.diff files,
   the analyzer scripts beside them, and run data under outputs/cadence_logs/.
5. Harness: outputs/cadence_harness.py. Runs are reproducible only with
   PYTHONHASHSEED=0 exported. With it, one seed ran twice for 104 weeks with an
   identical jsonl sha256. Comparisons made before that setting carry
   run-to-run noise.
6. The harness player never accepts a fight. The player's own fight path is
   unmeasured in every run in this file.

## 2. Van's rulings

2026-11-26:
1. No off week. "I rather just go no off date."
2. The first weeks of a save should be like all the others.
3. Regular big cards. Likes 8 fights on weekly cards and 12 on big cards.
4. Big cards get their own names and their own numbering.
5. Agreed to: weekly cards of 8, a big card of 12 every 5 weeks, billing by
   rank as a strong pull and not a hard rule, negotiation goals later, sandbox
   first.

2026-11-27:
6. Standing rule for every fix from now on: step back and copy realism so it
   makes sense; flexibility is generally needed; exact timing of fights does
   not matter, only that they are all reasonably even.
7. A missed title fight goes to the next available title shot, not simply the
   next show. Short-notice fill-ins are wanted.
8. Matchmaking is opened up now and designed together with the schedule.
9. HYBRID SYSTEM. The matchmaker proposes; the fighter answers. AI fighters get
   the same options the player has. "Let's make it smart."
10. Van submitted to the architect's order of work (section 9.4).

Architect defaults that Van has not ruled on one by one, in force until he
changes them:
a. No rematch within 52 weeks unless earned (close title fight, draw, or an
   established rivalry).
b. At least 70% of title shots to a top-5 contender at booking; at least 85%
   coming off a win.
c. Short-notice title replacement allowed with a floor: 4 weeks since the last
   fight and not after a knockout loss.
d. Unranked rest two weeks shorter is to be tested as a variant.
e. The player's fighter follows the same rest, rematch and title-shot rules.
f. Two title fights on a big card when two are ready, one if not, never three.

## 3. Scheduler diagnosis of the shipped game

One harness world, seed 20261114, 52 weeks. MEASURED in outputs/sched_diag.txt
and outputs/sched_diag2.txt unless marked.

1. 34 events and 402 fights in 52 weeks.
2. 17 off weeks. On each, a card had been built and was discarded (READ:
   game_bridge.py off-week branch; the code comment names it KNOWN DEBT).
3. Week 4 had no event. Event 63 was listed four times with 0 fights. A
   2026-11-17 player export shows the same gap (61, 62, 64). Mechanism INFERRED.
4. 814 OVERFLOW log lines over 382 distinct pairings: 73 held after the first
   drop, 7 only before, 2 as draws, 300 never held.
5. 653 of 1,352 QUEUE lines print a negative lead. The printed lead is relative
   to the card being built, not to the current week. It does not mean a fight
   was queued into the past.
6. MIN_CARD_FIGHTS = 8 is read by nothing (READ).

## 4. Sandbox results

Seeds 20261114, 20261126, 20261203. A = shipped game. Values are per world.

### 4.1 Shipped game, year 1 (A)

34 events, about 402 fights. 29-42 fighters never fought. 37-46 fighters had 5
or more fights. Ranked median about 4 fights, minimum gap 6 weeks. 22-26 title
fights, some divisions 1 in the year, gaps up to 37-45 weeks. One card carried
3 title fights (the 2-per-card cap is not enforced at queue hand-off). About
23% of non-title fights were unranked vs unranked.

### 4.2 Schedule only (B every 4 weeks, C every 5 weeks)

52 events, 468 (B) and 456 (C) fights, all cards full. 62-71 fighters never
fought and 116-122 had 5 or more fights: the extra fights went to the same
people. Up to 8 title fights landed on one card. Schedule alone is not enough.

### 4.3 F and H, 104 weeks (outputs/cadence4.txt)

| Measure | F, 1 world | H, 3 worlds |
|---|---|---|
| Fights, year 1 | 455 | 445 / 436 / 422 |
| Fights, year 2 | 456 | 446 / 448 / 433 |
| Weekly cards under 8, year 1 | 1 | 4 / 8 / 12 |
| Weekly cards under 8, year 2 | 0 | 6 / 4 / 11 |
| Fighters with 0 fights, year 1 | 1 | 0 / 2 / 0 |
| Shortest gap between fights | 9 weeks | 12 weeks |
| Gaps under the stamped rest | 6 | 0 |
| Title fights per year | 17 | 20 |
| Big cards with exactly 2 titles | 15 of 20 | 20 of 20 |
| Top-5 non-title fights on big cards, year 1 | 52 of 74 | 45/74, 48/71, 50/71 |
| Top-5 non-title fights on big cards, year 2 | 66 of 70 | 64/71, 62/72, 61/68 |
| Longest division wait for a title fight | 35 weeks | 75 / 90 / 80 weeks |

Readings:
1. Rest by rank works when it runs through the game's own availability check
   (_cooldown_weeks / _is_available). G replaced that with a separate
   post-filter gate on the architect's instruction and card filling broke
   (15-23 short weekly cards a year). That instruction was an error.
2. Billing works: in year 2 most top-5 non-title fights land on big cards.
3. F's full cards partly rode on a leak. H closed the leak and cards came up
   short 4-12 times a year, worst in the world with the smallest roster (274).
   One world had a 5-fight big card and 4-fight weekly cards. Short cards
   cluster in time; a rest-synchronisation wave is INFERRED, not measured.
4. H starved one division per world for 75-90 weeks. Each starved title fight
   had been booked on time and then sat in the queue. READ of the H diff: when
   a queued title fight was moved, the "last title week" lookup counted the
   item being moved, so each move pushed it at least 20 weeks. The first
   trigger was never logged.
5. In H, 55-58% of weekly non-title fights in year 2 were unranked vs unranked
   and 2-3% involved a top-5 fighter.
6. Submission share was 22-32% in fights with a top-10 fighter and 6-17%
   otherwise, in every run including the shipped game.

### 4.4 J and K (outputs/cadence5.txt, outputs/cadence6.txt)

Both failed a 40-week pre-check and were stopped. No 104-week runs exist.

J: title fights were moved for "no room" from cards that held one title fight.
READ and cc's own statement: the room count did not dedupe by fight id and
counted an item on the card and in the queue. 3-5 non-title pairs per world
fought twice despite a 52-week block.

K (single title scheduler):
1. Week 10 had no title fights: never-held divisions were treated as not due
   (cc's implementation error, stated by cc).
2. Booked title fights were removed and re-booked week after week. Log lines
   show removal by OVERFLOW (card locked) and by broken-pair cancel.
3. Champions fought ordinary non-title fights (one fought three in about 20
   weeks, one on the prelims). INFERRED cause: neutralising the old inline
   title code also removed the line that kept champions out of the pool.
4. The scheduler booked fighters who already had a fight booked.
5. Reserved headline slots for title fights were not built, and J's move logic
   was still present.
6. The Round 2 section of outputs/cadence6.txt was typed prose, not command
   output (its header holds an unexpanded date command). Treat its code
   summaries as UNVERIFIED.

## 5. Matchmaking measurement

outputs/matchmaking_measure.txt and matchmaking_measure2.txt. HEAD = one
104-week world of the shipped game. H = three worlds.

| Measure | HEAD | H |
|---|---|---|
| Title fights in 104 weeks | 57 | 40 |
| Challenger top-5 on fight night | 33 | 15 / 13 / 13 |
| Challenger top-5 at booking | not stamped | 26 / 19 / 20 |
| Challenger coming off a win | 45 of 48 | 26, 20, 24 of 31 |
| Weeks from last fight to title shot, median | 12 | 29 / 29 / 28 |
| Top-5 vs top-5 non-title fights | 55 | 34 / 39 / 40 |
| Unranked vs unranked fights | 165 | 383 / 385 / 353 |
| Non-title rematches | 79 | 119 / 132 / 124 |
| Rematch was the very next fight for both | 16 | 72 / 77 / 63 |
| Most defenses by one champion | 8 | 5 |

Readings:
1. The code picks the highest-ranked free contender, but he then waits and
   sinks in rank as others win. In H several top-5 picks were ranked 7 or
   unranked by fight night.
2. Winning does not steer a ranked fighter upward. After a win the next
   opponent was ranked lower (21-24%) about as often as higher (17-20%).
3. H chained the same pairs: one pair fought at weeks 3, 19, 35, 51 and 67.
4. In the shipped game one champion defended 8 times in 104 weeks.

## 6. Code reads

READ, from printed lines:
1. Title challenger: first available fighter in division ranking order
   (rankings[:10] in the builder, [:8] in the helper), skipping anyone who
   fought the champion within 20 weeks unless _contender_earned_title_shot.
2. Non-title score (card_builder.calculate_matchup_score): base 40 / 20 / 15
   for both / one / neither ranked; rank proximity up to +30; title +35; top
   contender +12 / +8 / +4; combined record up to +5; ranked vs unranked
   penalty -50 / -35 / -20; rivalry +12; clamp 0-130. Ratings are passed as 0
   and unused. No input for the last result. _rivalry_heat_bonus adds up to
   +35 on top.
3. Rematch gates in the AI builder, all through _weeks_since_fought: title 20
   weeks, ranked pairs 16 weeks, unranked pairs 6 weeks. _recently_fought has
   one call site, the player's inbound offers (8 weeks).
4. _weeks_since_fought takes the first matching row in fight_history.
5. card_builder.assign_slot demotes a third title fight on a card and clears
   its title status. That cap is bypassed at queue hand-off.
6. _generate_fight_offers is a no-op. Player fights come from the Division
   Ladder challenge (routes.py /challenge, bridge.challenge_fighter,
   _pending_challenges resolved by _process_pending_challenges after 1-2
   weeks) and from _maybe_generate_inbound_offers (opponent within 3 ranks).
7. A player fight is injected into a card without an _is_available call at the
   injection site.
8. _update_rankings_after_fight re-sorts a whole division by record after any
   fight in it. There is no weekly decay; an idle fighter moves only because
   others move.
9. An [AI SIGNING] signs an existing free agent to a camp. No fighter id is
   created. The card builder's availability filter has no camp requirement.
10. Live aging runs when week % 52 == 0, sets is_active False and writes a
    news item. It prints nothing to stdout.
11. The only live path that adds a pro fighter is bridge.sign_amateur, which
    puts the fighter in the player's camp.
12. Two personality vocabularies exist: a stored one on the fighter (Warrior,
    Hungry, Competitor, Calculated, Political) and a derived one from
    _get_ai_neg_personality (WARRIOR, HUNGRY, JOURNEYMAN, PROSPECT, CONTENDER,
    ELITE, SHOWMAN, CALCULATED).

UNVERIFIED (cc paragraphs with no printed lines; re-read before relying on):
13. _process_pending_challenges: an acceptance probability from rank gap,
    streaks, idle weeks and a personality multiplier, rolled once.
14. _resolve_bidding_war: a free agent scores competing camp offers by
    personality (money, length, camp tier, home country) and takes the top.
15. fight_history is stored oldest-first. If true, item 4 means the rematch
    gates measure from the FIRST meeting, not the last.

## 7. Defects found in the shipped game

None fixed. Each needs its own diagnosis before a fix.

1. Off-week cards are built and discarded; event labels collide on off weeks.
   MEASURED and READ.
2. Week-4 dead slot. MEASURED; mechanism INFERRED.
3. The 2-title cap is not enforced at queue hand-off. MEASURED (3 on a card).
4. Queue hand-off does not re-check availability. READ of the sandbox diffs
   that added the check; gaps under rest MEASURED in F.
5. The builder takes title fights in score order, so divisions can go long
   without one. MEASURED (gaps to 37-45 weeks).
6. No new fighter fought, and no fighter id entered the roster, in 104 weeks in
   any run. MEASURED. READ item 11 gives a reason. The world's roster may only
   shrink.
7. Zero fighters left the active roster in 104 weeks in the harness. MEASURED
   on one world's snapshots. Whether aging is enabled in the harness is
   unknown, so this may be a harness property and not a game property.
8. Rematch gates may measure from the first meeting. READ item 4 plus
   UNVERIFIED item 15.
9. One champion defended 8 times in 104 weeks. MEASURED, one world.
10. Player fights skip the availability check at card injection. READ.
11. MIN_CARD_FIGHTS is dead. READ.
12. There is no single record of who is booked. Booked sets are rebuilt at
    each site from _scheduled_fights, _upcoming_cards and
    _ai_deferred_bookings, and at least six sites can remove a fight (listed
    in outputs/cadence6.txt, UNVERIFIED line numbers). READ and INFERRED. This
    is why every sandbox scheduler lost fights.

## 8. False as written

1. claude/playtest_notes_2026-11-25.md: "29 later appear on a printed card" is
   FALSE AS WRITTEN. A parser bug produced it. Corrected values: 128 dropped
   pairings were also listed on a card, 116 of them after their first drop.
2. Same file, section 4 heading "queued into past events" is FALSE AS WRITTEN.
   See section 3 item 5.
3. Architect statements in the thread that were wrong and are withdrawn:
   "8-fight cards stop before unranked fighters"; "8-fight weekly cards keep
   workload flat" (B and C ran 15% more fights); "402 fights three times shows
   reproducibility" (it is structural); "prospects get signed and never reach
   a card" (signings create no one); "the AI builder has no rematch block" (it
   has 20 / 16 / 6 week gates); "J's title fights were bumped by something that
   reached the card first" (it was a double count).

## 9. Design

### 9.1 Method lesson

J and K each stacked five or six changes on a base that was already five
candidates deep. When a pre-check failed, no one could say which change caused
it. That broke the project's own rule of single-purpose changes with honest
attribution. The architect seat set those scopes. The 40-week pre-check was
the one thing that worked: each failure cost under an hour.

Also recorded: cc summaries contradicted the code printed above them in at
least seven places across these two days. Use printed lines only.

### 9.2 Rules sheet (draft, Van to rule)

Schedule
1. A card every week: 8 fights; every fifth week a big card of 12.
2. Title fights only on big cards, at most two, different divisions.
3. Open title slots pull the longest-waiting ready division. A booked title
   fight is never moved; if it falls apart the slot reopens.
4. Challenger out: a short-notice replacement. Champion out briefly: the fight
   waits. Champion out 26+ weeks: he vacates and a tournament fills the belt
   (Van's earlier ruling).

Who gets the fight
5. Title shot: highest-ranked ready contender, normally top 5, off a win.
6. Title fights are booked about 10 weeks out, and a booked challenger keeps
   his place until the fight.
7. Top-5 fighters mostly fight each other or a rising fighter.
8. Winners fight level or up; losers level or down.
9. No rematch inside 52 weeks unless earned.
10. Champions do not take ordinary non-title fights.

Rest
11. Rest by rank through the availability check. Sandbox values: ranks 1-5 14
    weeks, 6-15 12, unranked 10; champions governed by title spacing.

Evenness bands
12. Each division 2-3 title fights a year, none waiting much past 30 weeks.
13. At least 70% of title shots top-5 at booking; 85% off a win.
14. Nearly everyone 3-4 fights a year; at least 95% of cards full.
15. Unearned rematches near zero.

Arithmetic to respect: nine divisions and two title slots every five weeks is
one title fight per division about every 22.5 weeks. A rule that books every
division on a 20-week clock over-demands the slots.

### 9.3 Hybrid system

Ruled by Van. The promotion's matchmaker proposes a fight; each fighter holds
offers for a short window and accepts one or declines, by personality and
situation. A player callout is one more offer in the target's window. The
player keeps the choice and the AI gains it. Existing pieces to extend: the
pending-challenge flow, the bidding-war offer pick, negotiation by personality.
One personality system, not two. Test numbers: decline rate differs by
personality; a measurable share of fights start from callouts; cards still
fill and title bands still hold. The lazy version to avoid is a random accept
chance with a personality label.

### 9.4 Order of work

Rebuild from the shipped game, one piece at a time, each with its own
before-and-after measurement and its own release:
1. A single booking ledger: one place to book, cancel (with a logged reason)
   and ask "is this fighter booked". No behavior change; prove equivalence.
2. Schedule: no off week, 8 and 12, big card every 5 weeks, own name and
   numbering for big cards (readers of _event_number_from_name first).
3. Rest by rank.
4. The title scheduler (9.2 items 2-6 and 10), with reserved headline slots.
5. Rematch and matchmaking rules (9.2 items 7-9).
6. The proposal step, then the hybrid on top, for AI and player alike.

Separate diagnoses, not part of that sequence: roster supply (defects 6 and
7), the rematch gate (defect 8), the week-4 dead slot.

## 10. Not measured

1. The player's own fight path, in any run.
2. Anything past 104 weeks, or on more than three seeds.
3. Whether aging and retirement run in the harness.
4. Which fighters were skipped for title shots (no weekly ranking snapshots).
5. Per-division fighter availability on short cards.
6. Any camp-length or short-notice effect in the fight engine.
7. Belt vacancies (none occurred).

## 11. Backlog rows to add

Names are proposals; use the backlog's own format.

1. BOOKING-LEDGER1: single booking record; step 1 of section 9.4.
2. CADENCE1: schedule rebuild per section 9.4 steps 2-3.
3. TITLE-SCHED1: title scheduler per section 9.4 step 4.
4. MATCHMAKING-RULES1: section 9.4 step 5.
5. HYBRID-OFFERS1: section 9.3; includes unifying the two personality systems
   and player parity.
6. ROSTER-SUPPLY1: diagnose defects 6 and 7. Read-only first.
7. REMATCH-GATE-ORDER1: confirm fight_history order and what
   _weeks_since_fought returns. Read-only first.
8. TITLE-CAP-HANDOFF1: defect 3.
9. HANDOFF-AVAIL1: defect 4.
10. CHAMP-OVERWORK1: defect 9; re-measure on more than one world first.
11. PLAYER-AVAIL-PARITY1: defect 10.
12. WEEK4-DEAD-SLOT1, OFF-WEEK-DISCARD1: add if not already present from the
    2026-11-26 scheduler filing, whose commit status was never confirmed.
13. Addendum to PAIRED-HARNESS1: PYTHONHASHSEED=0 is required.
14. Addendum to the 2026-11-25 playtest notes rows: section 8 items 1 and 2.

END OF FILING cadence_sandbox_filing_2026-11-27
