> ARCHIVE SPLIT (2026-08-15, ARCHIVE-SPLIT commit). Closed-arc
> narratives, superseded measurement logs, and pure-provenance content
> live in `CLAUDE_archive.md` at repo root. This file (CLAUDE.md) holds
> only load-bearing rules and open work. Future sessions: MOVE, don't
> delete — if a section here becomes closed, relocate it byte-identical
> to the archive with a pointer here ONLY if something live references
> it by name. No merging, no rewording. If unsure whether to move:
> leave it here and flag it. Existing `## Archive` section at end of
> this file (older pre-existing scope) is unchanged.

## 🚨 CRITICAL — LIVE COMMENTARY FILE (read before any commentary work)

**Verified empirically 2026-07-07.** Under PA's actual wsgi.py sys.path
(`cage_dynasty_web/`, `systems/`, `narrative/`, `simulation/` — **NOT
repo root**), `from commentary import` at `fight_integration.py:140`
resolves to `narrative/commentary.py`, **NOT** the repo-root
`commentary.py`. The repo-root file is **dead-in-runtime** — PA never
loads it because repo root is not on sys.path.

- **Live commentary file on PA**: `narrative/commentary.py`
- **Dead-in-runtime**: repo-root `commentary.py`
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

## 🚨 ALSO — PA silent-fail feature losses (same root cause)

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

## 🚨 CRITICAL — GOLDEN MASTER IS A FIGHT-ENGINE ORACLE, NOT A LIVE-PLAY ORACLE
<!-- ARCHIVE4 --> Body (108 lines) moved verbatim to claude/golden_master_oracle.md — Read before any oracle, harness, or GOLDEN MASTER work. The heading above is the rule; the file is the evidence.
## 🚨 CRITICAL — "SAME SEED" MEASUREMENTS HAVE NEVER BEEN REPRODUCIBLE

**Measured empirically 2026-07-13** by the ORACLE-BRIDGE1 determinism
probe. `uuid.uuid4()` uses `os.urandom` and **ignores `random.seed()`
entirely**. The game generates 30+ IDs per new_game via `uuid.uuid4()`
(fighter_id, camp_id, fight_id, event_id, news_id, offer_id,
contract_id, prospect_id, coach_id, reign_id, champion_id, game_id).
Each new run reshuffles every ID, and downstream operations that read
those IDs — matchmaking sorts, set iteration, dict-key lookups — see
different pairs, different orders, different fights.

**Direct measurement:** identical `random.seed(42)` + `PYTHONHASHSEED=0`
+ subprocess-fresh state, two runs = **29 bouts vs 26 bouts** and the
first fight_id differed on the first pairing.

**Consequence — every "same seed" measurement in this project's
recorded history was measuring a *differently-shuffled world*:**

- The `outputs/wr_bjj_drift_diag1.md` "Harness A 47.3% CI [43.3, 51.4]
  N=577" and every certified-baseline number under `CLAUDE.md`'s
  "Certified cell baselines" section.
- The PIPELINE-DENSITY multi-seed "10/10 seeds landing on week 4"
  finding.
- The PATH-B-BOOKING1 before/after 5-run "distribution" measurement
  that had to report a distribution instead of a single point.
- Every synthetic probe under `outputs/` that fixed `random.seed(N)`
  and re-ran.

**The big findings survive** because they were measured across enough
noise to hold up: "10/10 seeds on wk 4" is 10/10 across 10 truly
distinct worlds, which is a *stronger* signal than 10 seeds on the
same world. But **exact numbers are per-world**, not per-seed, and
tuning a constant to hit a specific single-point number was always
noisier than the arithmetic suggested.

**Reproducibility is achievable** via monkey-patching `uuid.uuid4()`
to draw from a seeded `random.Random` stream. Verified 2026-07-13:
identical byte-equal `completed_events` across two subprocess-fresh
runs. **But that patch lives in the harness, not in production.**
Live saves keep genuine random UUIDs; making saves reproducible as a
feature ("share this seed, get this exact world") is a real ship,
not filed here.

Filed as a fact about all prior measurements, not as an action item.
Trust distributions over single seed-runs when reading historical
diagnostics.

<!-- ARCHIVE4 --> Known defects left CLAUDE.md 2026-09-23: open ones are in claude/backlog.md "## Defects — open"; closed/latent ones in claude/claude_md_archive_2026c.md. SAME SEED above is not a defect and stays.
## Current deployment state

Multi-user isolation shipped 2026-07-03 (MULTIUSER-ISOLATION1 + LEGACY-CLAIM-FIX1).
Save files namespaced as `bridge_{user_id}_{slot}.json` in `cage_dynasty_web/saves/`.
Session-scoped `GameBridge` dict at `app.game_bridges`, keyed by `session['user_id']`,
lazy-created on first request per user. Per-bridge `threading.RLock` around the six
mutating operations (`new_game`, `advance_week`, `web_save`, `web_load`,
`accept_fight_offer`, `_book_fight_from_neg`).

**PA environment variables** — measured 2026-12-12 (previous claim FALSE AS WRITTEN, see below):
- `SECRET_KEY` — **fallback IS in use on PA.** The SECRET_KEY env var has been unset at every reload since 2026-12-08; the `SECRET_KEY env var is unset — falling back to the public` banner (fallback value quoted from `cage_dynasty_web/app.py:90`, not reproduced in this doc) fires at every module-load (four fires in `/var/log/vandopegaming.pythonanywhere.com.server.log` at `2026-12-08 04:44:46`, `2026-12-08 06:17:12`, `2026-12-11 04:30:57`, `2026-12-12 18:40:24` — source `outputs/render_census2/q1_warning_count.txt`). Session cookies are signed by the committed dev-only fallback and are forgeable by anyone reading the source.
- `LEGACY_CLAIM_TOKEN` — gates `/api/claim-legacy?token=<value>` which binds a
  session to `user_id='van'`. Route returns 404 (not 403) when the env var is unset
  or the token doesn't match, so the route is invisible to anyone without the token. **Env-var state NOT MEASURED this pass.**

[FALSE AS WRITTEN 2026-12-12: the block previously headed "**Required PA environment variables** (both currently set on the live app):" and said `SECRET_KEY` was set with the fallback only logging a warning. Measurement above shows the fallback is live, not latent. The LEGACY_CLAIM_TOKEN half of the claim was not re-measured this pass.]

**Render environment** — names only, no values; from the Render deploy filings (RENDER-TRIAL1, RENDER-DEPLOY-095c478, RENDER-DEPLOY-2a31ec9). `SAVES_DIR` is set: the filed Render deploy logs print `[SAVES-DIR] /var/data/saves env=set`, on the 1 GB persistent disk mounted at `/var/data`. `SECRET_KEY`: INFERRED set — no fallback banner appears in the filed Render deploy logs. `LEGACY_CLAIM_TOKEN`: left unset by Van's 2026-12-12 ruling; not read off the dashboard. On Render the saves folder is `SAVES_DIR`, not `cage_dynasty_web/saves/` as written in this section, and the `ls -lt cage_dynasty_web/saves/...` check below is PA-era.

**Multiple saves per user** via the 5-slot + autosave system (Ship 2026-07-01). To
check current save state on any deploy: read the Save/Load page in-browser, or
`ls -lt cage_dynasty_web/saves/bridge_*_autosave.json` on the server for the most
recent by mtime. Do NOT hardcode a specific fighter name or save slot as "the"
active save — describe the mechanism, not the instance.

## Deploy workflow

