# Render deploy - 95a6d55 (2026-12-22)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-95a6d55 ACCEPTED.

## What was deployed

- Deployed commit: `95a6d557de5560bd6cec4f567bca5a62bef85017` (a docs commit).
- Previous Render commit: `071e726b7e6fd7daf32b721b6234cb8cb63c567c` (deployed 2026-12-21, 8:59 PM PST).
- Commits between them, oldest first: `fcac73c4c8b74a9081a864ab3acd934392bf5664` code (KO-BUILD1, real knockouts); `95a6d55` docs. One code commit went live.
- Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 2026-12-22, 10:27:42 PM PST. Duration 37.8s.

## Prediction, given in the architect chat before the deploy (21:45 and 22:21 PST)

On the new code about one starting-year fight in five ends in a KO, so "KO" appears by name in champions' fight rows. On the old code a KO is about one fight in 170. For about 16 champion fights, about three KO rows; none would not be accepted (about a 3% chance at a 20% rate).

## Readings

- Before (Van, pasted 22:26 PST, the live site on `071e726`, new game, week 0, five champions' pages). Fight-history rows, founding rows excluded: Heavyweight SUB, TKO, TKO; Light Heavyweight TKO, TKO, TKO, TKO; Middleweight DEC, TKO, DEC; Lightweight SUB, TKO, SUB; Bantamweight SUB, DEC, DEC. Total 16 fights: KO 0, TKO 8, SUB 4, DEC 4.
- After (Van, pasted 22:35 PST, the live site on `95a6d55`, new game, week 0, five champions' pages, one pasted twice): Lightweight TKO, TKO, TKO; Heavyweight TKO, TKO, TKO, TKO; Light Heavyweight loss TKO, loss TKO, SUB, SUB; Middleweight KO, TKO, KO, KO; Welterweight KO, KO, SUB. Total 18 fights: KO 5, TKO 10, SUB 3, DEC 0. One reign line reads "Won from ... KO".
- Result: prediction met. Accepted 2026-12-22 22:35 PST on the log gates plus this reading.

## Log gates (the stored log is below; found by text, not by line number)

- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line follows it.
- `Checking out commit 95a6d557de5560bd6cec4f567bca5a62bef85017 in branch main`: count 1.
- `[BUILD-COMMIT] 95a6d557de5560bd6cec4f567bca5a62bef85017`: count 1.
- Python 3.13.18. Start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`).
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret_key 0, token 0, password 0, key 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears 2 times, as dashboard menu text only; no environment value is in the paste.

## Not covered

- Five champions' pages in one world before and one world after: proof that KO results exist, not a rate.
- The player's own fights. The fight commentary (no gate read any). A playtest was asked for.
- A save made before this deploy opened on the new code (owed since the `fd0cf8f` deploy).
- Two visitors at once; memory under load.

## Seen on the pages, not acted on

Filed as backlog rows dated 2026-12-22 and 2026-12-23: a champion with two losses after his reign began who still holds the belt (answered by CHAMP-NO-NONTITLE1); belts concentrated in one or two camps (BELT-CAMP-SPREAD1); a 73-rated champion above fighters rated 85 and 83; a "Knockout Artist" trait on a fighter with Power 66; "By KO n" on TKO wins, every fighter at 5'10" with a 72" reach, and a backwards "Cutting from" label (fixed, not yet deployed: LABELS1 and HEIGHT-REACH1).

## Deploy log

Verbatim copy of Van's paste (dashboard page text included), sha256
`6dbf03a4765700ad06f8170867e1e72c942bf9c2dfd58fbb3e7d4bb85059bc0f`, between
the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dclmjni9lscs73cal6s0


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
docs: KO-BUILD1 filing, fcac73c pins, 071e726 deploy filing, 2026-12-22 rulings
Status
Deploy succeeded|Live
Duration
37.8s
Deployed
Dec 22, 2026
at
10:27:42 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
95a6d55

All logs
Search
Search logs


Live tail



10:27:45 PM
==> Downloading cache...
10:27:45 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
10:27:46 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
10:27:47 PM
==> Checking out commit 95a6d557de5560bd6cec4f567bca5a62bef85017 in branch main
10:27:47 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
Menu
10:27:47 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
10:27:47 PM
==> Installing Python version 3.13.18...
10:27:53 PM
==> Using Poetry version 2.1.3 (default)
10:27:53 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
10:27:53 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
10:27:53 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
10:27:53 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
10:27:53 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
10:27:53 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
10:27:53 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
10:27:53 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
10:27:53 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
10:27:53 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
10:27:53 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
10:27:53 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
10:27:53 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
10:27:53 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
10:27:53 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
10:27:53 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
10:27:53 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
10:27:53 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
10:27:53 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
10:27:53 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
10:27:53 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
10:27:53 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
10:27:53 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
10:27:53 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
10:27:54 PM
10:27:54 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
10:27:54 PM
10:27:54 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
10:27:54 PM
[notice] To update, run: pip install --upgrade pip
10:27:55 PM
==> Uploading build...
10:28:00 PM
==> Deploying...
10:28:00 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
10:27:59 PM
==> Compressed and uploaded 15 MiB build in 3s.
10:27:59 PM
==> Build successful 🎉
10:28:16 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
10:28:17 PM
[BUILD-COMMIT] 95a6d557de5560bd6cec4f567bca5a62bef85017
10:28:18 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
10:28:18 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
10:28:18 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
10:28:18 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
10:28:18 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
10:28:18 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
10:28:18 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
10:28:18 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
10:28:18 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
10:28:18 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
10:28:18 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
10:28:18 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
10:28:18 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
10:28:18 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
10:28:18 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
10:28:18 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
10:28:18 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
10:28:18 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
10:28:18 PM
✅ Real game modules loaded successfully!
10:28:18 PM
✅ judges loaded from judges
10:28:18 PM
✅ fotn loaded from fotn
10:28:18 PM
✅ rivalry loaded from rivalry
10:28:18 PM
✅ facilities.py loaded
10:28:18 PM
✅ injury system loaded from systems.injury
10:28:18 PM
✅ media loaded from media
10:28:18 PM
✅ scouting loaded from scouting
10:28:18 PM
✅ traits loaded from traits
10:28:18 PM
✅ condition loaded from condition
10:28:18 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
10:28:18 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
10:28:18 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
10:28:18 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
10:28:18 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
10:28:18 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
10:28:18 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
10:28:18 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
10:28:18 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
10:28:18 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
10:28:18 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
10:28:18 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
10:28:18 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
10:28:18 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
10:28:18 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
10:28:18 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
10:28:18 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
10:28:18 PM
✅ fight engine loaded from fight_integration
10:28:18 PM
✅ popularity loaded from popularity
10:28:18 PM
✅ tale_of_tape loaded from tale_of_tape
10:28:18 PM
✅ watchlist loaded from watchlist
10:28:18 PM
✅ card_builder loaded
10:28:18 PM
✅ matchmaking loaded
10:28:18 PM
✅ aging loaded
10:28:18 PM
✅ facilities loaded
10:28:18 PM
✅ maintenance_training loaded
10:28:18 PM
✅ styles loaded
10:28:18 PM
[SAVES-DIR] /var/data/saves env=set
10:28:18 PM
[2026-12-23 06:28:18 +0000] [24] [INFO] Starting gunicorn 23.0.0
10:28:18 PM
[2026-12-23 06:28:18 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
10:28:18 PM
[2026-12-23 06:28:18 +0000] [24] [INFO] Using worker: sync
10:28:18 PM
[2026-12-23 06:28:18 +0000] [25] [INFO] Booting worker with pid: 25
10:28:20 PM
==> Your service is live 🎉
10:28:20 PM
==> 
10:28:20 PM
==> ///////////////////////////////////////////////////////////
10:28:20 PM
==> 
10:28:20 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
10:28:20 PM
==> 
10:28:20 PM
==> ///////////////////////////////////////////////////////////
10:28:23 PM
127.0.0.1 - - [23/Dec/2026:06:28:23 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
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
