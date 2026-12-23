# KO-BUILD1 filing - real knockouts (2026-12-22)

Continues `claude/ko_tko_filing_2026-12-21.md`. Code commit: `fcac73c4c8b74a9081a864ab3acd934392bf5664`. Not deployed when this was filed.

## 1. Van's rulings, 2026-12-22, in his words

- 06:36 PST: "Somewhere close to that mix. Let's say  Ko 20 to 35  Tko 15 to 25  Sub 20 to 30  Rest can be decisions with rare draws... Pushback?  Accept everything else". Bands: KO 20-35%, TKO 15-25%, SUB 20-30%, decisions the rest, draws rare. "Everything else" was: knockdowns follow how hard the strike lands; knockdowns only from strikes on the feet. These replace the 19-26% submission band of 2026-12-21 and the September mix (KO ~22 / TKO ~16 / SUB ~20 / DEC ~40).
- 07:27: "We can work with the low ends. Where appropriate." and "Let's add the decision never below 30%."
- 14:53: "yes to table." Working ranges inside his bands, judged as: inside the range passes; outside it but inside his band is reported and goes ahead; outside his band stops.

  | | aim | working range | his band |
  |---|---|---|---|
  | fights with a knockdown | 35% | 30-40% | 30-40%, up to 45% brought to him |
  | KO | 22% | 20-26% | 20-35% |
  | TKO | 17% | 15-22% | 15-25% |
  | SUB | 22% | 20-26% | 20-30% |
  | DEC | 38% | 33-45% | 30% floor |
  | draws | 1-2% | under 3% | "rare" |

- 16:31: "F2, i dont mind a few more upsets. I think this would casue a few more." F2 = a knockdown can put the fighter out cold.
- 17:22: "we can go with your recs." Sent with the KO-SANDBOX4 files. Read by the architect seat as yes to the two pending riders (ranges judged on live play with the starting year reported beside it; weight classes get a direction only, heavier divisions finishing more by strikes) and to the build aims. He was told that reading the same minute and has not struck it.
- 18:38: "submissions are fine:". Read as: live submissions near 17-18% do not hold up the knockout build. His 20-30% band was not rewritten.
- 19:14: "we can try to tune subs a little. the number of sub attempts and number of sub taps." and "we can lock in division move limit for now. there have been some close to 3 title holders in the present, but its rare, and its not worth time write now." Submission lift: its own stage after knockouts. Division moves, for now: one division per move, at most two belts at once, a career drifts further only one step at a time.
- 19:17, on the submission lift: "sounds good. if theres an easy fix there, ill be open to it." Not a ruling on any fix.

## 2. The sandboxes (worktrees off `071e726`; nothing committed from them)

Recorder validated in every round against the untouched game, seed 20261114: simulated rows `f1ffe914c14b23281f05b1f57d2ce0a23e71d0dfed022f249ba8bf0e78dbc5e0` (1,319), live 12 weeks `35e4198a8fd5d22697ce03d0436367370b2aa1491d5df0edca3f4f251786788b` (138), each equal with and without the recorder. KO-SANDBOX1 printed no hashes and is not a basis for anything.

- KO-SANDBOX1: three candidates. K2 (bombs from any head strike) tops out near 13% knockdown fights: dropped. KO/TKO columns void (the unchanged game read KO 14%; a tally error).
- KO-SANDBOX2: K1 (lower the damage line) and K3 (flat chance scaled by power). Both reach 29-42% knockdown fights; neither makes knockouts (KO about 1%); the dropped fighter gets "knocked down" by ground strikes; a knockdown ends the fight in that round in about a quarter of knockdown fights. K3 dropped by Van's 06:36 ruling.
- KO-SANDBOX3: A (K1 + feet only), F1 (referee quicker after a knockdown), F2 (out cold at the knockdown), F3 (both, run at full strength, not half each as scoped). Live KO: F1 4.8%, F2 19.0%, F3 16.7%. Room for KOs was made by cutting the general stoppage steepness from 0.90 to 0.25, which also cut ground-and-pound finishes. Rocked moments in about 75% of fights, because the rocked roll shared the knockdown line.
- KO-SANDBOX4: G = F2 + a separate rocked line + steepness back at 0.90 + a standing-only stoppage multiplier. Ten live seeds: KO 24.4%, TKO 19.0%, SUB 17.0%, DEC 38.4%. The unchanged game on ten live seeds reads SUB 20.6% (five seeds had read 22.6%).
- KO-BUILD1 Phase 0 (read-only): leg-kick TKOs at 3.6% of fights under G against the D12 ruling of about 1%; body TKOs down by about three quarters. Reading, later supported by step C: the standing multiplier cut body-shot stoppages with everything else, and the leg-kick finish does not go through the stoppage check at all.

## 3. The build (`fcac73c`)

