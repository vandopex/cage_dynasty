# BOOKING-LEDGER1 S3 Phase 0 filing (2026-12-06)

## 1. What shipped to the repo

Nothing. Read-only Phase 0 for S3 LEDGER-ASK, 2026-12-01 to
2026-12-04. No tracked file changed by this work.

## 2. What was measured

Every artifact path below is under untracked `outputs/`. Line quotes
are verbatim from the artifact.

- **Division Ladder replica: 3 seeds × weeks 8/12/16, Lightweight**.
  17 fighters shown available while booked, in 6 of 9 cells, all
  booked only in the AI queue. A replica of the route's logic, not
  the route. Artifact `outputs/s3_phase0/04_ladder_measure.txt`:

  ```
  | 20261201 | 8 | Lightweight | 16 | 4 | 192 | 15 | 4 | 157 |
  | 20261201 | 12 | Lightweight | 16 | 4 | 210 | 11 | 0 | 163 |
  | 20261201 | 16 | Lightweight | 16 | 3 | 214 | 16 | 3 | 160 |
  | 20261202 | 8 | Lightweight | 16 | 2 | 198 | 14 | 2 | 150 |
  | 20261202 | 12 | Lightweight | 16 | 3 | 202 | 15 | 2 | 160 |
  | 20261202 | 16 | Lightweight | 16 | 6 | 196 | 13 | 4 | 163 |
  | 20261203 | 8 | Lightweight | 16 | 3 | 180 | 12 | 0 | 155 |
  | 20261203 | 12 | Lightweight | 16 | 2 | 204 | 12 | 0 | 164 |
  | 20261203 | 16 | Lightweight | 16 | 3 | 212 | 15 | 2 | 166 |

    total overlap  across 3 seeds x 3 weeks: 17
    total excluded across 3 seeds x 3 weeks: 1438
    VERDICT: overlap reproduced; detail per row above (MEASURED)
  ```

  Each of the 17 overlap rows carries store `['_ai_deferred_bookings']`
  only (verified by grep).

- **`challenge_fighter` accepts a challenge against an opponent in
  the AI queue: 3 of 3 seeds.** Artifact `outputs/s3_phase0b/E_challenge.txt`:

  ```
  [E seed=20261201] pre-challenge target status:
            on queue (_ai_deferred_bookings): True
  [E seed=20261201] challenge_fighter return: {'success': True, 'pending': True, 'message': 'Challenge sent to Shane Ryan! Expect a response within 1-2 weeks.', 'chal_id': 'chal_player_f_44cbe69e_6'}

  [E seed=20261202] pre-challenge target status:
            on queue (_ai_deferred_bookings): True
  [E seed=20261202] challenge_fighter return: {'success': True, 'pending': True, 'message': 'Challenge sent to Vitor Almeida! Expect a response within 1-2 weeks.', 'chal_id': 'chal_player_f_64e57d6c_1'}

  [E seed=20261203] pre-challenge target status:
            on queue (_ai_deferred_bookings): True
  [E seed=20261203] challenge_fighter return: {'success': True, 'pending': True, 'message': 'Challenge sent to Conor Aspinall! Expect a response within 1-2 weeks.', 'chal_id': 'chal_player_f_c435cf72_1'}
  ```

- **`BookingLedger` has 16 write methods and 3 journal reads; no
  store read method.** Artifact `outputs/s3_phase0/01_ledger.txt`:

  ```
  HEADLINE OBSERVATION (READ, from this list): the ledger exposes 16 WRITE
  methods and 3 READ methods, where all three READ methods are over the
  journal / counts — NOT over the booking stores themselves. There is no
  public "is fighter X on a card" or "fighter's next fight" method on the
  ledger. Every reader of the three stores today bypasses the ledger and
  reads the attribute directly on GameBridge.
  ```

