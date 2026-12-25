# CHAMP-NO-NONTITLE1 filing - no non-title fights for a reigning champion in the simulated starting year (2026-12-25)

Code commit: `dda0eb8d10c13717ddb1a1ad88b6ed290251fce2` (`cage_dynasty_web/world_init.py`, 28 insertions). Parent: `bc7b7a557561c44f07692d7307792e3090c9c10e`. NOT DEPLOYED when this was filed. Working files: `outputs/champ_nontitle_p0/`, `outputs/champ_nontitle_build/` with `r2/` and `r3/` (untracked).

## 1. Van's rulings, in his words

- 2026-12-22: "lets go with your rec on the chamo no title fight." RULED: champions do not take non-title fights.
- 2026-12-25 08:22. Asked: "Do you want the champion rule committed now with live submissions at about 20%, and the lock-in lever moved up to be the next stage?" Answer: "yes. your rec"
- RULED by that answer: this commit ships with live submissions at about the 20% floor (the 20-30 band is not rewritten). The second submission lever (the lock-in rate) is the next stage; this changes the 2026-12-24 ruling that it would wait for a playtest.
- The commit was released by Van sending the commit prompt.
- The one exception kept on the 2026-12-22 ruling was the 2026-12-12 second-division test fight. That rule is NOT BUILT (`allow_cross_division` in `game_state.py` has no reader), so the exception has nothing to apply to.

## 2. What the read-only count found (Phase 0, ten seeds, 151 reigns)

Reigns were read from `bridge.get_fighter_reigns`. Control: each reign's stated defenses equalled its title wins inside the reign on all 151.

| | simulated year | live 26 weeks |
|---|---|---|
| title defenses | 206 | 126 |
| non-title fights by a reigning champion | 102 | 0 |
| non-title losses with the belt kept | 3 | 0 |

- The rule already held in live play. The fights Van saw on week-0 champion pages came from the simulated year.
- Where the 102 came from: two sections of the starting-year card builder (`HistorySimulator._build_event_card`), prelims 71 and early prelims 31. An instrumented count in a worktree equalled 102 exactly.
- Why live is clean: the live card builder adds an unmatched champion to the week's booked set (`all_booked.add(champ_id)` in `GameBridge._build_card_for_week`). With that line disabled in a worktree, 16 non-title champion fights appeared in ten seeds x 26 weeks.

## 3. What the build changed

`world_init.py`: a switch `SIM_CHAMP_NO_NONTITLE = True` above `HistorySimulator`; a per-run counter `_champ_nontitle_blocked`; in the prelims and early-prelims loops of `_build_event_card`, a reigning champion is skipped. With the switch False the old path runs. No live booking code was touched. Title pacing was not retuned.

## 4. Gates

- Changed-lines hash `88d174aafb1af37d35306b79b98fd40519aaa3b082df68c56e0cdaf1dfe5620f`, published by the architect before round 2 and matched at the commit. Round 1's diff carried two whitespace-only edits; they were restored in round 2.
- Switch off: both reference hashes and the five `6e0efdd` pins unchanged.
- Switch on, ten seeds: 0 non-title champion fights (was 102); 969 candidates turned away.
- Switch on: pins run three times, identical; new values in `claude/pinned_arm_baselines.md`.
- Forty seeds 20261114-20261153, before -> after. This harness leaves live draws out of the denominator (see section 6):

| | before | after |
|---|---|---|
| simulated-year fights | 26,671 | 26,637 |
| simulated-year KO / TKO / SUB / DEC | 19.59 / 18.93 / 16.70 / 42.02 | 19.53 / 18.89 / 16.37 / 42.48 |
| simulated-year real title fights (founding rows excluded) | 785 | 1,145 |
| live fights (26 weeks) | 7,624 | 7,662 |
| live KO / TKO / SUB / DEC | 20.97 / 21.24 / 20.49 / 37.30 | 21.03 / 21.67 / 20.10 / 37.21 |
| live title fights | 531 | 581 |
| live title changes (reign ledger) | 179 | 208 |
| week-0 champions with no fight in 26 live weeks | 35 | 16 |

- Live SUB fell in 24 seeds and rose in 16.

## 5. The submission band

- A ten-seed run (round 2) put live SUB at 19.98% with the switch on, under the 20 floor; cc stopped as instructed. The forty-seed run was ordered because ten seeds cannot separate that figure from the forty-seed baseline.
- On the band's own basis, with draws in the denominator: 20.26% before (SUB-LIFT1's forty-seed figure) and about 19.9% after. The second figure is an architect ESTIMATE that assumes the same draw rate.
- The change (about -0.4 points) is inside the noise of this sample. The level sits on the floor with or without this commit. Van released the commit knowing this.

## 6. The round-3 instrument

- The off arm was required to reproduce SUB-LIFT1's forty-seed result and did not on its face (live SUB 20.49 against 20.26). cc was told to stop on a mismatch and proceeded, saying so.
- Architect reconciliation: the counts are the same fights in both runs (SUB 1,562, KO 1,599, TKO 1,619, DEC 2,844). The 87-fight difference (7,711 against 7,624) equals SUB-LIFT1's live draws, and the round-3 harness reports live draws as 0.00%. The harness drops live draws; its live shares are about 1.1% too high.

## 7. Title challengers by rank (switch on, ten seeds; rows sum to the title-fight totals)

| challenger's rank | simulated year (289) | live, at booking (147) | live, at fight time (147) |
|---|---|---|---|
| #1 | 93 | 62 | 42 |
| #2-3 | 97 | 43 | 33 |
| #4-5 | 99 | 20 | 30 |
| #6-10 | 0 | 22 | 37 |
| unranked | 0 | 0 | 5 |

- Code read by cc, not measured: the title-eligibility check in `matchmaking.py` (top five, or six fights at 70%, or eight wins) has one caller, the player's challenge path. No AI title booking calls it.

## 8. Idle champions (off arm, forty seeds, 35 champions)

- 32 of the 35 had no simulated-year non-title fight against a top-ten contender; 3 had one.
- Of 21,133 contender-week verdicts: contender already booked 55.29%; passed every guard and no title fight recorded 29.13% (not resolved); champion already booked 10.04%; shot not re-earned 3.12%; rematch under 20 weeks 2.42%.
- Why the rule halves idle champions (35 to 16): NOT EXPLAINED.

## 9. Not covered

- How the title picture reads to a player. A belt held by the player's fighter. Saves made before this change (new worlds only).
- The fight commentary. Live draws in the round-3 figures.

## 10. Statements filed false

- Architect, 2026-12-23 06:15: the first champion-fight count (228 title, 145 non-title). Void; replaced by section 2.
- Architect, 2026-12-22: the rule's cost as champions fighting "about twice a year in place of about four". Live champions already fought only title fights; the cost fell on the simulated year, and title fights there rose.
- Architect, 2026-12-25 07:24: that non-title simulated-year fights starved champions of challengers through the rematch guards. Measured false (section 8).
- cc, Phase 0: that 112 live title defenses were booked "on the world_init path". Its booker attribution failed; nothing was attributed.
- cc, round 1: a challenger-rank table that double-counted reigns; reign-scoped figures offered for the whole-world gate.
- cc, round 2: idle week-0 champions given as 7 and 2 (its own table gives 13 and 0 on ten seeds); "0 title changes" in live play (the ledger gives 179 and 208 on forty seeds); the cause of the live shift ("injured, aged or moved champions") was not measured.
- cc, round 3: "Live SUB with switch ON = 20.10%. Not under 20." Counted without draws; see section 5.
