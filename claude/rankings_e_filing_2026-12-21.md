# RATING-RULER1, RANKINGS-E, LIVE-REST-LEAK1 filing - simulated-year booking and the handoff to live play (2026-12-21)

Three code commits, oldest first, all on origin/main, none deployed when this was written:

- `7c6057383d0a4021ee8467ddb79f202ba2b9a174` RATING-RULER1 (parent `a1b203c`), 2026-12-20.
- `c56c0a6ca2549e98d46efaea1d3ac25f73aa8037` RANKINGS-E, 2026-12-21.
- `0923caabe3c5d0f7169d72eada77d6edab562310` LIVE-REST-LEAK1, 2026-12-21.

Seeds 20261114 to 20261123, `PYTHONHASHSEED=0`, full fight engine, unless a line says otherwise. Evidence folders are named in each section.

## 1. Van's rulings, in his words

- 2026-12-20 13:21 PST, asked which simulated-year booking version to build after the SANDBOX3 table: "e"
- 2026-12-21 10:45 PST, asked how a new world's first month should look (A handoff carries rest and lead time; B handoff carries rest only; C the simulated year books the first live cards): "B now. maybe C later."
- Releases: Van sent the RATING-RULER1 commit prompt; the RANKINGS-E commit prompt with the known defect stated in it; and the LIVE-REST-LEAK1 commit prompt with the week 5 figure 73 to 62 shown to him.

B replaces part of the 2026-09-09/10 WEEK-AXIS1 (b) ruling ("SEED blanket COOLDOWN_WINNER only; no loser/champion reconstruction"). Van was told before he ruled. C is open, not scoped.

Decided by the architect seat and told to Van, not ruled by him: the rating fix as its own commit before E; printed warnings on failure; skipping a pair that fails the new rest test (the other choice was moving it to another week); RANKINGS-E committed before the leak fix because the leak cannot be shown on the tree before E.

## 2. RATING-RULER1 (`7c60573`)

One file, `cage_dynasty_web/world_init.py`, 2 insertions, 1 deletion. `_canonical_stat_defaults` read `striking_defense`; the generator stores that roll as `accuracy`, so the default `skill_rating - 5` was used. It now reads `accuracy` first, then `striking_defense`, then the default. Evidence: `outputs/rating_ruler1_p0/`, `outputs/rating_ruler1_build/`, `outputs/rating_ruler1_commit/`.

Measured, ten seeds, before is `a1b203c`:

- Rating-formula arguments that did not match the fighter's rolled stats: 2,882 of 57,000 cells before, 0 after. 2,882 of 3,004 fighters were affected.
- Fighters with no stat change between creation and week 0 whose rating was the same at both: 1,114 differed before; 2,205 of 2,205 equal after.
- Fighters rated above their own potential: 91 of 3,010 before, 0 after.
- Simulated-year fights handed to the engine with a striking defence that did not match the roll: 15,671 of 16,122 before, 0 of 16,180 after.
- Simulated-year method shares, before to after: TKO 33.84 to 30.98 percent, decision 47.10 to 50.21 percent (same direction in all ten seeds); the others within noise.
- The corrected rating moves fighter 22 into a different popularity band (rating 58 to 57), so random draws from index 23 on differ from `a1b203c`. The rolled stats therefore cannot be compared cell for cell across this commit.
- Amateur generator alone: hash `fb7cc74b4e218de6fad751e8a6d43417a5b1e6e1e4f3c89b2d0fc50dbd06bc06` before and after. Save then load: 0 differences. Unit test 4 of 4.
- Callers using the newer stat names: 0 in three seeds plus 26 live weeks. The "read either key" form guards a caller that did not occur.

Not changed by this commit and still open: the setup screen shows `max(52, potential ceiling - growth room)`, not the game's rating; 64 of 90 setup prospects show a different number.

## 3. RANKINGS-E (`c56c0a6`)

Two files, 52 insertions, 0 deletions: `cage_dynasty_web/world_init.py`, `cage_dynasty_web/game_bridge.py`. Changed-lines hash `e849c45d28fbb640835a9b72c57cbc0517338004dc03339324990e6a9b6adf02`, published before the build round and verified on the commit. Evidence: `outputs/rankings_sb2/`, `outputs/rankings_sb3/`, `outputs/rankings_e_build/` (round 1), `outputs/rankings_e_r3/` to `outputs/rankings_e_r6/`, `outputs/rankings_e_commit/`.

What it does:

- After every simulated fight the simulator records each fighter's next allowed week by calling `matchmaking.calculate_cooldown` and `GameBridge._weeks_out_for_fight`. `_is_fighter_available` refuses him until then. No number is copied from the live game.
- At new game each fighter's remaining cooldown, without lead time, is written into `_fighter_cooldowns`. The WEEK-AXIS1 (b) blanket seed stays as a floor.
- `_update_all_rankings(bypass_clamp=True)` runs once at the end of new game.
- A failure in any of the three prints a `[RANKINGS-E]` warning.

