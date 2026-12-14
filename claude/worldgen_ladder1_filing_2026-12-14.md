# WORLDGEN-LADDER1 filing (2026-12-14)

Code commits: `4296462` (OVR-PURE1, refactor) and `d20bc7c` (WORLDGEN-LADDER1, feat). Both pushed to `origin/main` on 2026-12-14. This file does not deploy anything.

Citation style: every claim is anchored to its artifact by file name plus a quotation of the artifact's line. Line numbers are kept only for the three committed code files (`cage_dynasty_web/game_bridge.py`, `cage_dynasty_web/world_init.py`, `cage_dynasty_web/ovr_pure.py`), each verified at commit `d20bc7c` via `git show d20bc7c:<path> | sed -n '<n>p'` — printed verbatim in `outputs/worldgen_ladder1_build/_cite_check.txt` under "D1 — code-file line-number verification". Citations into any file under `outputs/` give the file name and the quoted line text, no line number.

## Commit anchors

- `outputs/worldgen_ladder1_build/_commit.txt`: `[main 4296462] refactor: OVR-PURE1 — the style-weighted rating formula and its two tables move from GameBridge to cage_dynasty_web/ovr_pure.py; GameBridge._compute_ovr delegates to it. No behavior change: 880 of 880 fighters rate identically on 3 seeds and the five pinned arm hashes are unchanged (outputs/worldgen_ladder1_build/REPORT.md, gates A1 and A2).`
- `outputs/worldgen_ladder1_build/_commit.txt`: `[main d20bc7c] feat: WORLDGEN-LADDER1 — world creation plans roles per division before generating fighters: K draw 15/30/30/17/8 with half of K established, a sport-wide generational draw 12/43/32/9/3/1 capped at 3 per division, ordinary fighters rated 48-76 with ceilings capped at 79 (mix N3, 45/30/25), ratings aimed with the pure formula. Every new world changes; a HEAD-code save loads identically (gate B8). The three pinned arms move by design and are re-pinned in the docs commit that follows. Known and filed there: established fighters can start at 79; the final rating pass runs after the simulated history; starting popularity still follows slot number; the K and G draws are inline and checked on 20 worlds only.`
- `outputs/worldgen_ladder1_build/_commit.txt`: `STEP 3c PASS (HEAD == origin/main == d20bc7c7c42bd034ba05978d10870ed262ba5c95)`.

## Pass 1 gates (STAGE A)

- A1, N > 800: `outputs/worldgen_ladder1_build/REPORT.md`: `- total_fighters = 880 (> 800 required).` and `- equal = 880 / 880, mismatches = 0.` Verdict `- **PASS.**`
- A2, pinned baselines byte-identical: `outputs/worldgen_ladder1_build/REPORT.md`: `- **PASS (5/5).**`
- A3, readers unchanged: `outputs/worldgen_ladder1_build/REPORT.md`: `block pointing at ovr_pure.py at game_bridge.py:7911. 8 call sites total, same count as at HEAD. None of them changed behavior.`

## Pass 1 gates (STAGE B)

- B1 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B1 | total_ai = 5778, role_missing = 0; replacement prospect fires = 74 across 20 seeds | **PASS** (replacement EXERCISED) |`
- B2 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B2 | fighters_with_target = 5778, over_1 = 0, max_abs_delta = 1, mean_abs_delta = 0.417 | **PASS** |`
- **B7 FAIL** (Pass 1): `outputs/worldgen_ladder1_build/REPORT.md`: `| B7 | ranks 1–5 mean **69.71** (band 70.5-73.5, n=900); ranks 6–15 mean **63.53** (band 60-67, n=1800); unranked non-champ mean **58.24** (band 50-60, n=2898) | **FAIL** (ranks 1–5 outside band; other two sub-bands within) |`
- B3/B4/B5/B6/B8/B9/B10 all PASS at Pass 1 — same file, same table.

## Pass 2 gates (post Part T selection = N3)

