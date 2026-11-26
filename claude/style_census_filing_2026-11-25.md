# Style-census filing — 2026-11-25

---

## §1 Scope and instruments

**HEAD.** `2b4356232b511752a2d5720e0a304a4d93667c7a` on `main` at
sandbox build time (outputs/style_census_part3.txt:7-9;
outputs/post_census_probes.txt:9).

**Fixed column.** 5 seed sets × 1,080 fights per set = **5,400 fights
total**, one world seed `20261114`
(outputs/style_census_part3.txt:546; outputs/style_census_part3.txt:805:
`fixed-pop sweep complete: 5400 fights in 1657.6s`; branch tally header
outputs/style_census_part3.txt:808; pairing-side label appearances
outputs/style_census_part3.txt:861). The F1 harness patches uuid4 to a
seeded `random.Random(seed).getrandbits(128)` stream before any game
import (outputs/style_census_part3.txt:5707-5712).
sys.settrace is attached and keyed on the 51 registered branch ids
(outputs/style_census_part3.txt:379-397). Harness run header
outputs/style_census_part3.txt:410-410.

**Live column.** One untraced live world, seed `20261114`, 52 weeks,
`TARGET=400` → **402 captured real fights**, 43,550 MC iterations
skipped (outputs/style_census_part3.txt:6434-6434). Replay via
subprocess-per-pass produced a byte-identical `result_sha` across
untraced and traced passes
(outputs/style_census_part3.txt:6500-6509). **Trend only — one world.**
The 51 branch ids are re-counted on the 402-fight replay pickle
(outputs/style_census_part3.txt:6507-6513).

**AI-vs-AI only.** V3 over 3 weeks on the same seed measured zero
`_run_real_engine` calls and 18 `_simulate_card_fights` calls
(outputs/post_census_probes.txt:1010-1010 week-by-week line;
outputs/post_census_probes.txt:1020-1022 V3c SUMMARY block). Every
real-fight call in the 3-week probe went through the AI-vs-AI path.
Whether **any** of the 402 F4a-world fights was player-involved is
**INFERRED** (no 52-week `_run_real_engine` count on disk; see §11
PLAYER-PATH-UNMEASURED1). All live numbers in this filing read as
**AI-vs-AI (no player fight was ever measured)**.

---

## §2 Branch tally — all 51 ids (F5 block of record)

Columns: cond / body / effect per-fire counts for the fixed column
(F1d sweep of record, 5,400 fights) and the live column (F4 replay,
402 fights). Source of record: the F5 per-branch block at
outputs/style_census_part3.txt:6569-6720. The T4 table at
outputs/style_census_part3.txt:3754-3862 is NOT the source here —
see §10.a item 0 for why.

**Sanity gates.** Before the table:

- BR-FE-14 fixed body in the F5 block = **45,748** (NOT 49,423).
  Cited at outputs/style_census_part3.txt:6611-6611
  (`control: cond_f1d=122417 body_f1d=45748 effect_f1d=0 |
  cond_live=7451 body_live=3079 effect_live=0`). GATE PASS.
- Live `select_action` total = 51,443, cited at
  outputs/style_census_part3.txt:6689-6689
  (`cond_live=51443 ...`). The largest live body in the F5 block
  is BR-FE-43 body_live=51443 (equals, does not exceed) at
  outputs/style_census_part3.txt:6698-6698. GATE PASS.

**Table.** `c` = cond_fires, `b` = body_fires, `e` = effect_fires.
Each row cites its F5-block source range.

| id | fixed c / b / e | live c / b / e | verdict |
|---|---|---|---|
| BR-FE-01 | 236,315 / 196,922 / — | 17,285 / 17,368 / — | effect fired (outputs/style_census_part3.txt:6570-6572) |
| BR-FE-02 | 236,315 / 8,746 / — | 17,285 / 702 / — | effect fired (outputs/style_census_part3.txt:6573-6575) |
| BR-FE-03 | 293,600 / 293,600 / — | 27,796 / 27,796 / — | effect fired (outputs/style_census_part3.txt:6576-6578) |
| BR-FE-04 | 236,315 / 4,972 / — | 17,285 / 719 / — | effect fired (outputs/style_census_part3.txt:6579-6581) |
| BR-FE-05 | 231,343 / 7,679 / — | 16,566 / 888 / — | effect fired (outputs/style_census_part3.txt:6582-6584) |
| BR-FE-06 | 223,664 / 18,111 / 18,111 | 15,678 / 1,306 / 1,306 | effect fired (outputs/style_census_part3.txt:6585-6587) |
| BR-FE-07 | 18,111 / 5,965 / — | 1,306 / 437 / — | effect fired (outputs/style_census_part3.txt:6588-6590) |
| BR-FE-08 | 12,146 / 3,266 / — | 869 / 225 / — | effect fired (outputs/style_census_part3.txt:6591-6593) |
| BR-FE-09 | 205,553 / 17,727 / — | 14,372 / 2,218 / — | effect fired (outputs/style_census_part3.txt:6594-6596) |
| BR-FE-10 | 187,826 / 27,150 / — | 12,154 / 1,923 / — | effect fired (outputs/style_census_part3.txt:6597-6599) |
| BR-FE-11 | 27,150 / 6,911 / — | 1,923 / 820 / — | effect fired (outputs/style_census_part3.txt:6600-6602) |
| BR-FE-12 | 160,676 / 15,997 / 15,997 | 10,231 / 1,320 / 1,320 | effect fired (outputs/style_census_part3.txt:6603-6605) |
| BR-FE-13 | 144,679 / 22,262 / — | 8,911 / 1,460 / — | effect fired (outputs/style_census_part3.txt:6606-6608) |
| BR-FE-14 | 122,417 / 45,748 / — | 7,451 / 3,079 / — | effect fired (outputs/style_census_part3.txt:6609-6611) |
| BR-FE-15 | 76,669 / 10,693 / — | 4,372 / 669 / — | effect fired (outputs/style_census_part3.txt:6612-6614) |
| BR-FE-16 | 65,976 / 14,961 / 6,215 | 3,703 / 1,266 / 564 | effect fired (outputs/style_census_part3.txt:6615-6617) |
| BR-FE-17 | 14,961 / 8,746 / — | 1,266 / 531 / — | effect fired (outputs/style_census_part3.txt:6618-6620) |
| BR-FE-18 | 51,015 / 0 / — | 2,437 / 0 / — | **gate evaluated, never passed** — `tokens=['sambo']`; SAMBO never in rosters, MEASURED (outputs/style_census_part3.txt:6621-6623) |
| BR-FE-19 | 51,015 / 36,152 / — | 2,437 / 1,624 / — | effect fired (outputs/style_census_part3.txt:6624-6626) |
| BR-FE-20 | 14,863 / 6,705 / — | 813 / 501 / — | effect fired (outputs/style_census_part3.txt:6627-6629) |
| BR-FE-21 | 54,162 / 10,694 / — | 3,911 / 640 / — | effect fired (outputs/style_census_part3.txt:6630-6632) |
| BR-FE-22 | 10,694 / 1,895 / — | 640 / 126 / — | effect fired (outputs/style_census_part3.txt:6633-6635) |
| BR-FE-23 | 43,468 / 1,955 / — | 3,271 / 341 / — | effect fired (outputs/style_census_part3.txt:6636-6638) |
| BR-FE-24 | 41,513 / 4,473 / — | 2,930 / 452 / — | effect fired (outputs/style_census_part3.txt:6639-6641) |
| BR-FE-25 | 37,040 / 6,577 / — | 2,478 / 417 / — | effect fired (outputs/style_census_part3.txt:6642-6644) |
| BR-FE-26 | 30,463 / 4,228 / — | 2,061 / 372 / — | effect fired (outputs/style_census_part3.txt:6645-6647) |
| BR-FE-27 | 26,235 / 2,762 / — | 1,689 / 123 / — | effect fired (outputs/style_census_part3.txt:6648-6650) |
| BR-FE-28 | 23,473 / 8,533 / — | 1,566 / 567 / — | effect fired (outputs/style_census_part3.txt:6651-6653) |
| BR-FE-29 | 14,940 / 1,931 / — | 999 / 187 / — | effect fired (outputs/style_census_part3.txt:6654-6656) |
| BR-FE-30 | 13,009 / 3,664 / — | 812 / 307 / — | effect fired (outputs/style_census_part3.txt:6657-6659) |
| BR-FE-31 | 9,345 / 3,465 / — | 505 / 131 / — | effect fired (outputs/style_census_part3.txt:6660-6662) |
| BR-FE-32 | 5,880 / 3,927 / — | 374 / 140 / — | effect fired (outputs/style_census_part3.txt:6663-6665) |
| BR-FE-33 | 3,927 / 534 / — | 140 / 58 / — | effect fired (outputs/style_census_part3.txt:6666-6668) |
| BR-FE-34 | 51,699 / 17,987 / — | 4,931 / 1,677 / — | effect fired (outputs/style_census_part3.txt:6669-6671) |
| BR-FE-35 | 33,712 / 3,869 / 3,511 | 3,254 / 302 / 292 | effect fired (outputs/style_census_part3.txt:6672-6674) |
| BR-FE-36 | 0 / 0 / 0 | 0 / 0 / 0 | **block never evaluated** — MEASURED (outputs/style_census_part3.txt:6675-6677). READ: a grep for any assignment of the six `INFERIOR_POSITIONS` to `fight_state.position` or `new_position` returns nothing, and the same grep on the TOP positions returns hits (outputs/style_census_part3.txt:7163-7167). |
| BR-FE-37 | 0 / 0 / 0 | 0 / 0 / 0 | **block never evaluated** — outer `LEG_ENTANGLEMENT_POSITIONS` reached 886 times in the F2 outer-test block (outputs/style_census_part3.txt:6175-6175: `outer_true=886 secured_true=0`); `position_secured` never True because `position_duration` never increments in the live path (outputs/post_census_probes.txt:162-166, outputs/post_census_probes.txt:187-212). Block never evaluated row at outputs/style_census_part3.txt:6678-6680. |
| BR-FE-38 | 0 / 0 / 0 | 0 / 0 / 0 | **block never evaluated** — outer LEG_ENT reached 886 times; secured never True (outputs/style_census_part3.txt:6176-6176: `outer_true=886 secured_true=0`; same mechanism as BR-FE-37 per outputs/post_census_probes.txt:187-212; F5-block row outputs/style_census_part3.txt:6681-6683). |
| BR-FE-39 | 0 / 0 / 0 | 0 / 0 / 0 | **block never evaluated** — outer GUARD bottom reached 47,925 times; secured never True (outputs/style_census_part3.txt:6177-6177: `outer_true=47925 secured_true=0`; same pd mechanism per outputs/post_census_probes.txt:187-212; F5-block row outputs/style_census_part3.txt:6684-6686). |
| BR-FE-40 | 611,322 / 97,753 / 9,339 | 51,443 / 6,444 / 540 | effect fired (outputs/style_census_part3.txt:6687-6689) |
| BR-FE-41 | 611,322 / 376 / — | 51,443 / 36 / — | effect fired (outputs/style_census_part3.txt:6690-6692) |
| BR-FE-42 | 611,322 / 0 / 0 | 51,443 / 0 / 0 | **gate evaluated, never passed** — `tokens=['KARATE']`; KARATE never in rosters, MEASURED (outputs/style_census_part3.txt:6693-6695) |
| BR-FE-43 | 611,322 / 611,322 / — | 51,443 / 51,443 / — | effect fired (outputs/style_census_part3.txt:6696-6698) |
| BR-FE-44 | 163,460 / 60,104 / — | 14,032 / 5,066 / — | effect fired (outputs/style_census_part3.txt:6699-6701) |
| BR-FE-45 | — / — / — | — / — / — | **block never evaluated** — host function is `simulate_exchange`, `func_enters[simulate_exchange] f1d=0 live=0` BY CONSTRUCTION of the live-path call graph (outputs/style_census_part3.txt:6702-6704). |
| BR-FE-46 | — / — / — | — / — / — | **block never evaluated** — same dead host (outputs/style_census_part3.txt:6705-6707). |
| BR-FI-01 | 300,724 / 60,378 / — | 24,862 / 4,167 / — | effect fired (outputs/style_census_part3.txt:6708-6710) |
| BR-FI-02 | 198,918 / 18,071 / 0 | 16,072 / 1,276 / 0 | **gate passed, effect never fired** — MUAY_THAI gate reaches the body but `_sv == 'knee_head'` is never taken; BY CONSTRUCTION of the strike menu (outputs/style_census_part3.txt:6711-6713; outputs/style_census_part3.txt:6260-6274). |
| BR-FI-03 | 198,918 / 0 / 0 | 16,072 / 0 / 0 | **gate evaluated, never passed** — `tokens=['BRAWLER']`; BRAWLER never in rosters, MEASURED (outputs/style_census_part3.txt:6714-6716) |
| BR-FI-04 | 198,918 / 5,476 / — | 16,072 / 601 / — | effect fired (outputs/style_census_part3.txt:6717-6719) |
| BR-FI-05 | 7,799 / 7,799 / — | 485 / 485 / — | effect fired (outputs/style_census_part3.txt:6720-6722) |