Steps: A, mechanism in the real tree with every dial at its old value; B, values fitted on live play; C, proofs and one comparison; commit.

What changed, `cage_dynasty_web/fight_engine.py` and `cage_dynasty_web/fight_integration.py`:

- `KD_HEAD_AMOUNT_T` 12 -> 1.0: a head strike of this much damage can knock down. The chance still rises with the damage.
- `ROCK_HEAD_AMOUNT_T` 2.0: rocked has its own line.
- `KD_FEET_ONLY` True: knockdowns only when the fighter is standing or in the clinch. A caller that does not pass the position counts as standing.
- `KO_OUT_COLD_BASE` 0.9: at a knockdown, chance 0.9 x (striker power / 70) x (damage / 10) / ((chin / 70) x (health / 100)), capped at 0.95, that he is out. A hit sets health to zero; the existing stoppage check ends the fight as a KO.
- `STAND_STOP_MULT` 0.1: stoppage chance multiplied when the fighter is standing or in the clinch and the finishing strike is to the head.
- `FINISH_LEG_KICK_ACCUM_THRESHOLD` 6 -> 10: the narrated engine's leg-kick TKO chance is (kicks absorbed - this) x 0.02. "Legs compromised" reads a separate literal 6, untouched.
- Striker power and on-feet reach `apply_damage` as arguments.

Old behaviour is restored byte-identical by 12, 12, False, 0.0, 1.0 and threshold 6.

## 4. Gates and measurements

- Step A, all dials at old values: both reference hashes above and the five `ea5dee6` pins reproduced (raw hashes printed in step B step 1; gate files newer than both source files).
- Measured, ten seeds, old -> new, live 26 weeks (1,904 and 1,929 fights) / simulated year (6,481 and 6,470 fights):

  | | live | simulated |
  |---|---|---|
  | fights with a knockdown | 4.7 -> 34.0% | 5.0 -> 33.9% |
  | fights with a rocked moment | 4.5 -> 53.1% | 6.2 -> 52.5% |
  | KO | 0.95 -> 21.15% | 0.59 -> 20.12% |
  | TKO | 33.0 -> 20.9% | 30.5 -> 19.8% |
  | SUB | 20.6 -> 19.2% | 16.5 -> 15.2% |
  | DEC | 43.1 -> 37.7% | 50.2 -> 43.5% |
  | draws | 2.4 -> 1.0% | 2.2 -> 1.3% |
  | leg-kick TKO, of all fights | 0.74 -> 1.14% | 0.79 -> 1.04% |
  | body TKO, of all fights | 4.15 -> 3.42% | 3.21 -> 3.45% |
  | ground-and-pound TKO, of all fights | 9.8 -> 8.0% | 9.5 -> 8.3% |
  | dropped fighter lost | 74 -> 88% | 77 -> 85% |
  | higher-rated fighter won | 71.9 -> 74.3% | 75.8 -> 73.6% |
  | round-1 finishes | 3.0 -> 10.8% | 3.0 -> 10.9% |
  | heavyweight KO share / other divisions | 21.9% / 21.1% | 23.4% / 19.8% |

