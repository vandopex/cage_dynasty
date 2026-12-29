# Render deploy 2026-12-28 — `d083f34` — ACCEPTED

Filed by the architect seat from Van's uploads and pastes. Procedure of record: `claude/deploy_procedure.md` (v2.0, Render).

## 1. What was deployed

- Commit `d083f3413b0433324ea01958a2ba71134eb07465` (docs commit; carries `f95a9b5` DRAW-TITLE-DEFENSE-LIVE1 and `a7e4b76` DRAW-PAGES1, neither deployed before).
- Deployed by Van by hand from the Render dashboard, 2026-12-28 4:27:14 PM PST, duration 38s, trigger "Manually deployed by you via Dashboard", source `d083f34` (page header of the uploaded log).
- Previous Render commit: `a765a57`.
- ACCEPTED by the architect seat 2026-12-28, about 16:40 PST.

## 2. The log file

- Uploaded twice by Van as page text (Render page chrome above and below the log). The two uploads are not byte-identical:
  first upload sha256 `37b7f6f534e06722a49ae2c2f95c216877985c3705d80a1eb57dc5093059e084` (not kept);
  second upload sha256 `a73f1306a4db4d8aeb341717cd82032ef4b25153ef81bf72abc71aeca1ec0784`, 322 lines.
  What differs between them was NOT examined; the first copy was not available to compare.
- The log proper below is lines 75 to 308 of the second upload (first timestamp before "==> Downloading cache..." through the "HEAD /" request line), 234 lines, sha256 `3c5eee38421ebb9db1d8789ff3ce1019716e52ba91d530084f09ab7bd42c7173`. Page chrome is left out. The Environment section was not pasted.

## 3. Log gates (counted with grep by the architect seat on the second upload; the same counts were recorded for the first upload at acceptance)

| Gate | Expected | Counted |
|---|---|---|
| "Cloning from" line | 1 | 1 |
| "Checking out commit d083f3413b0433324ea01958a2ba71134eb07465" | 1 | 1 |
| "[BUILD-COMMIT] d083f3413b0433324ea01958a2ba71134eb07465" | 1 | 1 |
| "FULL fight engine loaded" | 1 | 1 |
| "[IMPORT-PATH-PROOF]" | 3 | 3 |
| "[SAVES-DIR]" | 1 | 1 |
| "Booting worker" | 1 | 1 |
| "falling back" | 0 | 0 |
| warning / error / traceback | 0 | 0 |
| secret words | 0 | 0 |

Import paths as logged: `fight_engine` and `fight_integration` under `/opt/render/project/src/cage_dynasty_web/`; `commentary` under `/opt/render/project/src/narrative/`.
The one line containing "fallback" is the FULL-engine line itself ("fe retained as fallback"); it is not a fallback warning.

## 4. Before and after readings (predictions fixed 2026-12-27 23:20 PST, before the deploy)

| Reading | Before (Render on `a765a57`, Van's paste 16:15 PST) | After (Van's paste 16:39 PST) |
|---|---|---|
| Render Shell, `grep -n "^DRAW_TITLE_DEFENSE_LIVE_ON" cage_dynasty_web/game_bridge.py` | no output | `1248:DRAW_TITLE_DEFENSE_LIVE_ON: bool = True` |
| Render Shell, `grep -c "_ar_draw" cage_dynasty_web/templates/archives.html` | `0` | `2` |
| Fighter page, tally above the fight history, a fighter with a draw | Fabricio Werdum, 0–3–1: `0W · 3L` | Rodrigo Barbosa, 3(2)–1–1: `3W · 1L · 1D` |

- The page reading is the runtime evidence: the old template cannot print "· 1D". One page. Different fighter and likely a different save before and after; the prediction was for any fighter with a draw.
- The Shell host name changed between the two pastes (a new instance).
- These readings reached the architect seat as pasted text, not files.

## 5. NOT covered by this proof

- A drawn title fight on the live site: the defense count and the shield (a natural drawn title fight was seen 0 times in 548 in the 2026-12-27 runs).
- Event-page and archive rows for a live draw.
- Saves made before the deploy.

## 6. The log proper (verbatim)