**Fire counts.** Recounted from the table above, body > 0.

Headline: **42 of 51 run their body on both columns; BR-FI-02 is
one of the 42 and its head-knee effect arm never fires; 9 never
run.**

- Fires on the fixed column (body_f1d > 0): **42 of 51**.
- Fires on the live column (body_live > 0): **42 of 51**.
- Fires on neither (body = 0 on both): **9 of 51** — BR-FE-18
  (outputs/style_census_part3.txt:6621-6623); BR-FE-36
  (outputs/style_census_part3.txt:6675-6677); BR-FE-37
  (outputs/style_census_part3.txt:6678-6680); BR-FE-38
  (outputs/style_census_part3.txt:6681-6683); BR-FE-39
  (outputs/style_census_part3.txt:6684-6686); BR-FE-42
  (outputs/style_census_part3.txt:6693-6695); BR-FE-45
  (outputs/style_census_part3.txt:6702-6704; host is dead,
  body not tracked); BR-FE-46
  (outputs/style_census_part3.txt:6705-6707; same dead host);
  BR-FI-03 (outputs/style_census_part3.txt:6714-6716).

Ids non-zero on one column and zero on the other (body-granularity):
**none** — every id with body>0 on fixed is non-zero on live and
vice versa.

BR-FI-02 is body-positive on both columns (18,071 / 1,276) but
effect-zero on both (0 / 0); counted as a fire under the body > 0
rule used here and listed again under the effect-line roll-up in
§10.a item 10 and §11 STRIKES-UNREACHABLE1.

**Effect-arm registrations.** The F1 tracer registers a separate
effect-arm counter for exactly 12 ids (verbatim at
outputs/style_census_tracer_f1.py:65-78): BR-FE-06, BR-FE-12,
BR-FE-16, BR-FE-35, BR-FE-36, BR-FE-37, BR-FE-38, BR-FE-39,
BR-FE-40, BR-FE-42, BR-FI-02, BR-FI-03. The table's effect cell
is `—` for the other 39 ids (no separate effect arm).

**Footnote on BR-FE-01.** Body counts in the F5 block for
BR-FE-01 are **doubled** under sys.settrace per the P8b probe
(outputs/post_census_probes.txt:655-670). Real body executions
for BR-FE-01 equal the recorded count divided by 2. All other
rows in the table are assumed single-counted; no equivalent
doubling probe was taken on them.

---

## §3 Label assignment as measured

**Score rule.** `world_init.FighterGenerator._phase_b_derive_style` —
template-path precedence, then score-rule argmax, then country bump,
then Balanced test. Verbatim docstring + body at
outputs/style_census_part3.txt:5744-5789 (F6a) and the dict +
constants at outputs/style_census_part3.txt:7013-7083 (G1).

**Template-path-first rule.** `if template_name and template_name in
_templates: return _templates[template_name]['style']`
(outputs/style_census_part3.txt:5765-5768). Template fighters inherit
the template's `style` key and never reach the argmax step. Non-
template fighters fall through to the score dict at
outputs/style_census_part3.txt:5779-5789.

**Weight sums per label** (verbatim arithmetic at
outputs/style_census_part3.txt:6955-6964):

    Wrestler         3.0+0.5+0.5 = 4.0
    BJJ Specialist   2.7+1.0+0.3 = 4.0
    Striker          3.0+0.5+0.3 = 3.8
    Muay Thai        3.0+1.0     = 4.0
    Pressure Fighter 2.5+0.8+0.5 = 3.8
    Ground & Pound   3.0+0.7+0.5 = 4.2  (highest)
    Sprawl & Brawl   3.0+0.5+0.5 = 4.0
    Counter Striker  3.0+0.7+0.4 = 4.1  (second)
    Point Fighter    2.7+0.8+0.4 = 3.9
    Clinch Fighter   3.0+1.0     = 4.0

