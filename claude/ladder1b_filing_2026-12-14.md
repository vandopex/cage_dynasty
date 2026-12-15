# LADDER1b filing — 2026-12-14

Filed by the architect seat. Sources are named per section; every number here was either recomputed by the seat from raw files or is marked as cc's report. Line numbers are not cited; rows are cited by name.

## 1. What landed

Three commits on `main`, built from hashed patches with `git apply --cached`, path `cage_dynasty_web/world_init.py` only. Released by Van by sending the commit prompt (v2) at about 19:40 PST.

| commit | purpose |
|---|---|
| `816378f87a6ecebe4e0faa81419d3028e3d2044e` | LADDER1b-A, refactor: K and G draws pulled into `draw_k` / `draw_g`; stale comment on `GeneratedFighter.role` corrected. No behavior change. |
| `a2f61203925b179c2f5983b49d4e1c5263593f46` | LADDER1b-B, fix: established fighters are created at 80 or more. |
| `9c26a8e959b963fd4dbaf159c4e0356b9fc85c8f` | LADDER1b-C, feature: starting popularity at world creation follows rating instead of slot number. |

Patch hashes (sha256, `outputs/ladder1b_build/round2/`), computed by the seat from the uploaded files and matched by cc before committing:

- `a.patch` `eabd46a339462562f92f41699a8b9582683f5423ce25a601236a34a01b2e354c`
- `b.patch` `be6b6249f34745e62a2ce9f8a317dc1c54639372cbb6590ec640878d88269d16`
- `c.patch` `45cff5d591d83237a36179ad90a130cc68e40d1db3f63f6642f18e89ff8d9a75`
- `total.patch` `03011048e17c462dc5be08a8c2596f998a497b42152789bb355b1e76947558ac`

After the commits, `git diff 3d1a335 HEAD -- cage_dynasty_web/world_init.py` hashes to the `total.patch` value, and the file's sha256 is `fd40c9710656e50e3a89a34be90834abc2bbb7f806759d4ed77e84f9098836d0` (`outputs/ladder1b_build/commit/_commit2.txt`).

NOT deployed when this was written.

## 2. Ruling

- Van, 2026-12-14 16:11 PST. Question put to him: what should a fighter's starting popularity follow — (1) his rating at creation, (2) his role, (3) leave it on slot number. The seat recommended (1). His answer, in full: "1."
- As put to him: the six starting-popularity bands keep their values; the fighter's rating picks the band instead of his slot. Stated cost: an unknown killer or a famous journeyman at week 0 only comes from the simulated history, never from creation.
- Van had no earlier ruling on starting popularity.

## 3. Decided by the architect seat under DECIDE AND TELL (not rulings; told to Van the same day)

1. Rating cut-offs: 80 and up elite, 70 to 79 top, 58 to 69 good, 52 to 57 average, under 52 developing. Picked from three sandbox candidates by a rule fixed before the run. The pick is a near-tie (section 5.3).
2. Replacement prospects keep the old behavior (band of the tier they are passed). The seat first decided the opposite and reversed it (section 8.2 c).
3. Floor of 80 for established fighters treated as a minor fix.
4. The lower bound of 80 in the end-of-creation rating pass was added by cc unasked. Kept because it was shown to fire (section 6.3). It is an after-the-fact bound, not a fix at creation.
5. Slot number still sets `skill_tier`, which still centres the raw attributes and picks the age range passed in. Left alone.
6. Stars rated 80 and up now average more popularity than before the ladder (section 5.4). Left alone.

## 4. Phase 0 (read-only, 3 seeds; `outputs/ladder1b_p0/`)

Recomputed by the seat from the six raw files; cc's counts in its sections (c) and (d) reproduce.

| measure | before the ladder (`7602b06`) | ladder (`3d1a335`) |
|---|---|---|
| correlation, popularity and rating, at creation | 0.76 | 0.00 |
| the same at week 0 | 0.84 | 0.59 |
| mean week-0 popularity, rated under 55 | 10.1 | 17.7 |
| rated 75 to 79 | 61.7 | 45.7 |
| rated 80 and up | 79.6 | 77.3 |
| rated under 55 with popularity 50 or more | 0 of 877 | 6 of 865 |
| rated 80 or more with popularity under 40 | 1 of 877 | 6 of 865 |
| fighters in slots 0 to 2 rated under 60 | 1 of 81 | 35 of 81 |

