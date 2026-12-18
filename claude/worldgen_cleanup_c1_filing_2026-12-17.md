# WORLDGEN-CLEANUP1 commit 1 - slot label removed from fighter creation (filed 2026-12-17)

Written by the architect seat from cc's reports under `outputs/`. A figure is cc's unless marked "seat". Where this filing and the code disagree, the code wins. This is the first of five planned cleanup commits; it does not name its own commit hash. The code commit is the one whose diff against `c66da206e32cc602097bab0076a1532e1223945e` has the sha256 in section 1.

## 1. What changed (one file: `cage_dynasty_web/world_init.py`)

1. World creation no longer gives a fighter a tier (elite, top, good, average, developing) or an age range from his position in the division list.
2. An ordinary (NON_K) fighter's age at world creation is one normal draw: mean `NON_K_AGE_MEAN` (30.0) plus a per-division shift, standard deviation 3.5, whole years, drawn again if under 20 or over 39. Shifts in years: Strawweight -1, Flyweight -1, Bantamweight -1, Featherweight -0.5, Lightweight 0, Welterweight 0, Middleweight +0.5, Light Heavyweight +1, Heavyweight +1.5.
3. The planned rating (`target_rating`) is picked before the raw skills are drawn, and the raw skills are centred on it, for every role. Before, they were centred on the tier given by list position.
4. `GeneratedFighter.skill_tier` is written as an empty string. The field, the `skill_tier` parameter and `_PHASE_B_TIER_CENTERS` are still defined.
5. Unchanged: established fighters' ages (26 to 31) and rising fighters' ages (20 to 25); replacement prospects (age 21 to 25, popularity from "developing"); the popularity path; the step that shifts a fighter's skills until his rating is within 1 of the planned rating; how power is made; the end-of-creation rating pass.

Diff sha256, computed by the architect seat on the uploaded `P30.diff` and reported by cc for the main-tree working copy (`prep.diff`):
13436a4c7e69d84f195236cff6c54d6ac74da2c612974da9b856fa8e9ed1d2af

## 2. Rulings this commit carries out (Van's words)

- 2026-12-14: "I HATE THIS. please. please take this out. i want nothing like this in the game. this should be sep systems that work together. not controllinng. code like that should be brought to my attention in al lcaps."
- 2026-12-17 06:32: "i would like all the numbers to do the talking and nothing pulling anything a certian way. let numbers be numbers within our bands."
- 2026-12-17 06:35: "just the bands and the contrsaitns if i need to change those or set new averages, i can. but i dont want a chin rating or popualrity or divison ranking set how good someone is. organic and dynamic, but also fair."
- 2026-12-17 06:35, on age: "i think the average should be 28-31 with some higher and lower. i would copy ufc for this. and other pro leagues."
- 2026-12-17 09:49: "If ages however you see best and makes the most sense."

Decided by the architect seat, not rulings: the age mean of 30.0, the deviation of 3.5, the limits 20 and 39 and the per-division shifts; centring raw skills on the planned rating, chosen under the 06:35 standard over two arms that start fighters from a common average.

## 3. Measured

Ten seeds, 20261114 to 20261123. The sandbox harness seeds `random` and replaces `uuid.uuid4` with a seeded generator. The harness does not fix Python's hash seed (`outputs/pin_repro2/REPORT.md`, step 7). Checked afterwards on this commit, seeds 20261114 to 20261116, two runs with the hash seed fixed and two without (`outputs/pin_repro3/`): the harness output file is byte-identical in all four runs of each seed, and the fighter counts are 304, 296 and 293 as in the prep. For those three seeds the sandbox numbers do not depend on the hash seed. Not checked: the other seven seeds, and the arms of rounds 3 and 4. Sources: `outputs/worldgen_cleanup_c1r5/` and `outputs/worldgen_cleanup_c1_prep/`. Every run log carried the full fight engine line once and no fallback warning (cc).

What the tables count (seat, from `raw/analyze.out`): every fighter created, including replacement prospects and fighters who retired during the simulated year, at the age each was created. They are not the day-one roster. The fighter count rises over `c66da20` by exactly the extra replacement prospects (156 over ten seeds).

Before is `c66da20`; after is this commit.