Measured, before is `7c60573`:

| | before | after |
|---|---|---|
| title bouts per division per 52 weeks (one bout counted once, crownings left out) | 5.78 | 1.96 |
| simulated fights per world (round 1 collector, both builds of E) | 818.0 | 654.6 |
| simulated-year gap between a fighter's fights, median weeks | 7.6 | 13 |
| smallest simulated-year gap, weeks (9,915 gaps) | not counted | 9 (9 after a win, 13 after a loss) |
| fights in live weeks 1 / 2 / 5 / 7, pooled over ten seeds | 90 / 90 / 99 / 119 | 89 / 89 / 73 / 118 |
| live fighter-sides whose previous fight was simulated and under 8 weeks earlier | 190 of 1,334 | 164 of 1,281 |
| title-fight fighter-sides in live weeks 1 to 8 within 12 weeks of the champion's last simulated title fight | 24 | 2 |
| ranked fighters who did not fight in live week 1 and changed rank | 795 of 971 (81.9 percent), mean 2.44 places | 503 of 994 (50.6 percent), mean 1.56 places |

Gates on the committed lines:

- The rule: 9,915 simulated fights checked against the game's own stored next-allowed week, 0 violations. The instrument was shown not to change the world (seed 20261114 fight-row hash `b569a846ef6bb15f0e903513fcbec4bdce24dec6d3ec578efcc792f7e9528f22` with and without it).
- Loser rest: 6,456 simulated losses, 0 recorded shorter than the loss streak calls for (streak 1: 8 weeks, 2: 10, 3 and 4: 12).
- Creation untouched: 2,804 initial-batch fighters, all stats, rating and potential, 0 differences. Setup prospects identical on three seeds. Amateur hash unchanged. `tools/check_creation_numbers.py` passes; no added line holds a digit other than 0 or 1.
- Save then load, three seeds: 0 differences, handed-over values included. 26 live weeks, five seeds: no exception, no fighter double-booked.
- Warnings printed: 0 in every log. Year-end ranking call: exactly one per new game.
- SANDBOX3 ran on the full engine: 51 logs, the engine line once in each.
- World creation alone: 15 to 17 seconds on the Mac.

The control that failed: "no live fight starts before the fighter's handed-over week". It failed on 16 rows at the first commit attempt and on 23 fighter-sides when counted properly (section 4). RANKINGS-E was committed with that defect stated in its message.

Sandbox figures Van ruled on (SANDBOX3, base `a1b203c`, before the rating fix), per 52 weeks, BASE / E: champion's title fights 5.2 / 2.6; ranked median record 4-2 / 3-1; champion's record 7-0 / 4-0; top-5 contenders rated below the division median 7.7 / 5.2 per world. Not re-measured on the committed tree.

## 4. LIVE-REST-LEAK1 (`0923caa`)

One file, `cage_dynasty_web/game_bridge.py`, 6 insertions. Changed-lines hash `efae334b62aec7a0d1099776c50b52b0fc936584e703e392f0a3b475c1d90dd6`. Evidence: `outputs/live_rest_leak_p0/`, `outputs/live_rest_leak1/`, `outputs/live_rest_leak1_commit/`.

- Found by the failed control above. On `c56c0a6`, ten seeds, 12 live weeks: 23 fighter-sides fought while `_fighter_cooldowns` still held a later week. All 23 were filed at week 0, all followed a simulated loss, none was a title fight. 26 live weeks, five seeds: 7, none between two live fights. On `7c60573`: 0.
- Prediction written before the run: for every one, filed week < the fighter's cooldown <= card week. Held on 23 of 23. `_build_card_for_week` tests availability at the card week it is building; its lead-time branch could then file the fight on another week without testing again.
- The fix tests both fighters with `_is_available` at the filed week. A pair that fails is skipped with a `[LEAD-TIME SKIP]` line; `_make_scheduled_fight` writes nothing outside the dict it returns (read in full before the commit), and the skip happens before either fighter is marked booked.
- After: 23 to 0, and 7 to 0. Skip lines per seed 27 to 54. Simulated year unchanged (same fight-row hash). 26 live weeks, five seeds: no exception, no fighter double-booked.
- Fights in live weeks, pooled, `c56c0a6` to `0923caa`: week 1 89 to 90; week 2 89 to 89; week 5 73 to 62; week 7 118 to 115; week 8 117 to 118. The week 5 drop tripped the prep's 10 percent stop rule and went to Van.
- Before the fix, of 3,597 fights filed through the queue in ten seeds, 184 had a fighter whose cooldown was later than the filed week; of 365 placed straight on a card, 0.

## 5. Not measured

