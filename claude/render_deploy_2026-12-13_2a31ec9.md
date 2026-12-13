# Render deploy — 2a31ec9 (2026-12-13)

Filed in the form of `claude/deploy_procedure.md` v2.0, step 12. The deploy
itself ran before v2.0 was written. Backlog row: RENDER-DEPLOY-2a31ec9 ACCEPTED.

## What was deployed

- Deployed commit: `2a31ec9560e186c5db235435a5d190f28f9c144b` (a docs commit).
- Previous Render commit: `095c478b31828b878431594a502bbc466e0e4794`.
- Runtime set between them: `cage_dynasty_web/routes.py` only, changed by
  `0e1115af9dcf1f0f5bcb68f9d2555f7eac6843c7` (GIT-PULL-REMOVE1).

## Prediction and readings

- Prediction, given in the architect chat before the deploy: after the
  deploy, GET `/api/git-pull` returns a "Not Found" page; the old code
  returns the "invalid token" JSON.
- Before: 08:28 PST. After: 08:45 PST. Service live: 08:39:59 AM PST
  (log line 224). Both readings are in the Van-reported evidence below.

## Log gates (line numbers are in the stored log below)

- `:8` checkout line carries the full deployed SHA.
- `:100` `[BUILD-COMMIT]` carries the same full SHA.
- `:10` Python 3.13.18. `:98` start command
  `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `:136` `world_init: FULL fight engine loaded`, count 1.
- `:186`, `:188`, `:190` three `[IMPORT-PATH-PROOF]` lines under
  `/opt/render/project/src/`.
- `:212` `[SAVES-DIR] /var/data/saves env=set`.
- `:220` one `Booting worker` line; app lines end at `:212`, before
  `Starting gunicorn` at `:214`.
- Whole-log search, case-insensitive: warning 0, error 0, Traceback 0,
  SECRET_KEY 0, fallback 1 — the one hit is inside the line at `:136`.

## Not covered

Van's existing save and cookie on the new code (asked, not reported as of
this filing); a new game on this code; two visitors; memory under load;
PythonAnywhere's running copy; git history.

## Van-reported evidence

Verbatim copy of `outputs/render_deploy_2a31ec9/van_reported_evidence.md`,
between the two marker lines.

<!-- BEGIN van_reported_evidence.md -->
# Van-reported evidence — Render deploy 2a31ec9

## Van-reported in the architect chat (browser)

- 2026-12-13 08:28 PST, GET https://cage-dynasty.onrender.com/api/git-pull
  in Van's browser: {"message":"invalid token","status":"error"}
- 2026-12-13 08:45 PST, same URL: "Not Found / The requested URL was not
  found on the server. If you entered the URL manually please check your
  spelling and try again."

## Van-reported dashboard header, pasted to the architect chat 2026-12-13 08:46 PST; not in van_deploy_log.txt

- deploy id: dep-dcfckdutlv9c73d4ttsg
- Status: Deploy succeeded | Live
- Duration: 39.8s
- Deployed: Dec 13, 2026 at 8:39:19 AM PST
- Trigger: Manually deployed by you via Dashboard
- Source: 2a31ec9
<!-- END van_reported_evidence.md -->

## Deploy log

Verbatim copy of `outputs/render_deploy_2a31ec9/van_deploy_log.txt`, sha256
`d83d1fd1319773e7fa869403f7470bd50ba7db659e66c2fc5a57dfb9c57ec908`, between
the two marker lines.

<!-- BEGIN van_deploy_log.txt -->
08:39:23 AM
==> Downloading cache...
08:39:23 AM
==> Cloning from https://github.com/vandopex/cage_dynasty
08:39:23 AM
==> Downloaded and extracted 1.1 MiB cache in 0s.
08:39:24 AM
==> Checking out commit 2a31ec9560e186c5db235435a5d190f28f9c144b in branch main
08:39:24 AM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
08:39:24 AM
==> Docs on specifying a Python version: https://render.com/docs/python-version
08:39:24 AM
==> Installing Python version 3.13.18...
08:39:30 AM
==> Using Poetry version 2.1.3 (default)
08:39:30 AM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
08:39:30 AM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
08:39:30 AM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
08:39:30 AM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
08:39:30 AM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
08:39:30 AM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
08:39:30 AM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:39:30 AM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
08:39:30 AM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:39:30 AM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
08:39:30 AM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:39:30 AM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
08:39:30 AM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:39:30 AM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
08:39:31 AM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:39:31 AM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
08:39:31 AM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:39:31 AM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
08:39:31 AM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
08:39:31 AM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
08:39:31 AM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
08:39:31 AM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
08:39:31 AM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
08:39:31 AM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
08:39:31 AM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
08:39:31 AM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
08:39:31 AM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
08:39:31 AM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
08:39:31 AM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
08:39:31 AM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
08:39:31 AM

08:39:31 AM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
08:39:31 AM

08:39:31 AM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
08:39:31 AM
[notice] To update, run: pip install --upgrade pip
08:39:32 AM
==> Uploading build...
08:39:37 AM
==> Uploaded in 1.9s. Compression took 3.1s
08:39:37 AM
==> Build successful 🎉
08:39:38 AM
==> Deploying...
08:39:38 AM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
08:39:53 AM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
08:39:54 AM
[BUILD-COMMIT] 2a31ec9560e186c5db235435a5d190f28f9c144b
08:39:55 AM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
08:39:55 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
08:39:55 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
08:39:55 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
08:39:55 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
08:39:55 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
08:39:55 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
08:39:55 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
08:39:55 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:39:55 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
08:39:55 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
08:39:55 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
08:39:55 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:39:55 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
08:39:55 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
08:39:55 AM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
08:39:55 AM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
08:39:55 AM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
08:39:55 AM
✅ Real game modules loaded successfully!
08:39:55 AM
✅ judges loaded from judges
08:39:55 AM
✅ fotn loaded from fotn
08:39:55 AM
✅ rivalry loaded from rivalry
08:39:55 AM
✅ facilities.py loaded
08:39:55 AM
✅ injury system loaded from systems.injury
08:39:55 AM
✅ media loaded from media
08:39:55 AM
✅ scouting loaded from scouting
08:39:55 AM
✅ traits loaded from traits
08:39:55 AM
✅ condition loaded from condition
08:39:55 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
08:39:55 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
08:39:55 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
08:39:55 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
08:39:55 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
08:39:55 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
08:39:55 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
08:39:55 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:39:55 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
08:39:55 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
08:39:55 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
08:39:55 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:39:55 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
08:39:55 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
08:39:55 AM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
08:39:55 AM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
08:39:55 AM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
08:39:55 AM
✅ fight engine loaded from fight_integration
08:39:55 AM
✅ popularity loaded from popularity
08:39:55 AM
✅ tale_of_tape loaded from tale_of_tape
08:39:55 AM
✅ watchlist loaded from watchlist
08:39:55 AM
✅ card_builder loaded
08:39:55 AM
✅ matchmaking loaded
08:39:55 AM
✅ aging loaded
08:39:55 AM
✅ facilities loaded
08:39:55 AM
✅ maintenance_training loaded
08:39:55 AM
✅ styles loaded
08:39:55 AM
[SAVES-DIR] /var/data/saves env=set
08:39:55 AM
[2026-12-13 16:39:55 +0000] [43] [INFO] Starting gunicorn 23.0.0
08:39:55 AM
[2026-12-13 16:39:55 +0000] [43] [INFO] Listening at: http://0.0.0.0:10000 (43)
08:39:55 AM
[2026-12-13 16:39:55 +0000] [43] [INFO] Using worker: sync
08:39:55 AM
[2026-12-13 16:39:55 +0000] [44] [INFO] Booting worker with pid: 44
08:39:57 AM
127.0.0.1 - - [13/Dec/2026:16:39:57 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
08:39:59 AM
==> Your service is live 🎉
08:39:59 AM
==>
08:39:59 AM
==> ///////////////////////////////////////////////////////////
08:39:59 AM
==>
08:39:59 AM
==> Available at your primary URL https://cage-dynasty.onrender.com
08:39:59 AM
==>
08:39:59 AM
==> ///////////////////////////////////////////////////////////
<!-- END van_deploy_log.txt -->
