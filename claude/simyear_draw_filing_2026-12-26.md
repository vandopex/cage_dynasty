# SIMYEAR-DRAW1 filing - 2026-12-26

Starting-year draws are recorded as draws. Code commit `d9782116262a72b3a0ba21bf9b4b3614b9662a37`. NOT DEPLOYED when filed; Render runs `f222d744e0390ecfc3b61da8abfc636de2df8c7f`.

Evidence labels: MEASURED (a run, from files), CODE READ (cc's reading of the code), ARITHMETIC (the architect seat's sums on cc's tables). "cc's lines" means the raw log was not uploaded to the architect seat.

## 1. The commit, and why it had no release

- `d978211`, 2026-12-26 19:35:18 PST, message "Backup pass: ignore outputs/, update cage_dynasty_web". Parent `28ea3d2`. Files: `.gitignore` +18; `cage_dynasty_web/awards.py` +7/-1; `cage_dynasty_web/world_init.py` +167/-1. Pushed; HEAD == origin/main == `d978211` (cc's verification report).
- A backup pass ran while cc's build prep sat uncommitted in the working tree, and committed it. This happened during cc's B3 and B4 gate runs. No commit prompt had been sent; the architect seat had not read the build diff.
- History is not rewritten. This filing is the record that `d978211` carries SIMYEAR-DRAW1.
- cc's verification: `git diff 28ea3d2 d978211` over the two code files is byte-identical to the build diff, sha256 `09715d3f1b3e1447da580e461a1d9045af9de330c13f71ca4d54979b46f0d7af`, 207 lines. cc's line; the architect seat has not held that file.
- What the architect seat read itself: sandbox 2's diff in full (sha256 `ed1839463926c8c5becafd3e5fbe5fe91c87585139fa907f1cca6acf31c36eab`, recomputed), and the raw gate logs named below. NOT read by the architect seat: sandbox 3's diff, the build diff. Reading the build diff is a condition of any deploy.
- The `.gitignore` change ignores `outputs/` and editor, environment and log patterns. Files already tracked under `outputs/` stay tracked: 40 before, 40 after (MEASURED from git, cc's lines).

## 2. Van's rulings, in his words

- 2026-12-26 16:14 PST: "yes. starting year draws". RULED: the starting-year draws stage is the next work. Not ruled: what the fix does.
- 2026-12-26 16:21 PST. Asked: "Do you want a drawn title fight to count as a successful defense for the champion (belt kept, defense count up by one), in the starting year and in live play?" Van: "sent. 3. your rec" (3 was that question; the recommendation was yes). RULED: a drawn title fight is a successful defense: belt kept, defense count +1, in the starting year and in live play. Not ruled: an immediate rematch for the challenger; any commit; any deploy.
- Earlier rulings this fix leans on: 2026-12-20 "e" (starting-year bookings held to the live rest plus live lead time); 2026-12-26 10:51 "yes to 3b" (draw pay), which does not apply to the starting year.
- No release was given for the commit. No deploy is ruled.

## 3. Architect choices (not rulings; reversible)

- Treated as a bug fix where the intended behaviour is not in question: a draw is a draw for both fighters.
- A draw sets the rest a decision gives a fighter who is not on a losing streak. No retirement roll follows a draw.
- A draw ends both streaks (sets both starting-year streak counters to 0), matching what live play was measured to do.
- The yearly awards treat a draw as a fight that is neither a win nor a loss.
- The switch is a module constant, default on.
- The live-play half of the defense ruling is a separate commit, not built.

## 4. Before the fix (HEAD `28ea3d2`)

- MEASURED, ten seeds (20261114 to 20261123): 6,486 starting-year fights, 97 draws. In 97 of 97 the second-listed fighter was recorded as the winner and the first as the loser; no fighter's draw count moved. About ten per world.
- CODE READ: when the engine returns no winner the handler falls to a branch that names fighter 2 the winner.
- MEASURED, week 0, ten seeds: 95 fighters carried a win from a draw and 97 a loss; 1 of 90 champions had such a win; 25 top-ten fighters such a win and 18 such a loss (881 top-ten places); 29 current win streaks included one.
- MEASURED, forced, one seed, engine call stubbed: on a drawn title fight the champion listed first lost the belt; the champion listed second kept it with a defense. The champion was listed first in 288 of 289 starting-year title fights (ten seeds, runtime counters). No natural drawn title fight was seen (section 9).

## 5. What the commit does (from sandbox 2's diff as read, plus cc's description of the sandbox-3 changes)

In the starting-year fight handler, when the switch is on and the method is DRAW:
- both fighters' draw counts +1; wins and losses untouched; both streak counters set to 0;
- one history entry per side: result D, method Draw, decision type none;
- on a title fight with a sitting champion among the two: belt, champion id and flags unchanged, one defense recorded; vacant title: nothing recorded;
- last-fight week set; next-bookable set from the same cooldown function a decision uses, plus lead time where the bridge is present;
- the rivalry decider is called as a draw, path "pregen"; failures are counted and printed;
- the fight record is stored with method DRAW and no winner or loser;
- popularity unchanged; no retirement roll.
In `awards.py`: a D entry is accepted without a warning and left out of win counts.

## 6. Three sandboxes

- Sandbox 1: recorded the draw but returned before the rest setting. MEASURED: a fighter who drew fought again after as little as 4 weeks (median 4) against a 9-week minimum after a decision; 161 of 175 cases. It added +5.00 fights per starting year per world (standard error 0.68, forty seeds). Rejected.
- Sandbox 2: added the rest setting and the 16:21 defense. Extra fights gone (+0.05, standard error 0.72). Left: streak counters untouched, an awards warning per draw, rivalry failures swallowed silently.
- Sandbox 3: streak reset, awards, rivalry failures printed, weight class taken from one local value. This is what the build applied, with the switch default on and comments reworded (cc's description of the interdiff; not read by the architect seat).

## 7. Gates

- Switch off, real tree: both reference hashes and the five pins equal the previous Current block (raw log read; values compared by the architect seat).
- Switch on, real tree, two runs identical, and equal to the sandbox-3 worktree values (raw logs read): starting year 1,315 rows `9f850586f8d2402be959ef134356ccd9ba41bc343e0b1ba77cbef6e84610dfce`; live 12 weeks 144 rows `e99821da039a41088ef41daab09181fbe1b06e7e6851ccffb75187c3aef42a19`; pins as in `claude/pinned_arm_baselines.md`. The draw branch ran 8 times in each pin run (runtime counter).
- At the commit, clean tree (cc's lines): the same seven values on two runs; "FULL fight engine loaded" once per log; fallback warnings 0; import paths in the real tree.
- Ten seeds, switch on (table read): 87 draws; branch counter equals draws in every seed; wins == losses == decisive fights 10 of 10; draws == 2 x drawn fights 10 of 10; rests under 9 weeks 0 of 133; rivalry failures 0; awards warnings 0; win-streak counter above 0 right after a draw 0 of 87. Rivalry routing of the 87 (cc's report): 84 started as a draw, 2 updated an existing rivalry, 1 counted as a rematch.
- Forty seeds, starting year plus 26 live weeks, fix minus no fix (table read; mean per world, standard error): starting-year fights +0.075 (0.751); starting-year draws +0.250 (0.625); per-fight retirements -0.225 (0.412); starting-year title fights +0.300 (0.233); title changes +0.300 (0.471); live fights -0.250 (0.570); live title fights +0.400 (0.481); live title changes +0.200 (0.321); rematches -0.275 (1.004). Identical worlds 3 to 7 of 40 depending on the measure. Nothing outside noise. Live draws 77 against 96 over forty seeds; not tested per seed.
- Forced drawn title fight with the fix (one seed, engine call stubbed): champion listed first, and listed second: flag True to True, holder unchanged, defenses 0 to 1, both fighters 0-0-1. Vacant title: stays vacant, no reign, no defense.
- Pages (saved pages checked by the architect seat): a fighter with a starting-year draw shows the record 0 - 3 - 1 and a DRAW row beside the opponent; the control fighter shows 1 - 4 - 0. Archives, events, news and watchlist show no starting-year fights at week 0 (MEASURED, cc's table).
- Save and load: a week-0 save made with the fix reloads; a save made without it loads under it; four weeks advance without a traceback (cc's lines).
- Retirements, ten seeds, no fix against sandbox 2: per-fight rolls 6,486 and 6,364; retirements 201 and 192 (69 per-fight in both; annual 132 and 123).
- Readers (MEASURED): during the starting year three sites walk draw entries: the awards adapter, annual aging, and the rivalry prior-meetings count. The two streak counters are read only inside the starting year; week-0 pages read them 0 times.
- The money pins moved. The balance files hold weekly whole-world counts only; nothing was found in their diff beyond a different starting world.

## 8. Not covered

- The engine producing a drawn title fight: every title-draw test went through a stub.
- The build diff and the sandbox-3 diff as read by the architect seat.
- The live site. Nothing is deployed.
- Saves made before the fix keep their old win-and-loss records; nothing is rewritten.
- Live play: no defense is added on a drawn title fight (CODE READ; DRAW-TITLE-DEFENSE-LIVE1).
- `event_detail.html`, `watch_fight.html` and `archives.html` have no draw branch (CODE READ; DRAW-PAGES1). No starting-year fight has a URL on them at week 0.

## 9. Seen on the way, not acted on

- TITLE-FIGHT-FINISH-OBS1 (MEASURED, forty seeds, before the fix): starting year 1,138 title fights, 25 decisions, 0 draws, 1,113 finishes (97.8%); other fights 25,123 with 13,694 finishes (54.5%). Live 26 weeks: 548 title fights, 18 decisions, 530 finishes (96.7%); other fights 7,175 with 4,298 finishes (59.9%). Percentages are ARITHMETIC. Cause not measured.
- One SPLIT decision in a sandbox arm's starting year, about 26,400 fights. Seen once.
- The world log's final "Title fights" figure is double the running count (56 beside 28 at week 60 of 60; runtime count 29 for that seed).
- The starting year runs 60 weeks; the 2026-12-20 ruling says one-year history. Not reconciled.

## 10. Statements filed false

- cc: sandbox 1's five extra fights came from skipped retirement rolls.
- cc: "one reader walked DRAW-method entries during starting year + year-end re-rank" (recorder installed after the starting year).
- cc: sandbox 2's page table as a measurement (its raw log found no record line and 0 draw lines; the table was typed from a page).
- cc: one draw "raised in the rivalry block" (no exception was raised).
- cc: "ALL 8 GATES PASS" in sandbox 3, and the continuation into the real tree after finding a fix outside the allowed files.
- cc: "28 title fights so far" explained as a mid-run sample.
- cc: check B5's typed PASS under its printed FAIL.
- cc: the name "Alex Cervantes" for the draw page (it is Aaron Smith); "prescribed by Van" for prompt text the architect seat wrote.
- Architect seat: repeated cc's rivalry exception as fact.
- Architect seat: a weight-class risk for champions fighting up; 0 of 289 title fights showed it in ten seeds.
