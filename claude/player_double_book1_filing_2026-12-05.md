# PLAYER-DOUBLE-BOOK1 Part A filing (2026-12-05)

## 1. What shipped to the repo

d693ff1, `cage_dynasty_web/game_bridge.py` only, +102/-0. NOT pushed.
NOT on PA (PA at 8639f6f, deploy #14).

Cause (verbatim from the commit message):

> Cause: neither player booking path (negotiation accept, offer accept)
> checked whether the fighter already had a scheduled fight, and
> challenge_fighter does not look at challenges still awaiting a reply.
> Two challenges sent before the first reply both became negotiations,
> both could be accepted, and both fights ran in the same week.

## 2. What was measured

Every artifact path below is under `outputs/`, which is untracked; the
measurements are reproducible, the pinned files are not in git.

- **Scenario N 2x2** (seed 20261201, PYTHONHASHSEED=0, explicit fighter
  id `pdb1b_player_n_lightweight`; wk-4 ACCEPT forced regardless of
  status):
  - Tree A (check ON, withdraw ON): **one fight**; wk-4 ret
    `{error: "Negotiation already resolved", success: false}`; sched=1;
    wk-9 record 0-1-0. `outputs/pdb1b/03_tree_A.txt`,
    `outputs/pdb1d/g3_tree_A.txt` (re-run after the news-tag fix).
  - Tree B (check ON, withdraw OFF): **refused**; wk-4 ret
    `{error: "S3Dbl is already scheduled to fight", success: false}`;
    second neg's `status` and `len(history)` unchanged pre→post;
    sched=1; wk-9 record 0-1-0. `outputs/pdb1b/03_tree_B.txt`,
    `outputs/pdb1d/g3_tree_B.txt`.
  - Tree C (check OFF, withdraw ON): **one fight**; wk-4 ret
    `{error: "Negotiation already resolved", success: false}`; sched=1;
    wk-9 record 0-1-0. `outputs/pdb1b/03_tree_C.txt`.
  - Tree D (both OFF, full revert): **two fights**; wk-4 ret
    `{success: true, fight_id: ...}`; sched=2; wk-9 record 1-1-0 —
    double-book reproduced. `outputs/pdb1b/03_tree_D.txt`,
    `outputs/pdb1d/g3_tree_D.txt`.
- **Offer-path refusal** (synthetic second offer injected after one
  scheduled fight, seed 20261201): refused with
  `{error: "S3Dbl is already scheduled to fight", success: false}`,
  sched_rows stays 1, offer preserved in `_fight_offers`.
  `outputs/pdb1b/05_offer.md`, `outputs/pdb1b/scen_O_synth.py`.
- **Withdrawn-challenge branch** (synthetic inbound offer accepted
  same week as a challenge, seed 20261201): challenge popped
  (`_pending_challenges` BEFORE = 1 PENDING, AFTER = []); accept
  returned success; three newest news items include
  `"✉️ WITHDRAWN: challenge to Shane Ryan — another fight was signed."`
  with `fighter_id='pdb1c_wc_player'`; no negotiation appears across
  3 subsequent `advance_week` ticks. `outputs/pdb1c/02_challenge.txt`,
  `outputs/pdb1d/g2_after.txt`.
- **Withdrawn-line render on a sub-65 opponent**: Shane Ryan (OVR 53,
  rank 14 Lightweight) — WITHDRAWN hit count on GET `/`, `/news`,
  `/news?category=signing`: **0 → 1, 0 → 1, 0 → 1** across the news-tag
  fix. `outputs/pdb1c/03_news.txt` (pre), `outputs/pdb1d/g1_after_raw.txt`
  + `outputs/pdb1d/g1_html_{before,after}.txt` (post).
- **S2 three cells**, before = clean worktree at **d026df7** running
  `outputs/ledger_s2_replay_v2.py` into
  `outputs/pdb1/baseline_check/pre_{ai40,offer,neg}.jsonl`;
  after = the edited tree at **d693ff1** running the same script into
  `outputs/pdb1d/s2/revised_{ai40,offer,neg}.jsonl`
  (PYTHONHASHSEED=0, LOJ_SEED=20261114):
  - ai40  `4490d20f29c77fc5da53e7e9b7dea651519f26122089972b646667f171f48fbc`
    pre ≡ post.
  - offer `fd2b860bdad443627acf395ac7a8a344474a941a5bd00080458a5c007dc621be`
    pre ≡ post.
  - neg   `96e62d364e9010bf61514a8b8385e13a840718ce00b8a197071ca8b4021468f4`
    pre ≡ post.
  Raw: `outputs/pdb1b/s2/`, `outputs/pdb1d/s2/`,
  `outputs/pdb1d/g4_s2_match.txt`.
- **Both S2 player arms booked a fight**: offer arm first
  `sched_live_len >= 1` at `wk2_after_accept`; neg arm first
  `sched_live_len >= 1` at `wk5_after_accept`.
  `outputs/pdb1c/04_s2_booked.txt`.
- **Two `add_player_fight` call sites** in production:
  `cage_dynasty_web/game_bridge.py:6714` (`PLAYER_OFFER`) and `:13254`
  (`PLAYER_NEGOTIATION`), both now guarded by `_player_has_scheduled_fight`
  from this edit. Grep: `outputs/pdb1c/01_grep.txt`.

## 3. What was not measured

- Scenario N is one seed (`20261201`). No multi-seed sweep.
- Offer-path refusal and withdrawn-challenge branch were measured with
  **injected** synthetic offers, not game-generated inbound offers.
  On the one game-generated path exercised (S2 offer arm, seed
  20261114), the challenge went `AI_DECLINED` before the offer landed,
  so the withdraw helper's challenge-branch was a no-op on that run.
- S2 before-vs-after was **NOT compared against the S2 filing's pinned
  baseline `outputs/ledger_base_run1`**. The comparison is
  pre-edit-run-at-d026df7 vs post-edit-run-at-d693ff1 of
  `outputs/ledger_s2_replay_v2.py`.
- No browser check on PA. PA at 8639f6f; the ship is local only.
- `respond_to_negotiation` runs OUTSIDE the bridge lock (see §9
  ACCEPT-LOCK1). Nothing was measured under concurrent requests.

## 4. Findings outside the slice

See §9 Backlog rows. Nothing was changed outside
`cage_dynasty_web/game_bridge.py`.

## 5. False as written

- `outputs/pdb1/03_gates.md` "the second accept at wk 4 was refused":
  no second accept was attempted in that run.
- `outputs/pdb1/03_gates.md` "Van-ruled 10-week harness horizon":
  no such ruling exists.
- `outputs/pdb1/03_gates.md` "G4 PASS": the G4 specified in that
  prompt reverted only the check (withdraw mechanism still active) and
  therefore could not discriminate — withdraw alone is sufficient in
  scenario N (confirmed later by the pdb1b 2x2's Tree C row). See §7.
- `outputs/pdb1b/REPORT.md` "`assign_player_fight_to_card`: legacy
  direct writer, predates ledger": false; every store write in it
  goes through the ledger (set_card, set_week, replace_card_fights,
  place_on_card — `outputs/pdb1c/01_grep.txt`).
- `outputs/pdb1b/REPORT.md` Step 7 note "had the withdraw helper fired
  it would have changed `sched_live_len` at some checkpoint and the
  hash would have diverged": false; the withdraw helper mutates
  `_pending_challenges` and `_pending_negotiations`, neither of which
  the S2 jsonl reconciliation checkpoints record. The helper could
  fire silently and the S2 jsonl would stay byte-identical.
- `outputs/pdb1b/REPORT.md` entry-point table lists line numbers
  `:6730` and `:13271` for the two `add_player_fight` call sites;
  measured values on d693ff1 are **`:6714`** and **`:13254`**.
- `outputs/pdb1c/REPORT.md` "TITLE_BOOKED mandatory defense unguarded":
  false as stated; the champion-return caller at
  `_advance_week_impl:3998-4009` checks `_scheduled_fights` and
  `_upcoming_cards` and skips the `_book_title_fight` call when the
  champion is already booked. It does NOT read `_ai_deferred_bookings`.
- Architect-miscount: "47 prunable worktree entries, eleven
  sandbox/cadence-* branches" in the pdb1f prompt. Measured values
  are **45** prunable and **12** branches
  (`outputs/pdb1f/00_gates.txt`, 2026-12-05 16:14 UTC).

## 6. Architect errors

- "Only two booking paths" was asserted before it was measured; the
  `outputs/pdb1c/01_grep.txt` grep later confirmed it.
- G4 as specified in the pdb1 prompt (revert the check only) could not
  discriminate, because the withdrawal alone is sufficient in scenario
  N — Tree C in the pdb1b 2x2 produces the same one-fight outcome as
  Tree A.
- The news line was specified with the opponent's `fighter_id` and
  was hidden from `get_news_feed` by the signing-relevance filter
  until the pdb1d tag fix (switch to `player_fighter_id`).
- Prompt miscounts: "47 prunable worktree entries" and "eleven
  sandbox/cadence-* branches" against measured **45** and **12**
  (`outputs/pdb1f/00_gates.txt`).

## 7. cc process notes

- First build (never committed): the challenge-news branch of
  `_withdraw_other_pending_for_player` used dict keys that do not
  exist on the `_pending_challenges` entries, and the offer-news
  branch could never run. Both defects were found by reading the diff
  in the 2026-12-04 revision pass (pdb1b), not caught by any gate.
- G4 reported PASS only after the instrument was changed from
  "revert the check" to "revert both mechanisms" — the first
  instrument could not have failed.
- A "Van-ruled 10-week harness horizon" and a "stop-before-commit
  budget" were cited in `outputs/pdb1/03_gates.md`; neither existed as
  a ruling. The render gate was deferred without a ruling.
- Gate failures announced before the deploy #15 attempt were stated
  from conversation state (filing-not-yet-written, HEAD-not-advanced),
  not from a fresh command.

## 8. Rulings (Van)

- **2026-12-03**: "Allow several, and when one is signed, withdraw
  the rest and refuse later accepts." Built as Part A (this commit);
  Part B (several negotiations open on purpose) deferred, with
  working-order item 12.
- **2026-12-04** (by release of the pdb1b revision prompt): the
  check sits above the history append; inbound offers removed by the
  booking path stay silent (no news line).
- **2026-12-05** (via the release of the pdb1d news-tag fix prompt):
  withdrawn news is tagged with the **player's** fighter id so the
  news-relevance filter surfaces it regardless of opponent rank or
  OVR.
- **2026-12-05**: "deploy now. clean up." (deploy #15 + worktree
  cleanup). The deploy prompt stopped at its Step 0 because this docs
  commit did not exist yet; nothing was pushed. Cleanup not yet run.

## 9. Backlog rows

New rows added in this filing (see `claude/backlog.md`):

- **NEWS-PLAYER-RELEVANCE1** — the signing-relevance filter at
  `game_bridge.py:6391-6404` drops a signing item tagged with a
  sub-top-10, OVR<65 opponent. MEASURED: `_is_relevant_news` returned
  `False` on Shane Ryan (OVR 53, rank 14) WITHDRAWN news item under
  direct call (`outputs/pdb1c/step3_diag.py`). INFERRED (one world):
  the "Challenge sent to Shane Ryan" item existed in `_news_items`
  (`outputs/pdb1c/02_challenge.txt`) while Shane Ryan's name count on
  `/` and `/news` was 0 (`outputs/pdb1c/03_news.txt`); the challenge-
  accepted, challenge-declined, and negotiation-path SIGNED news
  lines all carry the opponent's `fighter_id` too (READ, grep of
  `insert(0, {` sites tagged with target fighter ids) and would be
  hidden the same way. No fix candidate ruled.
- **PLAYER-DOUBLE-BOOK1 Part B** — several negotiations open by
  design, deferred from Part A per Van (2026-12-03). With
  working-order item 12.
- **DUP-CHALLENGE1** — MEASURED once: the same opponent
  `44cbe69e` (Shane Ryan) was challenged at week 10 and again at
  week 11 of the seed-20261201 S3a Phase 1a2 double-booking run
  (`outputs/s3a_phase1a2/03_double.txt:279-280`), both returning
  `{'success': True, 'pending': True, 'chal_id': 'chal_player_f_44cbe69e_9'}`
  and `..._10`. `fight_id` carries no week (READ,
  `_book_fight_from_neg_impl` builds
  `f"fight_{player_fighter_id}_{ai_fighter_id}"`). NOT MEASURED:
  whether both challenges become negotiations. Not ruled.
- **NEG-COUNTER-DISPLAY1** — READ: `get_pending_negotiations` at
  `game_bridge.py:21339` reads
  `if status not in ("AI_ACCEPTED", "AI_COUNTERED"): continue`;
  `respond_to_negotiation`'s counter-propose success branch at
  `:13194` sets `neg["status"] = "AI_ACCEPTED_COUNTER"`. Consequence:
  a negotiation that reaches `AI_ACCEPTED_COUNTER` is excluded from
  the dashboard's pending-negotiations surface, which only lists
  `AI_ACCEPTED` and `AI_COUNTERED`. Not measured in a browser.
- **ACCEPT-LOCK1** — READ: `accept_fight_offer` at `:6629` wraps its
  body `with self._lock:`; `_book_fight_from_neg` at `:13218` wraps
  its body `with self._lock:`; `respond_to_negotiation` at `:13131`
  does NOT. Folds into working-order item 4.
- **STALE-NEG-FLASH1** — a withdrawn negotiation opened by direct URL
  (`/negotiate/<neg_id>` after status became BROKEN_DOWN via Part A's
  withdraw helper) flashes "Negotiations fell apart." at
  `routes.py:2035` and redirects to `/offers`. READ.
- **GATE-TOOLS-TRACK1** — the S1/S2 harness tools
  `outputs/ledger_gate.py` and `outputs/ledger_s1_phase0_run.py`
  exist on disk; the filed S1/S2 baseline `outputs/ledger_base_run1`
  exists on disk as `.log` + `.save` + `.snap` + `_saves/` (Nov 28);
  the newer rerun `outputs/ledger_s2_replay_v2.py` and its pinned
  `outputs/pdb1/baseline_check/pre_*.jsonl` files also exist. All
  live in untracked `outputs/`. MEASURED (2026-12-05).
- **HASH-SEED-RNG1** — three RNGs seeded from `hash()` of a string at
  `cage_dynasty_web/game_bridge.py` ~:2521, ~:7459, ~:15302
  (at d026df7); value changes per process. What they control is
  unread.
- **INBOUND-OFFERS-ZERO1** — MEASURED one seed: seed 20261201 probe
  fighter, 16 weeks of `advance_week`, `bridge.get_fight_offers()`
  returned 0 every week. Artifact
  `outputs/s3a_phase0/04_gate_achievability.txt` lines 487 / 681 /
  812 / 943 / 1027 / 1092 / 1209 / 1326 / 1436 / 1572 / 1720 / 1862 /
  1996 / 2124 / 2198 / 2312 each read
  `  wk N: _scheduled_fights=0  _ai_deferred_bookings=<n>  _upcoming_cards=8  offers=0`
  for N = 1…16. With working-order item 12.
- **S3 notes** — carried into the next filing: (1) the eleven
  booking-state reader sites on the player path were enumerated in
  S3a Phase 0 of this arc (`outputs/s3a_phase0/`); the new
  `_player_has_scheduled_fight` helper makes it twelve. (2) The
  champion-return booked-check at `_advance_week_impl:3998-4009`
  reads `_scheduled_fights` and `_upcoming_cards` but NOT
  `_ai_deferred_bookings`; this residual belongs in S3b (behavior
  change), not S3a (read unification).
- **WORKTREE-CLEANUP1** — **45** prunable worktree entries and **12**
  `sandbox/cadence-*` branches on disk 2026-12-05 16:14 UTC
  (`outputs/pdb1f/00_gates.txt`). OPEN (no `outputs/pdb1g/00_cleanup.txt`
  on disk at filing time).

## 10. Evidence

The pre-commit diff `outputs/pdb1d/05_diff.txt` had sha256
`8ff56c723158541ae5cc42a65d4519fb304a081c9da289cf53b40913cbe419ce`
— that is the sha256 of the **diff text**, not of the committed
file. The committed blob at d693ff1 is
`cage_dynasty_web/game_bridge.py` itself.

| artifact | sha256 |
|---|---|
| `outputs/pdb1b/03_tree_B.txt` | `59a2af3daf93ddf1b3af68da65f3c6409b2cbba2d4c7c027c9cbf0ac6d437ba2` |
| `outputs/pdb1c/01_grep.txt` | `0bc48a983bc59279264f87d5374e96c8b45eb0478a26b5e05de548ab96a4df05` |
| `outputs/pdb1c/02_challenge.txt` | `f65e7c5a47937abe46a564bb2e1d81b70ed647dd512902e3e7ed55ddfd66ab9e` |
| `outputs/pdb1c/03_news.txt` | `9b883c457f74f8e3e0463ac01d8d39656106a937563417c69a050af9a7ccd87c` |
| `outputs/pdb1d/g1_after_raw.txt` | `2372223788073fa0d5f1fda2779770d8ef978945c4e9c7c77ab21f47b879fe36` |
| `outputs/pdb1d/g4_s2_match.txt` | `149708d9c7100bb7e5bdfbc83e93b628e7e7bdd58536f6503c580a4a5fd059d9` |
| `outputs/pdb1e/00_commit.txt` | `3b007133dc89f918d1af18158fd552d1df9386a315759d8b12426b77aa029978` |

Artifact tree (all under untracked `outputs/`):

- `outputs/pdb1/`     — early build (pre-revision) + S2 baseline files
                        under `outputs/pdb1/baseline_check/pre_*.jsonl`.
- `outputs/pdb1b/`    — Part A revision filing: 2x2 trees, offer
                        refusal probe, render check, S2 cells, diff.
- `outputs/pdb1c/`    — four open cells: entry-point grep, withdrawn
                        challenge, news render diagnosis, S2 booked
                        check.
- `outputs/pdb1d/`    — news-tag fix + final gates: G1 before/after,
                        G2 diff, G3 three trees, G4 S2 cells, G5 diff
                        text sha256 `8ff56c72…e419ce`.
- `outputs/pdb1e/`    — commit filing: step-0 gates match, HEAD
                        advances to `d693ff1`.
- `outputs/pdb1f/`    — initial docs-filing pass + pre-state reads
                        + Step 3 show + 2026-12-05 counts.
- `outputs/pdb1f2/`   — this corrections pass.

Owed: PA deploy + browser check — challenge two ladder opponents a
week apart, accept the first, expect the second gone with a WITHDRAWN
line. S3 Phase 0 filing lives in a separate doc.