**Country bump (×1.05).** Seven countries carry a favored label
(outputs/style_census_part3.txt:7029-7040). Over 883 captures on
seeds 1–3, 688 fell through the argmax path (template_name=None,
returned != 'Balanced'); **48 of 688 labels change** when the bump
is applied (outputs/post_census_probes.txt:495-497;
outputs/post_census_probes.txt:769-771).

**Balanced rule.** Three predicates ANDed
(outputs/post_census_probes.txt:568-572):

    gap_close      = second_score > 0 and top_score <= second_score * 1.08
    fams_tight     = family_spread <= 12
    sig_not_spike  = top_sig_val < 72

Source at outputs/style_census_part3.txt:7065-7081.

**Pooled headcount — ten seeds, fixed-column population**
(outputs/style_census_part3.txt:1325-1336, N=2,838):

    Counter Striker   428  (15.08%)
    Ground & Pound    397  (13.99%)
    Wrestler          379  (13.35%)
    Muay Thai         332  (11.70%)
    BJJ Specialist    294  (10.36%)
    Sprawl & Brawl    227  ( 8.00%)
    Balanced          192  ( 6.77%)
    Pressure Fighter  185  ( 6.52%)
    Clinch Fighter    181  ( 6.38%)
    Striker           174  ( 6.13%)
    Point Fighter      49  ( 1.73%)

**Actual vs equal-weight recomputation** on the 688 argmax-path
fighters from the P6 probe (WITH country bump)
(outputs/post_census_probes.txt:523-534):

    label                     actual   normalized
    BJJ Specialist                82         91
    Clinch Fighter                43         46
    Counter Striker              108         66
    Ground & Pound               122         66
    Muay Thai                     92         86
    Point Fighter                 17         39
    Pressure Fighter              21         39
    Sprawl & Brawl                60         71
    Striker                       35         66
    Wrestler                     108        118

**Mean overall per label (T7 corrected, pooled seeds 1-3, N=883).**
One line each, cited:

    Wrestler            n=124  mean_ovr=57.8  (outputs/style_census_part3.txt:4501-4501)
    Ground & Pound      n=122  mean_ovr=61.2  (outputs/style_census_part3.txt:4521-4521)
    Counter Striker     n=122  mean_ovr=58.5  (outputs/style_census_part3.txt:4541-4541)
    Muay Thai           n=92   mean_ovr=58.6  (outputs/style_census_part3.txt:4561-4561)
    BJJ Specialist      n=91   mean_ovr=58.6  (outputs/style_census_part3.txt:4581-4581)
    Balanced            n=77   mean_ovr=48.2  (outputs/style_census_part3.txt:4601-4601)
    Sprawl & Brawl      n=74   mean_ovr=54.5  (outputs/style_census_part3.txt:4621-4621)
    Striker             n=61   mean_ovr=54.0  (outputs/style_census_part3.txt:4641-4641)
    Pressure Fighter    n=60   mean_ovr=54.3  (outputs/style_census_part3.txt:4661-4661)
    Clinch Fighter      n=43   mean_ovr=54.9  (outputs/style_census_part3.txt:4681-4681)
    Point Fighter       n=17   mean_ovr=57.7  (outputs/style_census_part3.txt:4701-4701)

**F6g column VOID.** F6g's "actual vs normalized-weight
recomputation" table at outputs/style_census_part3.txt:6336-6347
is **VOID** because its recomputation matched **641/688** of the
real function
(outputs/style_census_part3.txt:7487-7487:
`recomputed == original: 641/688`). Cause: the country bump
(×1.05) was omitted from the recomputation; P6 added the bump and
recomputed 688/688
(outputs/post_census_probes.txt:490-490:
`recomputed == original (WITH country bias): 688 / 688  MATCH`;
outputs/post_census_probes.txt:491-493: G6's match-688/688 gate
PASSES once the country bias is added, closing the G6 VOID). The
P6 table above is the reading of record.

---

## §4 Prospects (real population, G8 generator)

**Drawn label vs derived label.** On the real `generate_starting_prospects`
pipeline, agreement is **109 / 500 = 21.8%**
(outputs/style_census_part3.txt:7554-7556). F6d's earlier 129/500 =
25.8% used `generate_prospect_attributes` directly
(outputs/style_census_part3.txt:6890-6890); F6d is superseded by G8
for prospect-path measurement
(outputs/style_census_part3.txt:7709-7709).

**Balanced on the real prospect population.** V4 reproduces the
expected 243/500 Balanced gate
(outputs/post_census_probes.txt:1083-1083; three-test pass rates at
outputs/post_census_probes.txt:1086-1089):

    gap_close                  358/500 = 71.6%
    fams_tight                 433/500 = 86.6%
    sig_not_spike              354/500 = 70.8%
    all three                  243/500 = 48.6%

Returned-label distribution at
outputs/post_census_probes.txt:1104-1115.

**P7's 128/500 was a synthetic population.** P7 called
`generate_prospect_attributes` directly 500 times with per-call
random `overall ∈ [55,80]` and a round-robin `FIGHTING_STYLES` draw
— not the real generator (outputs/post_census_probes.txt:1120-1127).
Balanced was 128/500 = 25.6%
(outputs/post_census_probes.txt:577-577,
outputs/post_census_probes.txt:587-587,
outputs/post_census_probes.txt:595-595,
outputs/post_census_probes.txt:1123-1123). **FALSE AS WRITTEN** as a
prospect figure; the true prospect number is 243/500.

---

## §5 Ground game

**`position_duration` never increments in the live path.** Four write
sites in `fight_engine.py` — init L1163, `new_round` reset L1215,
grappling-outcome reset L3658, `simulate_exchange` increment L3933
(outputs/post_census_probes.txt:162-166). The live
`NarratedFightSimulator._simulate_exchange` does NOT call
`fight_engine.simulate_exchange` (outputs/post_census_probes.txt:178-184).
Measured: pd=0 in **54,521 select_action calls across 500 fights**
(outputs/post_census_probes.txt:190-190;
outputs/post_census_probes.txt:192-212 — all 17 positions read 0).

**Back-mount and truck share of all action picks.**

Fixed-column — F1d position_crosstab over 611,322 select_action
entries (outputs/style_census_part3.txt:6129-6151):

    pos            count    secured   share
    BACK_MOUNT     109,465  25,324    17.9%  (outputs/style_census_part3.txt:6135-6135)
    TRUCK           20,516  17,548     3.4%  (outputs/style_census_part3.txt:6140-6140)

Both right-hand columns (count and secured) cited.

