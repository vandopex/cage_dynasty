"""Pure style-weighted OVR function and its style tables.

Lifted module-level from GameBridge so callers that don't have a
bridge instance (world_init target-rating gate) can compute the same
OVR a fighter will carry post-init. GameBridge._compute_ovr delegates
to compute_ovr_from_stats; the result is byte-identical.
"""

TRAINABLE = (
    "strength","speed","cardio","chin","recovery","power",
    "boxing","kicks","clinch_striking","striking_defense",
    "takedowns","takedown_defense","top_control","submissions",
    "guard","clinch_control","heart","fight_iq","composure",
)

STYLE_OVR_WEIGHTS = {
    "Striker":         {"boxing":2.2,"kicks":1.8,"clinch_striking":1.4,"clinch_control":0.7,
                        "striking_defense":1.8,"speed":1.6,"fight_iq":1.2,
                        "composure":1.2,"chin":1.1,"cardio":1.1,
                        "takedowns":0.6,"takedown_defense":0.8,
                        "top_control":0.5,"submissions":0.4,"guard":0.5,
                        "strength":0.9,"recovery":1.0,"heart":1.0},
    "Muay Thai":       {"boxing":1.8,"kicks":2.2,"clinch_striking":2.0,"clinch_control":1.6,
                        "striking_defense":1.6,"speed":1.4,"fight_iq":1.2,
                        "composure":1.2,"chin":1.2,"cardio":1.3,
                        "takedowns":0.7,"takedown_defense":0.9,
                        "top_control":0.5,"submissions":0.4,"guard":0.5,
                        "strength":1.0,"recovery":1.0,"heart":1.1},
    "Karate":          {"boxing":1.6,"kicks":2.0,"striking_defense":2.0,
                        "speed":2.0,"fight_iq":1.4,"composure":1.4,
                        "clinch_striking":1.0,"clinch_control":0.4,"chin":1.0,"cardio":1.1,
                        "takedowns":0.5,"takedown_defense":0.8,
                        "top_control":0.4,"submissions":0.4,"guard":0.5,
                        "strength":0.8,"recovery":1.0,"heart":1.0},
    "Counter Striker": {"fight_iq":2.2,"composure":2.0,"striking_defense":2.0,
                        "speed":1.8,"boxing":1.6,"kicks":1.2,
                        "clinch_striking":0.8,"clinch_control":0.5,"chin":1.2,"cardio":1.1,
                        "takedowns":0.5,"takedown_defense":0.8,
                        "top_control":0.4,"submissions":0.4,"guard":0.5,
                        "strength":0.8,"recovery":1.0,"heart":1.1},
    "Point Fighter":   {"fight_iq":2.0,"composure":1.8,"speed":2.2,
                        "striking_defense":1.8,"boxing":1.6,"kicks":1.4,
                        "clinch_striking":0.7,"clinch_control":0.5,"chin":0.9,"cardio":1.2,
                        "takedowns":0.5,"takedown_defense":0.7,
                        "top_control":0.4,"submissions":0.4,"guard":0.5,
                        "strength":0.7,"recovery":1.0,"heart":1.0},
    "BJJ Specialist":  {"submissions":2.4,"guard":2.2,"top_control":1.6,
                        "takedowns":1.4,"takedown_defense":1.2,
                        "fight_iq":1.3,"composure":1.2,"cardio":1.1,
                        "boxing":0.7,"kicks":0.5,"clinch_striking":0.8,"clinch_control":0.6,
                        "striking_defense":0.8,"chin":1.0,
                        "strength":1.0,"speed":0.9,"recovery":1.0,"heart":1.1},
    "Wrestler":        {"takedowns":2.2,"takedown_defense":2.0,"top_control":1.8,
                        "strength":1.6,"cardio":1.3,"heart":1.2,
                        "submissions":0.9,"guard":0.8,"fight_iq":1.1,
                        "boxing":0.8,"kicks":0.5,"clinch_striking":1.0,"clinch_control":1.4,
                        "striking_defense":0.8,"composure":1.0,
                        "speed":1.0,"chin":1.1,"recovery":1.1},
    "Ground & Pound":  {"takedowns":2.0,"top_control":1.8,"strength":2.0,
                        "boxing":1.6,"chin":1.2,"heart":1.3,"cardio":1.2,
                        "takedown_defense":1.4,"submissions":0.7,"guard":0.7,
                        "kicks":0.6,"clinch_striking":1.0,"clinch_control":1.0,
                        "striking_defense":0.9,"composure":1.0,
                        "speed":0.9,"fight_iq":1.0,"recovery":1.1},
    "Sprawl & Brawl":  {"takedown_defense":2.2,"boxing":1.8,"chin":1.4,
                        "heart":1.4,"strength":1.4,"striking_defense":1.6,
                        "cardio":1.2,"takedowns":0.8,"top_control":0.8,
                        "submissions":0.6,"guard":0.7,"kicks":1.0,
                        "clinch_striking":1.1,"clinch_control":1.2,"composure":1.1,
                        "speed":1.0,"fight_iq":1.1,"recovery":1.1},
    "Judo":            {"takedowns":2.0,"top_control":1.8,"takedown_defense":1.6,
                        "clinch_striking":1.4,"clinch_control":2.0,"strength":1.4,"guard":1.2,
                        "submissions":1.2,"heart":1.1,"cardio":1.1,
                        "boxing":0.8,"kicks":0.6,"striking_defense":0.9,
                        "composure":1.0,"fight_iq":1.0,
                        "speed":1.0,"chin":1.0,"recovery":1.0},
    "Sambo":           {"takedowns":1.8,"submissions":1.8,"top_control":1.6,
                        "strength":1.4,"takedown_defense":1.4,"guard":1.2,
                        "boxing":1.2,"heart":1.2,"cardio":1.1,
                        "kicks":0.8,"clinch_striking":1.0,"clinch_control":1.4,
                        "striking_defense":0.9,"composure":1.0,
                        "fight_iq":1.1,"speed":0.9,"chin":1.0,"recovery":1.0},
    "Pressure Fighter":{"chin":2.0,"heart":2.0,"cardio":1.8,"strength":1.6,
                        "boxing":1.6,"clinch_striking":1.4,"clinch_control":1.4,"recovery":1.3,
                        "takedowns":0.9,"takedown_defense":1.0,
                        "top_control":0.7,"submissions":0.6,"guard":0.7,
                        "kicks":0.8,"striking_defense":1.0,"composure":1.2,
                        "speed":0.9,"fight_iq":1.0},
    "Clinch Fighter":  {"clinch_striking":2.2,"clinch_control":2.2,"takedowns":1.6,"top_control":1.6,
                        "strength":1.6,"chin":1.4,"heart":1.4,"cardio":1.4,
                        "takedown_defense":1.2,"boxing":1.2,"guard":0.9,
                        "submissions":0.9,"kicks":0.8,"striking_defense":1.0,
                        "composure":1.1,"speed":0.9,"fight_iq":1.1,"recovery":1.1},
    "Balanced":        {},
}