- B1 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B1  | total_ai = 5773, role_missing = 0; replacement prospect fires = 69 across 20 seeds | **PASS** (replacement EXERCISED) |`
- B2 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B2  | fighters_with_target = 5773, over_1 = 0, max_abs_delta = 1, mean_abs_delta = 0.410 | **PASS** |`
- B7 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B7  | ranks 1–5 mean **71.09** (band 70.5-73.5, n=900); ranks 6–15 mean **63.91** (band 60-67, n=1800); unranked non-champ mean **56.58** (band 50-60, n=2893) | **PASS** |`
- B11 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B11 | HEAD per-seed on seeds 20261114-20261118 in a clean HEAD worktree, serial: [19.619, 19.222, 19.447, 20.034, 19.801] s, mean **19.62 s**. New code per-seed in the working tree, serial: [19.219, 19.990, 18.518, 19.519, 19.508] s, mean **19.35 s**. Budget = 1.25 × 19.62 + 2 = 26.53 s; new **19.35 ≤ 26.53** | **PASS** |`
- B12 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B12 | K draw n = 100,000, max |Δ| across 5 buckets = **0.058 pp**; G draw n = 100,000, max |Δ| across 6 buckets = **0.208 pp**. Both inside 0.5 pp | **PASS** |`
- B13 PASS: `outputs/worldgen_ladder1_build/REPORT.md`: `| B13 | New-code save at week 1 (/tmp/_b13_save/bridge_b13_slot1.json, 5,727,365 B): grep -c wgl_ → **0 hits**; control grep -c potential → **1,878 hits** | **PASS** |`
- B3/B4/B5/B6/B8/B9/B10 all PASS at Pass 2 — same file, same table.

### B7 band note

Gate B7 labels the unranked-non-champion band `50-60` in both passes (`outputs/worldgen_ladder1_build/REPORT.md`: `unranked non-champ mean **56.58** (band 50-60, n=2893)`). Part T's selection rule used `[50, 59.5]` (`outputs/worldgen_ladder1_build/REPORT.md`: `- Qualifiers (ranks 6-15 ∈ [60, 67] AND unranked ∈ [50, 59.5]):`; the rule's own wording is in the Pass 2 prompt, which is not a tracked file). The ruled band is 50 to 59 (project design doc `claude/design_worldgen_ladder_2026-12-13.md` section 2, not yet in the repo). The measured Pass 2 value is **56.58**, inside all three bands.

## _precommit.txt (first pass, 2026-12-13)

- P1 **FAIL** (corrected): `outputs/worldgen_ladder1_build/_precommit.txt`: `P1 VERDICT (corrected): FAIL. world_init.py was touched after 2026-12-13` — the earlier `P1 VERDICT: PASS (world_init.py mtime 2026-12-13 21:00:36 ≤ 2026-12-13 20:48:27)` line in the same file is filed as false-as-written below.
- P2 **FAIL** on the architect's literal rule: `outputs/worldgen_ladder1_build/_precommit.txt`: `18:✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)` is the single `fallback`-containing line; `fight_engine.__file__` resolves inside `cage_dynasty_web/`. Re-gate R2 (below) applies the corrected rule and passes 20 of 20.
- P3 PASS: `outputs/worldgen_ladder1_build/_precommit.txt`: `P3 VERDICT: PASS (PYTHONHASHSEED=0 runs reproduce reference; 4 of 4 runs match)`.
- P4 statement: `outputs/worldgen_ladder1_build/_precommit.txt`: `_b12_draws.py IMPORTS the draw weights from world_init; the single`.
- P5 counts: `outputs/worldgen_ladder1_build/_precommit.txt`: `K_EST below 80: 8 of 276 total K_EST fighters`, and `P5(b) — division-worlds with 0 fighters ≥ 80 at week 0`.
- P7 PASS: `outputs/worldgen_ladder1_build/_precommit.txt`: `P7 VERDICT: PASS (5/5 SAME)`.

## _regate.txt (frozen-tree re-gate)

- PRE PASS: `outputs/worldgen_ladder1_build/_regate.txt`: `PRE VERDICT: PASS (3/3 match)`.
- R1: `outputs/worldgen_ladder1_build/_regate.txt`: `json files written:       20` and `buf  files written:       20`.
- R2 PASS: `outputs/worldgen_ladder1_build/_regate.txt`: `R2 VERDICT: PASS (same_all=True, buf_ok=True, full_ok=True, fb_ok=True)`.
- R3 PASS: `outputs/worldgen_ladder1_build/_regate.txt`: `PASS — 'gates' block equal across v2 and v3`.
- R4 PASS: `outputs/worldgen_ladder1_build/_regate.txt`: `R4 VERDICT: PASS (10 of 10 files match expected hashes)`.
- R5 **NOT EXERCISED**: `outputs/worldgen_ladder1_build/_regate.txt`: `R5 VERDICT: NOT EXERCISED — per the prompt's rule, no refactor; the`.
- R6 recollection: `outputs/worldgen_ladder1_build/_regate.txt`: `RECOLLECTION: At 21:00:36, world_init.py was rewritten by Pass 2's W7 step 'cp /tmp/_wi_stage_b_v2.py cage_dynasty_web/world_init.py' — the Stage-B copy restored after a transient 'git checkout HEAD -- cage_dynasty_web/world_init.py' earlier in W7 …`.
- POST PASS: `outputs/worldgen_ladder1_build/_regate.txt`: `POST VERDICT: PASS (3 of 3 match)`.

