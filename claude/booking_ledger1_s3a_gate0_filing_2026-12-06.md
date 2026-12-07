# BOOKING-LEDGER1 S3a Gate 0 filing (2026-12-06, DRAFT)

Read-only Phase 0 gate for S3a LEDGER-ASK reroute. No code shipped;
nothing committed by this filing. Written at HEAD a4dd7f0 (docs
`a4dd7f0 DOCS: post deploy #15 handoff` — no code touched since
d693ff1). Every MEASURED claim carries the artifact path and the
quoted line. Rows tagged MEASURED or INFERRED.

## 1. What shipped to the repo

Nothing. Three baselines pinned to disk this gate (copies of unedited
tree runs):

| arm   | log file                              | snap file                             | bal file                              |
|---|---|---|---|
| ai40  | `outputs/ledger_base_run1.log`         | `outputs/ledger_base_run1.snap`        | n/a                                    |
| offer | `outputs/ledger_base_offer1.log` (NEW) | `outputs/ledger_base_offer1.snap` (NEW)| `outputs/ledger_base_offer1.bal` (NEW) |
| neg   | `outputs/ledger_base_neg1.log` (NEW)   | `outputs/ledger_base_neg1.snap` (NEW)  | `outputs/ledger_base_neg1.bal` (NEW)   |

## 2. What was measured

### 2.1 Per-arm baseline comparison (MEASURED)

| arm    | pinned (S2 filing, exact string)       | measured (this gate, full sha256)                                        | basis |
|---|---|---|---|
| ai40   | snap `b1af9332...ddbdd4` (prefix...suffix, as filed) | `b1af9332d1d92404000e1cbe4ea5910e37567a86bba03b151ccbd143ebddbdd4` | `ledger_gate.py PASS all 3 cells` (`outputs/s3a_gate0/final/01_provenance.txt`) |
| offer  | snap `86e9f62e...` (prefix only, as filed)          | `86e9f62e5b7e82f77c53a53d9ee7e1d9d2fe933bdbc679dd02e23fa2da3ce7b8` | sha256 prefix MATCH |
| neg    | snap `6c1a2084...` (prefix only, as filed)          | `6c1a20843061308e59b2d376ae0b849d95cb7b62550bb874daf39a2bb4e33957` | sha256 prefix MATCH |

AI-only baseline provenance — `claude/booking_ledger1_s2_filing_2026-11-30.md:47-50`:
> 1. AI-only, 40 weeks, against the pinned S1 baseline
>    (outputs/ledger_base_run1, script sha256 9bf90a2b...704e): log, 41
>    weekly snapshots (sha256 b1af9332...ddbdd4) and week-40 save identical,
>    three cells of outputs/ledger_gate.py.

Player-arm baseline provenance — `claude/booking_ledger1_s2_filing_2026-11-30.md:58-61`:
> 3. Player arm baseline (before the edit): the scripted offer run and the
>    scripted negotiation run each repeat exactly, run to run. Logs
>    identical; full-dict snapshots identical (offer sha256 86e9f62e...,
>    negotiation 6c1a2084...); saves equal with wall-clock keys ignored.

S1 baseline per L47 (quoted above); S1 is commit 8c4d6ce per L4-5
(quote kept) — `claude/booking_ledger1_s2_filing_2026-11-30.md:4-5`:
> Code commit: ad297f674d1bd93155b8fd509429ac96039fc6e3. Previous
> code commit: 8c4d6ce (S1).

### 2.2 Call-count table (MEASURED, sys.setprofile; `outputs/s3a_gate0/close/03_call_counts.txt`)

