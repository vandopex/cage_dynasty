"""OPENING-MONTH1 standing checker v4 (architect seat, 2026-12-31).
v4: K4 counts EVERY title fight on a weekly card, the player's included (Van 2026-12-31 08:02: all
title fights only on big cards). On rows with no player title fight, output equals v3's but for K4's name.
v3: env OM_FIRST_WEEK=N (default 1) for a run that starts from a loaded save. Weeks before N are not
checked or counted, but fight rows from them still set each fighter's last fight, last title fight and
the belt holder, so K6, K7 and K8 see across the load. With the default, output equals v2's.
v2: a PLAYER fight (builder == "player", or either man in the player camp) is an extra bout: it is left
out of K2, K3, K4 and K11, counted in K5, K6, K8, K9; K10 fails only when G itself booked a player-camp
fighter; K14 lists player fights that carry no "player" stamp.
Usage: python3 opening_month_checker.py <dir holding raw_G.jsonl and raw_off.jsonl> [arm ...]
Reads raw rows only. Prints one PASS/FAIL line per check for arm G, INFO lines for every arm.
Exit code 1 if any check FAILs. Do not edit; a new check is added by the architect seat."""
import json, sys, collections, os
C = collections.Counter
D = sys.argv[1]
ARMS = sys.argv[2:] or ["off", "G"]
REST_FLOOR, DUE, FREE_FLOOR = 5, 22, 5
FIRST = int(os.environ.get("OM_FIRST_WEEK", "1"))
fails = 0

def check(name, bad, detail=""):
    global fails
    ok = not bad
    fails += 0 if ok else 1
    print(f"  {'PASS' if ok else 'FAIL'}  {name}: {bad if not isinstance(bad, (list, dict)) else len(bad)} {detail}")
    if not ok and isinstance(bad, list):
        for b in bad[:5]:
            print(f"        e.g. {b}")

