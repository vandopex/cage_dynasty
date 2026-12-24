# Deploy procedure — disk-canonical (v2.0, 2026-12-13, Render)

Supersedes v1.1 (PythonAnywhere), preserved byte-identical at
claude/deploy_procedure_pa_v1_1.md. Filings record what happened; this
file records what to do. Edit here, never in a filing. Each deploy
filing cites the version of this file it followed.

Ruled by Van 2026-12-13 (architect chat): the steps below; docs-only
commits never trigger a deploy; each deploy's evidence is filed in a
tracked file under claude/.

## Host

Render web service `cage_dynasty`, https://cage-dynasty.onrender.com.
Auto-Deploy is Off: every deploy is a Manual Deploy by Van from the
Render dashboard. cc has no Render access. Every Render-side fact in a
filing is Van-reported and labelled so.

## Inputs

* prevRender — full SHA Render is running, from the newest deploy filing.
* newRender — full SHA to deploy. Must equal `git ls-remote origin main`.

## Steps

1. Docs commit before deploy prep. The code commit and its docs filing
   are both on origin/main before anything else happens.
2. `git ls-remote origin main` == local `git rev-parse HEAD` == newRender,
   and no modified tracked paths. First line, no exceptions.
3. G0 template compile sweep: `python3 -u claude/tools/template_compile_sweep.py`
   from repo root, must return `N/N clean`.
4. Runtime set = `git diff --name-only prevRender..newRender` minus
   claude/ and *.md. If it is empty, STOP: docs-only, no deploy. Render
   stays behind main until the next code deploy, and that filing says so.
5. Prediction. Before the deploy, the architect seat gives Van one
   observable result the new code must produce and the old code cannot.
   Where the old behaviour is observable, Van records a "before" reading
   with its time. No prediction, no deploy.
6. Deploy. Van: Render dashboard -> cage_dynasty -> Manual Deploy ->
   Deploy latest commit.
7. Evidence. Van saves the deploy log from its first line (scroll to the
   top of the log before copying) and the dashboard header: deploy id,
   status, trigger, source. Never the Environment section. cc stores the
   log unchanged and records its sha256.
8. Log gates, each quoted by line number from the stored log:
   a. The checkout line carries the full newRender SHA.
   b. `[BUILD-COMMIT]` carries the same full SHA.
   c. The Python version line and the start command line, recorded.
   d. `world_init: FULL fight engine loaded` appears exactly once.
   e. Three `[IMPORT-PATH-PROOF]` lines: fight_engine and
      fight_integration under /opt/render/project/src/cage_dynasty_web/,
      commentary at /opt/render/project/src/narrative/commentary.py.
   f. `[SAVES-DIR] /var/data/saves env=set`.
   g. Exactly one `Booting worker` line, and the app's lines come before
      `Starting gunicorn`.
   h. Whole-log search, case-insensitive, for: warning, error, Traceback,
      SECRET_KEY, fallback. The only permitted hit is the word "fallback"
      inside the line at (d); that hit is also the control showing the
      search works.
   Any other result is a FAIL. A FAIL is never explained into a PASS.
9. Runtime evidence. Van's "after" reading matches the step 5 prediction
   and is taken after the log's "Your service is live" time.
10. Browser check: an existing save loads, plus a fresh save where the
    change calls for one. Owed if not performed, and the filing says so.
11. Not covered. The filing states plainly what this proof does not cover.
12. Filing: `claude/render_deploy_<date>_<sha7>.md`, tracked. It holds the
    stored log verbatim with its sha256, the dashboard header and Van's
    readings labelled Van-reported, the step 8 results, and step 11. It
    cites this file's version. The backlog row and the claude/INDEX.md index
    line point to it. Stop before commit, as for any docs.

## What this procedure cannot prove

Both SHA lines are Render reporting on itself. Nothing here hashes the
running files, as v1.1 step 8 did on PythonAnywhere. Steps 5 and 9 exist
to cover that gap. Recovery from a failed deploy (Render's rollback to a
previous deploy) has not been exercised as of v2.0.

## Dropped from v1.1 (PythonAnywhere only)

Console warm-check; PA API calls; server-side pull; the Files-API
ship-file hash gate; the respawn-window check; the error-log delta; the
100 s/day console CPU gate (CLAUDE.md G1); the root fight_engine.py ghost
tolerance.
