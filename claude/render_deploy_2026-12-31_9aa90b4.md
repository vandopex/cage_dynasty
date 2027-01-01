# Render deploy of 9aa90b4 — filing (2026-12-31)

Written by the architect seat from two pastes of Van's (deploy page and log, 12:42 PST; Events page
of a fresh save at week 0, 12:51 PST). The log block and both tables are built by script from those
pastes, not typed. Stale history like any other filing; git log overrules it.

## 1. Verdict

ACCEPTED 2026-12-31, with one stated gap (section 4, item 1).

- Service `cage_dynasty`, deploy `dep-dcrbki56e07s73cqa9t0`, "Manually deployed by you via Dashboard",
  source `9aa90b4`, "Your service is live" at 12:26:22 PM PST.
- Commit deployed: `9aa90b45fc3bc3bf04a36cbc957ed7c16938ca07` (docs commit; it carries the build commits `2664c2b` and `e028cf1`,
  OPENING-MONTH1). Render ran `d083f34` before this.

## 2. Log lines counted (by script, from the log in section 6)

| Check | Count |
|---|---|
| checkout line carries full SHA | 1 |
| [BUILD-COMMIT] carries full SHA | 1 |
| "FULL fight engine loaded" | 1 |
| [IMPORT-PATH-PROOF] lines | 3 |
| clone line | 1 |

The three import paths, as logged:
- `fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py`
- `fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py`
- `commentary.__file__=/opt/render/project/src/narrative/commentary.py`

## 3. Runtime evidence

Prediction, stated to Van at 12:00 PST, before the deploy (addendum 2026-12-31 section 102): fresh
save, Events page, week 0: eight cards listed; weeks 4 and 8 marked BIG CARD with 12 fights; every
other card 8 fights.

Reading, Van's paste of 12:51 PST (page shows "Current Week 0"), counted by script:

| Card | Label | Weeks away | Stated fights | Fights listed | Title fights | Both ranked | One ranked | Neither ranked | Main Event | Co-Main | Main Card | Prelims | Early Prelims |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61 | weekly | 1 | 8 | 8 | 0 | 3 | 0 | 5 | 0 | 1 | 2 | 2 | 3 |
| 62 | weekly | 2 | 8 | 8 | 0 | 0 | 3 | 5 | 0 | 1 | 2 | 2 | 3 |
| 63 | weekly | 3 | 8 | 8 | 0 | 2 | 0 | 6 | 0 | 1 | 2 | 2 | 3 |
| 64 | BIG CARD | 4 | 12 | 12 | 1 | 4 | 3 | 5 | 2 | 1 | 2 | 4 | 3 |
| 65 | weekly | 5 | 8 | 8 | 0 | 3 | 0 | 5 | 1 | 1 | 1 | 2 | 3 |
| 66 | weekly | 6 | 8 | 8 | 0 | 3 | 0 | 5 | 0 | 1 | 2 | 2 | 3 |
| 67 | weekly | 7 | 8 | 8 | 0 | 3 | 0 | 5 | 0 | 1 | 2 | 2 | 3 |
| 68 | BIG CARD | 8 | 12 | 12 | 2 | 2 | 3 | 7 | 3 | 1 | 1 | 4 | 3 |
| TOTAL | 8 cards | | 72 | 72 | 3 | 20 | 9 | 43 | 6 | 8 | 14 | 20 | 24 |

"Both ranked", "One ranked" and "Neither ranked" go by the rank shown on the page beside each name
(`UR` = unranked). A fight is one `vs` line.