| function                        | offer | neg | ai40 |
|---|---:|---:|---:|
| `_player_has_scheduled_fight`   |     1 |   1 |    0 |
| `_preview_vacant_title_contenders` | 0 |   0 |    0 |
| `_advance_week_impl`            |     8 |  15 |   40 |
| `_expire_stale_offers`          |     8 |  15 |   40 |
| `_maybe_generate_inbound_offers`|     8 |  15 |   40 |
| `_advance_maintenance_week`     |     8 |  15 |   40 |
| `_fight_acceptance_probability` |     0 |   0 |    0 |
| `challenge_fighter`             |     1 |   3 |    0 |
| `_build_card_for_week`          |    44 |  73 |  185 |
| `initialize_card_pipeline`      |     1 |   1 |    1 |
| `get_division_fight_board`      |     0 |   0 |    0 |
| `routes/fight_offers`           |     0 |   0 |    0 |
| `routes/division_ladder`        |     0 |   0 |    0 |
| `routes/negotiation`            |     0 |   0 |    0 |

### 2.3 Site coverage: 7 of 15 S3A-MEMBERSHIP sites exercised across the three arms

The sites that fired at least once: `_player_has_scheduled_fight`
(1), `_advance_week_impl` function (3+4 in call count; but Slice-4
and Slice-2 line ranges 0 hits — see §3), `_expire_stale_offers`
(5), `_maybe_generate_inbound_offers` (6), `_advance_maintenance_week`
(7), `challenge_fighter` (9), `_build_card_for_week` all_booked (10),
`initialize_card_pipeline` (11). That is **7 distinct sites** whose
enclosing function fired. Sites 2 (`_preview_vacant_title_contenders`),
3 (Slice-4 within `_advance_week_impl` line range),
4 (Slice-2 within `_advance_week_impl` line range),
8 (`_fight_acceptance_probability`), 12 and 13
(`get_division_fight_board` — see §4), 14 (`routes/fight_offers`),
15 (`routes/negotiation`) did NOT fire in any arm.

### 2.4 Empty-id verdicts per site

| site | id tested              | can id be '' or None? | basis |
|---|---|---|---|
| 1  `_player_has_scheduled_fight`        | `player_fighter_id`      | NEVER-EMPTY at compare (guard at `game_bridge.py:6560-6561 if not player_fighter_id: return False`) | MEASURED (quoted line) |
| 2  `_preview_vacant_title_contenders`   | `_ftr.fighter_id`        | NEVER-EMPTY (produced by `get_fighter(_fid)`); SET CAN CONTAIN '' (defaults at `:6791/6795/6800`) | MEASURED (quoted lines) |
| 3  `_advance_week_impl` Slice-4         | `_fid_s4` (champion_hold key) | NEVER-EMPTY (dict key from `self._champion_holds`) | INFERRED (dict keys are never '' or None in practice) |
| 4  `_advance_week_impl` Slice-2         | `_ftr.fighter_id`        | NEVER-EMPTY; SET CAN CONTAIN '' (defaults at `:4093/4097`) | MEASURED |
| 5  `_expire_stale_offers`               | `o.fighter_id` (offer)   | **SET CAN CONTAIN None** — `sf.get('fighter1_id')` / `sf.get('fighter2_id')` at `game_bridge.py:4525-4526` have NO DEFAULT | MEASURED (quoted lines) |
| 6  `_maybe_generate_inbound_offers`     | `pf.fighter_id`          | NEVER-EMPTY (player fighter UUID); SET CAN CONTAIN '' (defaults at `:4611-4612`) | MEASURED |
| 7  `_advance_maintenance_week`          | `f.fighter_id`           | **SET CAN CONTAIN None** — `sf.get('fighter1_id') for sf in _scheduled_fights` at `game_bridge.py:11577-11578` NO DEFAULT | MEASURED (quoted lines) |
| 8  `_fight_acceptance_probability`      | `target_id` (param)      | NEVER-EMPTY (caller `game_bridge.py:12742 self._fight_acceptance_probability(neg["player_fighter_id"], neg["ai_fighter_id"])` — bracket access, KeyError if missing) | MEASURED |
| 9  `challenge_fighter`                  | `player_fighter_id`, `target_fighter_id` (params) | NEVER-EMPTY at compare (callers: `routes.py:1999 bridge.challenge_fighter(player_fighter_id, target_id)` via Flask URL params, and `game_bridge.py:12957 self.challenge_fighter(challenger_id, opponent_id)` from `initiate_challenge`). Neither caller has a quoted guard against empty ids; the typed-str contract is relied on. | INFERRED |
| 10 `_build_card_for_week` all_booked    | `f.fighter_id` (opponent) | NEVER-EMPTY; SET CAN CONTAIN '' (defaults at `:16487-16496`) | MEASURED |
| 11 `initialize_card_pipeline`           | `f.fighter_id` (various) | NEVER-EMPTY (fighter objects); SET CAN CONTAIN '' (defaults at `:16938-16939`) | MEASURED |
| 12 `get_division_fight_board` player    | `fighter_id` (param)     | DEAD FUNCTION — zero callers (§4 below); NEVER-EMPTY is vacuous | MEASURED |
| 13 `get_division_fight_board` opp       | `fid` (from `division.rankings[:15]` at `:19167`) | NEVER-EMPTY (rankings are fighter_id strings); SAME DEAD-FUNCTION caveat | INFERRED |
| 14 `routes/fight_offers` _booked_fids   | `fighter.fighter_id`     | NEVER-EMPTY at compare; **SET CAN CONTAIN None** — `_sf.get('fighter1_id')` at `routes.py:1058-1060` NO DEFAULT | MEASURED (quoted line) |
| 15 `routes/negotiation`                 | `ai_fighter_id`          | NEVER-EMPTY at compare (guard at `routes.py:2028 if not status or not player_fighter_id or not ai_fighter_id: redirect`) | MEASURED |

