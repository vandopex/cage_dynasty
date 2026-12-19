# WORLDGEN-CLEANUP1 commit 2 filing - 2026-12-18

Two code commits, both on origin/main, neither deployed. Render runs `fd0cf8f`.

- `e48aea27b897d72406445a9dc0fbd78613a66743` (c2a) - creation numbers read from one register; no value changed.
- `a54e12c1518ba2225896bd2dbe4e5fce2ce3e5db` (c2b) - a fighter's rating is the result of his rolls; nothing moves a stat after it is rolled.

Released by Van sending each commit prompt. Written by the architect seat; every number below names its source folder under `outputs/`.

## 1. What changed

c2a. `cage_dynasty_web/creation_bands.py` holds every number that shapes a fighter at world creation and as a replacement prospect, and `world_init.py` reads them from there. `tools/check_creation_numbers.py` fails if an in-scope creation function, class table or module table in `world_init.py` holds a number that is not in the register. `tools/make_creation_register.py` writes `claude/creation_bands_register.md`. Style naming became one table keyed by style.

c2b. Removed: the shift loop in `generate_fighter`; the final-lock shift loop in `_add_fighter_to_state`; the stat shift in the ordinary potential block; the power write at persist time; the two switched-off style bonus writes; the fighter-wide roll at world creation and for replacement prospects; the generational coin flip; the 45 / 30 / 25 split. Added: talent is one bell-curve draw per fighter by role (`TALENT_BELL`); skills are rolled around talent; chin and heart are `GIFT_SHARE` talent and the rest league average plus their own roll; power is `POWER_STRENGTH_SHARE` strength, the rest the same gift blend, a weight-class lean (`POWER_CLASS_OFFSET_SHARE`), plus its own roll, with no style offset; stat ceiling 99 at creation; rating is the game's formula on the rolled stats; potential is the larger of its roll and rating plus 1.

Not changed: amateurs; the nine setup prospects; ages; the simulated year, including its ageing; the fight engine; saves.

## 2. Van's rulings, in his words

- 2026-12-17 19:40, after asking how Basketball GM gets a few greats, many average and some poor players: "lets go the bbgm route. lets proceed to that path, i think its what i want, i didnt know how to articulate. ithink that one makes more sense." and "this nudging is wild."
- Same message, on bands describing the roll and not the result: "to me the two examples in number 2 sound pretty much the same. so if one is \"easier\" then lets do that."
- 2026-12-18 06:13, on how the top of the sport should be special: "whatever your rec would be. lets try your ideas and see if they work. unless you learn a better rroute" (permission to try in the sandbox; not a ruling).
- 2026-12-18 07:09, asked "Do you want the bell, half-ride version built for real?" with four consequences listed in the same message: "yes."

The four consequences put to him: it replaces the 2026-12-17 ruling that skills and gifts are fully separate rolls; it replaces the 2026-12-14 hard floor of 80 for established fighters with about four in five at 80 or more; ordinary fighters can reach 80 or more; about one division in eleven starts with nobody at 80 or more.

Earlier rulings applied: stat ceiling 99 (2026-12-07); chin, heart and power rolled once and never moved, power leaning by size with no style bonus (2026-12-17); generational coin flip dropped (2026-12-17).

Decided by the architect seat, not rulings: every number in `TALENT_BELL`; `GIFT_SHARE`, `POWER_STRENGTH_SHARE` and `POWER_CLASS_OFFSET_SHARE` at 0.5; folding the aim correction into the curve centres; removing the two switched-off style bonus writes; leaving the simulated year's ageing alone; leaving amateurs and setup prospects for their own commits.

## 3. Measured

Ten seeds, 20261114 to 20261123, `PYTHONHASHSEED=0` on the command line, unless a line says otherwise.

Before the change, at `ebfa8d4` (`outputs/c2_p0/`):
- The shift loop moved 57.6 percent of fighters by 5 or more rating points and 23.1 percent by 10 or more; planned minus rolled ran from -29 to +34 for ordinary fighters; every stat moved by about 6 on average, chin and heart included. Validated: gap after the loop at most 1 for all 2,992; rolled differs from final for 2,574.
- Raising one stat by 10 moves the rating by 0.39 to 0.70 on average; chin 0.55, heart 0.55, power 0.455. Chin, heart and power were already in the rating, each as one of 19 stats.

c2a (`outputs/c2a_register_r2/`, `outputs/c2a_commit/`): five pinned arms and ten harness worlds byte-identical before and after; 500 of 500 style names equal; the check fails on a planted number in a function, a class table and a module table; `tests/test_world_init.py` 36 passed and 3 failed before and after.