## _precommit2.txt (post-Pass-2 checks)

- PRE PASS: `outputs/worldgen_ladder1_build/_precommit2.txt`: `PRE VERDICT: PASS (3/3 match)`.
- C1 PASS: `outputs/worldgen_ladder1_build/_precommit2.txt`: `C1 VERDICT: PASS (every working-tree hit in ovr_pure.py or the game_bridge.py pointer comment; counts above)`. Working-tree hit count: `outputs/worldgen_ladder1_build/_precommit2.txt`: `working-tree hits: 7`.
- C2 PASS: `outputs/worldgen_ladder1_build/_precommit2.txt`: `C2 VERDICT: PASS (import succeeded; each of ovr_pure / world_init / game_bridge resolves to cage_dynasty_web/)`. Dummy env: `outputs/worldgen_ladder1_build/_precommit2.txt`: `Env prep: {'SECRET_KEY': "set to dummy 'c2c-dummy'"}`.
- C3 **NOT EXERCISED**: `outputs/worldgen_ladder1_build/_precommit2.txt`: `C3 VERDICT: NOT EXERCISED (count 0 at week 12 for all three seeds; count 0 at week 40 for seed 20261114). No post-week-0 fighter was created by the generate_fighter path in any of the four runs. Total 0 of 0 new rows to print.`
- POST PASS: `outputs/worldgen_ladder1_build/_precommit2.txt`: `POST VERDICT: PASS (3 of 3 match)`.

## NOT EXERCISED items

- R5 (K and G draws in isolation at the real callable): the draws are inline inside `WorldInitializer.generate_fighters`. `outputs/worldgen_ladder1_build/_regate.txt`: `Each draw is an INLINE statement inside WorldInitializer.generate_fighters:`. Count: 2 (K at `cage_dynasty_web/world_init.py:3408-3409`, G at `cage_dynasty_web/world_init.py:3424-3425`). At `d20bc7c`:
  - `cage_dynasty_web/world_init.py:3408`: `            K = random.choices(`
  - `cage_dynasty_web/world_init.py:3409`: `                [1, 2, 3, 4, 5], weights=list(_WGL_K_WEIGHTS), k=1)[0]`
  - `cage_dynasty_web/world_init.py:3424`: `            G = random.choices(`
  - `cage_dynasty_web/world_init.py:3425`: `                [1, 2, 3, 4, 5, 6], weights=list(_WGL_G_WEIGHTS), k=1)[0]`
- C3 (fighters created after week 0 by the generate_fighter wrap): count 0 at weeks 12 × 3 seeds and at week 40 × 1 seed; `outputs/worldgen_ladder1_build/_precommit2.txt`: `C3 VERDICT: NOT EXERCISED (count 0 at week 12 for all three seeds; count 0 at week 40 for seed 20261114). No post-week-0 fighter was created by the generate_fighter path in any of the four runs. Total 0 of 0 new rows to print.`

## Part T — the three NON_K mix candidates and the selection

Full table (from `outputs/worldgen_ladder1_build/REPORT.md`):

| mix | ranks 1-5 mean (n) | ranks 6-15 mean (n) | unranked non-champ mean (n) |
|---|---|---|---|
| N1 (40/35/25 in 48-57 / 57-66 / 68-76) | 69.89 (450) | 63.08 (900) | 57.0 (1437) |
| N2 (40/32/28 in 48-57 / 58-67 / 69-76) | 70.72 (450) | 64.71 (900) | 57.3 (1431) |
| N3 (45/30/25 in 48-56 / 58-68 / 70-76) | 71.35 (450) | 63.94 (900) | 56.5 (1430) |