Title fights on the page:
- Card 64: `MID` Igor Ribeiro (C) vs Gabriel Barbosa (#1)
- Card 68: `LIG` Keita Okami (C) vs Sam Muradov (#5)
- Card 68: `LIG` Melvin Bonjasky (C) vs Ricardo Rodrigues (UR)

Other counts from the same paste: page header reads "62 cards scheduled"; amateur tournament entries listed:
54; pro cards: 8; fighter names appearing in more than one listed pro fight: 0.

The reading matches the prediction on all three points.

## 4. What this proof does not cover

1. NO BEFORE READING. It was asked for at 09:32, 09:46 and 12:00; the deploy went ahead without
   it and it cannot be taken now. That the old code could not have produced this page rests on
   the build diff (the BIG CARD label and the eight announced cards are new in `2664c2b` +
   `e028cf1`), which is a code read, not a measurement.
2. Anything after week 0: no week was advanced.
3. An existing save loaded on the new code.
4. That Van's own fighters are kept off announced cards, and that a fighter on an announced card
   cannot be challenged or offered.
5. One world, seen once.

## 5. Seen once on that page, not measured, not ruled

1. Card 68 lists two title fights both shown as `LIG` with a `C` beside the first name. Lightweight
   and Light Heavyweight may share the three-letter label; not checked in code.
2. Card 63 shows two fights with a ranked man and six with none; the ruled shape of a weekly card
   is 3 ranked + 5 prelim. What the build counts as a ranked slot has not been compared with what
   the page shows.
3. Five of the six weekly cards have a Co-Main and no Main Event; both big cards list more than one
   fight under Main Event.
4. On card 63 the Co-Main is two unranked men and sits above #2 v #4.
5. The header count ("62 cards scheduled") includes the amateur tournament entries.
6. The Lagos Open entries are labelled "Pacific".

## 6. The log, as pasted (timestamps PST; clone line to the first request)

```
12:25:48 PM  ==> Downloading cache...
12:25:48 PM  ==> Cloning from https://github.com/vandopex/cage_dynasty
12:25:48 PM  ==> Downloaded and extracted 1.1 MiB cache in 0s.
12:25:50 PM  ==> Checking out commit 9aa90b45fc3bc3bf04a36cbc957ed7c16938ca07 in branch main
12:25:51 PM  ==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
12:25:51 PM  ==> Docs on specifying a Python version: https://render.com/docs/python-version
12:25:51 PM  ==> Installing Python version 3.13.18...
12:25:57 PM  ==> Using Poetry version 2.1.3 (default)
12:25:57 PM  ==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
12:25:57 PM  ==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
12:25:57 PM  Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
12:25:57 PM  Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
12:25:57 PM    Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
12:25:57 PM  Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
12:25:57 PM  Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
12:25:57 PM  Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
12:25:57 PM  Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
12:25:57 PM  Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
12:25:57 PM  Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
12:25:57 PM    Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
12:25:57 PM  Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
12:25:57 PM    Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
12:25:57 PM  Using cached flask-3.1.3-py3-none-any.whl (103 kB)
12:25:57 PM  Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
12:25:57 PM  Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
12:25:57 PM  Using cached click-8.5.1-py3-none-any.whl (126 kB)
12:25:57 PM  Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
12:25:57 PM  Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
12:25:57 PM  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
12:25:57 PM  Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
12:25:57 PM  Using cached packaging-26.4-py3-none-any.whl (140 kB)
12:25:57 PM  Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
12:25:58 PM  
12:25:58 PM  Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
12:25:58 PM  
12:25:58 PM  [notice] A new release of pip is available: 26.2.2 -> 26.3.1
12:25:58 PM  [notice] To update, run: pip install --upgrade pip
12:25:58 PM  ==> Uploading build...
12:26:02 PM  ==> Compressed and uploaded 15 MiB build in 3s.
12:26:02 PM  ==> Build successful 🎉
12:26:03 PM  ==> Deploying...
12:26:03 PM  ==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
12:26:18 PM  ==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
12:26:19 PM  [BUILD-COMMIT] 9aa90b45fc3bc3bf04a36cbc957ed7c16938ca07
12:26:20 PM  ✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
12:26:20 PM  ✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
12:26:20 PM      punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
12:26:20 PM      kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
12:26:20 PM      clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
12:26:20 PM      td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
12:26:20 PM      td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
12:26:20 PM      throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
12:26:20 PM      pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
12:26:20 PM      sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
12:26:20 PM      standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
12:26:20 PM      clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
12:26:20 PM      clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
12:26:20 PM      sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
12:26:20 PM      sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
12:26:20 PM  ✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
12:26:20 PM  ✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
12:26:20 PM  ✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
12:26:20 PM  ✅ Real game modules loaded successfully!
12:26:20 PM  ✅ judges loaded from judges
12:26:20 PM  ✅ fotn loaded from fotn
12:26:20 PM  ✅ rivalry loaded from rivalry
12:26:20 PM  ✅ facilities.py loaded
12:26:20 PM  ✅ injury system loaded from systems.injury
12:26:20 PM  ✅ media loaded from media
12:26:20 PM  ✅ scouting loaded from scouting
12:26:20 PM  ✅ traits loaded from traits
12:26:20 PM  ✅ condition loaded from condition
12:26:20 PM  ✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
12:26:20 PM      punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
12:26:20 PM      kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
12:26:20 PM      clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
12:26:20 PM      td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
12:26:20 PM      td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
12:26:20 PM      throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
12:26:20 PM      pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
12:26:20 PM      sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
12:26:20 PM      standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
12:26:20 PM      clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
12:26:20 PM      clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
12:26:20 PM      sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
12:26:20 PM      sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
12:26:20 PM  ✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
12:26:20 PM  ✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
12:26:20 PM  ✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
12:26:20 PM  ✅ fight engine loaded from fight_integration
12:26:20 PM  ✅ popularity loaded from popularity
12:26:20 PM  ✅ tale_of_tape loaded from tale_of_tape
12:26:20 PM  ✅ watchlist loaded from watchlist
12:26:20 PM  ✅ card_builder loaded
12:26:20 PM  ✅ matchmaking loaded
12:26:20 PM  ✅ aging loaded
12:26:20 PM  ✅ facilities loaded
12:26:20 PM  ✅ maintenance_training loaded
12:26:20 PM  ✅ styles loaded
12:26:20 PM  [SAVES-DIR] /var/data/saves env=set
12:26:20 PM  [2026-12-31 20:26:20 +0000] [24] [INFO] Starting gunicorn 23.0.0
12:26:20 PM  [2026-12-31 20:26:20 +0000] [24] [INFO] Listening at: http://0.0.0.0:10000 (24)
12:26:20 PM  [2026-12-31 20:26:20 +0000] [24] [INFO] Using worker: sync
12:26:20 PM  [2026-12-31 20:26:20 +0000] [25] [INFO] Booting worker with pid: 25
12:26:22 PM  ==> Your service is live 🎉
12:26:22 PM  ==> 
12:26:22 PM  ==> ///////////////////////////////////////////////////////////
12:26:22 PM  ==> 
12:26:22 PM  ==> Available at your primary URL https://cage-dynasty.onrender.com
12:26:22 PM  ==> 
12:26:22 PM  ==> ///////////////////////////////////////////////////////////
12:26:24 PM  127.0.0.1 - - [31/Dec/2026:20:26:24 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
```
