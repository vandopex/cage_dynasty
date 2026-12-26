# RIVALRY-EARNED1, DRAW-RECORD1 and DRAW-PAY1 filing - 2026-12-26

Three code commits, none deployed when this was written. Render runs `c10b663`.

| stage | commit | date (PST) | files | lines |
|---|---|---|---|---|
| RIVALRY-EARNED1 | `ab7a0291b9b3e334bef53e5048b8b0a11d8b82cc` | 2026-12-25 19:44 | 4 | +539 / -3 |
| DRAW-RECORD1 | `2bf8121a897432c2140696455e457bde23b42c10` | 2026-12-26 12:37 | 1 | +78 / -7 |
| DRAW-PAY1 | `481d8a406c5e6b49954e279d28ea703be3f59dde` | 2026-12-26 12:37 | 1 | +25 / -3 |

Written by the architect seat from cc's reports, tables, diffs and logs as uploaded by Van. Each statement is marked where it is not a measurement. Evidence folders are listed in section 10.

## 1. Van's rulings, in his words

- 2026-12-25 09:26 PST. Asked: "should a single title fight create a rivalry, or should it have to be earned through a rematch, a close fight or an upset? I recommend earned." Van: "we can go earned."
- 2026-12-25 17:02 PST. Asked: "Do you want rivalries built this way: started by a rematch, a belt change, a draw or a split/majority decision, with upsets adding heat only, and the same rule for the starting year?" Van: "your recs."
- 2026-12-26 10:51 PST. Asked: "If the measurement shows a drawn fight pays your fighter nothing, do you want a draw to pay show money and no win bonus?" (item 3B of that message). Van: "yes to 3b"
- Releases: Van sent the commit prompt for each of the three commits.

RULED by those answers:
- A rivalry starts when the same two fight a second time, a belt changes hands, the fight is a draw, or the decision is split or majority.
- An upset adds heat to an existing rivalry and does not start one.
- A plain knockout or a routine title defense starts nothing.
- The game keeps the decision type for every fight.
- The simulated starting year follows the same rule.
- Live fights, AI and player, feed the rivalry system.
- A drawn fight pays the player's fighter show money and no win bonus.

NOT ruled:
- Heat values and the thresholds that readers apply to them.
- The six richer rivalry types and how heat grows over a trilogy.
- How often decisions should be split.
- Whether a drawn title defense counts as a defense.
- Anything about draws in the simulated starting year.
- Any deploy.

Architect choices, not rulings, all reversible: the decision type is a separate field and method strings are unchanged; the existing score modifiers supply heat; an upset is worth +10; a rivalry started by a rematch counts the earlier meetings; the switch defaults to on; DRAW-RECORD1 was treated as a bug fix where the intended behaviour is not in question.

## 2. RIVALRY-EARNED1 (`ab7a029`)

### What it changes
- Files: `cage_dynasty_web/game_bridge.py`, `cage_dynasty_web/world_init.py`, `narrative/rivalry.py`, `systems/rivalry.py`. The two `rivalry.py` files receive the same edit.
- One shared decider, `earned_rivalry_decide`, is called from the simulated starting year, the AI card path (`_simulate_card_fights`) and the player path (`_run_real_engine`).
- Switch `RIVALRY_EARNED_ON`, default True. With it False the tree reproduces the `b6e24b8` pins and reference hashes.
- Runtime counters: `EARNED_STARTERS`, `EARNED_ELIGIBLE`, `EARNED_FAILURES`.

### Why (measured before the change, ten seeds, HEAD `dcb5dd3`)
- RIVALRY-LIVE-DEAD1: 1,875 live fights in 26 weeks made 0 calls to any rivalry create or update function. Controls: reference hashes matched with the recorders installed; a hand-made rivalry raised the count 284 to 285. The same zero held over 52 live weeks (3,960 fights).
- 30 driven player fights made 0 rivalry calls.
- The starting-year rule made a rivalry of any fight worth 10 trigger points, so any knockout made one: 2,676 rivalries pooled at week 0, 2,664 of them with one fight.
- "Rivalries seeded: 660" in the world log counts calls, not rivalries (660 calls made 284 rivalries on seed 20261114).

### The world under the rule (sandbox 2, ten seeds, starting year plus 52 live weeks)
- Rivalries per world: 22.2 at week 0 (15 to 31), 79.8 at week 52 (73 to 90). Before: 267.6 at both.
- New per live year: 57.6 per world (52 to 66); 92% started by a rematch.
- Fighters with no rivalry at week 52: 1,769 of 3,015. One: 934. Two: 276. Three or more: 36.
- Champions: none 22 of 90, one 43, two 21, three 4.
- Fights between the pair: one 239, two 530, three or more 29.
- Starters, created (eligible). Starting year: rematch 33 (35), belt 57 (59), draw 97 (97), majority 35 (36). AI card: rematch 496 (548), belt 36 (49), draw 27 (37), majority 14 (17). Player: rematch 2 (2), majority 1 (1), belt 0 (0), draw 0 (0).
- Heat with the existing values, nothing tuned: score 0: 140; 1-20: 447; 21-29: 70; 30-39: 70; 40-49: 30; 50-59: 30; 60 or more: 11.
- Reader bars, rule on against rule off: 25 or more, 197 against 285; 40 or more with two fights, 71 against 5; 50 or more, 41 against 4; 60 or more with three fights, 4 against 0.
- 562 of 3,980 live fights (14%) are rematches with the rule off: 435 of a starting-year pairing, 97 of a live pairing, 30 of both.