**[SUPERSEDED 2026-12-13 — Render is the site of record. The procedure of record is `claude/deploy_procedure.md` v2.0 (Render); v1.1 (PythonAnywhere) is preserved byte-identical at `claude/deploy_procedure_pa_v1_1.md`. Every paragraph in this section that names PythonAnywhere, `deploy.sh`, the webhook, the PA API, the PA console or the PA log files is history, not procedure. Of the standing gates, G0 (template compile sweep) and G2 (mechanism recorded in every filing) remain; G1 (PA console CPU quota) is PA-only. Ruled by Van 2026-12-13: docs-only commits never trigger a deploy; each deploy's evidence is filed in a tracked file under `claude/` (`claude/render_deploy_<date>_<sha7>.md`).]**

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

**Standing gates (2026-09-07 onward, before every deploy):**
- **G0. Template compile sweep** N/N clean required
  (`python3 -u claude/tools/template_compile_sweep.py` from repo root).
  Detail: `claude/interim_deploy_2026-09-07.md`.
- **G1. PA console CPU quota** 100 s/day (Hacker tier); console harness
  runs CPU-metered, web-app requests unmetered. N≥500-on-PA RETIRED
  (Van 2026-09-07). Detail: `claude/interim_deploy_2026-09-07.md`.
- **G2. Deploy mechanism recorded verbatim** in every deploy filing.
  Template: `claude/interim_deploy_2026-09-07.md`.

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

## Top-of-backlog

<!-- ARCHIVE3 --> The live backlog is `claude/backlog.md` (disk canonical, edited in place). Read it before scoping any docket. Moved verbatim from here at f9b1b8a (md5 0062f1d92a7116dead4842959130cc88, 524 lines).

# CAGE DYNASTY — Claude Code instructions

## Project overview

Cage Dynasty is a browser-based MMA management simulation. Solo developer (Van).
Python/Flask web app at `~/Desktop/Games/cage_dynasty/cage_dynasty_web/`.
Deployment target: Render (`https://cage-dynasty.onrender.com`). PythonAnywhere was the target until the 2026-12-12 cutover ruling and stays live until Van cancels it. [Superseded 2026-12-13: this line read "Deployment target: PythonAnywhere."] [2026-12-13 midday: Van disabled the PythonAnywhere web app and revoked its API token; it no longer serves the site. See PA-DISABLED in `claude/backlog.md`.]

## North star

Emergent stories players tell unprompted. The reference is "Sandman" — an AI
rival in Leather (boxing management game) who fought the player three times,
became friends at feud Stage 30, never won a title, and got a player-written
story posted to Reddit. Nobody scripted it. The simulation made them care.
That's the bar.

## Design principles

**OVR is player-facing only, never engine input.** Overall Rating (`overall_rating`)
is a UI summary stat. It must NOT be used as input to any simulation system —
rankings, matchmaking, AI decisions (signing, contracts, retirement, trash talk),
fight outcomes, card slot assignment, title eligibility. Real MMA doesn't have
OVR. Rankings are earned through wins, recent form, and quality of opposition.
Engine work that needs a "strength number" must derive it inline from per-attribute
stats (striking, wrestling, cardio, etc.) — never reach for OVR as a shortcut.
See `memory/principle_OVR_player_facing_only.md` for full rationale and audit tactic.

## Architecture — VERIFIED April 2026 (do not trust other descriptions)

The web app is NOT a thin shim over the CLI engine. It is a substantially
independent codebase that shares a folder tree with the CLI by historical
accident.

**Live for the web app:**
- Flat .py files at `cage_dynasty_web/` root (`game_bridge.py`, `routes.py`,
  `game_state.py`, `fight_engine.py`, `fight_integration.py`,
  `card_builder.py`, `matchmaking.py`, `aging.py`, `amateur.py`,
  `facilities.py`, `maintenance_training.py`, `interviews.py`, `news.py`,
  `styles.py`, `world_init.py`, `name_database.py`)
- Stub packages: `cage_dynasty_web/core/`, `entities/`, `systems/` — small
  re-exporters that point back to the flat files above
- Top-level `cage_dynasty/narrative/` — reached because wsgi.py adds
  `/home/vandopegaming/cage_dynasty/narrative` to sys.path, so bare
  `import commentary` / `import rivalry` / `import media` in the web tree
  find the `.py` files inside it directly. (Repo root itself is NOT on
  sys.path — see the CRITICAL block at the top.)
- `cage_dynasty_web/simulation/` — real shim package (`__init__.py`
  registers bare `fight_engine` into `sys.modules` under the
  `simulation.fight_engine` name so `from simulation.fight_engine import
  ...` resolves to the web engine). Was a broken symlink at one point;
  became a real dir with PREGEN-FULL-ENGINE-FIX1.
- `cage_dynasty_web/narrative` — **still a broken symlink** to
  `../cage_dynasty/narrative` (the relative target resolves to
  `cage_dynasty/cage_dynasty/narrative`, which doesn't exist). Confirmed
  inert on PA 2026-07-12 via Files API. Every web-tree consumer of
  `narrative.X` (rivalry, media, commentary) is inside a
  `try/except ImportError` block that falls back to the BARE-name import
  which resolves via wsgi.py's `narrative_path` on sys.path. If anyone
  writes `from narrative.X import Y` WITHOUT a try/except, they get
  ImportError on PA and hit the exact silent-failure trap the
  coin-flip fallback + injury-system-dark bugs came from. Ship 1
  (post-arc `git rm`) sweeps this dead symlink.

**Dead from the web app's view:**
- Top-level `cage_dynasty/core/`, `entities/`, `systems/` — never imported
  by the web app. CLI tools use them. Web app does not.
- The CLI's `core/game_state.py` and web's flat `game_state.py` have
  diverged (~37 lines diff, drifted name generation). Sibling forks.

### Where to edit what

| Change | Edit this file |
|---|---|
| Game state, fighter records, name gen | `cage_dynasty_web/game_state.py` |
| Fight engine constants | `cage_dynasty_web/fight_engine.py` |
| Bridge / route handlers | `cage_dynasty_web/game_bridge.py`, `routes.py` |
| Card / slot assignment | `cage_dynasty_web/card_builder.py` |
| Matchmaking, training, aging | flat file at `cage_dynasty_web/` root |
| Templates | `cage_dynasty_web/templates/*.html` |
| Anything CLI-only | top-level `core/`, `systems/`, `entities/` |

### Known hazards

- Two parallel `game_state.py` files. Editing one does not update the other.
- One broken symlink remains at `cage_dynasty_web/narrative` — inert on
  PA (Files API confirms) and every consumer is guarded by
  `try/except ImportError`. See the architecture note above. The
  companion `cage_dynasty_web/simulation` is NO LONGER a symlink — it's
  a real shim package now.
- Flat-first import loop: `from foo import x` finds `cage_dynasty_web/foo.py`
  before `cage_dynasty_web/foo/__init__.py`, before top-level. Adding a flat
  file with a name that collides with a package shadows the package.
- **Bare-import shadow census (dev C40 PYTHONPATH, `narrative:systems:cage_dynasty_web`).**
  <!-- ARCHIVE4 --> Detail (14 lines) moved verbatim to claude/known_hazards_detail.md §A.
- `types.py` shadows stdlib `types`. Use built-in `dict`, `list`, `set` —
  never `Dict`, `List`, `Set` type hints.
- WebFighter dataclass crashed once because fields with defaults were placed
  before fields without. Always read the whole class before adding fields.
- **Root `fight_engine.py` on PA has 11 manually-appended constants — CONFIRMED REAL 2026-07-12.** Ghost, inert per IMPORT-PATH-PROOF; deploy step 3 tolerates ` M fight_engine.py` (v1.1 ruling (a)); retirement pending DEPLOY-GATE-REF1 (3). <!-- ARCHIVE4 --> Detail (59 lines) moved verbatim to claude/known_hazards_detail.md §B.
- **PA `wsgi.py` VERIFIED match** as of 2026-07-07 (Files API fetch, 479 bytes). <!-- ARCHIVE4 --> Detail (33 lines) moved verbatim to claude/known_hazards_detail.md §C.
- **Multi-user env-var dependencies (post-2026-07-03).** `SECRET_KEY` unset →
  cookies forgeable, session identity broken. `LEGACY_CLAIM_TOKEN` unset →
  `/api/claim-legacy` becomes a 404 (safe default). Any new PA deployment or
  environment migration needs both set BEFORE the first request or Van's own
  session can't reach his save.
- **`/api/claim-legacy` is a one-time bootstrap, not a repeatable pattern.**
  It was built to solve the specific transition from single-tenant to multi-user.
  Do NOT use it as a template for future "let admin log in as user X" flows —
  it's a spent mechanism. Better patterns for admin work: signed magic links,
  short-lived JWTs, or a proper login route.
- **Saves persist across deploys; a save generated before a ship does not
  reflect that ship.** `_fighter_data` and `fight_history` are frozen at
  world-init time and survive every subsequent deploy through save/load.
  Before drawing conclusions from a save — especially when verifying an
  engine-touching ship — check generation provenance. Concrete signal:
  fight_history entry count. A 130-week world produces ~3,700 entries
  across all fighters; a 60-week world produces ~1,600. Filed after
  PREGEN-FULL-ENGINE-FIX1 (2026-07-12): the "engine is running but style-
  mismatch dampens the OVR signal at high gaps" interpretation was built
  on stale 130-week save data that predated the fix, and a plausible-
  sounding theory got repeated as if established. The truly-fresh
  post-fix save showed a 97.7% favorite win rate at 21+ OVR gap, not 72%.
- game_bridge.py `elif` at the "backfill from world gen data" comment (:7392 at 3896da9) writes 4 metadata keys and zero of the 18 engine stats; latent, 0× in census; a record reaching it carries no engine stats. Body: claude/claude_md_archive_2026c.md. <!-- ARCHIVE4 -->
- Saves created before 1791962 may carry an open BeltReign for any champion vacated in live play (injury, player decision, weight move); forward-only, not backfilled. Profile reign cards and HOF read it as ongoing; get_longest_reign excludes it. claude/vacated_reign1_gate0_2026-10-17.md §5. <!-- VACATED-REIGN1 -->

## Recurring architectural pattern: "data exists but doesn't reach the surface"

Recurring lesson: data integrity is necessary but not sufficient —
each rendering surface and persistence layer needs intentional
reading. **When a system iterates a dict, audit every code path
that writes to that dict.**

Full section archived: CLAUDE_archive.md → '## Recurring architectural pattern: "data exists but doesn't reach the surface"' (phase 2, 2026-08-15)

## Fossils — comments that outlived the code they describe

**Lesson for future comments justifying constants**: if the number
in the code moves, the comment moves with it or the comment gets
deleted. A justification block that outlives its value is not a
docstring, it's a fossil.

Full section archived: CLAUDE_archive.md → '## Fossils — comments that outlived the code they describe' (phase 2, 2026-08-15)

## Workflow

Before editing any unfamiliar file:
1. Read it. Don't edit from memory.
2. If it's a dataclass, read the WHOLE class — defaulted fields must come
   AFTER non-defaulted fields.
3. If you're not sure where a function lives, trace the import:
   "what file is loaded when X is imported from Y? read the sys.path setup."

After editing a .py file:
1. Run `python3 -c "import ast; ast.parse(open('FILE').read())"` to syntax-check.
2. Show me a diff. I want to see what changed before declaring done.

Standing rule (C46 SAVELOAD1, 2026-09-06):
**Config verifies OBSERVE (wrap-log with caller attribution);
never IMPOSE (mutate).** A verify that monkey-patches
`FightConfig.__init__` to force a value can't observe hard
pins; C45's P3 verify made that error and hid the drift the
T5 spot-check later found. Reference OBSERVE shape (committed
into the repo at C47 per Van ruling R2 so the rule is not
wired-to-nothing): `claude/tools/config_observe_harness.py`.
It wraps `FightConfig.__init__` in an observer that logs
`(exchanges, dm, standup)` + caller-frame identity, then calls
the original. Full detail in CLAUDE.md's C46 filing block.

I will:
- Restart Flask myself. You don't run servers. [STALE-AS-PRACTICE 2026-09-19: Van tests on PA post-deploy, not local. Preserved for provenance.]
- Test in the browser and report terminal output.
- Multi-user is live (post-2026-07-03): save slot names are `bridge_van_*.json`.
  Don't hardcode a specific slot as "the main save" — describe the mechanism
  (`bridge_{user_id}_{slot}.json`, 5 slots + autosave per user) or read the
  Save/Load page for the current session's most recent by timestamp.

## Standing rules

Added 2026-12-12 (DOCS-DEC12B-FIX §C). The inline "Standing rule (C46 SAVELOAD1, 2026-09-06)" paragraph above in `## Workflow` is preserved verbatim; these are additional top-level rules.

- Every gate states, before it runs, what it cannot exercise. A hook or fix must be shown to EXECUTE in the gate run (event count > 0); compiling and sitting in place is not evidence. Run length must reach the event — annual events need more than 52 weeks.
- A failed control is a FAIL. A FAIL is never turned into a PASS by explanation; the check is fixed and re-run. A check that could not see its target is **NO EVIDENCE**, not PASS. (First clause: already present in `claude/cc-operating-rules.md` definition-of-done; the "never turned into PASS" clarifier and the NO EVIDENCE verdict are new here.)
- AI and player ratings share one formula (`_compute_ovr`) since `6f6c510`. Any new site that writes a rated stat on a fighter recomputes `overall_rating`.
- Pinned arm baselines are recorded in `claude/pinned_arm_baselines.md`; the pin files themselves are untracked.
- Docs changes are applied to the working tree and reviewed as a real diff before the commit release.
- Deploy proof includes one piece of runtime evidence that the new code executed (a log line, a greppable string in server.log, a measurable state delta), and states what the proof does not cover.
- No token, key or secret value is written into a doc, report or commit message. When the value is needed for identity, cite the file:line that holds it.
- Docs release is delegated in part (Van, 2026-12-13: "agree"). The architect seat may itself release a docs-only commit and its push when it is a filing of something already measured or already ruled by Van, or a docs correction, once it has read the real diff and gated the commit on a hash it computed; it tells Van what landed at the end of the session. Deploy-path code, deploys, design calls and anything touching a secret stay on Van's word. Authority and full conditions: `claude/cc-operating-rules.md`, DOCS RELEASE. Where this differs from the docs tier of STOP-BEFORE-COMMIT IS TIERED ("no hash gate"; "lands on Van's word"), this rule governs.

**Companion rule** (not duplicated here): the fallback-engine / FULL-line / NO EVIDENCE bullet in `claude/cc-operating-rules.md` definition-of-done is the source of record for harness-engine discipline.

## Communication

- Direct, concise. Match my energy.
- Diagnosis before code. Tell me the cause before writing the fix.
- Working copy discipline. Always read the file from disk before editing.
- Fix the engine, not the output. No band-aids. Find root cause.
- "Be proactive about crashes" — when I say this, triple-check spacing,
  imports, dataclass field ordering, name shadowing. Predict what will
  break before I find out at runtime.
- I will interrupt if you go the wrong direction. Don't take it personally.

## Do not

- Do not run the Flask server. I run it.
- Do not commit anything. No git operations unless I explicitly ask.
- Do not "improve" code I didn't ask you to touch.
- Do not flatten folder structure or move CLI files.
- Do not use `Dict`/`List`/`Set` type hints (types.py shadows stdlib).
- Do not edit top-level `core/`, `entities/`, `systems/` if the goal is to
  affect the web app — those don't reach it.

## Commits and handoffs

- Commit trailers: `Co-Authored-By: Claude Code <noreply@anthropic.com>` — tool-level, never a model version. 9faeba8 / 6d7abc2 / a1fd40c carry an older model-version trailer as history; do not rewrite.
- Handoffs land in `claude/` first; the claude.ai project store is a mirror with no readback path, not a source.
- A handoff never asserts its own HEAD — name the last CODE commit and the PA SHA.

Rationale for the three trailer/transport/HEAD rules above: `claude/transport_notes_2026-09-15.md`.

- STOP-BEFORE-COMMIT IS TIERED (Van, 2026-09-15). Engine or balance-touching: every gate, three-turn protocol unchanged. Player-visible template/display: render probe + stop before commit; Van's browser check is on PA after deploy (deploy_procedure.md step 12) — Van does not run a local build (ruled 2026-09-19). A miss on PA is a follow-up commit, not an amend. Docs and backlog: no hash gate, no three-turn protocol. Show the diff, then STOP. The commit lands on Van's word in the following turn — never in the same turn as the show. This tier relaxes the gates, not the release step; "Do not commit anything" under `## Do not` remains the default this tier sits inside. A change is engine-tier if the function it touches feeds morale, matchmaking, or story logic — even when the visible symptom is display. FOUNDING-ROW2 was classified engine-tier on exactly that test. [AMENDED 2026-12-13 — docs tier only: a docs commit released by the architect seat under `claude/cc-operating-rules.md` DOCS RELEASE is hash-gated and does not wait on Van's word; see the docs-release bullet under `## Standing rules`. The show-the-diff-then-STOP step is unchanged. The engine and display tiers are unchanged.] [AMENDED 2026-12-13 — host: Van's browser check is on Render after deploy, under `claude/deploy_procedure.md` v2.0; "on PA" and "A miss on PA" read as Render. PythonAnywhere is history (Van, 2026-12-13: "lets go with your recs.").]
- **Ruling (a) (Van, 2026-09-19):** cc commits and deploys only on a sentence Van wrote. Architect conditionals — "if you rule X, then Y" — are not directives; cc waits for the explicit ruling clause. Recommendations and hypothetical fork-descriptions surface options but do not authorize actions. Filing: `claude/deploy7_2026-09-20.md` §h. [AMENDED 2026-12-13 — docs only: a docs-only commit and its push may also be released by the architect seat under `claude/cc-operating-rules.md` DOCS RELEASE. An architect conditional is still not a release, and every deploy and every commit that is not docs-only still needs a sentence Van wrote.]
- cc's self-report of which tool it used is not evidence. The architect's fold-check (ctrl+o on the collapsed call) is ground truth. Any instruction that hinges on tool choice is verified by expanding the fold, not by asking cc. (deploy7 filing §j, 2026-09-20) Measured 2026-09-20: 0 Grep tool calls across 8 sessions (deploy7 §k); a collapsed 'Searched for N patterns' header is a summary, not evidence of which tool ran.
- Carried state is `claude/backlog.md` (ranked, edited in place) plus `git log`. Handoff prose that names HEAD is stale the moment it commits — belongs nowhere. Docket-specific rulings live inline on the docket; general rulings live here.
- cc operates in three zones (GREEN try/measure, YELLOW sandbox-and-report, RED release-only). Authority: claude/cc-operating-rules.md.

## Key constants (don't change without telling me)

**Truth at HEAD** [MEASURED, sourced to STAGE 0d `ba8cece` 2026-07-12,
correction-layer narrative retained; C45–DEAD_042_STRIP updates applied
in-place per the false-numbers-documented-as-false rule]**:** live-play
per-strike damage scale is `self.config.damage_multiplier`, read live in
the strike-damage path (currently `fight_integration.py:867`). The
`FightConfig.damage_multiplier` dataclass field defaults to `0.48`
[FALSE since C45 `a4fe627` — measured default 0.24 at `b824a42`;
retained for provenance] (currently `fight_engine.py:798`). The value
the config carries is
pinned by the atomic-config-invariant contract via `_SANCTIONED_TRIPLES`
(currently `fight_engine.py:1317-1319`) to the single surviving triple
`{(55, 0.24, 10)}`. `_TRIPLE_LIVE_PLAY = (55, 0.24, 10)` is annotated as
"the surviving contract" in the `_SANCTIONED_TRIPLES` set (currently
`fight_engine.py:1318`), promoted from the pre-Group-A value at C45
`a4fe627`. The 0.48 value survives 0d by design [FALSE since C45
`a4fe627` — measured default 0.24 at `b824a42`; retained for
provenance] — the read site's own comment (currently
`fight_integration.py:866`) states "Byte-identical to the pre-0d
FI_DAMAGE_MULTIPLIER=0.48." Every line reference above is
tagged "currently" because line numbers drift; the identity of each
fact is its symbol (`config.damage_multiplier`, `FI_DAMAGE_MULTIPLIER`,
`_SANCTIONED_TRIPLES`, `_assert_sanctioned_config`, `_TRIPLE_LIVE_PLAY`,
`FightConfig.damage_multiplier`).

**Retired triples (kept for reader trust; do not re-introduce):**
- `(55, 0.48, 10)` — was `_TRIPLE_LIVE_PLAY` pre-Group-A; FALSE at C45
  `a4fe627` (Van ruled dm 0.48 → 0.24). Kept briefly as
  `_TRIPLE_LIVE_PLAY_LEGACY_C45` in the allowlist; dropped at C46
  `612f918` when the T5 spot-check found all 5 remaining constructors
  were drift-pins, not deliberate legacy.
- `(55, 0.48, 6)` — was `_TRIPLE_FI_FALLBACK`; dropped at C46 `612f918`
  alongside the LEGACY_C45 entry (the 4 fi drift-pins at fi:420 +
  fi:2670/2679/2687 were converted to inherit defaults).
- `(55, 0.42, 6)` — was `_TRIPLE_PRE_GEN_LEGACY`; deleted at
  DEAD_042_STRIP `b824a42` (2026-09-07) with the two dead constructors
  (`FightConfig.main_event()`, `quick_simulate()`) that were its only
  producers by grep and by 20-week observation.

**Other current constants** [⚠️ HOIST — these three bullets are HOISTED from the tail of `### STAGE 1 addendum — config-lever measurement [filed 2026-07-14]` where they lived in the pre-phase-2 bytes at L1657-1659. Semantic home is here, not there. This is a location move, not a content edit; the three bullets are verbatim]:
- Submission threshold: 70.0
- Rankings: `MAX_MOVE = 3`, `NEW_ENTRY_CAP = 8`
- Contract: `HOLDOUT = 25`, `WALKOUT = 10`, `HOLDOUT_WINDOW = 4 weeks`

**Rule going forward: no arc scoping number gets quoted without an
N and a seed count.** Direction claims fine; exact percentages need
provenance.

Full section archived: CLAUDE_archive.md → '## Key constants (don't change without telling me)' (phase 2, 2026-08-15)