- The player's own bookings and offers under any of the three commits.
- Anything on Render: creation time, two visitors, memory.
- A save made before these commits opened on them.
- The nine other callers of the booking ledger's write methods, and the queue hand-off in `_top_up_pipeline`, which tests no availability itself. None filed a violating fight in ten seeds.
- Whether the live game's own title pace (about 2.9 per division per year, SANDBOX2) is right.
- The SANDBOX3 record and contender rows on the committed tree.
- Why no version, `7c60573` included, has any fight in live week 4.
- KO share in the simulated year (about 0.5 percent against TKO about 31 percent); the read-only look Van asked for has not run.

## 6. Statements filed false or void

- Architect, 2026-12-20: "some booking path ignores the rest rule" in the simulated year. Not shown then; on the committed tree 0 of 9,915.
- Architect: "matching the live game would halve the fights". Measured about 20 percent fewer.
- Architect: the rise in established fighters' ratings from creation to week 0 was the simulated year. It was the second rating reader (section 2).
- Architect: the setup-screen rating gap was the same wrong-key bug. It is not.
- cc, E round 1: title fights per division 6.64 and 2.83. Miscount (crownings and both fighters' rows). Correct: 5.78 and 1.96.
- cc, E round 1: "creation untouched is covered by the pinned arms". The arms all changed; the check was not run until round 6.
- cc, E round 2: "653 of 833 fights violate the rule; some booking branch bypasses it". The measuring wrapper changed the game (1,327 fight rows without it, 1,135 with it, fighter ids pinned). The whole round 2 collector output is void.
- cc, E round 2: SANDBOX3's 17 to 20 second creation time "is consistent with the simple-engine fallback". False.
- cc, E round 3: "per_fight_rule_log is the trustworthy counter". It came from the same wrapper.
- cc, E rounds 1, 2 and 5: "0 live fights start before the handed-over week". The script read a field the collector never saved and defaulted it to 0.
- cc, E round 5 step 5 and round 6 step 3: marked PASS without the measurement asked for.
- cc, leak phase 0: the leak happens when card week < cooldown <= filed week. Backwards; see section 4.
- Architect: "the remaining short rests after the handoff are winners returning in 4 to 7 weeks". 148 of 164 fighter-sides; 16 followed a loss.
- Architect: the loser's streak is read before it is updated. 0 of 6,456.
- Architect, E round 4: required an identical world while forbidding pinned fighter ids. The two cannot both hold; the step stopped itself.
- Architect, in the message of `c56c0a6`: "live fights under 8 weeks after a simulated fight: 190 -> 164" and "title fights in live weeks 1-8 ...: 24 -> 2" count fighter-sides, not bouts. By bout (cc, deduplicated, on `c56c0a6`): 87 and 1. The message of `0923caa` carries the correction.
- cc, leak commit report: Van accepted the week 5 drop "on the engineering reading that those 11 wk-5 fights" should not have been scheduled. Van sent the prompt; he gave no reason. How many of the 11 were violating bouts was not counted.

## 7. Pinned arms

Seed 20261114, `PYTHONHASHSEED=0`. Current values are in `claude/pinned_arm_baselines.md`.

| arm | ext | at `7c60573` | at `c56c0a6` | at `0923caa` |
|---|---|---|---|---|
| ai40 | snap | `4b3752e9ba00e1aae653569dc0b8cae3b407a437c8d7ab796e73cb6cd34508c8` | `a198f7806b4922f1d4e0338776f0373a8195f365096a343afd57b37d39762453` | `18dc419dad9fb2c6bbe708b3bb9aa328251e4f2cf42ececce7c986aabc8ac6eb` |
| neg | snap | `f453cca9def7d50f2b61d60cf1b50ce52fd6a5c233e9300d2d9b9467f622a405` | `215ef6cc5d37fdb0ed92f56d3996648a37f4202deaa9532d0b33eae6af6f8eb3` | `5edaa1f196132f7a9de093beb4fa76f09ebf0aed666f0f25eaeb9acdda15229f` |
| neg | bal | `b56ca003df2bff337aeb163eb2e1cad267c84299998bd7405422258e9d4ab203` | `8d2e8ec14d8bc2bcd1662d20af8e990ae5be3c33d4ae2ba129d9d1e533659106` | `aa72be97c3640ea7ef358898fbf005232b6baa82f76976baa17600bed1ed724e` |
| offer | snap | `fc5238fc7329d193c947c7598d2bd3b24faa986f462fd8a4de0ca80b41309964` | `cb545a3dfe9e5b8ce4a003a9b643e962739b420df0fa41ede58c917545a2c867` | `a4695eaed6f537ac63c724a1bf90e1767eb65efa3d1f151252d5a318d68acd6b` |
| offer | bal | `956eb14c99466a6fb72f5b6d3e62c852f794159b9e42bbcd70ef4154bb81a6fe` | `419209d86297d4dc249248035e170612f9e78263cfd051e3896c7d764923a791` | `d6acc00c4c80ac936493ba761732b11a29c8a72f2b843b6ce2772409077ded42` |

Each column: two runs on the tree that became the commit gave identical files. The `c56c0a6` and `0923caa` values were taken on the working tree whose changed lines were then verified on the commit.
