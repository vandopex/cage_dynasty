# Render deploy - a765a57 (2026-12-27)

Filed in the form of `claude/deploy_procedure.md` v2.0, step 12.
Backlog row: RENDER-DEPLOY-a765a57 ACCEPTED. Written by the architect seat and
copied in by hash; nothing in this file was retyped by cc.

## What was deployed

- Deployed commit: `a765a57d29e289c78235204bd1a3f42f8cff1835` (a docs commit).
- Previous Render commit: `f222d744e0390ecfc3b61da8abfc636de2df8c7f`.
- Code commit that went live with it:
  `d9782116262a72b3a0ba21bf9b4b3614b9662a37`, SIMYEAR-DRAW1 (starting-year
  draws recorded as draws). Three files: `.gitignore`,
  `cage_dynasty_web/awards.py`, `cage_dynasty_web/world_init.py`. Its message
  is "Backup pass: ignore outputs/, update cage_dynasty_web"; it was committed
  by a backup pass without a release (backlog row SIMYEAR-DRAW1 COMMITTED
  WITHOUT A RELEASE).
- Docs commits in the same range: `28ea3d287ee999765560267a1705128aa6af3594`
  and `a765a57` itself. Order from `git log -3` in the pre-deploy check's
  `_step0.log`: `a765a57`, `d978211`, `28ea3d2`.
- Deployed by Van by hand from the Render dashboard. Header: "Deploy succeeded
  | Live", 54.3s, Dec 27 2026 8:40:20 AM PST, "Manually deployed by you via
  Dashboard", source `a765a57` (stored log lines 49-63).

## Verdict

ACCEPTED 2026-12-27 about 09:05 PST by the architect seat, on the log gates,
the two Render Shell readings and the page reading below.

## Predictions and readings

1. Render Shell, `grep -n "^SIMYEAR_DRAW_RECORD_ON" /opt/render/project/src/cage_dynasty_web/world_init.py`.
   Prediction (given 2026-12-26 about 21:10 PST, before the deploy): nothing
   before, one line ending `bool = True` after.
   - Before, 2026-12-26 21:08 PST, on `f222d74`: no line from `world_init.py`
     and no file error for it. Van ran the command with the architect seat's
     words "should print nothing." pasted after it; grep took the three words
     as file names and printed "No such file or directory" for each. The real
     file was still searched. The stray words are the architect seat's fault:
     the expectation sat on the command line.
   - After, 2026-12-27 08:56 PST: `258:SIMYEAR_DRAW_RECORD_ON: bool = True`.
   - HELD. Both readings verbatim below.
2. Render Shell, `grep -c "SIMYEAR-DRAW1" /opt/render/project/src/cage_dynasty_web/awards.py`.
   Prediction: 0 before, 1 after. Reading: `awards.py:0` before (same stray
   words), `1` after. HELD. Verbatim below.
3. Page, a fresh save at week 0. Prediction (given 2026-12-27 about 08:40
   PST): at least one fighter's record has a third number of 1 or more. The
   old code cannot show that at week 0: it wrote every starting-year draw as a
   win for one fighter and a loss for the other (97 of 97 draws, ten seeds,
   backlog row SIMYEAR-DRAW1).
   - The prediction named the Compare page. Van pasted the Division Ladder
     (Strawweight and Flyweight) and one fighter page instead, 08:58 PST, each
     showing "Current Week 0" and a save whose own fighter is 0-0-0.
   - Fighter page, Li Liu: record line `3(3)–1–1`; fight history row
     `DRAW` / `Laurent Bonjasky` / `Cage Dynasty 57` / `DRAW`; rivalries panel
     `Laurent Bonjasky`, `1 fight · Competitive`. Event 57 is inside the
     60-week starting year.
   - Ladder rows, as read by the architect seat (the pasted text runs the
     record and the rating together, e.g. `3-1-172 OVR` for 3-1-1 and 72):
     Strawweight Matheus Carvalho 3-1-1, Eric Walker 2-2-1, Michal Wojcik
     1-2-1, Jake Matthews 1-3-1; Flyweight Tyler Miller 4-0-1, Igor Melo
     1-2-1.
   - HELD, on one save. The drawn fight also shows as a rivalry, which is the
     RIVALRY-EARNED1 rule (a draw starts one) working in the starting year.
   - NO BEFORE READING for the page. The architect seat asked for one (the
     same page on the old code, every record ending in 0) in the message that
     went out at about the minute Van deployed. Asked too late; the old code
     was gone. The "old code cannot" side rests on the ten-seed measurement
     above, not on a live reading.
   - The page text is quoted in excerpt by the architect seat from Van's
     paste. The full paste is not in this filing.