- KO wins per 100 fighter-fights by power (under 70 / 70-84 / 85+), live: 8.1 / 15.4 / 19.8. KO losses by chin (under 60 / 60-79 / 80+), live: 12.6 / 8.5 / 7.0.
- Executed: out-cold rolls 5,588, hits 2,912; standing multiplier applied on 161,195 checks; 269,749 grounded knockdown rolls refused. Every out-cold fighter lost, by KO: 1,260 simulated fights, 392 live.
- Standing multiplier off against on, ten live seeds: standing head TKO 12.30% against 8.35% of fights; body TKO 1.67% against 3.42%; total TKO 22.8% against 20.9%; KO 20.3% against 21.2%. The multiplier is also what keeps body-shot finishes near the old level.
- Architect's own count on one new-game world (seed 20261118; 642 simulated, 188 live fights; ONE WORLD, trend only): knockdown fights 228 / 63; of those, 127 / 36 ended out cold; in the rest the dropped fighter won 43 / 15 times. All knockdowns standing or in the clinch. Recorded striker power equals the opponent's power on every knockdown.
- At the shipped values, seed 20261114: simulated rows (1,307) `bb2cec34d23864d58de37b7d2a95bd3b56ccbf11e0c4c207d49af3fceb836cbd`; live 12 weeks (148) `34b3699e72edcc4a0caf5f5bae388435eb32d8fa53a73324bfe6bf8b6fceb46f`. Re-run after the last edit, before the commit: equal.
- Save and load at week 0 and week 12, three seeds: 0 differences (the script prints shortened hashes; the comparison is the script's). `tools/check_creation_numbers.py` passes, 130 entries.
- New pins: see `claude/pinned_arm_baselines.md`. Run three times (twice in step B, once after the last edit): identical.
- Commit: changed-lines hash `a9624727068eb27d8af33ccc1d7930a424011a90605a86f30e28156d250455c1`, published by the architect seat before cc made the last edit and equal on the commit; 103 insertions, 34 deletions; message sha256 `0a8af27748ca308e49fa23ec48085b554def53afabba92e41c1a5dd422156e7a`. Released by Van sending the commit prompt. Pushed; HEAD == origin/main.

Thresholds crossed far more often, old -> new, ten simulated + ten live seeds (DIAL-DEPENDENTS-RULE1): unanswered shots 1+ 11,518 -> 153,520; unanswered shots 2+ 2,272 -> 66,594; rocked with unanswered shots in the stoppage context 1,166 -> 17,903; rocked shots 2+ 2,131 -> 63,247; rocked and unanswered 2+ 205 -> 8,299; finish with a knockdown in the context 762 -> 5,567; two knockdowns in a round 2 -> 53 (from round 2 on: 2 -> 51); chin erosion at its cap 0 -> 34; strikes on legs that have absorbed 6+ kicks 15,224 -> 31,849. Their effect on results is inside the shares above. Their effect on commentary was not measured.

## 5. Not measured

- The player's own fights. Commentary. A save made before this commit opened on the new code. Any fight run outside the narrated engine.
- Whether the starting-year / live gap (submissions about 15% against 19%) has a cause.

## 6. Known and left

- `fight_engine.simulate_fight` has its own copy of the leg-kick ramp with a literal 6, and its two `apply_damage` calls pass no position (they count as standing). Whether the game ever runs that loop: not measured.
- Corner stoppages: 0 in 1,929 live fights, with the two-knockdowns-in-a-round line crossed 51 times.
- Live submissions 19.2%, under the 20% band; accepted by Van for this stage; a small lift is the next stage.
- Heavyweight KO share flat in live play.
- On the biggest strikes (12+ damage) the out-cold chance reaches its 0.95 cap for any chin; chin still lowers the knockdown chance itself.
- Rocked moments 53% of fights against the architect's aim of 45-50%. No rocked rate is ruled.
- Three knockdown fights in five end with the dropped fighter out cold (408 KOs against 655 knockdown fights, live).

## 7. Statements filed false or corrected

- cc, KO-SANDBOX2, 3, 4 and Phase 0 reports: the chin, power and composure wiring flags are "at repo defaults (OFF)". FALSE. Measured in step A: all three read True in the simulated year and in live play; 133 of 141 simulated and 12 of 13 live knockdown rolls used a chin multiplier other than 1.0.
- cc, KO-SANDBOX1: KO 14.2% simulated and 14.8% live for the unchanged game. FALSE: a tally error; 0.59% and 0.63%.
- cc, KO-SANDBOX2 report: retyped table cells differ from its saved table (K3 live knockdown fights 27.48% in the report, 28.93% in the table). The saved table stands.
- cc, KO-SANDBOX4: "the rocked band 45-50% cannot be reached". FALSE: it tried lines 3 to 16 only; line 2.0 gives about 50%.
- cc, KO-SANDBOX4: seven crossing counters "read zero in every arm". Not shown; the step B recorder shows them firing in the old game, the new game or both.
- cc, KO-SANDBOX3 and 4: the body-damage counter read 0 "because fights end sooner". Contradicted by arm G (ends sooner, read 6). The cumulative body branch fires about 6 times in 13,000 fights; body TKOs come through the stoppage check.
- cc, Phase 0: leg-kick TKOs rose because "more fights reach the compromised-legs state". Not shown: the counter counts strikes, not fights.
- cc, step A report: the five pins after the edit were typed in shortened form. The raw hashes were printed in step B and are equal.
- cc, step B: changed a threshold where the prompt asked for the leg-kick chance. Kept: the threshold feeds only that chance (step C grep).
- cc, sandbox diffs: deleted existing comments; the comment "the SAME roll draws" was false for a grounded fighter. Not ported.
- Architect, KO-SANDBOX1 prompt: long enough that cc lost its measure list. KO-SANDBOX2 prompt: dropped "per fights that band took part in", so its power and chin rows were not usable.
- Architect, 2026-12-22 16:14, to Van: upsets rise 3-4 points in live play under F2. Not borne out on ten live seeds: the higher-rated fighter's win share rose (71.9 -> 74.3%); it fell about 2 points in the simulated year.
- Architect, step A prompt: accepted `(not KD_FEET_ONLY or on_feet)`. With the switch on that treats a caller that passes no position as grounded. Found in the step C diff read; fixed in the commit.
- Architect, steps A and B, KO aim: tuned on the simulated year where live play is the ruled judge; live landed at 24-25% twice before step B fitted on live play.