**Note (PROPOSED, NOT RULED)**: SET-CAN-CONTAIN-None is distinct from
TESTED-id-never-empty. The proposed `booked_ids(*, player, cards, queue)`
returns a set that excludes `''` and `None`; sites 5, 7, and 14
currently add `None` into the set via `sf.get` with no default. S3a
must either drop them at build time (change the set) or document
that `None in set` is benign because the tested id is always a real
UUID. The empty-id-exclusion rule depends on rows **3** (champion-
hold key — INFERRED never empty in practice, not empirically measured)
and **13** (division.rankings — INFERRED never empty in practice);
both must be held true for the exclusion to be safe.

## 3. What was not measured

- Ladder on the REAL route (`routes.py:1587 division_ladder`): only
  the Phase 0 replica was measured (`outputs/s3_phase0/04_ladder_measure.txt`).
  The replica copies the same code path the real route runs (§2 of
  `outputs/s3a_gate0/filing/02_ladder.txt`); the real route under
  Flask was not test-client-driven in this gate.
- Sites 2, 3, 4, 8, 14, 15 UNDER EXECUTION: all show 0 hits. The
  harness paths that would force them (champion-hold return,
  champion vacate, Flask routes) were not driven.
- ai40 Slice-4 and Slice-2 line-level hits: INFERRED 0 from
  `grep -c 'SLICE 4\|VACATED\|MANDATORY DEFENSE\|VACANT TITLE' outputs/s3a_gate0/run/ai40.log` = 0 trigger events.
- `booking_ledger` import path on PA (handoff §8 item 2): not emitted
  as `[IMPORT-PATH-PROOF]`.
- Multi-world equivalence for S1/S2: still one seed (20261114).

## 4. Findings outside the slice

### 4.1 `get_division_fight_board` has zero callers

`grep -rn 'get_division_fight_board\|division_fight_board' cage_dynasty_web/ narrative/`
returns a single line:

```
cage_dynasty_web/game_bridge.py:19137:    def get_division_fight_board(self, fighter_id: str) -> Optional[Dict[str, Any]]:
```

The function is dead code. Sites 12 and 13 (the two membership
expressions inside it) are consequently never executed in live play.
The three-arm call-count table shows 0 for all three arms,
consistent.

### 4.2 Offer-arm observation: an opponent carded on an AI week can be inbound-offered