- **No direct write to the three stores in loaded files; every
  direct write found is in a non-loaded legacy file or claude/tools.**
  Third grep attempt, controls printed. Artifact
  `outputs/s3_phase0c/B_writes.txt`:

  ```
  --- control A: rebind @ dev1_gate0.py:150 ---
  claude/tools/dev1_gate0.py:150:    bridge._scheduled_fights = copy.deepcopy(snap["scheduled_fights"])

  --- control B: append @ dev1_gate0.py:430 ---
  claude/tools/dev1_gate0.py:430:    bridge._scheduled_fights.append(sched)

  Both controls fire.

  ---------- _ai_deferred_bookings ----------

    >>> rebind  (pattern: [A-Za-z_][A-Za-z0-9_]*\._ai_deferred_bookings\s*=)
        LIVE   cage_dynasty_web/game_bridge.py:2312:    # `self._ai_deferred_bookings = [...]`) journal as UNROUTED and rebind

    >>> mutation  (pattern: [A-Za-z_][A-Za-z0-9_]*\._ai_deferred_bookings\.(append|extend|remove|clear|pop|insert|setdefault|__setitem__|__delitem__)\b)
        (0 hits outside booking_ledger.py)

    >>> subscript  (pattern: [A-Za-z_][A-Za-z0-9_]*\._ai_deferred_bookings\[[^]]+\]\s*=)
        (0 hits outside booking_ledger.py)
  ```

  The B_writes.txt header pins the LIVE set to 38 modules under
  `cage_dynasty_web/` / `narrative/` / `systems/` loaded at app
  import. The single LIVE hit for `_ai_deferred_bookings` at
  `cage_dynasty_web/game_bridge.py:2312` is the property plumbing
  comment line (`# \`self._ai_deferred_bookings = [...]\`) journal as
  UNROUTED and rebind`) inside the `@_ai_deferred_bookings.setter`
  property block at :2312-2333 — the artifact's own disclaimer
  excludes it as "expected and benign". `_upcoming_cards` and
  `_scheduled_fights` have further OTHER-tagged hits in the root-tree
  `game_bridge.py` (not loaded; dated April 2026), `claude/tools/`,
  `core/week_advancement.py`, and `systems/fight_offers.py` — all
  outside the loaded LIVE set.

- **Journal coverage: every card fight at weeks 4/8/12/16 on one
  seed is found in the journal by `fight_id`; a planted +1 control
  is detected. Assumes HELD implies an earlier placement.** Artifact
  `outputs/s3_phase0c/A_coverage.txt`:

  ```
  --- week 4 ---
    fights on cards: 81  with placement entry: 81  without: 0
  --- week 8 ---
    fights on cards: 77  with placement entry: 77  without: 0
  --- week 12 ---
    fights on cards: 80  with placement entry: 80  without: 0
  --- week 16 ---
    fights on cards: 74  with placement entry: 74  without: 0

  ### Discrimination
    pre-inject  (wk16): fights=74 with=74 without=0
    post-inject : fights=75 without=1
    journal delta: 0 (expect 0)
    DISCRIMINATION: without delta = 1  (expect 1)
  ```

- **`matchmaking._booked_fighters`: size 0 at weeks 0/8/16. Legacy
  root copies not loaded at app import (local only).** Artifact
  `outputs/s3_phase0b/C_live.txt`:

  ```
  after new_game (wk 0): _booked_fighters size = 0  _fighters pool = 0
  [C] wk 8: _booked_fighters size = 0  _fighters pool = 0
  [C] wk 16: _booked_fighters size = 0  _fighters pool = 0
    NOT LOADED   root game_bridge.py             (exists)
    NOT LOADED   root routes.py                  (exists)
  ```

- **`game_bridge.py:17036` (at d026df7) is inside
  `_build_card_for_week_planned`; its card is stored through
  `set_card` with `OPENING_CARD`.** The S2 claim "all three stores
  written only through the ledger" stands. Artifact
  `outputs/s3a_phase0/01_17036.txt`:

  ```
  line 16854:     def _build_card_for_week_planned(
  This is _build_card_for_week_planned (NOT _build_card_for_week).
  Next def after it is at :17044 (_top_up_pipeline), so :17036 falls
  inside _build_card_for_week_planned (:16854-17043).

  [caller at :16841]
       5      for w in weeks:
       6          card = self._build_card_for_week_planned(
      10          )
      11          self._ledger.set_card(w, card, fight_reason="OPENING_CARD")

  CONFIRMED: fights appended at :17036 inside _build_card_for_week_planned
  are journaled as OPENING_CARD by the caller's set_card.
  ```

