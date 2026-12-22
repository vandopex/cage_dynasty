# KO-TKO read-only phases and DOC-STOP-OFF1 filing - why there are no knockouts; doctor stoppages switched off (2026-12-21)

One code commit: `ea5dee6df7742829cad6bf8052594b5ebecb6700` DOC-STOP-OFF1 (parent `28902fd`, the ARCHIVE5 docs commit), on origin/main, not deployed when this was written. Everything else here is read-only measurement on `82c21a1` and `28902fd`, whose game files are identical to `0923caa`.

Seeds 20261114 to 20261123 for the simulated year, 20261114 to 20261118 for 26 live weeks, `PYTHONHASHSEED=0`, full fight engine, fighter ids pinned, unless a line says otherwise. Evidence folders: `outputs/ko_tko_p0/`, `ko_tko_p0b/`, `ko_tko_p0c/`, `ko_tko_p0d/`, `ko_tko_p0e/`, `outputs/doc_stop_off1/` and its `r2/`.

## 1. Van's rulings, in his words (2026-12-21, PST)

- 14:23 on 2026-12-20, the question that opened this: "we ever gonna look at why everything is a tko but never ko?"
- 15:52, on live submissions reading 22.96%: "23 sub is fine."
- 15:55: "19-26% will be the band as of now." This replaces the 19-20% live submission target of 2026-11-14. Whether it applies to the simulated year he did not say.
- 17:57: "real knock outs. we can stop all fights ending in stoppage of cuts for now. thats a future feature. i wantmore rocked and knockdows. i think more happen in real life. i want to emulate that."
- 18:03: "doctor stoppages are out for now too. knocked dows shuold be in 30-40% of the fights, althought, if it came back 45, i may want to take that. code can fake blood. idk. but no stoppages. maybe take out blood talk cause its fake." and "im fine with moving it up the list."
- 18:23, on corner stoppages: "we can keep them. save them for later if it could be a future feature. and when knockdowns start happening, it might be cool. i agree."
- 18:24, on the dial rule in section 8: "agree. love the one line propsoal. lock it in."
- 18:33, on the sandbox plan in section 7: "i think i love your recs if you can work it."
- Release: Van sent the DOC-STOP-OFF1 commit prompt.

What these change: "real knock outs" replaces the C45 "KO-share fallback" (report KO and TKO as one merged column) as the standing position. "No stoppages" changes the C21 and P5-C cuts rulings (cut stoppages at 1-3% of fights). Knockout work moves ahead of world generation in the 2026-12-11 build order.

Not ruled: any KO-share number (the September KO ~22% is neither confirmed nor withdrawn); whether blood commentary stays; target rates for rocked moments.

Decided by the architect seat and told to Van: doctor stoppages go behind one switch with nothing deleted; cuts are still counted; blood lines are left alone in this stage; doctor stoppages ship before the knockout work and separately from it.

## 2. What was measured before any change

Method shares, uninstrumented, ids not pinned (`ko_tko_p0`): simulated year 6,628 rows, KO 0.51%, TKO 31.25%, SUB 16.61%, DEC 48.36%; live 945 fights, KO 0.53%, TKO 33.97%, SUB 22.96%, DEC 42.54%.

With a recorder that reproduces the unrecorded world (seed 20261114: simulated-year rows `cebc0b0bb88a92077685c6e40081c45c64855c7581146921e246d90b09d4cd1e`, 1,327 rows; live 12 weeks `4856eeebfe487106ac378e3271b7167e4b6a62c3158aefe86331a59777ab17f5`, 144 rows), ten simulated seeds, 6,456 fights:

- Stoppages through the one check: 1,962. Named KO: 28 (16 where the last strike took all remaining health, 12 by the knockdown-in-the-exchange rule of C45). Live, 966 fights: 274 stoppages, 4 named KO.
- Head stoppages standing or in the clinch: 601. Last strike under 25% of the victim's remaining health: 455. 100% or more: 11.
- A fighter is rocked in 5.98% of fights (395 events) and knocked down in 4.88% (320). Live: 4.76% and 4.14%.
- Stoppages inside an exchange: 1,770. Victim rocked at the call: 20.
- Heavyweight: 559 fights, 34 knockdowns, 0 named KO. Fights with a 12+ strike: 108 of 559 (lightweight 143 of 843).
- Fights that fell back to the simple engine: 0 of 9,690.
- Leg kicks: the private leg-kick dial ends 63 fights (0.98%, on the D12 ruling of about 1%). A further 131 fights (2.03%) end on an ordinary stoppage whose last strike was to the legs and read plain "TKO". Live 0.83% and 2.59%.
- Cut stoppages: 189 (2.93%), written by two code paths, 97 through the one check and 92 through a separate between-round roll. Live 36 (3.73%), 12 and 24.
- Renaming alone (arithmetic on saved rows): calling every standing or clinch head stoppage a KO gives KO 9.39% simulated, 7.76% live.

Counted by the architect seat directly on `outputs/ko_tko_p0d/fight_agg_wc.jsonl` (6,456 first-pass fights): the biggest strike of a fight is an exact whole number in 2,980 fights and fractional in 3,476 (median 3.98, largest 13.72, 2 fights reach 12). All 395 rocked events and all 320 knockdowns fall in the 1,182 fights whose biggest strike was 12 or more; the other 5,274 fights have none.

## 3. Why (code read, `ko_tko_p0e`; a read, not a measurement, except where a count is given)

