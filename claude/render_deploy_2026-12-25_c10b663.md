# Render deploy - c10b663 (2026-12-25)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-c10b663 ACCEPTED.

## What was deployed

- Deployed commit: `c10b66360f3cc71da7768ae7a3e1cf86f27940cc` (a docs commit).
- Previous Render commit: `5115abd3b854aa8e80f0d7301ae54220a11fd107` (deployed 2026-12-25, 8:47:59 AM PST).
- Commits between them, oldest first: `7b28d5494d0851559e4534eeb82d29dca29876cc` docs; `b6e24b827cbb71be135832ba6dd6421b6d04b3b5` code (SUB-LOCKIN1, stamina floor 0.75 in the submission lock-in contest); `c10b663` docs. One code commit went live.
- Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 2026-12-25, 1:57:18 PM PST. Duration 32.1s.

## Prediction, given in the architect chat before the deploy (2026-12-25 13:37 and 13:55 PST)

In the Render Shell, `grep -n "^SUB_LOCKIN_FLOOR_ON\|^SUB_LOCKIN_STAMINA_FLOOR" /opt/render/project/src/cage_dynasty_web/fight_engine.py` prints nothing on the old code and two lines on the new: the switch True and the floor 0.75. A page reading was not used: a shift of about one point in submissions cannot be seen on a handful of pages.

## Readings

