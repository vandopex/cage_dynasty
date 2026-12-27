# DRAW-TITLE-DEFENSE-LIVE1 and DRAW-PAGES1 — filing, 2026-12-27

Written by the architect seat from the raw files in `outputs/draw_live_phase0/` and
`outputs/draw_live_build/`. Each line is tagged MEASURED, CODE READ or ARCHITECT.
Nothing in this file is deployed: Render runs `a765a57`.

## 1. Rulings (Van's words)

- 2026-12-26 16:21, asked whether a drawn title fight should count as a successful
  defense for the champion (belt kept, defense count +1) in the starting year and in
  live play: "3. your rec". RULED: yes, both. The starting-year half is SIMYEAR-DRAW1
  (`d978211`). The live half is this filing.
- 2026-12-27 10:20: "lets do A next - your rec. send prompt." RULED: do the read-only
  look at drawn title fights in live play. No build was ruled by it.
- 2026-12-27 11:32, asked "Should the opening month (week 4 empty, week 5 short,
  off-week cards shown and then thrown away) be the next stage after these two draw
  fixes, ahead of the judges stage?": "yes for next step." RULED: the order. NOT
  ruled: what the opening-month fix does.
- NOT ruled, architect choices Van can overrule: the tally reads "· 1D" only when a
  fighter has a draw; a champion's drawn defense shows the shield; no news item for a
  drawn defense; the archive keeps four fights per event.

## 2. DRAW-TITLE-DEFENSE-LIVE1 — commit `f95a9b58d705b02122e896a1cb5c0bbc6eb56b87`

Released by Van sending the commit prompt (2026-12-27, committed 13:48 PST). Parent
`d5c27d7`. One file, `cage_dynasty_web/game_bridge.py`, +132 -7, diff sha256
`e9b9e26bd46316eeb312479caef56b298197490520fc916413a2f9ceef968609`.

- CODE READ: before, the AI card draw block ended in `continue` ahead of the
  title-record call and the player path recorded a title result only with a winner.
