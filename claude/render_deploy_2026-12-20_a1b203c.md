# Render deploy - a1b203c (2026-12-20)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-a1b203c LOG GATES PASS, RUNTIME READING NOT REPORTED. Filed late, on 2026-12-21.

## What was deployed

- Deployed commit: `a1b203cc1b04e99358d3c5bd12a43acf06028d70` (a docs commit).
- Previous Render commit: `a2a84d69e42a272fe4e12071e634eb005299728d` (deployed 2026-12-18).
- Commits between them, oldest first: `bc466317f7351bec1cdcb8a1f36b08ab7d554cd4` docs; `60c98875478d1bdb147adb08ff36903474d3d1a4` code (STAT-CURVE1); `a1b203c` docs. One code commit went live.
- Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 2026-12-20, 9:03 AM PST.

## Prediction and readings

- Prediction, given in the architect chat before the deploy: on a new game, at most one of the nine champions has three or more stats at exactly 99. Stated with it: this is a likelihood, not an impossibility; on the measured figures the new code would miss it by chance about 1 time in 25.
- Before reading: NOT TAKEN.
- After reading: NOT REPORTED. Asked on 2026-12-20.
- Result: the deploy is shown by its log. It has no runtime evidence that the new code executed.

## Log gates (the stored log is below; found by text, not by line number)

- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line follows it.
- `Checking out commit a1b203cc1b04e99358d3c5bd12a43acf06028d70 in branch main`.
- `[BUILD-COMMIT] a1b203cc1b04e99358d3c5bd12a43acf06028d70`. The full SHA appears 2 times in the paste.
- Python 3.13.18.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`).
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1. `Your service is live` follows it.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret_key 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears 2 times, as dashboard menu text only; no environment value is in the paste.

## Not covered

- Any runtime reading, before or after.
- An existing save opened on the new code (still owed from the `fd0cf8f` deploy).
- Player training on a stat of 96 to 99.
- Two visitors at once; memory under load.

## Deploy log

Verbatim copy of Van's paste (dashboard page text included), sha256
`145b37d63c455a823f204a1b79e78ca2434b71ab5df905a8bb10a827fb052520`, between
the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dck0kjd9el5s73b4kgrg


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
docs: file STAT-CURVE1 (60c9887) and re-pin the five arms
Status
Deploy succeeded|Live
Duration
40.8s
Deployed
Dec 20, 2026
at
9:03:09 AM
PST

Trigger
Manually deployed by you via Dashboard
Source
a1b203c

All logs
Search
Search logs


Dec 20, 9:02 AM - 9:04 AM
PST



09:03:13 AM
==> Downloading cache...
09:03:13 AM
==> Cloning from https://github.com/vandopex/cage_dynasty
09:03:13 AM
==> Downloaded and extracted 1.1 MiB cache in 0s.
09:03:15 AM
==> Checking out commit a1b203cc1b04e99358d3c5bd12a43acf06028d70 in branch main
09:03:16 AM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
09:03:16 AM
==> Docs on specifying a Python version: https://render.com/docs/python-version
09:03:16 AM
==> Installing Python version 3.13.18...
09:03:22 AM
==> Using Poetry version 2.1.3 (default)
09:03:22 AM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
09:03:22 AM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
09:03:22 AM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
09:03:22 AM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
09:03:22 AM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
09:03:22 AM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
09:03:22 AM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
09:03:22 AM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
09:03:22 AM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
09:03:22 AM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
09:03:22 AM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:03:22 AM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
09:03:22 AM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
09:03:22 AM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
09:03:22 AM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
09:03:22 AM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
09:03:22 AM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
09:03:22 AM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
09:03:22 AM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
09:03:22 AM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
09:03:22 AM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
09:03:22 AM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
09:03:22 AM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
09:03:22 AM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
09:03:23 AM
09:03:23 AM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
09:03:23 AM
09:03:23 AM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
09:03:23 AM
[notice] To update, run: pip install --upgrade pip
09:03:24 AM
==> Uploading build...
09:03:30 AM
==> Compressed and uploaded 15 MiB build in 6s.
09:03:30 AM
==> Build successful 🎉
09:03:31 AM
==> Deploying...
09:03:31 AM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
09:03:47 AM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
09:03:48 AM
[BUILD-COMMIT] a1b203cc1b04e99358d3c5bd12a43acf06028d70
09:03:49 AM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
09:03:49 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
09:03:49 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
09:03:49 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
09:03:49 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
09:03:49 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
09:03:49 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
09:03:49 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
09:03:49 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:03:49 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
09:03:49 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
09:03:49 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
09:03:49 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:03:49 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
09:03:49 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
09:03:49 AM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
09:03:49 AM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
09:03:49 AM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
09:03:49 AM
✅ Real game modules loaded successfully!
09:03:49 AM
✅ judges loaded from judges
09:03:49 AM
✅ fotn loaded from fotn
09:03:49 AM
✅ rivalry loaded from rivalry
09:03:49 AM
✅ facilities.py loaded
09:03:49 AM
✅ injury system loaded from systems.injury
09:03:49 AM
✅ media loaded from media
09:03:49 AM
✅ scouting loaded from scouting
09:03:49 AM
✅ traits loaded from traits
09:03:49 AM
✅ condition loaded from condition
09:03:49 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
09:03:49 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
09:03:49 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
09:03:49 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
09:03:49 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
09:03:49 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
09:03:49 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
09:03:49 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:03:49 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
09:03:49 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
09:03:49 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
09:03:49 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:03:49 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
09:03:49 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
09:03:49 AM
✅ fight engine loaded from fight_integration
09:03:49 AM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
09:03:49 AM
✅ popularity loaded from popularity
09:03:49 AM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
09:03:49 AM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
09:03:49 AM
✅ tale_of_tape loaded from tale_of_tape
09:03:49 AM
✅ watchlist loaded from watchlist
09:03:49 AM
✅ card_builder loaded
09:03:49 AM
✅ matchmaking loaded
09:03:49 AM
✅ aging loaded
09:03:49 AM
✅ facilities loaded
09:03:49 AM
✅ maintenance_training loaded
09:03:49 AM
✅ styles loaded
09:03:49 AM
[SAVES-DIR] /var/data/saves env=set
09:03:49 AM
[2026-12-20 17:03:49 +0000] [24] [INFO] Starting gunicorn 23.0.0
09:03:49 AM
[2026-12-20 17:03:49 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
09:03:49 AM
[2026-12-20 17:03:49 +0000] [24] [INFO] Using worker: sync
09:03:49 AM
[2026-12-20 17:03:49 +0000] [25] [INFO] Booting worker with pid: 25
09:03:50 AM
==> Your service is live 🎉
09:03:50 AM
==> 
09:03:50 AM
==> ///////////////////////////////////////////////////////////
09:03:50 AM
==> 
09:03:50 AM
==> Available at your primary URL https://cage-dynasty.onrender.com
09:03:50 AM
==> 
09:03:50 AM
==> ///////////////////////////////////////////////////////////
09:03:53 AM
127.0.0.1 - - [20/Dec/2026:17:03:53 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
Menu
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
