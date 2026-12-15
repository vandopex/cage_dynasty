# Render deploy — fd0cf8f (2026-12-14)

Filed in the form of `claude/deploy_procedure.md` v2.0, step 12. Backlog row: RENDER-DEPLOY-fd0cf8f ACCEPTED. Every Render-side fact here is Van-reported.

## What was deployed

- Deployed commit (newRender): `fd0cf8fe6961ec53d66ef79c58a6b1af21f6519f` (a docs commit).
- Previous Render commit (prevRender), from the newest earlier filing: `2a31ec9560e186c5db235435a5d190f28f9c144b`. What the dashboard showed as current before this deploy was asked for and not reported.
- Runtime set between them (`outputs/ladder1b_build/deploy/_prep.txt`): `cage_dynasty_web/game_bridge.py`, `cage_dynasty_web/ovr_pure.py`, `cage_dynasty_web/world_init.py`. Code commits in the range: `4296462` (OVR-PURE1), `d20bc7c` (WORLDGEN-LADDER1), `816378f`, `a2f6120`, `9c26a8e` (LADDER1b).
- Steps 2 to 4 of the procedure (`_prep.txt`, PREP PASS): `git ls-remote origin main` and local HEAD both `fd0cf8f…`, no modified tracked paths; template sweep 38/38 clean; runtime set as above.

## Prediction and readings

- Prediction, given in the architect chat at about 20:45 PST, before the deploy: in a new game at week 0, no AI fighter is rated 77, 78 or 79 and none is rated under 48.
- Basis (10 seeds each, `outputs/ladder1b_build/round2/_rows.csv`, recomputed by the architect seat): the `7602b06` code had 5 to 18 fighters at 77 to 79 and 53 to 67 under 48 in every world; the committed code had 0 and 0 in every world. `7602b06` and the previous Render commit `2a31ec9` have the same runtime files for world creation (the commits between them are docs).
- Before reading: NOT TAKEN. Van, 21:46 PST: "i didnt take a look before."
- After reading: Van, 21:57 PST, new game at week 0: "dont see anyone with those ratings." He pasted three Division Ladder pages. Ratings as read from that paste by the architect seat:
  - Welterweight, 30 AI fighters: 74, 76, 75, 68, 67, 59, 83, 81, 72, 75, 69, 67, 63, 63, 55, 51, 75, 74, 67, 67, 66, 66, 66, 64, 59, 58, 55, 54, 53, 53. None at 77 to 79. Lowest 51.
  - Heavyweight, 22: 75, 82, 83, 73, 57, 59, 60, 63, 61, 71, 63, 76, 71, 56, 75, 59, 66, 61, 54, 52, 52, 51. None at 77 to 79. Lowest 51.
  - Light Heavyweight, 27: 75, 69, 74, 68, 67, 65, 57, 72, 70, 67, 63, 53, 81, 73, 60, 53, 59, 54, 53, 53, 53, 53, 52, 52, 52, 50, 48. None at 77 to 79. Lowest 48.
  - The other six divisions rest on his sentence; they were not pasted.
- Service live: 9:24:24 PM PST (stored log line 295). The after reading was taken after it.

## Log gates (line numbers are the stored log's own lines, counted from its first line)

- `:81` checkout line carries the full deployed SHA.
- `:171` `[BUILD-COMMIT]` carries the same full SHA.
- `:83` Python 3.13.18. `:169` start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `:207` `world_init: FULL fight engine loaded`, count 1.
- `:259`, `:263`, `:265` three `[IMPORT-PATH-PROOF]` lines: fight_engine and fight_integration under `/opt/render/project/src/cage_dynasty_web/`, commentary at `/opt/render/project/src/narrative/commentary.py`.
- `:283` `[SAVES-DIR] /var/data/saves env=set`.
- `:291` one `Booting worker` line; app lines end at `:283`, before `Starting gunicorn` at `:285`.
- Whole-log search, case-insensitive: warning 0, error 0, Traceback 0, SECRET_KEY 0, fallback 1 — the one hit is inside the line at `:207`.
- All counts above were computed by the architect seat on the pasted file, sha256 below.