`outputs/s3a_gate0/run/offer.log:700`:
```
[PP-C6] wk2 offer=inbound_96427893-8db_2_86cc36a7 opp=86cc36a7 on_card_wk=7 on_card_fid=fight_7_43ca95e3_86cc36a7 in_queue_fid=None
```

Travis Grant (`86cc36a7`) was on the AI week-7 card when the inbound
offer surfaced. `_maybe_generate_inbound_offers:4666-4685` excludes
by `scheduled_fids` (player store, built at `:4609-4612`) and by
`_is_available` (reads `_overseas_trips`, `_fighter_cooldowns`,
`_fighter_signing_available`). No line tests `_upcoming_cards` or
`_ai_deferred_bookings`. **See OFFER-BOOKED-OPP1 (working-order
item 8).** Measured once, seed 20261114.

### 4.3 LADDER-QUEUE-BLIND1 stands

The Phase 0 replica at `outputs/s3_phase0/04_ladder_measure.py:69-99`
copies the real route's availability logic verbatim — not the dead
`get_division_fight_board`. Two matching line pairs between the
real route (`cage_dynasty_web/routes.py:1618-1645`) and the replica
(`outputs/s3_phase0/04_ladder_measure.py:69-99`):

```
routes.py:1622  for sf in bridge.get_scheduled_fights():
replica    :75  for sf in bridge.get_scheduled_fights():

routes.py:1635  for wk, card in bridge._upcoming_cards.items():
replica    :81  for wk, card in bridge._upcoming_cards.items():
```

Phase 0's measurement (17 fighters available-while-booked across
6 of 9 cells on Lightweight at weeks 8/12/16 × seeds 20261201/02/03,
all 17 overlap entries tagged `['_ai_deferred_bookings']`) is a
measurement of the real route's LOGIC. The gap it exposes — the
ladder consults `_scheduled_fights` + `_upcoming_cards` but NOT
`_ai_deferred_bookings` — is the real route's gap. LADDER-QUEUE-BLIND1
stands.

### 4.4 Lewis Hardy challenge resolution emits news but not stdout

`outputs/s3a_gate0/run/offer.log:269` shows `chal_96427893_e1afdbc4_0`
created at wk 0; `offer.log:505` shows `_pending_challenges=0` at
wk 1 with no stdout line in between. Two wk 0-1 news items quoted
in `outputs/s3a_gate0/final/06_news.txt` (sourced from the save
produced by the offer v2 run):
```
{'headline': '⏳ Challenge sent to Lewis Hardy — waiting for their response.',
 'category': 'signing', 'week': 0, 'fighter_id': 'e1afdbc4'}
{'headline': "❌ Lewis Hardy doesn't think the timing is right. Your challenge was declined.",
 'category': 'signing', 'week': 1, 'fighter_id': 'e1afdbc4'}
```

The DECLINED branch at `game_bridge.py:21304-21310` inserts the ❌
item into `_news_items`. Nothing prints to stdout — the architect's
"no log line" observation is explained.

## 5. False as written

- **"fifteen membership checks"** (handoff `claude/handoff_post_deploy15.md`
  §4.1/§4.2 — architect summary; Phase 0 filing
  `claude/booking_ledger1_s3_phase0_filing_2026-12-06.md §9`): the
  count is INCOMPLETE as of this filing. Two additional sites
  were found in the 12-JUDGMENT recount: `game_bridge.py:7175`
  (`fight_camp_active` any-test) and `game_bridge.py:19816`
  (retire guard — `has a scheduled fight`), both S3A-MEMBERSHIP.
  Arithmetic: **15 filed + :7175 + :19816 = 17; minus dead sites
  12/13 (`get_division_fight_board`, zero callers) = 15 live S3A
  expressions at HEAD a4dd7f0.** Note: `routes.py:3329-3330` was
  NEVER in the fifteen (the original filing list; `outputs/s3a_gate0/final/03_recount.txt`
  temporarily miscounted it as fighter-id membership in the
  33-row Not-Classified recount — it is a fight-id set, not a
  booked check; retracted here).