- **Repeatability**: with `PYTHONHASHSEED=0`, 12 of 12 cells match
  across separate processes on 3 seeds; without it they do not.
  Seed 20261201 week-16 union hash `222070ad…`, size 188. Artifacts
  `outputs/s3a_phase1a3/02_hashseed_summary.txt` and
  `outputs/s3a_phase1a3/02_hashseed_test.txt`:

  ```
  (02_hashseed_summary.txt)
  === Step 2 — PYTHONHASHSEED=0 QUIET repeatability (3 seeds × 2 runs) ===
  | seed | week | union A==B | counts A==B | stores A==B |
  | 20261201 | 4 | ✓ | ✓ | ✓ |
  | 20261201 | 8 | ✓ | ✓ | ✓ |
  | 20261201 | 12 | ✓ | ✓ | ✓ |
  | 20261201 | 16 | ✓ | ✓ | ✓ |
  | 20261202 | 4 | ✓ | ✓ | ✓ |   (…9 more ✓ rows, 12 of 12 total)
  VERDICT: all cells match? True

  (02_hashseed_test.txt L5)
  {"wk": 16, "union_sha": "222070add37f5de815b71ba2db052caf1991c30104be9d389ad1e6d0aeaf050a", ..., "union_size": 188, ...}
  ```

  The "without it they do not" leg is in
  `outputs/s3a_phase1a3/01_prior_gate.txt`'s Run A vs Run B at wk 16:
  `stores_sha` `f8a01d33…2036076` (Run A) vs `03bd88a6…1366df65`
  (Run B) in separate subprocesses that did not pin
  `PYTHONHASHSEED=0`.

