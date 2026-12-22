# CLAUDE.md archive 2026d - ARCHIVE5 (2026-12-21)

Five blocks moved verbatim out of `CLAUDE.md` on 2026-12-21. Source: `CLAUDE.md` at sha256 `f582354709da93ff369dc9bdd0930368a314895912b3854927c8c57a8b71ac6e` (commit `82c21a1`). Line numbers are that file's. Nothing below a section heading was reworded. History, not procedure.

## §A - from `## 🚨 CRITICAL — LIVE COMMENTARY FILE (read before any commentary work)`, lines 22-65

- **How verified**: PA's `/var/www/vandopegaming_pythonanywhere_com_wsgi.py`
  fetched via Files API + local Python replicated its exact sys.path
  and imported `commentary` → resolved to narrative/commentary.py.
  Files API fetch of narrative/commentary.py on PA showed NONE of
  our recent ship signatures (no `emit_fight_open`, no
  `_maybe_emit_contrast_callout`, no championship-fix markers) — the
  running file has none of the three commentary ships below.

**Consequence — three shipped commits are INERT in production:**

| Commit | Ship | Target |
|---|---|---|
| `642c43c` | COMMENTARY-CHAMPIONSHIP-FIX1 | repo-root commentary.py (dead) |
| `cf34aa9` | COMMENTARY-ENTRANCES1 | repo-root commentary.py (dead) — game_bridge/fight_integration edits DO reach PA, but the emit hooks call methods that don't exist on narrative/commentary.py |
| `a46487c` | COMMENTARY-GAMEPLAN-CONTRAST1 | repo-root commentary.py (dead) — same story |

`e1be619` (COMMENTARY-RETARGET-PORT, 2026-07-07) later retargeted all three
ships onto `narrative/commentary.py`; they are no longer inert.

These features will NOT appear in-game until either (A) the changes
are ported to narrative/commentary.py, or (B) wsgi.py is amended to
add repo root to sys.path (which reintroduces the CLI-fork shadowing
that wsgi.py was specifically designed to prevent). **NOT YET
FIXED — deferred to next session for a clear-headed A-vs-B decision.**

The (A)/(B) framing above is documented-was-wrong: accurate at
authoring time, superseded ~50 minutes later when Option (A) shipped
as `e1be619` (COMMENTARY-RETARGET-PORT). The features now appear
in-game.

Present at HEAD (verified this session, 2026-07-19):
`narrative/commentary.py` is committed and present in the live file at
HEAD. The file's latest touch at HEAD is `b8c7136` (COMMENTARY-RNG-
DECOUPLE), layered on `e1be619`'s retarget. PA deploy-verification was
NOT re-run this pass; whether PA has pulled `e1be619` since 2026-07-07
is not attested by git alone and is out of scope for this docs commit.

The prior memory `architecture_commentary_live_file_2026-06-20.md`
claiming root is live / narrative is the drifted dead fork is
**WRONG for PA's actual config** and is superseded by this notice
and by the corrected memory pointer of the same name.

Full trace + evidence in the CROSS-TREE-IMPORT-TRACE1 session output
2026-07-07 (session transcript, not committed).

## §B - from `## 🚨 ALSO — PA silent-fail feature losses (same root cause)`, lines 68-89


Under PA's sys.path, `from systems.injury import (...)` and
`from systems.coaches import CoachSystem, Coach` both **FAIL** —
because `systems` resolves to `cage_dynasty_web/systems/` (a
stub package containing only `game_start.py`), and Python does not
continue searching sys.path for a `systems` package that has the
requested submodule.

- **Injury system disabled on PA.** All champion-injury slices
  (auto-vacate, hold-path cardio decay, cleared-to-fight gate,
  injury news headlines) depend on `INJURY_AVAILABLE` — silently
  `False` in production. `⚠️ injury system not available: No module
  named 'systems.injury'` prints at PA startup.
- **Coach save/restore disabled** (lazy at `game_bridge.py:11912`).
  Hiring UI still works via the local `COACH_TYPES` constant, but
  reloading a save with existing coach state warns and skips coach
  reconstruction. Only visible when loading pre-existing saves.

Separate finding from the commentary issue but same class of cause
(sys.path resolution hitting the shadowing stub package before
reaching the CLI tree). File for later — do NOT fix in the same
sitting as the commentary re-target.

## §C - from `## Current deployment state`, lines 150-156