STYLE_OVR_ALIASES = {
    "Orthodox Boxer":    "Striker",
    "Kickboxer":         "Striker",
    "Kickboxing":        "Striker",
    "Boxing":            "Striker",
    "Counter-Striker":   "Counter Striker",
    "Submission Artist": "BJJ Specialist",
    "Submissions":       "BJJ Specialist",
    "Grappler":          "Wrestler",
    "Grappling":         "Wrestler",
    "Brawler":           "Pressure Fighter",
    "MMA Hybrid":        "Balanced",
    "Hybrid":            "Balanced",
}


def compute_ovr_from_stats(stats, style, legacy_overall=None):
    """Style-weighted OVR from a 19-stat dict and a style name.

    stats: dict keyed by the 19 TRAINABLE names. Missing or zero
      values are treated as 0 for the weighted mean; if fewer than 10
      stats have real (>0) data, falls back to legacy_overall (or 65
      when legacy_overall is None).
    style: string; redirected through STYLE_OVR_ALIASES then matched
      against STYLE_OVR_WEIGHTS; unknown styles use Balanced (flat).
    """
    stat_vals = [float(stats.get(s, 0) or 0) for s in TRAINABLE]
    stats_with_data = sum(1 for v in stat_vals if v > 0)
    if stats_with_data < 10:
        return int(legacy_overall or 65)

    raw_style = str(style or "Balanced")
    canonical = STYLE_OVR_ALIASES.get(raw_style, raw_style)
    weights = STYLE_OVR_WEIGHTS.get(canonical,
              STYLE_OVR_WEIGHTS.get("Balanced", {}))

    raw_weights = [weights.get(stat, 1.0) for stat in TRAINABLE]
    total_raw = sum(raw_weights)
    n = len(TRAINABLE)
    scale = n / total_raw if total_raw > 0 else 1.0
    normalized = [w * scale for w in raw_weights]

    weighted_sum = sum(v * w for v, w in zip(stat_vals, normalized))
    return round(weighted_sum / n)