Live-column — **NOT FOUND**. Blocks searched in
outputs/style_census_part3.txt:
- F2 `position_crosstab` at outputs/style_census_part3.txt:6129-6151
  (fixed sweep only; heading says "over the F1d sweep, 613k
  select_action calls").
- D3 `position_counts` at outputs/style_census_part3.txt:5456-5465
  (recorded as empty: tracer's call-event fires before `position`
  is in locals; reads `{'(none)': 172369}`).
- F5 block cond_live at outputs/style_census_part3.txt:6569-6720
  carries total `cond_live=51443` (for host=select_action ids at
  outputs/style_census_part3.txt:6689-6689 and
  outputs/style_census_part3.txt:6698-6698) but does not break
  down by position.
- G2 `POSITIONS` at outputs/style_census_part3.txt:7088-7224 —
  READ-only analysis of the position-secured code + verbatim
  assignment-site grep; the only count rows are
  `FULL_GUARD_BOTTOM|is_top=True|secured=False 1564` and
  `FULL_GUARD_TOP|is_top=False|secured=False 1754` at
  outputs/style_census_part3.txt:7223-7224 (fixed-pop, not live).
  No BACK_MOUNT or TRUCK live × is_top table in this block.
No live-column BACK_MOUNT / TRUCK n= against 51,443 exists in the
two source files.

**Bottom fighter in MOUNT / SIDE_CONTROL_TOP / BACK_MOUNT —
0 grappling actions across 500 fights**
(outputs/post_census_probes.txt:283-285):

    mount|is_top=False                strike 541   sub 2     grapple 0
    side_control_top|is_top=False     strike 791   sub 2     grapple 0
    back_mount|is_top=False           strike 1197  sub 11    grapple 0

Cause: the `else: # Bottom position` branch at
outputs/post_census_probes.txt:308-316 enumerates only `_BOTTOM`-named
positions.

**Back-mount top fighter — all ELBOW_UPWARD.** V5c total
ELBOW_UPWARD across 500 fights = 11,508
(outputs/post_census_probes.txt:1224-1224); 8,096 of those from the
TOP fighter in BACK_MOUNT (outputs/post_census_probes.txt:1226-1226;
8,096 of 11,508 = 70.3% at
outputs/post_census_probes.txt:1413-1417). Cause:
`get_available_strikes` has no is_top BACK_MOUNT case; falls through
to `return [StrikeType.ELBOW_UPWARD]` at fe:1599
(outputs/post_census_probes.txt:300-305).

**`dominant_control_duration` counts position changes, carries
across direct position writes.** Mechanism recorded at
outputs/post_census_probes.txt:1366-1405. The live-path direct
`fight_state.position =` writes at fi:1055, 1646, 1659, 1760, 1911,
2295 bypass `apply_position_change` and do not reset dcd. Traced-
fight observation of dcd carrying through: same range.

**Closed guard registers no top fighter.** V5c
(outputs/post_census_probes.txt:1252-1252:
`closed_guard_bottom      top=0    bot=83   n=83`). Cause **NOT
ESTABLISHED** by this filing; the probe's own hypothesis at
outputs/post_census_probes.txt:1252-1264 is `GUARD_PULL` setting
`new_top=None`, but no measurement in the two sources isolates that
as the only reachable path into `closed_guard_bottom`.

---

## §6 Strikes

**Nine `StrikeType` values on no branch of `get_available_strikes`.**
P8c (outputs/post_census_probes.txt:683-691):

    BACKFIST              NOT in any branch
    SIDE_KICK             NOT in any branch
    SPINNING_BACK_KICK    NOT in any branch
    WHEEL_KICK            NOT in any branch
    AXE_KICK              NOT in any branch
    OBLIQUE_KICK          NOT in any branch
    KNEE_HEAD             NOT in any branch
    ELBOW_VERTICAL        NOT in any branch
    ELBOW_SPINNING        NOT in any branch

All nine have `STRIKE_PROPERTIES` entries
(outputs/post_census_probes.txt:693-693) but no `return [...]` in
`get_available_strikes` contains them. The head-knee bonus at
fi:1375 and the WHEEL_KICK / SPINNING_BACK_KICK spin bonus at
fe:2666 are unreachable
(outputs/post_census_probes.txt:693-740;
outputs/style_census_part3.txt:6260-6274).

**Per-strike distribution across 500 fights (G3 corrected,
MEASURED).** From outputs/style_census_part3.txt:7298-7331:

    elbow_upward           12,207
    gnp_elbow               6,206
    gnp_punch               4,217
    gnp_hammer_fist         2,082
    leg_kick                1,869
    cross                   1,629
    flying_knee             1,584
    calf_kick               1,582
    clinch_knee             1,582
    front_kick              1,572
    head_kick               1,571
    hook                    1,553
    uppercut                1,536
    overhand                1,528
    jab                     1,513
    body_kick               1,480
    knee_body                 801
    elbow_horizontal          786
    clinch_elbow              767
    superman_punch            742
    dirty_boxing              354
    axe_kick                    0
    backfist                    0
    elbow_spinning              0
    elbow_vertical              0
    knee_head                   0
    oblique_kick                0
    side_kick                   0
    spinning_back_kick          0
    wheel_kick                  0

The ZERO-selection list at
outputs/style_census_part3.txt:7330-7331 is the same nine listed
in P8c.

---

## §7 Style matchup

### §7.1 Existing filings

**STYLE-MOD-REMOVE1 row — verbatim at claude/backlog.md:184-204.**

> - **STYLE-MOD-REMOVE1** [filed 2026-11-14, RULED 2026-11-14: remove, never fix] — Path A's style_mod winner-flip at game_bridge.py:18501-18504 is latent dead code under STYLE-DEAD1 (style_mod pinned to 0.0 via `_FightingStyleEnum(...)` value lookup + swallowed ValueError). Path B never computes it; the MC path computes style_mod and does not use it. Scope set at its own Gate 0. Addendum 2026-11-16: the two `_STYLE_STR_MAP.get` sites inside `_assemble_prefight` at game_bridge.py:17688-17689 fired 0 times in a 10-live-week unplanted run on c7fe846 (bridge-label control RUN A; claude/sub_rate1_cut_filing_2026-11-16.md embed 7).

**STYLE-DEAD1 row — NOT FOUND as a standalone row.** The identifier is
referenced only inside STYLE-MOD-REMOVE1 at claude/backlog.md:186-187.
No top-level STYLE-DEAD1 row exists at 2b43562
(`grep -n "^- \*\*STYLE-DEAD1\*\*" claude/backlog.md` returns no
matches).

**Current line numbers at 2b43562 vs older numbers in STYLE-MOD-REMOVE1
(code addresses in the row — verified by `grep -n` at HEAD e1e7f59
against cage_dynasty_web/game_bridge.py at 2b43562):**

- Winner-flip site: row says `game_bridge.py:18501-18504`; current
  at 2b43562 is `game_bridge.py:18385-18389`.
- `_STYLE_STR_MAP.get` sites: row says `game_bridge.py:17688-17689`;
  current at 2b43562 is `game_bridge.py:17577-17578`.

These re-locations are code-read against the working tree, not
against the two source documents of record, so they do not carry
`outputs/*.txt` citations in this filing.

### §7.2 What this census adds

**Reach is player-only.** V3 confirms compute_style_mod default
`False` on the `_assemble_prefight` signature; only `_run_real_engine`
(`game_bridge.py:18296`) and `_compute_mc_odds_for_fight` conditional
on `_player_involved` (`game_bridge.py:17675`) pass True
(outputs/post_census_probes.txt:1030-1040).

**0 calls / 0 ValueErrors under default** over 3 weeks — V3a summary
(outputs/post_census_probes.txt:1013-1019): `enum_calls_total: 0`,
`enum_ValueError_total: 0`, `gsm_calls_total: 1  (pos-control
contributes +1 before new_game)`.

**Under forcing, 0 calls in 2,318 assemblies.** P4 forced
`compute_style_mod=True` on every `_assemble_prefight`; observed at
wk=4 (killed): `n_assemble=2318 n_gsm=0 n_rre_flips=0`
(outputs/post_census_probes.txt:337-339).

**Never observed in a real player fight.** The two sources carry no
direct raise of `FightingStyle(<NAME>)` inside a real player-fight
`_assemble_prefight` path on disk. P4b enumerated all 23
label→enum-name mappings and measured 0/23 succeed through
`FightingStyle(NAME)` (outputs/post_census_probes.txt:355-355). The
step from "0/23 enum rows" to "fails every time at the live line" is
**INFERRED**.

---

## §8 Method mix in the live world (one world)

Rows verbatim from `method_counts_raw` in the F4a 402-fight capture
(outputs/style_census_part3.txt:6453-6482). **One world (seed
20261114, 52 weeks); trend only.** Enumeration:

| row | count | source |
|---|---:|---|
| Unanimous Decision                       | 172 | outputs/style_census_part3.txt:6454-6454 |
| TKO                                      | 77  | outputs/style_census_part3.txt:6455-6455 |
| TKO (Ground and Pound)                   | 28  | outputs/style_census_part3.txt:6456-6456 |
| Submission (armbar)                      | 22  | outputs/style_census_part3.txt:6457-6457 |
| TKO (Doctor Stoppage - Cuts)             | 20  | outputs/style_census_part3.txt:6458-6458 |
| Technical Submission (armbar)            | 10  | outputs/style_census_part3.txt:6459-6459 |
| TKO (Body Shot)                          | 8   | outputs/style_census_part3.txt:6460-6460 |
| Submission (rear_naked_choke)            | 7   | outputs/style_census_part3.txt:6461-6461 |
| TKO (Doctor Stoppage)                    | 7   | outputs/style_census_part3.txt:6462-6462 |
| Submission (calf_slicer)                 | 5   | outputs/style_census_part3.txt:6463-6463 |
| Technical Submission (twister)           | 5   | outputs/style_census_part3.txt:6464-6464 |
| Draw                                     | 5   | outputs/style_census_part3.txt:6465-6465 |
| Technical Submission (calf_slicer)       | 4   | outputs/style_census_part3.txt:6466-6466 |
| Submission (twister)                     | 4   | outputs/style_census_part3.txt:6467-6467 |
| Technical Submission (rear_naked_choke)  | 4   | outputs/style_census_part3.txt:6468-6468 |
| TKO (Body Shots)                         | 3   | outputs/style_census_part3.txt:6469-6469 |
| Majority Decision                        | 3   | outputs/style_census_part3.txt:6470-6470 |
| TKO (Leg Kicks)                          | 3   | outputs/style_census_part3.txt:6471-6471 |
| Submission (arm_triangle)                | 3   | outputs/style_census_part3.txt:6472-6472 |
| Submission (neck_crank)                  | 2   | outputs/style_census_part3.txt:6473-6473 |
| Submission (americana)                   | 2   | outputs/style_census_part3.txt:6474-6474 |
| Technical Submission (north_south_choke) | 1   | outputs/style_census_part3.txt:6475-6475 |
| Technical Submission (arm_triangle)      | 1   | outputs/style_census_part3.txt:6476-6476 |
| Technical Submission (von_flue_choke)    | 1   | outputs/style_census_part3.txt:6477-6477 |
| Submission (guillotine)                  | 1   | outputs/style_census_part3.txt:6478-6478 |
| Technical Submission (neck_crank)        | 1   | outputs/style_census_part3.txt:6479-6479 |
| Technical Submission (guillotine)        | 1   | outputs/style_census_part3.txt:6480-6480 |
| Submission (kimura)                      | 1   | outputs/style_census_part3.txt:6481-6481 |
| KO (Flying Knee)                         | 1   | outputs/style_census_part3.txt:6482-6482 |

Row sum = 172+77+28+22+20+10+8+7+7+5+5+5+4+4+4+3+3+3+3+2+2+1+1+1+1+1+1+1+1 = **402**. Matches capture count (outputs/style_census_part3.txt:6434-6434).

**Split Decision = 0 by complete enumeration.** No row with the
string "Split Decision" appears in the 29-row list; the three
decision rows above (Unanimous 172, Majority 3, Draw 5) sum with
the other 26 rows to exactly 402. Live world emitted zero Split
Decisions in 402 fights.

**Triangle choke = 0 by complete enumeration.** No row with any
substring "triangle_choke" / "Triangle Choke" (as distinct from the
"arm_triangle" sub) appears in the 29-row list. Live world emitted
zero triangle_choke submissions in 402 fights.

**Decisions / KO / TKO / Doctor / Submission / Technical Submission
category sums** (all derived from the rows above):

- Decisions (Unanimous+Majority+Draw) = 180.
- KO (non-TKO) = 1 (KO (Flying Knee)).
- TKO (all TKO* rows except Doctor Stoppage) = 77+28+8+3+3 = 119.
- Doctor stoppages (TKO (Doctor Stoppage*)) = 20+7 = 27.
- Submission (non-Technical) = 22+7+5+4+3+2+2+1+1 = 47.
- Technical Submission = 10+5+4+4+1+1+1+1+1 = 28.
- Technical share of all submissions = 28 / (47+28) = 28/75 ≈ 37.3%.

---

## §9 Harness facts

**Fixed sweep clean (V6).** F1 fixed-sweep harness reuses attrs
objects across 5,400 fights but does not pass gameplans; 100
reused-attrs fights produce 0 delta in boxing / kicks /
striking_defense (outputs/post_census_probes.txt:1289-1314,
with the five `d+0` rows at outputs/post_census_probes.txt:1300-1305).

**Gameplan dial mutates a reused object.** V6 positive control:
one fight with `Gameplan(aggression=+1)` raised the shared attrs
object by +4/+4 on boxing/kicks
(outputs/post_census_probes.txt:1311-1314). Any harness that reuses
attrs AND passes a non-neutral Gameplan will compound the mutation,
clamped at 99 (outputs/post_census_probes.txt:1334-1334).

**Reproducibility shown for 3 weeks / 18 fights only.** P5 ran the
F4a worker twice in separate OS processes, seed `20261114`,
LOJ_TARGET=50, MAX_WEEKS=3; both runs produced identical sha256 of
the real-results record (outputs/post_census_probes.txt:431-440).
3-week window flagged at outputs/post_census_probes.txt:460-464.

**Two-sided opportunity counts are one-direction lower bounds.**
G7's TWO_SIDED lambdas test only one orientation of `(f1, f2)`
except the BR-FE-45/46 mirror pair
(outputs/style_census_part3.txt:7521-7530). Each fight is recorded
once as a single pair via
`tr.log_label_pair(f1_lbl, f2_lbl)`
(outputs/post_census_probes.txt:610-640; call site
outputs/post_census_probes.txt:616-616).

**BR-FE-01 body counts are doubled under settrace.** P8b
traced 1+100 calls to `get_available_grappling_actions` with a
wrestler actor; L1677 read 202 line events against expected 101
(outputs/post_census_probes.txt:655-670). Matches the flag in
`outputs/style_census_g7_t4fix.py` per
outputs/post_census_probes.txt:621-741 and
outputs/style_census_part3.txt:7531-7544.

---

## §10 FALSE AS WRITTEN

### §10.a cc

0. **T4 table at outputs/style_census_part3.txt:3754-3862 carries a
   live column larger than the 402-fight world can produce and a
   fixed-column `49423` that disagrees with the F5 block's 45,748.**
   BR-FE-43 live column in the T4 table reads 294,570 at
   outputs/style_census_part3.txt:3845-3846 — greater than the live
   `select_action` total of 51,443 cited at
   outputs/style_census_part3.txt:6689-6689. BR-FE-14 fixed column
   in the T4 table reads 49,423 at
   outputs/style_census_part3.txt:3787-3788, vs 45,748 in the F5
   block at outputs/style_census_part3.txt:6611-6611. The two
   columns came from DIFFERENT runs: the T4 live column is from the
   earlier 3-week w1 live-capture log at
   outputs/style_census_part3.txt:3632-3632 (one JSON record
   `"BR-FE-43": 294570`), not the 402-fight F4 replay; the T4 fixed
   `49423` for BR-FE-14 is the hard-coded self-test number flagged
   FALSE AS WRITTEN at outputs/style_census_part3.txt:5684-5688.
   §2 of this filing uses the F5 block, not T4.

1. **F2 inferred "advance_week live play reaches these positions
   regularly" (BR-FE-36..39).** Contradicted by F4d measurement.
   Claim at outputs/style_census_part3.txt:6943-6949 (G0 (a)).
   Measurement: outputs/style_census_part3.txt:6675-6684.

2. **F6g "lower-weight-sum styles (Counter Striker, Ground & Pound)
   win more argmax contests than the normalized model expects".**
   Direction is inverted. Claim + correction at
   outputs/style_census_part3.txt:6951-6966 (G0 (b)).

3. **F3 labelled `:1377 (elif cond)` and `:1378 (damage mult)`.**
   Off by one line. Claim + correction at
   outputs/style_census_part3.txt:6968-6979 (G0 (c)).

4. **v6 closed with "Zero citation-correctness errors".** 7 of 38
   rows were tagged MISMATCH. Claim + correction at
   outputs/style_census_part3.txt:6981-7003 (G0 (d)).

5. **v4 §D7 self-test "BR-FE-14 fixed body = 49423".** Hard-coded
   to a non-reproducible count
   (outputs/style_census_part3.txt:5684-5688 G0 (b) v6 block;
   also outputs/style_census_part3.txt:4435-4438).

6. **v4 §D4 ratio "8.49x monitor3 slowdown".** Biased by a
   concurrent background sweep
   (outputs/style_census_part3.txt:5695-5705 G0 (d) v6 block).

7. **P7 "128/500 Balanced" presented as a prospect figure.** It
   is a synthetic-population figure; see §4 and
   outputs/post_census_probes.txt:1120-1127.

8. **"BR-FI-02 body=0" against its JSON.** The v4 §D2 follow-up
   said "BR-FI-02 body=0 specific to this sub-sweep"; the
   effect_subsweep JSON carries `body_fires BR-FI-02 = 4287` and
   `effect_fires BR-FI-02 = 0`. Claim + correction at
   outputs/style_census_part3.txt:5676-5682 (F0 (a) v6 block).

9. **T7 run with wrong attribute names marked PASS.** The original
   T7 was closed as PASS at
   outputs/style_census_part3.txt:3984-3984
   (`T7. STAT LINES — PASS. Pooled seeds 1..3, 883 fighters,
   18-attribute table printed`); D6b/c later re-ran the same table
   with the CORRECTED attribute names at
   outputs/style_census_part3.txt:4478-4478 (`D6b/c. T7 corrected
   (right attribute names; pooled seeds 1-3)`). The original PASS
   verdict was stated on the wrong-attribute-name output.

10. **G6 failure attributed to attribute names.** G6 at
    outputs/style_census_part3.txt:7487-7487 measured
    `recomputed == original: 641/688`. cc's stated cause was
    legacy-key fallbacks (`wrestling→takedowns`, `bjj→guard`,
    `accuracy→striking_defense`, `iq→fight_iq`) at
    outputs/style_census_part3.txt:6354-6358. The actual cause was
    the omitted country bump (×1.05): P6 added the bump and
    recomputed **688/688** (outputs/post_census_probes.txt:490-490:
    `recomputed == original (WITH country bias): 688 / 688  MATCH`).
    The attribute-name cause was wrong; the country-bump cause is
    what closes the gate.

11. **P4 "style_mod is 0.0 for every live fight (including player
    fights)" tagged MEASURED.** Claim at
    outputs/post_census_probes.txt:328-328
    (`style_mod is 0.0 for every live fight (including player
    fights)`). The 2,318-assembly forcing probe at
    outputs/post_census_probes.txt:337-339 observed zero gsm calls
    at wk=4 and zero rre flips; the "including player fights" clause
    is INFERRED because the probe recorded zero
    `_run_real_engine` fights (`n_rre_flips=0` at
    outputs/post_census_probes.txt:339-339). The MEASURED tag is
    too strong for that clause.