```
04:27:18 PM
==> Downloading cache...
04:27:18 PM
==> Cloning from https://github.com/vandopex/cage_dynasty
04:27:18 PM
==> Downloaded and extracted 1.1 MiB cache in 0s.
04:27:19 PM
==> Checking out commit d083f3413b0433324ea01958a2ba71134eb07465 in branch main
04:27:20 PM
==> Using Python version 3.13.18 via /opt/render/project/src/.python-version
04:27:20 PM
==> Docs on specifying a Python version: https://render.com/docs/python-version
04:27:20 PM
==> Installing Python version 3.13.18...
04:27:25 PM
==> Using Poetry version 2.1.3 (default)
04:27:25 PM
==> Docs on specifying a Poetry version: https://render.com/docs/poetry-version
04:27:25 PM
==> Running build command 'pip install -r cage_dynasty_web/requirements.txt'...
04:27:26 PM
Collecting flask==3.1.3 (from -r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
04:27:26 PM
Collecting gunicorn==23.0.0 (from -r cage_dynasty_web/requirements.txt (line 2))
04:27:26 PM
  Using cached gunicorn-23.0.0-py3-none-any.whl.metadata (4.4 kB)
04:27:26 PM
Collecting blinker>=1.9.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
04:27:26 PM
Collecting click>=8.1.3 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
04:27:26 PM
Collecting itsdangerous>=2.2.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
04:27:26 PM
Collecting jinja2>=3.1.2 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
04:27:26 PM
Collecting markupsafe>=2.1.1 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
04:27:26 PM
Collecting werkzeug>=3.1.0 (from flask==3.1.3->-r cage_dynasty_web/requirements.txt (line 1))
04:27:26 PM
  Using cached werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
04:27:26 PM
Collecting packaging (from gunicorn==23.0.0->-r cage_dynasty_web/requirements.txt (line 2))
04:27:26 PM
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
04:27:26 PM
Using cached flask-3.1.3-py3-none-any.whl (103 kB)
04:27:26 PM
Using cached gunicorn-23.0.0-py3-none-any.whl (85 kB)
04:27:26 PM
Using cached blinker-1.9.0-py3-none-any.whl (8.5 kB)
04:27:26 PM
Using cached click-8.5.1-py3-none-any.whl (126 kB)
04:27:26 PM
Using cached itsdangerous-2.2.0-py3-none-any.whl (16 kB)
04:27:26 PM
Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
04:27:26 PM
Using cached markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
04:27:26 PM
Using cached werkzeug-3.1.9-py3-none-any.whl (228 kB)
04:27:26 PM
Using cached packaging-26.4-py3-none-any.whl (140 kB)
04:27:26 PM
Installing collected packages: packaging, markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, gunicorn, flask
04:27:26 PM
04:27:26 PM
Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 gunicorn-23.0.0 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 werkzeug-3.1.9
04:27:26 PM
04:27:26 PM
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
04:27:26 PM
[notice] To update, run: pip install --upgrade pip
04:27:27 PM
==> Uploading build...
04:27:30 PM
==> Compressed and uploaded 15 MiB build in 3s.
04:27:30 PM
==> Build successful 🎉
04:27:31 PM
==> Deploying...
04:27:31 PM
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
04:27:48 PM
==> Running 'gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application'
04:27:49 PM
[BUILD-COMMIT] d083f3413b0433324ea01958a2ba71134eb07465
04:27:50 PM
✅ [SYSTEMS-SHIM] systems.injury shimmed from bare injury module
04:27:50 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
04:27:50 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
04:27:50 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
04:27:50 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
04:27:50 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
04:27:50 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
04:27:50 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
04:27:50 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
04:27:50 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
04:27:50 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
04:27:50 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
04:27:50 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
04:27:50 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
04:27:50 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
04:27:50 PM
✅ [SIMULATION-SHIM] simulation.fight_engine shimmed from bare fight_engine module (web engine — same as live-play)
04:27:50 PM
✅ [SIMULATION-SHIM] simulation.fight_integration shimmed from bare fight_integration module (web engine — same as live-play)
04:27:50 PM
✅ world_init: FULL fight engine loaded — pre-gen will use simulation.fight_integration (shimmed to web fight_integration; fe retained as fallback)
04:27:50 PM
✅ Real game modules loaded successfully!
04:27:50 PM
✅ judges loaded from judges
04:27:50 PM
✅ fotn loaded from fotn
04:27:50 PM
✅ rivalry loaded from rivalry
04:27:50 PM
✅ facilities.py loaded
04:27:50 PM
✅ injury system loaded from systems.injury
04:27:50 PM
✅ media loaded from media
04:27:50 PM
✅ scouting loaded from scouting
04:27:50 PM
✅ traits loaded from traits
04:27:50 PM
✅ condition loaded from condition
04:27:50 PM
✅ [P3-3 CONTEST] loaded; per-class S derived from (P_EVEN, EDGE20_TARGET):
04:27:50 PM
    punch           P_EVEN=0.45  EDGE20=0.60  S=2.4429  P_MIN=0.1800  P_MAX=0.6750
04:27:50 PM
    kick            P_EVEN=0.42  EDGE20=0.57  S=2.4429  P_MIN=0.1680  P_MAX=0.6450
04:27:50 PM
    clinch_strike   P_EVEN=0.48  EDGE20=0.63  S=2.3000  P_MIN=0.1920  P_MAX=0.7050
04:27:50 PM
    td_distance     P_EVEN=0.30  EDGE20=0.52  S=2.6400  P_MIN=0.1200  P_MAX=0.6300
04:27:50 PM
    td_clinch       P_EVEN=0.45  EDGE20=0.67  S=4.1067  P_MIN=0.1800  P_MAX=0.7800
04:27:50 PM
    throw           P_EVEN=0.38  EDGE20=0.55  S=3.7400  P_MIN=0.1520  P_MAX=0.6350
04:27:50 PM
    pass            P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
04:27:50 PM
    sweep           P_EVEN=0.35  EDGE20=0.50  S=2.1750  P_MIN=0.1400  P_MAX=0.5750
04:27:50 PM
    standup         P_EVEN=0.50  EDGE20=0.60  S=1.6286  P_MIN=0.2000  P_MAX=0.6500
04:27:50 PM
    clinch_entry    P_EVEN=0.40  EDGE20=0.55  S=2.8000  P_MIN=0.1600  P_MAX=0.6250
04:27:50 PM
    clinch_break    P_EVEN=0.45  EDGE20=0.60  S=1.8000  P_MIN=0.1800  P_MAX=0.6750
04:27:50 PM
    sub_lockin      P_EVEN=0.35  EDGE20=0.49  S=1.6800  P_MIN=0.1400  P_MAX=0.5600
04:27:50 PM
    sub_escape      P_EVEN=0.10  EDGE20=0.28  S=3.9600  P_MIN=0.0400  P_MAX=0.3700
04:27:50 PM
✅ fight engine loaded from fight_integration
04:27:50 PM
✅ [IMPORT-PATH-PROOF] fight_engine.__file__=/opt/render/project/src/cage_dynasty_web/fight_engine.py
04:27:50 PM
✅ popularity loaded from popularity
04:27:50 PM
✅ [IMPORT-PATH-PROOF] fight_integration.__file__=/opt/render/project/src/cage_dynasty_web/fight_integration.py
04:27:50 PM
✅ [IMPORT-PATH-PROOF] commentary.__file__=/opt/render/project/src/narrative/commentary.py
04:27:50 PM
✅ tale_of_tape loaded from tale_of_tape
04:27:50 PM
✅ watchlist loaded from watchlist
04:27:50 PM
✅ card_builder loaded
04:27:50 PM
✅ matchmaking loaded
04:27:50 PM
✅ aging loaded
04:27:50 PM
✅ facilities loaded
04:27:50 PM
✅ maintenance_training loaded
04:27:50 PM
✅ styles loaded
04:27:50 PM
[SAVES-DIR] /var/data/saves env=set
04:27:50 PM
[2026-12-29 00:27:50 +0000] [23] [INFO] Starting gunicorn 23.0.0
04:27:50 PM
[2026-12-29 00:27:50 +0000] [23] [INFO] Listening at: http://0.0.0.0:10000 (23)
04:27:50 PM
[2026-12-29 00:27:50 +0000] [23] [INFO] Using worker: sync
04:27:50 PM
[2026-12-29 00:27:50 +0000] [24] [INFO] Booting worker with pid: 24
04:27:52 PM
==> Your service is live 🎉
04:27:53 PM
==> 
04:27:53 PM
==> ///////////////////////////////////////////////////////////
04:27:53 PM
==> 
04:27:53 PM
==> Available at your primary URL https://cage-dynasty.onrender.com
04:27:53 PM
==> 
04:27:53 PM
==> ///////////////////////////////////////////////////////////
04:27:53 PM
127.0.0.1 - - [29/Dec/2026:00:27:53 +0000] "HEAD / HTTP/1.1" 302 0 "-" "Go-http-client/1.1"
```