> **[ARCHIVED C28 2026-09-05 — moved verbatim to `claude/claude_md_archive_2026a.md`]**
>
> Five sections lived here (pre-arc addenda, closed history):
> - `### STAGE 1 addendum — random-coupling hazard (STAGE1-PARITY1, 2026-07-14)`
> - `### STAGE 1 addendum — config-lever measurement [filed 2026-07-14]`
> - `### STAGE 2a addendum — config vs engine, measured 2x2 [filed 2026-07-26]`
> - `### STAGE 2a addendum — production-path measurement of the classmethod flip [filed 2026-08-01]`
> - `### Framing correction — "the aggregate gap" is population-specific [filed 2026-08-01]`

- Measurement hazard — runtime-rebind sweeps vs source literals [filed 2026-08-14, AMP-RECONCILIATION arc, dec968b] → `claude/claude_md_archive_2026b.md` : L7-38 <!-- ARCHIVE2 -->
- Site-3293 census — scope correction [filed 2026-08-14, AMP-RECONCILIATION arc, dec968b] → `claude/claude_md_archive_2026b.md` : L39-51 <!-- ARCHIVE2 -->
- STAGE 2a addendum — amp placement + FE-defined/FI-consumed constants [filed 2026-08-14, AMP-RECONCILIATION arc, dec968b] → `claude/claude_md_archive_2026b.md` : L52-63 <!-- ARCHIVE2 -->
- Architecture correction — top-level `systems/` imports [filed 2026-08-15, FOTN full-fidelity wire, 8fd4573] → `claude/claude_md_archive_2026b.md` : L64-83 <!-- ARCHIVE2 -->
- Regression + doc-hygiene sweep — post-`68dbd52` [filed 2026-08-15] → `claude/claude_md_archive_2026b.md` : L84-445 <!-- ARCHIVE2 -->
- Belt-marker diagnostic — 3 sources + Bug X/Y split [filed 2026-08-19] → `claude/claude_md_archive_2026b.md` : L446-574 <!-- ARCHIVE2 -->
- MC ODDS — SPEC (Phase 3 step 2, pre-implementation) [filed 2026-08-18] → `claude/claude_md_archive_2026b.md` : L575-722 <!-- ARCHIVE2 -->
- MC ODDS — SHIPPED (Phase 3 step 2) [ratified 2026-08-19, code `4ef0bd4`] → `claude/claude_md_archive_2026b.md` : L723-827 <!-- ARCHIVE2 -->
- FILED OBSERVATIONS (from MC ODDS ship 2026-08-19, code `4ef0bd4`) → `claude/claude_md_archive_2026b.md` : L828-1932 <!-- ARCHIVE2 -->
- `standup_threshold` (fight_engine.py FightConfig, =10) does NOT gate referee stand-up frequency; observed effect documented in claude/claude_md_archive_2026c.md (filed 2026-07-14, naming defect, open). <!-- ARCHIVE4 -->
### NEW STANDING RULE (C27 lesson, 2026-09-05)

**Equivalence gates must run on the PRODUCTION population when a
change touches record shape or bridge lookups.** A synthetic-
fixture MD5 cannot certify bridge behavior. C25's Gate 3 passed
byte-identical against pristine C24 because the EP1 `gate_worker`
uses plain `_F` synthetic fighter objects that don't carry the
promoted `fighting_style` attribute — the gate could not observe
the very change C25 was making. The C25 change was safe (Van-
ruled KEEP at C27), but the gate did not certify safety; it
certified only that the synthetic path was unaffected.

Practical shape of the rule going forward: any commit that
touches `FighterRecord` / `CampRecord` / other dataclass fields
consumed by the bridge, or that touches `_resolve_gameplan` /
`_make_fighter_attrs` / any bridge helper that reads through a
record, MUST include an equivalence gate that:
1. Builds a fresh world via `bridge.new_game()` (real
   FighterRecords, not synthetic fixtures), OR
2. Loads a real save via `bridge.web_load()`, OR
3. Explicitly documents "no bridge-lookup change; synthetic
   fixture certifies engine layer only."

The gate must exercise the code path the change touches on the
production population. Byte-identical against a synthetic fixture
is not evidence when the change lives above the engine.


