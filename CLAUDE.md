> ARCHIVE SPLIT (2026-08-15, ARCHIVE-SPLIT commit). Closed-arc
> narratives, superseded measurement logs, and pure-provenance content
> live in `CLAUDE_archive.md` at repo root. This file (CLAUDE.md) holds
> only load-bearing rules and open work. Future sessions: MOVE, don't
> delete — if a section here becomes closed, relocate it byte-identical
> to the archive with a pointer here ONLY if something live references
> it by name. No merging, no rewording. If unsure whether to move:
> leave it here and flag it. Existing `## Archive` section at end of
> this file (older pre-existing scope) is unchanged.
> [2026-12-21, ARCHIVE5: the index that stood under `## Archive` moved verbatim to `claude/INDEX.md`, and five history blocks moved verbatim to `claude/claude_md_archive_2026d.md`. Each move left a pointer tagged `<!-- ARCHIVE5 -->`.]

## 🚨 CRITICAL — LIVE COMMENTARY FILE (read before any commentary work)

**Verified empirically 2026-07-07.** Under PA's actual wsgi.py sys.path
(`cage_dynasty_web/`, `systems/`, `narrative/`, `simulation/` — **NOT
repo root**), `from commentary import` at `fight_integration.py:140`
resolves to `narrative/commentary.py`, **NOT** the repo-root
`commentary.py`. The repo-root file is **dead-in-runtime** — PA never
loads it because repo root is not on sys.path.

- **Live commentary file on PA**: `narrative/commentary.py`
- **Dead-in-runtime**: repo-root `commentary.py`
<!-- ARCHIVE5 --> History (44 lines: how this was verified, the three commits that were once inert, the 2026-07-07 retarget `e1be619`, the 2026-07-19 check at HEAD) moved verbatim to `claude/claude_md_archive_2026d.md` §A.

## 🚨 ALSO — PA silent-fail feature losses (same root cause)
<!-- ARCHIVE5 --> PythonAnywhere-era body (22 lines) moved verbatim to `claude/claude_md_archive_2026d.md` §B. PythonAnywhere no longer serves the site. On Render the filed deploy logs print `injury system loaded from systems.injury`; coach save and restore on Render has not been measured.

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

<!-- ARCHIVE5 --> PythonAnywhere environment-variable block and its FALSE AS WRITTEN note (7 lines, measured 2026-12-12) moved verbatim to `claude/claude_md_archive_2026d.md` §C. PythonAnywhere no longer serves the site.

**Render environment** — names only, no values; from the Render deploy filings (RENDER-TRIAL1, RENDER-DEPLOY-095c478, RENDER-DEPLOY-2a31ec9). `SAVES_DIR` is set: the filed Render deploy logs print `[SAVES-DIR] /var/data/saves env=set`, on the 1 GB persistent disk mounted at `/var/data`. `SECRET_KEY`: INFERRED set — no fallback banner appears in the filed Render deploy logs. `LEGACY_CLAIM_TOKEN`: left unset by Van's 2026-12-12 ruling; not read off the dashboard. On Render the saves folder is `SAVES_DIR`, not `cage_dynasty_web/saves/` as written in this section, and the `ls -lt cage_dynasty_web/saves/...` check below is PA-era.

**Multiple saves per user** via the 5-slot + autosave system (Ship 2026-07-01). To
check current save state on any deploy: read the Save/Load page in-browser, or
`ls -lt cage_dynasty_web/saves/bridge_*_autosave.json` on the server for the most
recent by mtime. Do NOT hardcode a specific fighter name or save slot as "the"
active save — describe the mechanism, not the instance.

## Deploy workflow