12. **P4 "zero flips measured" with zero `_run_real_engine` fights.**
    The P4 summary records `n_rre_flips = 0` at
    outputs/post_census_probes.txt:403-403; but the window contained
    zero `_run_real_engine` fights per V3
    (outputs/post_census_probes.txt:1020-1020:
    `rre_fights (_run_real_engine):     0`). Zero flips over zero
    fights carries no information about the flip's conditional
    behavior.

13. **P4 "MAJOR FINDING" for a state already filed as STYLE-DEAD1.**
    P4 tagged the outcome "MAJOR FINDING" at
    outputs/post_census_probes.txt:326-326
    (`MAJOR FINDING. The production call site at
    game_bridge.py:17577-17579`). The underlying state was already
    filed as STYLE-DEAD1 inside STYLE-MOD-REMOVE1 at
    claude/backlog.md:186-186 on 2026-11-14 — before P4 ran.

14. **"T4 all-zero fixed column from the regex".** **NOT FOUND**
    in the two source files — raised by the architect from attached
    logs; not in the two sources of record. The T4 table at
    outputs/style_census_part3.txt:3754-3862 shows multiple non-zero
    fixed columns; the non-zero BR-FI-02 fixed column at
    outputs/style_census_part3.txt:3855-3856 is the one touched by
    the cc item #8 correction.

