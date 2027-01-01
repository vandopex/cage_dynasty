# Deploy procedure — disk-canonical (v2.1, 2027-01-01, Render)

Supersedes v1.1 (PythonAnywhere), preserved byte-identical at
claude/deploy_procedure_pa_v1_1.md. Filings record what happened; this
file records what to do. Edit here, never in a filing. Each deploy
filing cites the version of this file it followed.

Ruled by Van 2026-12-13 (architect chat): the steps below; docs-only
commits never trigger a deploy; each deploy's evidence is filed in a
tracked file under claude/.

v2.1, 2027-01-01. Ruled by Van (architect chat), his words: 08:30 "you
can have render access, ive told you this." and 08:35 "cc can have
access. do not open enviroment. cc can deploy. i want it to." RULED: the
architect seat and cc may use Render; cc may deploy; nobody opens the
Render environment (no listing, reading or changing of environment
variables). NOT RULED: turning Auto-Deploy on; a deploy without a prompt
Van sent; rollbacks; any change to the log gates. Who does what in steps
6 and 7 below is the architect seat's arrangement under that ruling, not
Van's ruling, and he can overrule it. v2.0's text for the changed
lines: Host said "every deploy is a Manual Deploy by Van from the Render
dashboard. cc has no Render access. Every Render-side fact in a filing
is Van-reported and labelled so."; step 6 was Van's Manual Deploy; step
7 was Van saving the log.

## Host

Render web service `cage_dynasty`, https://cage-dynasty.onrender.com.
Auto-Deploy is Off. A deploy is triggered by cc through its Render
tool, and only as a step of a prompt Van sent that names the full SHA;
Van may still deploy by hand from the dashboard. The architect seat
reads Render (services, deploys, logs) and triggers nothing. Nobody
opens the Environment section or the environment variables. Every
Render-side fact in a filing says who read it: the architect seat from
Render, cc from Render, or Van-reported.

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
6. Deploy. cc triggers a deploy of newRender on the `cage_dynasty`
   service and records the deploy id, or Van: Render dashboard ->
   cage_dynasty -> Manual Deploy -> Deploy latest commit. cc does not
   clear the build cache, change a setting, or deploy any other commit.
7. Evidence. The architect seat reads the deploy record (id, status,
   trigger, commit, times) and the deploy log from its first line
   directly from Render, and stores the log unchanged with its sha256.
   cc's own account of the deploy is not evidence. If the architect
   seat cannot read Render, Van pastes the log from its first line and
   the dashboard header. Never the Environment section.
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