**PA environment variables** — measured 2026-12-12 (previous claim FALSE AS WRITTEN, see below):
- `SECRET_KEY` — **fallback IS in use on PA.** The SECRET_KEY env var has been unset at every reload since 2026-12-08; the `SECRET_KEY env var is unset — falling back to the public` banner (fallback value quoted from `cage_dynasty_web/app.py:90`, not reproduced in this doc) fires at every module-load (four fires in `/var/log/vandopegaming.pythonanywhere.com.server.log` at `2026-12-08 04:44:46`, `2026-12-08 06:17:12`, `2026-12-11 04:30:57`, `2026-12-12 18:40:24` — source `outputs/render_census2/q1_warning_count.txt`). Session cookies are signed by the committed dev-only fallback and are forgeable by anyone reading the source.
- `LEGACY_CLAIM_TOKEN` — gates `/api/claim-legacy?token=<value>` which binds a
  session to `user_id='van'`. Route returns 404 (not 403) when the env var is unset
  or the token doesn't match, so the route is invisible to anyone without the token. **Env-var state NOT MEASURED this pass.**

[FALSE AS WRITTEN 2026-12-12: the block previously headed "**Required PA environment variables** (both currently set on the live app):" and said `SECRET_KEY` was set with the fallback only logging a warning. Measurement above shows the fallback is live, not latent. The LEGACY_CLAIM_TOKEN half of the claim was not re-measured this pass.]

## §D - from `## Deploy workflow`, lines 170-199

`./deploy.sh` from repo root: pushes to GitHub `main` → triggers a PA webhook
that runs `git pull` in `~/cage_dynasty/cage_dynasty_web` → reloads the PA web app
via the PA API. Confirmed working end-to-end across ~20 ships between 2026-07-01
and 2026-07-03.

If the webhook returns HTTP 500 (rare, intermittent): manual fallback is `git pull`
on the PA bash console, then "Reload" on the PA Web tab.

**[SUPERSEDED 2026-09-07 — see mechanism of record below.]**

**Mechanism of record (2026-09-07 interim deploy onward):** console
`git pull --ff-only` from `~/cage_dynasty` (repo root; NOT
`cage_dynasty_web`) + PA API POST `/webapps/<domain>/reload/`. `deploy.sh`
webhook is fallback, never proof. Full procedure + raw output:
`claude/interim_deploy_2026-09-07.md`.

**[SUPERSEDED 2026-09-11 deploy #4 onward — prior valid as fallback.]**

**Mechanism of record (deploy #4 onward):** API-driven, cc executes
end-to-end. Procedure + raw output: `claude/deploy4_2026-09-11.md` §1.
Token at `~/.pa_token` chmod 600, read inline `T=$(cat ~/.pa_token)`
inside `bash -c '...'`; never echoed/written to a script/`set -x`.
Token IS in `curl` argv per call (`ps`-visible); `-H @file` closes it.
Proof triad unchanged. CONSOLE-STARTED1: HTTP 412 on listed-but-
unloaded consoles — pick one whose `get_latest_output` shows a recent
prompt. `claude/deploy3_2026-09-08.md:121` "cc has no PA access …" is
FALSE as of deploy #4; preserved there.

**[SUPERSEDED 2026-09-18 — procedure of record is `claude/deploy_procedure.md` (v1, 9b69d3f). deploy4 §1 and deploy5 §1 are history, not procedure. Standing gates G0–G2 below remain; G0 is v1 step 4.]**

## §E - from `## Deploy workflow`, lines 210-226

**Where startup diagnostics land on PA (verified 2026-07-12).**
Under uWSGI, module-load-time prints from `game_bridge.py`, `app.py`, and the
rest of the web app go to **`server.log`**, regardless of whether they use
`sys.stderr` or `sys.stdout`. Only the pre-uWSGI shim prints (from
`cage_dynasty_web/simulation/__init__.py` and
`cage_dynasty_web/systems/__init__.py`) reach `error.log` — those fire at
interpreter startup, before uWSGI has taken over the process's stderr. So:
- `[SIMULATION-SHIM]`, `[SYSTEMS-SHIM]` → `error.log`
- `[IMPORT-PATH-PROOF]`, `✅ ... loaded`, `⚠️ SECURITY WARNING`, everything
  else the app prints during module-load → `server.log`
- Runtime errors (unhandled exceptions during requests) → `error.log`

Files-API paths:
- `/var/log/vandopegaming.pythonanywhere.com.server.log`
- `/var/log/vandopegaming.pythonanywhere.com.error.log`
- `/var/log/vandopegaming.pythonanywhere.com.access.log`

