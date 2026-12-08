# ODDS-REMOVE1 filing (2026-12-07)

Not deployed. PA at `e1a6288` (deploy #15). Local main at `7531221`.
## 1. Shipped

`outputs/odds_remove1/ship/08_commit.txt:46`:
> commit 75312212587a7bb9c034e4ea5e06c1ff481d0471

`outputs/odds_remove1/ship/08_commit.txt:62` → `1 file changed, 196 deletions(-)`.

Deleted: `_precompute_odds_for_fights` (method + 2 call sites),
`_compute_mc_odds_for_fight`, five `MC_ODDS_*` constants, four
`fight.get("mc_odds")` result-dict copies, top-level `import zlib`,
and the orphan `# ── MC ODDS (Phase 3 step 2) ──` section header.
Follow-up grep `outputs/odds_remove1/ship/07_followup.txt:31`:
> (no hits — PASS)

## 2. Gates

`outputs/odds_remove1/ship/07_followup.txt:141-175` is the PASS/FAIL table.
Header at L141, separator at L142, data rows **L143 to L175** inclusive
(**33 data rows**). First data row (`outputs/odds_remove1/ship/07_followup.txt:143`):
> 0  state (HEAD==origin==a0fec7f, clean)           | both a0fec7f, clean            | both a0fec7f, clean                            | PASS

Last data row (`outputs/odds_remove1/ship/07_followup.txt:175`):
> 5  worktree must-fail probe (carried from first run) | wt hashes MUST differ    | wt log 93fee8d4… ≠ pinned; wt snap c7197861… ≠ pinned; wt fight digest 6b7cfa5c… ≠ 7ea7f83c…; main tree untouched | PASS

All hash cells (offer+neg × snap/log/bal, ai40 snap) PASS byte-identical
to pinned. ai40 save cell FAIL as predicted: 332 keys, all `mc_odds`.
The wall-time summary at `outputs/odds_remove1/ship/07_followup.txt:179-181`
is a SEPARATE table printed below the PASS/FAIL table — not part of it.

Post-commit stripped-save gate, `outputs/odds_remove1/ship/08_commit.txt:20-25`:
> baseline mc_odds keys: 332
> stripped mc_odds keys: 0 (expect 0)
> wrote outputs/odds_remove1/ship/base_run1_noodds.save
>   sha256: 2c10d5af769dd35ee9e83500cdfcdaaea4c55aa70222cec6669891ef142b9e5e
>
> [gate] save cell: PASS  (noodds baseline == candidate after DATE scrub)

## 3. Measured

Zero readers. `outputs/odds_remove1/02_other_readers.txt:56-58`:
> ## Verdict
> mc_odds / p_f1 / p_f2 / n_sims produce ZERO hits in any rendering surface (static, templates, js, json loaders).
> Positive controls confirm grep reaches each directory. Zero readers outside game_bridge.py.

Wall time per week, `outputs/odds_remove1/ship/07_followup.txt:179-181`:
> offer | 280     | 8         | 35.0     | 14       | 8          | 1.75      | 20.0×
> neg   | 377     | 15        | 25.1     | 16       | 15         | 1.07      | 23.6×
> ai40  | (baseline frozen; not re-measured pre) | (40 weeks) | — | 22 | 40 | 0.55 | —

Sims per fight: adaptive. `cage_dynasty_web/game_bridge.py:1274-1277` at HEAD^ (lines deleted at 7531221; recovered via `git show 7531221^:cage_dynasty_web/game_bridge.py | sed -n '1274,1277p'`):
> MC_ODDS_N_BASE          = 50
> MC_ODDS_N_MAX           = 400
> MC_ODDS_BAND_LOW        = 0.35   # inside [BAND_LOW, BAND_HIGH] → escalate
> MC_ODDS_BAND_HIGH       = 0.65

50 base; escalate to 400 when the base win-prob lands in [0.35, 0.65].

## 4. Not measured

- Wall time on PA (local-only; PA at `e1a6288`).
- Any seed other than `20261114`; pinned at `outputs/ledger_s2_player_offer_run.py:10`:
> SEED = int(os.environ.get("LOJ_SEED", "20261114"))
- Pre-edit week time for the same arm ranged from about 13 s to 35 s
  across runs (`outputs/odds_census1/run_unpatched_v2.txt` vs
  `outputs/odds_remove1/ship/07_followup.txt`); cause not measured.

## 5. False as written

`outputs/week_speed1/REPORT.md:77-78`:
> Cumulative time on `_precompute_odds_for_fights` reaches 436.3 s —
> nearly the whole run — because it CALLS the engine (sim 64× via

The architect repeated the 64× figure to Van in thread, then corrected it
from the raw profile (6,064 engine calls across 64 fights) before
ODDS-CENSUS1 was written.

`outputs/week_speed1/REPORT.md:111-114` names "The three largest rows":
> 1. **Fight simulation (engine + integration): 48.6 %** (216.81 s).
> 2. **Everything else (stdlib + profile overhead): 43.2 %** (192.83 s).
> 3. **Commentary generation: 8.0 %** (35.75 s).

The odds step dominated at 436.3 s of 447.3 s cumulative
(`REPORT.md:21/77-81`). Not named as a row.

`outputs/odds_remove1/08_edit_list.md:18` + `outputs/odds_remove1/00_gate0_summary.md:102`:
> **Total net lines removed**: 193 (sum of column 3).
> Eleven line ranges in `cage_dynasty_web/game_bridge.py`, 193 lines removed.

Shipped commit removed **196** lines across **9** ranges (not 193, not
11). Delta: the architect prompt's "leave one blank line" at L3686-3688
added 1; follow-up orphan-header delete at L1258-1259 added 2. The
architect STEP 2 range list specified `L1260-1279` but excluded the
preceding section header `# ── MC ODDS (Phase 3 step 2) ──` — required
follow-up.

`outputs/development1/00_code_quote.md:3` + `outputs/development1/REPORT.md:3`:
> HEAD: ad297f6 (local). Notes are read-only; no edit.
> HEAD at run time: `ad297f6`. Seed 20261114, PYTHONHASHSEED=0, one

Both false. Tree was `a4dd7f0` throughout the DEVELOPMENT1 window.

## 6. Process notes

- Standing rule is foreground-only; neg pre-arm (step 1a) was elevated
  to background by the runtime despite the 600 s timeout flag.
- Commit `7531221` carried a `Co-Authored-By:` trailer cc added
  unprompted. `outputs/odds_remove1/ship/08_commit.txt:59`:
> Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>

## 7. Baselines (pinned, untracked, at `7531221`)

```
b1693d977bf6d66e57e747ae305e7939de0f26aff348c25dd4a90a08dfd0bef8  outputs/ledger_base_run2.log
b1af9332d1d92404000e1cbe4ea5910e37567a86bba03b151ccbd143ebddbdd4  outputs/ledger_base_run2.snap
528b1d390a7169d6760571447780cecd5840ccdf7b0f047745b651df038af215  outputs/ledger_base_run2.save
```
`run2.snap` byte-identical to `run1.snap`. `run2.save` differs from
`run1.save` only by the 332 removed `mc_odds` keys.

Player-arm saves `outputs/ledger_base_offer1.save` and
`outputs/ledger_base_neg1.save` were pinned PRE-ODDS-REMOVE1 (they
carry `mc_odds` keys the commit removed). They are superseded by
`outputs/ledger_base_offer2.save` and `outputs/ledger_base_neg2.save`
pinned at the METHOD-LABEL1 follow-up (`34b9cd0`).

## 8. Broken by this (outputs/ harnesses)

`grep -l '_precompute_odds\|_compute_mc_odds' outputs/*.py outputs/*/*.py outputs/*/*/*.py`
at `7531221` returns **33** files. Full list at
`outputs/odds_remove1/docs/01_evidence.txt`. All are outputs/ probes;
none loaded by the deploy path. Raise `AttributeError` if re-run. Not fixed.

## 9. Deploy

Not deployed. PA at `e1a6288` per `claude/deploy15_2026-12-06.md`. `7531221` is local + origin only.
