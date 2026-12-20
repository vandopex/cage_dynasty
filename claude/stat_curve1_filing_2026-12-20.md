# STAT-CURVE1 filing - stats above 90 count for half at creation (2026-12-20)

Code commit: `60c98875478d1bdb147adb08ff36903474d3d1a4` (parent `bc46631`), pushed to origin/main 2026-12-20. Not deployed when this was written. Evidence folders: `outputs/stat_curve1/` (sandbox), `outputs/stat_curve1_build/` (round 1), `outputs/stat_curve1_build_r2/` (round 2), `outputs/stat_curve1_commit/`.

## 1. What changed

- World creation and replacement prospects only. Amateurs and the nine setup prospects are untouched.
- A creation stat is the rolled value up to `WORLD_CURVE_KNEE` (90). Above it each rolled point counts for `WORLD_CURVE_RATE` (0.5). Then the value is rounded and limited to 20 and 99. Both entries are in `cage_dynasty_web/creation_bands.py` and on the register page.
- The curve and both limits are applied once per stat, after the style template. Before this commit the limits were applied in `generate_attributes` and again at the end of the template step.
- Recovery reads cardio limited the old way (hard 99), and power reads strength limited the old way, so their own rolls are the same as before the commit.
- Power's final value still honours `POWER_CLAMP_LO` and `POWER_CLAMP_HI`.
- Four files: `cage_dynasty_web/creation_bands.py`, `cage_dynasty_web/world_init.py`, `claude/creation_bands_register.md`, `tools/make_creation_register.py`. 82 insertions, 24 deletions.

## 2. Van's rulings, in his words

- 2026-12-18 23:18 PST, after playing the first save on the new creation rules: "i think there might be a bit too many 99. can i make those harder to get? but all the other numbers are great."
- 2026-12-19 06:25 PST, asked "Which strength do you want built: A, B or C?" (A = knee 92, half; B = knee 90, half; C = knee 90, a third): "B"
- Release: Van sent the commit prompt.

Decided by the architect seat and told to Van, not ruled by him: one application after the template; recovery and power shielded; its own commit, separate from the rankings work.

## 3. Measured (ten seeds 20261114 to 20261123, PYTHONHASHSEED=0)

Before is `bc46631`; after is the committed tree. Source: `outputs/stat_curve1_build_r2/gates/h7_table.json` unless named.

| | before | after |
|---|---|---|
| stats at 99 per world | 58.6 | 14.9 |
| stats at 96 to 98 per world | 31.4 | 23.8 |
| stats at 90 to 95 per world | 105.6 | 154.4 |
| established fighters with 1+ / 3+ / 5+ stats at 99, per world | 12.3 / 6.6 / 2.5 | 7.6 / 0.8 / 0.2 |
| established mean rating at creation | 82.49 | 81.83 |
| established mean rating at week 0 | 83.12 | 82.37 |
| established under 80 at creation | 23.4 percent | 24.8 percent |
| established under 80 at week 0 | 19.3 percent | 21.4 percent |
| fighters rated 80+ per world | 14.4 | 13.4 |
| fighters rated 90+ per world | 1.0 | 0.7 |
| median power among fighters rated 80+ | 80.0 | 80.5 |
| simulated-year KO or TKO / submission / decision | 33.9 / 15.9 / 50.2 | 34.1 / 15.5 / 50.3 |
| champions holding a 99, of 90 | 64 | 43 |

Gates:

- Pre-limit values identical before and after for all 19 stats: 53,276 cells, 0 mismatches (`gates/h1_h4.json`, H1).
- Final creation value equals the helper applied once to the post-template value: 53,276 cells, 0 mismatches (H3-G3).
- Every cell whose full pre-limit value is 90 or less equals its value before the commit: 51,397 cells, 0 mismatches, with 14 cells exempted (section 4).
- No positive template change left a stat lower than before the template: 0.
- Template change identical before and after on every cell where the old limits did not fire: 5,611 cells, 0 mismatches; 66 and 101 cells left out for the two stated reasons (`outputs/stat_curve1_commit/gates/step3_h2_corrected.json`).
- Dials wired: rate 0.3334 gives 28 stats at 99 in ten worlds against 149; knee 95 gives 319. `POWER_CLAMP_HI` 97 gives 0 creation powers above 97 against 1.
- Amateur generator alone: same hash before and after; a planted change alters it. Setup prospects on seed 20261114 identical.
- Save then load, three seeds: 0 differences. 26 live weeks: no exception.
- Sandbox worktree B applied the curve twice on 151 stats of 339 template fighters (`outputs/stat_curve1_build_r2/sandbox_b/`); the committed build applies it once.
- Live play at the top on `bc46631`, seeds 20261114 to 20261116, 52 weeks, no player actions: stats at 99 were 190 at weeks 0, 26 and 52; 0 writes lowered a 96-to-99 stat to 95 or less; 0 new 99s.