Sandbox, second table (`outputs/c2b_r2/comparison.json`), columns `e48aea2` / gifts independent / the arm built / flat bands with the same gifts:
- Established mean rating 82.7 / 83.3 / 83.1 / 83.1; under 80: 0 / 17.9 / 19.3 / 20.0 percent; lowest 80 / 74 / 73 / 71; highest 88 / 93 / 93 / 93.
- Per world, fighters at 80 or more 14.5 / 13.7 / 14.3 / 15.1; at 85 or more 2.3 / 5.7 / 5.4 / 5.8; at 90 or more 0 / 0.7 / 1.0 / 0.4; ordinary fighters at 80 or more 0 / 1.8 / 2.6 / 3.5.
- Divisions of 90 with nobody at 80 or more: 0 / 7 / 8 / 7.
- Rated 80 or more, median chin 62 / 58 / 73 / 70; heart 62 / 58 / 72 / 72; power 87 / 75 / 80 / 77.
- Established with chin under 55: 26.2 / 40.7 / 2.1 / 7.6 percent. Ordinary rated under 65 with chin 75 or more: 6.3 / 3.7 / 3.4 / 3.2 percent.
- Belt holders at week 0, median chin 59 / 58.5 / 69 / 66; heart 58 / 59 / 71.5 / 70; power 85 / 76 / 78 / 75; division medians about 57 to 58, 58 to 60 and 60 to 62.
- Simulated-year fights by decision 42.7 / 46.2 / 47.0 / 44.8 percent; by KO or TKO 40.2 / 35.7 / 34.1 / 35.0; by submission 14.5 / 15.5 / 16.0 / 17.6; title fights by decision 2.8 / 2.3 / 3.4 / 5.3.
- Rating shares under 55, 55 to 64, 65 to 74, 75 to 79: 31.1, 28.6, 28.3, 6.8 at `e48aea2`; 22.7, 40.8, 27.0, 4.4 in the arm built.
- Landed minus planned for ordinary fighters, standard deviation: 0.34 at `e48aea2`; 4.34 in the arm built.
- Week-0 ages, ordinary and active (first table, `outputs/c2b/`): mean 30.3 to 30.5; aged 33 or more 26.1 to 28.0 percent; 36 or more 4.9 to 6.3 percent; oldest 40.
- Ageing in the simulated year: about 75 to 80 fighters per world have a stat lower at week 0 than when created; mean chin change about -3.9. Every one of the 8 stat values under 20 at week 0 at `e48aea2` came from the ageing write.

c2b build (`outputs/c2b_build_r2/`, `outputs/c2b_commit/`):
- Every fighter on the ten seeds, 2,981, equals the sandbox arm stat for stat (role, age, style, 19 stats, rating, potential, popularity).
- No fighter's stats differ between `generate_fighter`'s return and the end of `_add_fighter_to_state`. At `e48aea2` the same comparison finds 564; between roll and return it finds 2,574.
- The amateur generator called alone on a fixed seed, 900 rows: same hash at `e48aea2` and at the build; the hash changes when its spread is set to 0 on purpose. Setup prospects byte-identical on ten seeds.
- `GIFT_SHARE` at 0.3 on three seeds: established mean chin falls by 4.7 to 6.7; mean power moves by -2.9 to +0.7.
- Save then load, three seeds: 0 fighters differ; 78 to 103 stat values above 95 were present.
- 26 weeks of play, three seeds: no exception; 196 to 198 fights; no fighter created after week 0; of 78 to 103 stat values above 95, none lower and none at exactly 95; two belonged to fighters who retired.
- Five pinned arms: two runs identical; all five differ from the `8aa7010` block.

## 4. Not measured

- Whether training, or any other write during play, cuts a stat of 96 to 99 down to 95. Other code still limits stats to 95.
- How pages show a rating above 89 or a stat above 95.
- Play beyond 26 weeks. Saves made before this change. The deployed site.
- Champion minus challenger rating in title fights. Asked for twice; not produced.
- Why belt holders' chin and heart sit at the division median when gifts are independent.
- Whether the final-lock loop undid ageing at `e48aea2`. The check returned counts that do not reconcile.
- Seeds outside the ten.

## 5. Statements filed false or not shown

cc:
- C2-P0 step 4 and C2a gate 9, "day-one roster": both used ages at creation. C2a round 2 measured that the simulated year adds one year (284 of 304 fighters on seed 20261114).
- C2a first round: nine shared style coefficients replaced numbers that had been separate per style. Sent back.
- C2b round 2 report, the prose "Observations": disagrees with its own saved table in at least five places. The saved data is the record.
- C2b round 2 lead L1: reports 1,702 fighters lowered by ageing where the ageing row counts 759, and a mean rating rise of 2.07 with a mean chin rise of 0.06. NOT ACCEPTED.
- C2b build, first pass: `GIFT_SHARE` was wired to three terms of the power formula that are not the gift share. Equal at 0.5, wrong at any other value. Split into three entries.

The architect seat:
- Called the shift loop a "small final nudge". FALSE; see section 3.
- Said on 2026-12-17 that including chin, heart and power in the rating would lift top-tier chin. FALSE; they were already included at about one nineteenth each.
- Three controls that could not pass: no stat differs between roll and week 0 (the simulated year's ageing lowers stats from age 33); amateur hashes reproduce after a change to world creation (amateurs draw from the same random stream afterwards); and, in commit 1, an identical fighter count per seed.
- The first aim correction in the sandbox used one pass; established fighters landed 1.8 to 2.9 under centre and the control failed. Replaced by up to three passes.
- In the first sandbox table power had no link to strength (correlation 0.09). The seat's choice, not a ruling; replaced.
- The build instruction "the 0.5 gift share is ONE named register entry" invited the wiring fault above.
- The c2a commit message says 163 entries; the check tool prints one more than the file holds (164 then, 128 against 127 now).

## 6. Pinned regression arms

All five change with c2b. New values are in `claude/pinned_arm_baselines.md`, in the block for `a54e12c`. c2a changed none.

## 7. Open after this commit

- Deploy: Van's decision. Not done.
- Amateurs and the nine setup prospects still use their own creation rules.
- The `Ruled?` column of the register page is empty; the short list of dials for Van is owed.
- The share of talent in the gifts, each role's curve, and the size of the family and per-skill rolls are dials Van has not ruled.
- The design record for these rulings is in the Project (`claude/design_rulings_addendum_2026-12-17.md`), not yet in the repo.

END OF FILING
