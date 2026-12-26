# Render deploy — f222d74 (2026-12-26)

Filed in the form of `claude/deploy_procedure.md` v2.0, step 12.
Backlog row: RENDER-DEPLOY-f222d74 ACCEPTED. Written by the architect seat and
copied in by hash; nothing in this file was retyped by cc.

## What was deployed

- Deployed commit: `f222d744e0390ecfc3b61da8abfc636de2df8c7f` (a docs commit).
- Previous Render commit: `c10b66360f3cc71da7768ae7a3e1cf86f27940cc`.
- Code commits that went live with it, oldest first:
  - `ab7a0291b9b3e334bef53e5048b8b0a11d8b82cc` RIVALRY-EARNED1 (4 files).
  - `2bf8121a897432c2140696455e457bde23b42c10` DRAW-RECORD1 (1 file).
  - `481d8a406c5e6b49954e279d28ea703be3f59dde` DRAW-PAY1 (1 file).
- Docs commits in the same range: `dcb5dd3cb19ce3f29f27b3d09d0399913a8db8cf`
  and `f222d74` itself.
- Deployed by Van by hand from the Render dashboard. Header: "Deploy succeeded
  | Live", 40.9s, Dec 26 2026 3:33:52 PM PST, "Manually deployed by you via
  Dashboard", source `f222d74` (stored log lines 49-63).

## Verdict

ACCEPTED 2026-12-26 15:48 PST by the architect seat, on the log gates and the
three readings below.

## Predictions and readings

Predictions were given in the architect chat at about 15:2x PST, before the
deploy. Before readings were taken before the deploy.

1. Champion pages (new game, week 0). Prediction: three champions list three
   or four rivalries each before, mostly none to two after.
   - Before, on `c10b663`: 4, 3 and 3 rivalries, every one "1 fight - Title
     Dispute - Tension", one per title defense.
   - After, on `f222d74`, a different new game: two champions with 3 defenses
     each list none; a third lists 1, against the man he took the belt from.
   - HELD. The old code makes a rivalry of every title defense, so it cannot
     show a champion with three defenses and no rivalry.
   - These are Van's page readings as recorded by the architect seat in the
     earlier thread. The raw page text is not in this filing.
2. Render Shell, `grep -c "_is_draw_pay" /opt/render/project/src/cage_dynasty_web/game_bridge.py`.
   Prediction: 0 before, above 0 after. Reading: 0 before, 2 after. HELD.
   Recorded by the architect seat in the earlier thread; raw text not in this
   filing.
3. Render Shell, rivalry switch. FIRST CHECK FAILED AND IS FILED FALSE: the
   architect seat's pattern `RIVALRY_EARNED_ON = ` printed nothing before and
   nothing after. It could never match; the line in the code is
   `RIVALRY_EARNED_ON: bool = True`. That reading is not evidence either way.
   The check was corrected and re-run after the deploy (15:47 PST):
   `grep -rn "^RIVALRY_EARNED_ON" /opt/render/project/src --include=*.py`,
   expected two lines ending `True`. Reading: two lines, `narrative/rivalry.py`
   and `systems/rivalry.py`, both line 966, both `True`. HELD. Verbatim below.
   There is no before reading for the corrected pattern.

## Log gates (line numbers are in the stored log below)

Counted by the architect seat with grep on the stored file.

