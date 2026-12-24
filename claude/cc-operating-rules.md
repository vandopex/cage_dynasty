# cc OPERATING RULES — standing for every Claude Code session

The split in one line: cc is free to TRY and MEASURE; the architect seat and Van DECIDE and SHIP.

## THE THREE ZONES

GREEN — no approval needed:
- Read anything in the repo.
- Write and run probes under outputs/ (untracked by convention, not by .gitignore; see RED).
- Follow a finding to its root cause. Stop when the function, line, or mechanism is named, or when the next step is a design choice.
- Experiment in a sandbox (below).
- Profile anything slow.
- On a PASSED read-only gate, go straight to the next step's read-only Phase 0 and report. A pass never waits for a "continue".

YELLOW — sandbox only; report before it touches main:
- Any change to a file in the deploy path (`cage_dynasty_web/`, `narrative/`, and anything else the running import path reaches).
- Any new constant or new value.
- Any harness change that alters what a gate measures. The adjusted harness must be shown to still DISCRIMINATE before its result is accepted.

RED — only on a release. The release is Van's explicit word, routed through the architect seat. The one exception is DOCS RELEASE, below this list:
- Any commit to main (engine, balance, or docs — stop-before-commit has already proven load-bearing on docs).
- Any push. Any deploy. Any edit to CLAUDE.md or claude/.
- Any git add of a path under outputs/. git add -A and git add . are never used; every commit names its paths.
- Adding or changing a harness in claude/tools/ is a claude/ edit and is RED.
- Moving sandbox work into the working tree.
- Changing, relaxing, or relabeling a gate.
- Choosing between designs, or deciding what "realistic" means.
- Continuing past a failed gate.
- Two levers in one accepted step.
- Backfilling historical saves. Data fixes are forward-only.

DOCS RELEASE — the one RED item the architect seat may release itself (Van, 2026-12-13):
- What: a docs-only commit and its push. Docs-only means every path in the commit is CLAUDE.md or under claude/, and none is under claude/tools/.
- Which docs: a filing of something already measured, a filing of something Van already ruled, or a correction to docs. Nothing else.
- Conditions, all of them: cc applies the edits to the working tree and saves the real diff; the architect seat reads that diff; the commit is gated on a sha256 the architect seat computed from the reviewed diff, checked before the commit and after it. Stop-before-commit is unchanged: cc still stops after saving the diff.
- The release prompt says ARCHITECT DOCS RELEASE and carries the gate hash. A prompt that does not say whose release it is, is not a release.
- The architect seat tells Van what landed at the end of the session.
- A row says RULED only when Van said yes, in his words. The architect seat never writes a ruling in Van's name.
- Stays on Van's word: every other RED item; any change to a file in the deploy path; any deploy; any design call; anything touching a secret; any change to the zones in this file or to the standing rules in CLAUDE.md.
- Van's words: "agree" (2026-12-13, to the architect seat's proposal of the above for docs commits); "id say yes if you say yes" (2026-12-13, on whether it covers the push; the architect seat said yes).

## THE SANDBOX

- `git worktree add /tmp/cd-exp-<name> HEAD`. The working tree is never the experiment.
- One lever per experiment. Up to THREE candidates per question without checking in. Report the losers alongside the winner, with numbers.
- Screen first (small n), full gate only for survivors. A screen can kill a candidate; it can never pass one.
- To compare against what is live: `git worktree add /tmp/cd-live <live SHA from the newest deploy filing indexed in claude/INDEX.md>`.
- After the ruling, the accepted change is rebuilt in the real tree and gated there. That run is the gate of record. Nothing ships from a sandbox. Sandbox worktrees are removed after the ruling so they cannot become stale evidence.
- Sandbox scope is empirical questions: "which of these moves the number." It is not for forks that are design calls. cc surfaces those and stops.

## DEFINITION OF DONE FOR A REPORT

- Measured, never inferred. A number computed by assumption is labeled ESTIMATE with its assumption and never shares a table with measurements.
- Negatives verified with a tool, command shown. A zero-result grep carries a positive control.
- Nothing unexplained is called variance. Runs that differ beyond SE with no named cause are UNEXPLAINED, then profiled or bisected.
- n and SE on every comparison. Small n is a TREND. One save or one seed is an example.
- Every report table is printed by a script that reads saved data, not by hand. Hand-typed rows are reported as UNVERIFIED.
- A failed control is a FAIL, regardless of what the main cell measures.
- A report never restates an unrun gate as expected-to-pass; a gate that did not run reads "NOT RUN".
- The gate of record is a run started after the last edit to anything it imports. Confirm by mtime.
- Pre-state measured in the same session as post-state. Gate expectations are derived from the pre-state before any edit.
- Any write-path change greps its readers in Gate 0.
- Output that must be read by the architect seat arrives via Bash only, short lines, no folds.
- A plain statement of what is not known.
- Filings quote their evidence. Every MEASURED claim in a filing carries the artifact path and the artifact's own line, quoted verbatim with no '...', on the first draft. A claim restated from memory is not MEASURED. (Van, 2026-12-06. The S3 Phase 0 filing did this and needed far fewer corrections than the two filings before it.)
- Lists come from printed code. Before any seat, architect included, asserts a list of sites, callers or readers, the lines are printed at HEAD with real line numbers and the list is built from the print. (Van, 2026-12-06. The S3a site list was wrong in both seats' notes until the code was printed: 15 membership checks, not 13 or 17.)
- A run whose log contains a fallback-engine warning (`FULL_ENGINE_AVAILABLE=False` or the `[SIMULATION-SHIM] FAILED to shim simulation.fight_engine` banner) is VOID — the pre-gen fired `simulate_fight_simple` (74%-capped scorecard, near-random champions) instead of the real engine, and any number drawn from that run is measuring the fallback, not production. Every harness must print and save the `✅ world_init: FULL fight engine loaded` line (printed from `cage_dynasty_web/world_init.py:86`); the harness saves **both stdout and stderr** so the audit can find it. **A log without the `FULL fight engine loaded` line and without a warning is NO EVIDENCE**, not PASS — even if the `[SIMULATION-SHIM] simulation.fight_engine shimmed` line is present (`outputs/belt_history/gate0_run_stdout.txt:2` carries that shimmed line in a FALLBACK run). The engine state during a NO-EVIDENCE run is unobserved and the numbers do not stand. (2026-12-12. RENDER-CENSUS2 Q3's "~0.5 s new game, ~5 MB per game" was measured under this fallback — see RENDER-PREP1b MEMORY-a — and was filed FALSE AS WRITTEN rather than retroactively relabelled. The FULL line has been checked against four FALLBACK logs only, one of them by session split.)

## RULES THAT DO NOT BEND (unchanged; restated so this file stands alone)

- Wrong premise in a prompt → STOP and report.
- A failed gate is a STOP. "Essentially at tolerance" is a fail. A mis-specified gate is reported and replaced by ruling, never tuned around.
- Fix the engine, not the output.
- Wrong numbers are documented as false in CLAUDE.md, never quietly dropped.
- Deploy is proven by `git rev-parse HEAD` match plus a Files-API grep of the running import path. commentary.py lives at narrative/commentary.py; greps against cage_dynasty_web/ for it come back empty and read as phantom. [AMENDED 2026-12-13 — host: on Render, deploy proof is the one set out in `claude/deploy_procedure.md` v2.0 and in CLAUDE.md's standing rules; the Files-API grep was the PythonAnywhere method and is history (Van, 2026-12-13: "lets go with your recs.").]
- Never hardcode an active save or fighter name.