- Age against list position, correlation per seed: -0.4230 to -0.4796 before; -0.0762 to +0.0807 after.
- Ordinary fighters, mean age: 27.226 before; 29.357 after.
- Ordinary fighters aged 33 or more: 6.08 percent before; 20.79 after. Aged 36 or more: 0.00 before; 5.12 after. Oldest: 34 before; 39 after.
- Replacement prospects created in the simulated year, per world: 3.2 before; 18.8 after.
- Fighters rated 80 or more, per seed: 17, 15, 14, 15, 17, 11, 12, 15, 15, 14 before and after.
- Established fighters rated below 80, pooled: 0 before; 0 after.
- Rating bands, mean fighters per world (under 55, 55 to 64, 65 to 74, 75 and up): 90.2, 80.0, 80.5, 32.9 before; 97.3, 85.6, 81.9, 34.4 after.
- Median chin by the same four bands: 50, 58, 68, 77 before; 55, 56, 57, 60 after.
- Median heart: 50, 58, 70, 77 before; 56, 57.5, 58, 61 after.
- Median power: 51, 59, 69, 79 before; 50, 59, 71, 82 after.
- Fighters rated 75 and up by style: Balanced 31 of 329 before, 3 of 344 after; Ground & Pound 44 (13.4 percent) before, 85 (24.7 percent) after; Wrestler 24 (7.3 percent) before, 48 (14.0 percent) after; Pressure Fighter 24 (7.3 percent) before, 9 (2.6 percent) after.
- Simulated-year fights ending by decision: 45.37 percent before; 42.91 after. By KO or TKO: 37.74 before; 40.44 after. By submission: 14.77 before; 14.57 after. Title fights by decision: 3.17 before; 3.00 after.
- Noise yardstick, `c66da20` with one, two and three extra random draws at the start of world creation: decisions 44.91 to 45.61 percent; Balanced at 75 and up 30 to 39 fighters; Ground & Pound at 75 and up 37 to 48 fighters; chin medians within 1 of `c66da20`.
- Main tree against sandbox: fighter count per seed 304, 296, 293, 297, 290, 305, 300, 312, 293, 302 and the count at 80 or more per seed both reproduced.
- Live play, seeds 20261114 to 20261116, new game plus 26 weeks: no exception; 256 to 259 ordinary age draws per world; oldest active fighter 38 or 39; none past 40; 32 to 44 fighters aged 35 or more fought.
- `tests/test_world_init.py`, tests untouched: 36 passed and 3 failed before and after. The file tests `simulation/world_init.py`, which the web app does not load.

## 4. Not measured

- The day-one roster: fighters active at week 0, at their week-0 ages. Asked for twice; the tables returned were the as-created ones.
- Why the style shares at the top change when raw skills are centred on the planned rating.
- Live play beyond 26 weeks; save and load; page templates; the deployed site.
- The "retirements" column in the 26-week live run (20, 14, 16) equals the simulated-year replacement-prospect count for those seeds, so it is not a live-play count (seat).

## 5. The sandbox rounds, in brief

- Round 1 drew ordinary ages evenly from 21 to 34 and added an unrequested change to replacement prospects' popularity. Both were sent back.
- Round 2 drew ages from a table of fourteen counts copied from `c66da20` worlds. Two gates failed and cc stopped.
- Round 3 compared three centres for raw skills: the planned rating (A), one pool average for ordinary fighters (B), the old tier centres chosen by the fighter's own rating band (C). Round 4 added B2, the pool average for every role.
- Median chin at 75 and up: 77 at `c66da20`; A 61; B 70; B2 78; C 63.
- Balanced fighters at 75 and up over ten seeds: 31 at `c66da20`; A 0; B 10; B2 21; C 5.
- Round 5 compared age means of 29, 30 and 31 on arm A. Ordinary fighters aged 33 or more: 14.44, 20.79 and 30.23 percent.

## 6. Statements filed false or not shown

cc:
- Phase 0b: that the style tilt by list position is caused by `_phase_b_derive_style`. NOT SHOWN. The arm behind it replaced every style with "Balanced"; the two arms that could have found a cause were void.
- Phase 0b: that the random amount of up to 8 is the whole difference between power as made today and strength plus the style offset. Contradicted by its own list, which shows differences of 9, 10 and 11.
- Phase 0: `combined_card_score`. No such function exists in the repo.
- Round 2: that fighters at `c66da20` fall short of their planned rating. FALSE. Round 3: mean absolute gap 0.414 at `c66da20`, largest 1.
- Round 5: the report does not mention that `analyze.py` ended in a traceback.
- Prep P8: the five pinned arms were run without the hash seed fixed, so the five values it reported do not reproduce (commit-time re-run: all five differ; one script run twice in a row: two different hashes).
- PIN-REPRO1 section 5: that two unpinned runs hold the same fight ids in a different order. FALSE. PIN-REPRO2 step 8: 916 ids only in run 1, 813 only in run 2, 212 in both.
- PIN-REPRO1 section 4: that the round 5 harness fixes the hash seed by setting the variable inside the script. FALSE. The round 5 harness has no such line, and PIN-REPRO2 step 7 shows that setting it inside a running Python process does not change hashing.
- PIN-REPRO1 section 6: that iteration over the set `vacant_divisions`, in the simulated year, is a source of the run-to-run difference. READ, NOT SHOWN, and PIN-REPRO3 points against it: the harness, which runs the simulated year, gives the same file with and without the hash seed fixed.
- Round 5 N1 (the gap "before the shift") is not accepted as a before-the-shift measurement; it never exceeds 1 for any of 2,992 fighters and is named `rating_at_gen`.