- `:78` clone line, count 1.
- `:82` checkout line carries the full deployed SHA, count 1.
- `:172` `[BUILD-COMMIT]` carries the same full SHA, count 1.
- `:84` Python 3.13.18. `:170` start command
  `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `:208` `world_init: FULL fight engine loaded`, count 1.
- `:260`, `:264`, `:266` three `[IMPORT-PATH-PROOF]` lines:
  `cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`,
  `narrative/commentary.py`, all under `/opt/render/project/src/`.
- `:284` `[SAVES-DIR] /var/data/saves env=set`.
- `:292` one `Booting worker` line. `:294` service live, 03:34:33 PM PST.
- Whole-file search, case-insensitive: warning 0, error 0, traceback 0,
  exception 0; secret, token, password, key 0. `fallback` 1, inside the line
  at `:208`. `Environment` 2, both dashboard menu text (`:23`, `:33`).
- The contest table prints twice (`:176`, `:230`): the two loaded engine
  copies, TWO-ENGINE-COPIES-OBS1, already filed.

## Seen in the log, not acted on

- `:314`, after boot, when Van loaded a save: "CLI load returned no
  game_state for slot slot5 — will restore from bridge JSON", then a normal
  restore (`:318`-`:326`). RENDER-LOAD-PATH-OBS1 ANSWERED (2026-12-13) filed
  this line as printing on every load. Not a deploy fault.
- `:312` the first request for `/static/css/style.css` is logged as 200 with
  0 bytes; the next (`:330`) is a 304. Seen once. Not investigated.

## Not covered

A draw happening in a real game; draw pay on a real fight; a live fight
starting or updating a rivalry on the site; old saves under the new rule; live
weeks. The two page readings come from two different new games.

## Also reported by Van in the same chat (not deploy evidence)

2026-12-26 15:43 PST, Van: "it goes down to 2 after a fight". His fighter's
contract read "3 of 3 fights remaining" at week 0. So a player contract counts
down in a real game (one fight, live site; the result of that fight was not
stated). The harness reading of 3 to 3 on a win, a loss and a draw is a
harness difference; cause NOT MEASURED. Whether a drawn fight counts one off
the contract in a real game is not established.

## Render Shell reading (corrected check)

Verbatim, as pasted by Van at 15:47 PST, between the two marker lines. The
first line is cut short in his paste.

<!-- BEGIN shell_reading.txt -->
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/proj
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$ grep -rn "^RIVALRY_EARNED_ON" /opt/render/project/src --include=*.py
/opt/render/project/src/narrative/rivalry.py:966:RIVALRY_EARNED_ON: bool = True
/opt/render/project/src/systems/rivalry.py:966:RIVALRY_EARNED_ON: bool = True
render@srv-dcf2afdg1s2s7396kg90-d85d4c4b4-9bg8g:~/project/src$
<!-- END shell_reading.txt -->

## Deploy log

Verbatim copy of the file Van attached at 15:43 PST (the dashboard log page
as text, page menu text included), sha256
`ca3006fc72cc4aba0dc129a058137778ef8efec8527ce8183aade1f1471e30ef`, 344 lines,
between the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dco4to56e07s739m8l4g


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
docs: RIVALRY-EARNED1, DRAW-RECORD1, DRAW-PAY1 filed (ab7a029, 2bf8121, 481d8a4); pins and reference hashes re-pinned
Status
Deploy succeeded|Live
Duration
40.9s
Deployed
Dec 26, 2026
at
3:33:52 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
f222d74

All logs
Search
Search logs


Dec 26, 3:32 PM - 3:35 PM
PST



03:33:55 PM
==> Downloading cache...
03:33:55 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
03:33:55 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
03:33:57 PM
==> Checking out commit f222d744e0390ecfc3b61da8abfc636de2df8c7f in branch main
03:33:58 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
03:33:58 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
03:33:58 PM
==> Installing Python version 3.13.18...
03:34:04 PM
==> Using Poetry version 2.1.3 (default)
03:34:04 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
03:34:04 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
03:34:04 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
03:34:04 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
03:34:04 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
03:34:04 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
03:34:04 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
03:34:04 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
03:34:04 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
03:34:04 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
03:34:04 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
03:34:04 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
03:34:04 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
03:34:04 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
03:34:04 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
03:34:04 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
03:34:04 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
03:34:04 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
03:34:04 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
03:34:04 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
03:34:04 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
03:34:04 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
03:34:04 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
03:34:04 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
03:34:05 PM
03:34:05 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
03:34:05 PM
03:34:05 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
03:34:05 PM
[notice] To update, run: pip install --upgrade pip
03:34:05 PM
==> Uploading build...
03:34:08 PM
==> Compressed and uploaded 15 MiB build in 3s.
03:34:08 PM
==> Build successful 🎉
03:34:09 PM
==> Deploying...
03:34:09 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
03:34:29 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
03:34:30 PM
[BUILD-COMMIT] f222d744e0390ecfc3b61da8abfc636de2df8c7f
03:34:31 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
03:34:31 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
03:34:31 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
03:34:31 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
03:34:31 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
03:34:31 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
03:34:31 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
03:34:31 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
03:34:31 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
03:34:31 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
03:34:31 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
03:34:31 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
03:34:31 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
03:34:31 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
03:34:31 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
03:34:31 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
03:34:31 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
03:34:31 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
03:34:31 PM
✅ Real game modules loaded successfully!
03:34:31 PM
✅ judges loaded from judges
03:34:31 PM
✅ fotn loaded from fotn
03:34:31 PM
✅ rivalry loaded from rivalry
03:34:31 PM
✅ facilities.py loaded
03:34:31 PM
✅ injury system loaded from systems.injury
03:34:31 PM
✅ media loaded from media
03:34:31 PM
✅ scouting loaded from scouting
03:34:31 PM
✅ traits loaded from traits
03:34:31 PM
✅ condition loaded from condition
03:34:31 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
03:34:31 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
03:34:31 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
03:34:31 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
03:34:31 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
03:34:31 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
03:34:31 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
03:34:31 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
03:34:31 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
03:34:31 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
03:34:31 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
03:34:31 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
03:34:31 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
03:34:31 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
03:34:31 PM
✅ fight engine loaded from fight_integration
03:34:31 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
03:34:31 PM
✅ popularity loaded from popularity
03:34:31 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
03:34:31 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
03:34:31 PM
✅ tale_of_tape loaded from tale_of_tape
03:34:31 PM
✅ watchlist loaded from watchlist
03:34:31 PM
✅ card_builder loaded
03:34:31 PM
✅ matchmaking loaded
03:34:31 PM
✅ aging loaded
03:34:31 PM
✅ facilities loaded
03:34:31 PM
✅ maintenance_training loaded
03:34:31 PM
✅ styles loaded
03:34:31 PM
[SAVES-DIR] /var/data/saves env=set
03:34:31 PM
[2026-12-26 23:34:31 +0000] [23] [INFO] Starting gunicorn 23.0.0
03:34:31 PM
[2026-12-26 23:34:31 +0000] [23] [INFO] Listening at: http://0.0.0.0:10000 (23)
03:34:31 PM
[2026-12-26 23:34:31 +0000] [23] [INFO] Using worker: sync
03:34:31 PM
[2026-12-26 23:34:31 +0000] [24] [INFO] Booting worker with pid: 24
03:34:33 PM
==> Your service is live 🎉
03:34:33 PM
==> 
03:34:33 PM
==> ///////////////////////////////////////////////////////////
03:34:33 PM
==> 
03:34:33 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
03:34:33 PM
==> 
03:34:33 PM
==> ///////////////////////////////////////////////////////////
03:34:35 PM
127.0.0.1 - - [26/Dec/2026:23:34:35 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
03:35:28 PM
10.25.12.186 - - [26/Dec/2026:23:35:28 +0000] "GET /saves HTTP/1.1" 200 16537 "https://cage-dynasty.onrender.com/fighter/d1fefa10" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
03:35:28 PM
10.28.118.225 - - [26/Dec/2026:23:35:28 +0000] "GET /static/css/style.css HTTP/1.1" 200 0 "https://cage-dynasty.onrender.com/saves" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
03:35:30 PM
  ⚠️ CLI load returned no game_state for slot slot5 — will restore from bridge JSON
03:35:30 PM
  ℹ️ Created fresh GameState for bridge-JSON restore
03:35:30 PM
  📦 WS1 restore: game_state=present, fighters_in_bridge=279, fdata_in_bridge=279
03:35:30 PM
  ✨ [NICKNAME BACKFILL] 8 fighters earned nicknames retroactively
03:35:30 PM
✅ Amateur state restored: 806 fighters, 171 tournaments
03:35:30 PM
✅ Game loaded from slot 'slot5' (Week 1)
03:35:30 PM
✅ Ship #48 backfill: 279 fighters scanned
03:35:30 PM
10.29.53.5 - - [26/Dec/2026:23:35:30 +0000] "GET / HTTP/1.1" 200 40786 "https://cage-dynasty.onrender.com/saves" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
03:35:31 PM
10.28.118.225 - - [26/Dec/2026:23:35:31 +0000] "GET /static/css/style.css HTTP/1.1" 304 0 "https://cage-dynasty.onrender.com/" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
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