- FIGHT MODEL P5-A FINISH MODEL [COMMITTED as C29, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L1933-2183 <!-- ARCHIVE2 -->
- FIGHT MODEL P5-B1 — D17 STAMINA FLOOR + D18 POWER MODEL [COMMITTED as C30, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L2184-2457 <!-- ARCHIVE2 -->
- FIGHT MODEL STYLECOHERENCE1 [COMMITTED as C31, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L2458-2724 <!-- ARCHIVE2 -->
- FIGHT MODEL P5-B3 [COMMITTED as C32, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L2725-2982 <!-- ARCHIVE2 -->
- FIGHT MODEL P5-B4 [COMMITTED as C33, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L2983-3169 <!-- ARCHIVE2 -->
- GENERATOR1 DOCS INTO GIT [COMMITTED as C34, 2026-09-05, docs-only] → `claude/claude_md_archive_2026b.md` : L3170-3204 <!-- ARCHIVE2 -->
- GENERATOR1 PHASE A [COMMITTED as C35, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L3205-3312 <!-- ARCHIVE2 -->
- GENERATOR1 PHASE B [COMMITTED as C38, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L3313-3486 <!-- ARCHIVE2 -->
- GENERATOR1 PHASE C [COMMITTED as C39, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L3487-3675 <!-- ARCHIVE2 -->
- GENERATOR1 PHASE D [COMMITTED as C40, 2026-09-05] → `claude/claude_md_archive_2026b.md` : L3676-3806 <!-- ARCHIVE2 -->
### LOCAL PLAYTEST COMMAND (verified C40, 2026-09-05)
<!-- ARCHIVE4 --> Command block (30 lines) moved verbatim to claude/local_playtest_command.md — Read before any local playtest.
<!-- ARCHIVE4 --> OWED ITEMS CARRIED (MC ODDS 2026-08-19) and the 5c1477d ledger correction (20 lines) moved verbatim to claude/claude_md_archive_2026c.md.
## Certified cell baselines (symmetric skill)
<!-- ARCHIVE4 --> Body (139 lines) moved verbatim to claude/certified_cell_baselines.md — Read before any cell-baseline or symmetric-skill work.
## Terminal diagnostics (for tuning)

- 📊 [DFC N] — fight card summary (KO/TKO/SUB/DEC counts)
- 🤕 [INJURY REPORT] — weekly injury load
- 📋 [AI CONTRACT] — expirations
- 🥊 [AI SIGNING] — signings with personality scores
- 📈 [RANKINGS] — top-5 entries
- 😐 [MORALE] — fighter morale below 50


- CLI fork (`core/game_state.py`) has a country/name mismatch bug:
  fighter assigned name from country pool but `country` field re-rolls
  from a 5-element short-code list. Web fork is correct. Do not consolidate
  forks without auditing downstream `country == "..."` comparisons.

## Archive

- `claude/claude_md_archive_2026a.md` — pre-fight-model-arc history (created 2026-09-05, C28/ARCHIVE1) <!-- ARCHIVE2 -->
- `claude/claude_md_archive_2026b.md` — C22–C46 shipping filings (created 2026-09-07, ARCHIVE2; 30 blocks, in-place pointers tagged <!-- ARCHIVE2 -->) <!-- ARCHIVE2 -->
- `claude/backlog.md` — LIVE backlog board (ARCHIVE3, 2026-09-09; moved verbatim from CLAUDE.md Top-of-backlog at f9b1b8a; edited in place thereafter) <!-- ARCHIVE3 -->
- `claude/cc-operating-rules.md` — zones, sandbox, report definition of done. Read at session start.
- `claude/interim_deploy_2026-09-07.md` — interim deploy filing (b6e1d74 deploy proof triad, 5b probe, PA-SMOKE1 5a, perf hypothesis, TPLFIX regression, power finding, token breach, N≥500-on-PA retirement)
- `claude/gate0_baselines_2026-09-07.md` — Gate 0 baselines at cf2fecf: week-axis, creation path, camp-vs-safety (measured; rulings 1–4)
- `claude/player_create1_filing_2026-09-08.md` — PLAYER-CREATE1 shipping filing: three commits, gates, baseline move, six findings (2026-09-08)
- `claude/deploy3_2026-09-08.md` — Deploy #3 (PLAYER-CREATE1 to PA) filing: mechanism, proof triad at 7555c35, browser check week 0→1, TOKEN-HYGIENE1.
- `claude/week_axis1_gate0_2026-09-09.md` — WEEK-AXIS1 Gate 0 filing: cooldown dict measured empty at week 0, R03 founding hit, cross-axis census, four-commit ruling (2026-09-09)
- `claude/week_axis1_b_filing_2026-09-10.md` — WEEK-AXIS1 (a)+(b) shipping filing: four commits, R06 8→0 by predicted steps, HARNESS-RNG2 measurements, five findings (2026-09-10)
- `claude/week_axis1_c_filing_2026-09-11.md` — WEEK-AXIS1 (c) PREDICATE shipping filing: five edits, R03 1→0, render probe 0 violations across 3 fighters, ROW-SCHEMA1 two-stage lossy pipeline, VACATED-REIGN1 out-of-scope with reason (2026-09-11)
- `claude/deploy4_2026-09-11.md` — Deploy #4 filing: API-driven, 12/12 gates PASS, PA at 54e3b68, Van's browser check on fresh save wk 1 (3 fighters), CONSOLE-STARTED1 + TOKEN-HYGIENE1 half-done (2026-09-11)
- `claude/rematch_cooldown1_filing_2026-09-14.md` — REMATCH-COOLDOWN1 shipping filing: `_weeks_since_fought` unified-axis fix with pre-gen cadence guard, six gates + guard fire test + two discrimination proofs, R05 sort finding (LINEAGE1 amended), OPENCARD-REMATCH1 finding named, ~30% matchmaker call-count drop as unpredicted side effect (2026-09-14)
- `claude/deploy5_2026-09-15.md` — Deploy #5 filing: REMATCH-COOLDOWN1 to PA at 6d7abc2; all 10 gates PASS; standing procedure upgrade (console warm-check as step 0, file-hash gate as deploy proof); browser check NOT PERFORMED (owed) — subsequently closed at deploy #6 (2026-09-15)
- `claude/deploy6_2026-09-16.md` — Deploy #6 filing: FOUNDING-ROW2 to PA at 46c094f; 10/10 gates PASS with file-hash byte-identical proof; both owed browser checks closed one sitting (FOUNDING-ROW2 verified via streak boards; REMATCH-COOLDOWN1 verified via Tsarukyan vs Bailey CD62↔CD49 rematch); seven new dockets filed (BELT-LINEAGE1, RECAP-STALE1, HISTORY-CAP1, NAME-COLLISION1, DIVISION-GENDER1, HARNESS-ENV1, DUMP-PROVENANCE1) plus DRAW-SEMANTICS1 upgraded (2026-09-16)
- `claude/handoff_post_deploy6.md` — post-deploy #6 handoff: anchors (no HEAD), one owed ruling, one landed correction, sequencing rec, cc-reading patterns, architect errors (2026-09-16)
- `claude/handoff_post_slice1.md` — post-slice-1 handoff: anchors (no HEAD), rulings landed, sequencing through slice 3, cc-reading patterns, architect errors; §6 corrections layer (provenance, :4388, ruling (a), runtime set). Supersedes handoff_post_deploy6 (2026-09-18)
- `claude/deploy7_2026-09-20.md` — Deploy #7 filing: 25adadd + 6540d3c (BELT-HISTORY slice 1 commits 1–2) to PA at 4e72bab; steps 0–11 PASS; runtime set N=1 game_bridge.py; SHA gate byte-identical (sha256 38b1de64…5d130); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution and inertness of the root fight_engine.py ghost; DEPLOY-GATE-REF1 (a) invoked; error-log delta empty; Van's PA browser check PASS (2026-09-20)
- `claude/deploy8_2026-09-22.md` — Deploy #8 filing: 0c4bfb6 (HOF-REPOINT1, BELT-HISTORY slice 1 commit 3) + four docs commits (0e949fd, 330cb06, 39ca063, 20b828a) to PA at 20b828a; steps 0–11 PASS, Van's PA browser check PASS (2026-09-21); runtime set N=1 game_bridge.py; SHA gate byte-identical (sha256 c6604c2b…994af); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution (fight_engine + fight_integration + commentary); error-log delta zero on timestamp test (baseline gap §4a); four v1.2 candidates added (§5); Slice 1 (BELT-HISTORY reader unification) complete on PA (2026-09-22)
- `claude/deploy9_2026-10-19.md` — Deploy #9 filing: three engine commits (1791962 VACATED-REIGN1, 9418952 (b) card-label event_name, 92bd7fa TITLE-HISTORY-RETIRE1) + six docs to PA at 873b2a8; steps 0–11 PASS, Van's PA browser check PASS at week 10 (Champions 4 divisions + Vincius Bantamweight reign card 9 def; Record Book not checked, owed); runtime set N=1 game_bridge.py; SHA gate byte-identical (sha256 bedc47fb…14834); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution; error-log baseline captured pre-reload (deploy8 §4a closed) — baseline == post 148/148 identical; VACATED-REIGN1 browser row INFO (not forced in-window, probe v3 stands); four v1.2 candidates added (§5); BELT-HISTORY arc slice 2 + slice 3 on PA (2026-10-19)
- claude/handoff_post_deploy7.md — post deploy #7 handoff; supersedes handoff_post_slice1; ruling (a), PA anchor 4e72bab, fight_engine.__file__ measurement, sequencing to slice 1 commit 3 (2026-09-20)
- `claude/deploy_procedure.md` — disk-canonical deploy procedure v1.1 (cf201ee); supersedes deploy5 §1 text; diff-driven ship-file hash gate against `git show newPA:path`, import-path gate from server.log (2026-09-18)
- `claude/belt_history_gate0_2026-09-18.md` — BELT-HISTORY Gate 0 filing: pre-gen writes _belt_history only (world_init.py:3588); live transfers write both; Champions page + record book + HOF score read _title_history and miss pre-gen; profile reads _belt_history and renders correctly (Liu Xiaolong control); §6 corrections layer (Explore-agent phantom :9907, count slip); Van ruling single canonical store _belt_history (2026-09-18)
- `claude/transport_notes_2026-09-15.md` — rationale for CLAUDE.md's "Commits and handoffs" rules (trailer names tool not model; handoffs land in repo first; handoff never asserts its own HEAD) + 7 instrument lessons from the arc producing 7d789d0 (2026-09-15)
- `claude/playtest_notes_2026-09-07.md` — architect playtest notes on b6e1d74 (Van's first browser session, 19 items, 3 measured)
- `claude/tools/template_compile_sweep.py` — deploy-time standing gate (N/N template compile check; ships with the 2026-09-07 DOCS commit)
- `claude/tools/{_harness_env,save_invariants,dev1_gate0,phase2_holes}.py` — SAVE-INVARIANTS1 checker (--dump/--save replay) + DEVELOPMENT1 Gate 0 probes; standing before/after instruments for PLAYER-CREATE1 and WEEK-AXIS1
- `claude/tools/render_probe.py` — WEEK-AXIS1 (c) render discrimination probe: builds bridge, renders fighter_profile.html via Flask test_client, validates every rendered badge against reign windows in-division, optional --against <git-ref> template swap with sha-checked restore for NEW-vs-ref badge counts + differing rows (catches template bugs the R03 harness can't see because it reads dumps directly, not through _convert_real_fighter)
- `claude/golden_master_oracle.md` — GOLDEN MASTER coverage gap (moved from CLAUDE.md L92–199 at cd6f7e80, ARCHIVE4, 2026-09-22) <!-- ARCHIVE4 -->
- `claude/local_playtest_command.md` — local playtest command + PYTHONPATH (moved from CLAUDE.md L959–988 at cd6f7e80, ARCHIVE4, 2026-09-22) <!-- ARCHIVE4 -->
- `claude/claude_md_archive_2026c.md` — OWED ITEMS + 5c1477d resolution (moved from CLAUDE.md L989–1008 at cd6f7e80, ARCHIVE4, 2026-09-22; ARCHIVE4 c2: three closed/latent defects; c3: Top-of-backlog status paragraphs, Current top-of-list, legacy-migration record) <!-- ARCHIVE4 -->
- `claude/known_hazards_detail.md` — three hazard detail blocks (bare-import census, root fight_engine.py ghost, PA wsgi.py verification) moved from ### Known hazards (ARCHIVE4 c3, 2026-10-17) <!-- ARCHIVE4 -->
- `claude/handoff_post_deploy8.md` — post deploy #8 handoff + §8/§9 addenda; supersedes handoff_post_deploy7; ARCHIVE4 sequencing <!-- ARCHIVE4 -->
- `claude/handoff_post_deploy9.md` — post deploy #9 handoff; supersedes handoff_post_deploy8 + §8–§10; BELT-HISTORY arc complete on PA at 873b2a8; sequencing to RETIRE-VACATE1, VACANT-FILL1, deploy_procedure v1.2, ARCHIVE4 c4, features <!-- VACATED-REIGN1 -->
- `claude/deploy10_2026-11-11.md` — Deploy #10 filing: two engine commits (e459701 RETIRE-VACATE1, 21dedee EXPORT-500) + seven docs to PA at a19a921; steps 0–11 PASS; first attempt stopped at step 0 (both consoles 412, no PA mutation), re-released after Van warmed console; runtime set N=2 game_bridge.py + routes.py; SHA gate byte-identical (sha256 0f050fa6…250d3 + 94687940…a5253); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution; error-log baseline 185/17245 pre == post identical, newest pre-reload line was the EXPORT-500 AttributeError the deploy fixes; Van's PA browser check PASS (Export Universe 9/9, Record Book + Champions cross-check 4 divisions); RETIRE-VACATE1 not exercised (AGING-AGE1 blocks live retire); architect / expect=200 error (measured 302 → /new-game); two v1.2 candidates (2026-11-11)
- `claude/handoff_post_deploy10.md` — post deploy #10 handoff; supersedes handoff_post_deploy9; Van's 2026-11-11 rulings (sandbox lane, venues ≥50% US, submission rate too high, belt vacate on weight-move + 26w injury, TITLE-TOURNEY1 for VACANT-FILL1, first-fight purse untouched); architect sequencing SUB-RATE1 Phase 0 → SLOW-WEEK1 sandbox → money probe → VENUE-US1 → remaining playthrough rows; §5 open cells (RECAP-STALE-CARD1, AGING-AGE1, METHOD-MIX1 sub-measurements, PURSE-PAYOUT1 cause)
- `claude/deploy11_2026-11-17.md` — Deploy #11 filing: one engine commit (48f9704 STYLE1 ONE-JUDGE) + seven docs to PA at fe4d8b3; steps 0–11 PASS, Van's PA browser check PASS (fresh save on fe4d8b3, two events, week 2, Record Book, export and seven fighter pages); runtime set N=2 fight_engine.py + world_init.py; SHA gate byte-identical (sha256 684d8ba5…fed95a + 491d6a51…f47139b); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution; error-log 186 pre == 186 post (line-count identity, tail-since-reload pattern not shown to match); first attempt stopped at step 0 (both consoles 412, no PA mutation), re-released after Van warmed console 47103182; cut d1f2568 local-only, not on PA; twelve playthrough rows + PAIRED-HARNESS1 addendum + STYLE1 status; five v1.2 candidates (2026-11-17)
- `claude/deploy12_2026-11-17.md` — Deploy #12 filing: one engine commit (d1f2568 SUB-RATE1 CUT) + two docs (a677085 cut filing, a61a78f deploy #11 filing) to PA at a61a78f, alone; steps 0–11 PASS, Van's PA browser check PASS (fresh save on a61a78f, week 6, three events (29 fights), export, fight offer and fight camp pages); runtime set N=1 fight_engine.py; SHA gate byte-identical (sha256 191e6165…47abf48, NOT prevPA 684d8ba5…fed95a); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution; reload window [2026-11-18T00:43:07Z, 00:43:15Z], SIGTERM 00:43:08 + WSGI ready 00:43:13 on new interpreter 0x7762c3871ab0; error-log 186 pre == 186 post, tail -n +187 empty; pull stat 5 files / 2419 ins / 12 del; pre-deploy recount of paired run (all nine SUB cells + all nine DRAW cells MATCH; pools 276/279/232); four new rows (INJURY-SUB-UNBUILT1, SUB-TYPE-MIX1, GAMEPLAN-SUB-FLOOR1, EVENT-NUMBER-GAP1) + addenda; eight findings, three false-as-written, architect errors, cc process, playtest trend (2026-11-17)
- `claude/deploy13_2026-11-19.md` — Deploy #13 filing: three commits (12ca3b6 deploy #12 docs + d642de0 INJURY-SUB-UNBUILT1 engine + 2b43562 INJURY-SUB-UNBUILT1 build filing docs) to PA at 2b43562; push 2026-11-20 04:50:35 UTC, reload 2026-11-23 02:34:12–18 UTC; steps 0–11 PASS, Van's PA browser check PASS (fresh save at week 6, fight camp and training pages; no save/fighter name recorded); runtime set N=3 fight_engine.py + fight_integration.py + game_bridge.py; SHA gate byte-identical (sha256 642abaa8…812c9c31 + 85d763af…9eefb5ed + d6556b6d…26dad171, each != prevPA 191e6165/b8ae0704/0f050fa6); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution on new interpreter 0x7b5a976d8ab0; error-log 186 pre == 186 post, tail -n +187 empty; pull stat 7 files / 4893 ins / 170 del; steps 3 + 5 via Van paste under HTTP 500 send_input on consoles 47103182 + 47055546 (Van ruling 2026-11-24: any PA console step may be pasted when the API fails, whatever the HTTP status); first Files-API hash attempt 404 on all three paths, retry with /cage_dynasty/ prefix PASS; template compile sweep 38/38 at run-STEP-9 after reload (ordering deviation vs v1.1 step 4 attributable to deploy prompt; 7 changed paths contain no template); step 7 SHA-gate taken pre-reload from step-5 paste, step 8 hash gate carries post-reload revision; respawn 2026-11-20 04:43:43 UTC predates push 04:50:35 by 6m52s (loaded prevPA, cause not established); four false-as-written incl run-log "push landed 2026-11-19 04:50:35 UTC" (actual UTC date 2026-11-20); new row SEND-INPUT-500-1 (two console IDs across two sessions), INJURY-SUB-UNBUILT1 + INJURY-DOUBLE1 amendments (2026-11-19)
- `claude/style_census_filing_2026-11-25.md` — Style-census filing: engine HEAD 2b43562; fixed column 5,400 fights, live column 402 fights; 42 of 51 branches run (BR-FI-02's head-knee arm never fires); 9 never run; twelve new rows (POS-DURATION-DEAD1, BOTTOM-MENU-GAP1, BACK-MOUNT-TOP-STRIKES1, DCD-SEMANTICS1, CLOSED-GUARD-NO-TOP1, STRIKES-UNREACHABLE1, STYLE-TOKENS-UNREACHABLE1, DEAD-HOST1, PROSPECT-LABEL1, LABEL-MARGIN1, PLAYER-PATH-UNMEASURED1, HARNESS-GAMEPLAN-MUTATION1); five amended rows (METHOD-MIX1, SUB-TYPE-MIX1, TECH-SUB-SHARE1, PAIRED-HARNESS1, STYLE-MOD-REMOVE1). (2026-11-25)
- `claude/playtest_notes_2026-11-25.md` — Playtest notes on Van's wk-13 export (outputs/playtest_week13_export.json, 15,441 bytes, 60 fights across events 65-69); four new rows (NAME-POOL-REVIEW1, OFF-WEEK1, PLAYTEST-OBS1, SCHED-LOG-OBS1); six amended rows (EVENT-NUMBER-GAP1, METHOD-MIX1, LIVE-METHOD-FORMAT1, CAREER-PHASE-BLANK1, EXPORT-RECORDS1, Cosmetic batch). (2026-11-25)
- `claude/cadence_sandbox_filing_2026-11-27.md` — Cadence sandbox filing (2026-11-26 to 2026-11-27): nothing shipped, last code commit 2b43562; sandbox branches B-K kept, not merged (J and K failed pre-check); scheduler diagnosis of the shipped game; F and H 104-week results; matchmaking measurement; twelve defects found in the shipped game, none fixed; Van's rulings 2026-11-26/27 (no off week, weekly 8 + big 12 every 5 weeks with own names and numbering, next available title shot, matchmaking designed with the schedule, HYBRID with AI/player parity, realism and evenness over exact dates); six architect defaults standing; rules sheet draft and six-step order of work; false-as-written items for playtest_notes_2026-11-25; thirteen new rows (BOOKING-LEDGER1, CADENCE1, TITLE-SCHED1, MATCHMAKING-RULES1, HYBRID-OFFERS1, ROSTER-SUPPLY1, REMATCH-GATE-ORDER1, TITLE-CAP-HANDOFF1, HANDOFF-AVAIL1, CHAMP-OVERWORK1, PLAYER-AVAIL-PARITY1, WEEK4-DEAD-SLOT1, OFF-WEEK-DISCARD1); two amended rows (SCHED-LOG-OBS1, PAIRED-HARNESS1). Trends only: one world for the shipped game, three per candidate. (2026-11-27)
- `claude/handoff_post_cadence_sandbox.md` — post cadence-sandbox handoff; last code commit 2b43562, nothing shipped from the cadence work; Van's decisions; six-step order of work (booking ledger, schedule, rest by rank, title scheduler, rematch and matchmaking rules, proposal step then hybrid); first job is a read-only Gate 0 for BOOKING-LEDGER1; lessons to carry; open items outside the cadence work. (2026-11-27)
- `claude/booking_ledger1_gate0_filing_2026-11-28.md` — BOOKING-LEDGER1 Gate 0 filing: Gate 0 complete, nothing shipped; three not-yet-held booking stores (`_ai_deferred_bookings`, `_upcoming_cards[W]['fights']`, `_scheduled_fights`); 18 of 32 functions that consult booking state consult only the player's list; 3 of 3 inbound offers named a booked opponent; ten defects, none fixed; false-as-written list; architect decision that OFFER-BOOKED-OPP1 follows the ledger. (2026-11-28)
- `claude/booking_ledger1_design_v0_1.md` — BOOKING-LEDGER1 design note v0.1: decisions D1-D8 (ruled 2026-11-28), ledger interface, slices S1-S4, gates G1-G8. Nothing built. (2026-11-28)
- `claude/booking_ledger1_s1_filing_2026-11-28.md` — BOOKING-LEDGER1 S1 filing: AI booking writes routed through BookingLedger at 8c4d6ce, no behavior change (one world, 40 weeks); journal equals the Gate 0 trace; not pushed, not deployed; play after a load not reproducible on unmodified code; seven architect errors; three new backlog rows and two addenda. (2026-11-28)
- `claude/handoff_post_ledger_s1.md` — post-S1 handoff: last code commit 8c4d6ce when written, deployed 2b43562; reading order; S2 scope as it stood and six S2 requirements; instruments under outputs/; limits on proof (one world, LOAD-REPLAY1, TESTS-COLLECT1); lessons for the architect seat and for reading cc. Indexed late, by the S2 filing commit. (2026-11-29)
- `claude/booking_ledger1_s2_filing_2026-11-30.md` — BOOKING-LEDGER1 S2 filing: player and remaining booking writes routed through BookingLedger at ad297f6, no behavior change (one world); all three stores ledger-owned, UNROUTED 0; fight-by-fight journal replay balances; nine probes; the load trim acts before the saved cards are restored; Van's rulings on order (S3, OFFER-BOOKED-OPP1, then S4) and on deploying S1 and S2 together first; three new backlog rows; false-as-written list; architect errors. Not pushed, not deployed. (2026-11-30)
- `claude/deploy14_2026-11-30.md` — Deploy #14 filing: two engine commits (8c4d6ce BOOKING-LEDGER1 S1 + ad297f6 BOOKING-LEDGER1 S2) + 9 docs to PA at 8639f6f; three C0 attempts before 47055546 came live on attempt 3; steps 0–11 PASS plus prompt-added C2/C8/C10b; runtime set N=2 game_bridge.py + booking_ledger.py (new file); SHA gate byte-identical (sha256 1e1f8581…c40e6b + 725fa09a…1c7d58, booking_ledger.py 404 → 200 pre-vs-post); IMPORT-PATH-PROOF confirms cage_dynasty_web/ resolution for fight_engine + fight_integration + commentary (not emitted for game_bridge or booking_ledger themselves — cage_dynasty_web copy of game_bridge.py executed at respawn [INFERRED: proof lines dated at respawn; local git grep lists every file that prints the string]; NOT MEASURED: whether the root copy was also imported, the path booking_ledger was imported from); error-log 189 pre == 189 post at reload, +3 OSError write-error during browser session (all three SIGPIPE on /advance-week 499 client-disconnect, two followed by second /advance-week, one by GET /, no booking_ledger-named errors); Van's PA browser check PASS (fresh new-game session 2026-12-01 01:39:51 UTC, 24 /advance-week requests, 15 events ran (Cage Dynasty 61..76 missing 63), saved week 16 01:51:09, loaded 01:53:34, offer accepted 01:56:53 after one advance); C4 pull stat 14 files / 4063 ins / 51 del across 11 commits, 4 already on origin and 7 pushed (vs prompt's "Expect 9 files"); OFF-WEEK-DISCARD1 + LEAD-TIME OVERFLOW observed in session, string counts equal at 2b43562 vs 8639f6f (printing code predates S1); two v1.2 candidates (step 4 sweep-location + error-log re-read after browser check); false-as-written: "Authoritative GitHub timestamp = 00:52:16Z" (commit ≠ push), "5 earlier commits" / "9 commits already on origin/main"; architect errors: "Expect 9 files" measured against origin/main; browser-check line "week 9 to week 24, ten events (67-76)" written by the architect; first deploy prompt lacked C10b. (2026-11-30)
- `claude/playtest_notes_2026-11-30.md` — Playtest notes on deploy #14 browser check (v2, supersedes v1 c1e955f9…0b207a which was never committed; fresh save created in-session on 8639f6f, new game to week 24, one player fighter; exports cage_dynasty_week16.json + cage_dynasty_week24.json outside the repo; also reads outputs/deploy14_post.txt §1f + pa_access_deploy14.log via Files API); eighteen observations (1.1–1.15 incl. 1.1b off-week title fights, 1.1c lead-time overflow churn, 1.12b double-advance); Van's requests + positions (section 2), seven architect recommendations (section 3 incl. 3.7 title fights never on no-event weeks), CONTRACT-PAGE1 direction saved at Van's request (section 4); fourteen new rows (SCORECARD-SIDES1, EVENT-NAME-DUP1, EXPORT-DRAW-BLANK1, COMMENTARY-POSITION1, COACH-QUOTE-STAT1, COACH-INTENSITY1, TRAIT-STAT-CONFLICT1, ROUND-BOX-SPOILER1, LOAD-METER1, CONTRACT-PAGE1, GROWTH-PACE1, DOUBLE-ADVANCE1, LEAD-TIME-CHURN1, LABELS1); three named-addendum rows (OFF-WEEK-BOOK1 under OFF-WEEK-DISCARD1, HIDDEN-COST1 under PURSE-PAYOUT1, TITLE-OFFWEEK1 under TITLE-SCHED1); three amended rows (CARD-CAP-PLAYER1 §1.6, FIGHT-COMMENTARY-ARTICLE1 §1.7, SLOW-WEEK1 §1.14); DOUBLE-ADVANCE1 replaces v1 WRITE-ERROR1 after reading §1.12b; LEAD-TIME-CHURN1 per-week recount confirmed 21/12/18/14 (B5). All seventeen row names proposed, not ruled (Van). (2026-11-30)
- `claude/handoff_post_deploy14.md` — post deploy #14 handoff: last code commit ad297f6, PA at 8639f6f; reading order; S3 LEDGER-ASK Phase 0 as the next step; working order 1-16 (Van 2026-12-01); what the architect seat owes; RENDER-MOVE1 proposed, not ruled; open questions and open rulings; lessons for both seats. States no HEAD. (2026-12-01)
- `claude/vacated_reign1_gate0_2026-10-17.md` — VACATED-REIGN1 Gate 0 + measured (probe v3, 3/3 ghosts closed; (b) card-label event_name) <!-- VACATED-REIGN1 -->
- `claude/slice3_title_history_gate0_2026-10-19.md` — Slice 3 _title_history census (14 hits, 0 readers) + retirement gates (92bd7fa) <!-- VACATED-REIGN1 -->
- `claude/retire_vacate1_gate0_2026-10-19.md` — RETIRE-VACATE1 Gate 0: two live retire sites write no belt state; vacate_belt callers + bucket set; readers + predicted ghost shape (prediction) <!-- VACATED-REIGN1 -->
- `claude/retire_vacate1_gate1_2026-10-19.md` — RETIRE-VACATE1 Gate 1 + §6 (g2 sitting-champion measured, one case seed 20260921 Strawweight) + Gate 2 corrections (pre-gen read, A/B diff, three-site writes, _dfc_label); §6e carries KNOWN FALSE line <!-- VACATED-REIGN1 -->
- `claude/retire_vacate1_gate3_2026-10-23.md` — RETIRE-VACATE1 Gate 3 fix (e459701, _vacate_on_retire helper + both call sites); gates 3a–3f measured; §6 commit message; §7 AGING-AGE1 census (0/290 FighterRecords carry age — fix is forward-insurance) <!-- VACATED-REIGN1 -->
- `claude/certified_cell_baselines.md` — certified cell baselines symmetric skill (moved from CLAUDE.md L1010–1148 at cd6f7e80, ARCHIVE4, 2026-09-22) <!-- ARCHIVE4 -->
- `claude/sub_rate1_phase0_filing.md` — SUB-RATE1 Phase 0 filing (read-only diagnosis at HEAD ccfc553): live baseline 470 of 1865 = 25.2% SUB pooled across three separately generated worlds (591/932/342); engine wiring READ; defender-guard sweep 83.3%→58.5% as D.guard 30→90 at D.subs=40, A.subs=95; injury path MECHANIC + SHAPE (76 of 302 SUB are joint-lock injuries) + LIVE PATH + CONSEQUENCE (30/30 injury finishes → stored injury + cooldown); specialty_method harvest 215/215 'SUB (<sub_type>)' across 14 distinct values; flag-based MC guard (33900 skipped, captures==stored); rulings 16–20% SUB target over ≥1000 unique, specialist floor is a sandbox gate (definition not yet ruled), injury-path decision pending (2026-11-12)
- `claude/style1_filing_2026-11-13.md` — STYLE1 Phase 0 → Gate 0b filing (sandbox + read-only, nothing built): stored label vs detect_fighter_style differ for 140 of 293; label-as-brain 21.24% SUB vs 28.04% baseline on the fixed population; rulings 2026-11-13 (label is the one judge; Sambo is its own visible type); SUB-RATE1 rulings 2026-11-12/13; 22 false-as-written items; reader and table census for fighting_style
- `claude/handoff_style1_2026-11-13.md` — architect handoff, committed verbatim as history (SUB-RATE1 live dose and rounds 4b–6, rulings, false-as-written list); carried state, not re-verified
- `claude/style1_onejudge_gate0_filing_2026-11-13.md` — STYLE1 one-judge Gate 0 filing (Addendum 1–5 arc, read-only; nothing built): stored fields disagree for 0 of 293 fighters on fixed P2; T ≠ L = 140 (today) / S ≠ L = 242 (stripped) / T ≠ S = 102 (label influence); sandbox1 edit lives INSIDE detect_fighter_style with L1 label-coercion gate 0/293; bridge passes a core.types.FightingStyle enum on every call; live + MC paths on loaded save 0 None, pre-gen 821/821 None; four Van rulings (2026-11-13) on where the edit lives, unmapped-label gate, ladder stays, pre-gen label ships in the same commit
- `claude/style1_onejudge_build_filing_2026-11-14.md` — STYLE1 one-judge build filing: commit 48f9704 (engine), pushed, NOT deployed; detect_fighter_style returns the stored label first (missing/unmapped → "balanced", counter); pre-gen (_fighter_to_attributes) passes the label via GameBridge._STYLE_MAP → FightingStyle, no inner except; fixed N=293 record shas equal sandbox L1, SUB 1147/5400 = 21.24% (reproduction, above 16–20% target); counter 0 with non-zero calls (364977/145137/295956/394863); label census 0 missing, 0 not-in-11 (293 + 290); pre-gen 10 seeds SUB HEAD 1752/8082 → edited 1583/8130 → weight-off 1355/8056; DUAL-ENGINE-MODULE1, CLINCH-INIT-DEAD1, BRIDGE-LABEL-FALLBACK1, SAMBO-ENUM1 filed; FALSE AS WRITTEN and NOT MEASURED sections preserved; embeds outputs/style1_onejudge_build_report.md + outputs/style1_build_6c_diag.md verbatim with sha256 (2026-11-14)
- `claude/style1_live_measure_filing_2026-11-14.md` — STYLE1 live-measure filing: three worlds per arm (seeds 20261114/15/16), flag-based MC guard, captures==stored on all six worlds; one-judge (c7fe846) pooled 292/1206 = 24.21% SUB vs baseline (450eb08) 324/1211 = 26.75%; live module object 0 missing, 0 unmapped over 93,788,436 detect calls; the simulation copy recorded 0 calls, uninformative; absent at baseline; four bridge-side style-name maps named (adds _STYLE_STR_MAP at game_bridge.py:17661 to the three prior); style_mod winner-flip at :18501-18504 is latent dead code under STYLE-DEAD1; PA at a19a921 by Van's console rev-parse (2026-11-14 ~18:08 UTC); Van rulings 2026-11-14 (deploy alone; SUB-RATE1 target 19–20% live; STYLE-MOD-REMOVE1 ruled remove, never fix); new rows STYLE-MOD-REMOVE1, PLAYER-LABEL-PATHS1, FI-WEIGHT-TABLE-DEAD1, FIXEDPOP-LIVE-GAP1; embeds outputs/thread_open_phase0_2026-11-14.txt, outputs/live_onejudge_2026-11-14.txt, outputs/live_baseline_2026-11-14.txt verbatim with sha256 (2026-11-14)
- `claude/sub_rate1_cut_filing_2026-11-16.md` — SUB-RATE1 cut filing (d1f2568, local, not pushed, not deployed): rulings (Van, 2026-11-16: submission column WRESTLER 0.45 / G&P 0.4 / CF 0.5, skill floor at submissions 80 for non-BJJ, one-judge deploys alone first); paired live result seeds 20261114/15/16 (C0 276/1206 = 22.89%, C0r 279/1206 = 23.13%, F1=C7s 232/1221 = 19.00%, F2=C5s 232/1205 = 19.25%); fixed-population five-seed match 943/5400; live seed-1 row-list sha equal (425424cc...); bridge-label control RUN B measures BRIDGE-LABEL-FALLBACK1 (planted None + "Not A Style" reach engine as BALANCED with zero counter ticks); 7 false-as-written items; new rows PAIRED-HARNESS1, BALANCED-WINRATE1, BJJ-WINRATE-WATCH1, AI-GP-5289-ZERO1, STYLE-TYPES1, FI-WEIGHT-TABLE-DEAD1 addendum; embeds outputs/cut_sandbox_2026-11-14.txt, cut_screen_2026-11-16.txt, cut_round5_screen_2026-11-16.txt, cut_paired_2026-11-16.txt, cut_gate0_2026-11-16.txt, cut_build_2026-11-16.txt, bridge_label_control_2026-11-16.txt verbatim with sha256 (2026-11-16)
- `claude/injury_sub_unbuilt1_build_filing_2026-11-18.md` — INJURY-SUB-UNBUILT1 build filing (d642de0, local, not pushed, not deployed): joint-lock past refusal band now ends as Technical Submission; guaranteed-injury hook removed. Three files (fight_engine.py +7/-4, fight_integration.py +10/-48, game_bridge.py +0/-116). Gates: 1500 narrated fights 1421 identical + 79 method-only, 0 'Injury' in post; full_commentary byte-identical on all 1500 against 12ca3b6 worktree; grep injury_hook production 0; one live week, normal injury roll called 18 times, no [SUB INJURY]. G6 paired (seeds 20261114/15/16): SUB 244/1221 = 19.98% (one world 20.15%; filed F1 232/1221 = 19.00%), TECH_SUB 78 (62 joint_lock + 16 choke via SUBMISSION_KIND), INJ 0 across 1221. False-as-written: baseline N=77 void (uuid4 drift), 'all 3 worlds within band' misleading per-world, pre-gen Injury-string, CLINCH-INIT-DEAD1 filed before one-judge, precommit2 said step-5 k=14 not truncated (it was, five lines). Architect errors: BJJ floor metric ambiguous, 7-11% vs 14.3-19.5% injury, 0c stop on dead outro pool. New rows QUEUE-ORDER1, SUB-FINISH-TAP-WORDING1, FIGHT-OUTRO-DEAD1, TECH-SUB-SHARE1, INJURY-FORM-LEFTOVERS1, FIGHT-COMMENTARY-ARTICLE1. Addenda to INJURY-DOUBLE1, CLINCH-INIT-DEAD1, STYLE-TYPES1. Embeds outputs/injury_sub_gate0_step2.txt, injury_sub_gate0_addendum.txt, injury_sub_build.txt, injury_sub_precommit.txt, injury_sub_precommit2.txt, injury_sub_commit.txt verbatim with sha256; outputs/injury_sub_gate0.txt pinned (step 1, mostly an untracked-file listing). Not pushed, not deployed. (2026-11-18)
- `claude/player_double_book1_filing_2026-12-05.md` — PLAYER-DOUBLE-BOOK1 Part A filing (d693ff1; ON PA e1a6288 (deploy #15, 2026-12-06)): `_player_has_scheduled_fight` refuses negotiation/offer accepts when the fighter is already scheduled; `_withdraw_other_pending_for_player` removes other pending challenges, marks other open negotiations BROKEN_DOWN with one news line per withdrawn opponent tagged with the player's fighter id; game_bridge.py only, +102/-0. Rulings (Van): 2026-12-03 "allow several, withdraw rest, refuse later accepts"; 2026-12-04 check-above-history + silent offer removal via the pdb1b revision prompt; 2026-12-05 news-tag switch to player_fighter_id via the pdb1d prompt; 2026-12-05 "deploy now. clean up." Part B (several open negotiations by design) deferred, with working-order item 12. Measured (PYTHONHASHSEED=0): scenario-N 2x2 seed 20261201 (A 1 fight; B refused with status + history preserved; C 1 fight; D 2 fights — double-book reproduced); offer-path refusal + withdrawn-challenge branch via injected synthetic offers; render 0→1 on `/`, `/news`, `/news?category=signing` for a sub-65 opponent after the news-tag switched to the player's fighter_id; S2 three cells before = clean worktree at d026df7 into `outputs/pdb1/baseline_check/pre_*.jsonl`, after = edited tree at d693ff1 into `outputs/pdb1d/s2/revised_*.jsonl`, pre ≡ post byte-identical (ai40 4490d20f…, offer fd2b860b…, neg 96e62d36…) — NOT compared against the S2 filing's pinned baseline `outputs/ledger_base_run1`; both S2 player arms booked a fight (offer wk2_after_accept, neg wk5_after_accept); two `add_player_fight` call sites measured at :6714 (PLAYER_OFFER) and :13254 (PLAYER_NEGOTIATION). Not measured: multi-seed, game-generated inbound offers exercising the withdraw helper's challenge branch, concurrent-request behavior (ACCEPT-LOCK1), browser check on PA. DOCUMENTED AS FALSE: pdb1/03_gates.md "second accept at wk 4 was refused"; pdb1/03_gates.md "Van-ruled 10-week harness horizon"; pdb1/03_gates.md "G4 PASS" (the specified G4 reverted only the check and could not discriminate — withdraw alone is sufficient; §7); pdb1b/REPORT.md Step 7 "had the withdraw helper fired it would have changed sched_live_len" (the helper does not touch the stores those checkpoints measure); pdb1b/REPORT.md entry-point line numbers :6730/:13271 (measured :6714/:13254); pdb1b/REPORT.md "assign_player_fight_to_card: legacy direct writer"; pdb1c/REPORT.md "TITLE_BOOKED mandatory defense unguarded" (the champion-return caller at _advance_week_impl:3998-4009 reads `_scheduled_fights` + `_upcoming_cards` but NOT `_ai_deferred_bookings`); architect miscount "47 prunable / 11 sandbox branches" in the pdb1f prompt (measured 45 / 12). Note: 8ff56c72…e419ce is the sha256 of the pre-commit **diff text** (outputs/pdb1d/05_diff.txt), not of the committed file. Eleven new rows: NEWS-PLAYER-RELEVANCE1, PLAYER-DOUBLE-BOOK1 Part B, DUP-CHALLENGE1 (wk 10/11 same opponent, outputs/s3a_phase1a2/03_double.txt:279-280), NEG-COUNTER-DISPLAY1 (filter :21339 excludes AI_ACCEPTED_COUNTER set at :13194), ACCEPT-LOCK1 (respond_to_negotiation:13131 not under lock), STALE-NEG-FLASH1, GATE-TOOLS-TRACK1 (outputs/ledger_gate.py + outputs/ledger_s1_phase0_run.py + outputs/ledger_base_run1 exist), HASH-SEED-RNG1, INBOUND-OFFERS-ZERO1 (16 weeks seed 20261201, offers=0 every week, outputs/s3a_phase0/04_gate_achievability.txt), S3 notes (eleven sites in outputs/s3a_phase0/; champion-return queue-check is S3b), WORKTREE-CLEANUP1 (45 prunable, 12 branches, OPEN). Owed: PA deploy + browser check (challenge two ladder opponents a week apart, accept the first, expect the second gone with a WITHDRAWN line) — DONE, see deploy15_2026-12-06.md; S3 Phase 0 filing separate. (2026-12-05)
- `claude/deploy15_2026-12-06.md` — Deploy #15 filing: one engine commit (d693ff1 PLAYER-DOUBLE-BOOK1 Part A) + one docs commit (e1a6288) to PA at e1a6288; prevPA 8639f6f → newPA e1a6288a9e7b…; runtime set = {cage_dynasty_web/game_bridge.py}; procedure v1.1 (2026-09-18). pre-step + steps 0-8 + A1 + A2 + step 12 = PASS. Van's PA browser check PASS at 17:46Z-17:52Z UTC (fresh save, two challenges a week apart, both accepted by week 3, accepted the first, both gone from Fight Offers, one upcoming fight Cage Dynasty 66 +6w, week-3 export recent_news[0] is the WITHDRAWN line for Caio Adesanya; also observed: no SIGNED line for the player's fight in the 20 recent_news items). SHA gate on PA = e1a6288a9e7bbdfa9c60ed77f6e496112bd0f7cb; ship-file hash gate PA sha256 = c8c992cdfcb969fee6a02a5f436ee57c1e4b7eee99e8a63cf77d771400493373 = git show e1a6288: sha256 (byte-identical). A1 grep counts on PA: _player_has_scheduled_fight = 3, _withdraw_other_pending_for_player = 3. A2 control strings: 0/0 and 1/1 as expected. NOT OBSERVED: step 9 (`(RE)spawned uWSGI master` absent from server.log and error.log across four Files-API reads), step 10 (two `[IMPORT-PATH-PROOF]` lines absent for 2026-12-06), A3 (booking_ledger import-path line is not emitted). NOT INFORMATIVE: step 11 (zero new error-log lines for 2026-12-06 on a day the logs are shown incomplete). Log anomaly PA-LOG-GAPS1: server.log shows only reload teardown at 17:23:08Z; cc's four requests at 17:25:41Z + 17:26:57Z-17:26:58Z (302/302/404/200) returned app responses but are absent from access.log; Van's session: 7 lines logged; the new game, the week advances, the negotiation accept and the export are absent; server.log DOES carry Van's game-create + save prints at 17:47-17:52Z. Cause not known. FALSE AS WRITTEN: step13_table "step 11 PASS (vacuously satisfied)" (now NOT INFORMATIVE); step13_table "cc's three requests did not reach the PA app server" (returned app responses, so a worker did serve them). Five v1.2 candidates: name the push as a pre-step; state that a console must be opened in a browser before step 0; give steps 9-11 a liveness control (a known request must appear in access.log before an absent line counts); plus the two carried from deploy #14 (step-4 sweep-location; error-log re-read after browser check). Rulings (Van): 2026-12-05 "deploy now"; 2026-12-06 procedure v1.1 governs; 2026-12-06 acceptance on SHA + hash + browser check (steps 9/10/A3 filed NOT OBSERVED). (2026-12-06)
- `claude/booking_ledger1_s3_phase0_filing_2026-12-06.md` — BOOKING-LEDGER1 S3 LEDGER-ASK Phase 0 filing: nothing shipped, read-only 2026-12-01 to 2026-12-04. Division Ladder replica measured 17 fighters available while booked across 6 of 9 cells on Lightweight at weeks 8/12/16 × seeds 20261201/02/03, all overlaps in `_ai_deferred_bookings` only (s3_phase0/04_ladder_measure.txt). `challenge_fighter` accepts a challenge against a queued opponent on 3 of 3 seeds (s3_phase0b/E_challenge.txt). BookingLedger has 16 write methods and 3 journal reads, no store read method (s3_phase0/01_ledger.txt). No direct write to the three stores in loaded files; every direct write found is in a non-loaded legacy file or claude/tools (s3_phase0c/B_writes.txt). Journal coverage 100% at weeks 4/8/12/16 with +1 control detected (s3_phase0c/A_coverage.txt). `matchmaking._booked_fighters` size 0 at weeks 0/8/16; legacy root copies not loaded at app import (s3_phase0b/C_live.txt). `game_bridge.py:17036` at d026df7 is inside `_build_card_for_week_planned`; card stored via `set_card` with OPENING_CARD — S2 claim "all three stores written only through the ledger" stands (s3a_phase0/01_17036.txt). Repeatability: 12/12 cells match under PYTHONHASHSEED=0 across 3 seeds; without the pin two runs diverge (s3a_phase1a3/02_hashseed_summary.txt + 01_prior_gate.txt). Player double-booking reproduced seed 20261201; fixed at d693ff1, on PA at e1a6288 (deploy #15); see player_double_book1_filing_2026-12-05.md. NOT MEASURED: forced-accept double-book of a queued AI fighter; real ladder route; booking_ledger import path on PA; multi-world equivalence for S1/S2. FALSE AS WRITTEN: architect ":17036 is inside _build_card_for_week" retracted (actual: _build_card_for_week_planned); cc "58 of 83 unjournaled" (hand-offs journaled under the queue label, not counted); cc first two write-greps invalid (shell error); cc family table descriptions for four functions contradicted the printed code; cc blamed challenge_fighter + "disjoint stores" when the log showed respond_to_negotiation → _book_fight_from_neg. Rulings (Van): 2026-12-01 working order per handoff_post_deploy14.md; 2026-12-03 PLAYER-DOUBLE-BOOK1 done ahead of S3a. S3a / S3b split and booked_ids(player,cards,queue) are architect proposals, not separately ruled. Three new rows: LADDER-QUEUE-BLIND1, CHALLENGE-QUEUED-OPP1, ITEM3-TRENDS1. (2026-12-06)
- `claude/handoff_post_deploy15.md` — post deploy #15 handoff: last code commit d693ff1, PA at e1a6288; reading order; what the 2026-12-01 to 2026-12-06 arc did; the fifteen S3 membership checks and the booked_ids proposal (not separately ruled); S3a Gate 0 as the first job of the next thread; working order 1-16 unchanged; open items for Van; what the architect seat owes; not-measured list; standing harness facts; lessons for both seats. States no HEAD. (2026-12-06)
- `claude/booking_ledger1_s3a_gate0_filing_2026-12-06.md` — S3a Gate 0 (read-only, a4dd7f0): three arms match baselines; 7 of 15 sites exercised; count is 17 total, 15 live; sites 12/13 dead; five calls open for Van. (2026-12-06)
- `claude/odds_remove1_filing_2026-12-07.md` — ODDS-REMOVE1 (commit 7531221, on PA at c05720f, deploy #16): deleted the unread MC odds precompute, 196 lines; fight results identical on three arms; weeks about 20x faster locally; closes SLOW-WEEK1. (2026-12-07)
- `claude/method_label1_filing_2026-12-07.md` — METHOD-LABEL1 (commit 34b9cd0, on PA at c05720f, deploy #16): player-fight method labels no longer truncated; KO/TKO wins now count and headline correctly; three arms gated. (2026-12-07)
- `claude/deploy16_2026-12-07.md` — Deploy #16: ODDS-REMOVE1 + METHOD-LABEL1 on PA at c05720f; SHA and ship-file hash match, five greps pass; browser check owed. (2026-12-07)
- `claude/coach_renew1_filing_2026-12-10.md` — COACH-RENEW1 (commit d96b790, on PA at 189dcf0, deploy #17): extend a coach's contract from the staff page; salary floors to market rate; three arms unchanged; first gate table filed false, re-run passes. (2026-12-10)
- `claude/deploy17_2026-12-10.md` — Deploy #17: COACH-RENEW1 on PA at 189dcf0; three runtime files byte-identical (sha256 `96eee35d…`/`6a580b6f…`/`b65b50a4…`); SHA + hash + respawn + IMPORT-PATH-PROOF all PASS; two §3c grep counts are substring artefacts in the deploy prompt, not deploy drift (local-vs-PA identical); browser check done (one click). (2026-12-10)
- `claude/backlog.md` "**Added 2026-12-11 from PACE1 / RATING-CENSUS1 / ONE-RULER1 / ONE-RULER1b filings**" — 12 rows + 9 FALSE AS WRITTEN. Headlines: PACE1 default plan writes 4 train + 5 coach, slowed arms OVR +1 to +2/yr, 30% auto-rest; coach departed `quit_skipped_pay` near wk 77 in a no-fight harness; AI stored rating is a floor-mean (world_init.py:1356), player uses `_compute_ovr`, 248/292 differ on seed 20261114 and 9/913 disagree in-process; AI rating never recomputed (105/117/112 stats-changed-rating-unchanged); 63/63/61 amateurs flagged turned_pro in 60 weeks → 0 FighterRecords; pro roster static 60 wk, 0 retirements; prospect/potential ranges + style-ungenerated + amateur-sign-jump + chin-low leads. (2026-12-11)
- `outputs/one_ruler_build3/REPORT.md` — ONE-RULER1 ship (code commit 6f6c510, on PA at 8d54c9d, deploy #18): AI fighters' stored `overall_rating` now comes from `bridge._compute_ovr(fighter)` — one pass at the end of `_new_game_impl` sets it on every AI; `_apply_chin_erosion` recomputes after each chin change. Player path untouched. Measured: stored == `_compute_ovr` for every AI fighter (282-298 per seed) every week × 5 seeds × 60 weeks; chin CALLS 457-462 and ACTUAL chin changes 184-210 per seed (outputs/one_ruler_build3/g1_seed_*.json). Player rating trajectory wk 0-40 identical before/after (outputs/one_ruler_build3/g2_base.json vs g2_real.json; 41 rows, 0 diffs); fixed-pair engine result identical (outputs/one_ruler_build3/REPORT.md §G2). Init-pass alone 5.5 ms median; one `_compute_ovr` call ≈ 17 μs (outputs/one_ruler_build3/e_timing.json). NOT INCLUDED: aging recompute (AGING-AGE1 — aging never fires because `_advance_aging_week:11327` reads `getattr(fighter, 'age', 25)` on a FighterRecord that has no `age` field; outputs/one_ruler_build3/a2_data.json: 0 AI aged at wk 52 on seed 20261114); existing saves not migrated. Three pinned arm hashes change — see `claude/pinned_arm_baselines.md`. (2026-12-12)
- Added 2026-12-12 from ONE-RULER2-4 / BUILD / BUILD2 / BUILD3 / MEASURE3: 11 backlog rows, 3 queue rows and 8 FALSE AS WRITTEN rows at claude/backlog.md.
- `claude/deploy18_2026-12-12.md` — Deploy #18: ONE-RULER1 to PA at 8d54c9d; one runtime file (`cage_dynasty_web/game_bridge.py`); reload UTC 2026-12-12T18:40:20-25Z; SHA + hash + respawn + IMPORT-PATH-PROOF + landing-200 all PASS; PROOF c "[AI OVR NORMALIZE]" grep = 3 lines pre-deploy 0, post-deploy 3; §1 follow-up `rewrote 296 AI overall_rating` observed 2026-12-12T20:56:13Z; first attempt STOPPED at Step 0 console warm-check (both consoles HTTP 412), re-ran after Van warmed 47055546; browser check: nine ladders + record book at week 0, champion OVRs 73-90. (2026-12-12)
- `claude/pinned_arm_baselines.md` — re-measured pinned seed-20261114 arm baselines (ai40, offer, neg) at HEAD 6f6c510 (2026-12-12); snap + bal sha256 only; save files not hashed (carry timestamps). Old pre-6f6c510 pins retained on disk at `outputs/ledger_base_*`. (2026-12-12)
- `outputs/render_prep1b/REPORT.md` — RENDER-PREP1 (code commit `eee65e7`, NOT DEPLOYED): adds one saves-dir helper (`core.persistence.saves_dir`) consulted by every write path, with env `SAVES_DIR` override; new `cage_dynasty_web/wsgi_render.py` (same sys.path order as the live PA wsgi, built relative to `__file__`; prints `[BUILD-COMMIT]` from `RENDER_GIT_COMMIT` + `[SAVES-DIR]` after the app import), `cage_dynasty_web/gunicorn.conf.py` (workers=1, threads=1, timeout=120), `.python-version` (`3.13`); pins `flask==3.1.3` (PA's version per `outputs/render_census2/q2_flask_version.txt`) and `gunicorn==23.0.0`. Measured (`outputs/render_prep1`, `outputs/render_prep1b`): three pinned arms byte-identical to `claude/pinned_arm_baselines.md`; save/restart/load round trip under `SAVES_DIR=<tmp>` restored `week=3`, `fighters=298`; local gunicorn served `/`, `/new-game`, the setup wizard, and 5 `POST /advance-week` calls; app startup lines equal PA's 2026-12-12 18:40:24 block apart from `[BUILD-COMMIT]`, `[SAVES-DIR]`, and the three SECRET_KEY-fallback warning lines (local run sets `SECRET_KEY`, PA does not — see SECRET-KEY-FALLBACK-LIVE1 above). Not exercised: Render itself. PA entry point (`cage_dynasty_web/wsgi.py`) untouched. (2026-12-12)
- `claude/backlog.md` "**Added 2026-12-12 (evening) from RENDER-CENSUS1 / CENSUS2 / PREP1 / PREP1b**" — 11 finding rows + 1 queue row (RENDER-TRIAL1) + 7 FALSE AS WRITTEN / UNVERIFIED / SUPERSEDED rows (19 total; count verified `outputs/docs_dec12b_fix4/row_count.txt`). Headlines: PA runs one uWSGI worker and stops it after ~26 h idle; SECRET-KEY-FALLBACK-LIVE1; DEPLOY-WEBHOOK-TOKEN1; RESTART-DROPS-GAME1 (nothing auto-loads); SAVE-NOT-ATOMIC1; MEM-GROWTH1 (24 MB at rest, ~6 MB/game wk 0, ~20 MB/game at week 52); NEWGAME-TIME1 (12-18 s per new game under the full engine); SAVE-SIZE1 (UNVERIFIED — engine not observed; fallback engine INFERRED from shared sys.path order); WRONG-PATH-ORDER-FALLBACK1; STEP 0 AUDIT 2026-12-12 (v4) covers all Dec-touched run dirs per-FILE with REAL ENGINE / FALLBACK / NO EVIDENCE verdicts and a CONTROL; ONE-RULER1 G2 re-run (both variants) matches saved rows byte-identical. (2026-12-12)
- `outputs/render_trial1_p0/REPORT.md` + `outputs/render_trial1/van_reported_evidence.md` — RENDER-TRIAL1 (Phase 0 local gunicorn boot + Van-reported Render dashboard evidence from two live deploys on `c2ce9520bfdc12b1fc5d0df1ad168d526ba83877`; service `cage-dynasty.onrender.com`, Oregon, 0.5 CPU / 512 MB; /var/data 1 GB persistent disk mounted; Auto-Deploy Off): both deploys show the real engine loaded (`world_init: FULL fight engine loaded`), all three `[IMPORT-PATH-PROOF]` lines resolving under `/opt/render/project/src/...`, `[BUILD-COMMIT]` matches HEAD, `[SAVES-DIR] /var/data/saves env=set`, no fallback-engine warning, no SECRET_KEY banner; save file survived new-instance respawn byte-identical (one autosave + slot1 pair, 6.5 MB each); load verified Van-reported from the page banner. Not exercised on Render this pass: memory under load, new_game time on 0.5 CPU, two concurrent visitors, snapshot-restore, long sessions, startup-line equality with PA. PA remains live at `8d54c9d`; cutover open under RENDER-CUTOVER backlog row. (2026-12-12)
- `claude/backlog.md` "**Added 2026-12-12 (late evening) from RENDER-TRIAL1**" — 6 finding rows + 4 new queue rows (FIN-PULSE1, COACH-ROLE-LABEL1, EVENT-LIST-GAP1, EXPORT-CAREER-PHASE1) + 1 queue row (RENDER-CUTOVER, OPEN awaiting Van) + 6 FALSE / UNVERIFIED / SUPERSEDED / WITHDRAWN rows. Headlines: RENDER-TRIAL1 PASS at c2ce952; the app loads with preload on at Render (seen in log order; the `GUNICORN_CMD_ARGS` value was not read on Render; one worker seen, threads and timeout not observed there); start command of record is the no-`--bind` command Render logs show; save size one sample at ~6.5 MB near week 6; identity is a random-uuid session cookie when `LEGACY_CLAIM_TOKEN` unset; `[BUILD-COMMIT]` needs no git, reads `RENDER_GIT_COMMIT`. (2026-12-12)
- `claude/backlog.md` "**Added 2026-12-12 (night) from FIN-PULSE1 Phase 0**" — 4 finding rows (FIN-PULSE1 RESULT; FIN-NOACTION-52; FIN-NO-LEDGER1; SAVE-SIZE1 SAMPLES) + 4 unverified/scope rows + 2 queue rows (FIN-PULSE-DISPLAY1 proposed; FIN-REBALANCE ruled by Van 2026-12-12 — financial numbers revisited after the rest of the build order). Headlines: Financial Pulse Weekly Cost is `camp_overhead` only; `game_bridge.py:9820 total = overhead + fighter_total + coach_salary + medical_cost` is what the engine charges and `:9824` is the one write per week in the three 6-week runs; three seeds × 6 weeks reconcile every week; coach salaries from the saved runs are $2,100 / $2,200 / $2,000. (2026-12-12)
- `claude/backlog.md` "**Added 2026-12-12 (late night) from FIN-PULSE-DISPLAY1**" — 8 finding rows (FIN-PULSE-DISPLAY1 SHIPPED code 51d33ee NOT DEPLOYED; FIN-FOUR-FIGURES1; FIN-MEDICAL-UNDERREPORT1; MONEY-UNGUARDED1; COACH-WALKOUT-OBS1; SKIPPED-PAYCHECKS-ZERO1; PARTIAL-PAY-MEDICAL-OBS1; MEDICAL-MIN-TIER1) + 7 FALSE / UNVERIFIED / SCOPE rows + 3 queue rows (GIT-PULL-REMOVE1; DEPLOY-DOCS-RENDER1; MONEY-BASELINE1 proposed) + 2 in-place edits (FIN-PULSE-DISPLAY1 ruled yes by Van 2026-12-12 and shipped 51d33ee; RENDER-CUTOVER ruled by Van 2026-12-12 — fresh start on Render, no PA saves, PA cancelled after first proven Render deploy and `/api/git-pull` removal, `LEGACY_CLAIM_TOKEN` stays unset). Headlines: one helper `_compute_weekly_cost_terms` now feeds both the display and the deduction; pinned arm hashes match; rendered figures at week 6 — GARAGE 125 → 2,225 and 293w → 16w, SYNTHETIC REGIONAL+medical 2,500 → 5,475 and 6w → 2w; state tuples identical pre/post across 5 cases; reconciliation 84 of 84 PRE and 84 of 84 POST with 0 UNRECONCILED; coach contract raw repr identical weeks 0-48 (s4_diff.txt 0 bytes); SKIPPED-PAYCHECKS-ZERO1 cause unknown — three candidates, none measured. (2026-12-12)
- `claude/backlog.md` "**Added 2026-12-12 (late night) from the Render deploy of 095c478**" — 6 finding rows (RENDER-DEPLOY-095c478 ACCEPTED; OLD-SAVE-LOADS-OBS1; RENDER-LOAD-PATH-OBS1; RENDER-MEMORY-OBS1; WEEK-RESULTS-RUNWAY-UNIT1; FOCUS-LABEL-CASE1) + 4 in-place edits (FIN-PULSE-DISPLAY1 SHIPPED now carries DEPLOYED to Render 2026-12-12 23:09 PST; FIN-PULSE-DISPLAY1 queue row now reads "Built as engine-tier (one shared helper)"; RENDER-CUTOVER moved to PARTLY RULED — PA end date open, Render at 095c478 as of 2026-12-12 23:09 PST; "Van's coach ≈ $1,700/wk" supported by the panel showing $1,825 = $125 + $1,700). Headlines: Render deploy dep-dcf490a9lscs73fn9meg lived 11:09 PM PST on commit 095c478; FULL fight engine, three IMPORT-PATH-PROOF lines, SAVES-DIR set, no fallback, no SECRET_KEY banner; GET /new-game 200; five figures predicted before the deploy matched in Van's browser (week 6 Weekly Cost -$1,825 and Runway 21w; week 7 Weekly Overhead -$1,825, Weeks Runway 20, Balance $37,225); memory read off Render's graph at about 100 MB booted and about 135-140 MB with one game; a c2ce952-era save loaded through the bridge-JSON restore path; NOT COVERED: memory with more than one game, two visitors, new game on new code, medical-staff camp in a browser, snapshot restore. (2026-12-12)
- `claude/backlog.md` "**Added 2026-12-13 from GIT-PULL-REMOVE1**" — 4 rows (GIT-PULL-REMOVE1 SHIPPED code `0e1115af9dcf1f0f5bcb68f9d2555f7eac6843c7` NOT DEPLOYED; DEPLOY-WEBHOOK-TOKEN1 route-removed amendment; TOKEN-HYGIENE1 FALSE-AS-WRITTEN correction for `deploy.sh`; process notes) + 3 append-only amendments on the GIT-PULL-REMOVE1 queue row, the DEPLOY-WEBHOOK-TOKEN1 row, and the TOKEN-HYGIENE1 row. Headlines: route and committed token removed in one file (+3/-36); seven gates PASS with diff_masked.patch byte-identical before and after the commit (sha256 `b1a995c33e3b2ed1aecfb0262a009f8dbcceae1ff6c78ddc03a9598bf6d0e806`); `git log --all -S"$TOK" --oneline | wc -l = 1` (introducing commit `4330e3a`); `git log --all --oneline -- deploy.sh | wc -l = 0` — `deploy.sh` never tracked; the DEPLOY-WEBHOOK-TOKEN1 row's "Render auto-deploys on push" clause is an inapplicable conditional (Auto-Deploy Off per `CLAUDE.md:664`), not a false universal; Phase 0 missed the c3_run.txt traceback (probe-only, load succeeded), B8 asserted "cannot" without measurement (G2 then supplied one), and a G5 FAIL→PASS plus a doubled pre-boot were not explained in gates.txt; history rewrite OPEN with Van, architect recommends no rewrite. (2026-12-13)
- `claude/backlog.md` "**Added 2026-12-13 from the Render deploy of 2a31ec9**" — 4 finding rows (RENDER-DEPLOY-2a31ec9 ACCEPTED; CONTEST-TABLE-TWICE-OBS1; UNPINNED-DEPS-OBS1; LOAD-BACKFILL-OBS1) + 3 append-only amendments (GIT-PULL-REMOVE1 SHIPPED row and GIT-PULL-REMOVE1 queue row now carry "DEPLOYED to Render 2026-12-13, live 08:39:59 AM PST"; RENDER-CUTOVER row anchors to `2a31ec9` and lists the three architect-stated PA-cancellation conditions — (a) done at `095c478`, (b) done at `2a31ec9`, (c) DEPLOY-DOCS-RENDER1 open, not ruled). Headlines: Render deploy `dep-dcfckdutlv9c73d4ttsg` (Manually deployed, Duration 39.8s) on commit `2a31ec9`; checkout and `[BUILD-COMMIT]` both match full SHA; Python 3.13.18; start command `gunicorn --config cage_dynasty_web/gunicorn.conf.py --chdir cage_dynasty_web wsgi_render:application`; FULL fight engine (count 1), three `[IMPORT-PATH-PROOF]` lines under `/opt/render/project/src/`, `[SAVES-DIR] /var/data/saves env=set`, one "Booting worker", app lines before `Starting gunicorn`; whole-log grep returned 0 for warning/warn/error/Traceback/SECRET_KEY and 1 for fallback (that hit is inside the FULL-engine success line, not a warning); runtime evidence: 08:28 PST pre-deploy GET `/api/git-pull` returned `{"message":"invalid token","status":"error"}`, 08:45 PST post-deploy same URL returned the "Not Found" page; CONTEST-TABLE-TWICE-OBS1 reproduces locally in `outputs/git_pull_remove1/boot_post_stdout.txt`; requirements pin only `flask==3.1.3` and `gunicorn==23.0.0`, seven transitive deps unpinned; LOAD-BACKFILL-OBS1 observes `[NICKNAME BACKFILL]` and `Ship #48 backfill` fire on load, with save-state mutation NOT MEASURED. (2026-12-13)
- `claude/deploy_procedure_pa_v1_1.md` — PythonAnywhere deploy procedure v1.1, preserved byte-identical from `claude/deploy_procedure.md` as it stood at `5f2267c`; history, not procedure. (2026-12-13)
- `claude/render_deploy_2026-12-13_2a31ec9.md` — Render deploy of `2a31ec9` (GIT-PULL-REMOVE1): the stored log verbatim with its sha256, the dashboard header and Van's two browser readings; accepted on proof. First tracked Render deploy filing. (2026-12-13)
- `claude/backlog.md` "**Added 2026-12-13 from DEPLOY-DOCS-RENDER1**" — 3 rows (DEPLOY-DOCS-RENDER1 DONE; RENDER-LOAD-PATH-OBS1 ANSWERED; PA-CANCEL-READY) + append-only amendments to six rows (the DEPLOY-DOCS-RENDER1 queue row, RENDER-LOAD-PATH-OBS1, RENDER-CUTOVER, RENDER-DEPLOY-2a31ec9 ACCEPTED, and both DEPLOY-WEBHOOK-TOKEN1 rows). Headlines: `claude/deploy_procedure.md` v2.0 is the Render procedure of record, v1.1 preserved at `claude/deploy_procedure_pa_v1_1.md`; Van ruled 2026-12-13 that docs-only commits never deploy, that deploy evidence is filed in tracked files under `claude/`, and (as the architect seat reads his reply) that git history is not rewritten; no save-related write outside `SAVES_DIR` in a one-week probe, with the save route and autosave not exercised; the architect seat's three stated conditions for cancelling PythonAnywhere are met and the cancel is Van's to do. (2026-12-13)
- `claude/backlog.md` "**Added 2026-12-13 (midday) from the housekeeping pass**" — 5 rows (DOCS-DELEGATION1 DONE; PA-DISABLED; OLD-SAVE-LOADS-OBS2; DASH-WEEK6-OBS1; PROJECT-INSTRUCTIONS-PASTED) + append-only amendments to PA-CANCEL-READY and RENDER-CUTOVER, and to the deployment-target line in this file. Headlines: the architect seat may release docs-only commits and their push (commit `2040cfc`, Van's "agree" and "id say yes if you say yes"); Van disabled the PythonAnywhere web app and revoked its API token, the account was always free, and he ruled it stays disabled, not deleted; a save started before the `2a31ec9` deploy shows on the new code at Week 6 with the same balance, weekly cost and runway recorded on 2026-12-12; five dashboard observations with causes not measured; architect-seat statements about PythonAnywhere billing and removal filed FALSE AS WRITTEN. (2026-12-13)
- `claude/ladder1b_filing_2026-12-14.md` — LADDER1b filing (commits `816378f` + `a2f6120` + `9c26a8e`, pushed to origin/main 2026-12-14, not deployed): refactor pulls K/G draws into `draw_k`/`draw_g`; fix lifts K_EST creation rating to ≥ 80 (20/276 → 0 on 20 seeds) and adds an after-the-fact floor of 80 in the end-of-creation rating pass (changed 5 ratings in 20 seeds); feat moves starting popularity at world creation to rating-driven bands (cut-offs 80/70/58/52), replacement prospects unchanged. Five pinned arms re-pinned at `9c26a8e` (`claude/pinned_arm_baselines.md`); d20bc7c pins kept as superseded. Twelve report statements and seven architect-seat statements filed false or unsupported in section 8. All five pinned arms differ between the a2f6120 build and 9c26a8e (outputs/ladder1b_build/docs/_docs.txt, STEP 7). (2026-12-14)
- `claude/render_deploy_2026-12-14_fd0cf8f.md` — Render deploy of `fd0cf8f` (OVR-PURE1, WORLDGEN-LADDER1, LADDER1b live): the stored log verbatim with its sha256, the dashboard header and Van's week-0 reading; accepted on proof. Before reading not taken; existing-save check owed. Backlog rows added the same day: RENDER-DEPLOY-fd0cf8f ACCEPTED, WORLDGEN-CLEANUP1 with Van's rulings in his words, the standing rule on lazy or unintended code, SAVE-SLOTS-OBS1. (2026-12-14)
- `claude/worldgen_cleanup_c1_filing_2026-12-17.md` - WORLDGEN-CLEANUP1 commit 1 (slot label removed from fighter creation): what changed, Van's rulings in his words, measured before and after, what was not measured, statements filed false.
- `claude/worldgen_cleanup_c2_filing_2026-12-18.md` - WORLDGEN-CLEANUP1 commit 2 (`e48aea2` register, `a54e12c` rating is the result of the rolls): what changed, Van's rulings in his words, measured before and after, what was not measured, statements filed false.
- `claude/creation_bands_register.md` - every number that shapes a fighter at world creation and as a replacement prospect, produced by `tools/make_creation_register.py` from `cage_dynasty_web/creation_bands.py`. The `Ruled?` column is empty.
- `claude/render_deploy_2026-12-18_a2a84d6.md` - Render deploy of `a2a84d6` (WORLDGEN-CLEANUP1 commits 1, 2a and 2b live): Van's pasted log verbatim with its sha256, the prediction and his two week-0 readings; accepted on proof. Before reading not taken; existing-save check owed.
- `claude/stat_curve1_filing_2026-12-20.md` - STAT-CURVE1 (`60c9887`, stats above 90 count for half at creation): what changed, Van's ruling in his words, measured before and after, what was not measured, statements filed false (including the pytest gate that never exercised the web world creation).
- `claude/rankings_e_filing_2026-12-21.md` - RATING-RULER1 (`7c60573`), RANKINGS-E (`c56c0a6`) and LIVE-REST-LEAK1 (`0923caa`): the rating reader fix, simulated-year booking on the live rest rules, the rest handoff to live play, the card-builder leak; Van's rulings in his words, measured before and after, pins at all three commits, statements filed false.
- `claude/render_deploy_2026-12-20_a1b203c.md` - Render deploy of `a1b203c` (STAT-CURVE1 live): log gates pass, runtime reading not reported; the deploy log verbatim.
Detailed ship recaps from before 2026-05-23 live in `CLAUDE_archive.md`
at the project root. That file is for historical reference — Claude
Code does not auto-load it. Open it manually when researching past
ships' diagnosis details or architectural patterns.
