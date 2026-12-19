# Render deploy - a2a84d6 (2026-12-18)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-a2a84d6 ACCEPTED.

## What was deployed

- Deployed commit: `a2a84d69e42a272fe4e12071e634eb005299728d` (a docs commit).
- Previous Render commit: `fd0cf8f` (deployed 2026-12-14).
- Commits between them, oldest first: `c66da20` docs; `8aa7010d598e80cb4d13aba1e21914891771a810` code (WORLDGEN-CLEANUP1 commit 1); `ebfa8d4a22180243ee38082ff4c132a6b91539bd` docs; `e48aea27b897d72406445a9dc0fbd78613a66743` code (commit 2a); `a54e12c1518ba2225896bd2dbe4e5fce2ce3e5db` code (commit 2b); `a2a84d6` docs. Three code commits went live together.
- Runtime files changed: not listed here; `git diff --name-only fd0cf8f a2a84d6 -- cage_dynasty_web narrative` gives them.
- Released by Van in the architect chat, 2026-12-18 20:52 PST: "deploy". Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 8:59:45 PM PST. Duration 45.1s.

## Prediction and readings

- Prediction, given in the architect chat after 20:52 PST and before the deploy: on a new game, (a) at least one top fighter shows a stat of 96 or higher; (b) at least one fighter is rated exactly 78 or 79. Stated with it: that the old code cannot produce (b) is inferred from the old rating targets and was not measured; whether the fighter page displays a stat above 95 was not measured.
- Before reading: NOT TAKEN. The old code is no longer on Render.
- After reading 1 (Van, pasted 21:15 PST, new game, week 0, Division Ladder, Bantamweight): champion 78 OVR. 31 fighters listed. Nobody at 80 or more. Next highest 76, 75, 74. Lowest 46.
- After reading 2 (Van, pasted 21:17 PST, same game, the Welterweight champion's fighter page): 87 Overall. Boxing 99, Speed 99, Takedowns 99, Clinch Ctrl 99, Fight IQ 99, Composure 96, Defense 95. The page prints the values above 95 as rolled.
- Result: (a) met. (b) met by the 78; its old-code side remains inferred.

## Log gates (the stored log is below; found by text, not by line number)

- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line is the next log line.
- `Checking out commit a2a84d69e42a272fe4e12071e634eb005299728d in branch main`.
- `[BUILD-COMMIT] a2a84d69e42a272fe4e12071e634eb005299728d`. The full SHA appears 2 times in the paste.
- Python 3.13.18. Start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`).
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1. App lines end before `Starting gunicorn`.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret_key 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears as dashboard menu text only; no environment value is in the paste.

## Not covered

- A before reading on `fd0cf8f`.
- An existing save opened on the new code (asked three times on 2026-12-18, not reported; also still owed from the `fd0cf8f` deploy).
- Whether a training write lowers a stat of 96 to 99 to 95.
- Method shares, pace and title fights in live weeks on the new fighters.
- Two visitors at once; memory under load.

## Seen on the two pages, not acted on

Filed as backlog rows dated 2026-12-18: STAT-99-PILEUP-OBS1, STYLE-LABEL-OBS1, SIM-YEAR-BOOKING-OBS2, BADGE-COMPLETE-OBS1, REACH-DISPLAY1, SETUP-TRAIT-AGE-OBS1, DIVISION-NO-80-SEEN1.

## Deploy log

Verbatim copy of Van's paste (dashboard page text included), sha256
`00a42b6678ee5c5fe3a5cfb7de5a4454e5e6ee0eb3b3b15c6dfcddc17e277f27`, between
the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dcj0ug8n74is73a9l5e0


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
docs: file WORLDGEN-CLEANUP1 commit 2 (e48aea2, a54e12c) and re-pin the five arms
Status
Deploy succeeded|Live
Duration
45.1s
Deployed
Dec 18, 2026
at
8:59:45 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
a2a84d6

All logs
Search
Search logs


Live tail



08:59:49 PM
==> Downloading cache...
08:59:49 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
08:59:49 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
08:59:50 PM
==> Checking out commit a2a84d69e42a272fe4e12071e634eb005299728d in branch main
08:59:51 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
08:59:51 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
08:59:51 PM
==> Installing Python version 3.13.18...
08:59:56 PM
==> Using Poetry version 2.1.3 (default)
08:59:56 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
08:59:56 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
08:59:57 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
08:59:57 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
08:59:57 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
08:59:57 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
08:59:57 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
08:59:57 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
08:59:57 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
08:59:57 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
08:59:57 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:59:57 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
08:59:57 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
08:59:57 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
08:59:57 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
08:59:57 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
08:59:57 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
08:59:57 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
08:59:57 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
08:59:57 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
08:59:57 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
08:59:57 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
08:59:57 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
08:59:57 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
08:59:57 PM
08:59:57 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
08:59:57 PM
08:59:57 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
08:59:57 PM
[notice] To update, run: pip install --upgrade pip
08:59:58 PM
==> Uploading build...
09:00:02 PM
==> Deploying...
09:00:03 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
09:00:02 PM
==> Compressed and uploaded 15 MiB build in 3s.
09:00:02 PM
==> Build successful 🎉
09:00:26 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
09:00:27 PM
[BUILD-COMMIT] a2a84d69e42a272fe4e12071e634eb005299728d
09:00:28 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
09:00:28 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
09:00:28 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
09:00:28 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
09:00:28 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
09:00:28 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
09:00:28 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
09:00:28 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
09:00:28 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:00:28 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
09:00:28 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
09:00:28 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
09:00:28 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:00:28 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
09:00:28 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
09:00:28 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
09:00:28 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
09:00:28 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
09:00:28 PM
✅ Real game modules loaded successfully!
09:00:28 PM
✅ judges loaded from judges
09:00:28 PM
✅ fotn loaded from fotn
09:00:28 PM
✅ rivalry loaded from rivalry
09:00:28 PM
✅ facilities.py loaded
09:00:28 PM
✅ injury system loaded from systems.injury
09:00:29 PM
✅ media loaded from media
09:00:29 PM
✅ scouting loaded from scouting
09:00:29 PM
✅ traits loaded from traits
09:00:29 PM
✅ condition loaded from condition
09:00:29 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
09:00:29 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
09:00:29 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
09:00:29 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
09:00:29 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
09:00:29 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
09:00:29 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
09:00:29 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:00:29 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
09:00:29 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
09:00:29 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
09:00:29 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:00:29 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
09:00:29 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
09:00:29 PM
✅ fight engine loaded from fight_integration
09:00:29 PM
✅ popularity loaded from popularity
09:00:29 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
09:00:29 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
09:00:29 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
09:00:29 PM
✅ tale_of_tape loaded from tale_of_tape
09:00:29 PM
✅ watchlist loaded from watchlist
09:00:29 PM
✅ card_builder loaded
09:00:29 PM
✅ matchmaking loaded
09:00:29 PM
✅ aging loaded
09:00:29 PM
✅ facilities loaded
09:00:29 PM
✅ maintenance_training loaded
09:00:29 PM
✅ styles loaded
09:00:29 PM
[SAVES-DIR] /var/data/saves env=set
09:00:29 PM
[2026-12-19 05:00:29 +0000] [24] [INFO] Starting gunicorn 23.0.0
09:00:29 PM
[2026-12-19 05:00:29 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
09:00:29 PM
[2026-12-19 05:00:29 +0000] [24] [INFO] Using worker: sync
09:00:29 PM
[2026-12-19 05:00:29 +0000] [49] [INFO] Booting worker with pid: 49
09:00:29 PM
127.0.0.1 - - [19/Dec/2026:05:00:29 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
09:00:31 PM
==> Your service is live 🎉
09:00:31 PM
==> 
09:00:31 PM
==> ///////////////////////////////////////////////////////////
09:00:31 PM
==> 
09:00:31 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
09:00:31 PM
==> 
09:00:31 PM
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

END OF FILING
