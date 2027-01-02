# Pinned arm baselines

Pin files live in `outputs/`, which git does not track; these hashes are the record.

Save files carry timestamps and do not hash reproducibly.

Note 2026-12-27: at `f95a9b5` (DRAW-TITLE-DEFENSE-LIVE1 committed, templates not yet committed) the five pins and both reference hashes equal the Current block below, with the module switch `DRAW_TITLE_DEFENSE_LIVE_ON` both False and True (seed 20261114, `PYTHONHASHSEED=0`; `outputs/draw_live_build/pins_a1_off/` and `pins_a2_on/`). Nothing was re-pinned; the Current block is unchanged.

## Current (d978211 onward; outputs/simyear_draw_s3/pins_rt_on_r1/)

Re-pinned 2026-12-26 at commit `d978211` (SIMYEAR-DRAW1, starting-year draws recorded as draws; the commit's own message is "Backup pass: ignore outputs/, update cage_dynasty_web"). Seed 20261114. Two runs on the working tree that the commit captured produced byte-identical files (raw log read by the architect seat); cc reports two more identical runs on the clean tree at the commit. All five pins and both reference hashes changed: the fix alters records, rest and streaks inside the starting year, so the starting world differs. With `SIMYEAR_DRAW_RECORD_ON` forced False the same tree reproduced the `481d8a4` values below.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `40c2007bc49bd293593e436169c1848beae7bbd8aa68ca0203b9f5277ec97893` |
| neg | snap | `51bf8b60e09f6566d498c17d6a400a72d80b9a7e3a67744ed91d4bc82b3990e7` |
| neg | bal | `4ee99a9ba7e9766609b5284ff27d8534cf7ce25756df71493a56648e5f30c39f` |
| offer | snap | `32a41cd33b14c3543bef6efafe5248377db25999e27fad8018f5f01d9eb0c8bf` |
| offer | bal | `4c24a71ada9468be97535a903dfc5fdf2237e555d1c8ce8812de0304302c782f` |

Reference hashes from `d978211` onward, seed 20261114: simulated rows (1,315) `9f850586f8d2402be959ef134356ccd9ba41bc343e0b1ba77cbef6e84610dfce`; live 12 weeks (144 rows) `e99821da039a41088ef41daab09181fbe1b06e7e6851ccffb75187c3aef42a19`. They replace `a451356d0128e028fe6e60aa5fce5d1ab65c470d3d6ed019d24b40688c1690fc` (1,329) and `f0db297353856711098a37275735c487aeed48c38a489bda094c4b5eff79867e` (150), which held from `ab7a029` to `28ea3d2`.

live12 with OPENING_MONTH_MODE="G" (the built default from commit 2664c2b): b22d6774fb1749dcc339cd9740225ffaeeef60243d240ae7200962957e2147f0 — two processes, main tree, PYTHONHASHSEED=0, 2026-12-31 (cc's lines; outputs/opening_month_build/attach6/A1). With OPENING_MONTH_MODE="off" the sim pin (9f850586…) and the live12 pin (e99821da…) are unchanged and MATCH on the same bytes. A harness that does not set the mode now runs "G".

live12 with OPENING_MONTH_MODE="G" from commit 99e30dc (EVENTS-FIX1) onward: fdce4678c703b72dba9c4959e1560a4e193821e2f137c0e34acbeaece797abe5 (216 rows) — two runs, real tree, seed 20261114, PYTHONHASHSEED=0, 2026-12-31 (outputs/events_fix1_build/; run-log lines read by the architect seat). It replaces b22d6774fb1749dcc339cd9740225ffaeeef60243d240ae7200962957e2147f0. With OPENING_MONTH_MODE="off" the sim reference, the live12 reference and the five arm pins did not change at 99e30dc.

live12 with OPENING_MONTH_MODE="G" from commit 88f8607 (MAIN-EVENT1) onward: 37dbffcf3fb422740a4e9fa79d457905f66ae78cd7445fc3067cea3fff68c241 (216 rows) — two runs, real working tree carrying the committed diff (changed-lines 53b48dea…, HEAD a087a5b at the time), seed 20261114, PYTHONHASHSEED=0, 2027-01-01 (outputs/main_event1_prep2/gateB/; log lines read by the architect seat). It replaces fdce4678c703b72dba9c4959e1560a4e193821e2f137c0e34acbeaece797abe5. On the same tree with OPENING_MONTH_MODE="off" the five arm pins of the Current block, the sim pin (9f850586…, 1,315 rows) and the live12 pin (e99821da…, 144 rows) are unchanged: the main-event rule and the three-round co-main apply in mode G only. Runner used: outputs/main_event1_r4/tools/run_arm_pins.py (sha256 03cc0f58688c4cc83ca67886b4ad7361f45216798f6baba30eafe13764fa6f0e), not yet tracked (PIN-RUNNER1). Not re-run at the commit itself.

## Superseded 2026-12-26 by d978211 (2bf8121 to 28ea3d2; outputs/draw_record_build3/pins_post_commit/)

Re-pinned 2026-12-26 at commit `481d8a4` (DRAW-PAY1), which follows `2bf8121` (DRAW-RECORD1) and `ab7a029` (RIVALRY-EARNED1). Seed 20261114. The build run and the run after the last commit produced the same five hashes. Three commits moved these values in two steps:

- `ab7a029` (RIVALRY-EARNED1) changed neg.snap, offer.snap and both reference hashes. ai40.snap stayed `640e39f8d31ce6849cccdaebb13b680d5e2f2e56419165a45ca585cf679af4d3`; neg.bal and offer.bal did not change. Two runs identical. With `RIVALRY_EARNED_ON` False the same tree reproduced the `b6e24b8` values below.
- `2bf8121` (DRAW-RECORD1) changed ai40.snap only. It has no switch.
- `481d8a4` (DRAW-PAY1) changed none of the five and neither reference hash.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `61fbe49d67e3ddb38861c2d2e8be3c717e30f8411f87532a8be10528a79a8e1c` |
| neg | snap | `498f5b93b26b13ccb69aa03f4fecdb14575ef2fa398fff173ed8d017256e8174` |
| neg | bal | `2604f597e7e8314bd350ba498c7ce64992e557dece862cf52c5e8f9e43bc0b07` |
| offer | snap | `27ee6543438692359a8405787791ee760dc77b058a3f34489a929766c276b9c2` |
| offer | bal | `1152c44529c436aa0ed1b46e01e56ff7203a848a4383593d218f8ab2bdcabe1b` |

Reference hashes from `ab7a029` onward, seed 20261114: simulated rows (1,329) `a451356d0128e028fe6e60aa5fce5d1ab65c470d3d6ed019d24b40688c1690fc`; live 12 weeks (150 rows) `f0db297353856711098a37275735c487aeed48c38a489bda094c4b5eff79867e`. They replace `f25d613762040f0e1c1e715dd25058fa49f18d7674381e73f364a6fa6f88ac75` (1,329) and `8c1f5cfb130791fed661c40919136895f68240949baae088594e17366592ff35` (148), which held from `b6e24b8` to `dcb5dd3`.

## Superseded 2026-12-26 (b6e24b8 to dcb5dd3; outputs/sub_lockin_build/pins_on_run1/)

Re-pinned 2026-12-25 at commit `b6e24b8` (SUB-LOCKIN1, stamina floor 0.75 in the submission lock-in contest). Seed 20261114. Two runs on the working tree before the commit produced byte-identical files. With `SUB_LOCKIN_FLOOR_ON` False the same tree reproduced the `dda0eb8` values below.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `640e39f8d31ce6849cccdaebb13b680d5e2f2e56419165a45ca585cf679af4d3` |
| neg | snap | `0cbdc91f8133e2c4f6d53e61949da497f052bedf525c64c71472d7b6e04e3712` |
| neg | bal | `2604f597e7e8314bd350ba498c7ce64992e557dece862cf52c5e8f9e43bc0b07` |
| offer | snap | `12996e60328455a94de08bf9a0a5f6db3be8ff59c64f5f1d0893b8cd83a750d9` |
| offer | bal | `1152c44529c436aa0ed1b46e01e56ff7203a848a4383593d218f8ab2bdcabe1b` |

Reference hashes at `b6e24b8`, seed 20261114: simulated rows (1,329) `f25d613762040f0e1c1e715dd25058fa49f18d7674381e73f364a6fa6f88ac75`; live 12 weeks (148 rows) `8c1f5cfb130791fed661c40919136895f68240949baae088594e17366592ff35`. They replace `ab1bcb14eeb2cd7ba3ce3cebb0394b0536c5e81c45b4934ff881555c327023f5` (1,325) and `117710efed18f6091d22419ab6c999b0346fe15e459333c4c6d94a00f8459d4f` (142), which held from `dda0eb8` to `7b28d54`.

## Superseded 2026-12-25 (dda0eb8 to 7b28d54; outputs/champ_nontitle_build/r2/pins_run/)

Re-pinned 2026-12-25 at commit `dda0eb8` (CHAMP-NO-NONTITLE1, no non-title fights for a reigning champion in the simulated starting year). Seed 20261114. Three runs on the working tree before the commit produced byte-identical files, re-printed raw at the commit. With `SIM_CHAMP_NO_NONTITLE` False the same tree reproduced the `6e0efdd` values below.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `02150e9f30122b4bedaf0263cf978328323a1fcabadb9451b74421e77392a922` |
| neg | snap | `7b19bdb2400e964a036e3502ab8398950a090c8ccda4542e59d3bca58d4b9c67` |
| neg | bal | `7136b83c0c4d383399f17b4b4f5ace2a53bfe58059eafabc6f5ddb0b84285e6d` |
| offer | snap | `025bddf9ec484b84fa47dce77f74ab09c8b0628b6e0719a871494250ca87a2a0` |
| offer | bal | `fd3772c2a30387b2ef8770260b9e9bc69617faaa910be40e775c860f57ee7577` |

Reference hashes at `dda0eb8`, seed 20261114: simulated rows (1,325) `ab1bcb14eeb2cd7ba3ce3cebb0394b0536c5e81c45b4934ff881555c327023f5`; live 12 weeks (142 rows) `117710efed18f6091d22419ab6c999b0346fe15e459333c4c6d94a00f8459d4f`. They replace `ee6cf1be946df10cadc964a7ffd9bd4936b4340cb4af47859541a7183fb0768f` (1,325) and `77105f19c9dacaa1d2e0e6c174236a0dc98840f0a54e32b52241e565d6ddb2aa` (142), which held from `6e0efdd` to `bc7b7a5`.

## Superseded 2026-12-25 (6e0efdd to bc7b7a5; outputs/sub_lift1_build/pins_switch_on_run1/)

Re-pinned 2026-12-24 at commit `6e0efdd` (SUB-LIFT1, submission cut fades with submission skill). Seed 20261114. Two runs on the working tree before the commit produced byte-identical files, re-printed raw at the commit. With `SUB_CUT_SKILL_FADE` False the same tree reproduced the `fcac73c` values below.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `53bdc9fa3a48bd75021a7a4034c34013d0f218c552b0c686efdd5f29785ce19a` |
| neg | snap | `cd5af245929dc217b0af0cb3f5907f08d0d52467ccbcadd5de088553c668f11a` |
| neg | bal | `efb1373756dacad13c255a5840285c73dec610ba8a298ec16e151b07b07eda26` |
| offer | snap | `0af9edf5efd4cef557a57d8a9386bb9ddca2e8bd878b8ad225300d66b6ff4328` |
| offer | bal | `ec58f63d9ddc42f78a3c93f20cc69260b91e2553d07665cf8ca72f0c7c92ac1c` |

Reference hashes at `6e0efdd`, seed 20261114: simulated rows (1,325) `ee6cf1be946df10cadc964a7ffd9bd4936b4340cb4af47859541a7183fb0768f`; live 12 weeks (142 rows) `77105f19c9dacaa1d2e0e6c174236a0dc98840f0a54e32b52241e565d6ddb2aa`. They replace `bb2cec34d23864d58de37b7d2a95bd3b56ccbf11e0c4c207d49af3fceb836cbd` (1,307) and `34b3699e72edcc4a0caf5f5bae388435eb32d8fa53a73324bfe6bf8b6fceb46f` (148), which held from `fcac73c` to `984590a`.

## Superseded 2026-12-24 (fcac73c to 984590a; outputs/live_rest_leak1/arms/ko_build1_commit/)

Re-pinned 2026-12-22 at commit `fcac73c` (KO-BUILD1, real knockouts). Seed 20261114. Three runs produced byte-identical files: two on the working tree in step B and one after the last edit, before the commit. With every KO-BUILD1 dial at its old value the same tree reproduced the `ea5dee6` values below.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `5058b024b8919376581900518268799b5e0246bc7065a36511bfd48cd1ae4c91` |
| neg | snap | `e875cd3972114a9a772235c0537eadf67406e829f616f7763ba25a5a88c054b0` |
| neg | bal | `489f99c968d0fe69cf9a00a401334d975e7a234c663d1040fd5eeabe16b5a24e` |
| offer | snap | `4cf73db561f199c32e47ac0205d67808ec032c8d334047ca551e39ab9ed17d09` |
| offer | bal | `9502776d28a53ea53b672a18891fa3214b780a1bd93d68b05ed769b9fde8fe94` |

## Superseded 2026-12-22 by fcac73c (ea5dee6 to 071e726; outputs/live_rest_leak1/arms/gate5_run1/)

Re-pinned 2026-12-21 at commit `ea5dee6` (DOC-STOP-OFF1). Seed 20261114. Two runs on the working tree that became the commit produced byte-identical files. The untouched tree at `28902fd` reproduced the `0923caa` values below before the change was made.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `61378a19208adf1383b9264f199f6a9448ec09b2e55cca9b954fa825c64d1380` |
| neg | snap | `4bddb645803b6cf9a0f8ab7b3a62963a3cea8a6945ef04a92be039e6d0e40beb` |
| neg | bal | `2c265f83186043f9edacb112c5bd1589a11c7a04ed5757a052f403913a16461d` |
| offer | snap | `22c3b78bbbe7ad49f48ac34557ee56d150de5ac31a4b9c11bb648a2888dd9b12` |
| offer | bal | `0eae6115c68238560949ccde37444cabb927f5ff4cbd9a5a74d1ee83dfbb7d95` |

## Superseded 2026-12-21 by ea5dee6 (0923caa to 28902fd; outputs/live_rest_leak1/arms/)

Re-pinned 2026-12-21 at commit `0923caa` (LIVE-REST-LEAK1). Seed 20261114. Two runs on the working tree that became the commit produced byte-identical files. Values at `7c60573` and `c56c0a6` are in section 7 of `claude/rankings_e_filing_2026-12-21.md`.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `18dc419dad9fb2c6bbe708b3bb9aa328251e4f2cf42ececce7c986aabc8ac6eb` |
| neg | snap | `5edaa1f196132f7a9de093beb4fa76f09ebf0aed666f0f25eaeb9acdda15229f` |
| neg | bal | `aa72be97c3640ea7ef358898fbf005232b6baa82f76976baa17600bed1ed724e` |
| offer | snap | `a4695eaed6f537ac63c724a1bf90e1767eb65efa3d1f151252d5a318d68acd6b` |
| offer | bal | `d6acc00c4c80ac936493ba761732b11a29c8a72f2b843b6ce2772409077ded42` |

## Superseded 2026-12-21 (60c9887 to a1b203c; outputs/stat_curve1_build_r2/gates/h8_pins/ and outputs/stat_curve1_commit/gates/ai40/)

Re-pinned 2026-12-20 at commit `60c9887` (STAT-CURVE1). Seed 20261114. Two runs on the working tree that became the commit produced byte-identical files; the ai40 arm was run a third time immediately before the commit and matched. Section 6 of `claude/stat_curve1_filing_2026-12-20.md`.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `6d63ca78adfa7e6200557081307d847cbf4f139df9e37750971b4e5a168beceb` |
| neg | snap | `19fddc485507c6ea76a47eed7df7c5b35031024341fbd93ea169fbf1dd45d68d` |
| neg | bal | `2f1a6ec429dd419de03b7d7d5d9ac3f7c5c61e300f59d6395d60b139dea0a80f` |
| offer | snap | `955cf743aa441bbf3dfd2b5735668efa974f625b647314034dfe3d9993b248d4` |
| offer | bal | `3eaef02bbc6e340f878f63befdd7083e5b2dfb26182aba9d8944cb59df8aa1c0` |

## Superseded 2026-12-20 (a54e12c to 60c9887; outputs/c2b_build_r2/pins_r1/{arm}.{ext} and outputs/c2b_build_r2/pins_r2/{arm}.{ext})

Re-pinned 2026-12-18 at commit `a54e12c` (WORLDGEN-CLEANUP1 commit 2b). Seed 20261114. Two runs on the working tree that became the commit produced byte-identical files; the ai40 arm was run a third time after the last comment-only edit (`outputs/c2b_commit/step4e_pin/`) and matched. Commit `e48aea2` (2a) changed none of the five arms. Section 6 of `claude/worldgen_cleanup_c2_filing_2026-12-18.md`.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. A run without it does not reproduce and is void.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `f54580baa6c609e4d629f824ad9f5914c57ad797cf19fa5f9fa1180fe05a3da9` |
| neg | snap | `2cdd26f0022beb77858956aee307bf0d5bd21ebd40aa0de7e2a38a66f4940c4e` |
| neg | bal | `93f13d2c5ea6e39fd93b82ffe18b444d06f9a81e859ad32bc9246ca0e2d51aa7` |
| offer | snap | `0655ba49d76537ca399eec0d15b24afaec87f472ea1df977929aebd208206f1a` |
| offer | bal | `c9e36d7efa11a307f953a3af0fc68a0678749bbd75d049e2b51e627c96150bd4` |

## Superseded 2026-12-18 (8aa7010 to a54e12c; outputs/pin_repro1/p_hs0_run{1,2}/{arm}.{ext} and outputs/pin_repro2/p_hs0_fresh/{arm}.{ext})

Re-pinned 2026-12-17 at commit `8aa7010` (WORLDGEN-CLEANUP1 commit 1). Seed 20261114. Three separate runs produced byte-identical files; the hashes below are the shared value. Section 7 of `claude/worldgen_cleanup_c1_filing_2026-12-17.md`.

PROCEDURE, REQUIRED: every pin run starts Python with `PYTHONHASHSEED=0` set on the command line or exported by the calling shell. The pin scripts do not set it, and setting it inside a running script has no effect. A run without it does not reproduce and is void. The 2026-12-14 values in the next block were produced the same way, through wrapper scripts that export it, and reproduced on 2026-12-17 at `9c26a8e` and at `c66da20`.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `03659cee253c3693b141999a049ec1b10f146740a707215e03397e73c970289f` |
| neg | snap | `a15060df74bf8de2f3ef347789260aeea1151da5a964dfcc794d5dd57782af71` |
| neg | bal | `e8d6b0db36b19e5b59ef6addcaced3e804e3da9c2466b886ff6a17c9d4404e73` |
| offer | snap | `006e0a6b43e5eb9e64c2fc60a6a8daad3e46bbd631e1173aba50565b4b08703f` |
| offer | bal | `5a0afaa20ee989d67040b6c8bd759d6f7907042e8017d3356fa24732de9b66c7` |

## Superseded 2026-12-17 (9c26a8e to 8aa7010; outputs/ladder1b_build/round2/r5/pins/run{1,2}/{arm}.{ext} and outputs/ladder1b_build/commit/g3_pins/{arm}.{ext})

Re-pinned 2026-12-14 at commit `9c26a8e` (LADDER1b). Two Round 2 runs (`r5/pins/run1`, `r5/pins/run2`) plus the Commit-G3 run (`commit/g3_pins/`) all produced byte-identical files; the hashes below are the shared value. Section 10 of `claude/ladder1b_filing_2026-12-14.md`.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `3fe3cac43cc4ef3273d56d8da5a5107841509349bf52b7dbaa5e4daa770c2e37` |
| neg | snap | `7932ab94f1a464f914c9a8c8a472a38892cf092763bd21e1d839a9ca55426aaa` |
| neg | bal | `1fc84ce8f63c8b165d1f6c12377839a740df71d1c0f4fbdb48d41da2f8a7c59a` |
| offer | snap | `32ca5056bd4becac858f998a3f2f59ee36dfecdd125276b5b5dc9dec6788a7ed` |
| offer | bal | `db10e49a2d4e3d2c596ab5c4a8fb1e00ce71c7dbf17323a215f21cfcfdae17a8` |

## Superseded by 9c26a8e (d20bc7c..3d1a335; outputs/worldgen_ladder1_build/pins2_run{1,2}/{arm}.{ext})

Re-pinned 2026-12-14 at commit `d20bc7c` (WORLDGEN-LADDER1). Both pins2_run1 and pins2_run2 produced byte-identical files; the hashes below are the shared value. Full hashes from `outputs/worldgen_ladder1_build/_precommit.txt` P7. pins3_run1 and pins3_run2 (re-gate on the frozen tree) match the same five hashes — `outputs/worldgen_ladder1_build/_regate.txt` R4 verdict quoted as `R4 VERDICT: PASS (10 of 10 files match expected hashes)`.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `94bb05d948e43a77cd30434111ce719f6a4c038b8a9dd578c42a7539b4ed0310` |
| neg | snap | `a9fd1af584923f6bd1044b4be598429aca87ae3270fdddc90b7bf1afb54d8da4` |
| neg | bal | `7b5a7a45bd8fdeee703b5da4be682238bb46632814f59c852e329c12a5fcbf6b` |
| offer | snap | `a8eed69a08fd8a3c42aa9d7349426a5d3311d733a98bf48da81740194088ffd7` |
| offer | bal | `bae66d07e1d6acd3b4180cc2f8b0f6bd5f97f90020332b8cbaad553a098c87c0` |

## Superseded by d20bc7c (6f6c510..7602b06; outputs/one_ruler_build3/g6_arms/{arm}.{ext})

Re-measured at 6f6c510 on 2026-12-12. Arms move by design in WORLDGEN-LADDER1 — the ladder changes world-init output, so every pinned-arm snapshot re-anchors. Kept here for reader trust; do not re-measure HEAD against these.

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `dc59771be2d0b9f9706400bd16b6f83ef313a1f21f9f42aeee97a1bf73cd25be` |
| neg | snap | `dffafd0e73ddd8cf7ef88166de15bbac4049d171ed0906588241a44311d2220a` |
| neg | bal | `b3179aac7fc2d9e8993bc572ca437697cd5b9e1a1477c145ae0c372f8713b64d` |
| offer | snap | `9b316722971e47f3db36017936b8fd09119009fd227f550a5ec7fa4731a4dfb4` |
| offer | bal | `f99aad05d64464c516a5bd41d45e974b18b50b41f6363247fd6cb0b026821a8c` |

## Pre-6f6c510 (kept, do not overwrite; outputs/ledger_base_*.{ext})

| arm | ext | sha256 |
|---|---|---|
| ai40 | snap | `b1af9332d1d92404000e1cbe4ea5910e37567a86bba03b151ccbd143ebddbdd4` |
| neg | snap (neg1) | `6c1a20843061308e59b2d376ae0b849d95cb7b62550bb874daf39a2bb4e33957` |
| neg | bal (neg1) | `e7d6df4203dbcfb72fff06bed8749cc6ec21c113f573868b445de0cafde4a080` |
| offer | snap (offer1) | `86e9f62e5b7e82f77c53a53d9ee7e1d9d2fe933bdbc679dd02e23fa2da3ce7b8` |
| offer | bal (offer1) | `30e995292e01bfeb604bc6d38b8b02f696d3f6e38ddb35ea621b852557398c14` |