The architect seat:
- Round 2's gate requiring an identical fighter count per seed could not pass; any change in the order of random draws moves the count.
- The count at 80 or more per seed was not carried into the round 2 prompt.
- The round 4 choice rule ("closest to `c66da20`") was withdrawn after Van's 06:32 and 06:35 rulings.
- The hypothesis that "Balanced" comes from a low starting level. FALSE. At `c66da20` Balanced is 5 to 8 percent of fighters whose raw skills average 45 to 74, 10 percent at 75 to 79, and 15 percent at 80 to 89. Why arm A yields almost no Balanced fighters at the top is not explained.
- An earlier draft of this filing, and the seat in chat, said the sandbox harness fixes the hash seed. FALSE; see section 3 for what was measured instead.
- The seat told Van that an uncontrolled order decides which fights happen in the simulated year. NOT SHOWN, and PIN-REPRO3 points against it. The run-to-run difference was seen only in the pin scripts.
- The guess that this commit set off the failure of the pinned arms to reproduce, through more retirements in the simulated year. FALSE. The code before this commit fails the same way (PIN-REPRO1 step 2; PIN-REPRO2 step 2a).

## 7. Pinned regression arms

All five arms change with this commit. The new values are in `claude/pinned_arm_baselines.md`, in the block for `8aa7010`.

The first attempt at the docs commit stopped on its gate: the five values taken in the prep did not reproduce on the committed tree. Two read-only diagnoses followed (`outputs/pin_repro1/`, `outputs/pin_repro2/`). Measured, seed 20261114:

- The pin scripts do not fix Python's hash seed. Run without it, at `9c26a8e`, `c66da20` and `8aa7010` alike, two runs in a row give different files.
- Run with `PYTHONHASHSEED=0` on the command line, `9c26a8e` and `c66da20` each give the five values filed on 2026-12-14, twice. The runs of 2026-12-14 went through wrapper scripts that export the variable (`outputs/ladder1b_build/_run_0e_pins.sh`, `outputs/ladder1b_build/round2/_run_r5.sh`); the filing of that day does not say so.
- Run the same way, `8aa7010` gives one set of five values in three separate runs. Those are the values pinned.
- `9c26a8e..c66da20` is two commits, both docs only.

Not measured: which place in the code depends on the hash seed; other seeds; another machine. The sandbox harness, which runs world creation and the simulated year, does not depend on it for three seeds (section 3); the pin scripts, which go on to play live weeks, do. That points at live weekly play. It is an inference, not a measurement.

## 8. Ruled on 2026-12-17 for later commits (not built here)

- Chin, heart and power are rolled and nothing moves them afterwards. Power's roll leans higher for bigger fighters; no bonus from style.
- The rating includes chin, heart and power.
- A fighter who does not fit the band he was aimed at is kept unless he is broken. Skills and gifts are separate rolls; the rating is what they add up to.
- A register of every band and constraint in fighter creation is to be built, with the numbers in one place.
- Rest between fights in the simulated year joins the cleanup.
- 18:17 and 18:25, on the seat's recommendation after "can you control sim fights a bit more??": "your recs." The recommendation: the simulated year walks its lists in a stated order, so the dice are its only randomness; the booking rules (who earns a title shot, how close in rank, a wait before a rematch, whether ordinary fights follow the same rules) go into the rankings commit, aimed at the simulated year booking fights the way the live game does. The values are open and come to Van as a sandbox table. Measured after the ruling: the uncontrolled order does not show in the simulated year on three seeds (section 7). The seat will apply the same cleanup wherever the order is found; that placement is a seat decision, not a ruling.
- The design record for these rulings is in the Project, not yet in the repo.

END OF FILING