By role, before the commit (`outputs/rankings_p0b/tables/r2_reconciliation.json`): of 586 stats at 99 at week 0 in ten worlds, established fighters held 391, ordinary 185, rising 10. 123 of 145 established fighters held at least one; one held 12.

## 4. Not measured, and limits of the gates

- The 14 exempted cells (a template cut on a stat rolled above 99; listed in `outputs/stat_curve1_build/tables/step_0_4.json`) were allowed to differ and were not compared. One was checked by hand (seed 20261118, strength, Technician): 74 before and after, because the template caps the cut stat.
- Three cells in ten worlds had a pre-limit value under 20 with a template change (`gates/h1_h4.json`, H4). Their final values were covered by the 90-or-less gate.
- Player training on a 96-to-99 stat. The live census ran with no player actions and on the code before the commit.
- How any page shows the values.
- Callers reached only by a dynamic import. The reader check was a grep plus the gates.
- The per-role table and the live census were not re-run on the committed tree.

## 5. Statements filed false or unsupported

cc's:

- STAT-CURVE-SANDBOX1 row 4, "a BASE stat sitting at 99 coming from a very high raw gets pulled well down" as the reason about 950 values per world differ by up to 71: FALSE. The curve cannot move a stat that far; the row compares week-0 worlds whose simulated years diverged.
- STAT-CURVE-SANDBOX1 controls K2, K3 and K4 were reported PASS after being narrowed (recovery left out; fighters with a template left out). As written they were not passed.
- STAT-CURVE-SANDBOX1 K5, 336 values changed by the curve in arm B across ten seeds: does not reconcile with the fall in stats at 99 (586 to 132). Not resolved.
- Build round 1, G2 "every raw pre-limit value for every stat": covered 18 stats (50,472 cells). Power was left out and the report did not say so. The curve was leaking into power through strength; fixed in round 2.
- Build round 1 table set "established under 80" at creation (25.5 percent) beside the sandbox's week-0 figure (21.4 percent). Not comparable.

The architect seat's:

- Round-2 gate H2 as written ("the template's change per cell is identical to the pre-state") could not pass: the build moves the limits out of the template step by design. cc reported it FAIL. Replaced by the corrected gate in section 3.
- "About 1.4 stats per world end higher when a template cuts a skill rolled far above 99, for example 90 instead of 72" (told to Van 2026-12-19): NOT SHOWN. The cells were exempted, not compared, and the one cell checked is unchanged. The commit message's "identical except 14 cells" should be read as "14 cells exempted".
- The pytest gate cited for commits `e48aea2`, `a54e12c` and this one: `PYTHONHASHSEED=0 python3 -m pytest tests/test_world_init.py` gives 36 passed, 3 FAILED at `bc46631` and at the build. The architect seat had carried it as "36/3" and read the 3 as skipped: FALSE. The test file imports `simulation.world_init` (the CLI-tree copy), so this gate has never exercised `cage_dynasty_web/world_init.py`. A full-suite run at `bc46631` gave 431 passed, 19 failed, 70 errors; unchanged by the build; not investigated.

## 6. Pinned arms

Re-pinned at `60c9887`. Two runs on the working tree that became the commit were identical (`outputs/stat_curve1_build_r2/gates/h8_pins/`); the ai40 arm was run again immediately before the commit and matched (`outputs/stat_curve1_commit/gates/ai40/`). All five differ from the `a54e12c` block. Values are in `claude/pinned_arm_baselines.md`.

## 7. Open

- Deploy: Van's.
- `GIFT_SHARE`, the talent curves, the knee and the rate remain Van's dials; only the knee and rate are ruled.
- Whether amateurs and setup prospects get the same curve when they move onto the creation rules.
- `simulation/world_init.py` (CLI-tree copy), read by `systems/cli.py` and by the tests: keep or remove.

END OF FILING
