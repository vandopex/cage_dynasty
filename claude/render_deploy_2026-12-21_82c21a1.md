# Render deploy - 82c21a1 (2026-12-21)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-82c21a1 ACCEPTED.

## What was deployed

- Deployed commit: `82c21a1590eb5e521ab3deddd516f280c8f6f073` (a docs commit).
- Previous Render commit: `a1b203cc1b04e99358d3c5bd12a43acf06028d70` (deployed 2026-12-20).
- Commits between them, oldest first: `7c6057383d0a4021ee8467ddb79f202ba2b9a174` code (RATING-RULER1); `c56c0a6ca2549e98d46efaea1d3ac25f73aa8037` code (RANKINGS-E); `0923caabe3c5d0f7169d72eada77d6edab562310` code (LIVE-REST-LEAK1); `82c21a1` docs. Three code commits went live together.
- Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 2026-12-21, 2:52:35 PM PST. Duration 39.3s.

## Predictions, given in the architect chat before the deploy

1. `LEAD-TIME SKIP` lines appear in the Render log after a new game. The old code cannot print that text.
2. No two of a fighter's starting fights are fewer than 9 events apart. In ten test worlds on the new code the smallest gap was 9; on the old code about half of all gaps were under 8.
3. No champion shows more than 4 title defenses. Stated with it: a strong likelihood, not a certainty.

## Readings

- Before (Van, pasted 14:52 PST, the live site on `a1b203c`, new game, week 0): champion defenses shown Lightweight 8 (record 8-0), Heavyweight 5, Featherweight 5, a past Strawweight reign 5, Light Heavyweight 4 then 1, a past Middleweight reign 4. Heavyweight champion's fights at events 6, 13, 19, 31, 36, 44 (gaps 7, 6, 12, 5, 8). Light Heavyweight champion's fights at events 3, 16, 25, 33, 42, 56, 60 (gaps 13, 9, 8, 9, 14, 4).
- After (Van, pasted 15:05 PST, new game, week 0, four champion pages): Heavyweight fights at events 4, 17, 36, 54 (gaps 13, 19, 18), 2 defenses. Light Heavyweight 3, 16, 35, 59 (13, 19, 24), 1 defense. Middleweight, founding champion, 7, 27, 46 (20, 19), 2 defenses. Welterweight, founding champion, 8, 26, 45 (18, 19), 2 defenses. Van: "took about 20 sec to load the universe."
- After (Van, pasted 15:09 PST, from the Render Logs search): five lines, among them `[LEAD-TIME SKIP] Mike Smith vs Zabit Nurmagomedov → Cage Dynasty 64 (cooldown past filed week)` and `[LEAD-TIME SKIP] Dennis Adams vs Chan Sung Lim → Cage Dynasty 65 (cooldown past filed week)`.
- Result: prediction 1 met. Prediction 2 met on the four pages read. Prediction 3 met on the four pages read; five champions were not read.

## Log gates (the stored log is below; found by text, not by line number)

- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line follows it.
- `Checking out commit 82c21a1590eb5e521ab3deddd516f280c8f6f073 in branch main`: count 1.
- `[BUILD-COMMIT] 82c21a1590eb5e521ab3deddd516f280c8f6f073`: count 1.
- Python 3.13.18. Start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`).
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret_key 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears 2 times, as dashboard menu text only; no environment value is in the paste.
- No new game ran inside the log window, so the paste itself holds no `LEAD-TIME SKIP` line; those came from the later Logs search.

## Not covered

- RATING-RULER1 has no reading of its own; every champion read is rated at or below his ceiling, which the old code could also show.
- Five of the nine champions; any fighter who is not a champion.
- The player's own bookings and offers.
- A save made before this deploy opened on the new code (owed since the `fd0cf8f` deploy).
- Two visitors at once; memory under load.

## Seen on the pages, not acted on

Filed as backlog rows dated 2026-12-21: CHAMP-NONTITLE-OBS1, HEIGHT-REACH-SAME-OBS1, CUTTING-LABEL-OBS1, KO-LINE-COUNTS-TKO-OBS1, FOUNDING-FIGHT-IDEA1.

## Deploy log

Verbatim copy of Van's paste (dashboard page text included), sha256
`96c3cb14aac732d606e996976b6fca3fe056dfe85031e8c947229a624720616c`, between
the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dckqrcvlot8c73c9f4ng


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


Changelog
Status

Collapse
docs: file RATING-RULER1, RANKINGS-E, LIVE-REST-LEAK1 and the a1b203c deploy; re-pin the five arms
Status
Deploy succeeded|Live
Duration
39.3s
Deployed
Dec 21, 2026
at
2:52:35 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
82c21a1

All logs
Search
Search logs


Dec 21, 2:51 PM - 2:54 PM
PST



02:52:39 PM
==> Downloading cache...
02:52:39 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
02:52:39 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
02:52:40 PM
==> Checking out commit 82c21a1590eb5e521ab3deddd516f280c8f6f073 in branch main
02:52:41 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
02:52:41 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
02:52:41 PM
==> Installing Python version 3.13.18...
02:52:46 PM
==> Using Poetry version 2.1.3 (default)
02:52:46 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
02:52:46 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
02:52:47 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
02:52:47 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
02:52:47 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
02:52:47 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
02:52:47 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
02:52:47 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
02:52:47 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
02:52:47 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
02:52:47 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
02:52:47 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
02:52:47 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
02:52:47 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
02:52:47 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
02:52:47 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
02:52:47 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
02:52:47 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
02:52:47 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
02:52:47 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
02:52:47 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
02:52:47 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
02:52:47 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
02:52:47 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
02:52:47 PM
02:52:47 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
02:52:47 PM
02:52:47 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
02:52:47 PM
[notice] To update, run: pip install --upgrade pip
02:52:48 PM
==> Uploading build...
02:52:51 PM
==> Compressed and uploaded 15 MiB build in 3s.
02:52:51 PM
==> Build successful 🎉
02:52:52 PM
==> Deploying...
02:52:52 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
02:53:10 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
02:53:11 PM
[BUILD-COMMIT] 82c21a1590eb5e521ab3deddd516f280c8f6f073
02:53:12 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
02:53:12 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
02:53:12 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
02:53:12 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
02:53:12 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
02:53:12 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
02:53:12 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
02:53:12 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
02:53:12 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
02:53:12 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
02:53:12 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
02:53:12 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
02:53:12 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
02:53:12 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
02:53:12 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
02:53:12 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
02:53:12 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
02:53:12 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
02:53:12 PM
✅ Real game modules loaded successfully!
02:53:12 PM
✅ judges loaded from judges
02:53:12 PM
✅ fotn loaded from fotn
02:53:12 PM
✅ rivalry loaded from rivalry
02:53:12 PM
✅ facilities.py loaded
02:53:12 PM
✅ injury system loaded from systems.injury
02:53:12 PM
✅ media loaded from media
02:53:12 PM
✅ scouting loaded from scouting
02:53:12 PM
✅ traits loaded from traits
02:53:12 PM
✅ condition loaded from condition
02:53:13 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
02:53:13 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
02:53:13 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
02:53:13 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
02:53:13 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
02:53:13 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
02:53:13 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
02:53:13 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
02:53:13 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
02:53:13 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
02:53:13 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
02:53:13 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
02:53:13 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
02:53:13 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
02:53:13 PM
✅ fight engine loaded from fight_integration
02:53:13 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
02:53:13 PM
✅ popularity loaded from popularity
02:53:13 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
02:53:13 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
02:53:13 PM
✅ tale_of_tape loaded from tale_of_tape
02:53:13 PM
✅ watchlist loaded from watchlist
02:53:13 PM
✅ card_builder loaded
02:53:13 PM
✅ matchmaking loaded
02:53:13 PM
✅ aging loaded
02:53:13 PM
✅ facilities loaded
02:53:13 PM
✅ maintenance_training loaded
02:53:13 PM
✅ styles loaded
02:53:13 PM
[SAVES-DIR] /var/data/saves env=set
02:53:13 PM
[2026-12-21 22:53:13 +0000] [23] [INFO] Starting gunicorn 23.0.0
02:53:13 PM
[2026-12-21 22:53:13 +0000] [23] [INFO] Listening at: http://0.0.0.0:10000 (23)
02:53:13 PM
[2026-12-21 22:53:13 +0000] [23] [INFO] Using worker: sync
02:53:13 PM
[2026-12-21 22:53:13 +0000] [46] [INFO] Booting worker with pid: 46
02:53:13 PM
127.0.0.1 - - [21/Dec/2026:22:53:13 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
02:53:15 PM
==> Your service is live 🎉
02:53:15 PM
==> 
02:53:15 PM
==> ///////////////////////////////////////////////////////////
02:53:15 PM
==> 
02:53:15 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
02:53:15 PM
==> 
02:53:15 PM
==> ///////////////////////////////////////////////////////////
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