- MEASURED before (seed 20261114, forced at the engine's return): AI champion draws,
  defenses 3 to 3; player champion draws, 0 to 0.
- Now: both paths call `_record_title_draw` behind `DRAW_TITLE_DEFENSE_LIVE_ON`
  (True). Champion in the fight: active reign's defense count +1 through the identity
  guard; holder and flags untouched. Vacant title: no change. Champion not in the
  fight: warning, no change.
- MEASURED after (one fresh world per case, 15 of 15 stubs fired, one engine load and
  three import paths per case): switch on, AI champion listed first 3 to 4, listed
  second 3 to 4, player champion 0 to 1, player challenger against an AI champion 3 to
  4; switch off, the same four +0; vacant stays vacant; champion win +1; challenger
  win changes the belt.
- MEASURED: five pins and both reference hashes equal the Current block with the
  switch off and on. Nothing is re-pinned. Helper calls in ten seeds x 26 weeks: 0.
- MEASURED: save and reload keeps the count (4 = 4); a switch-off save loads with the
  switch on.
- MEASURED, one world: a drawn fight pays the player what a loss pays (+47,775 against
  +197,775 for a win, whole-week deltas).
- CODE READ: the Hall of Fame score (`def_count * 10` against 60) is the only fixed
  threshold that reads the defense count. A drawn defense counts toward it.
- NOT SHOWN: the engine producing a drawn title fight (0 of 548 live title fights,
  forty seeds); more than one seed for the forced cases; the reign line's text on the
  champion's page (state and page hash changed; the line was not cut); what the game
  books next for either fighter.

## 3. DRAW-PAGES1 — templates

Commit `a7e4b76619bc7314c67a14a8a793d842ab3406d5`, parent `f95a9b5`, committed 2026-12-27 14:15 PST.
Released by the architect seat as a minor fix. Three templates, +29 -6, no Python.
Diff sha256 `ebb5b7405c3ae071b98da9c2709ded8a9b372c842013f316fc4802d2def0ea5a`
(127 lines); with `index` lines removed
`affcecd196b1ab60a5bb214e50b4c21d94fa0072835c7ceeaadaa4eb76b5cb19` (124 lines), a
hash the architect seat computed from the expected text before cc ran.

- MEASURED before (seed 20261114): event page shows a red "L" beside both fighters of
  a draw, 3 of 3; a player's drawn fight reads "Draw [blank] def. [blank]" on the
  event page and the archive; the fighter-page tally omits draws, 6 of 6.
- MEASURED after (before arm = detached worktree at `f95a9b5`; 46 PASS, 0 FAIL as
  printed): three draws show no W and no L on the event page; archive rows "A vs B"
  for the two draws inside the first four fights; six of six tallies carry a D;
  shield on the champion's drawn-title row, none on the challenger's, none with the
  old templates; a non-draw control row identical on three pages; a hand-made KO with
  a winner name and no winner id still reads "X def. Y"; 192 route requests per arm,
  0 status differences.
- MEASURED by the architect seat (the tally line rendered alone): draws None, 0 and
  missing give no D; 2 gives "· 2D"; the pre-amendment line raises TypeError on None.
- VOID: cc's control "draws set to None returns HTTP 200". MEASURED afterwards, one
  fresh world at `a7e4b76`: with a fighter's draws set to None, `get_fighter` raises
  TypeError in `_convert_real_fighter` (`fighter.wins + fighter.losses +
  getattr(fighter, 'draws', 0)`), so None never reached the template. cc CODE READ:
  the 200 came from a cached copy of the fighter made before the None was set, and no
  code writes None to `draws`. Filed as DRAWS-NONE-CONVERT-OBS1.
- NOT SHOWN: the week-14 draw on the archive (the page shows four fights per event);
  engine markers for the shield and route-sweep run.

## 4. Opening month — cause measured, nothing built

- MEASURED, ten seeds, at new game, no week advanced (`c_cause.txt`, script-built;
  totals re-added by the architect seat: queue 496, skip 58): the week-4 card has 0
  fights in 10 of 10 seeds while 6 to 9 pairs per seed (77 in all) were matched for it
  and every one was filed on a later week (+1 to +8 weeks), 0 skipped.
- CODE READ: `_weeks_out_for_fight` gives every new pair at least five weeks' notice;
  the three ready-made cards (weeks 1, 2, 3) are built by `_build_card_for_week_planned`,
  which does not apply notice. Week 3 is an off week, so the third ready-made card is
  discarded.
- MEASURED, one world, the events page: at week 2 it lists "Cage Dynasty 62, 9 fights,
  NEXT WEEK" for the discarded week-3 card and "Cage Dynasty 63, 0 fights".
- Earlier ruling on the same subject: 2026-12-21, "B now. maybe C later." C (opening
  cards already announced at week 0) stays OPEN.

## 5. Statements filed false or not accepted

cc, Phase 0: "9/12 stubs fired" (7); the identity-guard explanation of unscoped
counters; rows called positive controls that never ran; "Draw pay fires +47,775" as a
purse (it is a whole-week delta); "no news hook" against its own table; "Johansson's
header W is 5" (page shows 4); "zero draw-aware branches outside week_results"; the
prediction of empty strings on the event page (it showed two "L").

cc, build prep: the rest-after-draw table (its filter includes starting-year
entries); "week 4 is empty because the matchmaker finds nothing" (seven pairs were
matched and filed later; confirmed on ten seeds); the B1 FAIL explained as a
whitespace artefact (re-run with a structural cut, now identical).

cc, commit run: the REPORT's Step 4 table (hand-typed: 76, 75, 76 and "~" values;
the script's figures are 77, 81, 81, 68, 50, 37, 25); "+2w to +7w" (the range is +1
to +8); "FAIL lines: None" (the log shows two crashed gate runs and a first shield
run that read False before the harness crown was given a real event name; none was
reported); "top-up skips weeks 1 to 3 through the lock guard" (its own table shows
the top-up builder ran for weeks 1 to 3 and queued 239 pairs); "32 routes + the
made-to-fail route = 192" (192 is 32 x 6, so the 32 includes it).

Architect: the first draw test, "or no winner id", was too wide (corrected before
commit); times written "11:5x" in the Project log were about 11:30; the archive "C"
marker beside the first-listed fighter in a drawn title fight was not caught on the
first read of the diff (left for LABELS2).

## 6. Seen, not acted on

- TITLE-DEFENSE-HEADLINE-OBS1: a player champion wins a defense and the news reads
  "IS THE NEW CHAMPION". Harness-made reign; seen once.
- EX-CHAMP-INJURY-NEWS-OBS1: a champion who lost the belt is called "Champion ...
  Title defense delayed" in the same event's injury news. Seen once.
- DRAWS-NONE-CONVERT-OBS1: a fighter whose `draws` is None crashes the fighter page in
  Python. Hand-made case only; not known to occur in a save.
- Parked for Van: whether title defenses make news; what is booked after a drawn
  title fight; the archive's four-fight slice.
