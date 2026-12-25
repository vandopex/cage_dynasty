# SUB-LOCKIN1 filing - stamina floor 0.75 in the submission lock-in contest (2026-12-25)

Code commit: `b6e24b827cbb71be135832ba6dd6421b6d04b3b5` (`cage_dynasty_web/fight_engine.py`, 12 insertions, 2 deletions). Parent: `7b28d5494d0851559e4534eeb82d29dca29876cc`. NOT DEPLOYED when this was filed. Working files (untracked): `outputs/sub_lockin_p0/`, `outputs/sub_lockin_p0b/`, `outputs/sub_lockin_sb/`, `outputs/sub_lockin_sb2/`, `outputs/sub_lockin_build/`.

## 1. Van's rulings, in his words

- 2026-12-25 08:22: "yes. your rec" - the lock-in lever is the next stage (filed as SUB-LOCKIN-NEXT).
- 2026-12-25 12:25. Asked: "Do you want the stronger fix built, with the BJJ Specialist band set at 60 to 80%?" Answer: "yes. your rec."
- RULED by that answer: (a) in the submission lock-in contest only, each side's stamina multiplier has a floor of 0.75 (was 0.5); (b) BJJ Specialist wins by submission: band 60-80%. (b) adds a ceiling to the 2026-11-12 provisional floor of 60%.
- The commit was released by Van sending the commit prompt.

## 2. What the read-only counts found (ten seeds 20261114-20261123, starting year plus 26 live weeks)

- The lock-in contest reads the attacker's submissions against the defender's (guard + submissions) / 2. Each side is multiplied by max(floor, stamina / 100) and by a 0.85-1.15 jitter. `COMPOSITE_STAMINA_FLOOR` = 0.5. (Code read by cc, printed lines.)
- Lock-in rate: starting year 1,838 of 5,767 attempts (31.87%); live 633 of 2,224 (28.46%). The contest's even-match value is 0.35.
- By skill gap (attacker submissions minus the defender composite), 0 to 10 points ahead: 25.00% starting year (328 of 1,312), 24.94% live (108 of 433).
- Position gate: 0 attempts blocked, both regimes. Ruled out as a cause.
- By stamina gap (attacker minus defender): 90 to 100 points behind, 20.00% starting year (274 of 1,370) and 16.67% live (116 of 696); 0 to 10 ahead, 47.35% (107 of 226) and 46.27% (31 of 67). The deepest-deficit bin is the largest in both regimes.
- With the stamina gap inside 5 points (242 starting-year attempts, 73 live): lock-in 40-57% at skill gaps 0 to 40 in the starting year. Small sample.
- Mean stamina at the attempt, attacker / defender: first attempt 39.89 / 69.33 starting year, 44.00 / 67.91 live; third or later 17.20 / 79.24 and 17.46 / 82.61. Third-or-later attempts are 2,879 of 5,767 and 1,147 of 2,224.
- Locked-in attempts end: finish 56.1% starting year (1,032 of 1,838), 60.2% live (381 of 633); escape 37.98% and 34.91%; open at the bell 5.88% and 4.90%. Finishes counted from attempt rows equal the method labels (1,032 and 381).
- Live fights with at least one attempt: 670 of 1,924.

## 3. Sandbox 1 (ten seeds; BASE reproduced the count exactly: live 1,924 fights, KO 408, TKO 411, SUB 381, DEC 707, draws 17)

| arm | change | live SUB | live lock-in | live attempts |
|---|---|---|---|---|
| BASE | none | 19.80% (381) | 28.46% | 2,224 |
| C1 | submission weight scaled by min(1, attacker stamina / 50) | 16.23% (312) | 34.50% | 1,287 |
| C2 | attempt stamina cost 6 to 3 | 19.42% (373) | 30.01% | 2,129 |
| C3 | lock-in stamina floor 0.5 to 0.75 | 21.67% (416) | 40.17% | 1,862 |

C1 and C2 were dropped by the architect seat: C1 lowers submissions, C2 moves nothing measurable. C3 per seed: up in 7, down in 3.

## 4. Sandbox 2 (forty seeds 20261114-20261153, draws counted)

| arm | regime | fights | KO | TKO | SUB | DEC | draws | lock-in | BJJ Specialist wins by SUB |
|---|---|---|---|---|---|---|---|---|---|
| BASE | live | 7,737 | 20.82% | 21.46% | 19.90% (1,540) | 36.85% | 75 | 29.01% | 74.20% (of 1,120) |
| F75 (floor 0.75) | live | 7,727 | 21.28% | 20.81% | 20.99% (1,622) | 35.98% | 73 | 39.04% | 77.26% (of 1,095) |
| F65 (floor 0.65) | live | 7,704 | 20.31% | 20.99% | 20.44% (1,575) | 37.29% | 74 | 34.67% | 75.59% (of 1,094) |
| BASE | starting year | 26,277 | 19.80% | 19.15% | 16.59% (4,360) | 43.06% | 366 | 31.00% | 68.38% |
| F75 | starting year | 26,261 | 20.18% | 18.79% | 17.41% (4,573) | 42.20% | 371 | 39.57% | 70.16% |
| F65 | starting year | 26,237 | 20.03% | 19.08% | 17.43% (4,574) | 42.09% | 358 | 36.26% | 70.90% |