for arm in ARMS:
    R = collections.defaultdict(list)
    for ln in open(f"{D}/raw_{arm}.jsonl"):
        r = json.loads(ln); R[r["kind"]].append(r)
    seeds = sorted({r["seed"] for r in R["week"]})
    W = max(r["wk"] for r in R["week"])
    F = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in R["fight"]:
        F[r["seed"]][r["wk"]].append(r)
    roster = collections.defaultdict(dict)
    for r in R["roster"]:
        roster[r["seed"]][r["fighter_id"]] = r
    no_event, bad_size, bad_mix, weekly_title, over2, twice, camp = [], [], [], [], [], [], []
    unstamped, n_player = [], 0
    def is_pf(r, s):
        return (r.get("builder") == "player" or roster[s].get(r["f1_id"], {}).get("is_player_camp")
                or roster[s].get(r["f2_id"], {}).get("is_player_camp"))
    holder_non, short_title, short_gap, over_cap, lifted = [], [], [], [], 0
    tseed, belts, bigt, big0wk, tgaps, gaps = [], C(), C(), C(), C(), C()
    band_n, band_f, idle, methods = C(), C(), collections.defaultdict(list), C()
    for s in seeds:
        champs = {r["wc"]: fid for fid, r in roster[s].items() if r["is_champion"]}
        last, lastt, nf, beltc, nt = {}, {}, C(), C(), 0
        for w in range(1, W + 1):
            c = F[s].get(w, [])
            big = (w % 4 == 0)
            if w < FIRST:
                for r in c:
                    last[r["f1_id"]] = last[r["f2_id"]] = w
                    if r["is_title_fight"]:
                        lastt[r["f1_id"]] = lastt[r["f2_id"]] = w
                        if r["winner_id"] and r["method"] != "Draw": champs[r["wc"]] = r["winner_id"]
                continue
            if not c:
                no_event.append((s, w)); continue
            pf = [r for r in c if is_pf(r, s)]; ai = [r for r in c if not is_pf(r, s)]
            n_player += len(pf)
            unstamped += [(s, w, r["f1_id"], r["f2_id"]) for r in pf if r.get("builder") != "player"]
            if len(ai) != (12 if big else 8): bad_size.append((s, w, len(ai)))
            rk = sum(1 for r in ai if r.get("tier") == "ranked")
            if (rk, len(ai) - rk) != ((5, 7) if big else (3, 5)): bad_mix.append((s, w, rk, len(ai) - rk))
            ids = [x for r in c for x in (r["f1_id"], r["f2_id"])]
            if len(ids) != len(set(ids)): twice.append((s, w))
            t = [r for r in c if r["is_title_fight"]]
            if t and not big: weekly_title.append((s, w, len(t)))
            if len(t) > 2: over2.append((s, w, len(t)))
            if big:
                bigt[len(t)] += 1
                if not t: big0wk[w] += 1
            m = max(C(r["wc"] for r in ai).values()) if ai else 0; cap = 3 if big else 2
            if m == cap + 1: lifted += 1
            if m > cap + 1: over_cap.append((s, w, m))
            for r in c:
                methods[r["method"]] += 1
                h = champs.get(r["wc"])
                for x in (r["f1_id"], r["f2_id"]):
                    if roster[s].get(x, {}).get("is_player_camp") and r.get("builder") != "player":
                        camp.append((s, w, x, r.get("builder")))
                    if x in last:
                        g = w - last[x]; gaps[min(g, 9)] += 1
                        if g < REST_FLOOR: short_gap.append((s, w, x, g, r.get("builder")))
                    last[x] = w; nf[x] += 1
                if r["is_title_fight"]:
                    nt += 1; beltc[r["wc"]] += 1
                    if h in (r["f1_id"], r["f2_id"]) and h in lastt:
                        g = w - lastt[h]; tgaps[g] += 1
                        if g < DUE and r.get("title_path") in ("", "due", None):
                            short_title.append((s, w, r["wc"], g))
                    lastt[r["f1_id"]] = lastt[r["f2_id"]] = w
                    if r["winner_id"] and r["method"] != "Draw": champs[r["wc"]] = r["winner_id"]
                else:
                    for x in (r["f1_id"], r["f2_id"]):
                        if h == x: holder_non.append((s, w, x, r.get("tier")))
        tseed.append(nt)
        for wc in {r["wc"] for r in roster[s].values()}: belts[min(beltc[wc], 3)] += 1
        for fid, r in roster[s].items():
            b = ("player" if r["is_player_camp"] else "champ" if r["is_champion"] else "unranked" if r["rank"] is None
                 else "r1-5" if r["rank"] <= 5 else "r6-10" if r["rank"] <= 10 else "r11+")
            band_n[b] += 1; band_f[b] += nf[fid]
            if nf[fid] == 0: idle[b].append(s)
    free_low, free_under, free_weeks = [], [], []
    for s in seeds:
        v = [(r["wk"], r["free_opp_here"]["free"]) for r in R["week"] if r["seed"] == s and r.get("free_opp_here") and r["wk"] >= FIRST]
        free_weeks.append(len(v)); free_low.append(min(x for _, x in v) if v else None)
        free_under += [(s, w, x) for w, x in v if x < FREE_FLOOR]
    print(f"== arm {arm}: {len(seeds)} seeds, {W} weeks, {len(R['fight'])} fight rows" + (f", checked from week {FIRST}" if FIRST > 1 else ""))
    if arm == "G":
        check("K1 a week with no event", no_event)
        check("K2 AI fights on a card not 8 (weekly) / 12 (big)", bad_size)
        check("K3 AI fights not 3+5 / 5+7 by tier stamp", bad_mix)
        check("K4 any title fight on a weekly card", weekly_title)
        check("K5 more than two title fights on a card", over2)
        check("K6 belt holder in a non-title fight (holder tracked through results)", holder_non)
        check(f"K7 holder's title fights under {DUE} weeks apart, path due", short_title)
        check(f"K8 a fighter back in under {REST_FLOOR} weeks", short_gap)
        check("K9 same fighter twice on one card", twice)
        check("K10 player-camp fighter booked by anything but the player path", camp)
        check("K11 division over cap + 1 on a card", over_cap, f"(cards at cap + 1: {lifted})")
        check(f"K12 free opponents under {FREE_FLOOR} in a week read", free_under)
        check("K13 seeds where the free-opponent reading does not cover every week",
              [(s, n) for s, n in zip(seeds, free_weeks) if n != W - FIRST + 1])
        check("K14 player fight with no builder=player stamp (K10 lists the same fights)", [] if camp else unstamped,
              f"(player fights held: {n_player})")
    yr = 52.0 / (W - FIRST + 1)
    print(f"  INFO events held {sum(1 for s in seeds for w in F[s])}; weeks with no event {len(no_event)}")
    print(f"  INFO title fights a seed lo/med/hi {min(tseed)}/{sorted(tseed)[len(tseed)//2]}/{max(tseed)}; "
          f"a belt a year {sum(tseed)/max(1,sum(belts.values()))*yr:.2f}; belts with 0/1/2/3+ "
          f"{belts[0]}/{belts[1]}/{belts[2]}/{belts[3]}; big cards with 0/1/2/3+ "
          f"{bigt[0]}/{bigt[1]}/{bigt[2]}/{sum(v for k,v in bigt.items() if k>2)}; none by week {dict(sorted(big0wk.items()))}")
    print(f"  INFO holder title gaps {dict(sorted(tgaps.items()))}")
    print(f"  INFO gaps between one fighter's fights (9 = 9+) {dict(sorted(gaps.items()))}")
    for b in ("champ", "r1-5", "r6-10", "r11+", "unranked", "player"):
        if band_n[b]:
            per = C(idle[b]); lst = [per[s] for s in seeds]
            print(f"  INFO {b}: n={band_n[b]} fights a year {band_f[b]/band_n[b]*yr:.2f}; none in run, a seed lo/med/hi "
                  f"{min(lst)}/{sorted(lst)[len(lst)//2]}/{max(lst)} total {sum(lst)}")
    tot = sum(methods.values())
    print("  INFO method share % " + ", ".join(f"{k} {100*v/tot:.1f}" for k, v in methods.most_common()))
    print(f"  INFO free opponents lowest a seed {free_low}; weeks read a seed {sorted(set(free_weeks))}")
print("CHECKER VERDICT:", "FAIL" if fails else "PASS", f"({fails} failing checks)")
sys.exit(1 if fails else 0)