- Before: NONE TAKEN. Asked for at 13:37 and 13:55; the deploy ran at 1:57 PM without one being pasted. The two names did not exist in the repository before commit `b6e24b8` (they enter in that commit's diff), so the old code could not have printed them; that is an argument from the diff, not a reading.
- After (Van, Render Shell, pasted 2026-12-25 14:02 PST; the shell prompt is left out):

```
738:SUB_LOCKIN_FLOOR_ON             = True
739:SUB_LOCKIN_STAMINA_FLOOR        = 0.75
```

- The line numbers (738, 739) equal the ones cc's commit log printed from the working tree before the commit.
- Result: prediction met on the after reading. Accepted 2026-12-25 14:02 PST on the log gates plus this reading.

## Log gates (the stored log is below; found by text, not by line number)

- Van first pasted the dashboard's list of deploys (13:59); that was not a log and was not used. The log was pasted at 14:01.
- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line follows it (count 1).
- `Checking out commit c10b66360f3cc71da7768ae7a3e1cf86f27940cc in branch main`: count 1.
- `[BUILD-COMMIT] c10b66360f3cc71da7768ae7a3e1cf86f27940cc`: count 1.
- Python 3.13.18. Start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`). The first is the file the shell reading was taken from.
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret 0, token 0, password 0, key= 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears 2 times, as dashboard menu text only; no environment value is in the paste.
- The contest table prints twice in this log, as in the `5115abd` log (TWO-ENGINE-COPIES-OBS1).

## Not covered

- That any fight on the live site came out differently. The reading shows the new floor is in the file the service imports, switched on; it does not show the running process executed it. The measured effect is the forty-seed gate in `claude/sub_lockin_filing_2026-12-25.md` (live SUB 19.90 to 20.99%).
- A before reading (none taken).
- The fight commentary. The player's own fights. Saves made before this deploy. Two visitors at once.

## Deploy log

Verbatim copy of Van's attached paste (dashboard page text included), sha256
`5189e7b9b5bda9e7bf2472eb4d4387855aff7676072c97cc3decb5af4390ae8a`, between
the two marker lines. The shell reading above was typed into the chat after
the attachment and is not part of this file's log block.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dcnedfl9fdbs73do7flg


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
docs: SUB-LOCKIN1 filed (b6e24b8); pins and reference hashes re-pinned
Status
Deploy succeeded|Live
Duration
32.1s
Deployed
Dec 25, 2026
at
1:57:18 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
c10b663

All logs
Search
Search logs


Dec 25, 1:56 PM - 1:58 PM
PST



01:57:21 PM
==> Downloading cache...
01:57:21 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
01:57:21 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
01:57:22 PM
==> Checking out commit c10b66360f3cc71da7768ae7a3e1cf86f27940cc in branch main
01:57:23 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
01:57:23 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
01:57:23 PM
==> Installing Python version 3.13.18...
01:57:29 PM
==> Using Poetry version 2.1.3 (default)
01:57:29 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
01:57:29 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
01:57:30 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
01:57:30 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
01:57:30 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
01:57:30 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
01:57:30 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
01:57:30 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
01:57:30 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
01:57:30 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
01:57:30 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
01:57:30 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
01:57:30 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
01:57:30 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
01:57:30 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
01:57:30 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
01:57:30 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
01:57:30 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
01:57:30 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
01:57:30 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
01:57:30 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
01:57:30 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
01:57:30 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
01:57:30 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
01:57:30 PM
01:57:30 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
01:57:30 PM
01:57:30 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
01:57:30 PM
[notice] To update, run: pip install --upgrade pip
01:57:31 PM
==> Uploading build...
01:57:35 PM
==> Compressed and uploaded 15 MiB build in 3s.
01:57:35 PM
==> Build successful 🎉
01:57:35 PM
==> Deploying...
01:57:36 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
01:57:47 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
01:57:47 PM
[BUILD-COMMIT] c10b66360f3cc71da7768ae7a3e1cf86f27940cc
01:57:48 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
01:57:48 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
01:57:48 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
01:57:48 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
01:57:48 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
01:57:48 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
01:57:48 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
01:57:48 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
01:57:48 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
01:57:48 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
01:57:48 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
01:57:48 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
01:57:48 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
01:57:48 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
01:57:48 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
01:57:48 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
01:57:48 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
01:57:48 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
01:57:48 PM
✅ Real game modules loaded successfully!
01:57:48 PM
✅ judges loaded from judges
01:57:48 PM
✅ fotn loaded from fotn
01:57:48 PM
✅ rivalry loaded from rivalry
01:57:48 PM
✅ facilities.py loaded
01:57:48 PM
✅ injury system loaded from systems.injury
01:57:48 PM
✅ media loaded from media
01:57:48 PM
✅ scouting loaded from scouting
01:57:48 PM
✅ traits loaded from traits
01:57:48 PM
✅ condition loaded from condition
01:57:48 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
01:57:48 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
01:57:48 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
01:57:48 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
01:57:48 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
01:57:48 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
01:57:48 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
01:57:48 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
01:57:48 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
01:57:48 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
01:57:48 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
01:57:48 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
01:57:48 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
01:57:48 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
01:57:48 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
01:57:48 PM
✅ fight engine loaded from fight_integration
01:57:48 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
01:57:48 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
01:57:48 PM
✅ popularity loaded from popularity
01:57:48 PM
✅ tale_of_tape loaded from tale_of_tape
01:57:48 PM
✅ watchlist loaded from watchlist
01:57:48 PM
✅ card_builder loaded
01:57:48 PM
✅ matchmaking loaded
01:57:48 PM
✅ aging loaded
01:57:48 PM
✅ facilities loaded
01:57:48 PM
✅ maintenance_training loaded
01:57:48 PM
✅ styles loaded
01:57:48 PM
[SAVES-DIR] /var/data/saves env=set
01:57:48 PM
[2026-12-25 21:57:48 +0000] [24] [INFO] Starting gunicorn 23.0.0
01:57:48 PM
[2026-12-25 21:57:48 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
01:57:48 PM
[2026-12-25 21:57:48 +0000] [24] [INFO] Using worker: sync
01:57:48 PM
[2026-12-25 21:57:48 +0000] [25] [INFO] Booting worker with pid: 25
01:57:50 PM
==> Your service is live 🎉
01:57:50 PM
==> 
01:57:50 PM
==> ///////////////////////////////////////////////////////////
01:57:50 PM
==> 
01:57:50 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
01:57:50 PM
==> 
01:57:50 PM
==> ///////////////////////////////////////////////////////////
01:57:53 PM
127.0.0.1 - - [25/Dec/2026:21:57:53 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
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
