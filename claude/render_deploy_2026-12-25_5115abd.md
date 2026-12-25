# Render deploy - 5115abd (2026-12-25)

Filed in the form of `claude/deploy_procedure.md` v2.0. Backlog row: RENDER-DEPLOY-5115abd ACCEPTED.

## What was deployed

- Deployed commit: `5115abd3b854aa8e80f0d7301ae54220a11fd107` (a docs commit).
- Previous Render commit: `b285948062700f09e13b3541089e7d35801c7fa7` (deployed 2026-12-24, 1:04:24 PM PST).
- Commits between them, oldest first: `bc7b7a557561c44f07692d7307792e3090c9c10e` docs; `dda0eb8d10c13717ddb1a1ad88b6ed290251fce2` code (CHAMP-NO-NONTITLE1, no non-title fights for a reigning champion in the simulated starting year); `5115abd` docs. One code commit went live.
- Deployed by Van from the Render dashboard ("Manually deployed by you via Dashboard"), 2026-12-25, 8:47:59 AM PST. Duration 43.9s.

## Prediction

On a new game, on every champion's fighter page, every fight after he won his belt carries the title marker. The old code measured 102 non-title champion fights beside 206 title defenses over 151 reigns in ten simulated starting years (`claude/champ_nontitle_filing_2026-12-25.md`).

Timing, stated as it is: the prediction was written in the architect chat on 2026-12-25 in the reply that confirmed the docs commit. That reply and the deploy (8:47:59 AM) were within about a minute of each other and their order is not established. The prediction is the commit's own gate (0 non-title champion fights with the switch on), not something fitted to the pages.

## Before reading

Not pasted. Van's words, 2026-12-25, sent with the docs commit log: "i saw a fight where it came after he won the belt. it seems like it works now. i wasnt able to keep the paste". Which build each half of that sentence describes is not established. This filing does not rest on it.

## After reading (Van, pasted 2026-12-25 08:52 PST, a new game at week 0)

Seven champion pages. "After" counts the fight-history rows above the row where the belt was won.

| Division | Champion | Belt won | Fights after | Marked as title defenses | Defenses shown on the reign |
|---|---|---|---|---|---|
| Heavyweight | Joseph Rogers | Founding | 3 | 3 | 3 |
| Light Heavyweight | Dennis Anderson | Founding | 3 | 3 | 3 |
| Middleweight | Fernando Nascimento | Founding | 3 | 3 | 3 |
| Lightweight | Oleg Gadjiev | Founding | 3 | 3 | 3 |
| Bantamweight | Tommy Jenkins | Cage Dynasty 45 | 0 | 0 | 0 |
| Flyweight | Anton Sokolov | Cage Dynasty 48 | 0 | 0 | 0 |
| Strawweight | Jake Hunt | Cage Dynasty 8 | 2 | 2 | 2 |