**[SUPERSEDED 2026-12-13 — Render is the site of record. The procedure of record is `claude/deploy_procedure.md` v2.0 (Render); v1.1 (PythonAnywhere) is preserved byte-identical at `claude/deploy_procedure_pa_v1_1.md`. Every paragraph in this section that names PythonAnywhere, `deploy.sh`, the webhook, the PA API, the PA console or the PA log files is history, not procedure. Of the standing gates, G0 (template compile sweep) and G2 (mechanism recorded in every filing) remain; G1 (PA console CPU quota) is PA-only. Ruled by Van 2026-12-13: docs-only commits never trigger a deploy; each deploy's evidence is filed in a tracked file under `claude/` (`claude/render_deploy_<date>_<sha7>.md`).]**

<!-- ARCHIVE5 --> PythonAnywhere deploy mechanisms of record from 2026-07 to 2026-09 (30 lines) and the PythonAnywhere log-location notes (17 lines) moved verbatim to `claude/claude_md_archive_2026d.md` §D and §E. History, not procedure.

**Standing gates (2026-09-07 onward, before every deploy):**
- **G0. Template compile sweep** N/N clean required
  (`python3 -u claude/tools/template_compile_sweep.py` from repo root).
  Detail: `claude/interim_deploy_2026-09-07.md`.
- **G1. PA console CPU quota** 100 s/day (Hacker tier); console harness
  runs CPU-metered, web-app requests unmetered. N≥500-on-PA RETIRED
  (Van 2026-09-07). Detail: `claude/interim_deploy_2026-09-07.md`.
- **G2. Deploy mechanism recorded verbatim** in every deploy filing.
  Template: `claude/interim_deploy_2026-09-07.md`.

## Top-of-backlog

<!-- ARCHIVE3 --> The live backlog is `claude/backlog.md` (disk canonical, edited in place). Read it before scoping any docket. Moved verbatim from here at f9b1b8a (md5 0062f1d92a7116dead4842959130cc88, 524 lines).

Render runs `a087a5b` (accepted 2027-01-01 12:12 PST; the tracked filings for `14198c7` and `a087a5b` are owed; the last filed deploy is `claude/render_deploy_2026-12-31_9aa90b4.md`); OPENING-MONTH1 (weekly schedule, booker G, commits 2664c2b + e028cf1), EVENTS-FIX1 (`99e30dc`), NEWGAME-CLEAN1 (`b8dbbef`), DRAW-TITLE-DEFENSE-LIVE1 and DRAW-PAGES1 are live. MAIN-EVENT1 (`88f8607`, one main event and one co-main on every announced card, a non-title co-main is three rounds) is committed and its deploy is owed; cc deploys on a prompt Van sends (`claude/deploy_procedure.md` v2.1). Open: MAIN-EVENT1-H1 (proposed, not ruled) and PIN-RUNNER1 (backlog). Record: `claude/opening_month1_filing_2026-12-31.md`. Open from the deploys: EVENTS-PAGE-SEEN1 (backlog). Next: judges, then LABELS2 with START-GAME-DOUBLE-SUBMIT, TITLE-CARD1 (ruled, not built), CLAUDE-SLIM1, world generation, living roster.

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
- When a stage changes a dial, its Gate 0 lists every fixed threshold that reads a value the dial scales, and counts how often each threshold is crossed before and after (DIAL-DEPENDENTS-RULE1; Van, 2026-12-21: "lock it in."). Origin: C45 halved `damage_multiplier` and left the 12-damage knockdown line where it was; see `claude/ko_tko_filing_2026-12-21.md` §3.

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

<!-- ARCHIVE5 --> The C28 archive note and the nineteen `<!-- ARCHIVE2 -->` pointer lines into `claude/claude_md_archive_2026b.md` (28 lines) moved verbatim to `claude/INDEX.md`, section "Pointers moved from CLAUDE.md Key constants".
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

<!-- ARCHIVE5 --> The index of library files is `claude/INDEX.md` (103 lines moved verbatim from this section on 2026-12-21). Read it before looking for any filing, procedure, baseline or tool under `claude/`. A filing the index does not list is invisible to the next session: every new filing adds its line to `claude/INDEX.md`, not here.

Detailed ship recaps from before 2026-05-23 live in `CLAUDE_archive.md`
at the project root. That file is for historical reference — Claude
Code does not auto-load it. Open it manually when researching past
ships' diagnosis details or architectural patterns.