15. **"Live tracer counting MC odds sims".** **NOT FOUND** in the
    two source files — raised by the architect from attached logs;
    not in the two sources of record. The F4a capture explicitly
    `mc_skipped=43550` at outputs/style_census_part3.txt:6434-6434
    (MC sims are NOT captured as live fights there).
    **INFERRED from the 294,570 figure against a 3-week window** —
    see §10.a item 0: the T4 live column's BR-FE-43 = 294,570
    (outputs/style_census_part3.txt:3845-3846) was captured by the
    w1 live-capture at outputs/style_census_part3.txt:3632-3632
    (`"BR-FE-43": 294570`), whose header is `"world_label": "w1",
    "seed": 20261114, "wk": 3`. Three weeks of live advance_week
    cannot produce 294,570 host-level select_action-equivalent
    entries from real fights alone; the inflation is consistent
    with an earlier tracer counting MC-odds simulations as if they
    were live. INFERRED, not MEASURED — no on-disk line in the two
    sources names "live tracer counting MC odds" as the cause of
    that 294,570.

16. **Cause stated as fact for G8 (amateur bonus).** G8 writes the
    gap between F6d (25.8%) and G8 (21.8%) as "The gap is because
    generate_starting_prospects uses the AMATEUR BONUS adjustment on
    attributes" at outputs/style_census_part3.txt:7627-7637. The
    text reads as cause-named, but no on-disk measurement in the two
    sources isolates the amateur bonus as the sole cause of the
    4-point drop (no delta-fitted probe with and without the bonus).

17. **Cause stated as fact for G2 (unsynced top flag).** G2
    summary at outputs/style_census_part3.txt:7663-7665 calls the
    `FULL_GUARD_BOTTOM is_top=True` / `FULL_GUARD_TOP is_top=False`
    readings "data artifacts of an unsynced `top_fighter_id` when
    position flips". No on-disk measurement isolates the flip
    mechanism as the sole cause.

18. **Cause stated as fact for G7 (decorator retry).** **NOT FOUND**
    in the two source files — raised by the architect from attached
    logs; not in the two sources of record.

19. **Closed-guard explanation in V5c.** V5c records
    `closed_guard_bottom top=0` at
    outputs/post_census_probes.txt:1252-1252 and offers the
    `GUARD_PULL` mechanism at
    outputs/post_census_probes.txt:1262-1262 as the cause. No
    measurement isolates `GUARD_PULL` as the only reachable path
    into `closed_guard_bottom`; see §5 and §11 CLOSED-GUARD-NO-TOP1
    where cause is left NOT ESTABLISHED.

### §10.b Architect

(a) **"Prospects get a coin-flip label."** Contradicted by F6c
    measurement. Correction at
    outputs/style_census_part3.txt:7005-7011 (G0 (e)). Measurement:
    outputs/style_census_part3.txt:7554-7556 (109/500) and
    outputs/style_census_part3.txt:6890-6890 (129/500).

(b) **"A fight changes its fighter object" (possible live bug).**
    Replay-harness artifact per P1 — fresh `FighterAttributes` per
    call via `_make_fighter_attrs`; same `fighter_id` across many
    `id()` values because Python recycles freed addresses. Measured
    at outputs/post_census_probes.txt:78-100 and 85-95.

(c) **"Bottom fighter runs the top fighter's logic."**
    Contradicted by P3's near-empty menu at
    outputs/post_census_probes.txt:283-316.

(d) **"Bottom position names are never set."** Contradicted by
    V5c: `full_guard_bottom n=163` + `closed_guard_bottom n=83`
    = **246 calls** across two guard-bottom positions
    (outputs/post_census_probes.txt:1251-1252;
    outputs/post_census_probes.txt:260-320).

(e) **"The 72 cap explains Balanced prospects."** On the real
    population V4 measured three roughly comparable pass rates
    (outputs/post_census_probes.txt:1086-1089). The 72 cap binds
    only on the synthetic P7 population
    (outputs/post_census_probes.txt:576-576).

(f) **A self-test hard-coded to a non-reproducible count.** v4
    §D7's "BR-FE-14 fixed body = 49423" was
    architect-prescribed from a prior non-reproducible run
    (outputs/style_census_part3.txt:5684-5688).

(g) **Did not catch that the style-matchup failure was already
    filed.** STYLE-DEAD1 was filed on 2026-11-14 inside
    STYLE-MOD-REMOVE1 at claude/backlog.md:184-204
    (`style_mod pinned to 0.0 via _FightingStyleEnum(...) value
    lookup + swallowed ValueError`). The later P4 probe branded the
    same state "MAJOR FINDING" at
    outputs/post_census_probes.txt:326-326. Architect did not flag
    this repeat finding against the pre-existing row.

---

## §11 Proposed backlog rows and amendments

### §11.1 New rows

(One per finding. Each tag, evidence citation, and one-line NOT
MEASURED statement. Rows carry `[filed 2026-11-25]`.)

**POS-DURATION-DEAD1** [filed 2026-11-25, MEASURED] — `fight_state.position_duration` is never incremented in the live path (pd=0 in 54,521 select_action calls / 500 fights, outputs/post_census_probes.txt:190-212). Downstream reads at fe:1756 (the ENTER_TRUCK gate `_bm_duration = getattr(fight_state, 'position_duration', 0)`) read 0 forever in the live path (READ at outputs/post_census_probes.txt:246-247). Three downstream branches are dead in the live path as a consequence: BR-FE-37 (outer=886 secured=0), BR-FE-38 (outer=886 secured=0), BR-FE-39 (outer=47,925 secured=0) all at outputs/style_census_part3.txt:6174-6177. NOT MEASURED: the game-level effect of a live-path pd increment (no sandbox run has flipped the gate on and measured finish-mix shift).