- READ (cc, not exercised): popularity is read by the ranking sort (fourth key), the first-champion sort, matchmaking weight, the camp sign score, the Star Factory refusal, card-slot scoring and the main-event requirement, the Hall of Fame score, and display. The purse multiplier reads the player's own fighter.
- The Phase 0 harness discarded its output, so its logs are empty and the engine line was never seen for those six runs. Every later run was checked (section 7).

## 5. Build measurements

### 5.1 Gate 0, `3d1a335`, 20 seeds (cc's report, `outputs/ladder1b_build/REPORT.md`)

- Established fighters: 276. Below 80 at creation: 20, all aimed at 80. Below 80 at week 0: 8. Of the 20, 14 were lifted to 80 or more by the end-of-creation pass and 6 stayed below.
- Cause, measured by cc: the aiming loop stopped when within 1 of target, so 79 was accepted for a target of 80.
- Age at creation by role: established 26 to 31 (median 28), rising 20 to 25 (median 23), ordinary 21 to 34 (median 27). Conforms to the design.
- READ: `generate_fighter` has two callers in the web tree, the world-creation loop and `_spawn_replacement_prospect`. `calculate_starting_popularity` has one caller, `generate_fighter`. The three other importers of `FighterGenerator` (amateur.py, game_bridge.py, game_start.py) do not call `generate_fighter`.

### 5.2 Reference curve, `7602b06`, 10 seeds, 2,898 fighters (recomputed by the seat from `round2/_rows.csv`, sha256 `13d132caa5b09aa23ce50ebe343387d13cc1765474a8f8ed346ded6bdea20f32`)

Week-0 mean popularity by week-0 rating: under 55, 10.32; 55 to 64, 24.19; 65 to 74, 44.79; 75 to 79, 61.44; 80 and up, 80.13.

### 5.3 Sandbox, three candidates at `3d1a335`, 10 seeds (recomputed by the seat)

| candidate | under 55 | 55-64 | 65-74 | 75-79 | 80+ | sum of gaps | r at creation | r at week 0 |
|---|---|---|---|---|---|---|---|---|
| T1 (80 / 72 / 64 / 56) | 8.53 | 18.07 | 42.28 | 56.28 | 87.98 | 23.42 | 0.8997 | 0.8484 |
| T2 (80 / 70 / 58 / 52) | 10.18 | 23.50 | 44.29 | 55.46 | 86.92 | 14.09 | 0.9013 | 0.8476 |
| T3 (80 / 72 / 60 / 52) | 9.82 | 21.79 | 41.97 | 58.10 | 87.41 | 16.33 | 0.8879 | 0.8418 |

- Rule fixed before the run: lowest sum of gaps wins, a tie within 1.0 goes to T2, winner needs r at creation of 0.60 or more. T2 won.
- Near-tie: on the final build T2 scores 17.48 (section 5.4). T1 and T3 were not re-run on the final build, so T2 against T3 is not distinguished there.
- All three candidates: 0 fighters rated under 55 with popularity 50 or more, 0 rated 80 or more with popularity under 40.

### 5.4 Final build (the committed code), 10 seeds, 2,868 fighters (recomputed by the seat)

| week-0 rating | n | mean popularity | reference | gap |
|---|---|---|---|---|
| under 55 | 869 | 10.21 | 10.32 | 0.11 |
| 55 to 64 | 850 | 22.86 | 24.19 | 1.33 |
| 65 to 74 | 800 | 44.39 | 44.79 | 0.40 |
| 75 to 79 | 210 | 54.08 | 61.44 | 7.36 |
| 80 and up | 139 | 88.42 | 80.13 | 8.29 |

- Sum of gaps 17.48. Correlation at creation 0.9005 (reference 0.7464); at week 0 0.8457 (reference 0.8396).
- Rated under 55 with popularity 50 or more: 0 (reference 0). Rated 80 or more with popularity under 40: 0 (reference 2).
- World-creation fighters: 2,836, every one inside the band for his rating (elite 139, top 689, good 864, average 642, developing 502).
- Replacement prospects: 32, all with creation popularity 5 to 12. 21 of them are rated 52 or more, so the old band is demonstrably in force for them.
- Established fighters: 139 in these 10 seeds, 0 below 80 at creation, 0 below 80 at week 0.
- Trend, not acted on: fighters rated 80 and up have median week-0 popularity 96 (reference 85). Fighters at the cap of 100: 66 of 2,868 (reference 62 of 2,898). The 80-and-up group is smaller on the ladder (139 against 208).