Selection rule, as applied in REPORT.md — `outputs/worldgen_ladder1_build/REPORT.md`: `- Qualifiers (ranks 6-15 ∈ [60, 67] AND unranked ∈ [50, 59.5]):` and `- Closest to 72 on ranks 1-5 within [70.5, 73.5]: **N3**`

Selection: `outputs/worldgen_ladder1_build/REPORT.md`: `**SELECTED: N3 — 45% uniform 48-56, 30% uniform 58-68, 25% uniform 70-76.**`

## W5 — measurements (reported at Pass 2, not gates)

- W5.1 — second-pass change at `_add_fighter_to_state`, 3 seeds, by role, N = 865 AI fighters. `outputs/worldgen_ladder1_build/REPORT.md`: `| K_EST | 43  | 7   | 0.000  | 2 |`, `| K_RIS | 25  | 5   | -0.400 | 2 |`, `| NON_K | 797 | 138 | -0.251 | 4 |`. Interpretation, these 3 seeds only: the final rating pass runs after the simulated history; it changed 150 of 865 fighters, by at most 4.
- W5.2 — "worn" cohort (any stat lowered during pre-gen). `outputs/worldgen_ladder1_build/REPORT.md`: `- Cohort size: **93** fighters across the 3 traced seeds.`, `- Mean second-pass rating change on the cohort: **+0.151**.`, `- Raised (change > 0): **13 of 93**.`, `- **Does the second pass raise a worn fighter back to target? Yes, with count 13 of 93**`.
- W5.3 — divisions with zero fighters rated ≥ 80 at week 0: `outputs/worldgen_ladder1_build/REPORT.md`: `**3. Divisions with zero fighters rated ≥ 80 at week 0: 4 of 180.**`

## Champion rating and title changes

- Pass 1 (`outputs/worldgen_ladder1_build/REPORT.md`): `**Champion rating across 180 division-worlds:** n = 180, min = **64**,` and `**Title changes per world (mean of 20):** **8.95**.`
- Pass 2 (`outputs/worldgen_ladder1_build/REPORT.md`): `Champion rating across 180 division-worlds: n = 180, min = **55**,` and `Title changes per world (mean of 20): **10.85**.`

## C4 popularity trend (measurement only; 3 seeds pooled)

Tag: **MEASURED** for the numbers below (3 seeds pooled, a trend); **INFERRED** for the cause.

Inferred cause: the ladder sets each fighter's rating from his role, and roles are placed in random slots, so rating no longer follows slot number for any role. Starting popularity is still set from the slot's tier (`calculate_starting_popularity(skill_tier, amateur_bonus)`). NOT MEASURED: how many low-rated fighters start with high popularity (the tail), and what popularity drives in live play.

Numbers (`outputs/worldgen_ladder1_build/_precommit2.txt`):
- HEAD worktree, n = 877 AI: `Pearson(popularity, overall_rating) = 0.8358`; `mean rating of the 20 most popular fighters: 83.55`; `mean popularity, rated ≥80: 79.576 (n=66)`; `mean popularity, rated <55: 10.066 (n=333)`.
- Working tree (new code), n = 865 AI: `Pearson(popularity, overall_rating) = 0.5872`; `mean rating of the 20 most popular fighters: 81.6`; `mean popularity, rated ≥80: 77.275 (n=40)`; `mean popularity, rated <55: 17.667 (n=270)`.

Read line, in both trees — `outputs/worldgen_ladder1_build/_precommit2.txt`: `    popularity = calculate_starting_popularity(skill_tier, amateur_bonus)`.

## Established fighters landing at 79

Tag: **READ** (code) + **MEASURED** (8 of 8 have target 80).

Code: at commit `d20bc7c`, the K_EST acceptable window for target 80 is `[max(target − 1, bound_lo), min(target + 1, bound_hi)]` with `bound_hi = 85` for K_EST non-gen; the window is `[79, 81]`. The shift lands inside that window; 79 is a valid landing value. Measured: `outputs/worldgen_ladder1_build/_precommit.txt`: `K_EST below 80: 8 of 276 total K_EST fighters`. Of those 8 fighters, 8 of 8 carry `target = 80`.