## Browser check

- Fresh save: made (it is the after reading).
- Existing save: NOT ESTABLISHED. Asked whether an existing save still opens, Van wrote: "all slots were avialble." Whether that means the save slots were empty, and whether a save from before this deploy existed in that browser, was not established when this was filed. OWED.

## Not covered

- The LADDER1b popularity change specifically. The prediction separates the ladder from the pre-ladder code; it does not separate `9c26a8e` from `d20bc7c`. Both SHA lines say `fd0cf8f`, which contains both.
- A before reading on the old code.
- Six of nine divisions, except by Van's sentence.
- An existing save on the new code.
- Anything past week 0: advancing weeks, fights, AI signings, rankings after week 0.
- Two visitors; memory under load.
- Both SHA lines are Render reporting on itself; nothing here hashes the running files.

## Observations, not acted on

- The `[P3-3 CONTEST]` block is printed twice (`:175` and `:229`). Whether earlier deploy logs show the same was not checked.
- The dashboard paste ends with the text "Build not found. This build may have been deleted, or the link may be incorrect." The log above it is complete from the clone line.
- In the three pasted ladders the week-0 order follows win percentage: for example the Welterweight #5 is rated 59 at 3-1 and sits above the #6, rated 83 at 4-2. Consistent with the WORLDGEN-CLEANUP1 Phase 0 finding that the simulated-history ranking writes the week-0 list.
- Van's own starting fighter in that save is rated 73 at 0-0 in a division whose champion is rated 74.

## Dashboard header (Van-reported, from the same paste)

- Deploy id `dep-dcgctnmc6qcc73eh6mn0`. Status: Deploy succeeded | Live. Duration 42s. Deployed Dec 14, 2026 at 9:23:42 PM PST. Trigger: Manually deployed by you via Dashboard. Source `fd0cf8f`.

## Stored log — the paste exactly as received, sha256 `13c998b3237e9b95967506803e66dda55fbca8917cb7c7d9399d086a00a8fcd4`

The bytes between the two `~~~~` lines are the paste, unchanged. It includes dashboard page text above and below the log.

~~~~


D
Donovan's workspace
Projects




dep-dcgctnmc6qcc73eh6mn0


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
docs: LADDER1b filing — commits 816378f, a2f6120, 9c26a8e with every gate as recorded, including three gates that failed as first written and were replaced; five pinned arms re-pinned at 9c26a8e, d20bc7c values kept as superseded; backlog: LADDER1b done, NICKNAME-LOAD-NONDET1, PIN-BLIND-POP1, FINAL-LOCK-FLOOR1, POP-TOP-END1, SLOT-TIER-RESIDUE1; twelve report statements and seven architect-seat statements filed false or unsupported; Van's popularity ruling in his words. Released by the architect seat under DOCS-DELEGATION1.
Status
Deploy succeeded|Live
Duration
42s
Deployed
Dec 14, 2026
at
9:23:42 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
fd0cf8f

All logs
Search
Search logs


Dec 14, 9:22 PM - 9:25 PM
PST