- **Player double-booking reproduced on seed 20261201**; fixed at
  d693ff1, on PA at e1a6288 (deploy #15); see
  `player_double_book1_filing_2026-12-05.md`. Artifact
  `outputs/s3a_phase1a3/03e_wk9.txt`:

  ```
  [wk9] player_fid=player_fighter_4386492416  name=S3Dbl
  wk 3: action=neg_accept target=neg_player_f_983c93af_2 ret={"success": true, "outcome": "ACCEPTED", "fight_id": "fight_player_fighter_4386492416_983c93af"}
  wk 4: action=neg_accept target=neg_player_f_44cbe69e_2 ret={"success": true, "outcome": "ACCEPTED", "fight_id": "fight_player_fighter_4386492416_44cbe69e"}
      row: ('sched', 9, 'fight_player_fighter_4386492416_983c93af', 'Jonathan Williams')
      row: ('sched', 9, 'fight_player_fighter_4386492416_44cbe69e', 'Shane Ryan')
  ```

## 3. What was not measured

- Whether accepting a challenge against a queued opponent
  double-books that AI fighter.
- The ladder on the real route (only the replica).
- The import path of `booking_ledger` on PA (PA-LOG-GAPS1 covers the
  log-side blockers; `[IMPORT-PATH-PROOF]` on PA does not emit for
  `booking_ledger`).
- Multi-world equivalence for S1/S2 (still one world, seed 20261114).

## 4. Findings outside the slice

TRENDS. Line cited where greppable, STATED otherwise.

- **"Cage Dynasty 63 (Wk 4) — 0 fights" in every seed run.** Example
  `outputs/s3_phase0/04_ladder_measure.txt`: `📅 Cage Dynasty 63 (Wk 4) — 0 fights:`
  — one of five hits in that file.
- **One event number on two weeks.** Example from the same file:
  `Cage Dynasty 62 (Wk 2)` and `Cage Dynasty 62 (Wk 3)`;
  `Cage Dynasty 64 (Wk 5)` and `Cage Dynasty 64 (Wk 6)`;
  `Cage Dynasty 66 (Wk 8)` and `Cage Dynasty 66 (Wk 9)`; and so on
  up through `Cage Dynasty 76 (Wk 23)` + `Cage Dynasty 76 (Wk 24)`.
- **Queueing with negative lead time ("(-3w)"), the same pairs
  queued then overflowed repeatedly.** Example
  `outputs/s3_phase0b/A4_17036_measure.txt`:
  `📅 [LEAD-TIME QUEUE] Conor Thomas vs Joseph Jackson → Cage Dynasty 64 (-3w)`;
  and in `outputs/s3a_phase1a/dry_run.log` around L17179 ff. the
  same pair appears as `[LEAD-TIME OVERFLOW] Conor Thomas vs Joseph
  Jackson dropped (Cage Dynasty 66 locked)` a few lines after being
  queued — the drop-then-requeue pattern Van has flagged before.
- **`fatigue=0 → stamina=100` printed on every player fight.**
  Artifact `outputs/s3a_phase1a/dry_run.log`:
  `💪 [STAMINA] S3a: fatigue=0 → stamina=100 | Jonathan Williams: fatigue=0 → stamina=100`
  (and 4+ further occurrences in the same file, seed 20261201).
- **One "INJURY CANCEL" followed by the fight still listed (seen
  once, not traced).** Artifact
  `outputs/s3a_phase1a/dry_run.log:17179`:
  `⚕️ [INJURY CANCEL] S3a vs Shane Ryan cancelled (10w injury)`.
  The architect's review note (STATED) that the fight remained
  listed afterward was not traced to a card line in the artifact.

## 5. False as written

- **Architect, Phase 0b**: ":17036 is inside `_build_card_for_week`,
  so the S2 claim is false". Retracted; see §2 — :17036 is inside
  `_build_card_for_week_planned`, and the S2 claim stands.
- **cc A4b/A4c "58 of 83 card fights unjournaled"**: hand-offs are
  journaled under the queue label and were not counted. §2's
  `A_coverage.txt` corrected re-count shows 0 unjournaled at weeks
  4/8/12/16.
- **cc E follow-up fight count**: void. `fight_history` week numbers
  collide with pre-generated weeks, making the follow-up count
  unreliable.
- **cc first two write-greps**: invalid (shell error; controls
  printed nothing; known hits missed). The third attempt
  (B_writes.txt) uses `-P` PCRE and prints controls that both fire.
- **cc family table**: descriptions for `fight_offers`,
  `negotiation`, `initialize_card_pipeline`, and
  `_advance_maintenance_week` contradicted the code printed beside
  them (see `outputs/s3a_phase0/02_family.md` rows; re-derive
  per §9).
- **cc**: double-booking attributed to `challenge_fighter` and
  "disjoint stores"; the log showed the negotiation-accept path
  (`respond_to_negotiation` → `_book_fight_from_neg`).
- **cc**: `routes.py` block printed at :2064; the real line is :2053.

## 6. Architect errors

- Accepted a printout that joined two separate line ranges as if
  one contiguous span.
- Used a per-week delta instrument that could not separate adds from
  removals.
- Built an in-process differential whose "old" side was retyped
  (tautological — no actual pre-state read).
- Guessed in-process leakage as the cause of non-repeatability; the
  cause was `PYTHONHASHSEED` randomization, measured later.
- Did not check the S1/S2 filings for `PYTHONHASHSEED=0` sooner; the
  pin was already there and would have shortened the repeatability
  diagnosis.

## 7. cc process notes

- Reran the old world-builder without `PYTHONHASHSEED=0` and left
  it off its difference list; the differential then looked
  non-reproducible for reasons that were really the missing pin.
- "Verbatim" blocks abbreviated with "..." in cc's Phase 1a reports. This filing's first draft repeated it in §2.
- An architect statement was attributed to Van in a carried note;
  the ruling was architectural proposal, not Van ruling.

## 8. Rulings (Van)

- **2026-12-01** working order kept as filed in
  `handoff_post_deploy14.md`.
- **2026-12-03** (by release of the PLAYER-DOUBLE-BOOK1 build
  prompt) PLAYER-DOUBLE-BOOK1 done ahead of the S3a reroute.
- The S3a / S3b split and the `booked_ids` design are
  **architect proposals** that the work proceeded on; mark them
  "not separately ruled".

## 9. Design carried forward

### `booked_ids`

```
booked_ids(player=True, cards=True, queue=True) -> set[str]
```

Returns a set of **real** fighter ids (no empty strings, no `None`).
Each caller passes the switches matching what it reads today.

### Expression table at HEAD 99f3d57

Rebuilt from the printed lines in `outputs/s3_filing/c1/01_sites.txt`.
One row per expression: a function with two checks gets two rows.

Classes:
- **S3A-MEMBERSHIP** — builds a set / tests membership of fighter ids.
- **S3B-LOOKUP** — fetches a fight record (e.g. "next fight") for
  display or action.
- **OTHER-READ** — reads a store but is not a booked question; out
  of S3.
- **WRITE-SIDE** — removes or edits bookings; out of S3.
- **WEEK-FILTERED** — reads the player store narrowed to a specific
  week; not expressible by `booked_ids` as designed; left alone
  in S3a.

| function | file:first-last line | stores read | result used for | class |
|---|---|---|---|---|
| `_player_has_scheduled_fight` | `game_bridge.py:6558-6566` | `_scheduled_fights` | guard: refuse offer/negotiation accept if player already booked | S3A-MEMBERSHIP |
| `_preview_vacant_title_contenders` — `_all_booked` build | `game_bridge.py:6789-6813` | `_scheduled_fights` + `_upcoming_cards` + `_ai_deferred_bookings` | exclude already-booked contenders from the top-2 pick | S3A-MEMBERSHIP |
| `_preview_vacant_title_contenders` — next-open-slot scan | `game_bridge.py:6827-6840` | `_upcoming_cards` | pick the next card with an open main_event slot | OTHER-READ |
| `_advance_week_impl` — decrement weeks_until | `game_bridge.py:3666-3667` | `_scheduled_fights` | mutate `fight["weeks_until"]` | WRITE-SIDE |
| `_advance_week_impl` — `fights_this_week` filter | `game_bridge.py:3673` | `_scheduled_fights` | pick fights whose `weeks_until <= 0` for this week's sim | OTHER-READ |
| `_advance_week_impl` — Slice-4 champion-return `_booked_s4` | `game_bridge.py:3998-4009` | `_scheduled_fights` + `_upcoming_cards` | skip `_book_title_fight` when the champion is already booked | S3A-MEMBERSHIP |
| `_advance_week_impl` — Slice-2 vacant-title `_all_booked` | `game_bridge.py:4091-4098` | `_scheduled_fights` + `_upcoming_cards` | pick top-2 non-booked contenders for the vacant belt | S3A-MEMBERSHIP |
| `_advance_week_impl` — Slice-2.5 next-card scan | `game_bridge.py:4132-4142` | `_upcoming_cards` | pick the next card with an open main_event slot | OTHER-READ |
| `_expire_stale_offers` — `_booked_fids` build | `game_bridge.py:4523-4526` | `_scheduled_fights` | withdraw stale offers whose fighter is already scheduled | S3A-MEMBERSHIP |
| `_maybe_generate_inbound_offers` — `scheduled_fids` build | `game_bridge.py:4609-4612` | `_scheduled_fights` | skip offer generation for already-scheduled player fighters | S3A-MEMBERSHIP |
| `apply_training_week` — injury cancel | `game_bridge.py:8499-8530` | `_scheduled_fights` + `_upcoming_cards` + `_ai_deferred_bookings` | drop the injured fighter's bookings from all three stores (via ledger) | WRITE-SIDE |
| `_advance_maintenance_week` — `fighters_in_camp` build | `game_bridge.py:11576-11578` | `_scheduled_fights` | exclude fighters in active fight camp from decay | S3A-MEMBERSHIP |
| `_fight_acceptance_probability` — already-booked test | `game_bridge.py:12480-12482` | `_scheduled_fights` | return 0 acceptance probability if target already booked | S3A-MEMBERSHIP |
| `challenge_fighter` — already-booked test | `game_bridge.py:12979-12986` | `_scheduled_fights` | refuse the challenge if the player fighter OR the target is in a scheduled player fight | S3A-MEMBERSHIP |
| `_build_card_for_week` — reuse stored card | `game_bridge.py:16427` | `_upcoming_cards` | `card = _upcoming_cards.get(target_week)` if present | OTHER-READ |
| `_build_card_for_week` — `booked_here` build | `game_bridge.py:16445-16451` | `_scheduled_fights` filtered to `target_week` | `booked_here` is read at `game_bridge.py:16520` (`and f.fighter_id not in booked_here`) when picking AI opponents for this week's card | WEEK-FILTERED |
| `_build_card_for_week` — player-fight injection | `game_bridge.py:16452-16479` | `_scheduled_fights` | inject player fights for target_week into the card (via ledger `place_on_card`) | WRITE-SIDE |
| `_build_card_for_week` — `all_booked` build | `game_bridge.py:16485-16496` | `_scheduled_fights` + `_upcoming_cards` + `_ai_deferred_bookings` | exclude already-booked fighters from AI opponent candidates | S3A-MEMBERSHIP |
| `initialize_card_pipeline` — `pipeline_booked` build | `game_bridge.py:16936-16940` | `_scheduled_fights` | seed the pipeline's booked-set with player fights | S3A-MEMBERSHIP |
| `get_division_fight_board` — player `is_booked` | `game_bridge.py:19158-19161` | `_scheduled_fights` | tag the player fighter as booked on the fight board | S3A-MEMBERSHIP |
| `get_division_fight_board` — opponent `opp_booked` | `game_bridge.py:19196-19199` | `_scheduled_fights` | tag each ranked opponent as booked on the fight board | S3A-MEMBERSHIP |
| `move_weight_class` — cancel scheduled fights | `game_bridge.py:21449-21481` | `_scheduled_fights` + `_upcoming_cards` + `_ai_deferred_bookings` | drop the moving fighter's bookings from all three stores (via ledger) | WRITE-SIDE |
| `routes/roster` — `scheduled_map` build | `routes.py:801-806` | `_scheduled_fights` via `get_scheduled_fights()` | per-fighter upcoming-fight summary on the roster page | S3B-LOOKUP |
| `routes/fight_offers` — `_booked_fids` build | `routes.py:1057-1060` | `_scheduled_fights` | hide offers for already-scheduled player fighters | S3A-MEMBERSHIP |
| `routes/division_ladder` — `scheduled_map` from `get_scheduled_fights` | `routes.py:1622-1632` | `_scheduled_fights` | per-fighter upcoming-fight summary on the ladder page (player fights) | S3B-LOOKUP |
| `routes/division_ladder` — `scheduled_map` from `_upcoming_cards` | `routes.py:1634-1645` | `_upcoming_cards` | per-fighter upcoming-fight summary on the ladder page (AI card fights) | S3B-LOOKUP |
| `routes/negotiation` — already-booked flag | `routes.py:2050-2052` | `_scheduled_fights` | surface `unavailable_reason = "booked for another fight"` on the negotiation page | S3A-MEMBERSHIP |

### Counts

- **S3A-MEMBERSHIP: 15** expressions.
- **S3B-LOOKUP: 3** expressions (roster, ladder × 2).
- **OTHER-READ: 4** expressions.
- **WRITE-SIDE: 4** expressions.
- **WEEK-FILTERED: 1** expression.
- Total: **27 expressions across 17 functions** (13 in `game_bridge.py`, 4 in `routes.py`).

Of the 15 membership checks, **2** read all three stores
(`_preview_vacant_title_contenders`, `_build_card_for_week` `all_booked`),
**2** read the player store and the cards
(`_advance_week_impl` Slice-4, `_advance_week_impl` Slice-2), **11**
read the player store only.

### Conflicts

- **Architect's earlier list said "eleven functions, twelve
  expressions, plus the new helper"**: the per-expression recount
  finds **15 S3A-MEMBERSHIP expressions** at HEAD 99f3d57. Not
  reconciled; the recount stands.
- **`outputs/s3a_phase0/02_family.md` included `apply_training_week`
  (injury-cancel) and `move_weight_class` as S3A-family rows.** The
  recount reclassifies both as WRITE-SIDE (ledger-routed removals of
  bookings, not membership builds). Not reconciled; the recount stands.
- **The architect classed `get_division_fight_board` as a record
  lookup**; the printed lines (`19158-19161`, `19196-19199`) are two
  membership tests on the player store. That is the difference
  between 13 and 15.

### S3b — answers change (filed as follow-ups, not in S3a)

S3b decides, for each membership check that reads fewer than three
stores, whether it should read more, and fixes the three
S3B-LOOKUP rows. OTHER-READ rows are not S3b work.

- `challenge_fighter` and the negotiation route reading the player
  store only (ladder opponent in the AI queue currently accepted,
  §2).
- Champion-return check not reading the queue (`_advance_week_impl`
  Slice 4 branch; queue residual noted in
  `player_double_book1_filing_2026-12-05.md` §9).
- Forced-accept probe for a queued opponent (never measured).
- `DUP-CHALLENGE1` (same opponent re-challenged wk 10 and wk 11,
  seed 20261201).
- The ladder still offering a challenge when the player's fighter
  is booked (Van, PA, 2026-12-06).
- `get_division_fight_board` flags read the player store only
  (READ; not measured on a page).

### Not classified

The Step 1b grep in `outputs/s3_filing/c1/01_sites.txt` lists further
reads that were not printed or classified here:

```
cage_dynasty_web/game_bridge.py:2115:        self._ledger.init_store("_scheduled_fights", [])
cage_dynasty_web/game_bridge.py:2117:        # Drained into _upcoming_cards by _top_up_pipeline's hand-off pass
cage_dynasty_web/game_bridge.py:2119:        # an AI fight is in EITHER this list OR _upcoming_cards, never both.
cage_dynasty_web/game_bridge.py:2120:        self._ledger.init_store("_ai_deferred_bookings", [])
cage_dynasty_web/game_bridge.py:2256:        self._ledger.init_store("_upcoming_cards", {})
cage_dynasty_web/game_bridge.py:6867:        _ai_deferred_bookings queue when target_week is outside the rolling
cage_dynasty_web/game_bridge.py:6944:        target_card = self._upcoming_cards.get(target_week) if in_window else None
cage_dynasty_web/game_bridge.py:7124:    def get_scheduled_fights(self) -> List[Dict[str, Any]]:
cage_dynasty_web/game_bridge.py:7128:                return self._mock_generator.get_player_scheduled_fights()
cage_dynasty_web/game_bridge.py:7131:        return self._scheduled_fights
cage_dynasty_web/game_bridge.py:7175:                for sf in self._scheduled_fights
cage_dynasty_web/game_bridge.py:7179:                 for sf in self._scheduled_fights
cage_dynasty_web/game_bridge.py:8496:                    # pipeline at line ~13060: drop from _scheduled_fights,
cage_dynasty_web/game_bridge.py:8497:                    # _upcoming_cards (unlock if under cap), and
cage_dynasty_web/game_bridge.py:8498:                    # _ai_deferred_bookings.
cage_dynasty_web/game_bridge.py:8723:            for fight in self._scheduled_fights:
cage_dynasty_web/game_bridge.py:8875:                (sf.get('week', 99) for sf in self._scheduled_fights
cage_dynasty_web/game_bridge.py:9445:            for fight in self._scheduled_fights:
cage_dynasty_web/game_bridge.py:10350:        for sf in self._scheduled_fights or []:
cage_dynasty_web/game_bridge.py:11879:                     self._scheduled_fights
cage_dynasty_web/game_bridge.py:13271:        fight = next((f for f in self._scheduled_fights if f.get("fight_id") == fight_id), None)
cage_dynasty_web/game_bridge.py:13748:        fight = next((f for f in self._scheduled_fights if f.get("fight_id") == fight_id), None)
cage_dynasty_web/game_bridge.py:14722:        scheduled = self.get_scheduled_fights()
cage_dynasty_web/game_bridge.py:15307:                         for sf in self._scheduled_fights
cage_dynasty_web/game_bridge.py:19816:        for sf in self._scheduled_fights:
cage_dynasty_web/routes.py:615:        scheduled_fights = bridge.get_scheduled_fights()
cage_dynasty_web/routes.py:947:        # Next scheduled fight — scan _scheduled_fights for this
cage_dynasty_web/routes.py:953:                sf for sf in (bridge._scheduled_fights or [])
cage_dynasty_web/routes.py:1246:        # Scan _scheduled_fights for earliest match, expose weeks_until +
cage_dynasty_web/routes.py:1251:            sched = list(bridge._scheduled_fights or [])
cage_dynasty_web/routes.py:3329:        player_fight_ids = {f.get('fight_id', '') for f in bridge._scheduled_fights} \
cage_dynasty_web/routes.py:3330:                           if hasattr(bridge, '_scheduled_fights') else set()
cage_dynasty_web/routes.py:3367:        scheduled      = bridge.get_scheduled_fights()
```

S3a's Gate 0 classifies each before any edit.

### S3a requirements found in Phase 0

- `booked_ids` as proposed drops `''` and `None`. Some sites add them
  today (e.g. `_expire_stale_offers:4525-4526` adds ids with no
  default). S3a must show, per site, that the tested id can never
  be `''` or `None`, or keep them in the set.
- Field edits on stored fights and cards happen outside the ledger:
  `weeks_until` at `:3667`; card `locked` at `:8526` and `:21474`;
  `card_slot` / `event_name` at `:16477-16478`. These are not
  membership writes; the S2 claim is unaffected. Note for S4.

### S3a gate

- The S2 gate under `PYTHONHASHSEED=0`.
- Plus a per-site call counter — an unexercised site is covered by
  reading only.
- Plus a real-code mutation in a worktree that must change the
  hashes.

## 10. Evidence

| artifact | sha256 |
|---|---|
| `outputs/s3_phase0/04_ladder_measure.txt`     | `e81ad297db2b1e5995bdb00bdc6f2aeee86af07ae46cba689af4bf2849edd245` |
| `outputs/s3_phase0b/E_challenge.txt`          | `92889d717d6b8781be32f505f5de96b2d1445b54b69a11f86f8ad0d93e233da4` |
| `outputs/s3_phase0/01_ledger.txt`             | `a12b97a4720d8ad465b15b8c993047306bd8dcf2efddda742e56d1bbc42ce1ce` |
| `outputs/s3_phase0c/B_writes.txt`             | `5c0ea87ff0eaa93edda63504fa06bf30dc5389655b0d8dd23fdac4b1b37781b7` |
| `outputs/s3_phase0c/A_coverage.txt`           | `12a9fc42c9e7c9cb6938b8316d1909112fa679407dfebcd899fb1548a3739cb0` |
| `outputs/s3_phase0b/C_live.txt`               | `1c76f85c4a1584a962dab1dfae8299e9e967e5c63f2fb075695cac377e2ba4f1` |
| `outputs/s3a_phase0/01_17036.txt`             | `c54ee56710eb9ad2778eafcf9f96d00af41a8e082c3f7b6539830bdaddf56027` |
| `outputs/s3a_phase1a3/02_hashseed.txt`        | `5a7901f0b31a48457ed53fc1117a21264607a393f904ffe00b07c68aa9129267` |
| `outputs/s3a_phase1a3/02_hashseed_summary.txt`| `42d54c8c39acae6bc560fa5014616469708270130820b25e62eb7f37dbcd829a` |
| `outputs/s3a_phase1a3/02_hashseed_test.txt`   | `76fa3cba8cd795c277ef8d87b692e9c3cf8dfdaa2d27913c769ee724cd07a7da` |
| `outputs/s3a_phase1a3/01_prior_gate.txt`      | `3870c9e09ec238c6bbaaa96215ffa2613e2a41bb03b6f28ce3ba8da1727bc1e2` |
| `outputs/s3a_phase1a3/03e_wk9.txt`            | `9b1c586b54ec3ce8ec53d647612134831169f9b9fc21ebf8a6aa697b50217d5a` |