## Four star-less divisions

Each of the 4 zero-80 division-worlds has a K_EST landing at 79 — `outputs/worldgen_ladder1_build/_precommit.txt`: `found: 4 div-worlds (control: W5.3 said 4 of 180)`.

| seed | division | K | K members |
|---|---|---|---|
| 20261116 | Lightweight  | 1 | K_EST target=80 rating=79 Francisco Garcia |
| 20261117 | Lightweight  | 2 | K_EST target=80 rating=79 Kyle Hooker; K_RIS target=61 rating=61 Jordan Jones |
| 20261120 | Middleweight | 2 | K_EST target=80 rating=79 Shane Crute; K_RIS target=58 rating=59 Tyson Meredith |
| 20261128 | Strawweight  | 1 | K_EST target=80 rating=79 Dennis Wright |

Common cause: K_EST target 80 lands at 79, the low end of the acceptable window `[79, 81]`.

## FALSE AS WRITTEN

- `outputs/worldgen_ladder1_build/REPORT.md`: AW `92.87 s because those 20 runs were batched 4-wide; the same build` and AW `Seconds per new game under the parallel-4-wide batch`. **Corrected:** `outputs/worldgen_ladder1_build/_run_b_all.sh` launches all 20 seeds in parallel then `wait`s once at the end — no `wait`-every-4 throttle — so **Pass 1 was 20-wide**. Verbatim launch region from that file:
  ```
  for S in 20261114 20261115 20261116 20261117 20261118 \
           20261119 20261120 20261121 20261122 20261123 \
           20261124 20261125 20261126 20261127 20261128 \
           20261129 20261130 20261131 20261132 20261133; do
      ...
      SEED=$S OUT=outputs/worldgen_ladder1_build/runs/b_${S}.json ADVANCE=$ADV SAVE_CHECK=$SC \
          python3 -u outputs/worldgen_ladder1_build/_b_run.py \
          > outputs/worldgen_ladder1_build/runs/b_${S}.stdout 2>&1 &
  done
  wait
  ```
  Pass 2's `outputs/worldgen_ladder1_build/_run_pass2_main.sh` has the same shape — all 20 seeds launched with `&`, single trailing `wait`, so **Pass 2 was also 20-wide**. Part T's `outputs/worldgen_ladder1_build/_t_screen.sh` is 10-wide per mix (10 seeds launched together inside `run10()`). Both REPORT.md sentences ("4-wide" for Pass 1, "parallel-4-wide batch" for Pass 2) are false. The 89.59 s mean was recorded under 20-wide contention. An earlier draft of this filing's own 4-wide entry said "the Pass 1 batch was 4-wide (per `_run_b_all.sh` wait-every-4 pattern)" — that sentence is itself false-as-written and is retracted here.
- `outputs/worldgen_ladder1_build/REPORT.md`: AW `be K_RIS 58-72 and surrounded by NON_K), not a defect, but it`. **Corrected:** each of the 4 zero-80 division-worlds contains a K_EST (not just K_RIS) that landed at rating 79; see the four rows in the "Four star-less divisions" table above.
- `outputs/worldgen_ladder1_build/REPORT.md`: AW `N = 20 is the ruled sample; the band held here with margin 0.59 below the ceiling and 0.59 above the floor.` **Corrected:** Pass 2 ranks-1-5 mean = 71.09, band `[70.5, 73.5]`. Margin below ceiling = `73.5 − 71.09 = 2.41`; margin above floor = `71.09 − 70.5 = 0.59`. "0.59 above the floor" is right; "0.59 below the ceiling" should be 2.41.
- `outputs/worldgen_ladder1_build/_precommit.txt`: AW `P1 VERDICT: PASS (world_init.py mtime 2026-12-13 21:00:36 ≤ 2026-12-13 20:48:27)`. **Corrected:** zsh's `[ … \> … ]` test errored (`(eval):19: condition expected: >` appears in the same file), the shell fell through to the else branch and wrote PASS. The real compare in the same file reads `P1 VERDICT (corrected): FAIL. world_init.py was touched after 2026-12-13`.
- `outputs/worldgen_ladder1_build/_b12_draws.py`: AW `world_init so we measure the actual code path, not a copy.` **Corrected:** the script imports `_WGL_K_WEIGHTS` and `_WGL_G_WEIGHTS` from `world_init` and calls `random.choices` from the stdlib on them. The draw statements in `generate_fighters` (at `cage_dynasty_web/world_init.py:3408-3409` and `:3424-3425`) are inline, not callable. B12 measures the weights' distribution, not the code path's call — R5 NOT EXERCISED.
- `cage_dynasty_web/world_init.py:479`: AW (printed from `d20bc7c`) `      # spawn). Written through _add_fighter_to_state into _fighter_data.` **Corrected:** W2 removed those writes. At `d20bc7c`, `cage_dynasty_web/world_init.py:4088-4093` reads:
  ```
  # WORLDGEN-LADDER1 provenance is NOT written into game
  # state. role / generational / target_rating /
  # creating_path live only on the in-memory GeneratedFighter;
  # harness scripts wrap generate_fighter from outside to
  # observe them. Shipped code does not persist test
  # bookkeeping into _fighter_data.
  ```
  The stale comment at `:479` contradicts the active code; left as-is in the commit, filed for LADDER1b.