**BOTTOM-MENU-GAP1** [filed 2026-11-25, MEASURED] — is_top=False fighter in MOUNT/SIDE_CONTROL_TOP/BACK_MOUNT selects 0 grappling actions and strikes only ELBOW_UPWARD (2,529 of 2,529 bottom-side strikes). Evidence: outputs/post_census_probes.txt:283-316. NOT MEASURED: effect on fight outcomes.

**BACK-MOUNT-TOP-STRIKES1** [filed 2026-11-25, MEASURED] — is_top=True in BACK_MOUNT also routes to `[ELBOW_UPWARD]`; 8,096 of 11,508 ELBOW_UPWARDs across 500 fights come from this top-side fall-through. Evidence: outputs/post_census_probes.txt:1224-1246; outputs/post_census_probes.txt:1413-1417. NOT MEASURED: equivalent gaps for CRUCIFIX_TOP / TURTLE_TOP outside the ten sampled positions.

**DCD-SEMANTICS1** [filed 2026-11-25, MEASURED] — `dominant_control_duration` counts position-changes-into-cluster via `apply_position_change`, not clock ticks; direct `fight_state.position =` writes in fi (:1055, 1646, 1659, 1760, 1911, 2295) carry dcd across unchanged. Evidence: outputs/post_census_probes.txt:1366-1405. NOT MEASURED: how often the carried-dcd state reaches a position_secured check with a value above the gate threshold.

**CLOSED-GUARD-NO-TOP1** [filed 2026-11-25, MEASURED] — `closed_guard_bottom` is seen only from the bottom actor (`top=0`, `bot=83` across 500 fights). Cause NOT ESTABLISHED in the two source files. Evidence: outputs/post_census_probes.txt:1252-1252; outputs/post_census_probes.txt:1252-1264. NOT MEASURED: a positive test that no `apply_position_change` ever routes a `new_top=<id>` into `closed_guard_bottom`.

**STRIKES-UNREACHABLE1** [filed 2026-11-25, MEASURED] — nine `StrikeType` values (BACKFIST, SIDE_KICK, SPINNING_BACK_KICK, WHEEL_KICK, AXE_KICK, OBLIQUE_KICK, KNEE_HEAD, ELBOW_VERTICAL, ELBOW_SPINNING) are on no branch of `get_available_strikes`; BR-FI-02 `knee_head` damage mult and the WHEEL_KICK/SPINNING_BACK_KICK spin bonus at fe:2666 are therefore unreachable. Evidence: outputs/post_census_probes.txt:683-691 + outputs/post_census_probes.txt:693-740; outputs/style_census_part3.txt:6260-6274. NOT MEASURED: whether any of the nine strikes are referenced in the player-facing training UI.

**STYLE-TOKENS-UNREACHABLE1** [filed 2026-11-25, MEASURED] — three style tokens pass their cond check but no fighter in either population carries a label containing the token: SAMBO (BR-FE-18, cond_f1d=51,015 body_f1d=0), KARATE (BR-FE-42, cond_f1d=611,322 body_f1d=0), BRAWLER (BR-FI-03, cond_f1d=198,918 body_f1d=0). Evidence: outputs/style_census_part3.txt:6621-6623; outputs/style_census_part3.txt:6693-6695; outputs/style_census_part3.txt:6714-6716. NOT MEASURED: whether a player entering SAMBO / KARATE / BRAWLER through the player-create path produces a live fight whose branch fires.

**DEAD-HOST1** [filed 2026-11-25, MEASURED] — BR-FE-45 and BR-FE-46 are gated inside `fight_engine.simulate_exchange`, which has `func_enters[simulate_exchange] f1d=0 live=0` on the live/narrated path. Evidence: outputs/style_census_part3.txt:6702-6704; outputs/style_census_part3.txt:6705-6707. NOT MEASURED: pre-gen column fire counts for the two ids are not re-measured in this filing.

**PROSPECT-LABEL1** [filed 2026-11-25, MEASURED] — on the real prospect population (G8, 500 prospects), input-vs-output agreement is 109/500 = 21.8%; Balanced is 243/500 = 48.6%. Evidence: outputs/style_census_part3.txt:7554-7583; outputs/post_census_probes.txt:1083-1115. NOT MEASURED: the player-choice path (player-entered style vs derived output).

**LABEL-MARGIN1** [filed 2026-11-25, MEASURED] — the +5% country bump flips 48 of 688 argmax-path labels (7.0%) vs raw scoring (outputs/post_census_probes.txt:495-497). Equal-weight recomputation on the same 688: Counter Striker 108 actual vs 66 equal-weight; Ground & Pound 122 actual vs 66 equal-weight (outputs/post_census_probes.txt:523-534). NOT MEASURED: whether re-centering the ten raw weight sums to equal values changes the 48/688 flip count.

**PLAYER-PATH-UNMEASURED1** [filed 2026-11-25, INFERRED] — 3-week V3 reading shows `rre_fights: 0` (outputs/post_census_probes.txt:1020-1022); the 402-fight F4a live world (52 weeks, same seed) carries no on-disk player-vs-AI classification in the two source files. NOT MEASURED: a direct `rre_fights` count over the full 52-week F4a world.

**HARNESS-GAMEPLAN-MUTATION1** [filed 2026-11-25, MEASURED] — `simulate_narrated_fight` applied with `Gameplan(aggression=+1)` mutates the passed `FighterAttributes` in place by +4/+4 (boxing/kicks). Evidence: outputs/post_census_probes.txt:1311-1314; outputs/post_census_probes.txt:1322-1324. NOT MEASURED: whether any harness other than F1 reuses attrs and also passes gameplans.

### §11.2 Addenda to existing rows (not new rows)

`grep -n` on claude/backlog.md shows method-mix-adjacent rows
already exist. Addenda follow the existing-row convention — no
new row is proposed where an existing row covers the same ground.

**METHOD-MIX1** — existing row at **claude/backlog.md:96**. Verbatim:

> - **METHOD-MIX1** [filed 2026-11-11, MEASURED] — engine-direct probe at HEAD a19a921, n=1080 cross-matched pairs from a week-0 roster: SUB 26.4% (SE 1.34pp), TKO 35.1%, KO 0.6%, DEC 35.6% (SE 1.46pp), DRAW 0.8%, OTHER 1.5% (category not identified); finish 62.0%; subs 42.5% of finishes. By winner style: BJJ Specialist 67% of wins by sub, Wrestler 40%, Ground & Pound 35%, striking styles 3–7%. Round split and takedown-to-sub link NOT MEASURED (probe field mismatches; counters read zero). Filed readings disagree: fight_model_p3_scope_v0_1.md :980 records a bridge-path read of 70% finish / 29% DEC / 32% SUB at N=147 and :1002 calls drift from it a finding, not a tuning target; certified_cell_baselines.md :86-89 and :116-121 record DEC 44.6% in a 40–50% band and SUB 1.3% "stable" on pre-fix engine e1be619. Van's two PA saves 2026-11-11: 76 fights, 34% SUB, 71% finish (TREND). No target is ruled for the current engine. Report: outputs/method_mix_report.txt (untracked). Ruling (Van, 2026-11-11): the current submission rate is too high; target not yet set. Work item SUB-RATE1, Phase 0 read-only first. Phase 0 filing claude/sub_rate1_phase0_filing.md (2026-11-12): KO count = 4 of 1080 on direct-engine (0.37%), 7 of 591 on live-path (1.18%); 0c's "22215 fights" and "SE ±0.29pp" marked false-as-reported, true n is 591 unique after dedup (0d §1); 0d §3b "sub rate increases with defender stat" marked false-as-reported, superseded by 0e §1 (D.submissions fixed=40, D.guard sweep 30→90, A.subs=95: sub rate 83.3%→58.5%, direction correct).

Proposed addendum (append to the end of the row):

> Addendum 2026-11-25 (style-census filing §8): 402-fight F4a live world (one world, seed 20261114, 52 weeks): DEC 180/402 = 44.8% (Unanimous 172 + Majority 3 + Draw 5), TKO (ex-Doctor) 119/402 = 29.6%, Doctor-stoppage TKO 27/402 = 6.7%, Submission (non-Technical) 47/402 = 11.7%, Technical Submission 28/402 = 7.0%, KO (non-TKO) 1/402 = 0.2%, Split Decision 0, triangle_choke 0 — complete enumeration at outputs/style_census_part3.txt:6453-6482.

**METHOD-MIX1 addendum** — existing row at **claude/backlog.md:47**.
Verbatim:

> - **METHOD-MIX1 addendum** [filed 2026-11-17, TREND, n=18, two live cards on fe4d8b3] — 12 TKO, 0 KO, 2 SUB, 3 DEC, 1 draw.

No further amendment proposed. The 402-fight F4a reading is on
2b43562 (different world than fe4d8b3); the above row is kept
separately.

**SUB-TYPE-MIX1** — existing row at **claude/backlog.md:55**.
Verbatim:

> - **SUB-TYPE-MIX1** [filed 2026-11-17, MEASURED, three arms, 3,633 fights] — control arm, counting injury and technical variants: armbar 86, rear naked choke 52, twister 36, calf slicer 31, americana 16, arm triangle 16, kimura 13, neck crank 12, guillotine 2, triangle 1 (outputs/cut_deploy_phase0b_2026-11-17.txt:17-53). Twister and calf slicer are third and fourth in all three arms. Not ruled. An earlier harvest shows the same ordering (LIVE-METHOD-FORMAT1, 2026-11-12: armbar 58, twister 32, calf slicer 29, rear naked choke 29, of 215).

Proposed addendum (append):

> Addendum 2026-11-25 (style-census filing §8): on the 402-fight F4a one-world capture (seed 20261114, 52 weeks), the sub-type counts (Submission + Technical Submission combined) are: armbar 32 (22+10), rear_naked_choke 11 (7+4), calf_slicer 9 (5+4), twister 9 (4+5), arm_triangle 4 (3+1), neck_crank 3 (2+1), americana 2, guillotine 2 (1+1), kimura 1, north_south_choke 1, von_flue_choke 1 — pool 75; no triangle_choke row. Complete enumeration at outputs/style_census_part3.txt:6457-6481.

**TECH-SUB-SHARE1** — existing row at **claude/backlog.md:62**.
Verbatim:

> - **TECH-SUB-SHARE1** [filed 2026-11-18, MEASURED] — on the G6 paired pool (3 worlds, seeds 20261114/15/16, 1221 fights), 78 of 244 submission wins are Technical Submissions (choke → sleep 16; joint-lock → stoppage 62), per `SUBMISSION_KIND` at `fight_engine.py`. The share of Tech Sub within SUB is 31.97%. The filed cut arm, before the build, had 52 injury-form finishes in 232 submissions (`outputs/cut_deploy_phase0b_2026-11-17.txt:151`). Architect's view, unsourced: far more frequent than real fights. Not ruled.

Proposed addendum (append):

> Addendum 2026-11-25 (style-census filing §8): the F4a 402-fight one-world capture reads Technical Submission 28 / Submission 47 = 37.3% Technical share, separate from the G6 paired pool. 28 Technical rows + 47 regular rows + 0 triangle_choke, by complete enumeration at outputs/style_census_part3.txt:6453-6482.

**POS-DURATION-DEAD1 addendum** — the new row above already carries
the truck-entry gate + three dead bottom-game branches. No separate
amendment to an existing row is required because there is no
existing POS-DURATION row at 2b43562
(`grep -n "POS-DURATION" claude/backlog.md` returns no matches).

**LABEL-MARGIN1 addendum** — the new row above already carries
actual vs equal-weight for Counter Striker and Ground & Pound.

**PAIRED-HARNESS1 addendum** — existing row at
**claude/backlog.md:232-254**. Verbatim:

> - **PAIRED-HARNESS1** [filed 2026-11-16] — candidate engine changes are judged on the seeded-uuid paired worker (base /tmp/live_cut_worker_paired.py sha 8a03e3c2c993c7d25ed1190e0937a1d8dd4499d596173db002c84e4dd174206e; v2 at /tmp/live_cut_worker_paired_v2.py adds one 6-line optional LOJ_LIVE_RESEED hook, sha 94e18a3a5f7b2f105f3c3ec081e23aa941998ecc99f130550b2f1218f7db9725) with a same-engine noise arm (C0r = control tree + reseed) to bound within-arm RNG noise. Round-5 result: C0 and C0r on the unmodified c7fe846 engine; F1 = C7s, behavior-equivalent to d1f2568 (cut_build G3 and G5); F2 = C5s, not committed. C0 pool 22.89%, C0r pool 23.13% (+0.25 pp), F1=C7s 19.00% (-3.88 pp), F2=C5s 19.25% (-3.63 pp). Filing claude/sub_rate1_cut_filing_2026-11-16.md.
>   - PAIRED-HARNESS1 addendum 2026-11-17 (READ of the worker, sha 94e18a3a..., not measured): no roster hash, so "same rosters" across arms is unproven; the output records no repo SHA, engine hash, reseed value or PYTHONHASHSEED; a crashed week still writes normal JSON; style is looked up at the end of the run and rows with no style are not counted; captured and stored fight counts are printed but never compared.
>   - 2026-11-17 (MEASURED on the existing files): captured equals stored in nine of nine worlds; no short world; blank winner styles equal draws; control vs cut rosters differ by 1, 2 and 3 style labels. A draw is stored with an empty winner, so it counts one appearance, not two (per-label appearances sum to 2,398 of 2,412 in control).

Proposed addendum (append new sub-bullet):

> - PAIRED-HARNESS1 addendum 2026-11-25 (style-census filing §9): repeatability shown at 3 weeks / 18 fights only; a 400-fight two-process match is required before it enters the repo.

**STYLE-MOD-REMOVE1 addendum** — existing row at
**claude/backlog.md:184-204** (verbatim already printed in §7.1).

Proposed addendum (append):

> Addendum 2026-11-25 (style-census filing §7): STYLE-MOD-REMOVE1 gains a Gate 0 — one real player fight on-disk, with a captured `style_mod` reading of `0.0` from the actual `_run_real_engine` call, before any equivalence claim. The census closed §7 on `enum_calls=0 / rre=0` across 3 weeks (AI-vs-AI window) and `n_gsm=0 under forcing` at wk=4 (killed); neither is a player-fight measurement. Current line numbers at 2b43562: winner-flip site at `cage_dynasty_web/game_bridge.py:18385-18389` (row cites `:18501-18504`); `_FightingStyleEnum(...)` lookup at `cage_dynasty_web/game_bridge.py:17577-17579` (row cites `:17688-17689`).

---

## §12 Not measured

- Live-play odds shift for any single-flag flip in the Style-Mod
  path (§7 tagged INFERRED at the live line).
- Player-involved fight through `_run_real_engine` with a non-zero
  `style_mod` (§7, §10.b (g), PLAYER-PATH-UNMEASURED1).
- Cause of `closed_guard_bottom` registering no top-side actor
  (§5, CLOSED-GUARD-NO-TOP1; cause NOT ESTABLISHED).
- Longer-horizon (>3 weeks) cross-process reproducibility
  (§9, PAIRED-HARNESS1 amendment).
- Any method-mix on a population larger than the 402-fight
  single-world F4a run (§8 all rows tagged TREND).
- Whether the player-create path hits SAMBO / KARATE / BRAWLER
  branches that are dark across the AI population (§11
  STYLE-TOKENS-UNREACHABLE1).
- Pre-gen fire counts for BR-FE-45 / BR-FE-46 (§11 DEAD-HOST1).
- Per-fight `rre=1` row in the 402-fight F4a live world (§11
  PLAYER-PATH-UNMEASURED1).
- Direct on-disk raise of `FightingStyle(<NAME>)` inside a real
  player-fight `_assemble_prefight` (§7, §10.a item 11/12/13).

---

## §NOT FOUND

Numbers / claims from the two sources that could not be located
at the required granularity.

1. **P6 country-bump 48/688 as a part3 figure.** The figure is in
   outputs/post_census_probes.txt:495-497 and
   outputs/post_census_probes.txt:769-771 only; no equivalent
   line in outputs/style_census_part3.txt at or near F6g.

2. **cc list item: "T4 all-zero fixed column from the regex"** —
   §10.a item 14.

3. **cc list item: "live tracer counting MC odds sims"** — §10.a
   item 15.

4. **cc list item: "cause stated as fact for G7 (decorator
   retry)"** — §10.a item 18.

5. **Live `TKO (Body Shot)` vs `TKO (Body Shots)` provenance** —
   whether the two strings are emitted by the same code site or
   different ones (§11 METHOD-MIX1 addendum NOT MEASURED tail).

6. **Choke / joint-lock SUBMISSION_KIND split on the 28 Technical
   Submissions in §8** — not computed in the two sources against
   the F4a 402-fight capture rows (§11 TECH-SUB-SHARE1 addendum
   does not re-split these 28).