### Gates on the real tree
- Switch off: both reference hashes and all five pins equal the `b6e24b8` values.
- Switch on: the eight sandbox-2 tables reproduced byte for byte.
- New pins: two runs identical (section 5).
- The pin runs executed the rule (runtime counters in the commit log): ai40 starting year 701 fights and AI card 296; neg AI card 57 and player 1; offer AI card 105. Failures 0.
- Forty seeds, switch off against on: live fights 15,879 / 15,875; rematches 2,320 / 2,325; title fights 1,072 / 1,081; title changes 188 / 187. Mean per-seed differences -0.10, +0.12, +0.23, -0.03 with standard errors 0.13, 0.55, 0.16, 0.19. 30 of 40 seeds identical in both arms. No change detected.
- Commit: the diff (sha256 `84ed1bd717be631a9ffec3a14d9d73dc0669ac44197fb7df626ea32c547773e4`) was byte-identical to the working tree; pushed; HEAD equal to origin/main.

### Known at commit
- The player-path hook for a draw could not be reached: a player draw crashed before it. Fixed by DRAW-RECORD1.
- 37 head-to-head mismatches in ten seeds, all from AI draws that wrote no history. Fixed by DRAW-RECORD1 (0 of 828 after).

## 3. DRAW-RECORD1 (`2bf8121`)

### Before (measured)
- AI card draws: 37 draws in ten seeds, 0 fight-history entries for either fighter in all 37.
- Player draw (one replayed real draw result, tree at `ab7a029`): the fight raised inside `_run_real_engine`, the game printed "falling back to score sim", the fallback re-ran it as a different fight, the player was left with a draw and a loss for one fight, and the old rivalry rule fired once.
- The engine's real draw result carries an empty winner id but a winner name and a loser id.

### What it changes
- File: `cage_dynasty_web/game_bridge.py`.
- On both paths each fighter gets one history entry: result "D", method "Draw", specialty_method "DRAW", decision_type "none". Draws go up by one; wins and losses do not move; the fight the engine produced stands.
- The entry just written is kept out of the "fought before" count.
- No reader was changed.

### After (measured, ten seeds unless noted)
- 35 of 35 AI draws have one draw entry per side; rivalry head-to-head 0 mismatches in 828 pairs; rematch-eligible 580 equals the pair count 580.
- Player draw replay: no fallback line, old rivalry rule 0 calls, draws 0 to 1, one "D" entry, the decider called for the player path with starter "draw", failures 0.
- Control: the same replay before the edit crashes and records a loss. The test discriminates.
- Player title fight, results forced in turn on one player champion: a win keeps the belt and adds a defense (0 to 1); a draw keeps the belt and the champion id and adds no defense; a loss moves the belt.
- Streak readers called on built histories: [W,W,D] win streak 0; [W,D,W] 1; [L,L,D] losing streak 0; [L,D,L] 1. A draw ends a win streak and ends a losing streak.
- 120 seeds on the first form of the change: title fights 3,170 / 3,149 (mean per-seed -0.175, standard error 0.227); title changes 558 / 554 (-0.033, 0.207). No change detected.
- Weeks to the next fight after a draw: median 12 before (43 cases), 9 after (50), minimum 6 in both.

## 4. DRAW-PAY1 (`481d8a4`)

- File: `cage_dynasty_web/game_bridge.py`, function `_pay_fight_purse`.
- Before: the function returned 0 when the player's fighter neither won nor lost. Measured on one replayed player draw: camp balance 32,200 before and after.
- Now: a draw pays the base purse, which is what a loss pays, with the usual multipliers and no win bonus. A draw is detected by method "Draw", or by a result with neither a winner id nor a loser id.
- Measured: three-way call on one camp, win 85,000, loss 42,500, draw 42,500 (0 before). The replayed player draw credits 11,900, the negotiated purse.
- Pay-call census, ten seeds of 52 weeks plus three pin scripts: 27 pay calls, 24 involving the player, 1 draw; 0 results with no winner, no loser and a method other than "Draw". This is "not seen in 27 calls" and nothing wider.

## 5. Pins and reference hashes (seed 20261114)

| | `b6e24b8` | `ab7a029` | `2bf8121` and `481d8a4` |
|---|---|---|---|
| starting year rows | 1,329 `f25d6137...` | 1,329 `a451356d...` | same as `ab7a029` |
| live 12 weeks rows | 148 `8c1f5cfb...` | 150 `f0db2973...` | same as `ab7a029` |
| ai40.snap | `640e39f8...` | unchanged | `61fbe49d...` |
| neg.snap | `0cbdc91f...` | `498f5b93...` | unchanged |
| neg.bal | `2604f597...` | unchanged | unchanged |
| offer.snap | `12996e60...` | `27ee6543...` | unchanged |
| offer.bal | `1152c445...` | unchanged | unchanged |

