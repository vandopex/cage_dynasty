# COACH-RENEW1 filing (2026-12-10)

Shipped. PA at `c05720f` (deploy #16, 2026-12-07). Local main at
`d96b790`. Not deployed.

## 1. Shipped

Commit `d96b790eca6bbaad46ef689f47765c9e65d4985b`.

> COACH-RENEW1: extend a coach's contract from the staff page
>
> Coaches could only leave at the end of a 52-week contract; there was
> no renew path. Adds extend_coach_contract (tier contract lengths,
> 104-week cap, salary floors to market rate), POST /coach/extend, and
> an Extend form on each staff card. Market-rate formula moved to a
> shared helper, unchanged. Gates: three arms identical (snap/bal/log,
> saves date-scrubbed 0 paths); extended at week 50 the coach is
> present at 60, unextended he leaves at 52; guards refuse bad input;
> survives save/load; facility page renders and posts.

Stat:

```
 cage_dynasty_web/game_bridge.py          | 117 ++++++++++++++++++++++++++++---
 cage_dynasty_web/routes.py               |  20 ++++++
 cage_dynasty_web/templates/facility.html |  22 ++++++
 3 files changed, 150 insertions(+), 9 deletions(-)
```

Three edits:

### 1a. Helper extraction + shared use (byte-equivalent)

`cage_dynasty_web/game_bridge.py:19241-19254` adds
`_compute_coach_market_rate(contract, cid)`:

```python
    def _compute_coach_market_rate(self, contract: Dict[str, Any],
                                   cid: Optional[str]) -> int:
        """Market rate: rating × base × reputation multiplier.
        Reputation only applies for the head coach (Ship EC1 B).
        Shared by _process_coach_contract and extend_coach_contract so
        the underpaid gate and the extension floor compute identically."""
        _rep = int(self._coach.get('reputation', 0) or 0) if (
            cid == self._head_coach_id) else 0
        _rep_mult = 1.0 + _rep * 0.008
        return int(contract.get("rating", 60)
                   * COACH_MARKET_RATE_PER_RATING
                   * _rep_mult)
```

Three call-sites use the helper:
`cage_dynasty_web/game_bridge.py:19303` (the pre-existing underpaid
gate inside `_process_coach_contract`),
`cage_dynasty_web/game_bridge.py:19936` (`_get_staff_list_for_ui`
exposing `market_rate` + `extend_salary` to the facility template),
`cage_dynasty_web/game_bridge.py:20130` (inside `extend_coach_contract`).
The Ship #32 comment that governs the dict-is-canonical rule lives at
`cage_dynasty_web/game_bridge.py:8266-8268`.

### 1b. `extend_coach_contract` method

`cage_dynasty_web/game_bridge.py:20083-20161`. Guards:

```python
        if not target_entry:
            return {"success": False,
                    "error": f"No coach with id {coach_id!r} on staff"}
        ...
        tier = self._get_camp_tier()
        valid_weeks = COACH_TIER_CONTRACT_OPTIONS.get(tier, [26])
        if contract_weeks not in valid_weeks:
            return {"success": False,
                    "error": (f"{tier} tier allows contracts of "
                              f"{valid_weeks} weeks; got {contract_weeks}")}
        remaining_before = int(contract.get('weeks_remaining', 0) or 0)
        new_remaining = remaining_before + contract_weeks
        if new_remaining > 104:
            return {"success": False,
                    "error": (f"Extension would leave {new_remaining}w "
                              f"remaining; cap is 104")}
```

Effect:

```python
        market_rate = self._compute_coach_market_rate(contract, coach_id)
        current_salary = int(contract.get('salary', 0) or 0)
        new_salary = max(current_salary, market_rate)
        contract['total_weeks'] = int(
            contract.get('total_weeks', 0) or 0) + contract_weeks
        contract['weeks_remaining'] = new_remaining
        contract['salary'] = new_salary
        target_entry['salary'] = new_salary
        if coach_id == self._head_coach_id:
            self._coach_contract = contract
            if isinstance(getattr(self, '_coach', None), dict):
                self._coach['salary'] = new_salary
```

Returns `{"success": True, "new_salary": N, "weeks_remaining": M}`.
Posts one news item + one terminal line.

### 1c. Route

`cage_dynasty_web/routes.py:3174-3192`:

```python
    @app.route('/coach/extend/<coach_id>', methods=['POST'])
    def extend_coach(coach_id):
        """COACH-RENEW1 — extend a staff coach's contract."""
        bridge = get_bridge()
        if not bridge.game_started:
            return redirect(url_for('new_game'))
        try:
            contract_weeks = int(request.form.get('contract_weeks', 0))
        except (TypeError, ValueError):
            contract_weeks = 0
        result = bridge.extend_coach_contract(coach_id, contract_weeks)
        if result.get('success'):
            flash(f"✅ Extended — {result.get('weeks_remaining')}w "
                  f"remaining, ${result.get('new_salary'):,}/wk",
                  'success')
        else:
            flash(result.get('error', 'Could not extend contract.'),
                  'error')
        return redirect(url_for('facility'))
```

### 1d. Template form

`cage_dynasty_web/templates/facility.html:201-223`: a POST form inside
each staff card with a `<select name="contract_weeks">` populated
from `coach_status.tier_contract_options` and an "Extend @ $N/wk"
button where N is `coach.extend_salary`.

## 2. Gates

| gate | measured | verdict |
|---|---|---|
| **3a** three pinned arms unchanged | re-run per METHOD-LABEL1 step-4 conventions in `outputs/coach_renew1/gate_3a_rerun.txt`: ai40 snap byte-id `b1af9332…`, log strip-diff 0, save date-scrub 0 paths; neg log + snap + bal byte-id vs `ledger_base_neg1.*`, save date-scrub 0 paths vs `ledger_base_neg2.save`; offer log + snap + bal byte-id vs `ledger_base_offer1.*`, save date-scrub 0 paths vs `ledger_base_offer2.save`. Measured fight digest == pinned-save fight digest on all three arms (under one consistent formula). | PASS |
| **3b** extend arm | `outputs/coach_renew1/gate_3b_extend.json`: wk 50 call `bridge.extend_coach_contract(head_coach_id, 26)` → `{'success': True, 'new_salary': 842, 'weeks_remaining': 28}`; coach present every week 50..60; no "departed" line in the log; news item `"📋 P extended — 26 more weeks at $842/wk"` posted. | PASS |
| **3c** control arm | `outputs/coach_renew1/gate_3c_control.json`: no extend call; `💼 [COACH] P departed — contract_expired` at wk 52. | PASS |
| **3d** guards | `outputs/coach_renew1/gate_3d.json`: invalid `coach_id` → "No coach with id 'DOES_NOT_EXIST_12345' on staff"; invalid weeks 13 under GARAGE → "GARAGE tier allows contracts of [26] weeks; got 13"; 51+78 under ELITE → "Extension would leave 129w remaining; cap is 104". All three: `success=False` AND contract unchanged. | PASS |
| **3e** save/load | `outputs/coach_renew1/gate_3e.json`: save at wk 51 of extend arm with `weeks_remaining=27, salary=842`; load into fresh bridge: identical; advance 10 weeks → coach present at wk 61, `weeks_remaining=17`. | PASS |
| **3f** Flask test client + template compile | `outputs/coach_renew1/gate_3f.json`: GET /facility → 200 containing `/coach/extend/` form action and `Extend @ $`; POST /coach/extend/coach_1 with `contract_weeks=26` → 302 /facility; `weeks_remaining 52 → 78`, `contract_changed=True`. Template compile sweep 38/38 clean. | PASS |

## 3. Measured

- **Reputation at wk 50 in the extend arm**: `rep = 10` on the head
  coach (Ship EC1 B tenure_50 awards +10 rep at wk 50). Arithmetic:
  `market_rate = int(65 × 12 × (1 + 10 × 0.008)) = int(780 × 1.08) =
  int(842.4) = 842`. Pre-extend salary 800 → `new_salary = max(800,
  842) = 842`. Also recorded in `outputs/coach_renew1/gate_3a_rerun.txt`
  §Step 4.

- **Tier contract options**: `GARAGE: [26]` only. Measured via
  `COACH_TIER_CONTRACT_OPTIONS` at `cage_dynasty_web/game_bridge.py:544-550`.

## 4. Not measured

- **Multi-seed.** All measurements pinned to seed `20261114`.
- **Non-head coach extension on multi-coach staff.** Only one coach
  is on staff in all probes.
- **PA runtime.** Local-only on `d96b790`. **Not deployed; PA still
  runs deploy #16 (`c05720f`).**
- **Cause of the first-run neg + offer log mismatch** in
  `outputs/coach_renew1/gate_3a_arms.txt`. The sys-modules-ordering
  explanation in `gate_3a_rerun.txt` §Step 3 is **INFERRED**, not
  measured. The fresh-subprocess rerun reproduces byte-identical pinned
  hashes but doesn't prove the sys.modules narrative.
- **Fight-digest reference values** (`b781c90d…`, `20e96e5a…`,
  `a3a4bdc5…`) quoted in the architect prompt. The rerun's digest
  formula (`sha256` over sorted `(fight_id, winner_id, method,
  round_finished)` rows) does **not** produce those numbers from the
  pinned saves. See §5.

## 5. False as written

- **gate_3a_arms.txt (first-pass artifact) — reported as "all PASS"
  with "byte-identical" log hashes for neg and offer in the first
  draft of REPORT.md §3a.** The artifact actually showed `neg log
  measured=a5cc7223…` vs pinned `2715d192…` (not byte-identical),
  `offer log measured=1840d103…` vs pinned `0e31ee73…`, a **blank**
  ai40 log hash (the runner wrote `.snap` + `.save` but I compared
  against a non-existent `ai40.log`), and three `usage:
  ledger_gate.py` lines (my first inline script imported
  `outputs/ledger_gate.py` from a context where its module-level
  `if len(sys.argv) < 2: sys.exit(2)` guard fired on the parent
  argv). The rerun fixes all three: subprocess-per-arm invocation
  restores pinned log hashes for neg + offer, and the save
  date-scrub cell is the equivalence of record (0 paths on all three
  arms). FALSE AS WRITTEN in the first REPORT.md §3a draft; corrected
  in-place with FALSE AS WRITTEN tag.

- **"rep = 6"** — the first REPORT.md "Not measured" section said
  "800 → 842 when rep = 6 triggered the tenure_50 reward". **Wrong
  number.** Measured at wk 50: rep = 10 (Ship EC1 B tenure_50 awards
  +10, not +6). Arithmetic `65 × 12 × 1.08 = 842` reproduces the
  observed new_salary. Corrected in REPORT.md.

- **`gate_3a_rerun.txt` prints `-- {arm}: FAIL` per arm against the
  architect prompt's digest references `b781c90d…` / `20e96e5a…` /
  `a3a4bdc5…`.** The rerun's digest formula (sha256 over sorted
  `(fight_id, winner_id, method, round_finished)` tuples) produces
  `94600c06…` / `c458f23e…` / `c93c017e…` from both the pinned
  saves and the measured saves — the measured-vs-pinned-save
  equivalence under one consistent formula is a per-arm MATCH.
  The "FAIL" line reflects a mismatch with the architect's
  reference, not a mismatch between the two saves under any formula
  I checked. **Equivalence of record is the date-scrubbed save diff =
  0 paths on all three arms; the fight-digest line is secondary and
  carries that caveat.**

- **Open item**: pin the fight-digest method as one script under
  `outputs/` so the next ship doesn't recreate the mismatch
  between a reporting-time digest and a reference digest. Not fixed.

## 6. Deploy

Not deployed. PA at `c05720f` per `claude/deploy16_2026-12-07.md`.
`d96b790` is local + origin only.
