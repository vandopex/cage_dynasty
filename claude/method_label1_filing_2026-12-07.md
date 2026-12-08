# METHOD-LABEL1 filing (2026-12-07)

Not deployed. PA at `e1a6288` (deploy #15). Local main at `34b9cd0`.

## 1. Shipped

Commit `34b9cd0423d68687ed04b0dc8df52c05d4b87987`. `outputs/method_label1/edit/06_commit.txt:107`:
> [main 34b9cd0] METHOD-LABEL1: stop truncating player-fight method labels
> 1 file changed, 21 insertions(+), 11 deletions(-)

Full commit body at `outputs/method_label1/edit/06_commit.txt:117-130`:
> 34b9cd0423d68687ed04b0dc8df52c05d4b87987
> METHOD-LABEL1: stop truncating player-fight method labels
>
> _run_real_engine chopped unmapped engine method strings to 10
> characters ("TKO (Ground and Pound)" -> "TKO (Groun"), which failed
> every equality reader: the player's KO/TKO wins got the decision
> headline and never counted in ko_wins. Now KO-prefixed -> "KO",
> TKO-prefixed -> "TKO", Draw mapped, unknown strings kept whole with a
> warning. Gates: 26 engine strings map with zero warnings; ai40 and neg
> arms identical; offer arm log/snap/bal identical, save differs in 5
> expected paths (3 method fields, ko_wins 0->1, headline). Forward-only;
> old saves not repaired.

Edit in `cage_dynasty_web/game_bridge.py` at `_run_real_engine`.
Shipped replacement at `cage_dynasty_web/game_bridge.py:18352-18371` (post-edit line numbers):
> if "Submission" in method_raw:
>     method = "SUB"
> elif method_raw.startswith("TKO"):
>     method = "TKO"
> elif method_raw.startswith("KO"):
>     method = "KO"
> else:
>     method_map = {
>         "SUB": "SUB",  # already-collapsed input from other paths
>         "Unanimous Decision": "UNY DEC",
>         "Split Decision":    "SPLIT DEC",
>         "Majority Decision": "MAJ DEC",
>         "Decision": "DEC",
>         "Draw": "Draw",
>     }
>     if method_raw in method_map:
>         method = method_map[method_raw]
>     else:
>         print(f"[METHOD] unmapped engine method: {method_raw!r}")
>         method = method_raw

## 2. Gates

### Pre-edit discrimination (`outputs/method_label1/edit/01_pre.txt:14-17`):
> PRE-STATE expectations:
>   method == 'TKO (Groun' on all 3   : PASS
>   ko_wins counter == 0              : PASS
>   headline 'grinds out the decision': PASS

### Post-edit check (`outputs/method_label1/edit/03_post.txt:12-15`):
> POST-STATE expectations:
>   method == 'TKO' on all 3   : PASS
>   ko_wins counter == 3       : PASS
>   headline is KO/TKO line    : PASS

### Vocabulary (post follow-up) — `outputs/method_label1/edit/05_followup.txt:99-103`:
> warnings from 24-string vocab: 0 (expect 0)
>
> CONTROL: feed 'Corner Stoppage' (unmapped) -> method='Corner Stoppage'
>   warning fired? 1 (expect 1)
>   warning text: [METHOD] unmapped engine method: 'Corner Stoppage'

Vocab table rows at `outputs/method_label1/edit/05_followup.txt:72-97` — 26 rows
(8 KO variants + 9 TKO variants + 4 Submission forms + 4 Decision buckets + 1 Draw).
The probe print label says "24-string" but the array that was fed has 26 strings;
the "24" in the print is a stale literal in the probe and is false-as-written
(the actual array iterated covers all 26). See §5 last item.

### Three-arm save diff (`outputs/method_label1/edit/05_followup.txt:143-151`):
> save date-scrubbed diff [ai40 vs pinned run2]: 0 paths
> save date-scrubbed diff [neg vs ODDS-REMOVE1 post2 neg]: 0 paths
> save date-scrubbed diff [offer vs ODDS-REMOVE1 post2 offer]: 5 paths
>     .completed_events[4].fights[0].method: 'TKO (Groun'!='TKO'
>     .fighters.86cc36a7.fight_history[6].method: 'TKO (Groun'!='TKO'
>     .fighters.96427893-8db.fight_history[0].method: 'TKO (Groun'!='TKO'
>     .fighters.96427893-8db.ko_wins: 0!=1
>     .news_items[14].headline: '📋 Arjun Wongsawat grinds out the decision — showing championship mentality'!='💥 Arjun Wongsawat puts the division on notice — TKO finish at Cage Dynasty 66'

### Log/snap/bal byte-identical check `outputs/method_label1/edit/05_followup.txt:152-160`:
> ## STEP 4 — log/snap/bal byte-identical check vs pinned (neg + offer)
> -- neg vs ledger_base_neg1.{log,snap,bal} --
>   log: pinned=2715d19226a4ac5acf3a0cf82fec9102ddfb720536f1233bf3e4eafe3b881e22 measured=2715d19226a4ac5acf3a0cf82fec9102ddfb720536f1233bf3e4eafe3b881e22  MATCH
>   snap: pinned=6c1a20843061308e59b2d376ae0b849d95cb7b62550bb874daf39a2bb4e33957 measured=6c1a20843061308e59b2d376ae0b849d95cb7b62550bb874daf39a2bb4e33957  MATCH
>   bal: pinned=e7d6df4203dbcfb72fff06bed8749cc6ec21c113f573868b445de0cafde4a080 measured=e7d6df4203dbcfb72fff06bed8749cc6ec21c113f573868b445de0cafde4a080  MATCH
> -- offer vs ODDS-REMOVE1 post2/offer.{log,snap,bal} --
>   log: pinned=0e31ee7303bee7477a77c461a3726fbd1b6670ae3ee31a0ae4cd9e783b91714e measured=0e31ee7303bee7477a77c461a3726fbd1b6670ae3ee31a0ae4cd9e783b91714e  MATCH
>   snap: pinned=86e9f62e5b7e82f77c53a53d9ee7e1d9d2fe933bdbc679dd02e23fa2da3ce7b8 measured=86e9f62e5b7e82f77c53a53d9ee7e1d9d2fe933bdbc679dd02e23fa2da3ce7b8  MATCH
>   bal: pinned=30e995292e01bfeb604bc6d38b8b02f696d3f6e38ddb35ea621b852557398c14 measured=30e995292e01bfeb604bc6d38b8b02f696d3f6e38ddb35ea621b852557398c14  MATCH

## 3. Measured

- Pre-edit `method` stored on the player's 3 TKO (Ground and Pound)
  wins = `'TKO (Groun'` (3/3); post-edit = `'TKO'` (3/3).
  `outputs/method_label1/edit/01_pre.txt:7-9` + `outputs/method_label1/edit/03_post.txt:6-8`.
- Pre-edit `winner.ko_wins` after 3 TKO wins = `0`; post-edit = `3`.
  `outputs/method_label1/edit/01_pre.txt:16` + `outputs/method_label1/edit/03_post.txt:14`.
- 26-string vocab → 0 warnings after follow-up adding `"Draw": "Draw"`;
  contrived `"Corner Stoppage"` → 1 warning, method preserved.
- Fight digests at `34b9cd0`:
  ai40 `b781c90d56c139e1e1ff9c32196207f83b62e2fc0fd2d1f0e2027fe5eb2bc6e7` (n=306, = pinned),
  offer `a3a4bdc56b8e938ddb946d1ec2f7f4d38b1657dd00ebfc9bb2fcaa7f46a6a448` (n=55, new),
  neg `20e96e5aff1425ee6566f8bcae360dc34bb5020e35cb6cbed4ea83a52ca1c6f8` (n=103, = pinned).
  Source `outputs/method_label1/edit/05_followup.txt:202-203`:
> offer2 fight digest             = a3a4bdc56b8e938ddb946d1ec2f7f4d38b1657dd00ebfc9bb2fcaa7f46a6a448 (n=55)
> neg2 fight digest               = 20e96e5aff1425ee6566f8bcae360dc34bb5020e35cb6cbed4ea83a52ca1c6f8 (n=103, = pinned)

## 4. Not measured

- Multi-seed: all measurements pinned to `20261114`
  (`outputs/ledger_s2_player_offer_run.py:10`).
- PA runtime: local-only.
- Downstream ko_wins effects beyond the 8-week offer arm window
  (popularity feeds, nickname gates, yearly awards; offer arm ends at
  wk 8 and no later state exists).
- `ko_losses`/`sub_losses` on the loser: assigned as an undeclared
  attribute and not written by the save serializer. See §5.

## 5. False as written

- **(INFERRED, cause not re-measured)** Gate 0 predicted the offer arm's
  snap and log would change. They did not — `outputs/method_label1/edit/05_followup.txt:154-160`
  shows offer log + snap + bal byte-identical to the ODDS-REMOVE1 post2
  baselines. Only the save differs. The `method` string never surfaces
  in stdout output of the arm or in any of the three snap stores the
  arm writes (`_ai_deferred_bookings`, `_scheduled_fights`,
  `_upcoming_cards` — defined in `outputs/ledger_s2_player_offer_run.py`'s
  `_s2_canonical` snapshot). It lives in `_completed_events` which snap
  does not capture. INFERRED because the exact reason the log is
  identical was not re-instrumented; the explanation is a code-read.

- The architect edit prompt step 4c named `ledger_base_offer1.save` and
  `ledger_base_neg1.save` as the baselines. Those files are
  pre-ODDS-REMOVE1 (carry `mc_odds` keys the `7531221` commit removed).
  The correct post-ODDS-REMOVE1 baselines for the gate were the
  ODDS-REMOVE1 ship post2 saves. Documented at
  `outputs/method_label1/edit/04_gate.txt:114-118`.

- The architect prompt's expected set listed `ko_losses` under step 4c.
  `ko_losses` is assigned (`loser.ko_losses = getattr(loser,
  'ko_losses', 0) + 1`) at `cage_dynasty_web/game_bridge.py:5397`,
  `:14238` and `:18385`.
  `FighterRecord` (cage_dynasty_web/game_state.py:90) declares `ko_wins`
  and `sub_wins` as dataclass fields at `:127-128`; `ko_losses` is NOT
  declared. The save serializer `FighterRecord.to_dict` at
  `cage_dynasty_web/game_state.py:169-170` lists:
>             "ko_wins": self.ko_wins,
>             "sub_wins": self.sub_wins,

  `ko_losses` / `sub_losses` are NOT listed in `to_dict`. Pre-existing
  persistence gap, not caused by this edit. Backlog row LOSS-COUNTERS1
  files this for future.

- `outputs/method_label1/edit/REPORT.md:109` — the only "24" claim:
> - Multi-seed: pinned to `20261114`. Other seeds would exercise different engine strings (different TKO/KO variants) but the mapping covers all 24 strings per step 3.

  The vocab table at `outputs/method_label1/edit/05_followup.txt:72-97`
  has 26 rows (verified earlier in §2). The commit message says 26.
  REPORT.md L109 says 24 and is false.

## 6. Baselines (pinned, untracked, at `34b9cd0`)

```
cf3f00206145152dd91c486189a6d6000210007eab448aa7b15a5f2096dda4c5  outputs/ledger_base_offer2.save
9020bd7e09323aafeca36f03405339ce2738a8e90f8b7b037cab69aadecc8b38  outputs/ledger_base_neg2.save
```

ai40 baseline unchanged: `outputs/ledger_base_run2.save` from
ODDS-REMOVE1 ship. `outputs/ledger_base_offer1.save` and
`outputs/ledger_base_neg1.save` are PRE-ODDS-REMOVE1 and SUPERSEDED by
`offer2`/`neg2`.

## 7. Deploy

Not deployed. PA at `e1a6288` per `claude/deploy15_2026-12-06.md`.
`34b9cd0` is local + origin only.