- 14 fights after a belt was won, 14 marked as title defenses, 0 unmarked.
- Welterweight (Ryan O'Neill, 3-0, 3 defenses) and Featherweight (Francisco Roblero, 4-1, 0 defenses) were pasted as ladder pages, which show no fight history. NOT CHECKED.
- Result: prediction met on the seven pages. Accepted 2026-12-25 on the log gates plus this reading.

## Log gates (the stored log is below; found by text, not by line number)

- The paste begins with dashboard page text; the log begins at `==> Downloading cache...` and the clone line follows it (count 1).
- `Checking out commit 5115abd3b854aa8e80f0d7301ae54220a11fd107 in branch main`: count 1.
- `[BUILD-COMMIT] 5115abd3b854aa8e80f0d7301ae54220a11fd107`: count 1.
- Python 3.13.18. Start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`.
- `world_init: FULL fight engine loaded`: count 1.
- `[IMPORT-PATH-PROOF]`: count 3, all under `/opt/render/project/src/` (`cage_dynasty_web/fight_engine.py`, `cage_dynasty_web/fight_integration.py`, `narrative/commentary.py`).
- `[SAVES-DIR] /var/data/saves env=set`: count 1.
- `Booting worker`: count 1.
- Whole-paste search, case-insensitive: warning 0, error 0, traceback 0, secret 0, token 0, password 0, key= 0, fallback 1 (inside the engine-loaded line).
- The word "Environment" appears 2 times, as dashboard menu text only; no environment value is in the paste.
- Compared with the stored `b285948` log with timestamps and commit ids removed: the same lines in a slightly different order, nothing added and nothing missing; the only changed content is two process ids.

## Not covered

- Two of the nine champions (above). The before reading (not pasted).
- Live weeks: the live card builder already booked no non-title champion fights before this commit, and this commit does not touch it.
- A belt held by the player's own fighter. Saves made before this deploy. Two visitors at once.
- One world. Seven clean pages are evidence, not a rate; the rate is the ten-seed gate in the commit filing.

## Seen on the same pages, not acted on (one world, not a rate)

- Four belts in one camp (Imperial Champions: Heavyweight, Light Heavyweight, Middleweight, Lightweight).
- Three of the seven champions carry "Fighting up from" a lighter division.
- The Featherweight ladder shows one fight as "Cage Dynasty 62 (Wk 3)" beside three fights shown as "Cage Dynasty 62 (Wk 2)".
- Scout report text for Strength reads "Powerful striker with knockout potential" (on a champion with Boxing 73).
- The Featherweight champion carries "Dominant" with 0 defenses and a 4-1 record.
- "Glass Cannon - Hits like a truck" on a champion with Power 74 (Chin 49).
- Champion ratings against their top five: 88 against 75/66/68/66/66; 88 against 68/69/68/66/56; and the reverse, a 65 champion with an 81 at #4.

## Deploy log

Verbatim copy of Van's attached paste (dashboard page text included), sha256
`6c5934cc001d01904cc76063f6a25029a9e30f53380aae01ab54b9c32edae89a`, between
the two marker lines. The champion pages were pasted into the chat beside the
attachment and are not part of this file's log block.

<!-- BEGIN van_deploy_log.txt -->


D
Donovan's workspace
Projects




dep-dcn9sfl6e07s73fa8j50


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
docs: CHAMP-NO-NONTITLE1 filed (dda0eb8); pins and reference hashes re-pinned
Status
Deploy succeeded|Live
Duration
43.9s
Deployed
Dec 25, 2026
at
8:47:59 AM
PST

Trigger
Manually deployed by you via Dashboard
Source
5115abd

All logs
Search
Search logs


Live tail



08:48:02 AM
==> Downloading cache...
08:48:02 AM
==> Cloning from https://github.com/vandopex/cage_dynasty
08:48:02 AM
==> Downloaded and extracted 1.1 MiB cache in 0s.
08:48:04 AM
==> Checking out commit 5115abd3b854aa8e80f0d7301ae54220a11fd107 in branch main
08:48:05 AM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
08:48:05 AM
==> Docs on specifying a Python version: https://render.com/docs/python-version
08:48:05 AM
==> Installing Python version 3.13.18...
08:48:10 AM
==> Using Poetry version 2.1.3 (default)
08:48:10 AM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
08:48:11 AM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
08:48:11 AM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
08:48:11 AM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
08:48:11 AM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
08:48:11 AM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
08:48:11 AM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
08:48:11 AM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
08:48:11 AM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
08:48:11 AM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
08:48:11 AM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
08:48:11 AM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
08:48:11 AM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
08:48:11 AM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
08:48:11 AM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
08:48:11 AM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
08:48:11 AM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
08:48:11 AM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
08:48:11 AM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
08:48:11 AM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
08:48:11 AM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
08:48:11 AM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
08:48:11 AM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
08:48:11 AM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
08:48:12 AM
08:48:12 AM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
08:48:12 AM
08:48:12 AM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
08:48:12 AM
[notice] To update, run: pip install --upgrade pip
08:48:12 AM
==> Uploading build...
08:48:17 AM
==> Deploying...
08:48:17 AM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
08:48:16 AM
==> Compressed and uploaded 15 MiB build in 3s.
08:48:16 AM
==> Build successful 🎉
08:48:38 AM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
08:48:39 AM
[BUILD-COMMIT] 5115abd3b854aa8e80f0d7301ae54220a11fd107
08:48:40 AM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
08:48:40 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
08:48:40 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
08:48:40 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
08:48:40 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
08:48:40 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
08:48:40 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
08:48:40 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
08:48:40 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:48:40 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
08:48:40 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
08:48:40 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
08:48:40 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:48:40 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
08:48:40 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
08:48:40 AM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
08:48:40 AM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
08:48:40 AM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
08:48:40 AM
✅ Real game modules loaded successfully!
08:48:40 AM
✅ judges loaded from judges
08:48:40 AM
✅ fotn loaded from fotn
08:48:40 AM
✅ rivalry loaded from rivalry
08:48:40 AM
✅ facilities.py loaded
08:48:40 AM
✅ injury system loaded from systems.injury
08:48:40 AM
✅ media loaded from media
08:48:40 AM
✅ scouting loaded from scouting
08:48:40 AM
✅ traits loaded from traits
08:48:40 AM
✅ condition loaded from condition
08:48:40 AM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
08:48:40 AM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
08:48:40 AM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
08:48:40 AM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
08:48:40 AM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
08:48:40 AM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
08:48:40 AM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
08:48:40 AM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:48:40 AM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
08:48:40 AM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
08:48:40 AM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
08:48:40 AM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
08:48:40 AM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
08:48:40 AM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
08:48:40 AM
✅ fight engine loaded from fight_integration
08:48:40 AM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
08:48:40 AM
✅ popularity loaded from popularity
08:48:40 AM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
08:48:40 AM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
08:48:40 AM
✅ tale_of_tape loaded from tale_of_tape
08:48:40 AM
✅ watchlist loaded from watchlist
08:48:40 AM
✅ card_builder loaded
08:48:40 AM
✅ matchmaking loaded
08:48:40 AM
✅ aging loaded
08:48:40 AM
✅ facilities loaded
08:48:40 AM
✅ maintenance_training loaded
08:48:40 AM
✅ styles loaded
08:48:40 AM
[SAVES-DIR] /var/data/saves env=set
08:48:40 AM
[2026-12-25 16:48:40 +0000] [23] [INFO] Starting gunicorn 23.0.0
08:48:40 AM
[2026-12-25 16:48:40 +0000] [23] [INFO] Listening at: http://0.0.0.0:10000 (23)
08:48:40 AM
[2026-12-25 16:48:40 +0000] [23] [INFO] Using worker: sync
08:48:40 AM
[2026-12-25 16:48:40 +0000] [24] [INFO] Booting worker with pid: 24
08:48:43 AM
==> Your service is live 🎉
08:48:43 AM
==> 
08:48:43 AM
==> ///////////////////////////////////////////////////////////
08:48:43 AM
==> 
08:48:43 AM
==> Available at your primary URL https://cage-dynasty.onrender.com
08:48:43 AM
==> 
08:48:43 AM
==> ///////////////////////////////////////////////////////////
08:48:44 AM
127.0.0.1 - - [25/Dec/2026:16:48:44 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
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
