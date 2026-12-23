# CAGE DYNASTY BACKLOG — LIVE BOARD

This file is the disk-canonical backlog, same status as claude/fight_model_p3_scope_v0_1.md.
It is EDITED IN PLACE: open dockets are updated here, closed ones are pruned to an archive
file as ordinary backlog edits. It is NOT a claude_md_archive_* file.
Created 2026-09-09 by ARCHIVE3. The body below was MOVED VERBATIM from CLAUDE.md
lines 514-1037 at HEAD f9b1b8a (md5 0062f1d92a7116dead4842959130cc88, 524 lines); the verbatim
guarantee applies to the moving commit only.
Pointer back: CLAUDE.md "## Top-of-backlog" (<!-- ARCHIVE3 --> lines).

---

**New dockets from PA playthrough + GREEN-batch 2026-11-11** (Van playthrough on 873b2a8; architect-seat triage; one line each):

PA playthrough bugs:
- **FIGHT-STORY-TRIPLE1** [filed 2026-11-11, EXAMPLE] — one fight, three accounts: commentary shows a standing head-kick finish, result reads "TKO (Groun" truncated on every surface, headline says the winner "grinds out the decision".
- **OVERHEAD-DISPLAY1** [filed 2026-11-11, MEASURED five consecutive recaps] — Weekly Overhead shows -$125; balance falls $1,525/week; runway is computed from the $125.
- **COACH-SLOT1** [filed 2026-11-11, EXAMPLE, two fights] — Coach's Corner quotes the wrong stat for the named skill, reads "their wrestler will exploit", recommends Top Control against a takedown-85 wrestler.
- **INJURY-DOUBLE1** [filed 2026-11-11, EXAMPLE, two fighters] — two injury headlines from one fight with different durations, the shorter one applied; body part does not match technique; raw id "neck_crank" shown; a 38-week CTE entry. Addendum 2026-11-18: INJURY-SUB-UNBUILT1 (shipped on PA at 2b43562, deploy #13) removed `_sub_injury_hook` so a joint-lock Technical Submission no longer persists an injury via the hook; the normal post-fight injury roll (game_bridge.py:14191, :18624) still runs regardless of finish type. Not re-measured — total injury counts before and after were not captured.
- **EVENT-WEEK1** [filed 2026-11-11, EXAMPLE, two events] — ladder lists one event under two different weeks; one fighter booked at week 11 and week 15.
- **CONDITION-LABEL1** [filed 2026-11-11, EXAMPLE] — condition 62% and falling 5/week while labeled Rested/Ready.
- **CAMP-INTENSITY1** [filed 2026-11-11, EXAMPLE] — Coach's Corner says Moderate, Training Report says LIGHT; "this camp" total keeps counting after the fight.
- **RECAP-STALE-CARD1** [filed 2026-11-11, UNEXPLAINED] — off-week recaps re-show the previous card as current; one event number never appeared.
- **PURSE-PAYOUT1** [filed 2026-11-11, EXAMPLE] — offer $13,291 + $6,645 win bonus; paid $26,582. Van confirms he changed nothing in negotiation (2026-11-11). Paid amount is exactly twice the purse. Cause not measured.
  - HIDDEN-COST1 addendum 2026-11-30 (name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.5): Money that does not add up on screen; see filing §1.5.
- **OFFER-RESUBMIT1** [filed 2026-11-11, EXAMPLE] — back-button resubmit of an accepted offer returns "could not find offer".
- **RANK-MOVE1** [filed 2026-11-11, TREND ~50 fights] — winners move +3 regardless of opponent; one winner dropped.
- **TITLE-SHOT1** [filed 2026-11-11, EXAMPLE, two bookings] — title shots to #6 and #9 while #1 is booked against an unranked fighter.
- **RECORD-LIVE-ONLY1** [filed 2026-11-11, EXAMPLE] — strikes, takedowns and sub-attempt leaderboards hold only live-play totals under an all-time label.
- **Cosmetic batch** [filed 2026-11-11] — every prospect "High potential"; duplicate first/last names on two champions; tournament headlines flood the feed. FEED-FLOOD: 15 of 20 recent_news items in the PA export (deploy #10 step 12, cage_dynasty_week4.json) are amateur tournament winners. Addendum 2026-11-25 (playtest notes, wk-13 export): 9 of 20 recent_news items are tournament-winner lines (feed-flood consistent with the prior reading); all 9 use the identical template `"🏆 <name> (<R-L>) wins the Tournament."` with 9 distinct winners. The "duplicate first/last names on two champions" observation is corroborated at the 141-distinct-fighter level in the week-13 world; see NAME-POOL-REVIEW1.
- **CAREER-PHASE-BLANK1** [filed 2026-11-11, MEASURED one export] — career_phase is empty on all 55 fighters in the PA export (deploy #10 step 12, cage_dynasty_week4.json). Addendum 2026-11-25 (playtest notes, wk-13 export): re-measured — career_phase is the empty string on 55 of 55 exported fighters (9 champions + 45 ranked + 1 player) in outputs/playtest_week13_export.json. Same symptom; forward.
- **REAL-NAME1** [filed 2026-11-11, EXAMPLE, two saves] — generated fighters carry exact full names of real athletes (three observed).
- **EXPORT-RANK1** [filed 2026-11-11, cosmetic] — export lists the champion as rank 1; the UI ranks contenders from 1.
- **HISTORY-METHOD-GAP** [filed 2026-11-11, TREND two saves] — pre-gen lineages are almost all TKO while live cards run about one third submissions; see METHOD-MIX1.

**New dockets from PA playthrough 2026-11-17 (deploy #11, PA fe4d8b3)** (Van, one fresh save, week 2; all OBSERVED once and not traced unless marked):
- **TRAINING-LOCK1** [filed 2026-11-17] — rethink the Training page. Van: the per-attribute lock may not be needed now that target numbers are shown. Not ruled.
- **TRAINING-TEMPLATES1** [filed 2026-11-17] — more than one training template per fighting type. Van. Waits on STYLE-TYPES1.
- **EXPORT-DRAW-NAMES1** [filed 2026-11-17, OBSERVED] — the export prints a draw as " def.  (Draw R3)" with both names blank; the recap page shows both names.
  - 2026-11-17, second save: two more draws exported with blank names; three of three draws seen.
- **WEIGHT-CUT-LABEL1** [filed 2026-11-17, OBSERVED] — Featherweight fighters show "Cutting from Bantamweight", the lighter class. Two of two Featherweights viewed.
- **HEIGHT-REACH-UNIFORM1** [filed 2026-11-17, OBSERVED] — seven of seven fighters viewed, Strawweight to Middleweight, show 5'10" and 72"" reach; the inch mark is doubled.
- **RECAP-RANK1** [filed 2026-11-17, OBSERVED] — the recap showed a winner "#5 -> #5" while his page and the ladder showed #3 the same week. For the export's rank offset see EXPORT-RANK1.
- **SUB-ATTEMPT-COUNT1** [filed 2026-11-17, OBSERVED] — Record Book shows 9 submission attempts for a BJJ Specialist whose only live fight was a round-1 submission.
- **STARTER-OVR1** [filed 2026-11-17, OBSERVED] — the player's starting prospect was 79 overall; a sitting champion in the same world was 79. Not ruled.
- **CHAMP-STYLE-WATCH1** [filed 2026-11-17, TREND, one world] — five of nine champions are Counter Strikers, all undefeated.
  - 2026-11-17, second world (PA a61a78f): one of nine champions is a Counter Striker; three are Ground & Pound. The first world's pattern did not repeat.
- **METHOD-MIX1 addendum** [filed 2026-11-17, TREND, n=18, two live cards on fe4d8b3] — 12 TKO, 0 KO, 2 SUB, 3 DEC, 1 draw.
- **SLOW-WEEK1 addendum** [filed 2026-11-17] — Van's estimate on PA, about 30 s for new game and about 45 s for the first week advance. No baseline taken.
  - Addendum 2026-11-30 (playtest_notes_2026-11-30.md §1.14): Speed: event weeks are slow, no-event weeks are instant; see filing §1.14.
- **COSMETIC batch 2026-11-17** [filed 2026-11-17, OBSERVED] — "Boxing_coach" shown raw; scout text "Solid: Elite"; nine "wins the Tournament" headlines with no tournament name; "79 OVR -> 0.0" on the Training page.
  - 2026-11-17: coach text 'their bjj specialist will exploit your submissions (54)'; 'wrestling_coach' shown raw; scout 'World-class ground game' at submissions 67 and guard 68. Cause of the coach line (READ): the reason string is built as 'Their <style> will exploit your <threat> (<value>)' and lowercased whole in `_build_coach_quote`.

**New dockets 2026-11-17 (deploy #12, PA a61a78f)**:
- **QUEUE-ORDER1** [ruled, Van 2026-11-17; amended 2026-11-18] — 2026-11-17: INJURY-SUB-UNBUILT1; GAMEPLAN-SUB-FLOOR1; STYLE-MOD-REMOVE1; style-mechanics census; PAIRED-HARNESS1 into the repo; design-draft rulings, then Sambo. Same day Van agreed to run the census early, read-only. 2026-11-18, Van left placement to the architect: docs filing for d642de0; deploy d642de0 alone; census resumes; technical-submission finish lines (SUB-FINISH-TAP-WORDING1); GAMEPLAN-SUB-FLOOR1; STYLE-MOD-REMOVE1; PAIRED-HARNESS1; design rulings, then Sambo.
- **INJURY-SUB-UNBUILT1** [filed 2026-11-17, MEASURED] — Van ruled injury submissions removed as a finish type (2026-11-12; SUB-RATE1 addendum 2026-11-13). Not built: fight_integration.py:2068 at a61a78f still writes "Submission (Injury - <name>)". In the paired run they were 86 of 276 submissions in control, 70 of 279 in the noise arm and 52 of 232 under the cut (outputs/cut_deploy_phase0b_2026-11-17.txt:139, :145, :151). The string is read at awards.py:60 and game_bridge.py:10192, :14108, :18514. See LIVE-METHOD-FORMAT1: the marker is dropped at the store boundary, so the player meets these finishes through the injury headline, not the method. Needs its own Gate 0. Queue position not ruled. Status 2026-11-18: BUILT LOCAL d642de0 (three files: fight_engine.py +7/-4, fight_integration.py +10/-48, game_bridge.py +0/-116). All gates G1-G6 PASS. G6 paired pool SUB 244/1221 = 19.98% (one world 20.15%), TECH_SUB 78 of 244 = 32.0%, INJ 0 across all 1221. Not pushed, not deployed. Status 2026-11-22 (local; 2026-11-23 UTC): SHIPPED ON PA at 2b43562 (deploy #13; push 2026-11-20 04:50:35 UTC, reload 2026-11-23 02:34:12–18 UTC; filing claude/deploy13_2026-11-19.md). Van 2026-11-17: the technical-submission finish lines get their own commit. Filing: claude/injury_sub_unbuilt1_build_filing_2026-11-18.md.
- **SUB-TYPE-MIX1** [filed 2026-11-17, MEASURED, three arms, 3,633 fights] — control arm, counting injury and technical variants: armbar 86, rear naked choke 52, twister 36, calf slicer 31, americana 16, arm triangle 16, kimura 13, neck crank 12, guillotine 2, triangle 1 (outputs/cut_deploy_phase0b_2026-11-17.txt:17-53). Twister and calf slicer are third and fourth in all three arms. Not ruled. An earlier harvest shows the same ordering (LIVE-METHOD-FORMAT1, 2026-11-12: armbar 58, twister 32, calf slicer 29, rear naked choke 29, of 215). Addendum 2026-11-25 (style-census filing §8): on the 402-fight F4a one-world capture (seed 20261114, 52 weeks), the sub-type counts (Submission + Technical Submission combined) are: armbar 32 (22+10), rear_naked_choke 11 (7+4), calf_slicer 9 (5+4), twister 9 (4+5), arm_triangle 4 (3+1), neck_crank 3 (2+1), americana 2, guillotine 2 (1+1), kimura 1, north_south_choke 1, von_flue_choke 1 — pool 75; no triangle_choke row. Complete enumeration at outputs/style_census_part3.txt:6457-6481.
- **GAMEPLAN-SUB-FLOOR1** [filed 2026-11-17, OBSERVED, not measured] — on the fight camp page the coach recommended Hunt the Finish ("Sub attempt rate +20%") to a Ground & Pound fighter with submissions 54, against a BJJ Specialist the scout report says to keep off the ground. Under the cut a non-BJJ fighter below submissions 80 has no guaranteed attempt. Whether this game plan changes anything for such a fighter is not measured. READ, not measured: `_gameplan_from_specialty` in game_bridge.py returns SUBMISSION for any wrestling or grappling coach, with no fighter or opponent input; the page labels this as coach bias.
- **EVENT-NUMBER-GAP1** [filed 2026-11-17, OBSERVED once] — the export at week 6 lists events 61 (week 1), 62 (week 2) and 64 (week 5); no 63. Addendum 2026-11-25 (playtest notes, wk-13 export): the week-13 export shows each of events 65-69 once. In the one-world live-capture log at outputs/scp3_logs/f4_live_capture.log (seed 20261114, 52 weeks, 402 fights held), every even-numbered event 62-100 (20 of 20) appears under two consecutive weeks and every odd-numbered event 61-99 (0 of 20) does not. Example: event 62 at Wk 2 and Wk 3 at outputs/pcp_logs/v3.log:117 and :131. READ (emitter at cage_dynasty_web/game_bridge.py:16101 and its two callers at game_bridge.py:16720 and :17008): the line prints at card-build time, so a duplicate-numbered entry is a re-list, not two events. NOT MEASURED by a run (no fight-set-equality / dedup probe across the two entries). See SCHED-LOG-OBS1.

**New dockets 2026-11-18 (INJURY-SUB-UNBUILT1 build filing, local d642de0):**
- **SUB-FINISH-TAP-WORDING1** [filed 2026-11-18, MEASURED] — on the commit's fixed set (1500 narrated fights, NEW code), submission finish lines contain the word "tap" case-insensitive in 23 of 100 Technical Submissions (23.00%) and 62 of 166 taps (37.35%). Pool: `FINISH_TEMPLATES["submission"]` at `narrative/commentary.py:2350-2357`. Dispatcher at `narrative/commentary.py:3587` (preceded by the `elif "sub" in method_lower:` check at `:3586`) keys on `'sub' in method.lower()`, so Technical Submission and Submission (tap) route to the same 6-entry pool. The wording is accurate for a tap, wrong for a Technical Submission (sleep from a choke or stoppage from a joint lock). Taps 62/166 and technical submissions 23/100 differ; not explained. Separate from the cold `FIGHT_OUTRO_SUBMISSION` pool (see `FIGHT-OUTRO-DEAD1`).
- **FIGHT-OUTRO-DEAD1** [filed 2026-11-18, MEASURED + READ] — `narrative/commentary.py:4611` (inside `narrative/commentary.py:4610` `elif 'submission' in method_lower or 'sub' in method_lower:`) picks the fight outro from a single pool `FIGHT_OUTRO_SUBMISSION` (`:472-480`) for every method whose lowercased form contains "submission" or "sub". Pool line 478 reads `"{loser} goes to sleep in the choke! {winner} with the technical mastery!"` — wrong wording for a joint-lock Technical Submission (armbar/kimura/calf slicer), which is a stoppage, not a choke sleep. MEASURED: `generate_fight_outro` at `:4578` has ZERO callers in `cage_dynasty_web/` or `narrative/`; the pool is cold code on HEAD and never emits in the live path. Direct call confirms the pool fires if invoked (`outputs/injury_sub_precommit.txt:69`). Delete or wire: not ruled.
- **TECH-SUB-SHARE1** [filed 2026-11-18, MEASURED] — on the G6 paired pool (3 worlds, seeds 20261114/15/16, 1221 fights), 78 of 244 submission wins are Technical Submissions (choke → sleep 16; joint-lock → stoppage 62), per `SUBMISSION_KIND` at `fight_engine.py`. The share of Tech Sub within SUB is 31.97%. The filed cut arm, before the build, had 52 injury-form finishes in 232 submissions (`outputs/cut_deploy_phase0b_2026-11-17.txt:151`). Architect's view, unsourced: far more frequent than real fights. Not ruled. Addendum 2026-11-25 (style-census filing §8): the F4a 402-fight one-world capture reads Technical Submission 28 / Submission 47 = 37.3% Technical share, separate from the G6 paired pool. 28 Technical rows + 47 regular rows + 0 triangle_choke, by complete enumeration at outputs/style_census_part3.txt:6453-6482.
- **INJURY-FORM-LEFTOVERS1** [filed 2026-11-18, READ] — after INJURY-SUB-UNBUILT1 build, no writer produces `Submission (Injury - X)` in the live path, but two artefacts remain:
  - `awards.py:60-63` strips the `Injury - ` marker for the specialty string; UNREACHABLE for new output (no writer).
  - `game_bridge.py` keeps two comments describing the old Injury form: `"Submission (Injury - armbar)"  → injury (OK by accident pre-C22)` and `"Submission (Injury - …)") are submission wins for career-`. Both are inside substring-collapse blocks that still work correctly; comments are historical.

  Van 2026-11-17: no fix for old saves.
- **FIGHT-COMMENTARY-ARTICLE1** [filed 2026-11-18, OBSERVED, four samples] — commentary generates `"transitions to a Armbar! This looks TIGHT!"` and similar: the article "a" is wrong before the vowel sound in "Armbar", "Americana", "Arm Triangle". Observed in four samples from `outputs/injury_sub_precommit.txt:87-176` (section 5): k=8 "a Armbar", k=72 "a Americana", k=96 "a Armbar", k=151 "a Arm Triangle". Same class as the existing row **HOF induction cosmetic "a All-Time Great"** which fixes the same article-before-vowel problem at `_induct_into_hof` in `game_bridge.py`; this is a sibling at a different site. The **Cosmetic batch** and **COSMETIC batch 2026-11-17** rows do not mention articles. Not ruled.
  - Addendum 2026-11-30 (playtest_notes_2026-11-30.md §1.7): Fight commentary; see filing §1.7.

**New dockets 2026-11-19 (deploy #13, PA 2b43562):**
- **SEND-INPUT-500-1** [filed 2026-11-24, observed 2026-11-20 and 2026-11-23 UTC, MEASURED on 2 bash consoles across 2 sessions] — PA Web-API endpoint `POST /api/v0/user/vandopegaming/consoles/<id>/send_input/` returns HTTP 500 with the PA "Server Error :-/" feedback-dialog HTML body. Metadata endpoint `GET /api/v0/user/vandopegaming/consoles/<id>/` returns HTTP 200 on the same console in the same session. Distinct console IDs observed: two — `47103182` and `47055546`. Observations: 2026-11-20 04:50:02 UTC `47103182` bare newline 200 (control, `outputs/deploy13_run_2026-11-19.txt:147-152`); 2026-11-20 time NOT ON DISK (between 04:50:02 and STOP 04:52:07) `47103182` send_input with step-3 command string 500 (`:178-464`); 2026-11-20 same bracket, a second `47103182` attempt and a `47055546` attempt both 500 (summarised `:478-479`; per-attempt UTC NOT ON DISK); 2026-11-23 02:23:32 UTC `47103182` bare newline 500 (`:549-553`); 2026-11-23 time NOT ON DISK (cross-check) `47055546` bare newline 500 (`:563-564`); 2026-11-23 02:36:20 UTC `47103182` bare newline 500 (end-of-deploy probe, `:891-895`). Metadata control: `GET /consoles/47103182/` returns HTTP 200 on 2026-11-23 (`:574-576`). Cause not established. The 2026-11-20 04:50:02 → 04:50:xx pair shows the same console returned 200 for a bare newline and 500 for a command string within the on-disk bracket [04:50:02 UTC, 04:52:07 UTC]; not a cold-console failure (HTTP 412). Workaround used in deploy #13: Van paste-transport for Steps 3 + 5 under in-thread authorization (Van ruling 2026-11-24: any PA console step may be pasted when the console API fails, whatever the HTTP status; the paste is the artifact; to be written into `claude/deploy_procedure.md` v1.2). See `claude/deploy13_2026-11-19.md` §5 + §6.

**New dockets 2026-11-25 (style census, engine 2b43562):**
- **POS-DURATION-DEAD1** [filed 2026-11-25, MEASURED] — `fight_state.position_duration` is never incremented in the live path (pd=0 in 54,521 select_action calls / 500 fights, outputs/post_census_probes.txt:190-212). Downstream reads at fe:1756 (the ENTER_TRUCK gate `_bm_duration = getattr(fight_state, 'position_duration', 0)`) read 0 forever in the live path (READ at outputs/post_census_probes.txt:246-247). Three downstream branches are dead in the live path as a consequence: BR-FE-37 (outer=886 secured=0), BR-FE-38 (outer=886 secured=0), BR-FE-39 (outer=47,925 secured=0) all at outputs/style_census_part3.txt:6174-6177. NOT MEASURED: the game-level effect of a live-path pd increment (no sandbox run has flipped the gate on and measured finish-mix shift).
- **BOTTOM-MENU-GAP1** [filed 2026-11-25, MEASURED] — is_top=False fighter in MOUNT/SIDE_CONTROL_TOP/BACK_MOUNT selects 0 grappling actions and strikes only ELBOW_UPWARD (2,529 of 2,529 bottom-side strikes). Evidence: outputs/post_census_probes.txt:283-316. NOT MEASURED: effect on fight outcomes.
- **BACK-MOUNT-TOP-STRIKES1** [filed 2026-11-25, MEASURED] — is_top=True in BACK_MOUNT also routes to `[ELBOW_UPWARD]`; 8,096 of 11,508 ELBOW_UPWARDs across 500 fights come from this top-side fall-through. Evidence: outputs/post_census_probes.txt:1224-1246; outputs/post_census_probes.txt:1413-1417. NOT MEASURED: equivalent gaps for CRUCIFIX_TOP / TURTLE_TOP outside the ten sampled positions.
- **DCD-SEMANTICS1** [filed 2026-11-25, MEASURED] — `dominant_control_duration` counts position-changes-into-cluster via `apply_position_change`, not clock ticks; direct `fight_state.position =` writes in fi (:1055, 1646, 1659, 1760, 1911, 2295) carry dcd across unchanged. Evidence: outputs/post_census_probes.txt:1366-1405. NOT MEASURED: how often the carried-dcd state reaches a position_secured check with a value above the gate threshold.
- **CLOSED-GUARD-NO-TOP1** [filed 2026-11-25, MEASURED] — `closed_guard_bottom` is seen only from the bottom actor (`top=0`, `bot=83` across 500 fights). Cause NOT ESTABLISHED in the two source files. Evidence: outputs/post_census_probes.txt:1252-1252; outputs/post_census_probes.txt:1252-1264. NOT MEASURED: a positive test that no `apply_position_change` ever routes a `new_top=<id>` into `closed_guard_bottom`.
- **STRIKES-UNREACHABLE1** [filed 2026-11-25, MEASURED] — nine `StrikeType` values (BACKFIST, SIDE_KICK, SPINNING_BACK_KICK, WHEEL_KICK, AXE_KICK, OBLIQUE_KICK, KNEE_HEAD, ELBOW_VERTICAL, ELBOW_SPINNING) are on no branch of `get_available_strikes`; BR-FI-02 `knee_head` damage mult and the WHEEL_KICK/SPINNING_BACK_KICK spin bonus at fe:2666 are therefore unreachable. Evidence: outputs/post_census_probes.txt:683-691 + outputs/post_census_probes.txt:693-740; outputs/style_census_part3.txt:6260-6274. NOT MEASURED: whether any of the nine strikes are referenced in the player-facing training UI.
- **STYLE-TOKENS-UNREACHABLE1** [filed 2026-11-25, MEASURED] — three style tokens pass their cond check but no fighter in either population carries a label containing the token: SAMBO (BR-FE-18, cond_f1d=51,015 body_f1d=0), KARATE (BR-FE-42, cond_f1d=611,322 body_f1d=0), BRAWLER (BR-FI-03, cond_f1d=198,918 body_f1d=0). Evidence: outputs/style_census_part3.txt:6621-6623; outputs/style_census_part3.txt:6693-6695; outputs/style_census_part3.txt:6714-6716. NOT MEASURED: whether a player entering SAMBO / KARATE / BRAWLER through the player-create path produces a live fight whose branch fires.
- **DEAD-HOST1** [filed 2026-11-25, MEASURED] — BR-FE-45 and BR-FE-46 are gated inside `fight_engine.simulate_exchange`, which has `func_enters[simulate_exchange] f1d=0 live=0` on the live/narrated path. Evidence: outputs/style_census_part3.txt:6702-6704; outputs/style_census_part3.txt:6705-6707. NOT MEASURED: pre-gen column fire counts for the two ids are not re-measured in this filing.
- **PROSPECT-LABEL1** [filed 2026-11-25, MEASURED] — on the real prospect population (G8, 500 prospects), input-vs-output agreement is 109/500 = 21.8%; Balanced is 243/500 = 48.6%. Evidence: outputs/style_census_part3.txt:7554-7583; outputs/post_census_probes.txt:1083-1115. NOT MEASURED: the player-choice path (player-entered style vs derived output).
- **LABEL-MARGIN1** [filed 2026-11-25, MEASURED] — the +5% country bump flips 48 of 688 argmax-path labels (7.0%) vs raw scoring (outputs/post_census_probes.txt:495-497). Equal-weight recomputation on the same 688: Counter Striker 108 actual vs 66 equal-weight; Ground & Pound 122 actual vs 66 equal-weight (outputs/post_census_probes.txt:523-534). NOT MEASURED: whether re-centering the ten raw weight sums to equal values changes the 48/688 flip count.
- **PLAYER-PATH-UNMEASURED1** [filed 2026-11-25, INFERRED] — 3-week V3 reading shows `rre_fights: 0` (outputs/post_census_probes.txt:1020-1022); the 402-fight F4a live world (52 weeks, same seed) carries no on-disk player-vs-AI classification in the two source files. NOT MEASURED: a direct `rre_fights` count over the full 52-week F4a world.
- **HARNESS-GAMEPLAN-MUTATION1** [filed 2026-11-25, MEASURED] — `simulate_narrated_fight` applied with `Gameplan(aggression=+1)` mutates the passed `FighterAttributes` in place by +4/+4 (boxing/kicks). Evidence: outputs/post_census_probes.txt:1311-1314; outputs/post_census_probes.txt:1322-1324. NOT MEASURED: whether any harness other than F1 reuses attrs and also passes gameplans.

**New dockets 2026-11-25 (playtest notes, week-13 export):**
- **NAME-POOL-REVIEW1** [filed 2026-11-25, OBSERVED (Van 2026-11-24)] — Van: not hated, happens often, wants to review the pool later and have enough variety not to keep seeing the same names. Week-13 export has 141 distinct fighters reachable from rankings + champions + fight strings + player camp + news; of those, 27 of 106 first names (25.5%) and 29 of 104 last names (27.9%) repeat on at least two fighters. Top-repeat last names: Bonjasky, Thomas, Rodrigues (×4 each); Rakhmonov, Yusuff (×3 each). Top-repeat first names: Remy (×4); Carlos, Diego, Dylan, Patrick, Richard, Scott (×3 each). 1 fighter has first and last name identical ("Usman Usman"). 2 fighters carry the spelling "Vincius". Full sorted list of all 141 names at outputs/playtest_week13_names.txt for Van's later review. NAME-COLLISION1 (near-miss surnames between distinct fighters) is a different question and is not amended here. NOT MEASURED: whether the repetition rate falls / stays as the world ages past week 13; which pool entries source the repeated names. Not ruled.
- **OFF-WEEK1** [filed 2026-11-25, MEASURED: no event at weeks 9 and 12 in a 7-week window (events 65-69 at weeks 7, 8, 10, 11, 13 — outputs/playtest_week13_export.json `recent_events[*].week`); NOT MEASURED: whether this is by design, and whether built cards are discarded on the skipped weeks]. Addendum 2026-11-25 (SCHED-LOG-OBS1 cross-check): in the live-capture log outputs/scp3_logs/f4_live_capture.log (one world, seed 20261114, 52 weeks), event 66 is listed under Wk 8 and Wk 9 and event 68 is listed under Wk 11 and Wk 12. The export's missing weeks 9 and 12 coincide exactly with the second listed week of events 66 and 68 in the log world. Cause NOT ESTABLISHED.
- **PLAYTEST-OBS1** [filed 2026-11-25, OBSERVED, architect, not in the export] — two items from Van's playtest pages that the week-13 export cannot show: (a) a debutant matched against a ranked #11 opponent — the export's `rankings[*]` only carries ranks 1-5 per division and fight rows do not annotate opponent rank, not re-measured; (b) injuries labelled "Career" carrying a finite timer (32 weeks) — the export has 0 case-sensitive matches for "Career" and the two injury news lines present carry no severity label or timer. Underlying site tracked by INJURY-DOUBLE1 (claude/backlog.md:19) and INJURY-SUB-UNBUILT1 (claude/backlog.md:54); this row adds nothing to them.
- **SCHED-LOG-OBS1** [filed 2026-11-25, MEASURED in outputs/scp3_logs/f4_live_capture.log — one world, seed 20261114, 52 weeks, 402 fights held, TREND] — scheduling observations from the architect's playtest list, measured instead from the live-world capture log (a "count" is log lines unless noted; "pairing" is the literal `A vs B` text; "canonical pairing" is the unordered pair): 814 LEAD-TIME OVERFLOW log lines across 397 distinct `A vs B` pairings (382 canonical), most-dropped canonical pairing = 11 log lines (three canonical pairings tied); by reason, 175 of 814 overflow lines read `at capacity`, 639 read `locked`; of the 382 canonical dropped pairings, **29 later appear on a printed card** (a card LISTING per the emitter READ below; 22 of those 29 at a log line after that pairing's first drop line), **353 appear on no printed card**; independently, the log carries 401 held-fight RESULT lines (shape `[ME|CM|MC|PR|EP] A def. B via <METHOD> R<n>`, matched against the 402-capture summary at the log-tail JSON) covering 389 distinct canonical held pairings, and **80 of 382 canonical dropped pairings also appear as a held RESULT** in this log. INSTRUMENT NOT VALIDATED: neither pairing match (printed-card, held RESULT) was checked against a known case, and held-vs-listed overlap was not computed; 29 and 80 are lower bounds. The held match does not test whether the fight came before or after the drop. The two counts disagree (29 listed, 80 held); cause not established. 1,352 LEAD-TIME QUEUE log lines of which 653 are negative-lead (-1w 268, -2w 248, -3w 137, <=-4w 0). 40 distinct event numbers (61-100) across weeks 1-60; every even-numbered event 62-100 (20 of 20) appears under two consecutive weeks, every odd-numbered event 61-99 (0 of 20) does not. 8 event entries show 0 fights: (63, Wk 4), (64, Wk 5), (70, Wk 14), (71, Wk 16), (72, Wk 17), (87, Wk 40), (93, Wk 49), (98, Wk 57). Example citations: LEAD-TIME OVERFLOW at outputs/scp3_logs/f4_live_capture.log:308, :310, :311; negative-lead queue at outputs/pcp_logs/p4.log:232, :233, :234 (P4 style-mod world probe, same seed); event 63 at Wk 4 with 0 fights at outputs/pcp_logs/v3.log:219 (V3 style-mod control probe); event 62 at Wk 2 and Wk 3 at outputs/pcp_logs/v3.log:117, :131. READ: the `📅 Cage Dynasty N (Wk W) — F fights:` line is emitted by `_print_event_card` at cage_dynasty_web/game_bridge.py:16101, called from two card-build sites at game_bridge.py:16720 and :17008; `W` is the event's scheduled `target_week` and the line prints when a card is LISTED (built or re-built), not when the event is held. NOT MEASURED: cause of the duplicate-numbered re-list under a second consecutive week; whether the re-list carries the same fight set; which fights the overflow drops discarded; whether a pairing absent from every printed card can still be held; whether dropped fighters were rebooked against other opponents.
  - SCHED-LOG-OBS1 addendum 2026-11-27 (cadence_sandbox_filing_2026-11-27.md §8 items 1-2, FALSE AS WRITTEN): (1) "29 later appear on a printed card" was a parser bug — corrected count is 128 dropped pairings also listed on a card, 116 of them after their first drop. (2) The "queued into past events" framing (playtest_notes_2026-11-25.md §4 heading) is FALSE AS WRITTEN: the printed lead on LEAD-TIME QUEUE is relative to the card being built, not to the current week (per filing §3 item 5), so a negative-lead line does not mean a fight queued into the past.

**New dockets 2026-11-27 (cadence sandbox filing, nothing shipped):**
- **BOOKING-LEDGER1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §9.4 step 1, §7 defect 12] — Single booking ledger: one place to book, to cancel with a logged reason, and to ask "is this fighter booked". Step 1 of the architect's order of work; no behavior change at first, prove equivalence. Rationale (filing §7 defect 12): booked sets are rebuilt at each site from `_scheduled_fights`, `_upcoming_cards` and `_ai_deferred_bookings`, and at least six sites can remove a fight — this is why every sandbox scheduler lost fights (READ + INFERRED, line numbers UNVERIFIED in outputs/cadence6.txt).
  - BOOKING-LEDGER1 addendum 2026-11-28 (booking_ledger1_gate0_filing_2026-11-28.md §12 item 1): status Gate 0 complete; this filing is the record; next is the design note.
  - Design 2026-11-28: claude/booking_ledger1_design_v0_1.md, D1-D8 ruled by Van. Next: S1 LEDGER-AI-WRITES, starting with gate G1 (baseline stability) on the unmodified tree. Nothing built.
  - S1 2026-11-28: committed at 8c4d6ce (booking_ledger1_s1_filing_2026-11-28.md). Not pushed, not deployed. booking_ledger.py is a second runtime file for the deploy gate. Next: S2 LEDGER-PLAYER-WRITES.
  - S2 2026-11-30: committed at ad297f6 (booking_ledger1_s2_filing_2026-11-30.md). All three booking stores are behind the ledger; UNROUTED 0. Not pushed, not deployed. Van 2026-11-30: order is S3 LEDGER-ASK, then OFFER-BOOKED-OPP1, then S4 LEDGER-PAGES (changes the order in design D8); S1 and S2 go to PA together as their own deploy before OFFER-BOOKED-OPP1. Next: S3.
  - Cadence sandbox filing addendum 2026-11-28 (booking_ledger1_gate0_filing_2026-11-28.md §12 item 14): branches sandbox/cadence-J2, -K2 and -K-from-K exist and are not listed in that filing; `claude/sched_diag_2026-11-26.md` does not exist.
- **CADENCE1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §9.4 steps 2-3, Van's rulings §2 items 1/3] — Schedule rebuild: no off week, weekly cards of 8 fights, big card of 12 fights every 5 weeks, big cards with their own names and numbering; rest by rank. Van 2026-11-26: no off week; weekly 8 and big 12; big cards get own names and numbering. Readers of `_event_number_from_name` named first.
- **TITLE-SCHED1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §9.4 step 4, §9.2 items 2-6 and 10] — Title scheduler with reserved headline slots per filing §9.2. Architect defaults (filing §2 items b, c, f): at least 70% of title shots to a top-5 contender at booking and at least 85% coming off a win; short-notice title replacement with a floor of 4 weeks since the last fight and not after a knockout loss; two title fights on a big card when two are ready, one if not, never three.
  - TITLE-OFFWEEK1 addendum 2026-11-30 (name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.1b): Title fights placed on no-event weeks; see filing §1.1b.
- **MATCHMAKING-RULES1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §9.4 step 5, §9.2 items 7-9] — Rematch and matchmaking rules per filing §9.2 items 7-9. Architect default (filing §2 item a): no rematch within 52 weeks unless earned.
- **HYBRID-OFFERS1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §9.3 and §9.4 step 6, Van 2026-11-27 ruling 9] — HYBRID SYSTEM: the matchmaker proposes, the fighter answers; AI fighters get the same options as the player. Unifies the two personality systems; includes player parity.
- **ROSTER-SUPPLY1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §7 defects 6-7, §9.4 "separate diagnoses"] — Diagnose defects 6 and 7: no new fighter fought and no fighter id entered the roster in 104 weeks in any harness run, and zero fighters left the active roster in 104 weeks; whether aging is enabled in the harness is unknown so defect 7 may be a harness property (MEASURED on one world's snapshots). Read-only first.
- **REMATCH-GATE-ORDER1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §7 defect 8] — Confirm `fight_history` ordering and what `_weeks_since_fought` returns (READ item 4 of the filing, UNVERIFIED item 15). Rematch gates may measure from the first meeting rather than the most recent. Read-only first.
- **TITLE-CAP-HANDOFF1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §7 defect 3] — The 2-title cap is not enforced at queue hand-off (MEASURED: 3 on a card).
- **HANDOFF-AVAIL1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §7 defect 4] — Queue hand-off does not re-check availability (READ of sandbox diffs that added the check; gaps under rest MEASURED in sandbox F).
- **CHAMP-OVERWORK1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §7 defect 9] — One champion defended 8 times in 104 weeks (MEASURED, one world). Re-measure on more than one world before any fix.
- **PLAYER-AVAIL-PARITY1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §7 defect 10, §2 default e] — Player fights skip the availability check at card injection (READ). The player's fighter must follow the same rest, rematch and title-shot rules as AI (architect default §2 item e).
- **WEEK4-DEAD-SLOT1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §3 item 3, §7 defect 2] — Week 4 had no event; event 63 was listed four times with 0 fights; the 2026-11-17 player export shows the same gap (events 61, 62, 64). MEASURED; mechanism INFERRED. Filing §11 item 12 says add if not already present from the 2026-11-26 scheduler filing; no row of this name is present.
  - WEEK4-DEAD-SLOT1 addendum 2026-11-28 (booking_ledger1_gate0_filing_2026-11-28.md §12 item 13; see filing §4 item 7).
- **OFF-WEEK-DISCARD1** [filed 2026-11-27, cadence_sandbox_filing_2026-11-27.md §3 item 2, §7 defect 1] — 17 off weeks in a 52-week harness run; on each, a card had been built and was discarded (READ: game_bridge.py off-week branch; the code comment names it KNOWN DEBT). Event labels collide on off weeks. Filing §11 item 12 says add if not already present from the 2026-11-26 scheduler filing; no row of this name is present. Related existing row: OFF-WEEK1 (2026-11-25) measured the no-event weeks from the week-13 export but did not name discard; this row names the discard mechanism per the off-week-branch READ.
  - Addendum 2026-11-28 (S1 filing section 4 item 3): a player fight was held alone on off week 15 in one scripted run. MEASURED once.
  - Addendum 2026-11-30 (S2 filing section 4 item 4, MEASURED once): in the scripted negotiation run the player's fight was fought in week 15 as the only fight of its event, while its card copy was journaled OFF_WEEK_DISCARD.
  - OFF-WEEK-DISCARD1 addendum 2026-11-28 (booking_ledger1_gate0_filing_2026-11-28.md §12 item 12, MEASURED): 13 cards and 153 of 459 fights in 40 weeks.
  - OFF-WEEK-BOOK1 addendum 2026-11-30 (name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.1): Fights booked onto weeks with no event, then never run; see filing §1.1.

**New dockets 2026-11-28 (BOOKING-LEDGER1 Gate 0 filing, nothing shipped):**
- **OFFER-BOOKED-OPP1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 1; READ for which stores each site consults, MEASURED for the 3 of 3 offers and the one accepted case] — Player-side code cannot see AI bookings. Inbound offers, challenges, the acceptance odds and the negotiation page consult only the player's list. 3 of 3 inbound offers named a fighter already on a card; one accepted case produced fights in back-to-back weeks for the opponent. Architect decision (filing §1 item 3, open to reversal by Van): next after BOOKING-LEDGER1, before CADENCE1.
- **CARD-CAP-PLAYER1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 2, MEASURED once] — A player fight injected into a full card makes it 13.
  - Addendum 2026-11-30 (playtest_notes_2026-11-30.md §1.6): Card size; see filing §1.6.
- **NEG-NOT-SAVED1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 3, READ (filing §3.5)] — Negotiations are probably lost on save and reload. Read-only reload test first.
- **NEG-NO-EXPIRY1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 4, partly READ, partly not established] — An open negotiation blocked new challenges from week 2 to at least week 30 in one 0b run. No expiry site was found other than the load reset; a rebind at :12922 was not printed.
- **NEG-EVENT-NAME1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 5, MEASURED once] — The negotiation's event name can differ from the card's.
- **PLAYER-BOOK-SIDE-EFFECT1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 6, MEASURED once] — Accepting a negotiation for a week with no card runs AI matchmaking for that card as a side effect (7 queue adds).
- **CALLOUT-ODDS1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 7; MEASURED once for the acceptance and the roll, INFERRED for the chance] — A debut prospect rated about 54 and unranked had a challenge accepted by the number 3 contender on a roll of 0.77. The chance was not captured. By the formula as cc described it the chance is near 0.9 for a Warrior coming off a loss. Under HYBRID-OFFERS1.
- **TRAINING-BOOKED-VIEW1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 8, READ of raw rows only] — Training and maintenance functions decide by the player's list only, so an AI fighter on a card may look unbooked to them. Read-only first.
- **QUEUE-CHURN1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 9, MEASURED] — 58 percent of queued pairings are dropped at hand-off, and a queued fighter counts as booked to the AI builder meanwhile. Whether a queued pairing should count as a booking is a design call that the schedule rebuild will reopen. Under CADENCE1.
- **FIGHT-ID-FORMAT1** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §8 item 10, READ and INFERRED (filing §3.3)] — Fight id formats differ between AI and player fights and neither is stable under a move or a rematch. Decided in the ledger design.
- **Stale references note** [filed 2026-11-28, booking_ledger1_gate0_filing_2026-11-28.md §12 item 15] — `_simulate_ai_fights_week` does not exist at HEAD (0 hits with a positive control). Older backlog text that cites it as a live site is history.
- **LOAD-REPLAY1** [filed 2026-11-28, S1 filing section 4 item 2] — Play after loading a save is not reproducible run to run on unmodified code, with and without re-seeding random and uuid. MEASURED on one save. Cause not established. No gate may rely on a loaded-game comparison until it is.
- **TESTS-COLLECT1** [filed 2026-11-28, S1 filing section 3] — pytest stops on a collection error in tests/test_fight_engine.py (cannot import FightingStyle from simulation.fight_engine). MEASURED. The suite currently checks nothing.
- **RIVALRY-WALLCLOCK1** [filed 2026-11-28, S1 filing section 4 item 1] — Rivalry date, last_updated and started_date hold wall-clock time, not game time. MEASURED in the save. Whether any page shows them is not measured.
- **LOAD-TRIM-ORDER1** [filed 2026-11-30, booking_ledger1_s2_filing_2026-11-30.md section 4 item 1, MEASURED on one save, order READ] — The load-time card trim runs before the saved cards are restored. Fresh load: the trim loop walks nothing and a 13-fight card in the save comes back with 13. Load into a live game (the web path): it trims the cards already in memory, prints CARD TRUNCATE, and those cards are then replaced by the saved ones. Not fixed. Architect recommendation, not ruled: delete the trim once CARD-CAP-PLAYER1 stops cards exceeding the cap.
- **PLAYER-STRIP-SILENT1** [filed 2026-11-30, booking_ledger1_s2_filing_2026-11-30.md section 4 item 2, MEASURED once by direct call] — Placing a player fight on a card removes any AI fight on that card involving either fighter. One case: the opponent's AI fight was removed; the function does not rebook the other AI fighter (READ); whether the pipeline later books him is not measured. Journaled as PLAYER_INJECTION_STRIP since ad297f6. Did not fire in the two scripted player runs. Van 2026-11-30: re-measure after OFFER-BOOKED-OPP1, with CARD-CAP-PLAYER1.
- **NOT-CLEARED-REASON1** [filed 2026-11-30, booking_ledger1_s2_filing_2026-11-30.md section 4 item 3, READ] — A player fight skipped in its week because a fighter is not cleared to fight is removed from the player list by the same line as a completed fight, and since ad297f6 is journaled WEEK_REACHED like one. Give it its own reason. Not measured: no run exercised the not-cleared branch.

**New dockets 2026-11-30 (playtest notes 2026-11-30 v2, deploy #14 browser check; names proposed, not ruled (Van); nothing shipped):**
- **SCORECARD-SIDES1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.2] — Split-decision scorecard contradicts the result; see filing §1.2.
- **EVENT-NAME-DUP1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.4] — Player fight ran alone on a no-event week, with a duplicate name; see filing §1.4.
- **EXPORT-DRAW-BLANK1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.3] — Export prints a draw with blank names; see filing §1.3.
- **COMMENTARY-POSITION1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.7 first three bullets] — Fight commentary, first three bullets; see filing §1.7 bullets 1-3.
- **COACH-QUOTE-STAT1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.8 first bullet] — Coach and fighter page, bullet 1; see filing §1.8 bullet 1.
- **COACH-INTENSITY1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.8 second bullet] — Coach and fighter page, bullet 2; see filing §1.8 bullet 2.
- **TRAIT-STAT-CONFLICT1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.8 third bullet] — Coach and fighter page, bullet 3; see filing §1.8 bullet 3.
- **ROUND-BOX-SPOILER1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.10] — Watch page shows the fight length before it starts; see filing §1.10.
- **LOAD-METER1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §2 first bullet + §3.4] — Van's requests and positions (STATED), first bullet, and Architect recommendations §3.4; see filing §2 first bullet and §3.4.
- **CONTRACT-PAGE1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §4] — Contract page direction (architect proposal, saved at Van's request); see filing §4.
- **GROWTH-PACE1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.11] — Growth; see filing §1.11.
- **DOUBLE-ADVANCE1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.12 and §1.12b] — Error log during the session: the browser stopped waiting; A second click on Advance Week advances a second week; see filing §1.12 and §1.12b.
- **LEAD-TIME-CHURN1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.1c] — Booking queue re-queues and drops the same pairs; see filing §1.1c.
- **LABELS1** [filed 2026-11-30, name proposed, not ruled (Van), playtest_notes_2026-11-30.md §1.9] — Labels; see filing §1.9.

**New dockets from PLAYER-DOUBLE-BOOK1 Part A filing 2026-12-05 (ON PA e1a6288 (deploy #15, 2026-12-06)):**
- **NEWS-PLAYER-RELEVANCE1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, MEASURED one item + INFERRED one world] — The signing-relevance filter at `game_bridge.py:6391-6404` drops a signing-category news item whose `fighter_id` is a sub-top-10, OVR<65 opponent. MEASURED: `_is_relevant_news` returned `False` on the Shane Ryan (OVR 53, rank 14) WITHDRAWN news item under direct call (`outputs/pdb1c/step3_diag.py`). INFERRED one world: the "Challenge sent to Shane Ryan" item existed in `_news_items` (`outputs/pdb1c/02_challenge.txt`) while Shane Ryan's name count was 0 on `/` and `/news` (`outputs/pdb1c/03_news.txt`); the challenge-accepted, challenge-declined, and negotiation-path SIGNED news lines all carry the opponent's id too (READ) and would be hidden the same way. No fix candidate ruled.
  - 2026-12-06, PA, one save: the player's own SIGNED line was absent from the export's recent_news while the WITHDRAWN line was present. OBSERVED once; cause inferred.
- **PLAYER-DOUBLE-BOOK1 Part B** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §8] — Part B: allow several player negotiations open on purpose. Deferred from Part A per Van (2026-12-03). With working-order item 12 (fight-making). Not scoped.
- **DUP-CHALLENGE1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, MEASURED once] — The same opponent `44cbe69e` (Shane Ryan) was challenged at week 10 and again at week 11 of the seed-20261201 S3a Phase 1a2 double-booking run; `outputs/s3a_phase1a2/03_double.txt:279-280`: `wk 10 | challenge | target=44cbe69e | ret={'success': True, 'pending': True, ... 'chal_id': 'chal_player_f_44cbe69e_9'}` and `wk 11 | challenge | target=44cbe69e | ret={'success': True, 'pending': True, ... 'chal_id': 'chal_player_f_44cbe69e_10'}`. Both returned pending=True. `fight_id` carries no week (READ, `_book_fight_from_neg_impl` builds `f"fight_{player_fighter_id}_{ai_fighter_id}"`). NOT MEASURED: whether both challenges become negotiations. Not ruled.
- **NEG-COUNTER-DISPLAY1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, READ] — `get_pending_negotiations` at `game_bridge.py:21339`: `            if status not in ("AI_ACCEPTED", "AI_COUNTERED"):` (continues on next line). `respond_to_negotiation`'s counter-propose success branch at `:13194`: `                neg["status"] = "AI_ACCEPTED_COUNTER"`. Consequence: a negotiation that reaches `AI_ACCEPTED_COUNTER` is excluded from the dashboard's pending-negotiations surface. Not measured in a browser.
- **ACCEPT-LOCK1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, READ] — `accept_fight_offer` at `game_bridge.py:6629` wraps its body `with self._lock:`. `_book_fight_from_neg` at `:13218` wraps its body `with self._lock:`. `respond_to_negotiation` at `:13131` does NOT. Folds into working-order item 4.
- **STALE-NEG-FLASH1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, READ] — Opening a withdrawn negotiation by direct URL (`/negotiate/<neg_id>` after status became BROKEN_DOWN via Part A's withdraw helper) flashes "Negotiations fell apart." at `routes.py:2035` and redirects to `/offers`. Not fixed.
- **GATE-TOOLS-TRACK1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, MEASURED 2026-12-05] — The S1/S2 harness tools `outputs/ledger_gate.py` and `outputs/ledger_s1_phase0_run.py` exist on disk. The filed S1/S2 baseline `outputs/ledger_base_run1` exists on disk as `.log` + `.save` + `.snap` + `_saves/` (Nov 28). The newer rerun `outputs/ledger_s2_replay_v2.py` and its pinned `outputs/pdb1/baseline_check/pre_{ai40,offer,neg}.jsonl` files also exist. All live in untracked `outputs/`.
- **HASH-SEED-RNG1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, READ] — Three RNGs are seeded from `hash()` of a string at `cage_dynasty_web/game_bridge.py` ~:2521, ~:7459, ~:15302 (at d026df7). Python's `hash()` of a string is salted per process (PYTHONHASHSEED != 0), so the seed varies per invocation. What these RNGs control is unread.
- **INBOUND-OFFERS-ZERO1** [filed 2026-12-05, player_double_book1_filing_2026-12-05.md §9, MEASURED one seed] — Probe fighter, seed 20261201, 16 weeks of `advance_week`, `bridge.get_fight_offers()` returned 0 every week. `outputs/s3a_phase0/04_gate_achievability.txt` lines 487 / 681 / 812 / 943 / 1027 / 1092 / 1209 / 1326 / 1436 / 1572 / 1720 / 1862 / 1996 / 2124 / 2198 / 2312 each read `  wk N: _scheduled_fights=0  _ai_deferred_bookings=<n>  _upcoming_cards=8  offers=0` for N = 1…16. With working-order item 12.
- **S3 notes** [filed 2026-12-05, carried; superseded 2026-12-06] — Carried into `booking_ledger1_s3_phase0_filing_2026-12-06.md` §9 (S3a membership sites at HEAD 99f3d57; S3b follow-ups; S3a gate).
- **LADDER-QUEUE-BLIND1** [filed 2026-12-06, booking_ledger1_s3_phase0_filing_2026-12-06.md §2, MEASURED 3 seeds × 3 weeks] — The Division Ladder replica shows 17 fighters as available while booked (6 of 9 cells on Lightweight at weeks 8/12/16 across seeds 20261201/02/03). All 17 overlap entries carry store `['_ai_deferred_bookings']` only: the ladder reads `_scheduled_fights` + `_upcoming_cards` but not the AI queue. Replica of the route's logic, not the route itself. Artifact `outputs/s3_phase0/04_ladder_measure.txt`.
- **CHALLENGE-QUEUED-OPP1** [filed 2026-12-06, booking_ledger1_s3_phase0_filing_2026-12-06.md §2, MEASURED 3 of 3 seeds] — `challenge_fighter` accepts a challenge against an opponent who is in the AI deferred-booking queue. Three seeds (20261201/02/03), each with `pre-challenge target status: on queue (_ai_deferred_bookings): True` followed by `challenge_fighter return: {'success': True, 'pending': True, ...}`. NOT MEASURED: whether both the accepted challenge and the queued AI fight book that fighter twice downstream. Artifact `outputs/s3_phase0b/E_challenge.txt`.
- **ITEM3-TRENDS1** [filed 2026-12-06, booking_ledger1_s3_phase0_filing_2026-12-06.md §4, TRENDS] — Six findings surfaced incidentally during the Phase 0 harness: (a) "Cage Dynasty 63 (Wk 4) — 0 fights" in every seed run; (b) one event number appearing on two consecutive weeks across the pipeline (e.g. CD62 on Wk 2 and Wk 3); (c) queueing with negative lead time (`(-3w)` in `[LEAD-TIME QUEUE]` lines); (d) same pairs queued then overflowed repeatedly in the same tick; (e) `fatigue=0 → stamina=100` printed on every player fight; (f) one `[INJURY CANCEL]` line followed by the fight apparently still listed (seen once, not traced). See filing §4 for cited artifact lines.
- **WORKTREE-CLEANUP1** [filed 2026-12-05, DONE 2026-12-06 22:52 UTC, outputs/pdb1g/00_cleanup.txt] — Before: 45 prunable worktree entries + 12 `sandbox/cadence-*` branches (via `git worktree list | wc -l` = 46 incl. main; `git branch --list 'sandbox/cadence-*' | wc -l` = 12). After: 1 (main only) + 0. `git worktree prune -v` removed all 45 dead entries (all had missing folders); `git branch -D` deleted all 12 `sandbox/cadence-*` branches (B, C, D, E, F, G, H, J, J2, K, K-from-K, K2). Nothing skipped. No commits, no remote deletes; HEAD unchanged at 99f3d57.
- **PA-LOG-GAPS1** [filed 2026-12-06, deploy15_2026-12-06.md §4, MEASURED one deploy, cause unknown] — PA access.log and the uWSGI-master-marker server.log are incomplete for the deploy #15 window in a way the server-side `print()` log is not. Measured: server.log shows only the teardown half of the reload (`worker 1 buried / goodbye to uWSGI / VACUUM: unix socket … removed` at 17:23:08Z) and never a `(RE)spawned uWSGI master` or `[IMPORT-PATH-PROOF]` line for 2026-12-06 across four Files-API reads (17:24Z, 17:44Z, 17:54Z, 22:24Z). cc's four requests at 17:25:41Z + 17:26:57Z-17:26:58Z (302/302/404/200) are absent from access.log. Van's step-12 session (two challenges, one negotiation accept, two advance-week clicks, one export) produced 7 access.log lines; the new game, the week advances, the negotiation accept and the export are absent. server.log DOES carry Van's new_game module-load (`Generated 285 fighters`, `Simulating 60 weeks...`, `Crowned 9 inaugural champions`) at 17:47:32Z and his save at 17:52:24Z. Cause NOT KNOWN; filed as it stands.

Measured today:
- **EXPORT-500** [filed 2026-11-11, ON PA a19a921 (deploy #10)] — get_universe_export read self._game_state.champions which GameState does not have; every export of a loaded game returned 500 on PA (error log 2026-10-19 and 2026-11-11). Fix uses bridge.get_champion(wc). Gate of record: two fresh games, weeks 0 and 10, 4/4 status 200, json loads, 9/9 vs raw divisions[wc].champion_id; negative control fires at 8/9 on corrupted name. Van's PA step 12 at deploy #10: 9/9 divisions carry a champion in the exported JSON.
- **EXPORT-RECORDS1** [filed 2026-11-11, MEASURED, cause named] — record_highlights renders empty in every export (wk 0 and wk 10 in both games). get_record_book() returns a dict whose values are lists; get_universe_export calls `.get('most_wins', {}).get('name')` which raises AttributeError on the list, swallowed by the try/except at game_bridge.py:15340. Two keys the exporter requests (most_ko_wins, most_sub_wins) do not exist in get_record_book's output — key mismatch on top of shape mismatch. Not fixed. Addendum 2026-11-25 (playtest notes, wk-13 export): re-measured — top-level `record_highlights` is `{}` in outputs/playtest_week13_export.json. Same shape; cause unchanged.
- **SLOW-WEEK1** [filed 2026-11-11, CLOSED by 7531221 2026-12-07; ON PA c05720f (deploy #16, 2026-12-07)] — event weeks 37 s and 61 s wall in the timing table (weeks 10 and 11, 12 fights each); 177 s for a 9-fight week under cProfile; off weeks under 1 s. Dominant caller in all four profiled slow weeks: _precompute_odds_for_fights (game_bridge.py:17881) → _compute_mc_odds_for_fight (:17754) → simulate_narrated_fight (fight_integration.py:2634); 99.5%/95.7%/96.6%/99.4% of cumulative time across the measured weeks. Simulations per bout per event week: 167.67 / 167.67 / 138.5 / 206.56 (mean ≈170). Addendum 2026-11-12 (SUB-RATE1 flag-based MC guard, outputs/sub_rate1_injury_validate.txt): 33,900 odds-precompute engine calls against 342 real card fights over 44 weeks — the precompute path is ~99× the cost of the real fight path by call count. 99 calls per fight here vs. ≈170 simulations per bout above; not reconciled. Closed by ODDS-REMOVE1 (commit 7531221, 2026-12-07): the precompute was deleted; see claude/odds_remove1_filing_2026-12-07.md. ON PA at c05720f (deploy #16, 2026-12-07); filing claude/deploy16_2026-12-07.md.
- **VENUE-US1** [filed 2026-11-11, MEASURED] — single uniform picker GameBridge._event_city(week) at game_bridge.py:2855 draws from _GLOBAL_CITIES (109 cities, 12 US = 11.009%). Three fresh games: _dfc_event_offset=60 all three; weeks 1-12 produce byte-identical city sequences (Porto/Tashkent/Amman/Seattle/Chicago/Boston/Houston/Tel Aviv/Budapest/Seattle/Miami/Vienna); 7/7 event-week cities match the Q2 sweep cities. Van's target: at least 50% US. Ruling (Van, 2026-11-11): at least half of events in US cities; no Las Vegas preference. Architect proposal, not ruled: target 55%, add US cities to the list, per-save seed as a separate change.
- **AGING-AGE1 addendum** [filed 2026-11-11, LEAD, not measured] — an age exists in _fighter_data, written at fighter creation; the aging block reads the record.
- **CLAUDE-LEN1** [filed 2026-11-11, MEASURED] — CLAUDE.md is 610 lines; any claim that it is held to 200 is false.
- **WORKTREE-STALE1** [filed 2026-11-11, MEASURED] — stale registered worktrees remain from earlier arcs.
  - Addendum 2026-11-30 (S2 filing section 7): four more worktrees left under /tmp by the S2 build: ledger_s2_c1_pre, ledger_s2_plant1, ledger_s2_plant2, ledger_s2_c7recheck_head.
- **Deploy #9 step 12 Record Book check** [filed 2026-11-11, PASS, Van PA 873b2a8] — three champions checked against Champions lineage pages, not profile reign cards.
- **METHOD-MIX1** [filed 2026-11-11, MEASURED] — engine-direct probe at HEAD a19a921, n=1080 cross-matched pairs from a week-0 roster: SUB 26.4% (SE 1.34pp), TKO 35.1%, KO 0.6%, DEC 35.6% (SE 1.46pp), DRAW 0.8%, OTHER 1.5% (category not identified); finish 62.0%; subs 42.5% of finishes. By winner style: BJJ Specialist 67% of wins by sub, Wrestler 40%, Ground & Pound 35%, striking styles 3–7%. Round split and takedown-to-sub link NOT MEASURED (probe field mismatches; counters read zero). Filed readings disagree: fight_model_p3_scope_v0_1.md :980 records a bridge-path read of 70% finish / 29% DEC / 32% SUB at N=147 and :1002 calls drift from it a finding, not a tuning target; certified_cell_baselines.md :86-89 and :116-121 record DEC 44.6% in a 40–50% band and SUB 1.3% "stable" on pre-fix engine e1be619. Van's two PA saves 2026-11-11: 76 fights, 34% SUB, 71% finish (TREND). No target is ruled for the current engine. Report: outputs/method_mix_report.txt (untracked). Ruling (Van, 2026-11-11): the current submission rate is too high; target not yet set. Work item SUB-RATE1, Phase 0 read-only first. Phase 0 filing claude/sub_rate1_phase0_filing.md (2026-11-12): KO count = 4 of 1080 on direct-engine (0.37%), 7 of 591 on live-path (1.18%); 0c's "22215 fights" and "SE ±0.29pp" marked false-as-reported, true n is 591 unique after dedup (0d §1); 0d §3b "sub rate increases with defender stat" marked false-as-reported, superseded by 0e §1 (D.submissions fixed=40, D.guard sweep 30→90, A.subs=95: sub rate 83.3%→58.5%, direction correct). Addendum 2026-11-25 (style-census filing §8): 402-fight F4a live world (one world, seed 20261114, 52 weeks): DEC 180/402 = 44.8% (Unanimous 172 + Majority 3 + Draw 5), TKO (ex-Doctor) 119/402 = 29.6%, Doctor-stoppage TKO 27/402 = 6.7%, Submission (non-Technical) 47/402 = 11.7%, Technical Submission 28/402 = 7.0%, KO (non-TKO) 1/402 = 0.2%, Split Decision 0, triangle_choke 0 — complete enumeration at outputs/style_census_part3.txt:6453-6482. Addendum 2026-11-25 (playtest notes, wk-13 export): 60 fights across events 65-69 — TKO 29/60 = 48.3%, Decisions (DEC + UNY DEC) 20/60 = 33.3%, SUB 10/60 = 16.7%, Draw 1/60 = 1.7%; KO (non-TKO) = 0; Split Decision = 0. TREND; one save.
  - 2026-11-17 (TREND, n=29, three live cards on a61a78f): 16 TKO, 0 KO, 6 SUB, 5 DEC, 2 draws.
- **LIVE-METHOD-FORMAT1** [filed 2026-11-12, MEASURED] — on the live card_builder path the raw engine result carries one of three method forms — "Submission (<sub_type>)", "Submission (Injury - <sub_type>)", "Technical Submission" — and the "Injury -" marker is dropped at the gb-store boundary. At store, method='SUB' for all three raw forms; specialty_method='SUB (<sub_type>)' keeps the hold identity. Measured: 215 SUB fights out of 932 unique stored (2026-11-12 harvest), 215/215 non-empty specialty_method, 14 distinct values (armbar 58, twister 32, calf_slicer 29, rear_naked_choke 29, neck_crank 16, arm_triangle 15, americana 12, kimura 11, triangle_choke 4, wrist_lock 3, guillotine 2, von_flue_choke 2, darce_choke 1, kneebar 1), 0 of 215 containing "Injury" in either method or specialty_method; 0 of 101 stored SUB methods containing "Injury" in INJURY-INFO §3 (30 of 101 raw results did carry "Injury -" before the collapse). News feed does carry the injury text (observed: "🤕 <name> injured — <body_part> via <sub_type>. Out ~Nw."). News coverage across injury finishes NOT MEASURED. Addendum 2026-11-25 (playtest notes, wk-13 export): decision method strings appear in two forms in the exported `recent_events[*].fights[*]` rows — `"DEC R3"` (19 of 60 rows) and `"UNY DEC R3"` (1 of 60 rows). Separate from the submission-method collapse this row records. NOT MEASURED: whether `"UNY DEC"` is the engine's unanimous-decision string pre-collapse or a separate code site.
- **STATS-EMPTY-DOCSTOP1** [filed 2026-11-12, MEASURED, 26/1080 fights] — fights ending by TKO (Doctor Stoppage[-Cuts]) at R1 5:00 and 7 of 8 draws persist with empty fighter{1,2}_stats[0]. 2108 R1 fighter-rounds observed (ideal 2160); gap 52 = 26 fights × 2 sides. [INFERRED] Readers computing per-round stats from stats_per_round[fr-1] get an IndexError or "no stats" bucket for these fights.
- **SUB-RATE1** [filed 2026-11-12] — Phase 0 complete, filing claude/sub_rate1_phase0_filing.md. Live baseline 470 of 1865 = 25.2% SUB pooled across three separately generated worlds (26.06% n=591; 23.07% n=932; 29.53% n=342). Rulings (Van, 2026-11-12): target 16–20% SUB on the live path, measured over ≥1000 unique fights; a specialist floor is a gate on the sandbox table, its definition not yet ruled. Injury-path decision pending. Next: sandbox scope. Addendum 2026-11-13: rulings (Van, 2026-11-12) — injury-sub finish type removed (locks past the band resolve as tap; injuries come from the normal injury system); the cut comes from non-specialists, BJJ Specialists keep their identity; specialist floor ≥ 60% of BJJ Specialist wins by SUB, provisional. Ruling (Van, 2026-11-13): "specialist" = the BJJ Specialist fighting_style label. Fixed-population baseline 28.04% SUB over 5400 fights (five seed sets, 26.7–30.1%); no candidate through round 6 reached 16–20% (carried, claude/handoff_style1_2026-11-13.md). Tuning is paused behind STYLE1 on the architect seat's recommendation, not a ruling. Nothing built. Ruling (Van, 2026-11-14): working target 19-20% SUB on live, BJJ Specialists untouched. Live baseline (pre one-judge, 450eb08) measured 324/1211 = 26.75% pooled across three worlds; live one-judge (c7fe846) 292/1206 = 24.21%. Both above target. Status 2026-11-16: SHIPPED LOCAL d1f2568, not pushed, not deployed. Rulings (Van, 2026-11-16): submission column WRESTLER 0.45, GROUND_AND_POUND 0.4, CLINCH_FIGHTER 0.5; skill floor at submissions 80 for every non-BJJ style; one-judge deploys alone first. Paired-live (seeded-uuid worker, three worlds, seeds 20261114/15/16): C0 276/1206 = 22.89%; C0r (same tree, LOJ_LIVE_RESEED=1) 279/1206 = 23.13% (+3 pool, +0.25pp); F1=C7s 232/1221 = 19.00% (-44 pool, -3.88pp); F2=C5s 232/1205 = 19.25% (-44 pool, -3.63pp). Fixed-population five-seed match: 943/5400 pooled. Filing claude/sub_rate1_cut_filing_2026-11-16.md. Status 2026-11-17: on PA at a61a78f, deploy #12. The injury-submission removal ruled 2026-11-12 is not built; see INJURY-SUB-UNBUILT1.
- **STYLE1** [filed 2026-11-13, MEASURED sandbox + READ] — one style system. Two rules classify every fighter from the same stats: the stored fighting_style label (world_init._phase_b_derive_style, set at creation) and detect_fighter_style (fight_engine.py:1808, run inside each fight); they differ for 140 of 293 fighters on the fixed population. Rulings (Van, 2026-11-13): the stored label is the one judge — the engine fights by the label; Sambo is its own visible fighting type, which supersedes going forward the Sambo→Wrestler conversions at game_bridge.py:455, :17371 and :22254 (the last marked ratified 2026-09-05). Sandbox, 5400 fights, baseline 28.04% SUB: label-as-brain 21.24% (per-seed 20.00–22.59%), BJJ Specialist 73.40% of wins by SUB, OVR 70+ win rate 88.25% in both arms. Pre-generation history fights pass no label to the engine (world_init.py:2064-2093). Nothing built. Filing claude/style1_filing_2026-11-13.md. Next (architect recommendation): one-judge engine slice; Sambo label-rule sandbox. Gate 0 addendum 2026-11-13: on fixed P2 (N=293) `_fighter_data['style']` and `record.fighting_style` disagree for 0 of 293 fighters (both stored fields byte-identical on this save); the 140 of 293 "today-vs-label" headline REPRODUCED under the engine's own normalize+alias chain on both sides (T ≠ L = 140); stripped-vs-label (detector called with `fa.fighting_style=None`) differs for 242 of 293 (S ≠ L); the label changes the detector's answer for 102 of 293 (T ≠ S). The sandbox1 edit that produced 21.24% is INSIDE `detect_fighter_style` (fight_engine.py function body, early-return at the L1 arm gated by env var `ST1R2_L1=1`), not at the call sites. Under L1 label resolution, zero non-Balanced labels return `'balanced'` (0/293 label-coercion leaks); both L1 controls PASS (Balanced label → `'balanced'`; unmapped in-memory label → `'balanced'`). The bridge passes a `core.types.FightingStyle` enum on every call for all 11 labels on P2. Live and MC paths on the loaded save (Addendum 5, f_back depth 40, one advance_week) recorded 247,710 MC-tagged and 2,172 LIVE-tagged detect calls through `fight_integration.py:2704 (simulate_narrated_fight)`, with 0 `None` on either side across all six caller-rows (callers: fe:1666, fe:2017, fe:2018). Pre-gen 821/821 `fighting_style=None` at the engine on a fresh new_game; `fighter.style` is in scope at `world_init.py:2064` and unread (READ). The four rulings (Van, 2026-11-13): (1) the edit is inside `detect_fighter_style`; (2) missing or unmapped label fights as `'balanced'` and is counted, the gate requires zero; (3) ladder code stays this slice; (4) pre-gen passes the label in the same commit. Gate 0 filing: `claude/style1_onejudge_gate0_filing_2026-11-13.md`.
  - STYLE1 status 2026-11-14: one-judge slice SHIPPED LOCAL 48f9704,
    pushed, NOT on PA (PA at a19a921 by Van's console rev-parse,
    2026-11-14 ~18:08 UTC). Ruling (Van, 2026-11-14): deploy ALONE.
    Live measurement three worlds per arm, seeds 20261114/15/16, same
    worker bar the REPO line (c599f60f one-judge, c4a507e1 baseline),
    flag-based MC guard, captures==stored OK on all six worlds:
    one-judge SUB 292/1206 = 24.21% (per-world 23.63/24.63/24.38);
    baseline SUB 324/1211 = 26.75% (per-world 26.37/26.37/27.52).
    Wins by SUB by label pooled: BJJ Spec 145/186 = 77.96%
    one-judge vs 130/182 = 71.43% baseline; Wrestler 40.30 vs 45.40;
    G&P 18.07 vs 25.51. Live module object 0 missing, 0 unmapped over
    93,788,436 detect calls; the simulation copy recorded 0 calls,
    uninformative. Different populations per arm, three worlds each,
    TREND. Filing claude/style1_live_measure_filing_2026-11-14.md
    (embeds thread_open_phase0, live_onejudge, live_baseline verbatim).
  - STYLE1 bridge-label control 2026-11-16: 10-live-week unplanted run
    on c7fe846 shows site_17404_make_fighter_attrs 0 fallbacks over
    15,832 conversions; engine _STYLE1_LABEL_COUNTER missing=0 /
    unmapped={} on both fe module objects. Planted control (fighter1
    label None, fighter2 "Not A Style") produces 51 BALANCED per
    fighter at the engine with the same zero on the counter — the
    one-judge gate is clear on the measured population; the gap is
    the bridge fallback at :17404, which turns a missing or unmapped
    label into BALANCED before the engine sees it. Filing
    claude/sub_rate1_cut_filing_2026-11-16.md, embed 7.
  - STYLE1 status 2026-11-17: one-judge on PA at fe4d8b3, deploy #11.
- **AMATEUR-STYLE1** [filed 2026-11-13, READ] — amateur bouts do NOT use the fighter's `fighting_style`. The fight-decision line is `if random.random() < f1_win_prob:` at `cage_dynasty_web/amateur.py:1259`; `f1_win_prob` (amateur.py:1253-1256) is a function of effective-score diffs on `.attributes.get(<stat>, <default>)` composites. `amateur._simulate_fight` (amateur.py:1208-1310) does not call `fight_engine.simulate_fight`, does not call `fight_integration.simulate_narrated_fight`, and does not read `FighterAttributes.fighting_style` for fight resolution. The `fighting_style` reach inside the :1370-1420 window is POST-fight attribute-gain (winner's primary/secondary stat pick via `_STYLE_PRIMARY_AMATEUR.get(style, 'boxing')`), not fight resolution. If STYLE1's "the label is the one judge" is meant to apply to amateur bouts too, amateur needs its own slice.
  - 2026-11-17: amateur.py:1259 at a61a78f reads `ws, wg = s1, g1`; the fight-decision line this row cites is at :1257. The other line numbers in this row are not re-verified.
- **PREGEN-FIGHTCOUNT1** [filed 2026-11-13, INFERRED] — world_init.py's HistorySimulator stdout line `Simulated N fights across M events` reads `N = 1642` on a fresh new_game while the engine-wrapper per-fight call count is 821 (measured, outputs/style1_onejudge_gate0_addendum3_201314.md). The per-fighter `fight_history` aggregate (1651 entries across 293 fighters, half-sum 825) sitting at ~2× the engine call count is EXPECTED — each fight writes one entry on each side (winner + loser), so 821 fights produce **1642 per-side entries**; the measured sum was **1651**; **9 entries are unexplained**. The only open question is what `N` in the stdout line `Simulated N fights` counts: fights (should equal 821), or per-side entries (matches 1642 but is not "fights"). INFERRED pending a read of world_init.HistorySimulator's own `fight_history` append path at :2426 + extend at :2918.
- **DUAL-ENGINE-MODULE1** [filed 2026-11-14, MEASURED] — fight_engine.py
  and fight_integration.py each load as two module objects
  (simulation.* shim copy, then game_bridge's delete-and-reimport copy).
  Pre-gen runs in one, live and MC in the other. Any engine global
  changed at runtime applies to one path only.
- **CLINCH-INIT-DEAD1** [filed 2026-11-14, MEASURED 0 calls] — the
  clinch-initiative block in simulate_exchange (Muay Thai +12 over
  wrestler/sambo) ran 0 times in 6,480 fixed-population fights, a live
  week and a fresh game's first card. Whether CLINCH_POSITIONS is
  reachable there: not measured.
  Addendum 2026-11-18: the block is unreachable from the live path
  `simulate_narrated_fight`; it lives inside `fight_engine.simulate_exchange`
  at `fight_engine.py:3915`, which is called only by
  `fight_engine.simulate_fight` at `:4936`. Live path goes through
  `fight_integration._simulate_exchange` (`fight_integration.py:1121`),
  which does not call `fight_engine.simulate_exchange`. Prior "0 calls in
  6,480 fixed-pop fights" measurement is consistent with the live path
  never reaching the block; the fixed-pop 6,480 that did measure 0 would
  need its entry point named to know whether it went through
  `simulate_fight` (where the block lives) or the live path (where it
  does not).
- **BRIDGE-LABEL-FALLBACK1** [filed 2026-11-14, MEASURED 2026-11-16] —
  game_bridge's conversion silently turns a missing or unmapped stored
  label into Balanced. One-judge's counter cannot see it on the live
  path. Run B (planted control, one week): fighter1 stored label
  None, fighter2 stored "Not A Style"; both booked on plant_week 1;
  engine received BALANCED on every one of 51 _make_fighter_attrs
  calls per fighter; site_17404_make_fighter_attrs total 2318,
  fallback 102 (None 51, "Not A Style" 51); engine
  _STYLE1_LABEL_COUNTER missing=0 / unmapped={} on both fe module
  objects. Filing claude/sub_rate1_cut_filing_2026-11-16.md, embed 7.
- **SAMBO-ENUM1** [filed 2026-11-14, MEASURED] — FightingStyle has 11
  members, no SAMBO; GameBridge._STYLE_MAP sends "Sambo" to WRESTLER and
  "Kickboxer" to STRIKER. 16 "sambo" and 5 "kickboxer" reader sites in
  fight_engine are dark under one-judge. Belongs to the Sambo slice.
  Addendum 2026-11-14: FOUR bridge-side style-name maps now named
  (not three) — _STYLE_TO_CANONICAL (:455), _STYLE_MAP (:17371),
  _LEGACY_STYLE_REMAP (:22254), plus _STYLE_STR_MAP inside
  _assemble_prefight (:17661, local to that method, rebuilt per
  call). Full Sambo-keyed reader census (28 sites outside
  fight_engine.py) in
  claude/style1_live_measure_filing_2026-11-14.md embed 2 §A4.
- **STYLE-ALIAS3** [filed 2026-11-14, READ] — a third style-name rule
  (_STYLE_ALIASES in select_action, feeding _STYLE_WEIGHTS) sits beside
  GameBridge._STYLE_MAP and the detector's map.
- **ODDS-ONEJUDGE1** [filed 2026-11-14, PARTIAL] — whether one-judge
  shifts live pre-fight odds remains NOT MEASURED. MC sim count per
  bout and week time measured on the live run: one-judge 120850/1206
  = 100.21 per stored bout over 156 weeks; baseline 131600/1211 =
  108.67 per stored bout over 157 weeks; t_live 1933.6s vs 2930.0s.
- **TEST-FIGHTSIM-NOASSERT1** [filed 2026-11-14, READ] —
  cage_dynasty_web/test_fight_sim.py has no assertions; its
  style-detection table now echoes the label it is given.
- **STYLE-MOD-REMOVE1** [filed 2026-11-14, RULED 2026-11-14: remove,
  never fix] — Path A's style_mod winner-flip at game_bridge.py:18501-
  18504 is latent dead code under STYLE-DEAD1 (style_mod pinned to
  0.0 via `_FightingStyleEnum(...)` value lookup + swallowed
  ValueError). Path B never computes it; the MC path computes
  style_mod and does not use it. Scope set at its own Gate 0.
  Addendum 2026-11-16: the two `_STYLE_STR_MAP.get` sites inside
  `_assemble_prefight` at game_bridge.py:17688-17689 fired 0 times
  in a 10-live-week unplanted run on c7fe846 (bridge-label control
  RUN A; claude/sub_rate1_cut_filing_2026-11-16.md embed 7).
  Addendum 2026-11-25 (style-census filing §7): STYLE-MOD-REMOVE1
  gains a Gate 0 — one real player fight on-disk, with a captured
  `style_mod` reading of `0.0` from the actual `_run_real_engine`
  call, before any equivalence claim. The census closed §7 on
  `enum_calls=0 / rre=0` across 3 weeks (AI-vs-AI window) and
  `n_gsm=0 under forcing` at wk=4 (killed); neither is a
  player-fight measurement. Current line numbers at 2b43562:
  winner-flip site at `cage_dynasty_web/game_bridge.py:18385-18389`
  (row cites `:18501-18504`); `_FightingStyleEnum(...)` lookup at
  `cage_dynasty_web/game_bridge.py:17577-17579` (row cites
  `:17688-17689`).
- **PLAYER-LABEL-PATHS1** [filed 2026-11-14, MEASURED (helper call)
  + READ (:7467)] — the player's stored fighting_style differs
  between two write sites: game_bridge.py:2695 (`_create_player_fighter`)
  writes the raw input label verbatim
  (`fighter_data.get('style','Balanced')`, no canonicalization),
  while :7467 (`_convert_real_fighter`) rewrites through
  `_STYLE_TO_CANONICAL` (e.g. Orthodox Boxer→Striker, Kickboxer→
  Striker, Brawler→Pressure Fighter) for the WebFighter render
  surface. Two stored forms for the same input; a third map converts
  to the engine enum.
- **FI-WEIGHT-TABLE-DEAD1** [filed 2026-11-14, MEASURED (one live
  week) + grep; TABLE-OUT-OF-SYNC 2026-11-16] —
  fight_integration.py:149 `get_style_action_weights` and its :164
  style-weight table have zero callers in cage_dynasty_web/. After
  d1f2568 the live engine's twin table at fight_engine.py:2436-2455
  carries WRESTLER 0.45, GROUND_AND_POUND 0.4, CLINCH_FIGHTER 0.5;
  the fight_integration.py:164 table still carries the pre-cut
  0.9 / 0.6 / 0.7 values. Dead function body; the twin no longer
  matches the engine.
  Measured 2026-11-14: one-week live-fight wrapper on
  simulation.fight_integration + fight_integration both show 0
  calls to this function; 336,958 calls flowed through
  `select_action` (fight_engine.py:2016) instead, reading the
  parallel table at fight_engine.py:2446. Dead function body.
- **FIXEDPOP-LIVE-GAP1** [filed 2026-11-14, MEASURED (numbers), cause
  NOT MEASURED] — fixed population 28.04 → 21.24 (-6.80 pp) vs live
  26.75 → 24.21 (-2.54 pp).
- **PAIRED-HARNESS1** [filed 2026-11-16] — candidate engine changes
  are judged on the seeded-uuid paired worker (base
  /tmp/live_cut_worker_paired.py sha
  8a03e3c2c993c7d25ed1190e0937a1d8dd4499d596173db002c84e4dd174206e;
  v2 at /tmp/live_cut_worker_paired_v2.py adds one 6-line optional
  LOJ_LIVE_RESEED hook, sha
  94e18a3a5f7b2f105f3c3ec081e23aa941998ecc99f130550b2f1218f7db9725)
  with a same-engine noise arm (C0r = control tree + reseed) to
  bound within-arm RNG noise. Round-5 result: C0 and C0r on the
  unmodified c7fe846 engine; F1 = C7s, behavior-equivalent to
  d1f2568 (cut_build G3 and G5); F2 = C5s, not committed. C0 pool
  22.89%, C0r pool 23.13% (+0.25 pp), F1=C7s 19.00% (-3.88 pp),
  F2=C5s 19.25% (-3.63 pp). Filing
  claude/sub_rate1_cut_filing_2026-11-16.md.
  - PAIRED-HARNESS1 addendum 2026-11-17 (READ of the worker, sha
    94e18a3a..., not measured): no roster hash, so "same rosters"
    across arms is unproven; the output records no repo SHA, engine
    hash, reseed value or PYTHONHASHSEED; a crashed week still writes
    normal JSON; style is looked up at the end of the run and rows
    with no style are not counted; captured and stored fight counts
    are printed but never compared.
  - 2026-11-17 (MEASURED on the existing files): captured equals stored in nine of nine worlds; no short world; blank winner styles equal draws; control vs cut rosters differ by 1, 2 and 3 style labels. A draw is stored with an empty winner, so it counts one appearance, not two (per-label appearances sum to 2,398 of 2,412 in control).
  - PAIRED-HARNESS1 addendum 2026-11-25 (style-census filing §9): repeatability shown at 3 weeks / 18 fights only; a 400-fight two-process match is required before it enters the repo.
  - PAIRED-HARNESS1 addendum 2026-11-27 (cadence_sandbox_filing_2026-11-27.md §1 item 5): runs are reproducible only with `PYTHONHASHSEED=0` exported. With it, one seed ran twice for 104 weeks with an identical jsonl sha256; comparisons made before that setting carry run-to-run noise.
- **BALANCED-WINRATE1** [filed 2026-11-16, TREND] — per-arm pooled
  Balanced win rate in the round-5 paired run:
  C0 47/162 = 29.01%; C0r 40/142 = 28.17%; F1 56/143 = 39.16%;
  F2 46/143 = 32.17% (source: outputs/cut_paired_2026-11-16.txt,
  Balanced row per arm). TREND; three worlds per arm.
  - 2026-11-17: Striker shows the same single-arm bump, 39.13 / 40.82 / 51.55 / 41.00 across C0, C0r, F1, F2.
- **BJJ-WINRATE-WATCH1** [filed 2026-11-16, TREND] — BJJ Specialist
  win rate (wins / appearances) in the round-5 paired run:
  C0 53.47%; C0r 52.91%; F1 48.19%; F2 54.31% (source:
  outputs/cut_paired_2026-11-16.txt, BJJ Specialist row per arm).
  The F1 arm shifted 5.28 pp from C0 while C0r moved 0.57 pp from
  C0; the fixed-population screen showed BJJ Specialist pooled wins
  S0 673 and C7s 675 (outputs/cut_round5_screen_2026-11-16.txt,
  per-winner-label tables). TREND.
  - 2026-11-17 read of the per-label tables: wins 177 to 173 on appearances 331 to 359; the harsher candidate F2 reads 54.31%. The dip does not grow with the size of the cut. INFERRED noise.
- **AI-GP-5289-ZERO1** [filed 2026-11-16, MEASURED 0 calls,
  not investigated] — `site_5289_resolve_ai_gp` inside
  `GameBridge._simulate_fight` (game_bridge.py:5289) fired 0 times
  in a 10-live-week unplanted run (bridge-label control RUN A,
  claude/sub_rate1_cut_filing_2026-11-16.md embed 7). Whether
  `_simulate_fight` is reachable on the live path at all is not
  measured.
- **STYLE-TYPES1** [filed 2026-11-16, Van 2026-11-16 unruled lead]
  — Van wants fighting types, how common each type is, and
  per-type abilities made smart. Design draft exists outside the
  repo. Scope and rulings pending.
  Rulings (Van, 2026-11-17), none built: every fighter has a background
  and an approach; Striker retires as a label; Boxing and Kickboxing
  are both backgrounds; Taekwondo and Sanda are in, added after the
  core eight; catch wrestling is out; Balanced means balanced; Control
  and Submission Hunter are added as approaches; no fix for old saves.
  Not ruled: how approach and gameplan interact; skill gates for
  approaches; display as one phrase; signature limits. Working draft:
  https://claude.ai/artifact/FdLihckb3cXhytXej94nSu

**Added 2026-12-07 from METHOD-LABEL1 Gate 0 + edit filings** (one line each):
- **LOSS-COUNTERS1** [filed 2026-12-07, MEASURED] — `ko_losses`/`sub_losses` are written via attribute assignment at three sites in cage_dynasty_web/game_bridge.py. Verbatim from `:5397` (AI score fallback), `:14238` (_simulate_card_fights), and `:18385` (_run_real_engine): `loser.ko_losses = getattr(loser, 'ko_losses', 0) + 1` and `loser.sub_losses = getattr(loser, 'sub_losses', 0) + 1`. The attribute does not exist on the dataclass, so these writes create dynamic attributes. `FighterRecord` (cage_dynasty_web/game_state.py:90) declares `ko_wins: int = 0` and `sub_wins: int = 0` at :127-128; `ko_losses`/`sub_losses` are NOT declared. The save serializer `FighterRecord.to_dict` at cage_dynasty_web/game_state.py:150-174 lists `"ko_wins": self.ko_wins,` and `"sub_wins": self.sub_wins,` but NOT ko_losses/sub_losses — only declared fields are written. Measured in offer-arm save at pre- and post-METHOD-LABEL1 edit: `fighters.86cc36a7.ko_losses` = MISSING on both sides. `.ko_wins`/`.sub_wins` ARE declared and persist. INFERRED from grep: all three write paths produce in-memory ko_losses on the loser (including the player-fight path at :18385) but the save drops them — player-fight losers' counters survive one session but disappear across save/load. Not measured on disk across save/load. Pre-existing; not fixed.
- **PLAYER-ON-AI-CARD1** [filed 2026-12-07, MEASURED] — `_build_card_for_week_planned` (cage_dynasty_web/game_bridge.py:16920) draws fighters from `division.rankings[...]` with filters `pipeline_booked` + `champ_id` + `_is_available` + `is_active`. No line checks `camp_id == player_camp_id` or `fid in get_player_fighters()`. HEADLINE-METHOD1 harness reproduced the player fighter booked on AI cards at wks 80/88/100 after rising in rankings (outputs/method_label1/07_card_ids_findings.md). Resulting fight dict carries `is_player_fight: False`; player_result news-headline branch did not fire for those three fights (filed, not investigated further). CORRECTED 2026-12-07 (outputs/player_on_ai_card1/REPORT.md, outputs/player_contract1/REPORT.md): the weekly builder DOES filter on camp_id (game_bridge.py:16482). The bookings happened after the fighter's contract expired and camp_id became None. A fighter still in the player's camp was not booked in any measured run. FALSE AS WRITTEN: 'no exclusion for player-camp fighters' (true only of _build_card_for_week_planned Phases 1/2/2.5), and the architect's description to Van that nothing skips the player's fighter.
- **METHOD-DISPLAY1** [filed 2026-12-07, READ-ONLY measured] — the stored `method` field is now the plain label (METHOD-LABEL1, commit 34b9cd0) so display surfaces that render it directly lose the parenthetical detail (`"TKO (Ground and Pound)"` → `"TKO"`). Eleven display call-sites listed at outputs/method_label1/05_edit_list.md §5b (event_detail.html:203, week_results.html:229/354/450, watch_fight.html:36/155/366, fighter_profile.html:1178-1194, routes.py:3533, game_bridge.py:3385/3438, game_bridge.py:4782/4784). Switch pattern: `{{ fight.specialty_method or fight.method }}` with legacy-save fallback. Not shipped.
- **AI-TRAINING-DEAD1** [filed 2026-12-07, MEASURED at 34b9cd0, seed 20261114] — ai40 arm, 40 weeks, 292 AI fighters: 115 had any stat change, all 115 only-negative, chin stat only, sum of deltas = -296.000 across those 115 fighters; 0 fighters gained any stat; 0 AI overall_rating changes. **INFERRED (code read):** chin drops come from post-fight damage writes (`_apply_chin_erosion` at cage_dynasty_web/game_bridge.py:18299 + damage map at :14246). Player fighter in a GARAGE camp over 40 weeks DID develop (positive control, see PLAYER-GROWTH-PACE1 row). Full report: outputs/open_items1/B1_ai_dev_report.json. **INFERRED (code read):** the AI weekly training loop at `_advance_ai_fighter_training` reads/writes stats via record attrs; AI records have no per-stat attrs set at world-gen (see DEVELOPMENT1 §8 root-cause narrative). Not fixed.
- **AI-FIGHT-XP-DEAD1** [filed 2026-12-07, MEASURED at 34b9cd0] — 0 `🎓 [EXPERIENCE]` lines in 40 AI-only weeks (outputs/open_items1/B1_run.log); 2 per player fight (one per fighter) in offer and neg arms. INFERRED cause (code read): the hardcoded `eng_result = None` at cage_dynasty_web/game_bridge.py:5728 that gates the AI-vs-AI XP block. `_apply_post_fight_experience` amount logic at :5003-5084 does NOT read `winner.overall_rating` or `loser.overall_rating`; it reads per-round td_landed/sub_att/control_time/sig_strikes_landed/knockdowns/head_strikes + total_rounds + won + method substring. Opponent rating is not a factor. Not fixed.
- **PLAYER-GROWTH-PACE1** [filed 2026-12-07, MEASURED one fighter one seed — a lead] — GARAGE camp, coach r=65 boxing, default sparring plan, no fights accepted, 40 weeks, seed 20261114: B1_player boxing 56 → 84.85, takedown_defense 60 → 82.68, fight_iq 60 → 82.68, speed 57 → 70.08, kicks/clinch_striking/clinch_control 7.58-7.60 gains each, overall_rating 63 → 69 (outputs/open_items1/B1_ai_dev_report.json control_player_changes_detail). Whether this pace is intended, excessive, or paired with a negative elsewhere: not analyzed. Lead for a tuning conversation. Addendum 2026-12-10 (outputs/growth_ledger1/partA_ledger.json): LoggedDict proxy on `_fighter_data[player_fid]` across 104 weeks of BASE/GARAGE captured every stat write. Two sources, BOTH through `_diminishing_gain`: `cage_dynasty_web/game_bridge.py:8377` (apply_training_week) and `cage_dynasty_web/game_bridge.py:9136` (MC1b coach-passive pass inside `_apply_weekly_training`). ~1.02/wk per trained skill at MODERATE (`partA_ledger.json`'s `all_writes` wk-1 rows: `boxing 56.0→57.02 delta=1.0200`, `takedown_defense 60.0→61.02 delta=1.0200`, `fight_iq 60.0→61.02 delta=1.0200`, all via `game_bridge.py:8377:apply_training_week`); year-1 boxing +31.96, year-2 boxing +4.64; speed +25.35 over 104 weeks. Player `_fighter_data["potential"] = 75` at wk 0 and wk 104; `effective_ceil = min(soft_ceil=72, potential=75) = 72` on the first and final probe call. Positive control: summed logged-write delta per stat == dict wk104−wk0 delta, zero leakage.
- **DEVELOPMENT1 §9 "permanent LIGHT plan"** [filed 2026-12-07, FALSE AS WRITTEN for the fight-camp case] — offer arm log at outputs/method_label1/edit/post_followup/offer.log:1277 prints `sparring@MODERATE` after the fight resolves. Plan returns to MODERATE post-fight. INFERRED cause: `active_plan = fight_plan or plan` makes `active_plan IS fight_plan` (not `plan`) when a fight is scheduled, so fight-camp mutations don't poison the stored plan. The auto-rest-hysteresis case (plan WITHOUT a scheduled fight) that DEVELOPMENT1 §5 measured is not retested here.
- **STYLE-BRANCH-LEAD1** [filed 2026-12-07, LEAD, not measured] — `cage_dynasty_web/fight_integration.py:1435` reads `'BRAWLER' in _def_brawl_style`; `:1889` reads `'JUDO' in _throw_style`. Neither 'BRAWLER' nor 'JUDO' is a key in `_ONEJUDGE_HINT_MAP` (cage_dynasty_web/fight_engine.py:1842-1854). The 12 keys are BJJ_SPECIALIST / WRESTLER / MUAY_THAI / GROUND_AND_POUND / SPRAWL_AND_BRAWL / CLINCH_FIGHTER / PRESSURE_FIGHTER / COUNTER_STRIKER / POINT_FIGHTER / STRIKER / SAMBO / BALANCED. Whether any fighter in a live world carries 'BRAWLER' or 'JUDO' as their stored label is unknown; if not, both branches are dead code.
- **METHOD-LABEL1** [filed 2026-12-07, SHIPPED 34b9cd0, ON PA at c05720f (deploy #16, 2026-12-07)] — `_run_real_engine` method label no longer truncated to 10 chars; see claude/method_label1_filing_2026-12-07.md. Deploy filing: claude/deploy16_2026-12-07.md.

**FALSE AS WRITTEN (added 2026-12-10 from outputs/growth_ledger1 + outputs/coach_renew1):**
- **DEVELOPMENT1 "player fighter has no potential"** — FALSE AS WRITTEN. `outputs/development1/00_code_quote.md:163` wrote "the player has NO potential set at new-game creation; the field is absent, so `_fp` is None"; the architect repeated this. MEASURED at `outputs/growth_ledger1/partA_ledger.json`: `potential_wk0 = 75`, `potential_wk104 = 75`. The `_diminishing_gain` probe reads `fighter_potential=75` on both the first call (wk 1, boxing) and the final call (wk 102, speed). `effective_ceil = min(soft_ceil, potential) = min(72, 75) = 72`. The player fighter in this probe has potential 75. Why DEVELOPMENT1 reported it absent: NOT MEASURED. Where the 75 comes from (fixed or rolled): NOT MEASURED.
- **GYM-LEVEL1 "coach passive-boost bypasses `_diminishing_gain`"** — FALSE AS WRITTEN. `outputs/gym_level1/REPORT.md:182-183` ("tier-independent coach passive-boost path in `_advance_maintenance_week` bypasses `_diminishing_gain` entirely") conflated two different paths. MEASURED at `outputs/growth_ledger1/partA_ledger.json`: the player-side passive-coach path that actually moves dict stats is `cage_dynasty_web/game_bridge.py:9136` inside `_apply_weekly_training` (MC1b); it goes **through** `_diminishing_gain` (line 9131 `effective = self._diminishing_gain(current, per_attr_gain, ...)`). INFERRED (code read): the `_advance_maintenance_week` boost at `cage_dynasty_web/game_bridge.py:11561-11563` writes only to the fighter attr; the dict is untouched by that path. INFERRED (code read): attr writes are "dead at the sink" per the Ship #32 comment at `game_bridge.py:8266-8268`.
- **GROWTH-LEDGER1 "forced rest 0"** — FALSE AS WRITTEN as a conclusion. `outputs/growth_ledger1/REPORT.md:157-168` counted plan intensity == "REST" and got 0; but `partA_ledger.json`'s `per_week_rows` show fatigue climbing +6/wk then **falling −13/wk for 4 consecutive weeks** before climbing again. Measured fall-cluster start weeks: 15, 27, 40, 53, 65, 78, 91, 103 (every drop is −13 at each of the four weeks per cluster, 30 fall-weeks total across 104). INFERRED (not measured): this is an auto-rest-hysteresis cycle at the integrated engine level, not reflected in the stored plan field. The "0 forced rest" claim was literally true for `plan.get('intensity') == 'REST'` but misleading as a summary; the first interval (wk 0 to the first fall cluster at wk 15) is 15 weeks, and subsequent intervals (15→27, 27→40, 40→53, 53→65, 65→78, 78→91, 91→103) are 12-13 weeks (12, 13, 13, 12, 13, 13, 12).
- **GROWTH-LEDGER1 "MC1b stalls in year 2"** — FALSE AS WRITTEN. Report `outputs/growth_ledger1/REPORT.md:148-156` said the MC1b `:9136` path "contributed +0 to every stat in year 2" and speculated about a gain threshold. MEASURED at `partA_ledger.json`: `coach_present` is **False from week 52** (`first_false=52`, `True: 51 weeks, False: 53 weeks`). The founding 52-week coach contract expires at wk 52 and no auto-rehire fires in this probe, so there is no coach to run the MC1b passive gain loop over. The path didn't "stall"; the coach was gone.
- **GROWTH-LEDGER1 "attr path fired +56..+60"** — FALSE AS WRITTEN. Report `outputs/growth_ledger1/REPORT.md:219-221` tabulated attr-vs-dict deltas of +56 to +60 and concluded the attr-write path from `_advance_maintenance_week` "fired" those points; `outputs/growth_ledger1/REPORT.md:564` repeated the claim. MEASURED at `partA_ledger.json`: `snapshot_wk0_attr.boxing = 0.0`, `.takedown_defense = 0.0`, `.fight_iq = 0.0`, `.speed = 0.0`, `.kicks = 0.0`, etc. — the attrs were **zero at wk 0**. The dict values at wk 0 were 56 / 60 / 60 / 57 / 57 etc. The "+56 to +60 attr delta" equals the wk-0 dict values; the attr column was catching up from 0 to the real dict value as the training code wrote to both stores. It wasn't additional growth.
- **Architect to Van "the tier picked at setup does nothing"** — FALSE AS WRITTEN. The setup page offers no tier picker: `cage_dynasty_web/templates/setup_camp.html:114` is `<input type="hidden" name="camp_tier" value="GARAGE">` — there is no selectable alternative. The real wording should be "the setup form ships only GARAGE and the real-engine `_new_game_impl` never reads `camp_tier`" (verified GYM-LEVEL1 "Not expected" §1).

- **GYM-LEVEL1** [sandbox 2026-12-07, nothing shipped] — outputs/gym_level1/REPORT.md. Three candidates (A/B/C) tested in `/tmp/cd-exp-gym_level1` on seed 20261114. BASE/GARAGE wk 40 reproduces `B1_ai_dev_report` byte-identical (control PASS). A/B/C at REGIONAL and ELITE converge to identical wk 156 tracked-stat values because `potential = 75` binds tighter than those tiers' soft ceilings — `effective_ceil = min(soft_ceil, 75)` collapses to 75 on all three. Levels and taper alone did not reach the pace target in any variant (GARAGE year-1 boxing +17.29 / +20.59 / +25.33 for A / B / C). Sandbox worktree still present (`git worktree list`: `/private/tmp/cd-exp-gym_level1  b5e3c2f (detached HEAD)`); main tree unchanged.
- **COACH-EXTEND-WINDOW1** [filed 2026-12-10, deploy #17 browser check] — extension available from week 0; consider offering only near contract end. Design call, not scheduled.

**Added 2026-12-13 (midday) from the housekeeping pass** (Van-reported in the architect chat, transcribed at `outputs/housekeeping_2026-12-13/van_reported_evidence.md`; repo facts from `outputs/docs_delegation1/commit_proof.txt`; one line each):

- **DOCS-DELEGATION1 DONE** [filed 2026-12-13, docs] — commit `2040cfcd604ed42a1f73c7d32efd735fbf33f475`, two files (`CLAUDE.md`, `claude/cc-operating-rules.md`): the RED-zone heading now names one exception and a DOCS RELEASE block sets it out; one new bullet under `## Standing rules`; dated amendments appended to STOP-BEFORE-COMMIT IS TIERED and to Ruling (a). Released by Van, who sent the commit prompt; the gate sha256 `671f92c5d9c3ee69383c4edc8948be08d7e93bbf29424f850693a01a220bc325` was computed by the architect seat before cc ran and matched before and after the commit (`outputs/docs_delegation1/commit_proof.txt`). RULED by Van 2026-12-13 (architect chat): "agree" to the proposal for docs commits; "id say yes if you say yes" on whether it covers the push, the architect seat having said yes. Three points in the committed text are the architect seat's wording, not Van's words; they were listed to Van before he sent the commit prompt and he struck none: docs-only means every path is `CLAUDE.md` or under `claude/` and none under `claude/tools/`; changes to the zones or to the standing rules stay with Van; the seat may file a ruling Van made and never writes one he did not. Architect-seat miss: the first version left Ruling (a) ("cc commits and deploys only on a sentence Van wrote") untouched, because the seat's search used "Van's word", "release" and "approv" and that line contains none; it was seen as context in the real diff and amended in v2. NOT CHANGED: the `## Do not` line "Do not commit anything. No git operations unless I explicitly ask." Two stale host references sit inside rules and are left for Van: "Van's browser check is on PA after deploy" in STOP-BEFORE-COMMIT IS TIERED, and "a Files-API grep of the running import path" in `claude/cc-operating-rules.md`.

- **PA-DISABLED** [filed 2026-12-13, Van-reported] — Van disabled the PythonAnywhere web app and revoked its API token (11:03 PST: "disabled and tocked has been revoked."). At 11:05 PST the old address served PythonAnywhere's "Coming Soon!" page, whose developer note reads "you just need to create a web app to handle this domain". At 11:06 PST the PythonAnywhere dashboard still listed `vandopegaming.pythonanywhere.com` under Web apps, so the app is disabled, not deleted; the same page read "0.00s of 100s" CPU, "364.8 MB of your 512.0 MB quota" and "You can have up to 2 consoles". Van, 11:08 PST: "i always had a free account. thats the reaon we went to render. disabled is enough." RULED by Van 2026-12-13: the web app stays disabled and is not deleted. There was no paid plan, so nothing was cancelled. NOT VERIFIED: `/api/git-pull` on the old address was not requested (taken as off because no web app serves the domain); the Account page's plan line was not read (the free plan is Van's statement, consistent with the dashboard limits); the token revocation is Van's report. The architect seat's two fetches of the old address at about 11:03 PST failed before reaching a page and are no evidence either way. Still on PythonAnywhere, not inspected: the disabled web-app entry, the account's files (364.8 MB) and two Bash consoles. FALSE AS WRITTEN (architect seat, this chat): "you are still paying until the downgrade" and "Until then you are still being billed", when no billing existed; "web app removed", when it is disabled and still listed. The cancel steps given in the earlier thread assumed a paid plan. Unblocks, on Van's word only: deleting the untracked `deploy.sh` and `~/.pa_token` from Van's Mac.

- **OLD-SAVE-LOADS-OBS2** [filed 2026-12-13, Van-reported] — on Render at `2a31ec9`, Van's browser at 11:00 PST showed Combat Zone Athletics at Week 6 with Balance $39,050, Weekly Cost -$1,825 and Runway 21w; asked whether that game was started before or after the 08:39:59 AM deploy, Van answered "before." The same week-6 figures are recorded for slot1 in `outputs/render_deploy_095c478/van_reported_evidence.md` ("week 6 dashboard: Balance $39,050, Weekly Cost -$1,825, Runway 21w"), and the week and balance in `outputs/render_trial1/van_reported_evidence.md` ("Loaded Combat Zone Athletics — Week 6", balance $39,050). This answers the acceptance check the architect seat set for the `2a31ec9` deploy and left open: an existing save shows on the new code. NOT COVERED: no "Loaded" banner or load-log line was captured today, so that a load ran after the restart is inferred; whether the loaded state equals the saved state beyond these displayed figures; saving on this code; a new game on this code.

- **DASH-WEEK6-OBS1** [filed 2026-12-13, Van-reported page, causes NOT MEASURED] — five things on the week-6 dashboard Van pasted at 11:00 PST, one save, one page: (1) Coach's Corner reads "James Martin · Muay_thai_coach · 77 RTG" — the already-queued COACH-ROLE-LABEL1; (2) the fighter row reads "Rested" while the page reads "Camp avg condition: 64%" with a roster of 1/3; (3) the Training Log's Wk 6 entry reads "sparring+1" where Wk 3, Wk 4 and Wk 5 read "sparring"; (4) the takedown gain reads +1.27, +0.96, +0.96, +0.93 for Wk 3 to Wk 6 while boxing reads +0.92 every week; (5) a Week 5 headline reads "FIGHT OF THE NIGHT: Daniel Rodrigues vs Samuel Reed — $50,000 bonus each!" against the player's balance of $39,050 — one headline, noted for FIN-REBALANCE.

- **PROJECT-INSTRUCTIONS-PASTED** [filed 2026-12-13, observed by the architect seat] — Van pasted the 2026-12-13 Project instructions between 10:46 and 11:00 PST; the architect chat's loaded instructions changed from the 2026-12-12 text to the 2026-12-13 text in that window. The instructions are outside the repo. Where they and the repo differ, the repo governs.

**Added 2026-12-13 from DEPLOY-DOCS-RENDER1** (rulings quoted from the architect chat; evidence under `outputs/git_pull_remove1_phase0/` and `outputs/render_deploy_2a31ec9/`; one line each):

- **DEPLOY-DOCS-RENDER1 DONE** [filed 2026-12-13, docs] — `claude/deploy_procedure.md` is now v2.0 (Render), supplied by the architect seat as a file and copied in by hash (sha256 `e9c137ce5d61e794f3a8c6b28f24033d1aab445bbd41bee7b17af81cbcaea6c5`); v1.1 (PythonAnywhere) is preserved byte-identical at `claude/deploy_procedure_pa_v1_1.md`. `CLAUDE.md`: a SUPERSEDED marker heads `## Deploy workflow`, the deployment-target line names Render, and a Render environment block (names only) is added under `## Current deployment state`. `claude/cc-operating-rules.md`: two PA-specific phrases made host-neutral. `claude/render_deploy_2026-12-13_2a31ec9.md` is the first tracked Render deploy filing. RULED by Van 2026-12-13 (architect chat, "yes to all." in reply to four numbered items): (1) the v2.0 steps; (2) docs-only commits never trigger a deploy; (3) each deploy's evidence is filed in a tracked file under `claude/`; (4) git history is not rewritten to purge the removed webhook token — item 4 was put as "yes or no" with the architect seat recommending no, and the architect seat reads "yes to all" as accepting that recommendation. NOT DONE: the evidence for the two earlier Render deploys (`c2ce952`, `095c478`) is still only under untracked `outputs/`; Render's rollback has never been exercised; Van's Project instructions are outside the repo and not touched here. Line-number note: this commit inserts four lines above the CLAUDE.md index, so the earlier citations of `CLAUDE.md:664` for "Auto-Deploy Off" (the two DEPLOY-WEBHOOK-TOKEN1 rows, the GIT-PULL-REMOVE1 process notes and that block's index line) no longer land on the line they mean, which is the RENDER-TRIAL1 index line.

- **RENDER-LOAD-PATH-OBS1 ANSWERED** [filed 2026-12-13, MEASURED `outputs/git_pull_remove1_phase0/c2_run.txt` + `c3_run.txt`, READ `c1_loadgame.txt`] — no save-related file was written outside `SAVES_DIR` in the probe: 7 files changed after the marker (`c2_run.txt:517-527`), 1 inside (`bridge_c2_probe_user_c2_slot.json`, 5,800,493 bytes) and 6 outside, all under `~/Library` (Claude, Microsoft Edge and Chrome application files). The load-log line "CLI load returned no game_state ... will restore from bridge JSON" prints on every load because the web tree's `load_game` is a stub returning `None` (`cage_dynasty_web/core/persistence.py:30-32`); a new process loaded the save (`c3_run.txt:62-70`, week 1, balance 49,075). `FULL fight engine loaded` count 1 and fallback-warning count 0 in both runs. NOT EXERCISED: the save route (`POST /web-save` returned 404 at `c2_run.txt:511`, so `bridge.web_save` was called directly; the registered route is `/saves/save/<slot>`); autosave (the run stopped at week 1); writes to `/tmp`, which the probe did not watch; whether the loaded state equals the saved state. `c3_probe.py` crashed on its last line after the load result had printed (`c3_run.txt:72-76`).

- **PA-CANCEL-READY** [filed 2026-12-13] — the architect seat's three stated conditions for cancelling PythonAnywhere are met: (a) RENDER-DEPLOY-095c478 ACCEPTED; (b) GIT-PULL-REMOVE1 deployed (RENDER-DEPLOY-2a31ec9 ACCEPTED); (c) the DEPLOY-DOCS-RENDER1 docs commit that carries this row. The cancel itself is Van's action and has not happened as of this row. Until it does, PythonAnywhere still runs `8d54c9d` with the old `/api/git-pull` route. — 2026-12-13 midday: Van disabled the web app and revoked the API token; the account was always free, so nothing was cancelled; see PA-DISABLED.

**Added 2026-12-13 from the Render deploy of 2a31ec9** (every row cites `outputs/render_deploy_2a31ec9/van_deploy_log.txt` by sed-derived line number or `outputs/render_deploy_2a31ec9/van_reported_evidence.md`; one line each):

- **RENDER-DEPLOY-2a31ec9 ACCEPTED** [filed 2026-12-13, Van-reported `outputs/render_deploy_2a31ec9/van_reported_evidence.md` + `outputs/render_deploy_2a31ec9/van_deploy_log.txt` sha256 `d83d1fd1319773e7fa869403f7470bd50ba7db659e66c2fc5a57dfb9c57ec908`] — Render deploy `dep-dcfckdutlv9c73d4ttsg` (Status: Deploy succeeded | Live, Duration 39.8s, Deployed Dec 13 2026 at 8:39:19 AM PST, Trigger: Manually deployed by you via Dashboard, Source 2a31ec9, all from `van_reported_evidence.md` "dashboard header"). Log facts: `:8` "==> Checking out commit 2a31ec9560e186c5db235435a5d190f28f9c144b in branch main"; `:10` "Using Python version 3.13.18"; `:98` start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`; `:100` `[BUILD-COMMIT] 2a31ec9560e186c5db235435a5d190f28f9c144b` matches the checkout SHA; `:136` `✅ world_init: FULL fight engine loaded` (grep -c = 1); three `[IMPORT-PATH-PROOF]` lines at `:186` fight_engine, `:188` fight_integration, `:190` commentary, all resolving under `/opt/render/project/src/`; `:212` `[SAVES-DIR] /var/data/saves env=set`; one `Booting worker` line at `:220` (grep -c = 1); app lines (`✅ ... loaded` at `:104-:210`, `[SAVES-DIR]` at `:212`) all appear before `:214` `Starting gunicorn`; `:216` `Listening at: http://0.0.0.0:10000`; `:222` first request line, HEAD `/` 302; `:224` "Your service is live" at 08:39:59 AM (the dashboard's "Deployed" field reads 8:39:19 AM, before the clone line at `:4`, 08:39:23 AM). Whole-log searches: `grep -ci warning` 0, `grep -ci warn` 0, `grep -ci error` 0, `grep -ci Traceback` 0, `grep -ci SECRET_KEY` 0, `grep -ci fallback` 1 — the sole hit is at `:136` inside the FULL-engine-loaded line ("fe retained as fallback"), not a fallback warning. Runtime evidence (`van_reported_evidence.md` browser section): 2026-12-13 08:28 PST GET `/api/git-pull` → `{"message":"invalid token","status":"error"}` (pre-deploy); 2026-12-13 08:45 PST GET same URL → "Not Found / The requested URL was not found on the server..." page (post-deploy). NOT COVERED: Van's existing save and cookie on the new code (asked, not yet reported); a new game on this code; two visitors; memory under load; PA's running copy; git history. — Tracked filing: `claude/render_deploy_2026-12-13_2a31ec9.md`.

- **CONTEST-TABLE-TWICE-OBS1** [filed 2026-12-13, MEASURED] — the `[P3-3 CONTEST]` table prints twice in one process. Render log `outputs/render_deploy_2a31ec9/van_deploy_log.txt` `:104` and `:158` (`grep -c "P3-3 CONTEST\] loaded"` = 2). Local Render-style boot `outputs/git_pull_remove1/boot_post_stdout.txt` same count = 2. Cause NOT MEASURED.

- **UNPINNED-DEPS-OBS1** [filed 2026-12-13, READ `cage_dynasty_web/requirements.txt` + `van_deploy_log.txt:80`] — `requirements.txt` pins only `flask==3.1.3` and `gunicorn==23.0.0`. Build resolved (from `:80` "Successfully installed ..."): blinker 1.9.0, click 8.5.1, flask 3.1.3, gunicorn 23.0.0, itsdangerous 2.2.0, jinja2 3.1.6, markupsafe 3.0.4, packaging 26.4, werkzeug 3.1.9. The seven non-root packages are unpinned. Observation only.

- **LOAD-BACKFILL-OBS1** [filed 2026-12-13, MEASURED `outputs/git_pull_remove1_phase0/c3_run.txt`] — on loading a week-1 save, `:65` `✅ [NICKNAME BACKFILL] 6 fighters earned nicknames retroactively` and `:68` `✅ Ship #48 backfill: 297 fighters scanned`. Whether these change saved state on every load: NOT MEASURED.

**Added 2026-12-13 from GIT-PULL-REMOVE1** (every row cites a file under `outputs/git_pull_remove1*/` or quoted code; one line each):

- **GIT-PULL-REMOVE1 SHIPPED** [filed 2026-12-13, code `0e1115af9dcf1f0f5bcb68f9d2555f7eac6843c7`, NOT DEPLOYED] — removed the `/api/git-pull` deploy-webhook route, its `subprocess` import, and its `before_request` exemption in `cage_dynasty_web/routes.py`; comment above `_ensure_user_identity` rewritten to describe static paths only. One file, three insertions / thirty-six deletions. Gates measured (`outputs/git_pull_remove1/gates.txt`): G1 PASS (`:48` py_compile); G2 PASS (`:62` boot FULL engine 85→84 rules, removed line `/api/git-pull | GET | api_git_pull` at `:61`); G3 PASS (`:72` GET /api/git-pull and GET /this/path/does/not/exist_xyz both 404); G4 PASS (`:78` `git grep -c -F $TOK` 0 at working tree, control `ffeb16e:cage_dynasty_web/routes.py` =1); G5 PASS (`:94` five term greps all post=0, pre_controls 3/2/2/3/1); G6 PASS (`:104` numstat `3 36 cage_dynasty_web/routes.py` matches G0e prediction); G7 PASS (`:114` diff_masked.patch sha256 `b1a995c33e3b2ed1aecfb0262a009f8dbcceae1ff6c78ddc03a9598bf6d0e806`, 1 `<REDACTED>` and 0 literal). Post-commit gate (`outputs/git_pull_remove1/commit/commit_gate.txt`): HEAD~1==ffeb16e2c6e6, masked diff HEAD~1..HEAD sha256 unchanged, post-image blob `e8f95ef2fe079aace0a4d368d9fa584d38b9559a`, secret check 0 across 16 files. NOT COVERED: Render runtime, PA's running copy, git history, the correct-token path. — 2026-12-13: DEPLOYED to Render, live 08:39:59 AM PST; see RENDER-DEPLOY-2a31ec9 ACCEPTED, which covers the Render runtime.

- **DEPLOY-WEBHOOK-TOKEN1 — route removed at `0e1115a`** [filed 2026-12-13] — the literal remains in history (one introducing commit `4330e3a`; `git log --all -S"$TOK" --oneline | wc -l = 1` per `outputs/git_pull_remove1/gates.txt` G0f) and in the untracked, gitignored `deploy.sh` (count 1 per `outputs/git_pull_remove1_phase0/b6_token_census.txt`). The prior row's stated reason that "Render auto-deploys on push when auto-deploy is enabled for the service, which makes the webhook dead weight there" is a conditional whose condition does not hold on this service: Auto-Deploy is Off (cite `CLAUDE.md:664`). The route was removed under Van's RENDER-CUTOVER ruling of 2026-12-12 (`claude/backlog.md` RENDER-CUTOVER row): "start fresh on Render, no PA saves brought across; PA to be cancelled once the first Render code deploy is proven and `/api/git-pull` is removed. `LEGACY_CLAIM_TOKEN` stays unset for now." History rewrite: OPEN with Van; architect recommends no rewrite; NOT RULED. — 2026-12-13: no rewrite; see DEPLOY-DOCS-RENDER1 DONE, item (4).

- **TOKEN-HYGIENE1 — "both in git history" FALSE AS WRITTEN for `deploy.sh`** [filed 2026-12-13] — `git log --all --oneline -- deploy.sh | wc -l = 0` commits (`outputs/git_pull_remove1/gates.txt` G0f): `deploy.sh` has never been tracked. The `DEPLOY_TOKEN` value IS in history through `cage_dynasty_web/routes.py` only (`4330e3a..ffeb16e`), as the one commit measured above. Whether the `PA_TOKEN` literal is in history: NOT MEASURED this pass. The two filings carry different wording, both on-disk now: `claude/deploy3_2026-09-08.md:103` reads "If deploy.sh is tracked, both are in repo history."; `claude/deploy4_2026-09-11.md:217-218` reads ":8 (git-pull webhook; status unknown, treat as live). Both are in git history." The 2026-09-08 sentence names the condition explicitly; the 2026-09-11 sentence drops it. `deploy4` filing left untouched this pass.

- **Process notes from GIT-PULL-REMOVE1** [filed 2026-12-13] — cc: `outputs/git_pull_remove1_phase0/c4_report.md` omitted the `outputs/git_pull_remove1_phase0/c3_run.txt:72-76` traceback (`AttributeError: 'GameBridge' object has no attribute '_fighter_data'`, a probe-only bug after load success); B8 asserted sibling routes "cannot" be affected (`outputs/git_pull_remove1_phase0/b8_proposal.md:61`) without a measurement, which the post-edit G2 diff then supplied; the G5 FAIL at `outputs/git_pull_remove1/gates.txt:86` followed by PASS at `:94` with identical counts was not explained in gates.txt (see `outputs/git_pull_remove1/commit/step0.txt`); the pre-edit boot ran twice (`gates.txt:10` `boot_pre_bdo09x9b` + `boot_pre_stdout.txt:1` `boot_pre_b0h6n2sn`) because the first invocation used a relative `RULES_OUT` path that broke after the probe's `chdir`, and that was not stated; the first docs draft carried four wrong `gates.txt` line refs (:46/:66/:77/:111-116) that were typed from memory, not re-derived with `sed -n` (corrected this round — see `outputs/git_pull_remove1/commit/fix_basis.txt`); the first docs draft quoted `claude/deploy3_2026-09-08.md:102` as the "originally a conditional" sentence, but the conditional sentence is at `:103` ("If deploy.sh is tracked, both are in repo history.") — the quote and line were wrong (corrected this round); the first draft added an unmeasured "on its own merits (committed token, dead webhook)" reason that was not Van's words (replaced this round with the RENDER-CUTOVER row's record of Van's ruling); the first draft placed the new index line before, not after, the 095c478 Render-deploy index line (moved to end this round); `outputs/git_pull_remove1/commit/step0.txt`'s account of the G5 verdict bug is UNVERIFIED — no first-run verdict script is saved to disk, the account quotes shell messages that do not appear in gates.txt (`grep -c "bad math" gates.txt = 0` per fix_basis.txt STEP 0), and the account is self-contradictory on where those errors went. Architect: called the DEPLOY-WEBHOOK-TOKEN1 row "false as written" when it is an inapplicable conditional — the Render-auto-deploy clause is a conditional whose condition does not hold on this service (Auto-Deploy Off, `CLAUDE.md:664`), not a false universal; the commit prompt referred to backlog rows by line number (:454, :541, :685) in the same diff that shifts them, so those numbers are not durable references — the fix round names the rows instead.

**Added 2026-12-12 (late night) from the Render deploy of 095c478** (every row cites `outputs/render_deploy_095c478/van_reported_evidence.md`; one line each):

- **RENDER-DEPLOY-095c478 ACCEPTED** [filed 2026-12-12, Van-reported `outputs/render_deploy_095c478/van_reported_evidence.md`] — Render deploy `dep-dcf490a9lscs73fn9meg` (manual, live 11:09 PM PST) on commit `095c478b31828b878431594a502bbc466e0e4794`. Dashboard + log facts: Python 3.13.18 via `.python-version`; `[BUILD-COMMIT]` matches; `world_init: FULL fight engine loaded`; three `[IMPORT-PATH-PROOF]` lines under `/opt/render/project/src/cage_dynasty_web/` + `/opt/render/project/src/narrative/commentary.py`; `[SAVES-DIR] /var/data/saves env=set`; `Listening at: http://0.0.0.0:10000`; one "Booting worker" line; app lines before "Starting gunicorn"; no fallback-engine warning; no SECRET_KEY banner; first request `GET /new-game` → 200. Runtime evidence: five figures predicted in the architect chat before the deploy and matched in Van's browser — week 6 dashboard Weekly Cost -$1,825 and Runway 21w; week 7 results Weekly Overhead -$1,825, Weeks Runway 20 and Camp Balance $37,225. Week 8 (not predicted) was consistent: $35,400, -$1,825, 19. NOT COVERED: memory with more than one game loaded; two visitors; a new game on the new code; a medical-staff camp in a browser; snapshot restore.

- **OLD-SAVE-LOADS-OBS1** [filed 2026-12-12, Van-reported `outputs/render_deploy_095c478/van_reported_evidence.md`] — a save written under `c2ce952` code loaded and advanced two weeks under `095c478`. One save, one game.

- **RENDER-LOAD-PATH-OBS1** [filed 2026-12-12, Van-reported `outputs/render_deploy_095c478/van_reported_evidence.md`] — the three load lines (`⚠️ CLI load returned no game_state for slot slot1 — will restore from bridge JSON`; `📦 WS1 restore: game_state=present, fighters_in_bridge=299, fdata_in_bridge=299`; `✅ Game loaded from slot 'slot1' (Week 6)`). The load went through the bridge-JSON restore. Whether any part of a save is written outside `SAVES_DIR` is NOT CHECKED. — ANSWERED 2026-12-13; see RENDER-LOAD-PATH-OBS1 ANSWERED.

- **RENDER-MEMORY-OBS1** [filed 2026-12-12, Van-reported screenshots, read off a graph, `outputs/render_deploy_095c478/van_reported_evidence.md`] — Render's memory graph shows about 100 MB after boot with no game loaded and about 135-140 MB with one game loaded (weeks 6-8), flat for about two hours idle; limit 512 MB. These are container figures and do not match MEM-GROWTH1 (24 MB at rest, ~6 MB per game at week 0), which measured the process locally. The cause of the gap is NOT MEASURED. For Render capacity questions use the Render graph.

- **WEEK-RESULTS-RUNWAY-UNIT1** [filed 2026-12-12, Van-reported `outputs/render_deploy_095c478/van_reported_evidence.md`, not started] — results page shows "20", dashboard shows "20w".

- **FOCUS-LABEL-CASE1** [filed 2026-12-12, Van-reported `outputs/render_deploy_095c478/van_reported_evidence.md`, not started] — "General MMA" on the dashboard, "General Mma" on the results page.

**Added 2026-12-12 (late night) from FIN-PULSE-DISPLAY1** (every row cites a file under `outputs/fin_pulse_display1*/` or quoted code; one line each):

- **FIN-PULSE-DISPLAY1 SHIPPED** [filed 2026-12-12, code 51d33ee, DEPLOYED to Render 2026-12-12] — one helper `_compute_weekly_cost_terms` feeds both `_deduct_weekly_overhead` and `get_camp_finances`; `routes.py:685`, `:3424`, `:3652` read the total. MEASURED: state tuples identical pre/post over 5 cases (`outputs/fin_pulse_display1/evidence/E5_g1_tuples.txt`); raw coach-contract repr identical weeks 0-48 (`outputs/fin_pulse_display1/skipcheck/s4_diff.txt`, 0 bytes); reconciliation 84 of 84 weeks PRE and POST with 0 UNRECONCILED (`outputs/fin_pulse_display1/evidence/E2_reconciliation.txt`); rendered figures at week 6 — GARAGE 125 → 2,225 and 293w → 16w, SYNTHETIC REGIONAL+medical 2,500 → 5,475 and 6w → 2w (`outputs/fin_pulse_display1/REPORT.md` §G3); five pinned-arm hashes match (`outputs/fin_pulse_display1/g5_arms/`); template compile sweep 38/38. No change to what is charged. NOT EXERCISED: a browser; Render; a camp that reached REGIONAL by play; income paths; older saves. — DEPLOYED to Render 2026-12-12 23:09 PST, see RENDER-DEPLOY-095c478 ACCEPTED.

- **FIN-FOUR-FIGURES1** [filed 2026-12-12, READ `outputs/fin_pulse_display1_p0/` Q1/Q2] — before the fix four displayed figures on two pages (dashboard Weekly Cost and Runway; week-results Weekly Overhead and Weeks Runway) were fed `camp_overhead`.

- **FIN-MEDICAL-UNDERREPORT1** [filed 2026-12-12, MEASURED `outputs/fin_pulse_display1_p0/` SYNTHETIC tier] — before the fix `get_camp_finances()` `weekly_overhead` was $4,675 against a $5,475 deduction (medical $800 omitted). Closed by FIN-PULSE-DISPLAY1 SHIPPED.

- **MONEY-UNGUARDED1** [filed 2026-12-12, READ `outputs/fin_pulse_display1_p0/` Q8] — the pinned arms' `.bal` files are BookingLedger reconciliation; no pinned baseline observes `_camp_balance`. `outputs/fin_pulse_display1/harness.py` is the only money instrument.

- **COACH-WALKOUT-OBS1** [filed 2026-12-12, MEASURED `outputs/fin_pulse_display1/skipcheck/` seed 20261114 no-action] — coach morale 80 at week 22, 11 at week 45; `_coach_contract` is `{}` at week 46; walkout code at `cage_dynasty_web/game_bridge.py:19355-19361`. Which of the two release reasons fired was not probed.

- **SKIPPED-PAYCHECKS-ZERO1** [filed 2026-12-12, MEASURED `outputs/fin_pulse_display1/skipcheck/`; identical PRE and POST] — `_coach_contract['skipped_paychecks']` reads 0 at every week end 0-45, across 23 partial-pay weeks, while the partial-pay branch is written to add 1 (quote from `outputs/docs_fin_pulse_display1/s0_quotes.txt`) and the finance news count rises. Cause unknown. Three candidates, none measured: contract falsy at the write; a different dict object; added then consumed and reset inside the same week.

- **PARTIAL-PAY-MEDICAL-OBS1** [filed 2026-12-12, READ `outputs/docs_fin_pulse_display1/s0_quotes.txt` + MEASURED C5 week 9 deduction $2,575] — on partial-pay the charge is `overhead + fighter_total` only; medical staff cost is neither charged nor recorded.

- **MEDICAL-MIN-TIER1** [filed 2026-12-12, READ `outputs/fin_pulse_display1_p0/` Q4] — lowest medical option requires a REGIONAL facility; a GARAGE camp cannot hire.

**False / unverified / scope**:

- **`outputs/fin_pulse_display1/evidence/README.md` "70 pre + 70 post weeks checked" — FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/fin_pulse_display1/evidence/E2_reconciliation.txt` shows 84 and 84.

- **Phase 0 Q5 first table attributed the pre-snapshot hire write to week 1 and flagged it unreconciled** [filed 2026-12-12] — corrected bucketing in `outputs/fin_pulse_display1/evidence/E4_gate0.txt`.

- **Phase 0 Q1 "`systems` `get_camp_finances` ... not consumed by the web app" — NOT CHECKED** [filed 2026-12-12].

- **Build report G4 counts came from a separate probe (`outputs/fin_pulse_display1/g4_counts.py`), not from the gate runs** [filed 2026-12-12].

- **REGIONAL tier was set by hand (SYNTHETIC)** [filed 2026-12-12] — the per-fighter term has only been exercised that way.

- **Skip-check report's two candidate causes are INFERRED** [filed 2026-12-12] — cc does not file findings for ruling.

- **Architect seat released the commit without reading `outputs/fin_pulse_display1/evidence/E1_rendering.md`** [filed 2026-12-12] — rendering rests on `outputs/fin_pulse_display1/harness.py:149` (`snap` receives `dashboard_html` and `week_results_html`) and on the E1 lines quoted in `outputs/docs_fin_pulse_display1/s0_quotes.txt`.

Queue rows (not started):

- **GIT-PULL-REMOVE1** [filed 2026-12-12] — remove the `/api/git-pull` route and its committed token (DEPLOY-WEBHOOK-TOKEN1). Code. — SHIPPED 2026-12-13 at `0e1115af9dcf1f0f5bcb68f9d2555f7eac6843c7`, NOT DEPLOYED; see GIT-PULL-REMOVE1 SHIPPED (2026-12-13 block above). — 2026-12-13: DEPLOYED to Render, live 08:39:59 AM PST; see RENDER-DEPLOY-2a31ec9 ACCEPTED.

- **DEPLOY-DOCS-RENDER1** [filed 2026-12-12] — rewrite the deploy rules in `CLAUDE.md` for Render. Docs. — DONE 2026-12-13; see DEPLOY-DOCS-RENDER1 DONE.

- **MONEY-BASELINE1** [filed 2026-12-12, PROPOSED by the architect seat, NOT RULED] — pin the money harness cases as a regression baseline.

**Added 2026-12-12 (night) from FIN-PULSE1 Phase 0** (every row cites `outputs/fin_pulse1_p0/` or quoted code; one line each):

- **FIN-PULSE1 RESULT** [filed 2026-12-12, MEASURED `outputs/fin_pulse1_p0/report_tables.txt` + READ `cage_dynasty_web/routes.py:683-686`, `cage_dynasty_web/game_bridge.py:9785-9800`] — The Financial Pulse panel's Weekly Cost is `camp_overhead` only and its Runway is `balance / camp_overhead` (`routes.py:685-686`). `get_camp_finances()` also returns `weekly_overhead` (total) and `weeks_runway`; the route does not use them. Three seeds × 6 weeks, real engine: exactly one balance write per week, at `game_bridge.py:9824`, of $2,225 / $2,325 / $2,125 respectively, while the panel figure stayed $125. Every week reconciles. Van's screen (312w at $39,050) equals $39,050 / $125. Classification: the panel does not show what the engine charges. No unaccounted balance write in the measured runs. What the engine charges, quoted from `outputs/docs_fin_pulse1/s0a_deduct.txt` (`game_bridge.py:9820`): `total = overhead + fighter_total + coach_salary + medical_cost`, deducted at `:9824 self._camp_balance -= total`. Coach salaries read from the saved artifacts (`outputs/docs_fin_pulse1/s0b_salary.txt`): seed 20261114 Antonio Martin $2,100/wk, seed 20261115 Alex Moore $2,200/wk, seed 20261116 Alex Williams $2,000/wk (weekly.json field `weekly[0].coach_salary`, populated from `get_camp_finances()`).

- **FIN-NOACTION-52** [filed 2026-12-12, MEASURED `outputs/fin_pulse1_p0/q6_wk52_table.txt`] — seed 20261114, 52 weeks, no purchases and NO FIGHT OFFERS ACCEPTED (by the prompt, so no income by construction): `game_bridge.py:9824` fires 22 times (full deduct), then the partial-pay branch `game_bridge.py:9830` fires 30 times; balance 0 from week 31. Not a balance finding.

- **FIN-NO-LEDGER1** [filed 2026-12-12, READ `outputs/fin_pulse1_p0/q3_ledger.txt`] — no per-transaction money ledger exists in the web import path; three running totals only (`_total_purses_earned`, `_week_purses_earned`, `_total_overhead_paid`).

- **SAVE-SIZE1 SAMPLES** [filed 2026-12-12, MEASURED, one seed, no-action game, real engine, `outputs/fin_pulse1_p0/q6_wk52_table.txt` + `outputs/fin_pulse1_p0/seed_20261114_wk52.save_*.json`] — save sizes 5,530,462 / 6,456,394 / 10,140,215 / 14,295,198 bytes at weeks 0 / 6 / 26 / 52. Past week 52 not measured.

**Unverified / scope rows**:

- **Phase 0 Q2 site-list scope corrected** [filed 2026-12-12, READ `outputs/docs_fin_pulse1/s0c_sites.txt`] — Phase 0 Q2 listed `_camp_balance` mutation sites in `cage_dynasty_web/game_bridge.py` only. A full grep across `cage_dynasty_web/`, `narrative/`, `systems/`, `simulation/` finds five hits outside `game_bridge.py`. `cage_dynasty_web/routes.py:1124` and `:3124` are reads (`balance=bridge._camp_balance` passed to templates). `systems/economy.py:1387`, `systems/economy.py:2539` and `systems/cli.py:1169` are a differently named method (`set_camp_balance`) on another class, matched by substring; whether the web app imports `systems/economy.py` is NOT CHECKED. This grep finds no direct write to `GameBridge._camp_balance` outside `game_bridge.py`; in the measured runs the harness saw writes only at `:9824` and `:9830`.

- **Phase 0 "Van's coach ≈ $1,700/wk" INFERRED, not read** [filed 2026-12-12] — `outputs/fin_pulse1_p0/REPORT.md` Verdict paragraph derives the figure by back-solving ($1,825/wk − $125 = $1,700). Van's actual coach salary on the Render save was not read in Phase 0. — Supported 2026-12-12: the deployed panel shows $1,825, which is $125 + $1,700.

- **Phase 0 "identical path to routes.py start_game" ASSERTED, not shown** [filed 2026-12-12] — the Phase 0 harness mirrors the wizard-path arguments but does not drive `/setup/camp`, `/setup/fighter`, `/setup/coach`, `/start-game` over HTTP; the equivalence is asserted, not step-by-step shown.

- **Phase 0 REPORT artefact index says gate0.txt was not saved — FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/fin_pulse1_p0/REPORT.md` artefact index says "oh wait, this one is inline above (no separate file)"; the file `outputs/fin_pulse1_p0/gate0.txt` was in fact saved this pass.

Queue rows (nothing started):

- **FIN-PULSE-DISPLAY1** [filed 2026-12-12, RULED yes by Van 2026-12-12 (architect chat)] — the panel shows the total actually charged and a runway based on it. Built as engine-tier (one shared helper). READ, not exercised (no test game had medical staff): `get_camp_finances()` `total_weekly` at `game_bridge.py:9791` omits `medical_cost`, which the deduction at `:9820` includes, so the existing `weekly_overhead` and `weeks_runway` fields also under-report for a camp with medical staff. — SHIPPED 51d33ee, see FIN-PULSE-DISPLAY1 SHIPPED.

- **FIN-REBALANCE** [filed 2026-12-12, RULED by Van 2026-12-12 (architect chat)] — the financial numbers are looked at again after the rest of the build order is in place. Not started.

**Added 2026-12-12 (late evening) from RENDER-TRIAL1** (Van-reported Render dashboard evidence; one line each; every row cites `outputs/render_trial1_p0/` or `outputs/render_trial1/van_reported_evidence.md`):

- **RENDER-TRIAL1 PASS at c2ce952** [filed 2026-12-12, Van-reported `outputs/render_trial1/van_reported_evidence.md`] — two Render deploys (dep-dcf2aflg1s2s7396khtg "First Deploy" 8:56 PM PST + dep-dcf2fvlg1s2s7397709g "manual" 9:07 PM PST) at `https://cage-dynasty.onrender.com` (Oregon, 0.5 CPU / 512 MB) on commit `c2ce9520bfdc12b1fc5d0df1ad168d526ba83877`. Both deploys' logs show the real engine loaded (`world_init: FULL fight engine loaded`), all three `[IMPORT-PATH-PROOF]` lines resolving under `/opt/render/project/src/cage_dynasty_web/` + `/opt/render/project/src/narrative/commentary.py`, `[BUILD-COMMIT] c2ce9520...`, `[SAVES-DIR] /var/data/saves env=set`, no fallback-engine warning, no SECRET_KEY banner. Save file survived the new-instance respawn byte-identical (the autosave + slot1 pair with sizes 6,510,702 and 6,508,808 were present under the shell on host `...7865dd744c-5lskb` before deploy 2 and on host `...6c9cb89c77-gkjrz` after). Load verified Van-reported from the page banner `"Loaded Combat Zone Athletics — Week 6"` after deploy 2. Dashboard: build `pip install -r cage_dynasty_web/requirements.txt`; env keys `SECRET_KEY`, `SAVES_DIR`, `PYTHONUNBUFFERED` (names only); disk `/var/data` 1 GB; Auto-Deploy Off; Root Directory empty; Health Check Path state NOT VERIFIED.

- **RENDER-PRELOAD1** [filed 2026-12-12, tags inline] — On Render the app loads with preload on. OBSERVED on Render (Van-reported `outputs/render_trial1/van_reported_evidence.md`): app-level prints land BEFORE `Starting gunicorn` in both deploy logs, the ordering Phase 0 measured for preload on (`outputs/render_trial1_p0/q7_diff.txt`); one `Booting worker` line. MEASURED locally (`outputs/render_trial1_p0/q3b_render_env.txt`): with `GUNICORN_CMD_ARGS` carrying `--preload`, `--print-config` shows `preload_app = True` while `workers = 1`, `threads = 1`, `timeout = 120` from `cage_dynasty_web/gunicorn.conf.py` hold. NOT READ on Render: the value of `GUNICORN_CMD_ARGS`; that Render sets it by default comes from Render's docs via the architect chat, not from this service's environment. `threads` and `timeout` were not observed on Render.

- **RENDER-START-CMD1** [filed 2026-12-12, Van-reported `outputs/render_trial1/van_reported_evidence.md`] — The start command of record on Render is `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`, as logged by Render in both deploys (no `--bind`). A `--bind 0.0.0.0:$PORT` variant was proposed in planning; it was not run in RENDER-TRIAL1 Phase 0 or on Render. Whether RENDER-PREP1's local gunicorn runs used a `--bind` argument is NOT CHECKED.

- **RENDER-SAVE-SIZE1** [filed 2026-12-12, MEASURED (one sample) Van-reported `outputs/render_trial1/van_reported_evidence.md`] — One live game near week 6 on Render: autosave = 6,510,702 bytes; slot1 = 6,508,808 bytes. One sample, one game, one timestamp. `SAVE-SIZE1` remains open for more samples at other weeks under observed real-engine state. — samples filed 2026-12-12, see SAVE-SIZE1 SAMPLES.

- **RENDER-IDENTITY1** [filed 2026-12-12, Van-reported `outputs/render_trial1/van_reported_evidence.md` + filed row RENDER-CENSUS1-DONE1] — On Render, with `LEGACY_CLAIM_TOKEN` not set, Van's saves landed under a random visitor id: `bridge_9cb8878f…_autosave.json` and `bridge_9cb8878f…_slot1.json` in `/var/data/saves`. RENDER-CENSUS1-DONE1 files identity as a `session['user_id']` cookie minted at `routes.py:228` (`uuid.uuid4`). INFERRED, not tested: a visitor who loses that cookie has no route back to those saves. What `LEGACY_CLAIM_TOKEN` changes when set is not measured.

- **RENDER-BUILD-COMMIT-OK1** [filed 2026-12-12, MEASURED `outputs/render_trial1_p0/q4_build_commit.txt` + Van-reported `outputs/render_trial1/van_reported_evidence.md`] — Render's injected `RENDER_GIT_COMMIT` env var reaches the one site that reads it (`cage_dynasty_web/wsgi_render.py:22`) and prints `[BUILD-COMMIT] c2ce9520bfdc12b1fc5d0df1ad168d526ba83877` at import time. The code path needs no `.git` folder and no `git` binary — confirmed by Phase 0 Q4 (0 subprocess calls in `wsgi_render.py`) and by the live print landing on Render's base image.

Not measured on Render this pass:
- Memory in use under 0.5 CPU / 512 MB.
- `new_game` time on 0.5 CPU.
- Behavior with two visitors at once (one worker, one request at a time per `RENDER-PREP1 gunicorn.conf.py`).
- Snapshot-restore and long-session behavior on the persistent disk.
- Equality between Render's app-startup line sequence and PA's 2026-12-12 18:40:24 block (rests on RENDER-PREP1 §G6 which was local gunicorn, not Render).

**FALSE AS WRITTEN / UNVERIFIED / SUPERSEDED rows from the 2026-12-12 RENDER-TRIAL1 filing** (one line each):

- **RENDER-TRIAL1 Phase 0 REPORT "~68 MB after 5 games held at wk 52" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/render_trial1_p0/REPORT.md` "This run cannot exercise" block says `MEM-GROWTH1 predicts ~68 MB after 5 games held at wk 52`. FALSE against the filed figures: the filed MEM-GROWTH1 figures give about 124 MB after 5 games held at wk 52 (24 MB at rest + ~20 MB per game × 5). The `~68 MB` figure is unsupported by any row in the current backlog.

- **RENDER-TRIAL1 Phase 0 Q6 "0 hits across the chain" SCOPE-CORRECTED** [filed 2026-12-12] — `outputs/render_trial1_p0/q6_import_side_effects.txt` and `REPORT.md` §Q6 say "0 module-scope CALL hits across the chain"; the AST scan ran across 11 listed files only (`wsgi_render.py`, `app.py`, `routes.py`, `game_bridge.py`, `core/persistence.py`, `simulation/__init__.py`, `systems/__init__.py`, `fight_engine.py`, `fight_integration.py`, `world_init.py`, `narrative/commentary.py`). The claim "no threads reached transitively" in the addendum was asserted, not measured — the scanner does not descend into called functions.

- **RENDER-TRIAL1 Phase 0 REPORT "create_app() at app.py:114 and :115" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/render_trial1_p0/REPORT.md` §Q5 cites `app.py:114 app = create_app()` while §Q6 cites `app.py:115 create_app(...)`. Raw AST scan (`q6_addendum.txt`) says line 115. The line number is 115.

- **Architect-chat "set GUNICORN_CMD_ARGS yourself in the dashboard" WITHDRAWN** [filed 2026-12-12] — carried-state suggestion from earlier architect chat; never done. The claim that a dashboard-set GUNICORN_CMD_ARGS overrides Render's injected value is UNVERIFIED.

- **RENDER-TRIAL1 queue row "`--bind 0.0.0.0:$PORT` NOT YET VERIFIED against Render's current web-service docs — fetch before writing the dashboard click-list" SUPERSEDED** [filed 2026-12-12] — SUPERSEDED by RENDER-START-CMD1: Render runs the no-`--bind` command and listens on 0.0.0.0:10000.

- **Three generated values pasted into the architect chat before service existed; SECRET_KEY regenerated before creation (Van-reported)** [filed 2026-12-12] — no values recorded in this doc. Flagged so the rule "no secret value written into a doc, report or commit message" is observed and future readers know the earlier chat values are stale.

Queue (nothing started):

- **RENDER-CUTOVER** [filed 2026-12-12, PARTLY RULED — PA end date open] — open questions for the PA→Render switch: whether to move PA saves across or start fresh on Render; whether to enable `LEGACY_CLAIM_TOKEN` on Render or leave identity as fresh-uuid; whether to remove `/api/git-pull` and its committed token (DEPLOY-WEBHOOK-TOKEN1) before cutover or after; PA switch-off date. **PA remains live at `8d54c9d` (deploy #18)** while Render runs at `c2ce952`. — RULED by Van 2026-12-12 (architect chat): start fresh on Render, no PA saves brought across; PA to be cancelled once the first Render code deploy is proven and `/api/git-pull` is removed. `LEGACY_CLAIM_TOKEN` stays unset for now. Render at `095c478` as of 2026-12-12 23:09 PST. — Render at `2a31ec9560e186c5db235435a5d190f28f9c144b` as of 2026-12-13 08:39:59 AM PST (RENDER-DEPLOY-2a31ec9 ACCEPTED). Architect-stated conditions for cancelling PA: (a) first Render code deploy proven — done at `095c478` (RENDER-DEPLOY-095c478 ACCEPTED, 2026-12-12); (b) `/api/git-pull` removed and deployed — done (GIT-PULL-REMOVE1 SHIPPED `0e1115a`, DEPLOYED to Render at `2a31ec9` 2026-12-13); (c) DEPLOY-DOCS-RENDER1 — open (Phase 0 this pass only, no edits). Not ruled. — 2026-12-13: (c) done by the DEPLOY-DOCS-RENDER1 docs commit; see PA-CANCEL-READY. — 2026-12-13 midday: PA web app disabled by Van and left disabled, not deleted, by his ruling; see PA-DISABLED.

- **FIN-PULSE1** [filed 2026-12-12, Van-reported from the game running on Render] — the in-game dashboard's Financial Pulse panel shows weekly cost `$125` and runway `312w`; balance fell from $50,000 to $39,050 across weeks 0-6 with no purchases Van made. Observation, cause unknown. Not started. — CLASSIFIED 2026-12-12, see FIN-PULSE1 RESULT.

- **COACH-ROLE-LABEL1** [filed 2026-12-12, Van-reported from the game running on Render] — coach role renders as `"Muay_thai_coach"`. Display string, cause unknown. Not started.

- **EVENT-LIST-GAP1** [filed 2026-12-12, Van-reported from the week-6 export] — week-6 export lists Cage Dynasty 61, 62, 64 — no 63. Cause unknown. Not started.

- **EXPORT-CAREER-PHASE1** [filed 2026-12-12, Van-reported from the week-0 and week-6 exports] — `career_phase` is `""` (empty string) for every fighter in both exports. Cause unknown. Not started.

**Added 2026-12-12 (evening) from RENDER-CENSUS1 / CENSUS2 / PREP1 / PREP1b** (one line each):

- **RENDER-CENSUS1-DONE1** [filed 2026-12-12, MEASURED outputs/render_census1/REPORT.md + outputs/render_prep1/g0b/raw.txt] — saves path and helper (see RENDER-PREP1 for the helper site; before PREP1 the path was constructed at three sites `cage_dynasty_web/app.py:99`, `game_bridge.py:2809`, `core/persistence.py:9` — all `cage_dynasty_web/saves/`). No accounts system; identity is a `session['user_id']` cookie minted at `routes.py:228` (`uuid.uuid4`). Root `/home/vandopegaming/cage_dynasty/fight_engine.py` is a ghost — 11 appended constants vs git, not imported in the running interpreter (IMPORT-PATH-PROOF on every deploy filing resolves to `cage_dynasty_web/fight_engine.py`; PA sha `fdc32c7d…` vs git `33944b5e…`). PA live wsgi vs repo `cage_dynasty_web/wsgi.py` — whitespace-only diff, no semantic drift (`outputs/render_census1/b2_diff.txt`). Env reads = `SECRET_KEY`, `LEGACY_CLAIM_TOKEN`, `FLASK_DEBUG` (`outputs/render_census1/d3_host_paths.txt`). Hardcoded host paths = four in wsgi.py + `PA_REPO_DIR` at `cage_dynasty_web/routes.py:4102` (the `/api/git-pull` webhook; DEPLOY-WEBHOOK-TOKEN1 below).

- **PA-WORKER-SHAPE1** [filed 2026-12-12, MEASURED outputs/render_census2/pa_server.log] — PA runs **one** uWSGI worker (`spawned uWSGI worker 1 (pid: 2, cores: 1)` at `:404`, `:508`, `:814`, `:1131`). PA stops the worker after ~93,600 s idle (~26 h) — `workers have been inactive for more than 93600 seconds` fires at `:1` (2026-12-02 04:02:10) and `:1034` (2026-12-12 06:57:46). What restarts the worker after an idle stop is NOT MEASURED. The start at `:1131` (2026-12-12 18:40:24) coincides with the deploy #18 reload. Matches `cage_dynasty_web/gunicorn.conf.py` (workers=1).

- **SECRET-KEY-FALLBACK-LIVE1** [filed 2026-12-12, MEASURED outputs/render_census2/q1_warning_count.txt + pa_server.log] — PA runs the committed fallback value in `cage_dynasty_web/app.py` for `SECRET_KEY`. The `⚠️ SECURITY WARNING` + `SECRET_KEY env var is unset — falling back to the public` banner (fallback value quoted from `cage_dynasty_web/app.py:90`, not reproduced in this row) fires at every module-load — four fires visible in server.log at `2026-12-08 04:44:46` (:397-400), `2026-12-08 06:17:12` (:501-504), `2026-12-11 04:30:57` (:807-810), `2026-12-12 18:40:24` (:1124-1127). Session cookies are signed by a key committed in the repo and are forgeable by anyone reading `cage_dynasty_web/app.py:90`. CLAUDE.md "Current deployment state" block updated FALSE AS WRITTEN this pass. `LEGACY_CLAIM_TOKEN` state NOT MEASURED. Not written into this doc: any secret value.

- **DEPLOY-WEBHOOK-TOKEN1** [filed 2026-12-12, READ cage_dynasty_web/routes.py:4096-4126] — `/api/git-pull` runs `git pull` on the PA server when called with `?token=<value>` matching the string at `routes.py:4101` (token committed in the file; not written in this row). The repo is private (per Van), so the token is not world-readable today; the route is live and callable by anyone who has the source. Remove the route at cutover to Render (INFERRED, not re-verified this pass: Render auto-deploys on push when auto-deploy is enabled for the service, which makes the webhook dead weight there). Not started. — 2026-12-13: route removed in `0e1115af9dcf1f0f5bcb68f9d2555f7eac6843c7` (one commit introducing the literal, `4330e3a`; `git log --all -S"$TOK" --oneline | wc -l = 1` per `outputs/git_pull_remove1/gates.txt` G0f). Also present in the gitignored `deploy.sh` (count 1 per `outputs/git_pull_remove1_phase0/b6_token_census.txt`). The "Render auto-deploys on push" reason above is a conditional whose condition does not hold on this service (Auto-Deploy Off, `CLAUDE.md:664`); the route was removed under Van's RENDER-CUTOVER ruling of 2026-12-12 (`claude/backlog.md` RENDER-CUTOVER row): "start fresh on Render, no PA saves brought across; PA to be cancelled once the first Render code deploy is proven and `/api/git-pull` is removed. `LEGACY_CLAIM_TOKEN` stays unset for now." History rewrite: OPEN with Van; architect recommends no rewrite; NOT RULED. — 2026-12-13: no rewrite; see DEPLOY-DOCS-RENDER1 DONE, item (4).

- **RESTART-DROPS-GAME1** [filed 2026-12-12, READ cage_dynasty_web/app.py:106 + routes.py:234-240 + game_bridge.py:3621-3624] — nothing auto-loads a game at app start. `app.game_bridges = {}` at module-load; `get_bridge()` lazy-creates a fresh empty `GameBridge()` per `session['user_id']` on first request after restart; `require_game_started` (at `routes.py:291-298`) redirects to `/new-game`. Autosave fires inside `_advance_week_impl` every 5 game-weeks via `autosave_if_due(week)` at `game_bridge.py:3621-3624` (writes the `"autosave"` slot). Auto-resume (bridge auto-loads a user's most-recent autosave on first-request-after-restart) proposed, **NOT RULED**.

- **SAVE-NOT-ATOMIC1** [filed 2026-12-12, READ cage_dynasty_web/game_bridge.py:3067-3071] — `web_save` writes via plain `with open(path, 'w') as f: json.dump(bridge_data, f, indent=2, default=str)` — no tempfile + rename, no fsync. A restart or crash during an autosave can leave a truncated / half-written JSON at the slot path. Per-bridge `threading.RLock` serialises writes from one bridge; it does not coordinate across processes. Fix proposal (write-tmp then `os.replace`) not scheduled.

- **MEM-GROWTH1** [filed 2026-12-12, MEASURED outputs/render_prep1b/mem_b_full.txt — v3] — one process, 5 games built via the real-engine wizard path (each `new_game` 13-18 s). File order quoted from `outputs/render_prep1b/mem_b_full.txt`: **line 57** `after bridge+gamestart imports: 24.2 MB` (import baseline); then five builds **lines 272, 484, 700, 902, 1118** `after new_game #1..#5: 33.8 / 38.9 / 43.7 / 50.9 / 56.2 MB`; then five 52-week advances IN TURN (one game at a time) **lines 7686, 14045, 20431, 26808, 33489** `after game #1..#5 +52 weeks: 76.3 / 90.4 / 100.2 / 112.2 / 123.9 MB`. Five week-0 steps (per-added-game delta): +9.6, +5.1, +4.8, +7.2, +5.3 MB — mean **6.4 MB/game at week 0**. Five growth steps (first = 76.3 − 56.2 week-0 total = +20.1 MB; then +14.1, +9.8, +12.0, +11.7 MB) — mean **13.5 MB** per 52-week advance step. Total per game at week 52 = (123.9 − 24.2) / 5 = **19.9 MB/game**. Bridges never evicted from `app.game_bridges` — RENDER-CENSUS2 Q6, grep for `del` / `.pop` / `.clear` on the dict returned zero hits (`outputs/render_census2/q6_bridges_refs.txt`). Not measured past wk 52.

- **NEWGAME-TIME1** [filed 2026-12-12, MEASURED outputs/render_prep1/g0c + outputs/render_prep1b/mem_b_full.txt] — `GameBridge.new_game` end-to-end 12-18 s under the real engine (median 12.1 s across 5 runs in `gate0d_timing.py`, 11.5-11.9 s under bare-call Way 2, 11.7-18.3 s under Way 1; `mem_b` observed 13.1 / 15.8 / 18.0 / 14.3 / 15.3 s on seeds 20261114-20261118). One gunicorn worker serves one HTTP request at a time (`workers=1`, `threads=1` in `cage_dynasty_web/gunicorn.conf.py`), so a `new_game` call blocks the worker for the duration. Engine evidence: mem_b_full.txt and the five Way 2 stdout captures are REAL ENGINE; the Way 1 and gate0d_timing.py logs are NO EVIDENCE (output discarded), so their timings are corroborating only.

- **SAVE-SIZE1** [filed 2026-12-12, UNVERIFIED — engine not observed; fallback engine INFERRED from shared sys.path order; harness outputs/render_census2/q5_save_sizes.py] — reported numbers: wk 0 save = 5,561,326 bytes raw / 395,868 bytes gzip level 6 (14.05× ratio); wk 20 save = 9,027,159 bytes raw / 674,251 bytes gzip (13.39×); Δ raw +62.3%. **UNVERIFIED**: `q5_save_sizes.py:6-8` is `sys.path.insert(0, cage_dynasty_web); sys.path.insert(0, systems); sys.path.insert(0, narrative)` — byte-identical to the sys.path shape Q3 used (`q3_rss_probe.py:22-24`), which MEMORY-a (RENDER-PREP1b) proved voids pre-gen onto `simulate_fight_simple` by making `simulation.fight_integration` unresolvable. INFERRED (not observed): Q5 ran on the same fallback. The Q5 output `q5_size_output.txt` was `tail -30`-truncated so the engine-loaded startup lines are not captured (STEP 0 v4: FULL=0, warn=0 — NO EVIDENCE). The row does not stand under `claude/cc-operating-rules.md` definition-of-done fallback bullet ("Every harness must print and save the `FULL fight engine loaded` line; a log without that line and without a warning is NO EVIDENCE"). Re-run and re-measurement owed before any sizing claim depends on this row. — samples filed 2026-12-12, see SAVE-SIZE1 SAMPLES.

- **WRONG-PATH-ORDER-FALLBACK1** [filed 2026-12-12, MEASURED outputs/render_prep1b/mem_a_full.txt lines 3-13 and 50] — a harness that sets up `sys.path` with the wrong insert order (cage_dynasty_web first, systems second, narrative third — final head `[narrative, systems, cage_dynasty_web, …]`) silently gets `FULL_ENGINE_AVAILABLE=False` (line 11 `🚨 world_init: FULL_ENGINE_AVAILABLE=False — ModuleNotFoundError: No module named 'simulation.fight_integration'`) + the full SIMULATION-SHIM banner (lines 3-13) + `⚠️ styles not available: cannot import name 'ai_gameplan_for_style' from 'styles' (/Users/vandope/Desktop/Games/cage_dynasty/systems/styles.py)` (line 50) — pre-gen then runs the 74%-capped `simulate_fight_simple` instead of the real engine. `new_game` still returns `True` and builds a ~280-fighter world in 0.4 s (281 in `outputs/render_prep1b/mem_a_output.txt`; 278 observed on a second run captured in `mem_a_full.txt` — INFERRED cause: the Q3 probe does not fully seed world-gen RNG; not independently measured), which the probe reports as "success". Only the stderr banner names the failure. `cc-operating-rules.md` definition-of-done updated this pass to fail-close on this pattern.

- **STEP 0 AUDIT 2026-12-12 (v4)** [filed 2026-12-12, outputs/docs_dec12b_fix4/audit_table_v4.md] — Per-file audit. Verdict: FALLBACK if any warning; else REAL ENGINE if `FULL fight engine loaded` is present; else NO EVIDENCE. The shimmed line is not used: it appears in a FALLBACK run (`outputs/belt_history/gate0_run_stdout.txt:2`). CONTROL: no FALLBACK session carries the FULL line (three whole files; `outputs/render_prep1/g3/error.log` holds two gunicorn sessions, FULL=0 in the failed boot at lines 1-58 and FULL=1 in the successful boot from line 59).
  Pinned arms: 12 per-file REAL ENGINE (FULL=1, warn=0 each) — four dirs × three arms (`ai40.run.log`, `neg.log`, `offer.log` under `outputs/one_ruler_build3/g6_arms/`, `outputs/render_prep1/g0a/arms/`, `outputs/render_prep1/g1/arms/`, `outputs/render_prep1b/g8/arms/`).
  ONE-RULER1 G1 seeds: five per-file REAL ENGINE (FULL=1, warn=0) for `g1_seed_20261114.log` through `g1_seed_20261118.log`.
  **ONE-RULER1 G2 — now REAL ENGINE (re-run this pass)**: executed `outputs/one_ruler_build/g2_player_trajectory.py` twice (`VARIANT=real CAD_REPO=.`, 30 s; `VARIANT=base CAD_REPO=/private/tmp/cd-exp-one_ruler2`, 30 s). Both runs wrote stdout + stderr via the harness's inside-process redirect to `outputs/one_ruler_build/g2_{variant}.log` (FULL at :18 each, warn=0 each) and outer stdout + stderr to `outputs/docs_dec12b_fix2/g2_rerun_{variant}.{out,err}` (each 200-byte summary line, empty stderr). Compared the fresh JSONs to the saved `outputs/one_ruler_build3/g2_base.json` + `g2_real.json`: **byte-identical** (sha256 `503a5f62…` for base, `8268f8bb…` for real; no `diff` output on either pair). Trajectory wk 0→wk 40 = 52→58 on both variants; fixed-pair winner `11293bfd` method `TKO` on both.
  MEM-GROWTH1 source `outputs/render_prep1b/mem_b_full.txt` = **REAL ENGINE** (FULL=1 at line 36, warn=0). The FULL line appears once, before the first `new_game`; this shows the real engine loaded at process start, not that every fight used it.
  NEWGAME-TIME1 sources under `outputs/render_prep1/g0c/`: the five Way 2 stdout captures `_way2_stdout_run1.txt` through `_way2_stdout_run5.txt` are REAL ENGINE (FULL=1, warn=0 each). The four wrapper logs `way1_dev_null.log`, `way2_stdout.log`, `way3_harness.err`, `way3_harness.out` are NO EVIDENCE — the FULL line is absent from all four (FULL=0 in the table; two of them carry only the shimmed line). NEWGAME-TIME1's real-engine timings are the five Way 2 captures and `mem_b_full.txt`.
  Other named runs — one row per file:
  — `outputs/one_ruler4/` 13 .log files: all REAL ENGINE (5 BASE seeds + 5 B seeds + a_collect + b_probe_collect + d_collect; FULL=1, warn=0 each).
  — `outputs/pace1/` 17 files: **REAL ENGINE** for the 13 .log files (BASE/P5/P7/P9 × seeds 20261114/15/16 = 12, plus `step4_ovr_sensitivity.log`; FULL=1, warn=0 each); **NO EVIDENCE** for the three .txt files `00_housekeeping.txt`, `10_reconcile.txt`, `table_summary.txt` (FULL=0, warn=0 on each), and for `outputs/pace1/error.log` (FULL=0, warn=0 — a stale PA error.log from 2026-06-21 copied into the dir; not a pace1 run). The three .txt files are hand-composed reconciliation docs (header line of `10_reconcile.txt`: `## 10_reconcile — PACE1 report vs measured data`; header of `table_summary.txt`: `## PACE1 one table — per arm, median across 3 seeds ...`; `00_housekeeping.txt` is a session header). **No script found in the repository writes these three files** — `grep -rln "pace1/10_reconcile\|pace1/table_summary\|pace1/00_housekeeping"` returned only citations in docs; `outputs/pace1/*.py` (apply_patch.py, probe.py, step4_ovr_sensitivity.py) do not reference these filenames. INFERRED (not measured this pass): the numbers in PACE1-citing rows (PLAYER-GROWTH-PACE1 at `10_reconcile.txt:89,91,329-331,344-346` + `table_summary.txt:7,15,26,67,75,86,127,135,146,187,195,206`; COACH-QUIT-BROKE1 at `10_reconcile.txt:190-192,299,306,318-320`; PACE1 REPORT.md P7/P9 FALSE at `:4-36`; "rest weeks 0" FALSE at `:329-331`; "coach kept 156 weeks" FALSE at `:318-320`; Architect-to-Van FALSE at `table_summary.txt:7,67,127,187`) were transcribed by hand from the 12 real-engine per-seed .log runs into these three .txt files; the .txt files themselves carry no engine-loaded marker, so the transcription is INFERRED, not verified line-for-line this pass.
  — `outputs/measure3/` 4 files: 3 .log files REAL ENGINE (`collect_a_normal.log`, `collect_a_zeroed.log`, `collect_b.log`); 1 file NO EVIDENCE — `outputs/measure3/00_commit_6f8e317.txt` (commit-stamp file, not cited by any current backlog row).
  — `outputs/rating_census1/` 4 files: 3 .log files REAL ENGINE (`collect_20261114..20261116.log`); 1 file NO EVIDENCE — `outputs/rating_census1/style_quotes.txt` (reference-quote file, not cited by any current backlog row).
  — `outputs/render_census2/q5_size_output.txt` NO EVIDENCE (FULL=0, warn=0 — the file was `tail -30`-captured so startup lines are absent; SAVE-SIZE1 row above tagged UNVERIFIED). SAVE-SIZE1 is the row that cites this file.
  — `outputs/one_ruler_build/step0_b_vs_base.log` NO EVIDENCE (380 bytes, summary-only 5-line control; no engine-start capture). Not cited by any finding row.
  FALLBACK-TAGGED FILES (one-row-per-file): (1) `outputs/render_census2/q3_rss_output.txt` — Q3 probe, filed FALSE AS WRITTEN; (2) `outputs/render_prep1/g3/error.log` lines 1-58 — first failed gunicorn boot documented in RENDER-PREP1 §G3 (the lines 59-end session in the same file is REAL ENGINE and is reported as its own row in audit_table_v4.md); (3) `outputs/render_prep1b/mem_a_full.txt` — deliberate Q3-reproduction for MEMORY-a (same FALSE AS WRITTEN docket).
  `outputs/archive4/` NOT RUNS: all 4 hit files are docs (`census_2026-09-22.txt`, `census3_2026-10-17.txt`, `diff1.txt`, `diff2.txt`) containing the warning characters as literal text inside CLAUDE.md heading maps / git diffs of CLAUDE.md; not harness output. Not cited by any finding row.
  `outputs/belt_history/` RUN HISTORY: `gate0_run_stdout.txt` (2026-09-18) = FALLBACK — that failure IS the HARNESS-ENV1 docket (see HARNESS-ENV1 row in this file); the follow-up `gate0_run_v2_stdout.txt` + `gate0_run_v2_full.txt` (same day, after the sys.path-prepend workaround) = REAL ENGINE (FULL=1, warn=0 each). The BELT-HISTORY Gate 0 filing (the `claude/belt_history_gate0_2026-09-18.md` pointer line in CLAUDE.md archive) rests on v2, not v1.
  **No pinned arm or ONE-RULER gate (including G2 re-run) is FALLBACK.** G2 re-run matched the saved rows byte-identical, so G2 is now REAL ENGINE, not NO EVIDENCE.

Queue (nothing started):

- **RENDER-TRIAL1** [filed 2026-12-12, queued] — trial deploy of RENDER-PREP1 commit `eee65e7` to Render beside the live PA app, to answer the four questions `outputs/render_prep1/REPORT.md` section "Not exercised" (Render itself, `[BUILD-COMMIT] unknown` fallback path, multi-worker race behavior, deploy-procedure step-8 equivalent). Needs: Render account + service created with **auto-deploy OFF** (so a push to `main` does not change the commit the Render service is serving mid-trial), env vars set (`SECRET_KEY` + `LEGACY_CLAIM_TOKEN`), start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application --bind 0.0.0.0:$PORT` (**`--bind 0.0.0.0:$PORT` NOT YET VERIFIED against Render's current web-service docs — fetch before writing the dashboard click-list**), decision on where saves live (`SAVES_DIR` to a persistent disk vs ephemeral — RENDER-CENSUS1 §Decisions-for-Van #1). Not started. — RUN 2026-12-12, see RENDER-TRIAL1 PASS above. Of the four questions: Render itself ANSWERED. `[BUILD-COMMIT] unknown` fallback path, multi-worker race behavior (the trial ran one worker) and the deploy-procedure step-8 equivalent were NOT ASSESSED.

**FALSE AS WRITTEN rows from the 2026-12-12 (evening) filings** (one line each):

- **RENDER-CENSUS2 Q5 "save size measurements stand" UNVERIFIED** [filed 2026-12-12, re-audited v4] — SAVE-SIZE1 above previously asserted "Measurement stands" on the premise that Q5's harness scan showed 0 fallback-warning hits. Re-audited: `q5_save_sizes.py:6-8` uses the same voiding sys.path order as Q3, and `q5_size_output.txt` was `tail -30`-truncated so the startup lines never landed in the saved file (STEP 0 v4: FULL=0, warn=0 — NO EVIDENCE for which engine ran). Under `claude/cc-operating-rules.md` definition-of-done fallback bullet as amended ("Every harness must print and save the `✅ world_init: FULL fight engine loaded` line; a log without that line and without a warning is NO EVIDENCE, even if the shimmed line is present"), Q5's save sizes do not stand. Re-run owed.

- **RENDER-CENSUS2 Q3 "~0.5 s new game, ~5 MB per game" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/render_census2/REPORT.md` §Q3 reported 0.4-s new_game and ~5 MB per concurrent bridge; MEASURED FALSE at `outputs/render_prep1b/mem_a_full.txt` — the Q3 probe's `sys.path.insert(0, …)` order left `simulation.fight_integration` unresolvable, so pre-gen fell back to the 74%-capped `simulate_fight_simple` (near-random champs). Real new_game is 12-18 s (NEWGAME-TIME1); per-game memory on the real engine is ~6 MB/game at wk 0 and ~20 MB/game at wk 52 (MEM-GROWTH1). Benchmarks derived from Q3 are off on the time axis by 24-36×.

- **RENDER-CENSUS1 "worker count UNKNOWN (via API)" SUPERSEDED** [filed 2026-12-12] — `outputs/render_census1/REPORT.md` §C3 said worker count was not reported by the PA webapps API and left it UNKNOWN; superseded by PA-WORKER-SHAPE1 (server.log carries `spawned uWSGI worker 1` and the `93600 s inactive` message; the shape is 1 worker, verified).

- **RENDER-CENSUS1 "Render default is multiple workers" UNVERIFIED** [filed 2026-12-12] — `outputs/render_census1/REPORT.md` §C2 asserted "Render's default is multiple workers under gunicorn" as a given; the claim was not fetched from Render docs this pass. Render's actual default depends on the service plan; our gunicorn.conf.py pins `workers=1` so the question is moot for the trial deploy, but the sentence as written is UNVERIFIED and should be scrubbed if that section is reused.

- **RENDER-CENSUS1 A1 "atomic-write" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/render_census1/REPORT.md` §A1 row for `game_bridge.py:3069` described the save as an "atomic-write of the bridge dict"; the SAME report's §C2 three rows down quotes `with open(path, 'w') as f: json.dump(...)` and names the lack-of-rename explicitly. No `os.replace` / tempfile exists. See SAVE-NOT-ATOMIC1.

- **RENDER-PREP1 G0c "0.5 s UNEXPLAINED" EXPLAINED** [filed 2026-12-12] — `outputs/render_prep1/REPORT.md` §G0c marked the prompt's "0.5 s vs 16-28 s" framing UNEXPLAINED. RENDER-PREP1b MEMORY-a identified the cause — the "~0.5 s" figure was the fallback-path new_game measured by RENDER-CENSUS2 Q3 under WRONG-PATH-ORDER-FALLBACK1. The real-engine new_game is 12-18 s (NEWGAME-TIME1); the "0.5 s" number never applied to a production configuration.

- **Architect-seat estimate "8 to 15 MB per game" SUPERSEDED** [filed 2026-12-12] — carried-state estimate from architect notes pre-RENDER-PREP1b; superseded by MEM-GROWTH1's direct measurement (6.4 MB mean at wk 0; 19.9 MB mean at wk 52; both via `ps -o rss= -p <pid>` sampled inside the process).

**Added 2026-12-12 from ONE-RULER-BUILD / BUILD2 / BUILD3 + ONE-RULER2-4 + MEASURE3** (seed 20261114 unless noted, PYTHONHASHSEED=0, uuid.uuid4 patched; one line each):

- **AGING-AGE1 addendum (BUILD3 A.3)** [filed 2026-12-12, READ + INFERRED] — player fighter is ALSO skipped by `_advance_aging_week`: `game_bridge.py:11323` iterates `self._game_state.fighters.items()` which includes the player, but `:11327` reads `age = getattr(fighter, 'age', 25)` on the FighterRecord — the player's age lives in `_fighter_data[fid]['age']` (written by `_create_player_fighter` at `game_bridge.py:2669`), not on the record, so player age defaults to 25 and `if age < 33: continue` trips. INFERRED companion (outputs/one_ruler_build2/a2_finding.md): even if aging fired, `_advance_aging_week:11352` writes `setattr(fighter, attr, max(1, int(current + delta)))` to the record only; `_make_fighter_attrs` (defined at `game_bridge.py:17402`, `_a(attr, offset)` reads `_fighter_data` at `:17420` before falling through to the record attr) reads `_fighter_data` first — the engine would see pre-aging values. Also UNCHARACTERISED: `game_bridge.py:9014` `_fighter_age = getattr(fighter, 'age', 25) or 25` in a training path reads the same stale 25 default.

- **STYLE-MATCHUPS-NOT-LIVE-AI1** [filed 2026-12-12, MEASURED — outputs/measure3/REPORT.md §A] — `STYLE_MATCHUPS` at `cage_dynasty_web/styles.py:210` and `get_style_matchup_modifier` at `:392` are consumed in exactly one path: `game_bridge.py:17709` inside `_assemble_prefight` when its caller passes `compute_style_mod=True`. PLAYER-fight caller at `game_bridge.py:18268` passes True; AI-card-sim caller at `game_bridge.py:14004` leaves the default False. Monkeypatch probe (outputs/measure3/data_a_normal.json vs data_a_zeroed.json): 40-week AI-only seed 20261114 with all 121 table cells zeroed produces a BYTE-IDENTICAL 303-fight sequence to the unzeroed table (positive control: 0.04 → 0.0 verified in-process).

- **PLAYER-STYLE-FLIP-DISAGREE1** [filed 2026-12-12, MEASURED one forced flip; removal NOT RULED] — the post-sim winner-flip at `cage_dynasty_web/game_bridge.py:18357-18360` (`if style_mod != 0.0 and abs(style_mod) >= 0.02: flip_chance = abs(style_mod) * 0.4; if _rnd2.random() < flip_chance: raw_winner_f1 = …`) rewrites `winner_id/loser_id/winner_num/winner/loser` in the recorded fight but does NOT touch `method` or the engine's narration. Harness `outputs/one_ruler2/ride_r2_v2.py` with forced `random = 0.0` and `style_mod = 0.05`: engine winner = Caleb Rivera (TKO); record winner after flip = Lewis Hardy; narration last 5 lines include "Lewis Hardy IS HURT! Caleb Rivera SMELLS BLOOD!" → "THE KILL SHOT! It's ALL OVER!" (outputs/one_ruler2/REPORT.md:281-289). Removal proposed; not ruled.

- **JUDGES-DOMINANCE-FROM-OVR1** [filed 2026-12-12, READ — outputs/one_ruler3/p2_quotes.txt] — in `cage_dynasty_web/game_bridge.py:5425-5426` (inside `_simulate_fight`, player path, DEC only), the scorecard dominance input is computed as `winner_rating = winner.overall_rating; loser_rating = loser.overall_rating; dominance = calculate_dominance_from_fight(winner_rating, loser_rating)`. The scorecard narrative is a function of the rating gap, not of what happened in the fight. Fires for `method == "DEC"` only; non-DEC and AI-card-sim paths are not affected.

- **AI-CAMP-CHURN-UNEXPLAINED1** [filed 2026-12-12, MEASURED outputs/measure3/REPORT.md §B] — AI-only 120 weeks seed 20261114: 342 `camp→None` transitions, 268 `None→camp (signed)` transitions, 17 `camp→camp (switch)` transitions. The release-side log emits a `📋 [AI CONTRACT] <name> contract expired at <camp> — free agent` line 38 times (out of 342); the other ~304 releases do not print this banner. Printing branch is at `cage_dynasty_web/game_bridge.py:14270`. Release path(s) that produce the 304 silent releases not identified.

- **NO-LIVE-DOUBLE-BOOK-GUARD1** [filed 2026-12-12, MEASURED outputs/measure3/REPORT.md §D] — `tests/test_world.py:621 test_cannot_double_book` protects `simulation/world.py:988-990`'s `WorldSimulation.book_fight`, but `grep -rn "WorldSimulation\|from simulation.world import" cage_dynasty_web/` returns zero matches — the web app never imports that class. `cage_dynasty_web/booking_ledger.py` has no double-book check (grep for `already|conflict|duplicate|assert|raise|invariant|Double|Two.*booking|is_booked|has_booking` → 0 matches). Note: empirically 0 fighters hold >1 booking across the three stores on any of the three BASE arms × 40 weeks (outputs/one_ruler3/R1 tables). Caveat: the offer and neg arm R1 probes drove `advance_week` only — the arm's player-action step (accept-offer / respond-to-negotiation) was NOT simulated inside the probe — so player-path double-booking is not covered by R1.

- **SETUP-PAGE-REVEALS-POTENTIAL-3-WAYS1** [filed 2026-12-12, MEASURED outputs/measure3/setup_fighter.html — re-grepped case-insensitively 2026-12-12] — the fighter-setup screen shows the potential of a prospect via (1) a **tier banner in ALL CAPS** inline on each card (e.g. "AVERAGE PROSPECT" at saved-page lines 430 + 569; "HIGH POTENTIAL" at 839/970/1232/1363/1502; "GENERATIONAL PROSPECT" at 1101; "SOLID POTENTIAL" at 700); (2) a **letter grade** (A+/A/B+/B-/C+/etc.) at `cage_dynasty_web/templates/setup_fighter.html:137` and `:182` via `{{ dg }}`, populated from the route's `display_grade = _ceiling_to_display_grade(p.potential_ceiling)` (helper defined `cage_dynasty_web/routes.py:327`, called at `:490`); (3) a **bar whose width equals `prospect.potential`%** at `setup_fighter.html:194` (`width:{{ prospect.potential }}%;`).

- **RATING-READER-CENSUS1** [filed 2026-12-12, MEASURED outputs/one_ruler3/p3_reads.json + p3_classified.md] — overall_rating read census: new_game + 5 advance_weeks on seed 20261114 registers 1,927 reads across 26 unique `(file, line)` sites (line numbers from the census; pre-6f6c510 world). Top sites by count: `_build_card_for_week:16752` (312), `game_state.py:164 to_dict` (296), `_advance_ai_fighter_training:12100` (292, sample log week%4==0), `_score_fighter_for_camp:19150` (215), `_build_card_for_week:16752` phase=new_game (136), `game_state.py:1091 get_free_agents` sort lambda (129), `_convert_real_fighter:7502` (82), `_top_up_pipeline:17203-17204` (72+72), `_build_card_for_week_planned:17092` (54). Mechanism of the pre-build fight-sequence drift (ONE-RULER4 §B): `get_free_agents` at `game_state.py:1091` returns `sorted(agents, key=lambda x: x.overall_rating, reverse=True)`; `_process_ai_free_agent_bidding` at the post-build line `game_bridge.py:21080` calls that, then `_rnd.shuffle(free_agents)` at `:21084` (Fisher-Yates, N-1 RNG draws; output permutation depends on input order), then iterates with `_ai_bid_for_free_agent(fa.fighter_id, fa)` at `:21091` which consumes variable per-FA RNG via `random.random()` gate + `_score_fighter_for_camp`'s `random.uniform(-3, 3)`. Different stored OVR → different sort → different post-shuffle order → shifted RNG cursor. Engine itself still reads no OVR (grep `cage_dynasty_web/fight_engine.py` + `fight_integration.py` → 0 hits).

- **STAT-FALLBACK-DEAD1** [filed 2026-12-12, MEASURED outputs/one_ruler4/REPORT.md §A + a_data.json] — `_make_fighter_attrs` at `cage_dynasty_web/game_bridge.py:17402-17478` (post-6f6c510 lines) reads `ovr = getattr(fighter, 'overall_rating', 65)` at `:17417` and uses it only as a fallback inside `_a(attr, offset)` at `:17419-17420` when neither `_fighter_data[attr]` nor the record attr is present. 40 weeks AI-only seed 20261114: 303 fights × 2 fighters × 19 stats, **0 fallbacks fire** (0 "fights with at least one fallback"; `_fighter_data` is complete for every AI). Positive control forced-missing `strength` registered the counter (delta = 1).

- **STORE-AGREEMENT1** [filed 2026-12-12, MEASURED outputs/one_ruler_build3/a2_data.json + REPORT.md §A.2] — at wk 0 and wk 40 (seed 20261114), for every AI × 19 stats = 5,605 pairs, the value `_compute_ovr` reads via `_read_stat` agrees byte-identically with the value `_make_fighter_attrs` hands the engine. The two readers prefer different stores (`_read_stat` record-first, `_make_fighter_attrs` `_fighter_data`-first), but FighterRecord doesn't declare the 19 stats as fields, so both fall through to `_fighter_data`. Positive control: `fighter.strength = 99` + `_fighter_data['strength'] = 20` → the two readers see 99.0 and 20 respectively → census flags mismatch = True.

- **B-VS-BASE-NO-SHIFT-5SEEDS1** [filed 2026-12-12, MEASURED outputs/one_ruler4/REPORT.md §C, 5 seeds × 40 wk AI-only, TREND] — seeds 20261114-20261118, BASE pooled vs B pooled: 8 of 10 measures put B's per-seed average inside BASE's per-seed min-max range (fights, DEC, SUB, TKO, Draw, title_changes, no_camp_wk40, signings_log). Two outside: pooled `KO` (B 12 vs BASE 7; one B seed at 6 dominates) and pooled own-ruler `higher_share` (B 77.1% vs BASE 78.0-79.8%). Filed as "no shift detectable at five seeds," NOT as "no shift" — a larger n could change the picture.

Queue (nothing started):

- **AGING1** [filed 2026-12-12, queued] — the fix job for AGING-AGE1; next engine job. Must also settle which store aging writes to, and carry its own before/after decline measurement. Two fix options NOT RULED: (a) put `age` on `FighterRecord` as a dataclass field + mirror from `_fighter_data['age']` at world-gen; (b) make `_advance_aging_week` read `_fighter_data[fid]['age']` with the dict as source of truth. Downstream: once aging fires, add the aging recompute hook ONE-RULER-BUILD2 drafted (dropped at BUILD3 because aging never ran).

- **RENDER-CENSUS1** [filed 2026-12-12, queued] — read-only census before moving hosting from PythonAnywhere to Render. Questions, all UNMEASURED: where saves are written and whether they survive a Render deploy; the two known PythonAnywhere-only drifts (live fight_engine.py carries hand-appended constants not in git — deploy #17 proof recorded PA root fight_engine.py sha fdc32c7d vs git 33944b5e; live wsgi file hand-edited vs repo wsgi.py); worker count vs in-memory game state on each host; auto-deploy setting; a deploy-proof method for Render. Not started.

- **DESIGN-DOC-HANDOFF1** [filed 2026-12-12, queued] — move the nine project-only design docs (dated 2026-12-10 and 2026-12-11; location to be enumerated in the handoff) into `claude/` by verified handoff (file-by-file sha256 + byte-count match). Not started.

- **RECORD-BOOK-ROWS1** [filed 2026-12-12, Van, deploy #18 browser check] — Record Book: "Most Title Reigns" and "Most Defenses" render as plain numbered lists without the row dividers, record/division sub-line and coloured stat that every other box uses. Display-only. Not started.

- **WORLDGEN-RANK-VS-RATING1** [filed 2026-12-12, LEAD, one live world at week 0, read from ladder pages, not harness-measured] — rank and OVR disagree widely at world gen (Flyweight champion 74 with #1 at 85 and #8 at 83; Bantamweight #3 at 51 with an unranked 77; Welterweight #9 at 43). For build step 2 scoping.

- **WORLDGEN-HISTORY-DEPTH1** [filed 2026-12-12, LEAD, same world] — Strawweight fighters hold 5 of 5 "Most Fights" (10 each) and 4 of 5 "Most Wins" at week 0; other divisions' records are mostly 4-8 fights. For build step 2 scoping.

**FALSE AS WRITTEN rows from the 2026-12-12 filings** (one line each):

- **ONE-RULER4 REPORT.md "`[AI SIGNING]` log lines count flag-flips on amateur tournament champions" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/one_ruler4/REPORT.md:173` claims the `[AI SIGNING]` lines are amateur flag-flips. MEASURED FALSE in `outputs/one_ruler_build3/d_data.json` + `outputs/one_ruler_build3/REPORT.md §D`: on seed 20261114 40-week AI-only, `[AI SIGNING]` log line count = 68, `_ai_bid_for_free_agent` SIGNED outcomes = 68 (fighter was in `_game_state.free_agents` before, carries a `camp_id` after); amateur `turned_pro` flag-flips = 54 (separate counter). 68 counts real pro free-agent signings, not amateur flips.

- **Architect-seat framing "the signings column counts the wrong thing" FALSE AS WRITTEN** [filed 2026-12-12] — same error as the row above, restated as if confirming the error. Measurement in `outputs/one_ruler_build3/REPORT.md §D` shows 68 = real pro FA signings.

- **ONE-RULER-BUILD REPORT.md G5 "world_init +2,182 ms" (at :145) and "~7 ms per call" (at :147) FALSE AS WRITTEN** [filed 2026-12-12] — the `~7 ms per call` figure was divided from the `+2,182 ms` same-system delta. MEASURED in `outputs/one_ruler_build3/e_timing.json`: the init pass alone is 5.52 ms median for the full 295-fighter sweep (not 2.2 s), and a single `_compute_ovr` call is ~17.3 μs (not ~7 ms).

- **ONE-RULER-BUILD REPORT.md G1 "PASS on all 5 seeds" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/one_ruler_build/REPORT.md:91` marks G1 PASS while the per-seed table in the same file has two `FAIL (bump too small)` rows (grep count = 2). Per `claude/cc-operating-rules.md:58` ("A failed gate is a STOP"), a failed control is a FAIL. Superseded by `outputs/one_ruler_build3/REPORT.md §G1` which re-ran G1 using the highest-weight stat per style for the bump; Control 1 PASS on all 5 seeds.

- **ONE-RULER-BUILD2 REPORT.md "Chin-erosion events: 459" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/one_ruler_build2/REPORT.md:112` counts `_apply_chin_erosion` CALLS (459), not stat changes. Actual chin changes measured at `outputs/one_ruler_build3/g1_seed_20261114.json`.`events.chin_changes` = 184. Why calls > changes is not characterised in the measurement.

- **ONE-RULER4 REPORT.md C controls "all 10 BASE seed cells within expected ranges" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/one_ruler4/REPORT.md:164` compared BASE's five-seed min-max against BASE itself; it tests whether BASE is a sampling of BASE — tautological and proves nothing. (The B-vs-BASE row in the same table is the signal cell.)

- **MEASURE3 REPORT.md Section C "setup page does not show grade words" FALSE AS WRITTEN** [filed 2026-12-12] — `outputs/measure3/REPORT.md:189, 192` counts case-sensitive "Elite" / "High" / "Average" / "Limited" and reports 0. Case-insensitive grep against the saved page (`outputs/measure3/setup_fighter.html`, 2026-12-12) finds "AVERAGE PROSPECT" × 2 (lines 430, 569), "HIGH POTENTIAL" × 5 (lines 839/970/1232/1363/1502), "GENERATIONAL PROSPECT" × 1 (line 1101), "SOLID POTENTIAL" × 1 (line 700) — the tier is shown IN CAPS inside a `<span>` banner on each prospect card. MEASURE3's 0-count applied to the capitalised-word form only.

- **ONE-RULER4 REPORT.md B bisect table hand-typed UNVERIFIED** [filed 2026-12-12] — `outputs/one_ruler4/build_tables.py` prints the B-bisect table (g1…g5 rows) from strings embedded in the script, NOT from a `.json` saved by the bisect run. The bisect itself was run in the ONE-RULER4 session (steps `b_apply_group.py` + `b_probe_first_diff.py`); the result was later confirmed by the saved logs `outputs/one_ruler_build/step0_b_vs_base.log` + `outputs/one_ruler_build/step0_g3.log` (ONE-RULER-BUILD STEP 0) — but on first filing the table was hand-maintained.

**Added 2026-12-11 from PACE1 / RATING-CENSUS1 / ONE-RULER1 / ONE-RULER1b filings** (seeds 20261114/15/16, PYTHONHASHSEED=0, uuid.uuid4 patched; one line each):
- **PLAYER-GROWTH-PACE1 addendum (PACE1)** [filed 2026-12-11, MEASURED seeds 20261114/15/16, harness fighter, no fights taken] — default plan writes 4 trained skills and the striking coach writes 5 per week (outputs/pace1/10_reconcile.txt:89, :91). Year-1 gain in a trained non-coach skill (takedown_defense), median: BASE 25.53, P5 4.00, P7 5.20, P9 6.80 (outputs/pace1/table_summary.txt:15, :75, :135, :195). Year-1 coach-only skill (kicks): BASE 9.88, slowed arms 1.56 (table_summary.txt:26, :86, :146, :206). Year-1 OVR change, median: BASE +7, P5 +1, P7 +1, P9 +2 (table_summary.txt:7, :67, :127, :187). Rest weeks on BASE seed 20261114: 12 / 18 / 17 per year, 47 of 156 (outputs/pace1/10_reconcile.txt:329-331). Plan intensity was sampled only at wk 10/52/104/156; the weekly log prints `sparring@REST` on a rest week (10_reconcile.txt:344-346). Source of record: outputs/pace1/table_data.json and table_summary.txt, NOT outputs/pace1/REPORT.md.
- **COACH-QUIT-BROKE1** [filed 2026-12-11, MEASURED BASE and P7, seed 20261114] — head coach departed with log label `quit_skipped_pay`; last coach write wk 77 (outputs/pace1/10_reconcile.txt:306, :192, :299). Harness took no fights. Salary was 842/wk from the wk-50 extension (10_reconcile.txt:190-191). Cause chain (balance exhausted, skipped paychecks) INFERRED; camp balance was not printed.
- **OVR-TWO-RULERS1** [filed 2026-12-11, MEASURED seed 20261114 + pooled 3 seeds] — AI stored `overall_rating` is an integer-floor mean of 19 attributes (cage_dynasty_web/world_init.py:1356 `skill_rating = sum(attributes.values()) // len(attributes)`). Player rating uses `_compute_ovr` (style-weighted + round; cited at outputs/rating_census1/REPORT.md:194-199). On seed 20261114, stored != _compute_ovr for 248 of 292 AI fighters (outputs/rating_census1/tables.md:182-184). On the live ruler-vs-ruler probe (AI-only, 40 weeks, 3 seeds, one process, both rulers from the same fighter objects), flat picks the winner 78.8% of non-equal non-draw fights vs weighted 79.5% (outputs/one_ruler1b/tables.md:31-32), with 9 disagreements across 913 fights (outputs/one_ruler1b/tables.md:36). Filing: outputs/one_ruler1b/REPORT.md.
- **AI-OVR-STALE1** [filed 2026-12-11, MEASURED seeds 20261114/15/16] — AI stored `overall_rating` is set at world-gen and never recomputed on the live path (INFERRED from grep; the counts that follow are MEASURED) (outputs/one_ruler1/tables.md:171-175; no AI stat-change → rating-recompute hook). After 40 weeks of advance, AI with stats changed but rating unchanged: 105 / 117 / 112 per seed (outputs/one_ruler1/tables.md:179 / :185 / :191). Filing: outputs/one_ruler1/REPORT.md §C.2.
- **AMATEUR-PHANTOM-SIGNING1** [filed 2026-12-11, MEASURED seeds 20261114/15/16] — 60 weeks of `advance_week` per seed flipped 63 / 63 / 61 amateurs to `turned_pro=True + is_active=False` (outputs/one_ruler1b/tables.md:102-104). 0 of 187 produced a FighterRecord in `gs.fighters` (same lines, last column). Flag flip at cage_dynasty_web/game_bridge.py:11177; a news `signing` headline naming the `signing_camp.name` is inserted at :11181-11188; `sign_amateur` (the only path that writes `self._game_state.fighters[fid] = rec`, at :22219) is not called on this path (INFERRED from code read; 0 records is MEASURED). Filing: outputs/one_ruler1b/REPORT.md §B.
- **PRO-ROSTER-STATIC1** [filed 2026-12-11, MEASURED seeds 20261114/15/16] — pro-fighter count per division is wk0 == wk60 on every division on all 3 seeds (outputs/one_ruler1b/tables.md:84-88 amateur/pro table + :138-151 per-division wk0/wk60). 0 retirements pooled across 3 seeds in the same window (outputs/one_ruler1b/REPORT.md §B.7). AI-only, no player signings taken.
- **PROSPECT-RANGE1** [filed 2026-12-11, MEASURED seeds 20261114/15/16] — the 9-option starting-prospect set spans OVR 52 / med 60 / max 72 and potential 56 / med 74 / max 96 (pooled 27, outputs/one_ruler1/tables.md:246). One Elite prospect per set hits the 94-96 upper band: Hiroshi Yoshida pot=94 (seed 20261114, outputs/rating_census1/tables.md:21), Miguel Thomas pot=94 (seed 20261115, :46), Alex Jackson pot=96 (seed 20261116, :55).
- **POTENTIAL-RANGE1** [filed 2026-12-11, MEASURED one division per seed (Strawweight = player wc at setup)] — potential >= 80 counts across Strawweight AI at wk 0: 9 of 26 (seed 20261114), 8 of 29 (seed 20261115), 6 of 28 (seed 20261116); computed from outputs/rating_census1/data_{seed}.json `ai_division_fighters` on 2026-12-11. Amateur potential max observed = 82 pooled across 3 seeds (outputs/one_ruler1/tables.md:212). Only one division per seed was captured; other divisions not measured.
- **STYLE-UNGENERATED1** [filed 2026-12-11, MEASURED pooled 3 seeds; pointer updated 2026-12-14] — Karate, Judo, Sambo appear in `STYLE_OVR_WEIGHTS` (moved out of GameBridge at commit `4296462` to `cage_dynasty_web/ovr_pure.py:16-95` — see `claude/worldgen_ladder1_filing_2026-12-14.md` "Commit anchors") and in the B.2 sensitivity matrix (outputs/rating_census1/tables.md:111 columns), but no generator produces them across 877 AI pooled (outputs/rating_census1/REPORT.md:143-145). Historical pre-`4296462` pointer was `_STYLE_OVR_WEIGHTS` at `cage_dynasty_web/game_bridge.py:7898-7981`.
- **LADDER1b** [filed 2026-12-14] — follow-on cleanup from WORLDGEN-LADDER1 (`d20bc7c`), each item with its filing: (a) starting popularity still follows slot number rather than being derived from the fighter's rating — `calculate_starting_popularity(skill_tier, amateur_bonus)` ignores target_rating/role, visible as C4's Pearson drop 0.84→0.59 in `claude/worldgen_ladder1_filing_2026-12-14.md` "C4 popularity trend"; (b) 8 of 276 K_EST fighters land at rating=79 at week 0 because the acceptable window for target 80 is [79, 81] — proposed floor of 80 (acc = [80, 81] by biasing shift up when at the low edge), citing the four star-less division-worlds in the filing's "Four star-less divisions" table; (c) stale provenance comment at `cage_dynasty_web/world_init.py:479` still reads "Written through _add_fighter_to_state into _fighter_data" after W2 removed those writes (see the comment at `cage_dynasty_web/world_init.py:4088-4093`) — single-line fix; (d) extract the K and G draws from `generate_fighters` into callable helpers (`_draw_k()`, `_draw_g()`) and run them 100,000× against the 15/30/30/17/8 and 12/43/32/9/3/1 weights to close R5 NOT EXERCISED (`outputs/worldgen_ladder1_build/_regate.txt`: `R5 VERDICT: NOT EXERCISED — per the prompt's rule, no refactor; the`). All four open. Van ruled 2026-12-14 that the deploy waits for this item (`claude/worldgen_ladder1_filing_2026-12-14.md` "Ruling on deploy timing"); the design of each fix is not ruled.
LADDER1b — DONE 2026-12-14. Commits 816378f (refactor: draw_k / draw_g, comment), a2f6120 (established fighters created at 80 or more), 9c26a8e (starting popularity at world creation follows rating; Van's ruling 2026-12-14). Not deployed when filed. Filing: claude/ladder1b_filing_2026-12-14.md.

NICKNAME-LOAD-NONDET1 (measured, cause not measured). Loading one save twice under unchanged 3d1a335 code gives different nicknames for 8 of 286 fighters. Found by the LADDER1b old-save gate. Not measured: the cause, whether the new nickname is written back, whether a player sees a name change between sessions. Next step: read-only Phase 0.

PIN-BLIND-POP1 (instrument limit). None of the five pinned arm files contains a popularity field, and none contains the replacement prospects of the pinned world. A change that only moves popularity can leave all five hashes unchanged. Any future popularity work needs its own before/after measurement.

FINAL-LOCK-FLOOR1 (known limitation). a2f6120 added a lower bound of 80 for established fighters to the end-of-creation rating pass. It is an after-the-fact bound (changed 5 ratings in 20 seeds). Remove it with the rework of that pass already listed under the WORLDGEN-LADDER1 limitations.

POP-TOP-END1 (observation, not acted on). On the committed build, fighters rated 80 and up have median week-0 popularity 96 against 85 before the ladder (10 seeds); those rated 75 to 79 average 54 against 61. Fighters at the cap of 100: 66 against 62. A numbers change if touched: Van's call.

SLOT-TIER-RESIDUE1 (observation). Slot number in the division still sets skill_tier, which centres the raw attributes and picks the age range passed to the generator. Popularity no longer uses it. Ages by role were measured and conform to the design. Attribute centring by slot: not measured.
- **AMATEUR-NO-ROLE1** [filed 2026-12-14, READ: import lines; live path NOT EXERCISED] — three non-world-init callers each import `FighterGenerator` from `world_init`. The import lines (from `outputs/worldgen_ladder1_build/_precommit2.txt` C2(b)):
  - `cage_dynasty_web/amateur.py:728:    from world_init import FighterGenerator`
  - `cage_dynasty_web/game_bridge.py:1660:    from world_init import FighterGenerator  # lazy — avoid top-level cycle`
  - `cage_dynasty_web/game_start.py:541:    from world_init import FighterGenerator`
  Whether each call passes a `role` argument is **NOT READ** in this filing (no inspection of the call sites' kwargs). Live path is NOT EXERCISED: over 12 weeks across seeds 20261114/15/16 and over 40 weeks on seed 20261114 the wrap recorded zero new fighter_ids past week 0 — `outputs/worldgen_ladder1_build/_precommit2.txt`: `C3 VERDICT: NOT EXERCISED (count 0 at week 12 for all three seeds; count 0 at week 40 for seed 20261114). No post-week-0 fighter was created by the generate_fighter path in any of the four runs.`
- **AMATEUR-SIGN-JUMP1** [filed 2026-12-11, MEASURED pooled 3 seeds] — `sign_amateur` recomputes `rec.overall_rating = self._compute_ovr(rec)` at cage_dynasty_web/game_bridge.py:22394 (cited in outputs/one_ruler1/tables.md:169). On amateurs at wk 0 (n=2412 pooled), per-amateur `weighted - flat` differs on 1995 of 2412 with max|diff| = 8 (outputs/one_ruler1/tables.md:220).
- **AMATEUR-RNG-COUPLING1** [filed 2026-12-11, INFERRED, no control run] — ONE-RULER1b's main vs no-weighted control for seed 20261114 is byte-identical (303 / 303 fights) so `_compute_ovr` does not shift the run, but per-seed fight counts still differ vs RATING-CENSUS1 (303 / 304 / 306 vs 306 / 305 / 303) and first-fight fighter_ids differ (outputs/one_ruler1b/tables.md:60-77). The report notes a dedicated reverse-order control (amateur-before vs amateur-after) was not run (outputs/one_ruler1b/REPORT.md "Not measured"). Filing: outputs/one_ruler1b/REPORT.md §C3.
- **CHIN-LOW-LEAD1** [filed 2026-12-11, LEAD, examples only] — three rated fighters surface with chin 27-40 in ONE-RULER1 C.2 examples: Caio Santos stored flat 80, chin 29→27 (outputs/one_ruler1/tables.md:186); Scott Whittaker stored flat 71, chin 40→38 (:187); Connor Grant stored flat 73, chin 39→37 (:189). Examples only; distribution not measured.

- **RENDER-DEPLOY-fd0cf8f ACCEPTED** [2026-12-14] — Render runs `fd0cf8fe6961ec53d66ef79c58a6b1af21f6519f`: OVR-PURE1, WORLDGEN-LADDER1 and LADDER1b are live. Accepted on proof: both SHA lines, the engine line once, three import paths, and Van's week-0 reading on a new game (no AI fighter at 77 to 79, none under 48). Before reading not taken; existing-save check owed. Filing: `claude/render_deploy_2026-12-14_fd0cf8f.md`.
- **WORLDGEN-CLEANUP1** [queued 2026-12-14; Phase 0 done, nothing built] — Van's rulings of 2026-12-14, in his words. Order: "cleanup first." (before the nine setup prospects). Slot label: "I HATE THIS. please. please take this out. i want nothing like this in the game. this should be sep systems that work together. not controllinng. code like that should be brought to my attention in al lcaps." Power set after the rating: "we got to get rid of this too. why do we have this?" Rankings: "can we use this all the time, pre gen and post gen." and "can we use my formula, but a light version that works in the sim year." Nicknames on load and dead code: "fix 4 and 5." Star floor true fix: "i think i want this when approapitae." Measured basis: `outputs/worldgen_cleanup_p0/REPORT.md` (read by the architect seat; its A3 table leaves out two terms of the live formula and its A4 table disagrees with its own data file on one cell). OPEN: what the light ranking version drops, and whether a division always shows a full top 15; to come to Van as a three-way table. Decided by the architect seat, not rulings: power keeps its variety but is made when the fighter is made; the overall age spread stays as it is, cut loose from list position; rating orders fighters before the first simulated fights.
- **STANDING RULE (Van, 2026-12-14)** — "lets make sure if we see lazy code or unintentional code we call it out and correct it." One system silently controlling another is reported to Van in ALL CAPS. To be carried into the rules files with the DECIDE AND TELL paperwork, on Van's release.
- **WORLDGEN-CLEANUP1-C1** [2026-12-17, SHIPPED] Slot label removed from fighter creation; ordinary age is a stated draw; raw skills centred on the planned rating. Filing: `claude/worldgen_cleanup_c1_filing_2026-12-17.md`.
- **WORLDGEN-CLEANUP1-C2** [2026-12-17, RULED, NOT BUILT] Nothing adjusts a fighter after he is drawn: chin, heart and power rolled and never moved; power leans by size, no style bonus; skills and gifts separate rolls; keep a fighter unless broken; delete the end-of-creation rating pass. First step: the bands register.
- **BANDS-REGISTER1** [2026-12-17, RULED, NOT BUILT] One file the game reads every fighter-creation number from; a register page produced from it; a check that fails if a creation number lives elsewhere.
- **SIM-YEAR-REST1** [2026-12-17, RULED, NOT BUILT] Rest between fights in the simulated year. MEASURED at `c66da20`: 5 to 10 title fights per belt per year; title-fight rows are 120 on every seed.
- **DAY-ONE-ROSTER-AGE1** [2026-12-17, NOT MEASURED] Ages of fighters active at week 0, at week-0 ages. The filed tables count every fighter created at the age he was created.
- **STYLE-TOP-SHARES1** [2026-12-17, MEASURED, CAUSE NOT FOUND] With raw skills centred on the planned rating, Balanced at 75 and up falls from 31 of 329 to 3 of 344 and Ground & Pound rises from 13.4 to 24.7 percent.
- **TITLE-FINISH-RATE1** [2026-12-17, MEASURED, CAUSE NOT FOUND] Simulated-year title fights end by decision 0 to 5 percent of the time against 43 to 45 percent of all fights.
- **STAT-MAX-99** [2026-12-17, CONTRADICTS A RULING] Raw skills are limited to 20 to 95 in `generate_attributes`; Van ruled the top to 99 on 2026-12-07.
- **TIER-CENTERS-DEAD1** [2026-12-17, LEAD] `_PHASE_B_TIER_CENTERS`, the `skill_tier` field and the `skill_tier` parameter have no tier reader left after commit 1. Candidates for the dead-code commit.
- **TEST-WORLD-INIT-STALE1** [2026-12-17, MEASURED] `tests/test_world_init.py` fails 3 of 39 at `c66da20` and tests `simulation/world_init.py`, which the web app does not load.
- **SEED-NOT-PINNED1** [2026-12-17, LEAD] Without harness pins the same seed gives a different world; fighter ids come from `uuid.uuid4`. The ranking formula breaks ties on fighter id.
- **STARTER-COACH1** [2026-12-17, RULED, NOT BUILT] The coach hired at new game skips the set-up later hires get. MEASURED, one seed: no coach type stored; pages fall back to boxing coach and 65 / 65 / 65.
- **SETUP-RATING-FORMULA1** [2026-12-17, MEASURED] The fighter-selection screen rates prospects with a different formula from the game: 18 of 27 picks differ at week 0, by -2 to +4, with no attribute changed.
- **ROSTER-CAP-LABEL1** [2026-12-17, MEASURED] Signing is refused at 3 at garage tier; the roster page shows 10. Source of the 10 not found.
- **PERSONALITY-BY-RANK1** [2026-12-17, LEAD] READ: negotiation personality is worked out from rank, record, age and style on each call. MEASURED, ten fighters, one seed: top fifteen is CONTENDER, unranked is WARRIOR, in all twenty readings.
- **AMATEUR-PRICE-LEAK1** [2026-12-17, READ] Amateur signing price is a rating band times a multiplier for potential grade, so the price reveals the grade.
- **NAME-POOL-JR1** [2026-12-17, MEASURED] 108 to 117 amateurs per world carry "Jr.", added after 100 failed tries at a unique name; 44 to 52 full names are still duplicated.
- **FACILITY-CAP1** [2026-12-17, NOT ESTABLISHED] A stat at 82 rose at garage, local and regional alike; two cap tables exist (65 / 72 / 80 / 90 / 100 in code, 72 / 78 / 85 / 92 / 100 on the page). Whether the tier was really switched in the test: not shown.
- **PIN-HASHSEED1** [2026-12-17, MEASURED, PROCEDURE FIXED] The pin scripts do not fix Python's hash seed; without `PYTHONHASHSEED=0` at start-up the five arms differ on every run, at `9c26a8e`, `c66da20` and `8aa7010`. The procedure in `claude/pinned_arm_baselines.md` now requires it. Still open: the scripts neither set nor check it.
- **ORDER-SHUFFLE1** [2026-12-17, RULED, NOT BUILT, NOT LOCATED] The same seed plays different fights in the pin scripts when the hash seed differs (ai40, two runs: 916 fight ids only in one, 813 only in the other, 212 in both). Van ruled that the dice be the only randomness. MEASURED on three seeds: world creation plus the simulated year gives the same file with and without the hash seed fixed, so the place is more likely in live weekly play (inferred). `vacant_divisions` was a lead from a read and is not supported.
- **SIM-BOOKING-LEVERS1** [2026-12-17, RULED IN DIRECTION, VALUES OPEN] Booking rules for the simulated year go into the rankings commit, aimed at booking the way the live game does: who earns a title shot, how close in rank, a wait before a rematch, whether ordinary fights follow the same rules. First step: measure whether the simulated year and the live game share booking code.
- **HARNESS-HASHSEED1** [2026-12-17, MEASURED, THREE SEEDS] The commit 1 sandbox harness does not fix the hash seed. On `8aa7010`, seeds 20261114 to 20261116, its output is byte-identical with and without it (`outputs/pin_repro3/`). Seeds 20261117 to 20261123 and the round 3 and 4 arms: not checked.
- **WORLDGEN-CLEANUP1-C2A** [2026-12-18, SHIPPED, NOT DEPLOYED] `e48aea2`: creation numbers for world creation and replacement prospects read from `cage_dynasty_web/creation_bands.py`; no value changed. Filing: `claude/worldgen_cleanup_c2_filing_2026-12-18.md`.
- **WORLDGEN-CLEANUP1-C2B** [2026-12-18, SHIPPED, NOT DEPLOYED] `a54e12c`: a fighter's rating is the result of his rolls; both shift loops removed; talent is one bell-curve roll by role; chin, heart and power half ride talent. Ruled by Van 2026-12-18 ("yes."). Replaces the 2026-12-14 floor of 80 for established fighters and the 2026-12-17 ruling that skills and gifts are separate rolls. Same filing. Supersedes the status of WORLDGEN-CLEANUP1-C2 and BANDS-REGISTER1 above.
- **STAT-CAP-95-LIVE1** [2026-12-18, NOT MEASURED] Creation can now roll a stat up to 99 (STAT-MAX-99 done at creation). Other code still limits stats or ratings to 95: the live stat clamp in `models.py`, the rating clamp in `game_state.py`, the load-time derivation in `game_bridge.py`, coach training in `systems/coaches.py`, setup prospects in `game_start.py`. MEASURED: save then load keeps every stat (three seeds); 26 weeks of play lowered no stat above 95. Not measured: whether a training write cuts a 96 to 99 down to 95.
- **CREATION-SITES-C-D1** [2026-12-18, OPEN] Amateurs and the nine setup prospects still use their own creation rules and are not in the register. Each is its own commit.
- **REGISTER-PAGE1** [2026-12-18, OWED] `claude/creation_bands_register.md`: the `Ruled?` column is empty; templates print as one raw value and the template checks print as "lambda"; a short list of the real dials for Van is owed. `tools/check_creation_numbers.py` prints one more entry than the file holds.
- **GIFT-DIALS1** [2026-12-18, NOT RULED] `GIFT_SHARE`, `POWER_STRENGTH_SHARE`, `POWER_CLASS_OFFSET_SHARE` (all 0.5) and every number in `TALENT_BELL` were set by the architect seat for the sandbox and shipped as measured. MEASURED at 0.5: established fighters with chin under 55 are 2.1 percent; 19.3 percent of established fighters start under 80.
- **DAY-ONE-ROSTER-AGE1 - MEASURED 2026-12-18** Ordinary active fighters at week 0: mean age 30.3 to 30.5; 26.1 to 28.0 percent aged 33 or more; 4.9 to 6.3 percent 36 or more; oldest 40. The simulated year adds one year to every fighter alive at its yearly tick. About 75 to 80 fighters per world start with stats already lowered by ageing (mean chin about -3.9).
- **AGEING-FLOOR1** [2026-12-18, MEASURED] The simulated year's ageing write floors a stat at 1, not 20. All 8 stat values under 20 at week 0 in ten worlds at `e48aea2` came from it.
- **METHOD-MIX-SHIFT1** [2026-12-18, MEASURED, sandbox] Simulated-year fights at `e48aea2` against the arm built: decision 42.7 to 47.0 percent; KO or TKO 40.2 to 34.1; submission 14.5 to 16.0. Live-path shares after c2b: not measured.
- **TITLE-GAP1** [2026-12-18, NOT PRODUCED] Champion minus challenger rating in simulated-year title fights. Asked for twice. The saved fight rows do not say who held the belt.
- **GIFT-SELECTION-OBS1** [2026-12-18, MEASURED, CAUSE NOT FOUND] With chin and heart rolled independently of talent, belt holders' median chin and heart after the simulated year sit at the division median (58.5 and 59 against 57 and 58).
- **CREATION-DEAD-CODE1** [2026-12-18, LEADS FROM READING] After c2b: `_target_ovr_for` is no longer called by creation; `STYLE_CLINCH_BONUS_ENABLED` and `STYLE_TDD_BONUS_ENABLED` in `window_registry.py` have no reader in creation; `POWER_STYLE_OFFSET` in `core/types.py` is not read by creation (other readers not checked); `PHASE_B_TIER_CENTERS`, the novice popularity band and the role=None path in `generate_fighter` were read by no run. Candidates for the dead-code commit.
- **RENDER-DEPLOY-a2a84d6 ACCEPTED** [2026-12-18, deployed by Van] Render runs `a2a84d69e42a272fe4e12071e634eb005299728d`; WORLDGEN-CLEANUP1 commits 1, 2a and 2b (`8aa7010`, `e48aea2`, `a54e12c`) are live. Accepted on the log gates and on a new-game reading: a champion with five stats at 99 and one at 96, and a champion rated 78. No before reading was taken. Existing-save check still owed. Filing: `claude/render_deploy_2026-12-18_a2a84d6.md`. Supersedes the NOT DEPLOYED status on WORLDGEN-CLEANUP1-C2A and WORLDGEN-CLEANUP1-C2B.
- **STAT-CAP-95-LIVE1 - OBSERVED IN PART 2026-12-18** The fighter page on Render prints stats of 96 and 99 as rolled (one page, week 0). Still not measured: whether a training write cuts a 96 to 99 down to 95.
- **STAT-99-PILEUP-OBS1** [2026-12-18, ONE FIGHTER, NOT MEASURED] One champion rated 87 at week 0 has five stats at exactly 99 (Boxing, Speed, Takedowns, Clinch Ctrl, Fight IQ). How many stats per world sit at exactly 99, and on how many fighters, has not been counted. Next step: count it on the ten seeds before anything is proposed.
- **STYLE-LABEL-OBS1** [2026-12-18, ONE FIGHTER, NOT CHECKED] The same champion is labelled Counter Striker with Takedowns 99 and Clinch Ctrl 99. How the style label is chosen after c2b was not checked.
- **SIM-YEAR-BOOKING-OBS2** [2026-12-18, TWO PAGES, evidence for SIM-BOOKING-LEVERS1] Week 0 on Render: one champion shows 9 fights and 8 defenses from the simulated year; a fighter rated 52 is ranked #4 while a 77 is #9 in the same division; a title fight is booked between a 78 and a 66 while fighters rated 76, 75 and 74 sit at #9, #6 and #8; records of 0-8, 0-7 and 1-6 are on a roster.
- **BADGE-COMPLETE-OBS1** [2026-12-18, ONE FIGHTER] "Complete Fighter" badge on a fighter with Submissions 57 and Kicks 66. For the badges pass Van asked for.
- **REACH-DISPLAY1** [2026-12-18, MINOR FIX QUEUED] The fighter page prints reach with a doubled inch mark (`72""`).
- **SETUP-TRAIT-AGE-OBS1** [2026-12-18, ONE SCREEN] Setup prospects aged 21 and 24 carry "Veteran Savvy". Five of the nine were "Balanced" (not measured across games). One prospect's name matched a real champion's by chance; Van has not ruled on blocking such names.
- **DIVISION-NO-80-SEEN1** [2026-12-18, ONE DIVISION] Bantamweight on the first Render game after c2b has nobody at 80 or more (champion 78). Van accepted this outcome on 2026-12-18 with the bell build (measured in the sandbox at about 8 divisions in 90).
- **STAT-CURVE1** [2026-12-20, SHIPPED, NOT DEPLOYED] `60c9887`: at world creation and for replacement prospects a stat is the rolled value up to 90 and each point above counts for half (`WORLD_CURVE_KNEE`, `WORLD_CURVE_RATE`). Ruled by Van 2026-12-19 ("B"). Stats at 99 per world 58.6 to 14.9. Filing: `claude/stat_curve1_filing_2026-12-20.md`.
- **STAT-99-PILEUP-OBS1 - MEASURED AND ADDRESSED 2026-12-20** Before `60c9887`: 58.6 stats at exactly 99 per world; every one had been rolled above 99 and cut (mean 5.5 above, most 28); established fighters held 391 of 586. After: 14.9 per world. Section 3 of the STAT-CURVE1 filing.
- **STAT-CAP-95-LIVE1 - MEASURED IN PART 2026-12-19** On `bc46631`, three seeds, 52 live weeks, no player actions: no write lowered a 96-to-99 stat to 95 or less and no new 99 appeared. Still not measured: player training on a 96-to-99 stat.
- **PYTEST-GATE-VOID1** [2026-12-20, MEASURED] `tests/test_world_init.py` imports `simulation.world_init` (the CLI-tree copy) and does not exercise `cage_dynasty_web/world_init.py`. The command gives 36 passed, 3 failed (not 3 skipped). It was cited as a gate for `e48aea2`, `a54e12c` and `60c9887`; it guarded none of them. The whole suite at `bc46631`: 431 passed, 19 failed, 70 errors; not investigated. Next step: a test that imports the web file, or drop the gate.
- **CLI-WORLD-INIT-COPY1** [2026-12-20, LEAD FROM GREP] `simulation/world_init.py` is a second world-creation file with its own `FighterGenerator`, read by `systems/cli.py` and the tests. Whether anything a player reaches uses it: not measured. Candidate for the dead-code commit.
- **CURVE-SHIELDS1** [2026-12-20, ARCHITECT DECISION, NOT RULED] Recovery reads cardio, and power reads strength, limited the old way (hard 99) so the curve changes no other stat. Van was told; he has not ruled. The other choice is letting both follow the curved value.
- **TEMPLATE-CUT-HIGH-ROLL1** [2026-12-20, NOT COMPARED] 14 cells in ten worlds where a style template cuts a stat rolled above 99 were exempted from the "unchanged at 90 or less" gate. One checked by hand is unchanged (the template caps the cut stat). The other 13: not compared.
- **RATING-RULER1** [2026-12-20, SHIPPED, NOT DEPLOYED] `7c60573`: `_canonical_stat_defaults` read `striking_defense` where the generator stores `accuracy`, so 2,882 of 3,004 fighters were rated, and fought the simulated year, on a default striking defence. Now 0. Fighters rated above their potential 91 to 0. Released by Van sending the prompt. Filing: `claude/rankings_e_filing_2026-12-21.md` section 2.
- **RANKINGS-E** [2026-12-21, SHIPPED, NOT DEPLOYED] `c56c0a6`: the simulated year honours the live cooldown plus live lead time on every booking; each fighter's remaining cooldown is handed to the live game; one live re-rank at the end of new game. Ruled by Van 2026-12-20 ("e") and 2026-12-21 ("B now. maybe C later."). Title bouts per division per 52 weeks 5.78 to 1.96; 0 of 9,915 simulated fights inside the rule. Replaces the WEEK-AXIS1 (b) "no loser/champion reconstruction" simplification. Filing section 3. Addresses SIM-BOOKING-LEVERS1 and SIM-YEAR-BOOKING-OBS2 for booking pace only; what the ranking formula rewards is unchanged.
- **LIVE-REST-LEAK1** [2026-12-21, SHIPPED, NOT DEPLOYED] `0923caa`: `_build_card_for_week` tested rest at the card week and could file the fight on another week untested. Now tested at the filed week; a failing pair is skipped. Fighter-sides fighting inside their cooldown 23 to 0 (ten seeds, 12 live weeks). Live week 5 fights 73 to 62, released by Van with that figure shown. Filing section 4.
- **OPENING-CARDS-C1** [2026-12-21, OPEN, Van: "maybe C later"] The simulated year books the first live cards so week 0 opens with a schedule. Not scoped. Evidence for it: no version has any fight in live week 4; live week 5 holds 62 fights in ten worlds against 99 before RANKINGS-E.
- **HANDOFF-NO-REST-TEST1** [2026-12-21, READ, NO VIOLATION MEASURED] The queue hand-off in `_top_up_pipeline` and nine other callers of the booking ledger's write methods test no availability at the filed week. None filed a violating fight in ten seeds. List: `outputs/live_rest_leak1/raw/b4_readers.md`.
- **SETUP-RATING-DISPLAY1** [2026-12-20, CAUSE MEASURED, FIX QUEUED] The setup screen shows `max(52, potential ceiling - growth room)`, not the game's rating; 64 of 90 setup prospects show a different number. Unchanged by RATING-RULER1.
- **KO-TKO-P0** [2026-12-20, ASKED BY VAN, NOT RUN] Simulated-year KO about 0.5 percent against TKO about 31 percent. Read-only look scoped; any tuning is its own stage and the target share is Van's call.
- **SIM-RECORDS-AFTER-E1** [2026-12-21, NOT RE-MEASURED] SANDBOX3 figures Van ruled on (champion 4-0, ranked median 3-1, top-5 contenders below division median 5.2 per world) were taken before the rating fix and have not been re-measured on `0923caa`.
- **RENDER-DEPLOY-a1b203c LOG GATES PASS, RUNTIME READING NOT REPORTED** [2026-12-20, deployed by Van] Render runs `a1b203cc1b04e99358d3c5bd12a43acf06028d70`; STAT-CURVE1 (`60c9887`) is live. The champion count asked for as runtime evidence was not reported; no before reading. Filing: `claude/render_deploy_2026-12-20_a1b203c.md`. Supersedes the NOT DEPLOYED status on STAT-CURVE1.
- **GATE-INSTRUMENT-RULE1** [2026-12-21, PROCESS, MEASURED] A measuring wrapper changed the world it measured (1,327 fight rows to 1,135, ids pinned) and a check read a field that was never saved and passed on its default. From now: fighter ids pinned; any instrument must reproduce the unwrapped world's fight-row hash before its numbers count; a check prints how many rows carried the field it reads. Filing section 6.
- **RENDER-DEPLOY-82c21a1 ACCEPTED** [2026-12-21, deployed by Van] Render runs `82c21a1590eb5e521ab3deddd516f280c8f6f073`; RATING-RULER1 (`7c60573`), RANKINGS-E (`c56c0a6`) and LIVE-REST-LEAK1 (`0923caa`) are live. Accepted on the log gates, on `LEAD-TIME SKIP` lines in the Render log (text the old code cannot print), and on before and after readings: champion fight gaps of 4 to 14 events before, 13 to 24 after; defenses 8, 5, 5, 4 before, 2, 1, 2, 2 on the four pages read after. New game about 20 seconds on Render. Existing-save check still owed. Filing: `claude/render_deploy_2026-12-21_82c21a1.md`. Supersedes the NOT DEPLOYED status on RATING-RULER1, RANKINGS-E and LIVE-REST-LEAK1.
- **CHAMP-NONTITLE-OBS1** [2026-12-21, FOUR PAGES, NOT COUNTED] After the deploy each of four champions read has one more fight marked with the defense icon than his reign's defense count, and that opponent is listed as "Competitive", not "Title Dispute". Reading: champions take a non-title fight in the simulated year and the history row marks it as a defense. On the two pages read before the deploy every champion fight was a title fight. How often it happens, and whether champions should take non-title fights at all: open, Van's call after a count.
- **HEIGHT-REACH-SAME-OBS1** [2026-12-21, SIX PAGES, NOT COUNTED] All six champion pages read on 2026-12-21 show height 5'10" and reach 72 inches, the heavyweight included. Whether height and reach are rolled anywhere has not been read or counted.
- **CUTTING-LABEL-OBS1** [2026-12-21, TWO PAGES] A light heavyweight champion is labelled "Cutting from Middleweight"; a middleweight champion is labelled "Cutting from Light Heavyweight - Natural Light Heavyweight". The second reads correctly. Not checked in code.
- **KO-LINE-COUNTS-TKO-OBS1** [2026-12-21, SIX PAGES] The fighter page record line reads "By KO n" while every finish in the fight list reads TKO. Belongs with KO-TKO-P0.
- **FOUNDING-FIGHT-IDEA1** [2026-12-21, OPEN, Van, not ruled, not scoped] Van: "note for future. no founding champion. there could bea. fight and the winner is the first champ. no one is given the belt. we can discuss later. late feature." Touches the founding-row ruling (WEEK-AXIS1 Gate 0 ruling 3; FOUNDING-ROW2) and TITLE-TOURNEY1.
- **CLAUDE-MD-ARCHIVE5** [2026-12-21, DONE, docs] `CLAUDE.md` cut from 99,866 to 32,434 characters by verbatim moves: the index to `claude/INDEX.md`, five PythonAnywhere-era blocks to `claude/claude_md_archive_2026d.md`. New index lines go to `claude/INDEX.md`. Asked for by Van after the session-start size warning.
- **INDEX-POINTER-STALE1** [2026-12-21, READ, NOT FIXED] Two live procedure files still say the index is in `CLAUDE.md`: `claude/cc-operating-rules.md` ("the newest deploy filing indexed in CLAUDE.md") and `claude/deploy_procedure.md` ("The backlog row and the CLAUDE.md index"). Older filings and handoffs say the same and are history. Full list: `outputs/claude_md_diet/07b_index_pointers.txt`.
- **CC-AUTO-MEMORY-SIZE-OBS1** [2026-12-21, cc-REPORTED, NOT ACTED ON] Claude Code's own auto-memory file for this repo is reported at 42.2 KB and cut off at about 24.4 KB when loaded. It sits outside the repo. Whether what is cut off matters has not been read.
- **DOC-STOP-OFF1** [2026-12-21, COMMITTED `ea5dee6`, NOT DEPLOYED] No fight ends on a doctor stoppage (Van: "doctor stoppages are out for now too."). One switch, `DOCTOR_STOPPAGES_ENABLED = False`, three gated sites, nothing deleted; corner stoppage untouched. Doctor stoppages 284 to 0 in ten simulated years, 45 to 0 in live play; decisions up about one point. Pins re-set. Filing: `claude/ko_tko_filing_2026-12-21.md` §4.
- **REAL-KO1** [2026-12-21, RULED by Van, NOT BUILT] Van: "real knock outs." Replaces the C45 KO-share fallback (merged KO/TKO column). Next: a sandbox of up to three candidates and one table. No KO-share number is ruled; the September KO ~22% is neither confirmed nor withdrawn. Moved ahead of world generation (Van: "im fine with moving it up the list.").
- **KNOCKDOWN-TARGET1** [2026-12-21, RULED by Van] "knocked dows shuold be in 30-40% of the fights, althought, if it came back 45, i may want to take that." Measured today: 4.88% simulated, 4.14% live. A result near 45% is brought to Van, not rejected. No rocked-moment target is set.
- **KO-TKO-FINDINGS1** [2026-12-21, MEASURED and READ] Knockdown and rocked rolls run only on a head hit of 12 or more damage. Ordinary strikes are scaled by the 0.24 damage dial and reached 12 in 2 of 3,476 fights; only bomb-channel hits from the flying knee, head kick, overhand and axe kick can. All 395 rocked events and 320 knockdowns in ten simulated years sit in the 1,182 fights with a 12+ strike. The 12 line was not moved when C45 halved the dial. Filing §2 and §3.
- **SUB-BAND2** [2026-12-21, RULED by Van] Live submission share band 19-26% ("19-26% will be the band as of now."), replacing 19-20% (2026-11-14). Live reads 19.94% to 22.96% across today's runs. Not said to apply to the simulated year, which reads about 16%.
- **CORNER-STOP-KEEP1** [2026-12-21, RULED by Van] Corner stoppages stay ("we can keep them."). They need two knockdowns and round 2 or later; none has fired in any run. Expect them once knockdowns rise.
- **DIAL-DEPENDENTS-RULE1** [2026-12-21, RULED by Van, PROCESS] When a stage changes a dial, its Gate 0 lists every fixed threshold that reads a value the dial scales, and counts how often each is crossed before and after. In `CLAUDE.md` Standing rules.
- **METHOD-MIX-TARGET-STATUS1** [2026-12-21, READ] The method-mix target (KO ~22, TKO ~16, SUB ~20, DEC ~40, bands of 5) is filed as Van's in the C44 baseline; P5-C, which owns it, is still STATUS OPEN with no met or missed note. Today: KO about 0.5, TKO 30 to 32, SUB 16 to 23, DEC 48 to 50. Van re-set SUB and knockdowns on 2026-12-21; KO, TKO and DEC bands are open.
- **TWO-ENGINE-COPIES-HAZARD1** [2026-12-21, cc-FOUND, NOT FIXED] `game_bridge.py` drops and re-imports `fight_engine` and `fight_integration`, leaving two copies of each loaded. Same source, same shipped behaviour; a test that sets a value on one copy does not reach the other, and the FULL-engine line does not show it. Which path uses which copy is not settled. Wants its own cleanup stage.
- **LEG-STRIKE-STOPS-OBS1** [2026-12-21, MEASURED, NOT ACTED ON] The leg-kick TKO dial ends 0.98% of simulated fights, on the D12 ruling. A further 2.03% end on an ordinary stoppage whose last strike was to the legs and read plain "TKO" (live 2.59%). Whether that is wanted is Van's call.
- **BLOOD-LINES-OBS1** [2026-12-21, READ, OPEN] With doctor stoppages off nothing reads the cut counter. One commentary line follows a tracked cut; the elbow "is bleeding!" lines and the "through the blood" lines do not. Van: "maybe take out blood talk cause its fake." Not ruled. Also unchecked: whether players see the literal prefix "[WINDOW · cut]".
- **KO-AWARD-LABEL-OBS1** [2026-12-21, TEN LOGS] The year-end award prints "KO OF THE YEAR ... via TKO" in every one of ten seeds' logs. Same labelling as KO-LINE-COUNTS-TKO-OBS1; to be settled with REAL-KO1.
- **HVY-ZERO-KO-OBS1** [2026-12-21, MEASURED, UNEXPLAINED] Heavyweights: 559 simulated fights, 34 knockdowns, 0 named KO; 0 of 82 live. They land 12+ strikes as often as lightweights. A trend from one set of worlds, not a finding.
- **SIM-LIVE-MIX-DIFF-OBS1** [2026-12-21, MEASURED, UNEXPLAINED] Simulated year against live play: submissions about 16% against 20 to 23%, decisions about 49% against 43 to 48%. Same engine path. Cause not known.
- **QUEUE-NEGATIVE-OBS1** [2026-12-21, RUN LOGS, NOT COUNTED] Lead-time queue lines show fights filed on a card one to three weeks before the card being built ("-1w" to "-3w"), in the opening weeks and at live week 26. Cards for live weeks 4 to 8 hold 0 to 3 fights at week 0. Not read in code.
- **KO-BUILD1 COMMITTED** [2026-12-22, `fcac73c`, NOT DEPLOYED] Real knockouts. A head strike's damage sets the knockdown chance from 1.0 damage up (was a 12 line); knockdowns only standing or in the clinch; a knockdown can put the fighter out cold (chance from striker power, damage, chin, health); standing head stoppages x0.1; leg-kick TKO threshold 6 to 10; rocked on its own line at 2.0. Ten live seeds, old to new: knockdown fights 4.7 to 34.0%, KO 0.95 to 21.15%, TKO 33.0 to 20.9%, SUB 20.6 to 19.2%, DEC 43.1 to 37.7%, leg-kick TKO 0.74 to 1.14%. Old behaviour restored byte-identical by the old dial values. Released by Van sending the commit prompt. Filing: `claude/ko_build_filing_2026-12-22.md`. Supersedes KO-TKO-P0 as the open item.
- **METHOD-MIX-BANDS-RULED** [2026-12-22, Van] "Ko 20 to 35  Tko 15 to 25  Sub 20 to 30  Rest can be decisions with rare draws"; "Let's add the decision never below 30%."; "yes to table." (working ranges: knockdown fights 30-40, KO 20-26, TKO 15-22, SUB 20-26, DEC 33-45, draws under 3; inside passes, outside the range but inside his band is reported, outside his band stops). Ranges are judged on live play; weight classes get a direction only (his "we can go with your recs.", as read by the architect seat and told to him). Replaces the 19-26% submission band of 2026-12-21 and the September mix.
- **RENDER-DEPLOY-071e726 ACCEPTED** [2026-12-21, deployed by Van 8:59:47 PM PST] Render runs `071e726b7e6fd7daf32b721b6234cb8cb63c567c`; DOC-STOP-OFF1 (`ea5dee6`) is live. Accepted 21:04 PST on the log gates and Van's after reading, "no stoppage" (no doctor stoppage in a new game's starting year). No before reading was taken on Render; how many events he read is not recorded. Existing-save check still owed. Filing: `claude/render_deploy_2026-12-21_071e726.md`.
- **SUB-LIFT1** [2026-12-22, OPEN, next stage, Van] "we can try to tune subs a little. the number of sub attempts and number of sub taps." and "if theres an easy fix there, ill be open to it." Live submissions 19.2% after KO-BUILD1 against his 20-30% band. First step is a read-only count of attempts and finish rate by style. A lift that reverses the November cut (Wrestler 0.45, Ground & Pound 0.4, Clinch Fighter 0.5, the 80+ skill floor) changes the SUB-RATE1 rulings and goes to him as such.
- **DIVISION-MOVE-LIMIT1** [2026-12-22, RULED "for now", Van] "we can lock in division move limit for now. there have been some close to 3 title holders in the present, but its rare, and its not worth time write now." One division per move; at most two belts at once; a career drifts further only one step at a time. What the live code allows today is not measured.
- **SIMULATE-FIGHT-COPY-OBS1** [2026-12-22, CODE READ, NOT MEASURED] `fight_engine.simulate_fight` carries its own leg-kick TKO ramp with a literal 6 (the narrated engine reads `FINISH_LEG_KICK_ACCUM_THRESHOLD`, now 10) and its two `apply_damage` calls pass no position, so they count as standing. Whether the game ever runs that loop has not been measured. Belongs with TWO-ENGINE-COPIES-HAZARD1.
- **CORNER-STOP-NEVER-OBS1** [2026-12-22, TEN LIVE SEEDS] Corner stoppages: 0 in 1,929 live fights after KO-BUILD1, with two knockdowns in a round (from round 2 on) reached 51 times across the ten simulated and ten live seeds. Van kept corner stoppages on 2026-12-21 expecting them to appear once knockdowns did. Why they do not fire: not read.
- **KO-COMMENTARY-UNMEASURED1** [2026-12-22, OPEN] KO-BUILD1 raised rocked moments about tenfold and several rocked and unanswered-shot thresholds 13 to 40 times. No commentary text was read in any gate. What the fight text now says about knockdowns, rocked fighters and knockouts is unchecked until a playtest.
- **HEAVYWEIGHT-KO-FLAT-OBS1** [2026-12-22, TEN LIVE SEEDS] Heavyweight KO share 21.9% against 21.1% for the other divisions in live play (23.4% against 19.8% in the simulated year). The ruled direction is that heavier divisions finish more by strikes.
- **FLAGS-OFF-CLAIM-FALSE** [2026-12-22, MEASURED] cc's reports from KO-SANDBOX2 through KO-BUILD1 Phase 0 state that the chin, power and composure wiring flags are off by default. FALSE: all three read True at run time in the simulated year and in live play (KO-BUILD1 step A).
- **SAVE-SLOTS-OBS1** [2026-12-14, NOT ESTABLISHED] — after the `fd0cf8f` deploy Van wrote "all slots were avialble." when asked whether an existing save still opens. Whether saves from before the deploy are missing is not known. Next step: ask Van; if a save is missing, read-only look at `/var/data/saves` handling and the user id the slots are keyed on.
- **SAVE-SLOTS-OBS1 — ANSWERED IN PART 2026-12-14 22:12 PST** [Van-reported: Render Shell listings and the Save / Load page; visitor ids left out on purpose] — No save was lost. The two save files from before the deploy are still in `/var/data/saves` with their dates (2026-12-13 05:02 UTC) and sizes (6,510,702 and 6,508,808 bytes). Van copied both to `/var/data/backup_20261214/` before testing. Tonight's browser is a different visitor: after one advance and a manual save to Slot 5, a third file (5,742,625 bytes, 2026-12-15 06:11 UTC) appeared under a different visitor id, and the page went on showing Slots 1 to 4 empty. NOT ESTABLISHED: why this browser was not recognised as the earlier visitor (Van could not confirm it was the same browser), and whether a restart or deploy makes the site forget visitors. Still OWED for the `fd0cf8f` deploy: the old save has not been opened on the new code. Observed, not acted on: at week 0 the Save / Load page shows no save button and prints "Start a new game to enable saving." with a game in progress; after one advance there was no autosave file for the new visitor; a save looks reachable only from the browser that made it (inferred from the file names; code read not done when this was written).

**FALSE AS WRITTEN rows from the 2026-12-11 filings** (one line each):
- **PACE1 REPORT.md P7/P9 columns FALSE AS WRITTEN** [filed 2026-12-11] — the P7 and P9 "One table" and "Share of total gain by source" columns in outputs/pace1/REPORT.md do not match outputs/pace1/table_data.json; disagreements enumerated at outputs/pace1/10_reconcile.txt:4-36 (per-cell table + agree? column).
- **PACE1 REPORT.md "rest weeks 0" FALSE AS WRITTEN** [filed 2026-12-11] — outputs/pace1/REPORT.md:180 reads "0 on every seed" for rest weeks; outputs/pace1/10_reconcile.txt:329-331 measures 12 / 18 / 17 per year on BASE seed 20261114 (47 of 156 = 30.1%).
- **PACE1 "coach kept for 156 weeks" (implicit) FALSE AS WRITTEN** [filed 2026-12-11] — the two successful extensions (wk 50, wk 76) did not keep the coach on staff for 156 weeks; last MC1b write is wk 77; outputs/pace1/10_reconcile.txt:318-320.
- **RATING-CENSUS1 REPORT.md A.2 seed 20261114 row FALSE AS WRITTEN** [filed 2026-12-11] — REPORT.md:60 reads `1 / 83 | 5 / 71 | 10 / 61.5 | 10 / 45.5`; outputs/rating_census1/tables.md:71-74 measures champion 82 / 1-5 78 / 6-15 60.0 / unranked 52.0 for the same seed.
- **RATING-CENSUS1 D.2 cause "integer-floor vs round" FALSE AS WRITTEN** [filed 2026-12-11] — outputs/rating_census1/REPORT.md:220-223 names integer-floor-vs-round as the mechanism; outputs/rating_census1/tables.md:185 has max |stored - computed| = 6 (larger than a 0/1 floor-vs-round gap), and 13 of 248 differences are positive (stored > computed; measured inline 2026-12-11 against outputs/rating_census1/data_20261114.json `ai_stored_vs_computed_ovr`). Floor-vs-round cannot produce those.
- **RATING-CENSUS1 "amateurs: none at week 0" FALSE AS WRITTEN** [filed 2026-12-11] — outputs/rating_census1/tables.md:69, :78, :87 record "amateurs at week 0: n/a: none"; ONE-RULER1b reaches `am_sys.amateurs.values()` and measures 802 / 798 / 812 per seed at week 0 (outputs/one_ruler1b/tables.md:86-88). The bridge surface the census used (`bridge.get_amateurs`) returned empty; the pool exists.
- **RATING-CENSUS1 "four styles never generated" FALSE AS WRITTEN** [filed 2026-12-11] — outputs/rating_census1/REPORT.md:143-145 says "Four styles ... (Karate, Judo, Sambo)"; three names are listed, not four.
- **ONE-RULER1 Section A weighted tables FALSE AS WRITTEN** [filed 2026-12-11] — the weighted gap-bucket table, A.2 weighted row, and A.3 (427 disagreements) in outputs/one_ruler1/REPORT.md came from outputs/one_ruler1/build_tables.py:97-106 joining RATING-CENSUS1's fight log by fighter_id against ONE-RULER1's wk-0 AI census; the two runs produced different fighter populations (67 of 914 fights had no match: `known-weighted: 847` at outputs/one_ruler1/tables.md:3). Re-measured in-process at outputs/one_ruler1b/tables.md:31-36 (flat 78.8% vs weighted 79.5%, 9 disagreements of 913).
- **Architect-to-Van 2026-12-10 "three layers give about 3 overall points a year" FALSE AS WRITTEN** [filed 2026-12-11, conversation, not a committed doc] — year-1 OVR change measured BASE +7, P5 +1, P7 +1, P9 +2 (outputs/pace1/table_summary.txt:7, :67, :127, :187). About 3 a year is not supported for the PACE1 harness fighter at any slowed rate.

**Added 2026-12-07 from PLAYER-CONTRACT1 Gate 0** (seed 20261114 only, one line each; filings outputs/player_on_ai_card1/REPORT.md + outputs/player_contract1/REPORT.md):
- **COACH-RENEW1** [filed 2026-12-07, SHIPPED d96b790 2026-12-10, ON PA at 189dcf0 (deploy #17, 2026-12-11)] — 52-week coach contracts; added extend_coach_contract (tier contract lengths, 104w cap, salary floors to market rate), POST /coach/extend, and Extend form on each staff card. Market-rate formula moved to a shared helper. Six gates PASS (three pinned arms unchanged; extend@wk50 keeps coach to wk60; unextended departs wk52; guards refuse bad input; save/load survives; Flask facility page renders + posts). Browser check done by Van 2026-12-10 (one click, head coach, 52w->78w). Filing: claude/coach_renew1_filing_2026-12-10.md.
- **FREE-AGENT-BOOKED1** [filed 2026-12-07, MEASURED on seed 20261114 only] — fighters with camp_id None and a booked fight: 11/212 at wk 40, 27/194 at wk 80, 41/216 at wk 120. One seed, a trend. Cause not measured. (outputs/player_contract1/REPORT.md §4)
- **CONTRACT-PENDING-FIGHT1** [filed 2026-12-07, MEASURED on seed 20261114 only] — a player fight already in `_scheduled_fights` still runs after the fighter is released. (outputs/player_contract1/REPORT.md §3 arm b wk 76)
- **CONTRACT-PROMPT1** [filed 2026-12-07, MEASURED on seed 20261114 only] — re-sign is player-initiated from the profile only; no decision prompt. (outputs/player_contract1/REPORT.md §2 C)
- **OFFER-RATE-LEAD1** [filed 2026-12-07, LEAD on seed 20261114 only] — one ordinary fighter accepting every offer: first fight wk 26; 4 fights in 78 weeks while in the player's camp. The report's 3.34/year includes post-release fights. (outputs/player_contract1/REPORT.md §6)

**New dockets from interim deploy 2026-09-07** (one line each; full context
in `claude/playtest_notes_2026-09-07.md` + `claude/interim_deploy_2026-09-07.md`):
- **PLAYER-CREATE1** (supersedes POWER1) — SHIPPED LOCALLY 4f50b78→1839545→64a879f, ON PA at 7555c35 (deploy #3, 2026-09-08, accepted on proof — filing `claude/deploy3_2026-09-08.md`). Prospect generator returns 19 stats with §4-derived style; player record gets style, _compute_ovr, at_signing; training/compare render 19. Seed-20260907 baseline MOVED to outputs/sm_inv/dump_20260908.json — the old dump is a pre-(a) world. Filing: claude/player_create1_filing_2026-09-08.md.
- **PLAYER-CREATE1 findings, none fixed** — PROSPECT-BONUS1 (5/9 draft prospects derive Balanced; balance-touching), OVR-FORMULA1 (AI OVR frozen at unweighted mean, player on _compute_ovr; pool bias −1.6), SETUP-OVR1, HARNESS-RNG1 (only the instrument's numbers are quoted), stale systems/game_start.py, G&P commentary string. Detail: filing §5. **OVR-FORMULA1 amendment (Van browser session 2026-09-15, post-deploy #5):** the ladder decorrelation is player-visible without any measurement. Lightweight ladder: champion 87 OVR, #1 75, #2 62, #3 80, #10 47, #11 70 — rating and rank are nearly uncorrelated on the page a player actually reads. Bantamweight: champion 79, the #1 who lost the belt to him 86 (successor rated lower than the fighter he beat for the belt). Same root as the filed north-star gap (AI OVR frozen at world-gen) seen from the reader's side, not the harness's.
- **TOKEN-HYGIENE1** (HALF DONE, HALF OPEN as of deploy #4 2026-09-11) — DONE: new PA API token lives in ~/.pa_token (chmod 600, outside git); deploy #4 read it inline as `T=$(cat ~/.pa_token)` — no shell log, no script file. Residual: the token IS in `curl` argv per call (visible to `ps` during the call); `-H @file` (curl reads header from file/stdin) closes that. OPEN: deploy.sh at repo root still carries the two literals (PA_TOKEN at :5 revoked/dead; DEPLOY_TOKEN at :8 git-pull webhook, status unknown, treat as live); both in git history. Two options: (a) rotate DEPLOY_TOKEN and rewrite deploy.sh to read from ~/.pa_token; (b) delete deploy.sh now that the API path is the standing procedure. SECRET_KEY still open — session cookies forgeable, warning fires at PA startup. Detail: `claude/deploy3_2026-09-08.md` §5 + `claude/deploy4_2026-09-11.md` §5. — 2026-12-13 CORRECTION: "both in git history" is FALSE AS WRITTEN for `deploy.sh`. `git log --all --oneline -- deploy.sh | wc -l = 0` commits (`outputs/git_pull_remove1/gates.txt` G0f): `deploy.sh` has never been tracked. The `DEPLOY_TOKEN` value is in history through `cage_dynasty_web/routes.py` only (introducing commit `4330e3a`, --all count 1; removed at `0e1115a` by GIT-PULL-REMOVE1). Whether the `PA_TOKEN` literal is in history: NOT MEASURED this pass. `claude/deploy3_2026-09-08.md:103` reads "If deploy.sh is tracked, both are in repo history." — the condition is named. `claude/deploy4_2026-09-11.md:217-218` reads ":8 (git-pull webhook; status unknown, treat as live). Both are in git history." — the condition is dropped. `deploy4` filing left untouched this pass.
- **WEEK-AXIS1** — (a) STAMP dcee687, (b) SEED 266e382 + BOOKER1 1ccefa0 + CHAMP-A 23c7599, (c) PREDICATE ada3955 — ON PA at 54e3b68 (deploy #4, 2026-09-11, API-driven, all 12 gates PASS, filing `claude/deploy4_2026-09-11.md`). R06 8→7→2→0 predicted by count and name ((b) only); R03 FP 0 in two runs + one confirm (before-count is process-dependent: 1 on dump_champ_2, 1/2/4/6/7 seen); T-4 0; pre-gen 0 diffs; render probe 0 violations across 3 fighters incl. multi-reign; Van's browser check on fresh save wk 1 PASS (Chan Sung Hong founding HW: 👑 founding + 🛡️ ×2 in-window + no post-reign badge; Pedro Lopes successor: 👑 + 🛡️ ×4 "4 defenses"; Denis Kuznetsov no reigns → no badges; card 61 = 9 fights). Filings `claude/week_axis1_b_filing_2026-09-10.md` + `claude/week_axis1_c_filing_2026-09-11.md` + `claude/deploy4_2026-09-11.md`. NEXT: (d) _recently_fought (measure first). FOUNDING-ROW2 open. VACATED-REIGN1 filed. CONSOLE-STARTED1 filed (deploy-side).
- **PREGEN-SPAN1** (queued after REMATCH-COOLDOWN1, own commit) — persist the pre-gen week span as its own bridge attribute (e.g., `self._pregen_span_weeks = _initializer.history_weeks` in new_game near :2388 alongside `_dfc_event_offset`), plus web_save/web_load round-trip and legacy-save fallback (missing key → derive from `_dfc_event_offset` under the current 1:1 pre-gen cadence assumption). Then `_weeks_since_fought` uses `_pregen_span_weeks` for the week SPAN and `_dfc_event_offset` only to classify the axis — two constants for two jobs. Retires the per-row `en != fw` guard filed under REMATCH-COOLDOWN1 (guard becomes redundant once span is authoritative). Filing pointer: `claude/rematch_cooldown1_filing_2026-09-14.md`.
- **HARNESS-RNG2** (tools; NOT blocking as of 2026-09-10) — live play is not cross-process reproducible: same code, seed 20260907 --weeks 14, two processes → 85/293 fighters differ in history length; pre-gen 0/1618. PYTHONHASHSEED=0 pair: 120 — hash salt is NOT the cause. uuid4-pinned pair: 52, but those runs took 47-57 min vs 5.6 (4,657 uuid4 calls per 2-week run cannot cost that) — wrapper slowdown UNEXPLAINED, so the 52 is not quoted. Third source unnamed (candidates: crc32(fight_id) → MC odds feeding a live decision; datetime.now in news). What IS process-stable: R06 pregen_to_live_seam = 8 in 7/7 runs across every perturbation, T-4, pre-gen rows, R10 histogram. Rule: a live-play count may gate a commit only if it was shown stable across ≥2 fresh runs on each side. HARNESS-RNG1's "process-stable" claim is pre-gen only.
- **LINEAGE1** — R05 FAIL 2 (Middleweight: reign[0].lost_to != reign[1].champion_id) in dump_stamp_a, uuidseed_1, hs0_1; PASS in dump_20260908, base_rerun, uuidseed_2, hs0_2 — identical code. A live belt transition INTERMITTENTLY writes an inconsistent lineage. "Engine bug, not harness noise" DOUBTFUL (2026-09-14, REMATCH-COOLDOWN1 ship): R05 sorts reigns per-division by `won_week` at `save_invariants.py:481`, a split-axis field — pre-gen reigns carry won_week 0..history_weeks, live-play reigns restart at won_week 1..N. All 6 violations across 3 dumps in the REMATCH-COOLDOWN1 arc pair a pre-gen-axis reign (won_week 0-19) with a live-axis reign (won_week 1-11), ordered wrong on the unified timeline. Count wanders 4 / 2 / 2 across post-fix run 1 / post-fix run 2 / pre-fix, and the wander lands on different divisions (Featherweight+Middleweight, Strawweight, Middleweight) — consistent with a comparator artifact keyed on which reigns happen to fall in which axis slot. NEW Gate 0: fix the comparator's sort to unified weeks (or split-axis + independent check) and re-measure BEFORE hunting an engine write path. The harness only makes it visible; that "visible" may be the comparator, not the engine. Original Gate 0 (diff FAIL vs PASS Middleweight belt_history) preserved as a fallback if the comparator fix leaves violations. Detail: `claude/rematch_cooldown1_filing_2026-09-14.md` §5.
- **VACATED-REIGN1** — two-store finding surfaced during (c) Gate 0: vacate paths (`game_bridge.py:4045-4053` injury, `:6926-6933` player choice) write only to `_title_history`; `BeltHistory` has no `vacate_reign` method (crown_initial_champion + title_changes_hands only), so `_belt_history` reign stays `is_active=True` until a successor is crowned via title_changes_hands. GATE (window FP): between vacate and successor-crowning, the ex-champion's next win in that division renders 🛡️ under (c)'s new predicate — because `belt_history` still reports the reign open. Not fired in dump_champ_2 (0 vacates on the harness; needs browser exercise). SKETCH (Candidate B, do NOT ship as-is): add `BeltHistory.vacate_reign(wc, week, event_name, method)` in world_init.py near `:607 title_changes_hands`; call from both vacate sites with `event_name=self._dfc_label(current_week)` so `lost_event_number` parses. OPEN ITEMS for the arc's Gate 0: (1) `is_active` in draft — BeltReign.is_active is a `@property` (world_init.py:531-534) returning `self.lost_week is None`, so writing lost_week auto-flips it; validate the sketch relies only on writing lost_week/lost_event/lost_to/lost_to_name/lost_method and does NOT try to assign is_active directly. (2) Print title_changes_hands behavior when called on an already-vacated reign — does the vacate's lost_week/lost_event get overwritten by the successor's, or preserved? Print the sequence on a synthetic reign before writing the fix. (3) Off-week `_dfc_label` collision — a vacate on `week % 3 == 0` gets the previous card's label; measure the frequency of vacates on off-weeks in a longer run (not just this seed) before deciding whether to shift to `current_week - 1` or accept the collision.
  STATUS 2026-10-17: SHIPPED 1791962 + 9418952 (b: event_name = card label) (local, not on PA — deploy #9 pending). Filing claude/vacated_reign1_gate0_2026-10-17.md §5. Spawned VACANT-FILL1, RETIRE-VACATE1 (filing §6). ON PA at 873b2a8 (deploy #9, 2026-10-19).
  Slice 3 TITLE-HISTORY-RETIRE1 SHIPPED 92bd7fa (local). Filing claude/slice3_title_history_gate0_2026-10-19.md. TITLE-KEYS1 CLOSED. BELT-HISTORY arc: all three slices on main; deploy #9 pending. ON PA at 873b2a8 (deploy #9, 2026-10-19).
- **BADGE-SEMANTICS1** — deploy #4 browser check (2026-09-11, Van): Jose Flores renders 6 🛡️ badges alongside a "5 defenses" text on the same profile page. The (c) predicate treats any in-window W as a defense; `was_title_fight` is not consulted, and `_convert_real_fighter` (game_bridge.py:7556) does not forward it to WebFighter anyway (ROW-SCHEMA1 dropped-keys list). Gate 0: print Jose Flores's raw fight_history rows including `was_title_fight`; confirm at least one in-window W is non-title (which the "5 defenses" count would exclude but the 🛡️ mark did not). Fix direction TBD — likely forward `was_title_fight` through _convert_real_fighter and add `and fight.was_title_fight` to the template's defended clause. Small, forward-only. Not fixed here.
- **RECORD-BOOK1** — deploy #4 browser check: on a fresh save with 9 founding reigns and ≥2 title changes, the "Most Title Reigns" and "Most Defenses" record-book sections render EMPTY while other sections populate. CONFIRMED on a second save (Van's post-deploy #5 browser session, 2026-09-15) — Jingliang Li's profile shows a founding Bantamweight reign, 1 defense, lost at CD 18, so the data provably exists but the record-book render doesn't reach it. NEW DETAIL: two different code paths, not one missing source. "Most Title Reigns" and "Most Defenses" render BLANK — no rows AND no empty-state string — while "Most Sig Strikes" / "Most Sub Attempts" / "Most Takedowns" correctly print "No records yet" at week 0. Blank vs "no records yet" means the two sections fail differently: the stat sections have a working reader that finds no rows and renders the empty-state; the title-reign/defense sections don't reach either their reader or their empty-state at all. Gate 0 unchanged (`grep -n "record_book\|Most Title Reigns\|Most Defenses" cage_dynasty_web/routes.py cage_dynasty_web/templates/records.html`), but now the fix touches two render paths, not one. Not fixed here. RULING (Van, 2026-09-18): a founding champion's awarded reign counts as a title reign in the record book and nothing else — not a win, not a defense, not a streak link. "Most Title Reigns" counts a founder at 1; "Most Defenses" counts post-crown title wins only; a founder who never defended shows 1 reign / 0 defenses. Consistent with FOUNDING-ROW2 (shipped 46c094f). Gates the BELT-HISTORY arc (RECORD-BOOK1 + BELT-LINEAGE1 + VACATED-REIGN1). The arc's tier is a Gate 0 OUTPUT, not an input: whether live-play title transfers reach both stores decides read-side vs write-path. Filed inline per the ruling-open note in claude/handoff_post_deploy6.md. ADDRESSED 6540d3c (2026-09-19): _get_title_records reads _belt_history; both cards populate at week 0 in harness. CLOSES on Van's PA browser check at deploy #7 — fresh save, week 0, both cards non-blank. CLOSED 2026-09-20 (display, deploy #7 PA browser PASS, filing deploy7_2026-09-20.md §k). Van's browser: 'Most Title Reigns' + 'Most Defenses' cards both populated at week 0; Teixeira 2x reigns cross-checks against Champions page lineage.
- **FOUNDING-ROW2 symptom (streak+1)** — deploy #4 browser check: founding champions show streak = wins + 1 (Fedorov 9-0-0 with 10W streak; Flores 6-0-0 with 7W streak). Non-founding champion Jenkins shows 9-0-0 / 9W streak correctly — his history has no founding row. Third confirmation of the same class as playtest note #9 "streak vs record" (Almeida 8-0-0 / 9W). Gate 0: `grep -n "win_streak\|_compute_streak\|current_streak" cage_dynasty_web/game_bridge.py` to find the streak computation; print whether it filters rows by `method != 'Inaugural Crown'` or `event_number != 0` (STAMP now stamps founding as 0) or `was_title_fight` (won't help — founding IS a title fight). HYPOTHESIS (unmeasured): bridge stores `wins`/`losses` from a separate counter that already filters founding; streak reads fight_history unfiltered. FOUNDING-ROW2 open under the older filing; this is a symptom to add there.
- **FOUNDER-LABEL1** — NEW 2026-09-19 (PA browser session). Profile reign card renders 'Won from Inaugural · Cage Dynasty Founding — <div> Championship · Inaugural Crown' for founders; won_from_name is None on founding reigns, so the template is substituting 'Inaugural' into the won-from slot. Template-only, fighter_profile.html. Once Champions page renders founders (25adadd) the same wording question applies there. One-line fix, own commit, not scoped.
- **COOLDOWN-CONSTANTS1** — _cooldown_weeks (~:15464) returns 0 for champions and all winners (Ship M2); COOLDOWN_CHAMPION=8 dead on the bridge path; COOLDOWN_WINNER=4 used only by SEED. Live gaps ≥4 only via booking lead time. R06's floor 4 is the instrument's, not the engine's; the seam is now stricter than live play (SEED's 4 = documented placeholder). Detail: filing §4.
- **DAMAGE-COOLDOWN1** (design, own arc) — Van 2026-09-10: winners should have cooldowns, derived from the fight (method, rounds, damage), not the result; today cooldown is a loser penalty. No medical-suspension mechanism exists (R07). Sequenced after playtesting the seeded opening cards.
- **TITLE-CADENCE1** (observation, measurement attached 2026-09-14) — a champion skipped for cooldown at wk 2 was not rebooked until wk 11; planned builder fires weeks 1-3 only, then lead-time booking (10-12w). Live title fights in 14 weeks 9→6 after CHAMP-A. REMATCH-COOLDOWN1 ship (eeff834): title fights 14w moved 6 → 10, stable across HARNESS-RNG2 (both runs of the census, seed 20260907). 10 OVERSHOOTS the pre-CHAMP-A 9 that CHAMP-A deliberately took to 6. Not tuned inside the fix on purpose — a threshold change bundled into a bug fix hides the engine behind the output. Own docket; scope the direction (settle to something between 6 and 10, or accept 10) before touching a threshold. Detail: `claude/rematch_cooldown1_filing_2026-09-14.md` §5.
- **OFFWEEK-CARD1** (waste, harmless) — initialize_card_pipeline builds week 1..3 with num_cards=3 hardcoded; week 3 is an off-week, its card (labelled "Cage Dynasty 62", colliding with week 2) is built then discarded at advance (:3782-3784). No rows reach fight_history (census 0 collisions).
- **ROW-SCHEMA1** — two-stage lossy fight_history pipeline. Stage 1: raw writes — live fight_history rows write `round_finished`, pre-gen writes `round`; live rows omit `weight_class`; both write `event_number` post-STAMP. Stage 2: `_convert_real_fighter` (game_bridge.py:7556-7568) cherry-picks 8 keys into WebFighter.fight_history — `opponent_name, opponent_id, result, method, round_finished, event_name, fight_id, week` — **DROPPED KEYS from raw rows**: `event_number`, `weight_class`, `was_title_fight`, `specialty_method`, `opponent_rank_at_fight`, `round` (pre-gen only). (c) PREDICATE added `event_number` + `weight_class` back to the cherry-pick because the template needs them; the other four remain dropped. Forward-only unification, own commit. Consider: emit the raw row unchanged (Dict-in Dict-out) instead of cherry-pick, gate the raw shape at the write sites.
- **PERF1** — local timing 1d8b4e1 vs b6e1d74 on one seed to make the PA hypothesis (start-game 11.5→31.1s, advance-week 16.1→32.3s, N=1 each) a measurement.
- **OFFER-SCREEN1** — playtest note #15: Fight Offers screen currently shows Risk/Reward at ★★★★★ both sides; add opponent archetype, 4-6 stat side-by-side (link Compare), last-3 results, MC odds, contract context.
- **DEVELOPMENT1 Gate 0** — playtest note #3: OVR dropped 67→63 in one week while every reported stat delta was positive; measurement first (dump 18 stats at wk0 and wk1, recompute OVR both ways). — CLOSED by PLAYER-CREATE1 (b): the drop was the wizard's roll target vs _compute_ovr at first advance (Gate 0 two-formulas finding); creation OVR is now _compute_ovr. Remaining DEVELOPMENT1 Gate 0 items unchanged.
- **at_signing player path** — playtest note #5: capture fires on AI signing, not on `setup_fighter`; player's own fresh fighter shows blank. — CLOSED by PLAYER-CREATE1 (b): _create_player_fighter now writes ovr_at_signing and week_signed (R12 PASS).
- **god-stat + nationality census** — playtest notes #6+#7: 11-of-19 stats at 95 on FLW champ (88 OVR); three fighters all "Brazil" nationality suggests country distribution may cluster (measure across saves before scoping). Height/reach clause promoted to HEIGHT-REACH1 (below); see that entry for the uniform-value finding + reconfirmation.
- **HEIGHT-REACH1** — height + reach are uniform across every fighter and every division. RECONFIRMED (Van browser session 2026-09-15, post-deploy #5) across two saves and every division sampled: bantamweight through heavyweight all render 5'10" / 72". Doubled-quote render on reach (`72""`) also persists. `world_init` never assigns per-fighter height/reach; the "Brazil, 5'10\", 72\"" trio in the original playtest note was not a sampling accident. Not fixed here.
- **PREGEN-BOOKING-SKEW1** — NEW, Van browser session 2026-09-15. In two saves on different seeds, the Record Book's "Most Fights" top five came ENTIRELY from ONE division — all Welterweight in the deploy-#5 save (2026-09-15), all Strawweight in the deploy-#4 save (2026-09-12). Different division each save, so this is not a fixed iteration order or a division-name filter. "Most Wins" and "Most Submissions" are spread across divisions in the same saves, so the skew is in BOOKING VOLUME, not fight outcomes — consistent with the pre-gen builder giving one weight class far more slots per event than the other eight. Player-visible on the record-book page (top-fights list looks broken because one division dominates it). Gate 0: count pre-gen fights per division across 2-3 seeds; print what selects the hot division (e.g., division rotation off a seeded index vs uniform-per-week). Not fixed here.
- **streak vs record** — playtest note #9: founding-title row counted in streak but not in record (Almeida 8-0-0 with 9W streak).
- **record-book stat keys** — playtest note #10: pre-gen fights carry no stat keys; "No records yet" for Sig. Strikes / Sub Attempts / Takedowns.
- **UI-strings batch** — playtest notes #8+#12+#13+#14: snake_case leaks in UI ("Fight Iq", "Bjj", "Kickboxing_coach", "calf_slicer", "General Mma"); Scout Report weaknesses as bottom-3 not absolute threshold; injury body-part vs technique mismatch ("Shoulder strain via calf_slicer"); coach corner generic; training focus label mismatch ("General Mma" vs "Sparring").
- **SECRET_KEY on PA** — 5b probe surfaced startup warning: `SECRET_KEY env var is unset` on PA, cookies forgeable. CLAUDE.md L1203-1206 already flagged the shape; this ships the env var.
- **Four dead fight_engine.py copies census** — root + interface/ + simulation/ + systems/. First three CLI-only (already Ship-1-queued); the 5th (`cage_dynasty_web/fight_engine.py`) stays. Reconcile with the pre-existing Ship-1 filing before `git rm`.
- **HARNESS-OUTPATH1** — `claude/tools/config_observe_harness.py` hardcodes output under `outputs/sm1/saveload1/`; PA-SMOKE1 wrapper had to text-sub the path. Fix: derive from CLI arg or env, its own single-purpose commit.
- **No dependency manifest** — repo has no `requirements.txt` / `pyproject.toml` / `Pipfile` / `setup.py`. PA's venv is out of git. Reproducibility docket.
- **ARCHIVE3** — CLOSED 1f1f08a (2026-09-09): Top-of-backlog (524 lines) moved verbatim to this file as the live board; CLAUDE.md 101,266 → 66,258 bytes. Second pass (KNOWN DEFECTS subsections, GOLDEN MASTER if superseded) not scheduled.

Full playtest context (all 19 items + measured/hypothesis-graded confirmations): `claude/playtest_notes_2026-09-07.md`.

**Gameplan dial state (live as of 2026-07-05):**
Four ships wired the aggression axis end-to-end: GAMEPLAN-WIRE1 (`ec78b3b`,
threading) → GAMEPLAN-DIAL-AGGR1 (`d1d927d`, engine behaviour, config B) →
BRIDGE-WIRE-AGGR1 (`0f3154b`, resolve stored gameplan in `_run_real_engine`)
→ AGGRESSION-NARRATION1 (`b97e7bd`, fight-open intent line). Live on PA.

Only the **aggression** axis is wired. The eight UI presets collapse to
three live behaviours today:

| Preset (routes.py:2213) | Aggression | Live behaviour |
|---|---|---|
| AGGRESSIVE, GNP, CLINCH | +1 | Forward — press-the-pace intent line + initiative +2 + pre-fight boxing/kicks +4 |
| BALANCED, TAKEDOWN, SUBMISSION, unset | 0 → None | Neutral — byte-identical to pre-wire, no intent line |
| MEASURED, DEFENSIVE | −1 | Patient — patience intent line + initiative −2 + pre-fight striking_defense +4 |

**Known debt from that collapse (queued, filed against future dials):**
- **RANGE dial** — separates TAKEDOWN and SUBMISSION from AGGRESSIVE-family
  and pulls GNP/CLINCH off the "≡ Go Forward" alias. Design memo:
  `outputs/gameplan_range_design1.md`.
- **finish-seek dial** — separates SUBMISSION from TAKEDOWN and gives DEFENSIVE
  its own posture distinct from MEASURED.
- Until those ship, the UI-vs-engine mismatch is real and documented:
  TAKEDOWN and SUBMISSION are placebo, GNP ≡ CLINCH ≡ AGGRESSIVE (same forward
  behaviour), DEFENSIVE ≡ MEASURED.

**Counter-window finding (also filed, do not misdiagnose as a Patient bug):**
The engine's counter-window logic keys on **fighting style** (Counter Striker,
Point Fighter, Sprawl & Brawl in the STRIKER_FAMILY at `styles.py`), not on
Gameplan and not on any trait. So a Patient MEASURED gameplan on a Muay Thai
or Pressure fighter does not activate a counter mechanic — patience is a
posture/output shift only. Do not tune counter values in response to
"MEASURED doesn't counter" reports; the mechanism lives elsewhere.

**Small logging debt (demote-to-debug):**
The 🎯 `[GAMEPLAN WIRE]` stdout print in `game_bridge.py:_run_real_engine`
(added by BRIDGE-WIRE-AGGR1 for the tier-2 live gate) still fires on every
non-neutral player fight. Useful during rollout — noise now that it's live.
Demote to a debug-guarded print (e.g. behind an env flag or a module-level
`_GAMEPLAN_DEBUG = False`) on the next `game_bridge.py` touch.

**Queued, not scheduled:**
- **Ship 1 — `git rm` the three orphaned CLI-era `fight_engine.py`
  copies (post-arc, filed 2026-07-12).** Full-tree hash compare on
  2026-07-12 proved 4 of the 5 stale `.py` copies are byte-identical
  PA-to-repo (no drift), and grep proved 3 of the 5 are genuinely
  unreachable — no code imports from them, in either the web tree or
  the CLI tree:
  - `/cage_dynasty/fight_engine.py` (root)
  - `/cage_dynasty/interface/fight_engine.py`
  - `/cage_dynasty/systems/fight_engine.py`

  The other 2 (`simulation/fight_engine.py` and
  `simulation/fight_integration.py`) are load-bearing for the CLI
  (`interface/cli.py`, `core/release_diagnostic.py`, four test files)
  and STAY. Whether to retire the CLI itself is a separate design call
  not part of this arc.

  **Deferred to post-arc for a specific reason**: the consolidation
  arc's premise is import-path stability. The `sys.path.insert` +
  force-delete hack in `game_bridge.py:190-199` exists specifically to
  beat root `/cage_dynasty/fight_engine.py`. Deleting that file
  mid-arc changes what the hack is defending against right before the
  file it protects gets relocated into. IMPORT-PATH-PROOF (`db15e3a`)
  has disarmed the concrete guard we need; the shadow file itself can
  wait five minutes post-arc.

  **PREREQUISITE** — reconcile PA's dirty root `fight_engine.py`
  before shipping this `git rm`. Root PA carries 11 manually-appended
  constants (see Known-hazards section "Root `fight_engine.py` on PA
  has 11 manually-appended constants — CONFIRMED REAL"). `git pull`
  has been tolerating this for months only because the repo copy
  hasn't changed. This `git rm` would be the change that makes git
  refuse — deploy would error mid-pull with "would overwrite locally
  modified file." Order of operations must be:
  1. PA console: `cd ~/cage_dynasty && git checkout HEAD -- fight_engine.py`
     (restores PA's copy to match repo state; the appended constants
     go into the diff we're about to make anyway)
  2. Local: `git rm fight_engine.py interface/fight_engine.py systems/fight_engine.py`
  3. Also clean the orphaned `.pyc`: after step 1, run
     `cd ~/cage_dynasty/__pycache__ && rm fight_engine.cpython-313.pyc`
     on PA console (pyc without matching source is inert but tidy)
  4. Local: single-purpose commit + `./deploy.sh`
  5. Confirm IMPORT-PATH-PROOF still names the `cage_dynasty_web/`
     copies (regression test, unchanged in this ship)
- **World-gen books EVERY event's main_event as a title fight
  (surfaced by Stage 0c golden-master fixture 2026-07-12).**
  Verified on seed=1000 world (60 events): 60 main_events, all
  60 title fights, **zero non-title main events in the entire
  simulated history**. `card_slot` is not broken — all five slot
  values (`main_event`, `co_main`, `main_card`, `prelims`,
  `early_prelims`) present in the harvest. This is genuine
  matchmaking behavior in `world_init.HistorySimulator`, not a
  generator bug.

  **Three separate concerns, one root cause:**

  1. *Probably a real matchmaking bug.* Real MMA promotions run
     ~4-6 title fights a year across ~40 events. Pre-gen giving
     the player a history where every event since Cage Dynasty 1
     was headlined by a championship bout makes the belt worth
     nothing — no scarcity, no build, no meaning. For a game
     whose north star is "the simulation made them care,"
     inheriting a world where title fights are the *default*
     is a world where the title does not mean anything. Fix
     candidate lives in `world_init.HistorySimulator._build_event_card`
     or its callees — title-fight booking discipline should be
     rank-gated + spacing-gated, not defaulted.

  2. *Real oracle gap for the consolidation arc.* Stage 0c
     fixture correctly reflects pre-gen population (that was
     the right call — synthetic populations produced the
     99% striker-vs-striker artifact this arc has been
     defending against). But the fixture has 800 modal + 15
     coverage 5R title fights and **zero 5R non-title mains**.
     If live-play's matchmaking booker produces non-title
     main events, that live code path is invisible to the
     oracle. Stage 2b could break it and every gate would
     stay green. **Check needed before Stage 2a**: does
     `card_builder` / `matchmaking` in live-play produce 5R
     non-title mains? If yes, add a small synthetic coverage
     cell (~3-4 entries, structurally constructed) to the
     fixture and regenerate. If no, close 0c as-is.

  3. *Independent gameplay finding.* The pre-gen belt-story
     work already filed as PRE-GEN WORLD COHERENCE epic
     (2026-07-11) intersects with this — belt-state consistency
     bugs surfaced on strawweight (fighter defending a belt
     he'd already lost, ladder disagreeing with reign records)
     probably compound with 60-events-of-title-fights driving
     lineage churn much higher than intended. Bundle both
     under the epic when it picks up.

  Do NOT fix any of these mid-arc. Consolidation is import-path
  and behavior stability first; pre-gen matchmaking is a
  substantive design touch and its own multi-session ship. File
  and hold.

  **Companion finding — pre-gen rest cadence is compressed** (measured
  2026-07-12 by Stage 0d A7 diagnostic). `world_init.HistorySimulator`
  DOES consult a cooldown gate: `_is_fighter_available` at
  `world_init.py:1737-1751` enforces `current_week - fighter_last_fight
  >= 4`. So "no cooldown at all" is false. But the floor is 4 weeks
  and it pins the distribution hard:

  ```
  seed=1000, HISTORY_WEEKS=60, 293 fighters, 289 with >=2 fights,
  1328 consecutive-fight gaps:

    min:    4        p10:    4     mode:   4  (301 hits, 22.7% of gaps)
    median: 7        mean:   9.22  p90:   20
    p99:   32        max:   45     gaps<4: 0  (floor enforced)
  ```

  **Measurement caveat — read before citing any of these numbers.**
  The 60-week window RIGHT-CENSORS the gap distribution. A fighter
  with a genuine 30-week layoff only registers a gap if BOTH fights
  fall inside the 60-week window; a fighter who fights at week 40
  and would have fought at week 70 shows NO gap at all (the second
  fight is outside the window). Long gaps are SYSTEMATICALLY
  UNDERREPRESENTED. The bias hits different stats in DIFFERENT
  DIRECTIONS:

  **SURVIVES the window (trustworthy):**
  - `mode = 4` — robust. Long gaps were never the mode; removing
    them can't change the modal value.
  - `301 gaps on the floor` — a raw COUNT, not a share. Censoring
    can only ADD unobserved gaps, never remove observed ones. So
    301 is a hard LOWER BOUND on the true count.

  **BIASED HIGH by the window:**
  - `22.7% (share of gaps on the floor)` — inflated, because
    censoring shrinks the DENOMINATOR (the long gaps that would
    dilute this share never get observed). True share is lower.
    Do NOT tune against 22.7%, and do NOT read a future drop in
    this share as improvement — it may be censoring arithmetic,
    not a better scheduler.

  **BIASED LOW by the window:**
  - `mean = 9.22`, `p90 = 20` — the missing long-tail gaps would
    pull both stats up. True distribution has a heavier right tail
    than these numbers show. Do NOT tune against 9.22 as if it
    were a clean measurement.

  The FINDING is unchanged: the scheduler is pressed flat against
  its minimum. But the numbers that PROVE it are the mode and the
  raw count, not the percentage. When 301 fights land on the
  earliest legal date, the scheduler isn't choosing — it's taking
  the first legal option every time. Same bug as 60/60 title-fight
  bookings: the "default" won.

  Real UFC cadence is typically 12-26 weeks between fights for
  active competitors. Pre-gen mode is 4 and 301 fights land on
  the floor. Bundle under the same PRE-GEN WORLD COHERENCE epic
  as the 60/60 bug. Do NOT fix mid-arc.
- **TWO-ENGINE CONSOLIDATION arc (HIGH, filed 2026-07-11).**
  `fight_engine.simulate_fight` (pre-gen path) and
  `fight_integration.simulate_narrated_fight` (live-play path) are two
  simulators with parallel exchange loops that have drifted since
  2026-06-14 (`d347de9` "all in fight_integration layer"). Same fighters,
  same seeds: pre-gen 26% finish rate vs live-play 98% on striker-vs-
  striker ⚠ **the "26/98" figures are FALSE — see full correction in
  "Key constants" section below.** Re-measured pooled 10-seed:
  42% pre-gen / 81% live-play on SxS (Δ +38.8pp not +72pp). Direction
  survives; magnitudes were pre-uuid-patch and unreproducible.
  FI has ~8 accumulator-TKO paths and ~6 style windows FE
  lacks; FE has an elbow-cut writer FI lacks. All simulation primitives
  (select_action, calculate_strike_damage, attempt_submission, etc.)
  are imported from FE by FI, so consolidation onto one simulator is
  feasible. Recommended direction: port FI-only mechanics into FE,
  retire FI's exchange loop, keep `NarratedFightResult` +
  `simulate_narrated_fight` as a decorator over
  `FightResult.event_log`. Multi-session arc. Full audit +
  step-by-step plan: `outputs/two_engine_consolidation_diag1.md`.
  **Do not tune finish rates before this ship** — any number tuned
  now has to be re-tuned twice.
- **PRE-GEN WORLD COHERENCE epic (HIGH, filed 2026-07-11).** World-init generates
  self-contradicting title histories that no live-play code path can fix. Read-only
  diagnostic first, then scoped ships. Three known threads:
  - **Belt-state consistency.** Strawweight evidence on a week-9 save: a fighter
    shown defending a belt he'd already lost per belt_history; two fighters both
    claiming the active title; ladder view disagreeing with the reign records.
    Suspected root cause: the post-gen `TITLE-TRANSFER-FIX1` (`5e4bbe1`, 2026-07-03)
    that closed the AI-champion-doesn't-lose-belt bug was never ported to the
    world-init generator — parallel unfixed copy in `world_init.py`. Also flagged:
    `_book_title_fight` (AI title-booking path) needs a rank-discipline audit
    (`is_title_eligible` / `find_title_challenger` exist in `matchmaking.py` but
    are dead-in-runtime for the web app; AI title-booking has its own separate
    logic that hasn't been audited against them).

    Partial fix landed 2026-07-11 (BELT-STORE-UNIFY1, `e6b8033`, forward-only):
    (1) belt-history writes are now correct for transfer / vacant / defense;
    (2) historical saves from before the ship still carry the fork — the
    strawweight evidence above was observed on a pre-ship save and remains
    representative of that state; (3) load-time reconciliation for existing
    saves is filed separately and remains open, per e6b8033's own
    commit-message deferral.
  - **Rematch rules parity.** Pre-gen opponent selection may not match post-gen's
    rematch discipline (16w hard minimum, 20w for title rematches, intervening-fight
    guard, contender-earned-title-shot guard — shipped `07491d1` 2026-06-22 for the
    live paths and mirrored into world-gen at that time, but re-verify given the
    belt evidence above).
  - **Timing/spacing.** Pre-gen fights sometimes cluster rather than realistically
    spacing across the simulated years.
  - Discipline: forward-only (only affects fresh saves). Diagnostic first — do NOT
    scope fixes cold. When picked up, this is a multi-session arc, not a single
    ship.
- **LIVE-PLAY MATCHMAKING backlog (HIGH, filed 2026-07-12).** Distinct from the
  PRE-GEN epic above — this is the *live-play* card-building surface, which has
  its own set of drift issues surfaced by CARD-PATH DIAG and PATH-B INTEGRITY
  DIAG on Van's session save (`bridge_50e1bdaa-..._slot2.json`, 3 events, wk1-3).
  Threads:
  - **Path A over-issues title fights.** `_build_card_for_week` stamps title
    fights on both `main_event` *and* `co_main` slots on every card the session
    generated (4 title bouts across 18 fights on 3 cards). Same underlying
    dysfunction as the pre-gen 60/60 title bug but through a different code
    path — cannot be closed by fixing world_init. Rank-gating + spacing-gating
    audit needed in `_build_card_for_week` and the card-slot title-flagging
    logic. Filed but not scoped.
  - **PATH-B-BOOKING1 (shipped as `8ecec6f`; previously framed
    "queued, scope locked" in error).** Deleted `_simulate_ai_fights_week`
    entirely — 548 lines, one production caller (pre-ship, `game_bridge.py:3617`), zero
    helpers reachable only from it (verified). Off week is honest: no
    fights, no card, no event numbering advance. Closed the class of Path B
    bugs (double-booking, per-fighter cooldown bypass, title over-issuance in
    the fallback path, absent card-summary telemetry) as one deletion. This
    supersedes the "Off-week semantics contradiction" note below.
  - **`_dfc_label` off-week collision closes as a byproduct of PATH-B-BOOKING1.**
    The function itself has 15 call sites (`_top_up_pipeline`, quarantine
    messaging, `_run_real_engine`, `_book_title_fight`, pipeline pop-loop, etc.)
    and **stays**. What dies is the specific collision instance: Path B minting
    an off-week event name via `_dfc_label(week)` after Path A had already
    named a card the same week. Prior in-conversation filing of this under
    PRE-GEN WORLD COHERENCE was mis-scoped — the collision is live-play, not
    world-gen. Any *other* `_dfc_label` collision (e.g. two pre-built cards
    landing on the same week) is separate and not addressed by PATH-B-BOOKING1.
  - **AVAILABILITY-DRIVEN CADENCE (multi-session, deferred).** Real successor
    to both the 3-week off-week rule *and* the per-fighter cooldown floor.
    Fighter availability (KO/injury pushes out, clean-decision win pulls in)
    would govern card frequency emergently instead of by calendar constant.
    Off weeks become weeks where too few fighters are available. Layoffs
    become story. Downstream of PATH-B-BOOKING1.
- **COACH-GRAPPLE-SPLIT1** — split the `grappling_coach` training bucket into
  distinct wrestling and BJJ archetypes. Sandman-grade fighter-identity work
  deferred from the 2026-07-03 coach arc.
- **Coach trait design deepening** — 16-trait system is now wired (post-Ship
  ac9a2a6) but under-tuned; some traits still don't produce visibly different
  fighter outcomes across a play session.
- **EC1 economy arc** — coach salaries are now differentiated by rating
  (post-CURVE1), giving budget vs. elite a real tradeoff. Downstream: fight
  purses, sponsorship depth, facility ROI curves.
- **FOTN full-fidelity scoring (unblocked, small).** Current FOTN badge reads a
  lighter subset of per-round stats. The full per-round data (sig strikes /
  takedowns / sub attempts / control time) already flows through
  `all_round_stats` on every engine result and is aggregated into `career_*`
  fields on `_fighter_data` — the plumbing that would have been a foundation
  ship is already built. Upgrading FOTN scoring to consume the full-fidelity
  slice is a small consumer change, not a plumbing project. See per-round
  persistence reframe below.
- **SUB-rate undershoot tuning** — see `memory/sub_rate_undershoots_2026-04-28.md`.
  Pre-verify still applies against the current engine-tuning arc before shipping.
- **Older Bug X items** filed pre-multiuser (Bug H, Bug C second path, Bug T, Bug Y).
  Re-verify each against current code before shipping — several may already be closed
  by the July ship cascade.

**Per-round persistence reframe (filed 2026-07-11):**
What looked like one big "per-round persistence project" (foundation-level, weeks
of work) is actually **two separate gaps wearing one umbrella**, and the larger
half is already built:

- **DONE (proven live):** sig strikes, takedowns, sub attempts, control time.
  Engine computes per-round via `RoundStats` (`fight_engine.py:621-660`), carries
  them as list-of-dicts on the result (`fight_integration.py:1815`, `.to_dict()`
  conversion → `NarratedFightResult.fighter1_stats`), and the bridge aggregates
  into `career_strikes` / `career_takedowns` / `career_sub_attempts` /
  `career_control_time` on `_fighter_data` via `_accumulate_career_stats`
  (`game_bridge.py:14981`) — called from all three fight-resolution paths
  (`_simulate_card_fights:13747`, `_simulate_ai_fights_week:14255`,
  `_run_real_engine:18069`). Verified on 2026-07-03 local `bridge_van_autosave`:
  114/287 fighters carry `career_strikes > 0`, top-5 all active at 78-98 strikes,
  Record Book renders full populated lists. **Foundation is complete for this
  half.** Consumers: Record Book (works), FOTN full-fidelity scoring (unblocked).
- **REMAINING (the actual gap):** finish position + specialty method label.
  These are NOT on the fight-record write path — CLAUDE.md's 2026-07-10 note
  on finish-composition already flagged this. Smaller, isolated instrumentation
  ship — persist finish position + specialty method label in
  `completed_events[].fights[]` in `_run_real_engine` /
  `_simulate_ai_fights_week`. Same file, same site, similar shape. Unblocks
  finish-composition measurement + the profile's specialty-method display.

Practical implication: do NOT scope FOTN scoring or Record Book granular stats
as "part of a foundation project." Both are one small consumer/plumbing change
away. Finish-composition remains the only genuine per-round instrumentation
ship on the board.

**Recently reconciled (closed):**
- **`get_fight_commentary` synthetic fallback is dead code — DEAD
  (falsified by arm-3 live harness, 2026-08-19).** Reviewer-originated
  inference from a folded read: the eng_result-extraction branch's loop
  had a `fight_result = fight` assignment (`game_bridge.py`, currently
  ~`:18057`) that was dropped in transcription, leading to the claim
  that `if fight_result:` at the synthetic-fallback branch could never
  fire and the synthetic fallback was never-executed dead code. Falsified live during COMMENTARY-STALE1
  gate design: a two-line harness (bridge instance, `_completed_events`
  populated with `fight_id` but no `_engine_result`, empty
  `_fight_commentary`) returned 6 synthetic lines starting
  `['=== ROUND 1 ===', '{Winner} and {Loser} touch gloves.', ...]`
  with `cached_after_call: True` in OLD bytes — direct empirical
  proof of reachability. Gate arm-3 then reproduced this in the full
  4-arm pack (OLD via `6b873c4` worktree, NEW via current fix). The
  synthetic block STAYS live under COMMENTARY-STALE1's shipped fix,
  now uncached; it remains explicitly EXCLUDED from the dead-code
  strip scope (see item 4 UPDATE in COMMENTARY-STALE1's SHIPPED block).
  Filed under Cleared-suspects so the "synthetic branch is dead"
  reading never gets re-proposed as a strip target. Two-line lesson:
  folded reads can drop assignments as easily as they drop
  references; verify branch reachability with a harness, not with
  code-inspection alone.
- **Record Book "No records yet" for granular stats — RESOLVED not-a-bug
  (2026-07-11).** Original symptom: sig-strikes / takedowns / sub-attempts
  categories showed the empty-branch placeholder despite the standard
  wins/KOs/subs categories rendering. Diagnostic traced the full pipeline
  end-to-end and found every layer wired: engine → carrier → aggregator
  → career fields → Record Book read → template render. Grep on the
  2026-07-03 local `bridge_van_autosave.json` confirmed 114/287 active
  fighters carry `career_strikes > 0` (top-5 all active, values 78-98);
  live PA save renders the full populated top-5 lists per Van's browser
  verification. The original "No records yet" reading was honest reporting
  on a thin/early save that hadn't accumulated enough live-play fights;
  it self-resolved as the world played out. Closed as not-a-bug. Also
  see the per-round persistence reframe above — this diagnostic bought
  the reframe that stopped a phantom "foundation project" from being
  filed.
- **"Do unranked fighters have a way to enter the ladder in live-play?" — YES,
  confirmed 2026-07-12 (LIVE-PLAY UNRANKED PIPELINE VERIFY).** Question raised
  during PATH-B-BOOKING1 scoping as a risk check against Option A (delete Path
  B). Read-only grep + save inspection confirmed the mechanism is present in
  Path A and fires in production:
  - **Booking mechanism** — `_build_card_for_week` has explicit unranked
    handling: `unranked_pool = [f for f in available if f.fighter_id not in
    ranked_ids]` (game_bridge.py:~16649) in the "1 ranked left" branch, scored
    via `_matchup_score` with a 75/25 competitive/step-up split (MATCHMAKING-
    ENFORCE1 constants). Delegates to `matchmaking.find_unranked_matchup`
    (unranked-vs-unranked, `matchmaking.py:1273`) and `find_ranked_matchup`
    (ranked-vs-ranked, `:1233`). Multiple callers, 12 "unranked" hits in
    `_build_card_for_week` alone.
  - **Promotion mechanism is score-driven, not slot-gated** — `matchmaking.
    calculate_ranking_score` at `:658` computes rank score from wins / losses
    / opposition quality; `game_bridge._update_rankings_after_fight`
    (`:13340`) fires after every fight regardless of ranked-vs-unranked pool.
    Sort at `:13413` produces the top-15 purely from score. Any win — even
    unranked-vs-unranked prelim — contributes to rank score, so an unranked
    fighter can climb into the top-15 through the normal pipeline.
  - **Verified live** — Van's session log wk1 shows 7 fighters emitting
    `📈 [RANKINGS] {name} {wc}: entered top 5 at #N` (Timothy Lewis FLY,
    Dennis Lee BAN, Kennedy Adesanya BAN, Scott Davis FEA, Wu Li LIG, +2).
    Ladder promotion pipeline fires in production. Not a theoretical
    mechanism — actively producing ranked fighters from the unranked pool.
  - **Consequence for PATH-B-BOOKING1**: Path B's unranked handling is not
    load-bearing. Deleting it leaves Path A's real unranked pipeline
    untouched. The "how does the ladder have a bottom rung" fear is
    unfounded — Path A has been the answer to that question all along.
- **Judo/Sambo coach bucket routes to wrestling** — JUDO-SAMBO-BUCKET-DIAG1
  (2026-07-05, `outputs/judo_sambo_bucket_diag1.md`) traced the outlier: the
  `_SPECIALTY_ALIASES` table sent `judo`/`sambo` to `clinch_coach` while every
  other consumer treated them as grappling/wrestler-family (style-inference,
  attribute weights, engine style bucket, gameplan bucket). Closed by
  JUDO-SAMBO-BUCKET-FIX1 (`bd38a2f`, 2026-07-05) — two-line alias change +
  matching hire-card banner. Legacy saves with judo/sambo coaches now train
  the takedowns/top_control stats the fighter identity implies instead of the
  clinch_control/clinch_striking stats every other system disagrees with.
  `COACH_TYPE_MIGRATION` display migration for existing coach labels is a
  cosmetic follow-up, not blocking.
- **Auto-load most recent save on landing** — filed as top-of-backlog #1 on
  2026-07-03; AUTOLOAD-RECONCILE1 (2026-07-05) confirmed the feature was
  already shipped at `484e7f8` (feat(session): auto-load most recent save
  on landing) between the elevation and the reconcile. AUTOLOAD-SAVE-DIAG1
  (`outputs/autoload_save_diag1.md`) traced the landing path end-to-end
  and verified guards hold: `dashboard()` (`routes.py:583-602`) gates on
  `bridge.game_started`, `get_newest_save_slot()`
  (`game_bridge.py:3133-3157`) picks by mtime scoped to
  `bridge_{user_id}_{slot}.json`, per-bridge `_lock` serializes `web_load`.
  Coverage note: autoload fires only on `/` — bookmarks to other routes
  (e.g. `/roster`) still bounce returning users to `/new-game`. Optional
  polish items (dead `require_game_started` decorator, corrupt-save flash
  message, hardcoded slot list) filed in the diag §7 but not blocking.
- **Matchmaking diversity / rematch prevention** — filed as an in-conversation
  concern 2026-07-04; MATCHMAKING-RECONCILE1 (2026-07-05) confirmed this is
  substantively closed by two prior ships: `07491d1` (2026-06-22) replaced the
  old 6w/12w recency-only cooldown with a 16w hard minimum (20w for title
  rematches) PLUS an intervening-fight guard (`_both_fought_since`) and
  contender-earned-title-shot guard (≥2 wins vs different opponents since last
  meeting), and mirrored the same guards into world-gen. `b3b16c8` (2026-06-27)
  added tiered rivalry heat bonus into `_matchup_score` (0/5/15/25/35 by heat
  30/50/70/90). Empirical on 2026-07-03 autosave: 99 unique pairs across 10
  events, only 2 pairs met twice, only 1 pair met three times, max = 3.
  Yesterday's investigation predated these ships and is stale.

  **⚠️ CORRECTION 2026-07-12 — this "substantively closed" verdict was WRONG
  for Path B specifically. The 16w rematch minimum + intervening-fight guard
  + per-fighter cadence discipline shipped in `07491d1` were added to Path A
  (`_build_card_for_week` → matchmaking helpers) and to world-gen. They were
  never wired into `_simulate_ai_fights_week` (Path B), which has its own
  soft, opponent-specific `self._recently_fought(f1, f2, weeks=4)` and no
  per-fighter cooldown of any kind.**

  **Measured against actual save data (PATH-B INTEGRITY DIAG, Van's session
  save `bridge_50e1bdaa-..._slot2.json`, wk3 Path B card):**
  - **6/6 consecutive-fight gaps under 4 weeks** on Path B (including 2 gaps
    of 0 weeks — same fighter booked twice on the same off-week card:
    Dieselnoi Fairtex main_event KO + prelim TKO; Usman Ngannou two prelims).
  - Path A on the same save: 0 sub-4w gap violations, matches the
    2026-07-03 autosave finding.

  The "4-week cadence gate exists and works" reading of MATCHMAKING-RECONCILE1
  was TRUE for the 2026-07-03 autosave because that save's data was harvested
  from a state where Path B hadn't yet fired an off-week card during the
  measurement window. As soon as an off-week landed with a healthy pipeline,
  Path B kicked in and produced the pattern documented above. The reconcile's
  denominator was Path A only. **Documented as FALSE for Path B, not quietly
  amended, because a wrong number sitting in the source of truth is worse
  than an uncomfortable correction.**

  PATH-B-BOOKING1 (LIVE-PLAY MATCHMAKING backlog above) closed this by
  deleting Path B entirely — the wrong cadence gate stops firing because
  the code that ignored the right one stops existing. Path A's cadence
  discipline stays untouched.

**Deferred low-priority cleanup:**
- Sub-bug O.1 — asymmetric round override at `fight_integration.py:1228-1229`.
  Bundle with any future `fight_integration.py` touch.
- Off-week semantics contradiction — surfaced in TITLE-TRANSFER-DIAG1. Off weeks
  discard the pipeline card but the fallback path (`_simulate_ai_fights_week`)
  still generates fresh AI fights, contradicting the "no event" print.
  **Escalated 2026-07-12 from "design call" to real correctness bug** — the
  fallback is now known to double-book fighters and bypass every cooldown gate
  (see PATH-B INTEGRITY DIAG on Van's session save: 4 duplicate-fight-instances
  on wk3, 6/6 gaps under 4w). Answered by PATH-B-BOOKING1 in the LIVE-PLAY
  MATCHMAKING backlog above.
- `card_builder.calculate_matchup_score(is_rivalry=False)` param is dead — no
  caller passes it (game_bridge's `_matchup_score` adds `_rivalry_heat_bonus`
  on the returned score instead). The 12.0 flat rivalry bonus at
  `card_builder.py:348` never fires. Small cleanup, no behavior change.
- Empty-main_card residual rate ~10% of events (1/10 on the 2026-07-03
  autosave). `CARDSLOT-BACKFILL1` (`222a502`, 2026-07-03) cosmetically promotes
  a top-scoring prelim into MAIN_CARD when it routes empty, so the visible
  symptom is masked. Root cause (main_card score threshold ≥55 misses on
  thin-week candidate pools) is unaddressed. Design call, not a bug — either
  loosen threshold, thicken matchmaking density in thin weeks, or leave the
  cosmetic backfill as-is.
- **Finish-composition data instrumentation (filed 2026-07-10, re-scoped
  2026-07-11).** The narrative-feel question ("does every finish read as
  back-mount GnP?") is unmeasurable from the save today: finish position
  isn't persisted and specialty method labels collapse to bare
  KO/TKO/SUB/DEC before write. If finish-composition ever needs measuring,
  it's an instrumentation ship — persist finish position + specialty
  method label in the `completed_events[].fights[]` write path in
  `_run_real_engine` / `_simulate_ai_fights_week`. Until then it's a
  Van-eyeball call on narrated fights, not a data question. Note: this
  is the **only genuine per-round persistence gap remaining** post-reframe;
  the sig-strikes/takedowns/sub-attempts half is proven live. See the
  per-round persistence reframe under Top-of-backlog.
- **HANDOFF-TRANSPORT1** — 51 filings live in the claude.ai project store with no verified repo copy. Project store is write-only in practice: API-written docs have no file-upload entry and no download path; the only readback is architect-thread transcription (proven 2026-09-15 at 7d789d0). Decide: reconcile (transcribe each, hash-file per copy, one commit per batch) or accept them as project-only history. Forward-only — no bulk backfill without a per-file hash gate, since transcription is the only available transport and it cannot self-verify.
- **INDEX-COMPLETENESS1** — 21 files under `claude/` are absent from CLAUDE.md's library index (measured 2026-09-15): deploy5_2026-09-15, handoff_post_rematch_cooldown1, fight_model_p3_scope_v0_1 (the disk-canonical P3 board, peer-declared in backlog.md line 3), the six fight_model_* docs, three handoff_*, three stamina_* scope docs, three dated notes docs, two specs, post_c13_sequencing. cc Reads filings on demand via the index, so an unindexed filing is unreachable to it. This already produced a wrong call: a CLAUDE.md grep for fight_model_p3_scope_v0_1 returned zero hits and was read as the reference being stale, when the cause was the index gap. Decide whether the index is a manifest (index everything, add a pre-commit check) or a curated sample (say so in its header) — and state the ordering rule or record that there is none. Forward-only.
- **DRAW-SEMANTICS1** — UPGRADED 2026-09-16 (deploy #6 browser session). Prior filing (from FOUNDING-ROW2's lose_streak gate, 2026-09-15) recorded `result='L'` for BOTH fighters on a draw sample (Emil Lindqvist row, canonical dump). Van's browser session found the OPPOSITE direction on the CANONICAL live surface: Emeka Usman fight history row shows `result=WIN, method=DRAW`, Cage Dynasty 46 vs Charles Baker; record 4-3-0 (zero draws in header); finish breakdown reports "By DEC 3" against two actual decision wins — the draw counts under DEC WINS. The two samples CONTRADICT: Lindqvist vs Suzuki (CD15, dump) carried result='L' on BOTH rows; Usman vs Baker (CD46, browser) carried result='W' on Usman's row. Same pre-gen path, two encodings. Resolving that is Gate 0 — print Baker's row and the draw write path before scoping anything. No fighter on any player-visible surface in a fresh save carries a draw in their record; the D column appears permanently zero. Also `most_fights = wins + losses` (record book, game_bridge.py:14822) omits draws: 8-2-2 shows 10 fights. North-star hit: a career arc of "loss, draw called Battle of the Ages, another loss" reads to the engine as a loss for both fighters or a win for one, depending on which encoding fired — never as a draw; every downstream result-keyed reader mis-counts. Same shape as FOUNDING-ROW2 — one encoding decision leaking into every downstream reader. Engine-tier, write-path, forward-only. Gate 0: grep every `result == 'L'` and `result != 'W'` reader; enumerate which player-visible surfaces / morale / news / matchmaker paths mis-count draws. Filed as observation; not addressed. Detail: `claude/deploy6_2026-09-16.md` §5.
- **BELT-LINEAGE1** — NEW, deploy #6 browser check (2026-09-16). Champions page Lightweight lineage reads "0 Title Changes / 1 Total Reign" and labels Machado "Inaugural Champion at Season Opener" — but Machado's own profile shows he won the belt from Steven Thompson at CD59. Thompson's reign is invisible on the Champions page. Same two-store shape suspected as RECORD-BOOK1 (blank record-book sections) and VACATED-REIGN1 (belt_history vs _title_history diverge on vacates). Three-in-one arc candidate: consolidate RECORD-BOOK1 + VACATED-REIGN1 + BELT-LINEAGE1 under one belt-history-render unification. Detail: `claude/deploy6_2026-09-16.md` §5. Gate 0 (2026-09-18, claude/belt_history_gate0_2026-09-18.md): pre-gen writes _belt_history only (world_init.py:3588); live transfers write both (game_bridge.py:15801-15900); Champions page (:15907), record book (:15112) AND HOF score (:4393) read _title_history and never see a pre-gen reign — every pre-gen champion has been HOF-scored at zero reigns. Machado at CD59 was the pre-gen champion at kickoff; "Inaugural at Season Opener" is the synthetic seed at :15910-15929 firing on an empty store. Profile reads _belt_history and renders pre-gen + live correctly (Liu Xiaolong control). RECORD-BOOK1 blank-at-week-0 is the same empty store; moot once populated. RULED (Van, 2026-09-18): single canonical store, _belt_history. Slice 1 = three single-purpose repoint commits (two display tier, HOF engine tier with before/after HOF measurement); slice 2 = VACATED-REIGN1 vacate_reign on BeltHistory, both vacate sites (:4058, :6939) call it; slice 3 = retire _title_history writes once no reader remains. RULED (Van, 2026-09-18): yes — a founding reign is a reign for HOF, same as the record book. The 25/reign coefficient is UNTOUCHED in the repoint commit; whether it is right is unmeasured (every HOF score to date counted pre-gen reigns at zero). The repoint's before/after measurement — inductees crossing 60 before vs after on a fresh world advanced one season, and each inductee's reign-share of score — is what decides whether a HOF-TUNE docket exists. SLICE 1 PROGRESS (2026-09-19): commit 1 CHAMPIONS-PAGE1 25adadd, commit 2 RECORD-BOOK-REPOINT1 6540d3c — both pushed, NOT on PA (PA at 46c094f). Commit 3 (_compute_hof_score, engine tier, before/after HOF induction measurement) OWED. Before-evidence on PA fresh save 2026-09-19: Gadjiev profile shows two Featherweight reigns (founder, 6 defenses, lost CD42, regained CD47, 1 defense) while Champions page shows one reign 'Inaugural at Season Opener', 0 defenses; Lopez 7 defenses on profile, 0 on lineage. Harness after-evidence seed 20260918: Adesanya two Bantamweight reigns (won CD16, lost CD51, regained CD58) now tops Most Title Reigns; Garcia two Middleweight reigns on lineage. Deploy #7 carries both commits; runtime diff set = cage_dynasty_web/game_bridge.py only. DISPLAY HALF CLOSED 2026-09-20 (deploy #7 PA browser PASS, filing deploy7_2026-09-20.md §k). Van's browser: Champions/Lightweight chains Teixeira founding → Allen → Teixeira current, no 'Season Opener,' 3 total reigns; cross-checks against record book. HOF-reader half (_compute_hof_score at :4388) remains open — closes on BELT-HISTORY slice 1 commit 3. Slice 1 COMPLETE 2026-09-21 (CHAMPIONS-PAGE1, RECORD-BOOK-REPOINT1, HOF-REPOINT1 — see git log); not deployed. Next: slice 2 VACATED-REIGN1 (BeltHistory.vacate_reign; vacate sites :4058, :6939), then slice 3 retire _title_history writes. Filing: handoff_post_slice1.md §7.
- **RECAP-STALE1** — NEW, deploy #6 browser check (2026-09-16). Week 4's weekend recap re-displayed Week 2's card verbatim — CD62, Tashkent, all eight fights, same results. CD63 never appeared; CD64 showed at week 6. Finance ledger confirms weeks advanced. Isolated to the recap render, not the underlying week counter. Player-visible template/display issue. Gate 0: find the recap render path (grep for "weekend recap" / "recap" in routes.py + templates); print whether it reads a stored last-recap variable or computes from the current week index. Detail: `claude/deploy6_2026-09-16.md` §5.
- **HISTORY-CAP1** — NEW, deploy #6 browser check (2026-09-16). Fight history appears capped at 10 rows on the profile page. Tsarukyan profile states "11 fights" in the record header but lists only 10 rows in the history table. His first reign claims 6 defenses against 5 visible wins in that window. Display-tier cap suspected. Gate 0: grep templates/fighter_profile.html for `[:10]` / `limit(10)` / any Jinja slice on fight_history. Detail: `claude/deploy6_2026-09-16.md` §5.
- **GOAT-SORT1** — NEW 2026-09-20 (deploy #7 PA browser session). Rankings GOAT top 10 display order does not follow displayed pts (93, 93, 90, 95, 98, 78, 55, 65, 71, 83) or wins; identify sort key; pre-existing vs 46c094f..4e72bab unknown — Gate 0 is `git diff 46c094f..4e72bab -- cage_dynasty_web/game_bridge.py | grep -i goat`.
- **HOF-TUNE1** — NEW 2026-09-21 (HOF-REPOINT1 harness, seed 20260921 week 26): 56/290 fighters ≥ HOF_THRESHOLD 60 with 43 of them holding zero reigns in either store; only 7 retired. Threshold is the lever, not 25/reign. Do not tune until a multi-season world is measured (year-end sweep never ran at week 26). Detail: handoff_post_slice1.md §7.
- **TITLE-KEYS1** — NEW 2026-09-21: belt store 9 keys vs _title_history 8 keys (missing Heavyweight) in the seed-20260921 week-26 save; belt initialized eagerly at world_init.py:611, _title_history lazy at game_bridge.py:15807-15808 on first write. Writer guards missing keys at :15807; readers at :4058/:6940 use `.get(wc, [])` — no crash hazard. Write function `_record_title_result` at :15765: key-init at :15807-15808 fires on any call (change OR defense); defense branch at :15882 only mutates `history[-1]["successful_defenses"]` if `history and history[-1].get("is_active")`. A live defense by a pre-gen champion (whose reign lives only in _belt_history) therefore inits the key without appending — the 8-empty-lists fingerprint. If defense writes init the key without a row, _title_history drops every defense by a pre-gen champion until slice 3 — the record-book defenses gap by another route.
  CLOSED 2026-10-19 by 92bd7fa.
- **RECORD-BOOK-STATS1** — NEW 2026-09-20 (deploy #7 PA browser session). Duplicate of playtest note #10 (pre-gen fights carry no stat keys) and the 2026-07-11 reconciled-closed entry. Single open design question: should pre-gen rows carry per-round stats? Decide after slice 3.
- **DEPLOY-GATE-REF1** — NEW 2026-09-18 (post-deploy #6 read-only audit). Three defects in the standing deploy procedure, all measured, none of which bit deploys 5 or 6 — verified retroactively: `git show 46c094f:cage_dynasty_web/game_bridge.py | shasum -a 256` = 106e11af… (matches deploy6 filing L42-43); `git show 6d7abc2:…` = f8a684d3… (matches deploy5 L166-167). (1) REFERENCE: spec (deploy5 §1 L60-61) says hash "the local committed copy"; practice (deploy5 L167, deploy6 L43) hashes the working-tree path. A local uncommitted edit would pass the gate vacuously. Forward rule: hash `git show <newPA>:<path>`, never a working-tree path. (2) SCOPE: the file hashed is chosen by habit (game_bridge.py), not by the diff. Correct-by-coincidence for both deploys (46c094f and 9faeba8 each touched game_bridge.py as their only runtime file). Forward rule: hash every runtime file in `git diff --name-only <prevPA>..<newPA>` (exclude claude/, *.md); docs-only deploys hash zero runtime files and the pull-transport check (game_bridge.py) becomes its own explicitly-labelled line. (3) IMPORT-PATH never gated: CLAUDE.md L682-686 calls IMPORT-PATH-PROOF (db15e3a, 2026-07-12) "the standing regression test" for the dirty root fight_engine.py PA carries (` M fight_engine.py` in both deploy 5 and 6 pre-states). It has run once. `grep -i "import.path\|__file__" claude/deploy5_*.md claude/deploy6_*.md` → zero hits. Mechanism (game_bridge.py L218-247): module-load stderr print of `sys.modules["fight_engine"].__file__` and `fight_integration.__file__`, lands in server.log per uWSGI spawn. Forward rule: extend step 6c's existing server.log fetch — grep both `[IMPORT-PATH-PROOF]` lines from the POST-reload spawn and assert each equals its expected `/home/vandopegaming/cage_dynasty/cage_dynasty_web/…` path exactly. TRAP: the diagnostic prints ✅ with `?unknown?` when the module isn't in sys.modules under that name — assert the path, not the emoji. THEN, once the gate has passed in-app once: reconcile the ghost via console `git checkout HEAD -- fight_engine.py` (already prescribed by CLAUDE.md L687-699 as a Ship 1 prerequisite), and drop ` M fight_engine.py` from the expected pre-state. Keep `?? outputs/sm1/` as expected until DUMP-PROVENANCE1 rules. Procedure of record currently lives inside deploy5's filing (history, uneditable by rule) — needs a disk-canonical home: `claude/deploy_procedure.md`, indexed, filings point at it. Forward-only. Not engine-touching; the checkout on PA is a live-filesystem touch and stops before execution. v1 LANDED 9b69d3f (2026-09-18) at claude/deploy_procedure.md, indexed CLAUDE.md L1174; deploy #7 follows it. v1.2 candidates — see deploy7_2026-09-20.md §g, two items: (a) step 3 as written STOPs on any ` M` line, but ` M fight_engine.py` is the expected pre-state (deploys 5 and 6) until the checkout this docket prescribes AFTER step 10 — circular as written; reword so the ghost line is tolerated drift until retired and any other ` M` is a STOP. (b) The gate-count paragraph explains 10→13 but not deploy4's 12; state what is being counted. Steps 5 and 6 are actions, not gates: eleven gates, not thirteen. Deploy #8 (2026-09-22) added four v1.2 candidates — deploy8_2026-09-22.md §5; step 11 baseline gap bit (§4a).
- **NAME-COLLISION1** — NEW, deploy #6 browser check (2026-09-16). "Steven Thompson" and "Stephen Thompson" are distinct fighters, both in Machado's history four events apart. Two possibilities: intentional (real MMA has near-miss surnames) or name-generator bug (should dedup on edit distance). Confirm which is intended before scoping. Detail: `claude/deploy6_2026-09-16.md` §5.
- **DIVISION-GENDER1** — NEW, deploy #6 browser check (2026-09-16). Karolina Grabowski ranked #1 Welterweight, contested the title vs Piotr Jedrzejczyk. Mixed-gender division. Confirm whether intended before scoping any fix or new-division split. Detail: `claude/deploy6_2026-09-16.md` §5.
- **HARNESS-ENV1** — NEW, filed 2026-09-15 (surfaced during FOUNDING-ROW2 item 1 investigation). Under `save_invariants`'s `_harness_env`, bare `import fight_engine` resolves to `systems/fight_engine.py` (CLI dead copy) instead of `cage_dynasty_web/fight_engine.py` (web copy). Consequence today: `FULL_ENGINE_AVAILABLE=False` locally when running save_invariants; PA's wsgi.py setup puts `cage_dynasty_web/` at sys.path[0] and gets `FULL_ENGINE_AVAILABLE=True`. The `sys.path.insert(0, ...)` loop in `claude/tools/_harness_env.py` is not idempotent against pre-existing script-dir / PYTHONPATH entries; historic dumps in `outputs/sm_inv/` were generated when the environment resolved bare imports to the web copy (likely different invocation shell at generation time — PYTHONPATH, CWD, or `-m`). Not fixed. Existing dumps are real-engine (per DUMP-PROVENANCE1 sweep); new dumps produced by today's shell are fallback until fixed. Own docket. Detail: `claude/deploy6_2026-09-16.md` §5. Gate for a real-engine harness world is world_init.FULL_ENGINE_AVAILABLE, not fight_engine.__file__ — the latter passed on a fallback world 2026-09-18 while fight_integration's shim had latched onto systems/fight_engine.py. Workaround that worked: prepend cage_dynasty_web to sys.path[0] before any project import (outputs/belt_history/gate0_harness_v2.py).
  2026-10-19: save_invariants prints SIMULATION-SHIM FAILED (Gameplan import) alongside a success line — slice3 filing §5.
- **DUMP-PROVENANCE1** — NEW, filed 2026-09-15 (surfaced during FOUNDING-ROW2 item 1 investigation). `save_invariants` dump format records `seed, weeks, mode` but not `generating commit`, `timestamp`, `command line`, or `FULL_ENGINE_AVAILABLE` state at generation. Measured on `outputs/sm_inv/dump_20260908.json`: top-level keys are `['belt_history', 'fighter_data', 'fighters', 'gen_fighters', 'meta', 'mode', 'player_camp_id', 'seed', 'weeks']`; `meta = {'week': 14}`. The DRAW/method-distribution test is the interim retroactive classifier — fallback worlds have 0 DRAWs and ~18% KO; real-engine worlds have DRAWs and KO ≪ 18%. Sweep 2026-09-15: 21 save_invariants dumps in `outputs/sm_inv/` real-engine; 4 `/tmp` session dumps real-engine; 2 `outputs/sm1/saveload1/scratch_saves/bridge_van_sl1t2_r*.json` fallback (predate `_harness_env`). Add generation-provenance field so future dumps carry it inline. Detail: `claude/deploy6_2026-09-16.md` §5. Gate 0 result (2026-09-18): outputs/ is 784M, 602M of it cited by filings; the running app does not write there; PA deploys via git pull. Wholesale tracking is out. Shape: a hash manifest generated from claude/*.md citations. Not scoped.
- **REMATCH-COOLDOWN1** — CLOSED 2026-09-16. Shipped `9faeba8` (2026-09-14 commit), ON PA at deploy #5 (2026-09-15 `6d7abc2`) and deploy #6 (2026-09-16 `46c094f`). Van's browser check on fresh save 2026-09-16: Tsarukyan def. Nicholas Bailey at CD62 (live-play, week 2) having beaten him at CD49 (pre-gen) — structurally impossible pre-`9faeba8` (raw `current_week - fought_week` returned large negative on pre-gen rows, cooldown gates blocked). Filings: `claude/rematch_cooldown1_filing_2026-09-14.md`, `claude/deploy5_2026-09-15.md`, `claude/deploy6_2026-09-16.md` §4. Owed browser check delivered; docket closed.
- **FOUNDING-ROW2** — CLOSED 2026-09-16. Shipped `46c094f` (2026-09-15 commit), ON PA at deploy #6 (2026-09-16). Canonical filtered streak walkers (`_win_streak_from_history` / `_longest_win_streak_from_history`) unify five consumers; retirement-news reader at :11416 switched to canonical (removes ratchet dependency). Van's browser check on fresh save 2026-09-16: Piotr Jedrzejczyk founding Welterweight champion 9-0-0 shows streak = 9 (pre-fix: 10); all five rows on both streak boards satisfy streak ≤ wins; Tsarukyan 10-1-0 correctly shows active=4 post-loss reset. Retirement-news reader fix means the same is true for any founding champion who retires — surfacing depends on retire trigger. Filing: `claude/deploy6_2026-09-16.md` §4. FOUNDING-ROW2 symptom (streak+1) row at L25 is the closed docket's genesis observation.
- **COOLDOWN-CONSTANTS1 / TITLE-CADENCE1 — corroboration 2026-09-16** (deploy #6 browser check). Piotr Jedrzejczyk's inaugural Welterweight reign shows 9 defenses across 9 pre-gen wins — every fight of his career was a title fight. Week 6's live card was #13 vs unranked main event with six unranked prelims, two weeks after two title fights. Consistent with the champion-metronome pattern COOLDOWN-CONSTANTS1 flagged and the "title cadence bunches then droughts" pattern TITLE-CADENCE1 captured. Not new; corroborates existing dockets. Detail: `claude/deploy6_2026-09-16.md` §5.

## Defects — open (moved from CLAUDE.md, ARCHIVE4 commit 2, 2026-09-23)

OPEN at 3896da9: no `_eng = None` initializer exists; live sites cage_dynasty_web/game_bridge.py `_eng = _simulate_narrated_fight_fn(` ×2 (13981, 17850 at 3896da9). Anchor by symbol, not line.
### `_eng` UnboundLocalError at `game_bridge.py:13816` — one bad fight cascades [filed 2026-07-13]

`cage_dynasty_web/game_bridge.py:13633-13816` — the Path A fight loop:

```python
if FIGHT_ENGINE_AVAILABLE:
    try:
        # ... setup ...
        _eng = _simulate_narrated_fight_fn(fa1, fa2, ...)     # :13633
        # ... commentary storage, winner/loser derivation ...
        winner = f1 if _eng.winner_id in (...) else f2         # :13725
        # ...
    except Exception:
        # Fallback: set winner/loser/method/rnd via score-based path
        winner = f1 if f1_s >= f2_s else f2                    # :13744
        # ... but _eng is NEVER bound here
# Later, OUTSIDE the try/except:
_specialty = canonical_specialty_method(
    getattr(_eng, 'method', '') or method,                     # :13816
    _eng_sub_type,
)                                                              # UnboundLocalError
```

When `_simulate_narrated_fight_fn` at `:13633` raises, the `except`
at `:13741` catches it and builds a score-based fallback (sets
`winner/loser/method/rnd`). **But `_eng` is never bound in the except
path.** The downstream line at `:13816` reads `getattr(_eng, 'method', ...)`,
which raises `UnboundLocalError` — **crashing not just the current
fight but the whole card via the outer exception boundary in
`_advance_week_impl:3589`.**

**Surfaced by ORACLE-BRIDGE1 perturbation #1** during the initial
damage-multiplier nudge test: any damage_multiplier ≠ 0.48 tripped
Stage 0d's `_assert_sanctioned_config` inside `simulate_narrated_fight`,
which raised, which unbound `_eng`, which crashed 74 of 78 fights
in the fixture run. **Dormant in production today** because
`simulate_narrated_fight` doesn't normally raise (Stage 0d assertion
only fires on tampered configs, which never occur in prod). **Fragile
if it ever does raise** — a single bad fight would cascade into
killing the rest of the card.

**Fix candidate (not scheduled):** add `_eng = None` at the top of the
`try:` block (or in the `except:` handler) so `getattr(_eng, 'method', '')`
returns `''` cleanly. One-line fix. Waiting on scope alignment because
touching this file requires re-verifying against both Stage 0c and
ORACLE-BRIDGE1.

OPEN at 3896da9: fallback `f"player_fighter_{id(fighter_data)}"` still present, game_bridge.py:2612. Whether any caller reaches it post-PLAYER-CREATE1 is unmeasured.
### `_create_player_fighter` fighter_id falls back to a memory address [filed 2026-07-13]

`cage_dynasty_web/game_bridge.py:2418`:

```python
fighter_id = fighter_data.get('id', f"player_fighter_{id(fighter_data)}")
```

When `fighter_data` doesn't include an `id` key, the fallback embeds
Python's `id(fighter_data)` — a **runtime memory address** — into the
fighter_id string. That value:

- Is **nondeterministic** across runs (address randomization).
- Is **non-portable**: a save file containing `player_fighter_{addr}`
  cannot round-trip meaningfully across Python processes.
- **Landed in ORACLE-BRIDGE1's first fixture run** — the checker failed
  on the PLAYER tier because run 1's `player_fighter_4528888384`
  differed from run 2's `player_fighter_4310611776`. Fixed in the harness
  by passing an explicit `id` field.

**Why it hasn't bitten hard yet:** the two real callers (new-game route
+ setup wizards) always populate `id` via the prospect selection flow,
so the fallback is dormant in normal play. But it's a live path — any
future caller that skips `id` writes a nondeterministic ID into the
save.

**Fix candidate (not scheduled):** replace with a stable default —
`fighter_id = fighter_data.get('id') or f"player_fighter_{uuid.uuid4().hex[:8]}"`
— so the fallback still uniqueizes without embedding process state.
Or hard-fail the missing-id case since it's a caller bug.

**Ship discipline:** the ORACLE-BRIDGE1 harness works around this by
requiring explicit `id`. That is a HARNESS workaround, not a fix. File
as production defect. Do NOT fix inside ORACLE-BRIDGE1 — single-purpose.

### VACANT-FILL1 [filed 2026-10-17] — see vacated_reign1 filing §6; Gate 0 unscheduled.
  Data point 2026-10-23 (gate3 g3b): Strawweight vacated by retirement at wk 52, `_book_title_fight` returned None (no bookable contender; deferred). 4th vacancy observed, 3rd None at booking (prior three: VACATED-REIGN1 probe v3 — 2 of 3 vacant divisions unfilled at 40w).

### RETIRE-VACATE1 [filed 2026-10-17] — live retirement vacates no store; both retire paths inline; hoist then vacate_belt. After Slice 3.
  STATUS 2026-10-19: Gate 0–2 measured (g2, one case, seed 20260921 Strawweight Lyoto Nascimento retire at wk 52); fix scope + bucket awaiting ruling. Filings claude/retire_vacate1_gate0_2026-10-19.md, claude/retire_vacate1_gate1_2026-10-19.md.
  Ghost shape (gate1 §6c, confirmed): fighter.is_champion=True uncleared, _belt_history reign stays open (all lost_* fields None, is_active True), division.champion_id + current_champions[wc] still point at the retired fid, no vacant-title fight queued. Byte-identical one week later → no downstream sweep (gate1 §6d, gate1 §0).
  Bucket note (gate2 §1): templates never render lost_method for a vacate reign — fighter_profile.html:922 is inside the `elif lost_to_name` branch, champions.html:105 gates on `lost_to_name`. The three live buckets ("Vacated (injury/player choice/weight move)") are metadata-only; "Retired" would be the same shape. Bucket string awaiting ruling; metadata-only today, but see VACATE-REASON-RENDER1.
  Spawned RETIRE-PATH-UNIFY1 (two retire sites diverge), PREGEN-RETIRE-EVENT1 (prose event_name), DEAD-HANDLER1 (unregistered _on_fighter_retired).
  STATUS 2026-10-29: SHIPPED local e459701, awaiting deploy #10. Gates in claude/retire_vacate1_gate3_2026-10-23.md (3a py_compile, 3b g3b sitting-champ measured, 3c non-champ discrim, 3d Flask test client i+ii, 3e save round-trip, 3f save_invariants delta 0). Fix is forward-insurance: AGING-AGE1 blocks any live retire today (filing §7).
  STATUS 2026-11-11: ON PA a19a921 (deploy #10). Not exercised in Van's step 12 — the aging gate at game_bridge.py:11331 reads getattr(fighter, 'age', 25) on the FighterRecord which has no age field (AGING-AGE1), so the retire branch cannot fire on any live fighter until AGING-AGE1 ships.

### PLAYER-RETIRE-REGISTRY1 [filed 2026-10-23 from gate3 §3d, measured]
routes.py :2746 does `fighter = bridge.get_fighter(fighter_id)` → returns a WebFighter copy (via _convert_real_fighter at game_bridge.py:6098-6117 then cached in _fighter_cache). The subsequent `fighter.is_active = False` at :2747 mutates the WebFighter copy, not the registry FighterRecord in _game_state.fighters[fid]. The `_fighter_data[fid]['is_active'] = False` write at :2758 touches the auxiliary dict only. Measured: after a Flask test client POST /fighter/<fid>/retirement-decision with decision=retire, `gs.fighters[fid].is_active` reads True on the registry FighterRecord. Readers like `_build_card_for_week` at :16925 filter on `champ.is_active` where `champ` is the FighterRecord — so a retired player may remain bookable in subsequent weeks. Question to measure: is the fighter actually offered a fight after retirement? Short probe: load post-retire save, advance 4 weeks, check if `_scheduled_fights` ever lists the retired fighter_id. Cross-ref RETIRE-PATH-UNIFY1 (gate2 §2, Site A/B diverge). Pre-existing bug, surfaced during RETIRE-VACATE1 gate 3d.

### AGING-AGE1 [filed 2026-10-29 from gate3 §7, measured, one world]
`_advance_aging_week` at game_bridge.py:11330 reads `age = getattr(fighter, 'age', 25)` and :11342 reads `morale = getattr(fighter, 'morale', 50)` directly from the FighterRecord. Census of g2 autosave (290 fighters): 0 have `age` as an attribute, 0 have `morale`. Age is stored only on `_fighter_data[fid]['age']` (written at game_state.py:773 during `_create_fighter`). FighterRecord dataclass (game_state.py:90) has no `age` or `morale` field. Consequence: every call to `getattr(fighter, 'age', 25)` returns 25; `if age < 33: continue` at :11331 triggers for all 290 fighters; aging loop body never reaches `check_retirement` or `process_birthday`. **The entire aging + retire system is dead in live play.** Nominal wiring, functional inert. The RETIRE-VACATE1 fix shipped e459701 is forward-insurance; no sitting champion can retire today without a probe override. Gate 0: does any live fighter age or retire without a probe override? Measured here as "no" on one world; expected universal from write-site (game_state.py:773 writes to `_fighter_data`, not FighterRecord). Fix direction options (not scoped): (a) write side — set `fighter.age` on FighterRecord in `_create_fighter`; (b) read side — `_advance_aging_week` reads `_fighter_data[fid]['age']` with the auxiliary dict as source of truth; (c) both. Pick before building to avoid two-source drift. Downstream of RETIRE-VACATE1 (which is now dormant until this ships).

- **Finding — live sim not seed-reproducible across processes** [measured 2026-10-19, g2 vs g3b wk 23 divergence; gate3 finding section]: identical `random.seed(20260921)` + same probe code produced different worlds. g2's Werdum lost Strawweight belt at wk 23 to Chimaev; g3b's Werdum defended through wk 51. Attributable to `uuid.uuid4()` being unseeded (`os.urandom`), reshuffling every fighter_id per process → dict-key-lookup ordering, matchmaker sort tie-breakers, and `random.random()` consumption trajectory diverge. CLAUDE.md top-of-file SAME SEED notice is the standing explanation; this is a per-measurement data point, not a new rule.

### RETIRE-PATH-UNIFY1 [filed 2026-10-19 from gate2 §2] — the two live retire sites (game_bridge.py :11370 aging-block non-player branch, routes.py :2745 /retirement-decision player branch) write different post-retire state. B omits `_update_rankings_after_fight` (player retiree stays stale in rankings until next division fight); B's news dict carries `fighter_id`+`fighter_name` keys A's lacks; A's headline is rich (titles/streak/KO or sub count/signature/rivalry note), B's reads `prompt['record']`+`prompt['age']` only. A `_apply_retire(fighter)` helper would collapse ~90 (A) + ~22 (B) lines into one call per site and give both the belt-vacate RETIRE-VACATE1 adds. Fix sequencing relative to RETIRE-VACATE1 awaiting ruling: (a) hoist first, then vacate; (b) small vacate helper called from both sites, unify later.

### PREGEN-RETIRE-EVENT1 [filed 2026-10-19 from gate2 §1] — pre-gen `_retire_fighter` (world_init.py:3117-3137) passes a prose string ("Annual age check" or f"Post-fight ({event_name})") as `event_name=` to `vacate_belt` while hardcoding `reason="Retired"`. The resulting reign carries `lost_event=<prose>` which `_event_number_from_name` returns None for — exactly the pre-9418952(b) hazard that live vacate sites fixed. The template's 🛡️ window at fighter_profile.html:1216 keys on `lost_event_number` and treats None as open, so any pre-gen retire-ghost reigns in a world would leave an open window on the ex-champion's profile. Forward-only; the fix is tiny (pass `_dfc_label(current_week)` as event_name, record the prose reason elsewhere) but requires routing a `_dfc_label`-equivalent through HistorySimulator which uses `event_name` for card labels already.

### DEAD-HANDLER1 [filed 2026-10-19 from gate1 §0] — `game_state._on_fighter_retired` (game_state.py:928-934) sets `is_active=False`, adds to `retired_fighters`, discards from `free_agents`. No code dispatches it: `grep -rn "_on_fighter_retired" cage_dynasty_web/` returns only the definition line; `emit('fighter_retired', …)` fires nowhere. Companion `_on_title_changed` (:936) similarly undispatched — title transfers write directly to `division.champion_id` via `BeltHistory.title_changes_hands` in game_bridge.py / world_init.py. Cleanup candidate; retiring the dead handlers removes a false lead for anyone chasing "where does retire wire up". Measured 2026-10-20: `grep -rn "_on_fight_completed\|_on_title_changed\|emit(" cage_dynasty_web/ --include="*.py" | grep -v "def "` fires only on 7 emit() call sites (game_started/world_initialized/fighter_created/camp_created/week_advanced/month_started, aging.py:513 FIGHTER_RANKED). **No `emit("fighter_retired", …)`, no `emit("fight_completed", …)`, no `emit("title_changed", …)` anywhere.** And `cage_dynasty_web/core/events.py:2`: `emit() is a no-op in the web layer; we don't need the event bus` — the entire event bus is a stub (`def emit(event_type, data=None): pass`). So every `_on_*` handler in game_state.py is dead code, and every existing `emit(...)` call is also dead-at-sink. Cleanup = retire the handlers AND the emit calls; forward-only.

- **HOF induction cosmetic "a All-Time Great"** [filed 2026-10-19 from gate1 §6, g1+g2 headlines] — `_induct_into_hof` (game_bridge.py:4446-4449) builds the headline `f"🏛️ {name} retires straight into the Hall of Fame as a {tier}!"` where `tier` can start with a vowel ("All-Time Great" at 100 ≤ score < 200). Both measured runs produced "as a All-Time Great". One-line a/an fix: `article = 'an' if tier[0].lower() in 'aeiou' else 'a'`. Trivial, bundle with any `_induct_into_hof` touch.


## Features — parked

### FIGHTER-GOALS1 — fighter goals feed morale and decision cards [filed 2026-10-02, design doc pending]
Status: idea ratified in chat (Van 2026-10-02); design doc not yet written. Do not scope or build from this entry alone.
- Shape: three active goal slots per player fighter — career (years), season (one contract), next-fight (weeks). Each goal has its own morale weight on completion, penalty on failure, and an expiry. No "3 met → bonus" threshold. Payoff is the existing morale channel (contract multiplier, holdout, retirement, voice); no new reward channel.
- Goals come from personality × career stage × record (CONTENDER → ranking/belt; SHOWMAN → main events/finishes; JOURNEYMAN → stability/health; PROSPECT → development; HUNGRY → activity/purse; CALCULATED → matchups; ELITE → defenses/legacy; WARRIOR → rivals/rematches).
- Must be visible in two places: fighter voice (profile, contract talk) and coach advice. Player can act or ignore; ignoring has consequences and a voiced reaction.
- Catalogue (~40, many are one template with a parameter): next-fight (win, finish, bonus, fight within N weeks, ranked opp, named rival, main/co-main, purse ≥ X, rematch last loss, no short notice, preferred weight, uninjured); season (3-streak, top 10/5, two finishes, beat rival, headline twice, raise, longer deal, N fights/yr, facility upgrade, title shot delivered, avenge a loss, no losses this contract); career (belt, N defenses, beat the champ, camp #1, undefeated through 10, 10 wins, retire on a win, avenge every loss, first champ from country, HOF, record book); negative-space (don't get cut, moved down a card, fed to a prospect, be the B-side).
- Gaps to close in the design doc, ranked: (a) agency limit — declined bookings must count as "camp tried," or failure reads as dice; (b) roster conflicts (two CONTENDERs, one title shot; goal names a fighter on your own roster) surfaced as decisions, never resolved by loop order; (c) fold the existing CONTENDER title-shot demand/pledge INTO this system — two systems moving one morale number is the "looks wired" shape; (d) v1 is management-layer only, zero engine effects — any fight-engine bonus is a later, balance-tier slice with its own gate; (e) player-only v1 but design so AI fighters can get the same slots later; (f) Gate 0 instrument before any build: 52-week sim printing goals set/met/failed/expired per fighter and morale delta attributable to goals vs W/L.
- Sequencing: after Slice 2 VACATED-REIGN1, Slice 3, deploy_procedure v1.2, and GAMEPLAN1 Layer 1 (shares the plan vocabulary). Design doc first (claude/fighter_goals1_design_v0_1.md), then Gate 0 instrument, then build.

### VACATE-REASON-RENDER1 [filed 2026-10-19 from gate2 §1 grep]
Vacated reign cards (fighter_profile.html:924, champions.html) render "· Vacated" regardless of bucket; retirement, injury strip, player choice and weight move are indistinguishable on the card. Template-only; render the bucket. Makes lost_method player-facing, so the RETIRE-VACATE1 bucket string should be chosen with this in mind.

### TITLE-TOURNEY1 [filed 2026-11-11]
Top-four tournament to fill an empty belt; candidate fix for VACANT-FILL1. Rulings (Van, 2026-11-11): a champion who leaves the weight class does not keep the belt; a champion injured 26+ weeks gives it up — deploy9 filing says 25, reconcile when touched.

### SUPERCARD1 [filed 2026-11-11]
### AUDITION1 [filed 2026-11-11]
With an amateur-system review.

### FINISH-BONUS1 [filed 2026-11-11]
Capped per card.

### LOADING-SCREEN1 [filed 2026-11-11]
New-game wait.

### TRAINING-REVIEW1 [filed 2026-11-11]

### AI-DECISIONS1 [filed 2026-11-11]
Discussion.

### Rival promotion [filed 2026-11-11, DECLINED by Van]

### FIGHTNIGHT1 shape ruling + CORNER-STATE1 [filed 2026-10-02]
- FIGHTNIGHT1 (between-round instructions, layered after GAMEPLAN1): STANDING CORNER POLICY per fighter, set once, passed into the engine call and applied at round boundaries inside the engine via existing tendency machinery, coach fight-IQ as execution modifier. NEVER a per-round pause for player input — Van ruled no micromanagement 2026-10-02. Balance-touching; after GAMEPLAN1 Gate 0 proves plan labels change output.
- CORNER-STATE1 (standalone, any time): corner advice is post-hoc over the finished fight and reasons from a linear interpolation of FINAL health, so the corner can call "you're hurt" after a round where he wasn't. Replace the proxy with actual per-round state. Gate: count rounds where corner situation disagrees with the round's own stats, before/after. Also grep whether corner_advice bonus_type/bonus_amount have any consumer — computed-never-read candidate.
