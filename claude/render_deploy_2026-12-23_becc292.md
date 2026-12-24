# Render deploy - becc292 (2026-12-23)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-becc292 ACCEPTED.

## What was deployed

- Deployed commit: `becc292540f6aca3b2676705c4431f87de5bf11e` (a docs commit).
- Previous Render commit: `95a6d557de5560bd6cec4f567bca5a62bef85017` (deployed 2026-12-22, 10:27:42 PM PST).
- Commits between them, oldest first: `485bee71544369a46b04ad7c276d1b7eec4a0cc0` code (HEIGHT-REACH1); `464bc4ec8216211f2ea55047e91ebe509a6018a2` code (AWARD-KO1); `8c4c702945cae537939662c86e158bc086dc018e` code (LABELS1); `becc292` docs. Three code commits went live. None touches the fight engine.
- Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 2026-12-23, 11:33:09 PM PST. Duration 32.6s.

## Prediction, given in the architect chat before the deploy (2026-12-23 23:22 and 23:31 PST)

On a new game: champions' heights differ and rise with weight class (Heavyweight about 6'2" to 6'7", Strawweight about 5'1" to 5'6"); reach has a single inch mark; the record line reads "By KO/TKO"; the defense icons on a champion's fights equal the defenses stated on his reign line. The old code cannot produce the first three.

## Readings