## 6. Gates

### 6.1 Stage A (cc's report)

- A1 PASS: 20 of 20 world digests and 5 of 5 pinned arm hashes identical to Gate 0.
- A2 PASS: 100,000 draws from each callable, imported from the module; largest gap to the weights 0.283 points.
- A3 PASS: in one real new game the K callable ran 9 times and the G callable once.

### 6.2 Stage B (cc's report)

- B1 PASS: established fighters below 80 at creation, 20 of 276 to 0 of 276.
- B2: 48 fighters have a different creation rating from Gate 0. 20 are the established fighters moving 79 to 80, all made by the world-creation loop. 28 are replacement prospects (Round 2, R6).
- B3 PASS: the thirteen WORLDGEN-LADDER1 gates re-run on the Stage B tree, all PASS. Band means: ranks 1 to 5, 71.29; ranks 6 to 15, 63.92; unranked non-champions, 56.51.
- Week 0, established fighters below 80: 0 of 276 (8 of 276 at Gate 0).

### 6.3 The end-of-creation bound (Round 2, R3; cc's report)

- Over 20 seeds the new lower bound of 80 changed 5 ratings in that pass.
- With only that edit removed, 3 established fighters are below 80 at week 0.
- Kept. It extends a pass already filed as an output correction in the WORLDGEN-LADDER1 filing and goes when that pass is reworked.

### 6.4 Stage C

- C1 as first written: FAIL. 383 of 865 fighters on 3 seeds differed on a creation field other than popularity. The gate was unreachable (section 8.2 b). cc stopped and did not adjust it.
- C1b, the replacement: PASS. A harness-only instrument makes the popularity draw use the main random stream as the Stage B tree does. With it, the final tree matches Stage B on every creation field except popularity: 0 differences, 3 seeds.
  - Control 1 PASS: the same instrument against the Stage A tree shows 11 differences, and the established fighters among them are exactly the 4 that B2 lists at 79 to 80 on those seeds. The other 7 rows are not itemised in the report.
  - Control 2 PASS: instrument off reproduces the 383.
  - Cannot exercise: replacement prospects; anything after creation.
- Measured by cc, 100,000 draws per band: the popularity draw uses about 2.00 main-stream words for the elite, top, good, developing and novice bands and about 1.45 for the average band.
- C2 PASS: section 5.4.
- C3 PASS: section 5.4.
- C6 PASS: no env switch and no `wgl_` key added by the diff or present in a new save.

### 6.5 Commit gates (`outputs/ladder1b_build/commit/`)

- G2 as first written: FAIL (`_commit.txt`). Eight nicknames differed between a load under `3d1a335` and a load under the new code. They also differ between two loads of unchanged `3d1a335`.
- G2 rewritten: PASS (`_commit2.txt`). A save written by clean `3d1a335` (sha256 `775e4267032bb1eb6f6032554554b38e489f5ba74502cdbfc1fd788217bd94e9`) loads with 0 differences on 19 of the 20 fields compared, 286 fighters. The twentieth, nickname, is excluded. The 20 fields, popularity and overall_rating among them, are listed in `_commit2.txt`. Whether those 20 are every saved fighter field is NOT SHOWN.
- G3 as first written: FAIL (`_commit.txt`). Its premise was false (section 8.2 d).
- G3 rewritten: PASS (`_commit2.txt`). The file hash was stamped before and after the pin run and the five pin hashes equal the Round 2 values.
- Earlier old-save checks compared 4 fields (Round 1), 22 (Round 2) and 21 (commit v1). The differing counts were not reconciled; only the commit v2 list of 20 is on file.

## 7. Instruments