- **cc's earlier neg arm DIFFER reading** (`outputs/s3a_gate0/04b_gate_ai40.txt`
  then superseded at `outputs/s3a_gate0/close/02_baseline.txt` §2b):
  the 15:46 shasum of `outputs/s3a_gate0/run/neg.snap` returned
  `1950f570ca6704a7…`, a partial-file hash sampled during the first
  neg run's write. The file completed at 15:50 and hashes
  `6c1a20843061308e…`, matching the pinned baseline. The earlier
  DIFFER verdict is retracted.
- **Architect's inference that Part A would change the scripted
  arms**: offer and neg both MATCH the pinned pre-Part-A baselines
  (shas `86e9f62e…` and `6c1a2084…`). Part A does not shift the
  journal / snap / save bytes on either scripted arm.
- **cc's Step 3 tallies in `05_report.txt`**: the 9/4/9 counts in
  the "Not Classified re-review" section were approximate; the
  corrected 33-row distribution is **WRITE-SIDE 3 / NOT CODE 8 /
  OTHER READ 3 / LOOKUP 15 / MEMBERSHIP 2 / fight-id set (not a
  booked check) 2 = 33**. The earlier phrasing undercounted LOOKUP
  and NOT CODE, and wrongly folded the two `routes.py:3329-3330`
  lines into MEMBERSHIP.

## 6. Architect errors

- Named "fifteen" as the final S3A count before the 12-JUDGMENT
  recount surfaced `:7175` and `:19816`.
- Framed `get_division_fight_board` as live code when its caller
  list is empty.

## 7. cc process notes

- Folded `routes.py:3329-3330` into the S3A-MEMBERSHIP class of the
  33-row Not-Classified recount without reading the set
  comprehension's content (fight_ids, not fighter_ids). The
  miscount is visible in `outputs/s3a_gate0/final/03_recount.txt`;
  retracted in this draft's §2.3 count arithmetic and §5.
- First neg shasum read ran during the write and captured a partial
  hash; discipline of "shasum only after the writer process exits"
  was not followed.
- First sys.settrace line-mode harness (`outputs/s3a_gate0/trace_harness.py`
  v1) had prohibitive overhead and had to be rewritten as
  `call_count_v2.py` (sys.setprofile) and `line_hits_awi.py` (filtered
  sys.settrace).
- First call-count harness (v1 monkey-patch) wrote 0 for every
  function because the player-arm scripts `del sys.modules["game_bridge"]`
  and re-import, bypassing the patched copy. v2 reads the live
  frame's `co_filename` + `co_name` and captures the real calls.

## 8. Rulings (Van)

- 2026-12-01 working order (handoff_post_deploy14.md), kept.
- 2026-12-03 PLAYER-DOUBLE-BOOK1 done ahead of S3a (release of its
  build prompt).
- The S3a / S3b split and the `booked_ids(player, cards, queue)`
  design are **architect proposals**, not separately ruled.

## 9. Design carried forward

Carried from Phase 0 §9 and refined this gate:

- **`booked_ids(*, player, cards, queue) -> set[str]`** — keyword-only
  signature, **no defaults** (architect recommendation, not ruled).
  Returns a set of real fighter ids (proposed exclusion of `''` and
  `None` from the returned set; see §2.4 PROPOSED note; depends on
  INFERRED rows 3 and 13). Each caller passes the switches matching
  what it reads today.
- **S3a (no behavior change)**: per §5 arithmetic, **15 filed +
  :7175 + :19816 = 17 S3A expressions; minus dead sites 12/13
  (`get_division_fight_board`, zero callers) = 15 live S3A
  expressions** at HEAD a4dd7f0. The dead sites 12/13 are
  candidates for removal, not reroute. `routes.py:3329-3330` was
  never in the fifteen (fight-id set, not a booked check).