Full values are in `claude/pinned_arm_baselines.md`. The post-commit run at `481d8a4` printed the engine line once and no fallback warning in each pin log.

## 6. Not measured, not covered

- A player's fighter drawing on an AI card.
- Whether a fight-of-the-night bonus applies to a draw.
- Whether a rivalry at score 0 is shown on any page (140 exist at week 52 in ten seeds).
- Any page: the rivalry, dashboard and news readers made 0 calls in the harness.
- A new save opened by the previous code (a rollback).
- Old saves are not changed (forward-only). An old save keeps its old rivalries; measured once, 284 before and 285 after two weeks.
- Why ai40.snap did not move at `ab7a029` while the live 12-week rows went 148 to 150. cc's reason (the snapshot holds no fight history) is plausible and not shown.
- Whether the engine can return a split decision at all.

## 7. Known defects left in place

- Starting-year draws: 97 of 97 add a win to one fighter and a loss to the other and a draw to neither; the history says method DRAW with W and L. Separate stage. See DRAW-SEMANTICS1.
- A drawn title defense adds no defense.
- The player is shown "Draw" with no scorecards.
- AI card draws skip the popularity and ranking updates (cc code read).
- The fallback fight path still applies the old rivalry rule whatever the switch says.
- The starting year does not treat winning a vacant title as a belt change; the live hooks do.
- A comment beside the player-path `decision_type` line says non-draw entries are stamped "from the engine-reroll scorecard". That is wrong: the RIVALRY-EARNED1 hook stamps them from the engine's result.

## 8. Observations for later stages

- JUDGES-TWO-ROLLS-OBS1 (measured, 38 player fights at `dcb5dd3`): the player path rolls the judges a second time after the engine has decided. Of 19 player decisions the engine scored 18 unanimous and 1 majority; the result shown was split 14, majority 3, unanimous 2. The fighter's history keeps the engine's label.
- JUDGES-SPLIT-ZERO-OBS1 (measured): the engine returned 0 split decisions in 4,186 decisions across the three paths (majority 55).
- Seen once: the player's week-9 fight ran on an off week while the other eleven fights on that card were discarded; two weeks share one event number (62 for weeks 2 and 3, 66 for weeks 8 and 9).
- The harness player's founding contract read 3 fights remaining before and after a win, a loss and a draw. Whether a player's contract counts down in a real game is not established; cc's cause is a code read.
- LABELS2 counts (ten seeds, week 0): "Dominant" on 90 of 90 champions, 10 of them with 0 defenses; five trait names reach the fighter page from creation templates with no description (Technician 50 holders, Granite Brawler 49, Grappling Savant 45, Freak Athlete 42, Submission Wizard 33); "Iron Chin" and "Freak Athlete" are each both a trait and a badge; trait names do not track the attribute they describe (Iron Chin holders' chin runs 30 to 94).
- Scouting: in a probe loop over 308 fighters every fighter's three strengths and three weaknesses were Strength, Speed and Cardio. What the game's pages pass to scouting is NOT measured.

## 9. Statements filed false

- Architect: "about 20 new rivalries per world per live year". Measured 57.6. The estimate counted only pairs that met twice inside the live year.
- Architect: "one rivalry per fight" as the reading of "Rivalries seeded: 660".
- Architect, repeating cc: "three readers count a draw as a loss". With context read, all three skip anything that is not a win.
- Architect: the forty-seed drop in title changes after recording draws (187 to 163) as a possible effect. 120 seeds: no change.
- cc: the sandbox-1 report's highlight tables, which contradict the script-built table files (examples: heat neutral 73 against 494; two-fight rivalries 574 against 37).
- cc: Gate 4a "PASS" for a player draw in the rivalry build. The real path crashed and the decider was called directly.
- cc: "attached" for two logs that were not attached; "+22/-3" for DRAW-PAY1 (it is +25/-3); the starting-year row "draws +1" in the first draw build report.
- cc: the reader census in the draw checks was a static sort of grep hits, not a runtime count. NOT RUN as asked.
- cc: an "expected" subject for `ab7a029` written into the verification log and attributed to the prompt.
- Not reconciled: rematch-eligible 594, 554 and 594 for the same ten seeds across three harness runs.

## 10. Evidence

- `outputs/rivalry_sb/` - sandbox 1 (rejected) tables and diff.
- `outputs/rivalry_build/` - real-tree build, gates and `_commit.log` for `ab7a029`.
- `outputs/draw_record_p0/` - read-only draw counts.
- `outputs/draw_record_build2/` - 120-seed measurement.
- `outputs/draw_record_build3/` - final build, `_commit.log`, `upload/_verify.log`, post-commit pins.
- Running record: `claude/design_rulings_addendum_2026-12-25.md` in the Project, sections 7 to 19 (not in the repo).