- Before (Van, pasted 2026-12-22, the live site, new game, week 0, champions' pages): every champion 5'10", reach printed with two inch marks, record line "By KO".
- After (Van, pasted 2026-12-24 07:38 PST, the live site on `becc292`, new game, week 0, three champions' pages):
  - Welterweight champion: 5'11", 74" reach, "By KO/TKO 5"; reign line "0 defenses"; 0 defense icons (one title-win icon on the fight that won the belt).
  - Heavyweight champion: 6'7", 82" reach, "By KO/TKO 3"; reign line "3 defenses"; 3 defense icons.
  - Strawweight champion: 5'4", 67" reach, "By KO/TKO 3"; reign line "3 defenses"; 3 defense icons.
- Result: all four predictions met on all three pages. Accepted 2026-12-24 07:38 PST on the log gates plus this reading.

## Log gates (the stored log is below; found by text, not by line number)

- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line follows it (count 1).
- `Checking out commit becc292540f6aca3b2676705c4431f87de5bf11e in branch main`: count 1.
- `[BUILD-COMMIT] becc292540f6aca3b2676705c4431f87de5bf11e`: count 1.
- Python 3.13.18. Start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`).
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret 0, token 0, password 0, key 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears 2 times, as dashboard menu text only; no environment value is in the paste.

## Not covered

- "Belt lost", "Former Champion" and "Fighting up from": none of the three pages is a case for them.
- KO of the Year (AWARD-KO1): shows only at a year's end.
- The player's own fighter and fighters who arrive after world creation (still the default height and reach, PLAYER-HEIGHT-DEFAULT-OBS1).
- Saves made before this deploy; live weeks; two visitors at once.

## Seen on the pages, not acted on

- KO rows on the three pages: 8 KO and 3 TKO in 11 fights. Three champions in one world; not a rate.
- A Strawweight champion with Power 66 and Chin 54 carries "Glass Cannon - Hits like a truck" (see TRAIT-POWER-MISMATCH-OBS1).
- A 69-rated Welterweight champion above ladder fighters rated 78, 74 and 73.
- Two of the three belts shown sit in one camp (see BELT-CAMP-SPREAD1).

## A statement about this deploy filed false

cc, in its terminal after the deploy: "The commit contained no code ... so no engine behavior changed" and "commentary at the PA-path location". The first misleads: the deployed commit is docs, but three code commits went live with it. The second is false: the log shows the Render path.

## Deploy log

Verbatim copy of Van's paste (dashboard page text included), sha256
`6015087d057a622d299fecd59efa087f6a1c983e6db4b3f9a691644d2cc9482c`, between
the two marker lines.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dcmcldeq1p3s73crle9g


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
docs: Render deploy of 95a6d55 filed; HEIGHT-REACH1, AWARD-KO1, LABELS1 rows; two rulings; index pointers
Status
Deploy succeeded|Live
Duration
32.6s
Deployed
Dec 23, 2026
at
11:33:09 PM
PST

Trigger
Manually deployed by you via Dashboard
Source
becc292

All logs
Search
Search logs


Dec 23, 11:32 PM - 11:34 PM
PST



11:33:12 PM
==> Downloading cache...
11:33:12 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
11:33:12 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
11:33:13 PM
==> Checking out commit becc292540f6aca3b2676705c4431f87de5bf11e in branch main
11:33:14 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
11:33:14 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
11:33:14 PM
==> Installing Python version 3.13.18...
11:33:19 PM
==> Using Poetry version 2.1.3 (default)
11:33:19 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
11:33:19 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
11:33:20 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
11:33:20 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
11:33:20 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
11:33:20 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
11:33:20 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
11:33:20 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
11:33:20 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
11:33:20 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
11:33:20 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
11:33:20 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
11:33:20 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
11:33:20 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
11:33:20 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
11:33:20 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
11:33:20 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
11:33:20 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
11:33:20 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
11:33:20 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
11:33:20 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
11:33:20 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
11:33:20 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
11:33:20 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
11:33:20 PM
11:33:20 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
11:33:20 PM
11:33:20 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
11:33:20 PM
[notice] To update, run: pip install --upgrade pip
11:33:21 PM
==> Uploading build...
11:33:25 PM
==> Compressed and uploaded 15 MiB build in 3s.
11:33:25 PM
==> Build successful 🎉
11:33:25 PM
==> Deploying...
11:33:26 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
11:33:38 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
11:33:39 PM
[BUILD-COMMIT] becc292540f6aca3b2676705c4431f87de5bf11e
11:33:40 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
11:33:40 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
11:33:40 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
11:33:40 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
11:33:40 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
11:33:40 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
11:33:40 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
11:33:40 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
11:33:40 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
11:33:40 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
11:33:40 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
11:33:40 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
11:33:40 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
11:33:40 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
11:33:40 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
11:33:40 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
11:33:40 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
11:33:40 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
11:33:40 PM
✅ Real game modules loaded successfully!
11:33:40 PM
✅ judges loaded from judges
11:33:40 PM
✅ fotn loaded from fotn
11:33:40 PM
✅ rivalry loaded from rivalry
11:33:40 PM
✅ facilities.py loaded
11:33:40 PM
✅ injury system loaded from systems.injury
11:33:40 PM
✅ media loaded from media
11:33:40 PM
✅ scouting loaded from scouting
11:33:40 PM
✅ traits loaded from traits
11:33:40 PM
✅ condition loaded from condition
11:33:40 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
11:33:40 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
11:33:40 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
11:33:40 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
11:33:40 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
11:33:40 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
11:33:40 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
11:33:40 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
11:33:40 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
11:33:40 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
11:33:40 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
11:33:40 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
11:33:40 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
11:33:40 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
11:33:40 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
11:33:40 PM
✅ fight engine loaded from fight_integration
11:33:40 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
11:33:40 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
11:33:40 PM
✅ popularity loaded from popularity
11:33:40 PM
✅ tale_of_tape loaded from tale_of_tape
11:33:40 PM
✅ watchlist loaded from watchlist
11:33:40 PM
✅ card_builder loaded
11:33:40 PM
✅ matchmaking loaded
11:33:40 PM
✅ aging loaded
11:33:40 PM
✅ facilities loaded
11:33:40 PM
✅ maintenance_training loaded
11:33:40 PM
✅ styles loaded
11:33:40 PM
[SAVES-DIR] /var/data/saves env=set
11:33:40 PM
[2026-12-24 07:33:40 +0000] [24] [INFO] Starting gunicorn 23.0.0
11:33:40 PM
[2026-12-24 07:33:40 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
11:33:40 PM
[2026-12-24 07:33:40 +0000] [24] [INFO] Using worker: sync
11:33:40 PM
[2026-12-24 07:33:40 +0000] [25] [INFO] Booting worker with pid: 25
11:33:42 PM
==> Your service is live 🎉
11:33:42 PM
==> 
11:33:42 PM
==> ///////////////////////////////////////////////////////////
11:33:42 PM
==> 
11:33:42 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
11:33:42 PM
==> 
11:33:42 PM
==> ///////////////////////////////////////////////////////////
11:33:44 PM
127.0.0.1 - - [24/Dec/2026:07:33:44 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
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