- **S3b (answers change)**: the three S3B-LOOKUP rows (roster,
  ladder scheduled, ladder cards) plus the behavior-change items
  from the Phase 0 filing (`DUP-CHALLENGE1`, challenge_fighter / neg
  route reading only the player store, champion-return not reading
  the queue, ladder-still-offering-challenge-when-booked). The
  33-row Not-Classified recount surfaced an additional **15
  LOOKUP lines** (`outputs/s3a_gate0/final/03_recount.txt`) **not
  yet triaged for S3b** — each needs a read of its enclosing
  function to decide whether it should fetch from the ledger (not
  the raw store) and whether it needs cards + queue awareness.
- **S3a gate**: S2 gate under `PYTHONHASHSEED=0` against the three
  pinned baselines (ai40, offer, neg) + a per-site call counter +
  a real-code mutation in a worktree that must change the hashes.

## 10. Evidence

| artifact | sha256 |
|---|---|
| `outputs/ledger_base_run1.log`  | `6617e6916913c006eaa1a29ed9f89ca1a3c62cf75742b4d8c84402b4908e5aba` |
| `outputs/ledger_base_run1.snap` | `b1af9332d1d92404000e1cbe4ea5910e37567a86bba03b151ccbd143ebddbdd4` |
| `outputs/ledger_base_run1.save` | `7f416ae42d54e182a617246a4f237aa9232aa5e3c84d5254ea198debbcaa426e` |
| `outputs/ledger_base_offer1.log`  | `0e31ee7303bee7477a77c461a3726fbd1b6670ae3ee31a0ae4cd9e783b91714e` |
| `outputs/ledger_base_offer1.snap` | `86e9f62e5b7e82f77c53a53d9ee7e1d9d2fe933bdbc679dd02e23fa2da3ce7b8` |
| `outputs/ledger_base_offer1.bal`  | `30e995292e01bfeb604bc6d38b8b02f696d3f6e38ddb35ea621b852557398c14` |
| `outputs/ledger_base_neg1.log`    | `2715d19226a4ac5acf3a0cf82fec9102ddfb720536f1233bf3e4eafe3b881e22` |
| `outputs/ledger_base_neg1.snap`   | `6c1a20843061308e59b2d376ae0b849d95cb7b62550bb874daf39a2bb4e33957` |
| `outputs/ledger_base_neg1.bal`    | `e7d6df4203dbcfb72fff06bed8749cc6ec21c113f573868b445de0cafde4a080` |

## 11. OPEN FOR VAN

Architect recommendation, not ruled:

1. **S3a / S3b split** as above.
2. **`booked_ids(*, player, cards, queue)` — keyword-only, NO
   defaults.** Every call site passes the three switches explicitly
   matching what it reads today; no implicit include.
3. **Add `:7175` (`fight_camp_active`) and `:19816` (retire guard)**
   to the S3a set; per §5 arithmetic: 15 filed + :7175 + :19816 =
   17 total, minus dead sites 12/13 = **15 live** S3A expressions.
4. **Drop sites 12 and 13** (get_division_fight_board) from the S3a
   target — the function has zero callers and is a S3b "remove
   dead code" item, not an S3a reroute.
5. **Fourth arm before the edit** — Flask test_client arm that
   drives `routes/fight_offers` (site 14), `routes/negotiation`
   (site 15), a counter-propose on an existing negotiation to run
   `_generate_ai_counter` → `_fight_acceptance_probability` (site
   8), and sites 2/3/4 via the vacate path. Vacate entry point from
   `grep -n 'def .*vacat\|def .*retire' cage_dynasty_web/game_bridge.py`:
   `_vacate_on_retire` at `cage_dynasty_web/game_bridge.py:7078`
   (the only match whose name denotes a vacate action; the other
   two grep hits are `_check_hof_on_retire:4492` and
   `get_pending_retirement_prompts:10876`, neither a vacate entry).
   **No direct call to `get_division_fight_board`** — that function
   has zero callers and should not be exercised as if it were
   live. Design at `outputs/s3a_gate0/final/07_fourth_arm.txt`
   (will need an update to drop the direct call and route the
   vacate exercise through `_vacate_on_retire:7078`).
