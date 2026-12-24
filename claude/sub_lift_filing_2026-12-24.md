# SUB-LIFT1 filing - submission cut fades with submission skill (2026-12-24)

Code commit: `6e0efdd414be3d0c46ef9cae50d06577d1894a88` (`cage_dynasty_web/fight_engine.py`, 29 insertions). Parent: `984590a4f06ec81a9a2e86d30c0f54e9ef9c13f1`. NOT DEPLOYED when this was filed. Working files: `outputs/sub_lift1_p0/`, `outputs/sub_lift1_p0b/`, `outputs/sub_sandbox1/`, `outputs/sub_lift1_build/` (untracked).

## 1. Van's rulings, in his words

- 2026-12-22: "we can try to tune subs a little. the number of sub attempts and number of sub taps." and "if theres an easy fix there, ill be open to it." (Not rulings; the direction.)
- 2026-12-24 09:43, after the read-only counts: "what is your rec?"
- 2026-12-24 10:58. Asked: "Do you want S2 built at about 21%, replacing November's flat cut for Wrestlers, Ground & Pound and Clinch fighters with one that fades out by submission skill 85?" Answer: "yes. your recs."
- RULED by that answer: the 2026-11-16 submission cut for Wrestler, Ground & Pound and Clinch Fighter (0.45 / 0.4 / 0.5) fades with the fighter's own submission skill: the November value at skill 70 and below, no cut at 85 and above, a straight line between. Every other style's weight is unchanged.
- RULED by that answer (the recommendations it accepted): gate the build on 40 seeds before and after; candidate S3 (attacking from the back) parked as a feature idea; candidate S1 dropped; whether to pull a second lever toward 22% is decided only after a playtest.
- The commit was released by Van sending the commit prompt.
- Not ruled and not touched: the "guaranteed attempt at skill 80+" floor of 2026-11-16; the provisional floor of 60% of BJJ Specialist wins by submission (2026-11-12); the method-mix bands (2026-12-22).

## 2. What the read-only counts showed (Phase 0 and 0b, ten seeds)

Simulated year, 6,470 fights, HEAD `984590a`. Instrument validated: both reference hashes and five pins unchanged with counters installed.

| style | attempts per fighter-fight | lock-in rate | sub wins per 100 fighter-fights |
|---|---|---|---|
| BJJ Specialist | 2.147 | 33.3% | 41.39 |
| Wrestler | 0.744 | 31.3% | 13.14 |
| Ground & Pound | 0.309 | 31.4% | 5.37 |
| Clinch Fighter | 0.249 | 31.4% | 4.32 |
| every striking style | under 0.1 | small samples | under 1.5 |

- Whole pool: 5,279 attempts; 1,714 lock in (32.5%); of lock-ins 57.4% finish (tap 37.9%, sleep 4.3%, joint-lock stoppage 15.2%) and 36.5% are escaped.
- Fighters with submission skill under 60: 0.001 attempts per fighter-fight, on 5,936 of 12,940 fighter-fights.
- 88% of attempts in the simulated year and 90% in live play come from top position.
- Reading: the difference between styles is how often they attempt, not how often an attempt works.
- Time in top control by style (Ground & Pound about 50% of fight time, Wrestler 47%, Clinch 32%, BJJ 30%): an ESTIMATE. The unit of the engine's control counter was not validated.
- NOT MEASURED in either phase: the gates before an attempt (position-secured timers, the skill-tier filter, the style weight). The style weight was then measured by the sandbox control below.

## 3. The sandbox (SUB-SANDBOX1, ten seeds, 26 live weeks, 1,929 fights per arm)

- BASE reproduced KO-BUILD1 step B's independent run exactly (KO 21.15, TKO 20.94, SUB 19.18, DEC 37.69).
- CONTROL, the three weights set to 1.0: Wrestler attempts 0.861 to 1.337 and Ground & Pound 0.402 to 0.753 per fighter-fight; live SUB 19.18 to 20.51. The weights in `fight_engine.py` are wired. Removing the November cut entirely is worth about 1.3 points.
- Second control: changing only the copy of the style table in `fight_integration.py` (`get_style_action_weights`) left both reference hashes unchanged. That copy is dead. It still holds pre-November values (Wrestler 0.9, Ground & Pound 0.6, Clinch 0.7).
- S1 (multiply the three weights by one factor): 20.64% at 2.0, 24.31% at 2.5, 22.77% at 3.0. Not monotonic: run-to-run noise. At 3.0 Wrestler is 1.35 and Clinch 1.5 against Sambo 1.4, which breaks the 2026-11-13 ruling that Sambo sits above a plain Wrestler. Dropped.
- S2 (the fade): 20.71% ending at 85, 20.65% at 75, 21.09% at 72, 19.45% at 70. Chosen: 85.
- S3 (skilled fighters attack more from the bottom): 17.01% at x3, 18.71% at x5, 19.93% at x10. No lift. Parked.
- BJJ Specialist share of wins by submission: 67 to 79% in every arm.