## Architect-seat statements, false as written

- The architect seat's pre-commit rule for the engine check, PASS only if zero lines contain `fallback` in any case, was wrong as written: world_init's own success line contains the word. The run recorded it as `'fallback' VERDICT: FAIL (expected 0, got 1) (count 1)` (`outputs/worldgen_ladder1_build/_precommit.txt`). The corrected rule, counting lines that contain `fallback` and do not contain `FULL fight engine loaded`, passed 20 of 20 in the frozen-tree re-gate. `outputs/worldgen_ladder1_build/_regate.txt`: `R2 VERDICT: PASS (same_all=True, buf_ok=True, full_ok=True, fb_ok=True)`.
- The architect seat's estimate "twenty worlds at four-wide takes about seven minutes", used in-thread to doubt the gate timestamps, rested on a wrong premise. `outputs/worldgen_ladder1_build/_run_pass2_main.sh` launches all 20 at once (see the FALSE AS WRITTEN entry above).
- The architect seat told Van in-thread that the 92.87 s figure "came from running four at once". That repeated REPORT.md's false sentence without checking the launch script; Pass 1 was 20-wide.

## Ruling on deploy timing

- Van, 2026-12-14 06:49 PST, on the architect seat's recommendation to commit now, build the LADDER1b follow-up and deploy once after it: "sent, your rec. we can wait."
- Not deployed: `4296462`, `d20bc7c`. The Render service was last recorded on `2a31ec9` (project handoff of 2026-12-13); not re-read for this filing.

## Decided by the architect seat (not rulings)

Told to Van in-thread under DECIDE AND TELL; he can overrule any of them.

- Ship with established fighters able to start at 79; the floor of 80 goes to LADDER1b.
- Keep the final rating pass after the simulated history for this ship; it must move before AI growth is turned on, because it would erase growth as it erases wear.
- Ship the K and G draws inline; LADDER1b extracts them so they can be tested on 100,000 draws.
- Leave the stale comment at `cage_dynasty_web/world_init.py:479` for LADDER1b.
- Build the two code commits from the hashed patch files with `git apply --cached`, then check each staged file against the tested file.

## Process finding — W7 `git checkout` on a tracked file

During Pass 2 W7, `git checkout HEAD -- cage_dynasty_web/world_init.py` was run to temporarily revert `world_init.py` to HEAD so `a.patch` could be regenerated against a clean Stage-A tree; the file was then restored via `cp /tmp/_wi_stage_b_v2.py cage_dynasty_web/world_init.py` (recorded at `outputs/worldgen_ladder1_build/_regate.txt`: `RECOLLECTION: At 21:00:36, world_init.py was rewritten by Pass 2's W7 step 'cp /tmp/_wi_stage_b_v2.py cage_dynasty_web/world_init.py'`). The content survived (sha unchanged); mtime advanced to `2026-12-13 21:00:36`. This pattern is fragile: the restore's integrity rests on the private `/tmp/_wi_stage_b_v2.py` copy being written and read correctly. The commit-prompt standing rule `Never run git checkout, git restore or git stash on the three changed files` is the standing fix; future patch regens should use a side worktree (as Part T did with `/tmp/cd-exp-ladder_mix`) rather than mutating the source tree.