- Live SUB per seed against BASE: F75 up in 24, down in 16, mean +1.095 points, standard deviation 3.785, standard error 0.599. F65 up in 23, down in 17, mean +0.544, standard error 0.568.
- Live SUB wins by style, BASE to F75: Wrestler 377 to 376; Ground & Pound 183 to 239; Clinch Fighter 74 to 79; Balanced 10 to 4.
- Runtime counters, from files written by the arms: BASE 0, F75 48,302, F65 47,964.
- Reading: F75 is a gain of about one point at about 1.8 standard errors, likely and not certain. F65 is not distinguishable from no change.

## 5. What the build changed, and its gates

- Module level, beside `COMPOSITE_STAMINA_FLOOR`: `SUB_LOCKIN_FLOOR_ON = True`, `SUB_LOCKIN_STAMINA_FLOOR = 0.75`, with a comment. In `attempt_submission`, the two stamina multipliers of the `sub_lockin` contest use the new floor when the switch is on.
- The nine other lines that read `COMPOSITE_STAMINA_FLOOR` in `fight_engine.py` are unchanged (listed in `outputs/sub_lockin_build/_gate0b_readers.txt`), the submission escape contest among them.
- Changed-lines hash `739e7f32c9beb6823f679dec2504af95915cd38ea3ec47be2b9a4aee9a82a77b`, recomputed by the architect seat from the uploaded diff and by cc at the commit.
- Gate 1, switch off: both reference hashes and all five pins identical to the pre-state (cc's report lines; the raw gate log was not read by the architect seat).
- Gate 2, switch on, forty seeds: live 7,727 fights, KO 1,644, TKO 1,608, SUB 1,622, DEC 2,780, draws 73; starting year 26,261 fights, SUB 4,573. Equal to the F75 arm on every cell (cc's report lines).
- Gate 3: new reference hashes and pins, two runs identical; the two reference hashes were re-run at the commit and their raw logs read by the architect seat (engine-loaded line once in each).
- Execution: there is no in-code counter. That the new floor runs is shown by the switch-on results differing from the pre-state and equalling F75.
- Commit verified from the committed objects: message hash, 1 file, 12 insertions and 2 deletions, parent `7b28d54`, committed file equal to the working tree, pushed, HEAD equal to origin/main.

## 6. Two copies of the engine (observed, not acted on)

- Importing `game_bridge` deletes `fight_engine` and `fight_integration` from the module table and imports them again. After a new game two copies of each exist; `simulation.fight_engine` and `simulation.fight_integration` still point at the first copies (cc id audit, harness).
- The starting year is said to call the first copy and live play the second. The live half was checked by object identity; the starting-year half rests on a read of `world_init`'s imports.
- Constants compared across every copy: `SUB_CUT_SKILL_FADE`, `FADE_START`, `FADE_END`, `COMPOSITE_STAMINA_FLOOR`, the `sub_lockin` targets. No difference.
- A pass-through wrap placed on one set of copies changed the reference hashes (1,327 and 144 rows). Cause not measured.
- With the delete-and-re-import commented out in a worktree: one copy of each; both reference hashes and all five pins identical to the pinned values. One seed and five pins only. Why the re-import was added has not been read. Not built.
- The filed Render deploy log for `5115abd` prints the contest table twice, which fits two loads on the live site.

## 7. Not measured, not covered

- Why the attacker reaches the attempt with far less stamina than the defender. cc's stamina ledger does not answer it: its means are per fighter-fight that had the cause, so its columns cannot be added; recovery by direct write is missed; stamina of top and bottom fighter by round was not delivered. Sandbox arm C2 shows the attempt cost is not the driver.
- What happens in the exchange after a failed attempt.
- Fight commentary. The player's own fights. Saves made before the change. Anything on Render.
- This change raises the floor in one contest. It does not explain the stamina gap; it limits what the gap can cost in that contest.

## 8. Statements filed false

- cc, first count: live "1,907 fights, 5 draws, 13 OTHER, TKO 414, DEC 693". The per-fight recorder gives 1,924 fights, 17 draws, 0 other, TKO 411, DEC 707. The first count's per-seed table summed to 1,914 against a printed total of 1,907 and was not script-built. Its starting-year total of 6,548 fights against the recorder's 6,458 was not reconciled.
- cc, first count: "Position pre == post in 100% of cases" and "stamina delta 0" after a failed lock-in. Both bracket the engine call only and say nothing about what follows.
- cc, first count: "about 77%" for the BJJ Specialist share, quoted from another report. Measured here: 73.13% live on ten seeds, 74.20% on forty.
- cc, sandbox 1: "executed count" 2,328 / 7,855 / 7,037. Computed from rows afterwards, not counted at run time.
- cc: "the attacker has been grinding, the defender has been defending" as the cause of the stamina gap, and "different closure cell" as the cause of the wrap changing results. Asserted, not measured.
- Architect seat, 2026-12-25 11:00: the ten-seed gain for the 0.75 floor, +1.87 points. Forty seeds give +1.095.
- Architect seat, 2026-12-25 10:02: "attempts blocked by position counted as misses" as a candidate cause. Measured: 0 blocked.

## 9. Also seen (not acted on)

- Commit-time run log, seed 20261114, first 12 live weeks: off weeks 3, 6, 9 and 12 each print a pre-built card discarded: 9, 12, 12 and 12 fights. The week-3 card carried two title fights.
- From the ten-seed stamina ledger, not this log: the between-round fatigue spend is recorded for 16,764 fighter-fights and its mean is 0.00 in every group. Five stamina call sites in `fight_engine.py` are never reached.