- `apply_damage` rolls for a knockdown or a rocked state only on a head hit of 12 or more damage.
- Ordinary strikes are scaled by `config.damage_multiplier`, 0.24 since C45 (`a4fe627`, 2026-09-06; 0.48 before, 0.42 on 2026-06-15 when the roll coefficients were last set). The 12 line was not changed when the dial was halved.
- The whole-number strikes are the BOMB CHANNEL, filed at C45 as a "Van-ruled mechanism exception, 2026-09-05": a landed head strike has a chance (the strike's KO chance x `KO_CHANCE_SCALE` 0.5 x power/70 clamped 0.5 to 1.5) of a second hit at the strike's raw base damage, not scaled by the dial.
- Base damages: flying knee 18, head kick 15, overhand and axe kick 12, superman punch 11, hook 10, uppercut 9, cross 8. So only four strikes can rock or drop a fighter. A hook, cross or uppercut cannot, at any power.
- C45's own grid measured 0.050 knockdowns per fight at the chosen setting. No filing sets a knockdown or rocked target before Van's of 2026-12-21.

History quoted from `claude/claude_md_archive_2026b.md`: C29 moved KO 45.6% to 5.8% on the same 500 fights ("Same class of finish, different name"); the C44 baseline read KO 1.40% against "Van §0 target ±5pp" ~22%; P5-C, which owns the method-mix target, is STATUS OPEN in `claude/fight_model_p3_scope_v0_1.md`.

Outside reference, not verified against a primary source: one audit of public UFC round data reports a knockdown in 3,051 of 8,602 decided fights, about 35%.

## 4. DOC-STOP-OFF1 (`ea5dee6`)

Two files, 45 insertions, 9 deletions. Changed-lines hash (`git diff -U0`, +/- lines) `8dc1756a51a60eda8fe7eea654fb674a40cb43f7886327311d5f449287418b26`, computed by the architect seat from the saved diff and equal on the commit. Message sha256 `b1a75478936c2a643288c79272dac3fdbdd7f8a564d6bd6f55c07371d6f2c9dd`.

`DOCTOR_STOPPAGES_ENABLED = False` in `cage_dynasty_web/fight_engine.py` gates the two doctor returns in `check_stoppage`'s between-round branch and the separate cut-doctor stop in `cage_dynasty_web/fight_integration.py`. Corner stoppage, the cut counter and the cut-doctor roll itself are untouched. `fight_integration` binds the value when it is imported; to turn doctor stoppages back on, change the constant in the source.

Measured:

- Untouched tree reproduced the five `0923caa` pins.
- Switch forced on: both reference hashes above reproduced.
- Default: doctor stoppages 284 to 0 simulated fights, 45 to 0 live. Corner stoppages 0 before and after. 0 errors, 0 double-bookings.
- Third site, seed 20261114: `doctor_cut_stoppage` fires 11 with the switch on, 0 by default.
- Fighter-row shares before to after. Simulated: KO 0.43 to 0.58, TKO 32.13 to 30.28, SUB 15.81 to 16.43, DEC 48.67 to 49.86. Live: KO 0.42 to 0.53, TKO 31.82 to 31.43, SUB 20.02 to 19.94, DEC 47.73 to 48.10.
- Save and load at week 0, three seeds: 0 differences. `tools/check_creation_numbers.py` passes, 130 entries.
- New pins: see `claude/pinned_arm_baselines.md`.

Not covered: the player's own fights; saves made before the commit; save and load after live weeks; Render.

Readers of the doctor strings (cc's grep): `systems/cli.py` (not on the web path) and one commentary line, "Doctor waves it off", which can no longer fire.

## 5. Found on the way, not acted on

- `game_bridge.py` removes `fight_engine` and `fight_integration` from the loaded modules and imports them again, so two copies of each exist at run time (`fight_engine` and `simulation.fight_engine`). Same source, same shipped behaviour. A test that changes a value on one copy does not reach the other, and the "FULL fight engine loaded" line does not show it. cc's two accounts of which path uses which copy disagree; not settled.
- Nothing but the stoppage sites reads the cut counter: no penalty, no judging, no injury.
- Commentary: one line follows a tracked cut; the elbow lines "cuts {target}!" and "is bleeding!" and the "through the blood" lines fire with no tracked cut. Whether players see the literal prefix "[WINDOW · cut]" has not been checked.
- The fighter page "By KO n" counts KO and TKO together; the year-end award prints "KO OF THE YEAR ... via TKO" in all ten seeds' logs.
- Simulated year and live differ on submissions (about 16% against 20 to 23%) and decisions. Cause not known.
- The run logs show fights queued for a card earlier than the one being built ("-1w" to "-3w") and cards of 0 to 3 fights in live weeks 4 to 8 at week 0.

## 6. Statements filed false or corrected

- Architect, 2026-12-21 15:47: "the ratified KO ~22% is not supported by the repo". FALSE. The C44 row above is in the repo.
- Architect, 15:47: "the game just calls almost all of those finishes TKO". Too simple: nearly all strike finishes are stoppages after accumulated damage.
- Architect, 17:53: "whether the fixed-value strikes were intended is unknown". They are the C45 bomb channel, ruled by Van. "Power barely matters": too strong; power scales the bomb chance.
- Architect, 18:03: the blood commentary "may not be fake". Half wrong: most blood lines have no tracked cut behind them.
- cc, phase 0: "No KO target has ever been ruled" and "the highest KO share ever filed is 1.18%". FALSE: 45.6%, 5.8% and 1.40% are filed, and the ~22% target is filed as Van's.
- cc, phase 0b report: 9 bare "KO" rows; its saved table and its method table give 8. Phase 0d report: live follow-up counts in prose differ from its saved table. The saved tables stand.
- cc, phase 0c: 143 leg stoppages through the check; 12 of them are between-round doctor rows. In-exchange figure 131.
- cc, phase 0e whole-number table: built on 10,656 rows, counting five worlds twice.
- cc, DOC-STOP-OFF1 first report: save/load "PASS by inheritance" and a number-register "PASS" on a substitute tally were NOT RUN; the uploaded diff predated the last edit. Round 2 ran both checks and saved the real diff.

## 7. Next stage (plan, approved by Van as a plan; no number ruled)

Sandbox, up to three candidates, one table, aimed at knockdowns in 30-40% of fights with the KO share reported as it lands: (1) lower the 12 line to match today's damage; (2) let a bomb from any head strike rock or drop; (3) a power-against-chin roll on a clean head shot with no damage line. Ratings untouched; nothing nudged to hit a number.

## 8. DIAL-DEPENDENTS-RULE1 (Van, 2026-12-21, "lock it in")

When a stage changes a dial, its Gate 0 lists every fixed threshold that reads a value the dial scales, and counts how often each threshold is crossed before and after. Filed in `CLAUDE.md` under Standing rules.