09:23:45 PM
==> Downloading cache...
09:23:45 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
09:23:46 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
09:23:47 PM
==> Checking out commit fd0cf8fe6961ec53d66ef79c58a6b1af21f6519f in branch main
09:23:48 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
09:23:48 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
09:23:48 PM
==> Installing Python version 3.13.18...
09:23:54 PM
==> Using Poetry version 2.1.3 (default)
09:23:54 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
09:23:54 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
09:23:54 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
09:23:54 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
09:23:54 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
09:23:54 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
09:23:54 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
09:23:54 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
09:23:54 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
09:23:54 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
09:23:54 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
09:23:54 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
09:23:54 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
09:23:54 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
09:23:54 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
09:23:54 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
09:23:54 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
09:23:54 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
09:23:54 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
09:23:54 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
09:23:54 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
09:23:54 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
09:23:54 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
09:23:54 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
09:23:55 PM
09:23:55 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
09:23:55 PM
09:23:55 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
09:23:55 PM
[notice] To update, run: pip install --upgrade pip
09:23:56 PM
==> Uploading build...
09:23:59 PM
==> Uploaded in 2.0s. Compression took 1.1s
09:23:59 PM
==> Build successful 🎉
09:24:00 PM
==> Deploying...
09:24:00 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
09:24:17 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
09:24:18 PM
[BUILD-COMMIT] fd0cf8fe6961ec53d66ef79c58a6b1af21f6519f
09:24:19 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
09:24:19 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
09:24:19 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
09:24:19 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
09:24:19 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
09:24:19 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
09:24:19 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
09:24:19 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
09:24:19 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:24:19 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
09:24:19 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
09:24:19 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
09:24:19 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:24:19 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
09:24:19 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
09:24:19 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
09:24:19 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
09:24:19 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
09:24:19 PM
✅ Real game modules loaded successfully!
09:24:19 PM
✅ judges loaded from judges
09:24:19 PM
✅ fotn loaded from fotn
09:24:19 PM
✅ rivalry loaded from rivalry
09:24:19 PM
✅ facilities.py loaded
09:24:19 PM
✅ injury system loaded from systems.injury
09:24:19 PM
✅ media loaded from media
09:24:19 PM
✅ scouting loaded from scouting
09:24:19 PM
✅ traits loaded from traits
09:24:19 PM
✅ condition loaded from condition
09:24:19 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
09:24:19 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
09:24:19 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
09:24:19 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
09:24:19 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
09:24:19 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
09:24:19 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
09:24:19 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:24:19 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
09:24:19 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
09:24:19 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
09:24:19 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
09:24:19 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
09:24:19 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
09:24:19 PM
✅ fight engine loaded from fight_integration
09:24:19 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
09:24:19 PM
✅ popularity loaded from popularity
09:24:19 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
09:24:19 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
09:24:19 PM
✅ tale_of_tape loaded from tale_of_tape
09:24:19 PM
✅ watchlist loaded from watchlist
09:24:19 PM
✅ card_builder loaded
09:24:19 PM
✅ matchmaking loaded
09:24:19 PM
✅ aging loaded
09:24:19 PM
✅ facilities loaded
09:24:19 PM
✅ maintenance_training loaded
09:24:19 PM
✅ styles loaded
09:24:19 PM
[SAVES-DIR] /var/data/saves env=set
09:24:19 PM
[2026-12-15 05:24:19 +0000] [43] [INFO] Starting gunicorn 23.0.0
09:24:19 PM
[2026-12-15 05:24:19 +0000] [43] [INFO] Listening at: http://0.0.0.0:10000 (43)
09:24:19 PM
[2026-12-15 05:24:19 +0000] [43] [INFO] Using worker: sync
09:24:19 PM
[2026-12-15 05:24:19 +0000] [44] [INFO] Booting worker with pid: 44
09:24:22 PM
127.0.0.1 - - [15/Dec/2026:05:24:22 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
09:24:24 PM
==> Your service is live 🎉
09:24:24 PM
==> 
09:24:24 PM
==> ///////////////////////////////////////////////////////////
09:24:24 PM
==> 
09:24:24 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
Menu
09:24:24 PM
==> 
09:24:24 PM
==> ///////////////////////////////////////////////////////////
Need better ways to work with logs? Try theRender CLI, Render MCP Server, or set up a log stream integration 

/

Overview
Build Logs
Linked Services
Commits
Build not found
This build may have been deleted, or the link may be incorrect.
0 services selected:

Move

~~~~