- Engine line: every log has "FULL fight engine loaded" exactly once and no fallback warning — Stage A 20 of 20, Stage B 20 of 20, Gate 0 20 of 20, reference 10 of 10, each sandbox candidate 10 of 10, Stage C 20 of 20, Round 2 final 10 of 10 (cc's counts).
- Run width: every seed-loop script batches 4 at a time (Round 2, R8, quoted script lines).

## 8. Statements filed false or unsupported

### 8.1 cc's

a. Phase 0 report: the low-rated popular fighters were "sometimes shifted to 49-54 by the simulated history's chin erosion". FALSE. All six were created at 50 to 53; no rating on the ladder moved more than 2 points between creation and week 0 in those three seeds.
b. Phase 0 report: slots 0 to 3 are the elite tier. FALSE. Its own quoted code puts slot 3 in the top tier.
c. Round 1 report: "No rating is bumped after the fact." UNSUPPORTED for the second edit in `b.patch`, which is an after-the-fact bound (section 6.3).
d. Round 1 report: the elite, top, good and developing bands draw once with no rejection. FALSE (section 6.4, measured). The mechanism it named, variable use of the stream, stands.
e. Round 1 report: runs were "10-wide per candidate" with "each batch 4-wide inside". SELF-CONTRADICTORY. The scripts batch 4 at a time.
f. Round 1 report: the 28 downstream rows come from established fighters who "win marginally more, retire marginally less". NOT MEASURED. Measured: all 28 are replacement prospects.
g. Round 1 report, Gate C5: "0 of 0 outside callers". MISLEADING. Its own caller list has `_spawn_replacement_prospect`, which is outside the world-creation loop.
h. Round 2 report: the pins equal Round 1's because "Stage C's call-count invariant is preserved". UNSUPPORTED and at odds with the C1 finding. Measured: none of the five pin files contains the word popularity or the ids of the three replacement prospects of the pinned world.
i. Round 2 report: the 8 nickname changes are "Ship #48 NICKNAME-BACKFILL firing during load". NOT MEASURED. Measured only: the nicknames of 8 fighters differ between two loads of unchanged code.
j. Round 2 report: the move from 14.10 to 17.49 "reflects the R1 replacement-prospect carve-out and tree differences". NOT MEASURED.
k. Commit v1 output: "G2 VERDICT: PASS by the Control + explicit-FAIL-condition reading." The gate FAILED as written. It was rewritten and re-run; no reading was chosen by Van.
l. Commit message of `9c26a8e`: "pinned arms move". Supported against `3d1a335`. Whether Stage C moved them relative to Stage B was not reported when this was written.

### 8.2 The architect seat's

a. The 15:55 handoff called all four LADDER1b items minor fixes. The popularity item changes numbers the player sees and was brought to Van as a real split.
b. Gate C1 required every creation field except popularity to be unchanged. Unreachable: a different band changes how much of the random stream the popularity draw uses.
c. Told Van the change would reach "amateur signings and replacement prospects". Wrong on the facts (amateur paths do not call `generate_fighter`) and wrong as a decision for replacement prospects; reversed in Round 2.
d. Commit gate G3 v1 assumed identical pins were only possible with no replacement prospect rated 52 or more in the pinned world. FALSE. The world has two; the pin files do not record them.
e. Commit gate G2 v1 required zero differences without allowing for a field that differs between two loads of the same code.
f. Told Van cc had said "three of the bands never redraw". cc had said four.
g. The 15:55 handoff: "8 of 276 start at 79, all aimed at 80." The 8 is the week-0 count. Six of the 8 were created at 79 with a target of 80; the targets of the other two were not reported. At creation the count is 20, all aimed at 80.

## 9. Not measured, not exercised, known limits

- Live play: main events, AI signings, Star Factory refusals, ranking tie-breaks. Nothing in this build measures them.
- The pinned arms carry no popularity field, so they cannot see a popularity change directly.
- Replacement prospects' creation fields under C1b.
- Nickname behavior on load: differs between loads on 8 of 286 fighters in one save. Cause, and whether a player sees it, NOT MEASURED.
- Stage A's "no behavior change" rests on identical digests and pins, not on live-play probes.

## 10. Pinned arms at `9c26a8e` (two identical runs in Round 2 and a third at commit time on the same file hash)

| arm | file | sha256 |
|---|---|---|
| ai40 | snap | `3fe3cac43cc4ef3273d56d8da5a5107841509349bf52b7dbaa5e4daa770c2e37` |
| neg | snap | `7932ab94f1a464f914c9a8c8a472a38892cf092763bd21e1d839a9ca55426aaa` |
| neg | bal | `1fc84ce8f63c8b165d1f6c12377839a740df71d1c0f4fbdb48d41da2f8a7c59a` |
| offer | snap | `32ca5056bd4becac858f998a3f2f59ee36dfecdd125276b5b5dc9dec6788a7ed` |
| offer | bal | `db10e49a2d4e3d2c596ab5c4a8fb1e00ce71c7dbf17323a215f21cfcfdae17a8` |

Values at `3d1a335` are kept in `claude/pinned_arm_baselines.md` as superseded.