## Log gates (line numbers are in the stored log below)

Counted by the architect seat with grep on the stored file.

- `:78` clone line, count 1.
- `:82` checkout line carries the full deployed SHA, count 1.
- `:172` `[BUILD-COMMIT]` carries the same full SHA, count 1.
- `:84` Python 3.13.18. `:170` start command
  `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `:208` `world_init: FULL fight engine loaded`, count 1.
- `:258`, `:262`, `:264` three `[IMPORT-PATH-PROOF]` lines:
  `cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`,
  `narrative/commentary.py`, all under `/opt/render/project/src/`.
- `:284` `[SAVES-DIR] /var/data/saves env=set`.
- `:292` one `Booting worker` line. `:294` service live, 08:41:15 AM PST.
- Whole-file search, case-insensitive: warning 0, error 0, traceback 0,
  exception 0; secret, token, password, key 0. `fallback` 1, inside the line
  at `:208`. `Environment` 2, both dashboard menu text (`:23`, `:33`).
- The contest table prints twice (`:176`, `:230`): the two loaded engine
  copies, TWO-ENGINE-COPIES-OBS1, already filed.

## Pre-deploy check (read-only, at `a765a57`, control at `28ea3d2`)

Prompt written 2026-12-26 about 21:15 PST; files read by the architect seat
2026-12-27. Output folder `outputs/simyear_draw_predeploy/`. What the
architect seat read is stated per line.

- Pages (architect seat's count of the script-built `p1_table.csv`): 32
  no-argument GET routes, seeds 20261114 to 20261116, week 0 and week 4, new
  code against old: 192 rows, 144 x 200, 36 x 302, 6 x 404, 6 raised, the same
  in both arms; 0 rows differ. The 404 is `/api/claim-legacy` in both arms.
  The raised rows are a route the probe added to fail on purpose; it was
  reported as RuntimeError in all six runs, so the probe can see a crash.
- Fighter-keyed pages (`p1b_table.csv`): 8 endpoints x 3 seeds x 2 weeks x 2
  arms = 96 rows, all 200 except `champion_injury_decision`, 302 in both arms;
  no exception. One of the six new-code cells (seed 20261114, week 4) asked
  for a fighter whose draw came from live play; the other five asked for a
  fighter with a starting-year draw.
- Rest after a draw (ten seeds 20261114 to 20261123, real new-game call): 87
  draws; the scheduling bridge present at 87 of 87; the "next-bookable set
  FAILED" warning counted by fixed-string grep 0 in each of the ten logs and 1
  in a forced-failure log; rests under the 9-week decision minimum 0 of 133;
  shortest rest after a draw 11 weeks in every seed. The architect seat read
  nine of the ten raw logs and the script output for all ten.
- The web route and the probes make the same `GameBridge.new_game(...)` call,
  which passes `history_weeks=60, bridge=self` (quoted code, `_p0_quote.txt`).
- History entries (one world, one entry of each kind): a draw entry carries
  the same 13 keys as a non-title win and a non-title loss.
- Saved Compare page, seed 20261114, new code, week 0: seven fighters show a
  draw. The page lists 212 fighters (each in two dropdowns) of 308.

## Not covered

A drawn title fight arising naturally (0 seen in 1,138 starting-year title
fights; tested only by a forced case with the handler stubbed); pages that
need an event or fight id; a page that catches its own error and still
returns 200; pages past week 4 and on more than three seeds; draws in live
play on the event, watch-fight and archive pages (DRAW-PAGES1); the live-play
half of the 2026-12-26 16:21 ruling (DRAW-TITLE-DEFENSE-LIVE1, not built);
saves made before the fix; a live "before" page reading.

## Seen on Van's pages, not acted on

- Li Liu's fight-history header reads `3W · 1L` beside a 3-1-1 record. The
  tally leaves the draw out. Display only.
- Two different weeks carry one event name: `Cage Dynasty 62 (Wk 2)` and
  `Cage Dynasty 62 (Wk 3)`; also `Cage Dynasty 64 (Wk 5)`. The pre-deploy
  logs print the same labels at world build. Whether this predates the
  deploy: NOT MEASURED.
- Li Liu is shown as `37 yrs Prime` and, in the career panel, "Late career
  fighter."

## Corrections to `claude/simyear_draw_filing_2026-12-26.md`

That filing and the backlog row SIMYEAR-DRAW1 COMMITTED WITHOUT A RELEASE say
the architect seat had not read the build diff. It read `_head_code.diff` on
2026-12-26 at about 21:10 PST, after the filing was written and before this
deploy: sha256 `09715d3f1b3e1447da580e461a1d9045af9de330c13f71ca4d54979b46f0d7af`,
207 lines, two files. The lines were true when written.

## Filed false

- cc, pre-deploy report: "lead-time lines executed 174" and "except fired 0"
  as runtime counters. The first is the probe adding 2 whenever the bridge is
  present; the second is a variable the probe never changes (the
  forced-failure log prints the warning and the summary still says
  `except_fired=0`). cc's gate table called both PASS. The result stands on
  the warning grep and the rest gaps above.
- cc, pre-deploy report: "6 endpoints x 3 seeds = 72 cells". It is 8 and 24;
  corrected by cc in `p1b_table.csv`.
- cc, pre-deploy report: the Compare page "lists 424 fighters". It lists 212,
  twice.
- Architect seat, handoff of 2026-12-26 21:10: the pre-deploy check prompt was
  "handed to Van" and in flight. It had not reached Van; it was rewritten on
  2026-12-26 and run after that.
- Architect seat: asked for the page before reading too late (above).

## Render Shell readings

Verbatim, as pasted by Van, between the marker lines. The first reading's
opening block is the `RIVALRY_EARNED_ON` check from the `f222d74` deploy,
still in his paste. Prompt lines are cut short in his pastes.

<!-- BEGIN shell_before_2026-12-26_2108.txt -->
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/proj
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$ grep -rn "^RIVALRY_EARNED_ON" /opt/render/project/src --include=*.py
/opt/render/project/src/narrative/rivalry.py:966:RIVALRY_EARNED_ON: bool = True
/opt/render/project/src/systems/rivalry.py:966:RIVALRY_EARNED_ON: bool = True
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/proj
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$ grep -n "^SIMYEAR_DRAW_RECORD_ON" /opt/render/project/src/cage_dynasty_web/world_init.py should print nothing.
grep: should: No such file or directory
grep: print: No such file or directory
grep: nothing.: No such file or directory
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$ grep -c "SIMYEAR-DRAW1" /opt/render/project/src/cage_dynasty_web/awards.py should print 0.
/opt/render/project/src/cage_dynasty_web/awards.py:0
grep: should: No such file or directory
grep: print: No such file or directory
grep: 0.: No such file or directory
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$
<!-- END shell_before_2026-12-26_2108.txt -->

<!-- BEGIN shell_after_2026-12-27_0856.txt -->
render@srv-dcf2afdg1s2s7396kg90-7bb8c5d6f4-6hsst:~/pro
render@srv-dcf2afdg1s2s7396kg90-7bb8c5d6f4-6hsst:~/project/src$ grep -n "^SIMYEAR_DRAW_RECORD_ON" /opt/render/project/src/cage_dynasty_web/world_init.py
258:SIMYEAR_DRAW_RECORD_ON: bool = True
render@srv-dcf2afdg1s2s7396kg90-7bb8c5d6f4-6hsst:~/project/src$ grep -c "SIMYEAR-DRAW1" /opt/render/project/src/cage_dynasty_web/awards.py
1
render@srv-dcf2afdg1s2s7396kg90-7bb8c5d6f4-6hsst:~/project/src$
<!-- END shell_after_2026-12-27_0856.txt -->

## Deploy log

Verbatim copy of the file Van attached at 08:54 PST (the dashboard log page
as text, page menu text included), sha256
`cc4d30e5a7f3daaad1592993a2529dff441988f4633fd52f72d0b0f9fbef11d1`, 323 lines,
between the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dcojut0ae00c73f3mvog


Search
Command+
K

New

Upgrade


d
Environment
cage_dynasty
Deploys
Settings
Monitor
Events
Logs
Metrics
Manage
Compute
Environment
Shell
Previews
Disk
One-Off Jobs
Workflows are now GA
Durable orchestration for agents and background jobs.

Try Workflows


Agent Plugins
Changelog
Status

Collapse
docs: SIMYEAR-DRAW1 filed (d978211, committed by a backup pass without a release); pins and reference hashes re-pinned
Status
Deploy succeeded|Live
Duration
54.3s
Deployed
Dec 27, 2026
at
8:40:20 AM
PST

Trigger
Manually deployed by you via Dashboard
Source
a765a57

All logs
Search
Search logs


Dec 27, 8:39 AM - 8:42 AM
PST



08:40:35 AM
==> Downloading cache...
08:40:35 AM
==> Cloning from https://github.com/vandopex/cage_dynasty
08:40:35 AM
==> Downloaded and extracted 1.1 MiB cache in 0s.
08:40:37 AM
==> Checking out commit a765a57d29e289c78235204bd1a3f42f8cff1835 in branch main
08:40:38 AM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
08:40:38 AM
==> Docs on specifying a Python version: https://render.com/docs/python-version
08:40:38 AM
==> Installing Python version 3.13.18...
08:40:43 AM
==> Using Poetry version 2.1.3 (default)
08:40:43 AM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
08:40:43 AM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
08:40:44 AM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
08:40:44 AM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
08:40:44 AM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
08:40:44 AM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
08:40:44 AM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
08:40:44 AM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
08:40:44 AM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
08:40:44 AM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
08:40:44 AM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:40:44 AM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
08:40:44 AM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
08:40:44 AM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
08:40:44 AM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
08:40:44 AM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
08:40:44 AM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
08:40:44 AM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
08:40:44 AM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
08:40:44 AM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
08:40:44 AM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
08:40:44 AM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
08:40:44 AM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
08:40:44 AM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
08:40:44 AM
08:40:45 AM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
08:40:45 AM
08:40:45 AM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
08:40:45 AM
[notice] To update, run: pip install --upgrade pip
08:40:46 AM
==> Uploading build...
08:40:49 AM
==> Compressed and uploaded 15 MiB build in 3s.
08:40:49 AM
==> Build successful 🎉
08:40:51 AM
==> Deploying...
08:40:51 AM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
08:41:11 AM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
08:41:12 AM
[BUILD-COMMIT] a765a57d29e289c78235204bd1a3f42f8cff1835
08:41:13 AM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
08:41:13 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
08:41:13 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
08:41:13 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
08:41:13 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
08:41:13 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
08:41:13 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
08:41:13 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
08:41:13 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:41:13 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
08:41:13 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
08:41:13 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
08:41:13 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:41:13 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
08:41:13 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
08:41:13 AM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
08:41:13 AM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
08:41:13 AM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
08:41:13 AM
✅ Real game modules loaded successfully!
08:41:13 AM
✅ judges loaded from judges
08:41:13 AM
✅ fotn loaded from fotn
08:41:13 AM
✅ rivalry loaded from rivalry
08:41:13 AM
✅ facilities.py loaded
08:41:13 AM
✅ injury system loaded from systems.injury
08:41:13 AM
✅ media loaded from media
08:41:13 AM
✅ scouting loaded from scouting
08:41:13 AM
✅ traits loaded from traits
08:41:13 AM
✅ condition loaded from condition
08:41:13 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
08:41:13 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
08:41:13 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
08:41:13 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
08:41:13 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
08:41:13 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
08:41:13 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
08:41:13 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:41:13 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
08:41:13 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
08:41:13 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
08:41:13 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:41:13 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
08:41:13 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
08:41:13 AM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
08:41:13 AM
✅ fight engine loaded from fight_integration
08:41:13 AM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
08:41:13 AM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
08:41:13 AM
✅ popularity loaded from popularity
08:41:13 AM
✅ tale_of_tape loaded from tale_of_tape
08:41:13 AM
✅ watchlist loaded from watchlist
08:41:13 AM
✅ card_builder loaded
08:41:13 AM
✅ matchmaking loaded
08:41:13 AM
✅ aging loaded
08:41:13 AM
✅ facilities loaded
08:41:14 AM
✅ maintenance_training loaded
08:41:14 AM
✅ styles loaded
08:41:14 AM
[SAVES-DIR] /var/data/saves env=set
08:41:14 AM
[2026-12-27 16:41:14 +0000] [24] [INFO] Starting gunicorn 23.0.0
08:41:14 AM
[2026-12-27 16:41:14 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
08:41:14 AM
[2026-12-27 16:41:14 +0000] [24] [INFO] Using worker: sync
08:41:14 AM
[2026-12-27 16:41:14 +0000] [25] [INFO] Booting worker with pid: 25
08:41:15 AM
==> Your service is live 🎉
08:41:15 AM
==> 
08:41:15 AM
==> ///////////////////////////////////////////////////////////
08:41:15 AM
==> 
08:41:15 AM
==> Available at your primary URL https://cage-dynasty.onrender.com
08:41:15 AM
==> 
08:41:15 AM
==> ///////////////////////////////////////////////////////////
Menu
08:41:17 AM
127.0.0.1 - - [27/Dec/2026:16:41:17 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
Need better ways to work with logs? Try the Render CLI, Render MCP Server, or set up a log stream integration 

/

Overview
Build Logs
Linked Services
Commits
Build not found
This build may have been deleted, or the link may be incorrect.
0 services selected:

Move

<!-- END van_deploy_log.txt -->