## 4. What the build changed

In `fight_engine.py`, beside the style weights: `SUB_CUT_SKILL_FADE = True`, `FADE_START = 70`, `FADE_END = 85`, and the three style names. In `select_action`, after the style weights are looked up: for those three styles the submission weight becomes the November value at skill 70 and below, 1.0 at 85 and above, a straight line between. With the switch False the old path runs.

## 5. Gates

- Changed-lines hash `8b32c40aebe71ecb50d4e03d985d786599549480210b11da6b74d6b16816b880`, computed by the architect from the uploaded diff and matched by cc before staging.
- Switch off: the five `fcac73c` pins unchanged.
- Switch on: five pins run twice, identical; new values in `claude/pinned_arm_baselines.md`.
- "FULL fight engine loaded" once in each of nine pin logs; no fallback warning.
- Before and after, 40 seeds 20261114-20261153:

| | before | after |
|---|---|---|
| live fights (26 weeks) | 7,706 | 7,711 |
| live SUB | 18.73% | 20.26% |
| live KO | 21.10% | 20.74% |
| live TKO | 21.32% | 21.00% |
| live DEC | 37.72% | 36.88% |
| live draws | 1.13% | 1.13% |
| live round-1 finishes | 18.28% | 19.65% |
| simulated-year SUB | 15.38% | 16.93% |
| simulated-year KO | 20.33% | 19.86% |
| Wrestler sub wins per 100, live | 15.21 | 17.67 |
| Ground & Pound sub wins per 100, live | 5.60 | 7.22 |
| Clinch sub wins per 100, live | 7.34 | 6.86 |
| Clinch attempts per fighter-fight, live | 0.305 | 0.425 |
| sub wins per 100, skill 70-79, live | 13.99 | 14.53 |
| sub wins per 100, skill 80-89, live | 28.93 | 32.99 |
| sub wins per 100, skill 90+, live | 43.20 | 46.88 |
| BJJ Specialist wins by submission, live | 73.74% | 74.80% |

- Live SUB rose in 29 of 40 seeds; mean per-seed change +2.0 points, standard error 0.49 (architect arithmetic on the per-seed table). Per-seed range after: 15.46% to 25.79%.
- Bands (2026-12-22) after, live: KO 20.74 (20-35), TKO 21.00 (15-25), SUB 20.26 (20-30; working range 20-26), DEC 36.88 (at least 30). All inside.

## 6. Things elsewhere that depend on submission attempts (code read by cc, not measured)

- Judge scoring adds a fixed amount to a round's score per submission attempt, locked in or not.
- Corner advice between rounds.
- A post-fight training nudge toward submissions at two or more attempts.
- Career submission-attempt rankings.

## 7. Not covered

- The fight commentary. The player's own fights. How a fight reads. Saves made before this change.
- The execution count (Gate 7) came from an observer outside the engine; that the engine's own branch ran is shown by the outcomes in section 5. No Clinch Fighter with skill 85+ existed in that check's world.
- No Sambo fighter exists in any of the 40 worlds.
- The live figure sits at the bottom of the band; any one world ranges about 15 to 26%.

## 8. Statements filed false

- Architect, 2026-12-24 10:53 and 10:58: live submissions "about 21%" and "20.5 to 21%" after the build. Measured: 20.26%.
- cc, Phase 0: the gates table's "live" column was the whole harness run (simulated year plus live weeks), not live play. Its report's live figures by skill band differed from its own tables file.
- cc, Phase 0b: "BJJ-bottom time 29.9%" - the figure is time on top. A column headed "finish/100ff" was submission wins repeated. Counts tagged "sim" and the chain totals count the simulated year twice.
- cc, sandbox: "S1 K=3.0 is the only arm that lands" - a pick off a noisy sweep. The knockdown column (15.19% of fights) contradicts KO-BUILD1 step B's 34.0% on the same fights. The cause given for S3 ("bottom fighters spam, get swept") was not measured.
- cc, build: Gate 7's table gives Wrestler 85+ as 316 selections and its text gives 272.
