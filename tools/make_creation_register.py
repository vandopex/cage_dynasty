#!/usr/bin/env python3
"""tools/make_creation_register.py (C2a + C2a R2)

Write claude/creation_bands_register.md from cage_dynasty_web/creation_bands.py.
One row per registered entry: plain-English name, value, what it controls,
site (world / replacement), kind (dial / plumbing), and an empty `Ruled?`
column. Rows are sorted dials first, then plumbing; within each group they
keep the authoring order from `ROWS` below so related entries stay together.

Deterministic and reproducible: running this twice produces byte-identical
output.

Usage:
    PYTHONHASHSEED=0 python3 tools/make_creation_register.py
"""
from __future__ import annotations
import hashlib
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WEB = REPO / "cage_dynasty_web"
REG_PY = WEB / "creation_bands.py"
REG_MD = REPO / "claude" / "creation_bands_register.md"

sys.path.insert(0, str(WEB))
import creation_bands as _cb  # noqa: E402

# (name, site_tag, kind, plain_english_description)
# site_tag: "W" (world creation only), "R" (replacement-prospect only),
#           "WR" (both), "X" (unread).
# kind:     "dial"      — design choice; tuning this changes creation.
#           "plumbing"  — arithmetic / wiring that is not a design choice
#                         (divisors equal to a count of stats, id slice
#                         length, midpoint denominators, fallback defaults
#                         for a missing key). If unsure → "dial".
ROWS = [
    # 1. Division plan + K/G lotteries
    ("FIGHTERS_PER_DIVISION", "W", "dial",
     "How many fighters live in each weight class at world creation (min-max roster per class)."),
    ("K_PER_DIVISION_WEIGHTS", "W", "dial",
     "Weights for the K-count lottery per division (K selects how many star-tier fighters a division gets)."),
    ("K_PER_DIVISION_CHOICES", "W", "plumbing",
     "The possible K values the lottery draws from (1 through 5)."),
    ("GENERATIONAL_G_WEIGHTS", "W", "dial",
     "Weights for the sport-wide generational G lottery (G selects how many generational talents exist in the whole world)."),
    ("GENERATIONAL_G_CHOICES", "W", "plumbing",
     "The possible G values the lottery draws from (1 through 6)."),
    ("GENERATIONAL_CAP_PER_DIVISION", "W", "dial",
     "No single weight class can host more than this many generational fighters."),
    ("K_EST_HALF_DENOM", "W", "plumbing",
     "Half-denominator in the K-slot split: ceil(K / K_EST_HALF_DENOM) slots are established, the rest rising."),
    ("FINAL_LOCK_MIDPOINT_DENOM", "WR", "plumbing",
     "Denominator used to pick the midpoint target OVR inside the final-lock acceptable window."),

    # 2. NON_K age
    ("NON_K_AGE_MEAN", "W", "dial",
     "Centre age for ordinary (non-K) fighters at world creation, before the division shift."),
    ("NON_K_AGE_STDEV", "W", "dial",
     "Age spread for ordinary fighters (gaussian standard deviation)."),
    ("NON_K_AGE_MIN", "W", "dial",
     "Lower rejection bound for the ordinary-fighter age draw."),
    ("NON_K_AGE_MAX", "W", "dial",
     "Upper rejection bound for the ordinary-fighter age draw."),
    ("NON_K_AGE_DIV_SHIFT", "W", "dial",
     "Per-division shift applied to the ordinary-fighter age centre (lighter classes trend younger, heavier older)."),
    ("NON_K_AGE_DIV_SHIFT_DEFAULT", "W", "plumbing",
     "Fallback shift when the weight class isn't in the table."),

    # 3. K-role ages and target-rating bands
    ("K_EST_AGE_LO", "W", "dial", "Youngest age picked for an established star."),
    ("K_EST_AGE_HI", "W", "dial", "Oldest age picked for an established star."),
    ("K_RIS_AGE_LO", "W", "dial", "Youngest age picked for a rising star."),
    ("K_RIS_AGE_HI", "W", "dial", "Oldest age picked for a rising star."),
    ("LEGACY_AGE_LO", "WR", "dial",
     "Lower bound of the legacy role=None age range (sign_amateur / CLI callers)."),
    ("LEGACY_AGE_HI", "WR", "dial",
     "Upper bound of the legacy role=None age range."),
    ("K_EST_GEN_HI_BAND_PROB", "W", "dial",
     "Chance a generational established-star rolls the higher 86-89 target band (else 80-85)."),
    ("K_EST_TARGET_GEN_LO", "W", "dial", "Lower rating target for a generational established star."),
    ("K_EST_TARGET_GEN_HI", "W", "dial", "Upper rating target for a generational established star."),
    ("K_EST_TARGET_NONGEN_LO", "W", "dial", "Lower rating target for a non-generational established star."),
    ("K_EST_TARGET_NONGEN_HI", "W", "dial", "Upper rating target for a non-generational established star."),
    ("K_RIS_TARGET_LO", "W", "dial", "Lower rating target for a rising star."),
    ("K_RIS_TARGET_HI", "W", "dial", "Upper rating target for a rising star."),
    ("REP_PROSPECT_TARGET_LO", "R", "dial", "Lower rating target for a replacement prospect."),
    ("REP_PROSPECT_TARGET_HI", "R", "dial", "Upper rating target for a replacement prospect."),
    ("NON_K_BAND1_PROB_CUM", "W", "dial",
     "Cumulative probability boundary for the first ordinary-rating band (45 % share)."),
    ("NON_K_BAND2_PROB_CUM", "W", "dial",
     "Cumulative probability boundary for the second ordinary-rating band (total 75 %, so band 2 is 30 %)."),
    ("NON_K_BAND1_LO", "W", "dial", "Lower rating target for the first ordinary band."),
    ("NON_K_BAND1_HI", "W", "dial", "Upper rating target for the first ordinary band."),
    ("NON_K_BAND2_LO", "W", "dial", "Lower rating target for the second ordinary band."),
    ("NON_K_BAND2_HI", "W", "dial", "Upper rating target for the second ordinary band."),
    ("NON_K_BAND3_LO", "W", "dial", "Lower rating target for the third ordinary band (top 25 %)."),
    ("NON_K_BAND3_HI", "W", "dial", "Upper rating target for the third ordinary band."),

    # 4. Height, reach, weight
    ("HEIGHT_BASE_BY_CLASS", "WR", "dial", "Base height (cm) per weight class before the random noise."),
    ("HEIGHT_NOISE_LO", "WR", "dial", "Lower bound of the random height noise around the class baseline."),
    ("HEIGHT_NOISE_HI", "WR", "dial", "Upper bound of the random height noise."),
    ("REACH_NOISE_LO", "WR", "dial", "Lower bound of the random reach noise above height."),
    ("REACH_NOISE_HI", "WR", "dial", "Upper bound of the random reach noise above height."),
    ("WEIGHT_CLASS_RANGES", "WR", "dial",
     "Pound range per weight class used to draw a fighter's exact weight (random.uniform between lo and hi)."),

    # 5. Fighter ID
    ("FIGHTER_ID_SLICE_LEN", "WR", "plumbing",
     "Number of hex characters taken off the UUID to form a fighter ID."),

    # 6. Stance
    ("STANCE_WEIGHTS", "WR", "dial", "Pick weights for Orthodox / Southpaw / Switch stance."),

    # 7. F6 target-rating shift loop
    ("F6_MAX_PASSES", "WR", "dial", "Maximum iterations of the target-rating shift loop."),
    ("F6_K_EST_FLOOR", "W", "dial",
     "Hard floor an established star must land at by the time creation ends."),

    # 8. Popularity-tier mapping
    ("POP_MAPPING_ELITE_THRESHOLD", "W", "dial",
     "Rating at or above this picks the elite popularity band."),
    ("POP_MAPPING_TOP_THRESHOLD", "W", "dial", "Rating at or above this picks the top popularity band."),
    ("POP_MAPPING_GOOD_THRESHOLD", "W", "dial", "Rating at or above this picks the good popularity band."),
    ("POP_MAPPING_AVERAGE_THRESHOLD", "W", "dial",
     "Rating at or above this picks the average popularity band (below this falls to developing)."),
    ("TIER_STARTING_POPULARITY", "WR", "dial",
     "Starting-popularity (lo, hi) range per skill tier. The `novice` entry inside this table is UNREAD: no in-scope rating-based mapping ever picks `novice`."),
    ("TIER_POP_DEFAULT_BAND", "WR", "plumbing",
     "Starting-popularity band used when the tier name isn't in the table."),
    ("AMATEUR_BONUS_CAP", "WR", "dial", "Cap on the amateur bonus added to starting popularity."),
    ("POPULARITY_CLAMP_LO", "WR", "plumbing", "Lower clamp on the output popularity value."),
    ("POPULARITY_CLAMP_HI", "WR", "plumbing", "Upper clamp on the output popularity value."),

    # 9. Potential ceiling
    ("K_GEN_POT_LO", "W", "dial", "Lower potential ceiling for a generational K fighter."),
    ("K_GEN_POT_HI", "W", "dial", "Upper potential ceiling for a generational K fighter."),
    ("K_NONGEN_POT_LO", "W", "dial", "Lower potential ceiling for a non-generational K fighter."),
    ("K_NONGEN_POT_HI", "W", "dial", "Upper potential ceiling for a non-generational K fighter."),
    ("NON_K_AGE_YOUNG_BOUND", "WR", "dial",
     "An ordinary fighter at or below this age reads the young grade-weights."),
    ("NON_K_AGE_MID_BOUND", "WR", "dial",
     "An ordinary fighter between the young bound and this age reads the mid grade-weights."),
    ("NON_K_GRADE_WEIGHTS_YOUNG", "WR", "dial",
     "Grade-pick weights for young ordinary fighters (elite / high / average / limited)."),
    ("NON_K_GRADE_WEIGHTS_MID", "WR", "dial", "Grade-pick weights for mid-age ordinary fighters."),
    ("NON_K_GRADE_WEIGHTS_OLD", "WR", "dial", "Grade-pick weights for older ordinary fighters."),
    ("NON_K_GRADE_BANDS", "WR", "dial", "Potential-ceiling bands by grade tier for ordinary fighters."),
    ("NON_K_POTENTIAL_CAP", "WR", "dial",
     "Hard cap on ordinary-fighter potential ceiling (and the ceiling they fit under)."),
    ("LEGACY_GRADE_BANDS", "WR", "dial", "Potential-ceiling bands for the legacy role=None path."),
    ("LEGACY_POT_FLOOR_ABOVE_RATING", "WR", "dial",
     "Minimum gap between potential and current rating for the legacy path."),
    ("LEGACY_POTENTIAL_CAP", "WR", "dial", "Hard cap on potential for the legacy path."),

    # 10. Phase-B generate_attributes
    ("STAT_CLAMP_LO", "WR", "plumbing",
     "Lower bound every stat value is clamped to during attribute generation."),
    ("STAT_CLAMP_HI", "WR", "plumbing",
     "Upper bound every stat value is clamped to during attribute generation."),
    ("RECOVERY_TIER_WEIGHT", "WR", "dial", "Weight of the tier mean in the recovery centre."),
    ("RECOVERY_POOL_WEIGHT", "WR", "dial", "Weight of the pool mean in the recovery centre."),
    ("TEMPLATE_ATTR_MISSING_DEFAULT", "WR", "plumbing",
     "Default stat value when a template-modded stat isn't yet in the attributes dict."),
    ("PHASE_B_POOL_MEAN", "WR", "dial",
     "Pool mean used for lottery (chin, heart) centering and recovery."),
    ("PHASE_B_SIGMA_TIER", "WR", "dial", "Gaussian sigma on the tier-centre layer of variance."),
    ("PHASE_B_SIGMA_FAM", "WR", "dial", "Gaussian sigma on the per-family layer of variance."),
    ("PHASE_B_SIGMA_STAT", "WR", "dial", "Gaussian sigma on the per-stat layer of variance."),
    ("PHASE_B_RECOVERY_COUPLING_K", "WR", "dial", "Recovery-cardio coupling coefficient."),
    ("PHASE_B_TIER_CENTERS", "WR", "dial",
     "Tier-centre values for elite / top / good / average / developing / novice (legacy reader; most world-creation callers now read target_rating instead)."),
    ("PHASE_B_FAMILY_ASSIGN", "WR", "dial",
     "Which of the four families (ATH, STK, GRP, BRN) each 15-stat generator key belongs to."),

    # 11. Phase-B class offsets
    ("CLASS_OFFSET_MIDDLE_IDX_DEFAULT", "WR", "plumbing",
     "Middle-of-grid index used when a weight-class lookup fails inside class offsets."),
    ("CLASS_OFFSET_SPEED_LIGHTEST", "WR", "dial",
     "Speed offset at the lightest weight class (linear interpolation anchor)."),
    ("CLASS_OFFSET_SPEED_SPAN", "WR", "dial",
     "Total span of the speed offset from lightest to heaviest."),
    ("CLASS_OFFSET_CARDIO_LIGHTEST", "WR", "dial", "Cardio offset at the lightest weight class."),
    ("CLASS_OFFSET_CARDIO_SPAN", "WR", "dial",
     "Total span of the cardio offset from lightest to heaviest."),
    ("CLASS_OFFSET_STRENGTH_LIGHTEST", "WR", "dial", "Strength offset at the lightest weight class."),
    ("CLASS_OFFSET_STRENGTH_SPAN", "WR", "dial",
     "Total span of the strength offset from lightest to heaviest (asymmetric)."),

    # 12. Template pick
    ("TEMPLATE_PICK_PROB", "WR", "dial", "Chance a fighter becomes a specialist template."),
    ("TEMPLATE_HEAVY_IDX_THRESHOLD", "WR", "dial",
     "Weight-class index at or above this triggers heavy-class template flavor weighting."),
    ("TEMPLATE_LIGHT_IDX_THRESHOLD", "WR", "dial",
     "Weight-class index at or below this triggers light-class template flavor weighting."),
    ("TEMPLATE_FLAVOR_PICK_WEIGHT", "WR", "dial",
     "Pick-weight multiplier applied to class-flavored template names."),
    ("PHASE_B_TEMPLATES", "WR", "dial",
     "The 8 specialist templates — each one's spike / dump numeric values and the style it implies."),
    ("PHASE_B_TEMPLATE_INVARIANTS", "W", "dial",
     "The 8 specialist-template identity predicates (lambda per template, carrying the +12 / +8 / -8 / +13 spike and dump thresholds)."),

    # 13. Template anchors
    ("PHASE_B_SPIKE_ANCHOR_DELTA", "WR", "dial",
     "Tier-relative spike floor used when applying a specialist template."),
    ("PHASE_B_DUMP_ANCHOR_DELTA", "WR", "dial",
     "Tier-relative dump ceiling used when applying a specialist template."),

    # 14. Derive style
    ("DERIVE_STYLE_DEFAULT_STAT", "WR", "plumbing",
     "Default stat value when the style-derivation reader can't find a stat."),
    ("STYLE_SCORING", "WR", "dial",
     "Per-style scoring rows — each style names its own stats and weights. No coefficient shared between styles."),
    ("COUNTRY_STYLE_BIAS", "WR", "dial",
     "Country → favored-style map applied as a small tiebreak flavor in the style scorer."),
    ("COUNTRY_BIAS_MULTIPLIER", "WR", "dial",
     "Multiplicative boost applied to a country-favored style's score."),
    ("STYLE_TOP_SIGNATURE_MAP", "WR", "plumbing",
     "Per-style signature-stat accessor used to apply the 72-point spike cap for the Balanced determination."),
    ("STYLE_FAM_DIV_ATH", "WR", "plumbing",
     "Number of stats in the Athleticism family (used as a divisor for the family mean)."),
    ("STYLE_FAM_DIV_STK", "WR", "plumbing",
     "Number of stats in the Striking family (divisor for the family mean)."),
    ("STYLE_FAM_DIV_GRP", "WR", "plumbing",
     "Number of stats in the Grappling family (divisor for the family mean)."),
    ("STYLE_FAM_DIV_BRN", "WR", "plumbing",
     "Number of stats in the Fight-Brain family (divisor for the family mean)."),
    ("BALANCED_GAP_PCT", "WR", "dial",
     "If the top style's score is within this percent of the second, Balanced becomes a candidate."),
    ("BALANCED_FAM_BAND", "WR", "dial",
     "If the four family means fall inside this band, Balanced is still a candidate."),
    ("BALANCED_SIG_CAP", "WR", "dial",
     "A fighter's top signature stat must be below this value for Balanced to be picked."),

    # 15. Country weights
    ("COUNTRY_WEIGHTS", "WR", "dial",
     "Weighted distribution of fighter nationalities at world creation and at replacement time."),

    # 16. Replacement prospect
    ("REP_PROSPECT_AGE_LO", "R", "dial", "Youngest replacement-prospect age."),
    ("REP_PROSPECT_AGE_HI", "R", "dial", "Oldest replacement-prospect age."),

    # 17. Prospect camp placement
    ("PROSPECT_MAX_PER_DIVISION_PER_CAMP", "R", "dial",
     "Per-division cap on fighters inside one camp when placing a new prospect."),

    # 18. Body frame + natural weight class + personality
    ("BODY_FRAME_MEAN", "W", "dial",
     "Centre of the body-frame gaussian (1 = very small, 10 = very large)."),
    ("BODY_FRAME_STDEV", "W", "dial", "Spread of the body-frame gaussian."),
    ("BODY_FRAME_CLAMP_LO", "W", "plumbing", "Lower clamp on body frame."),
    ("BODY_FRAME_CLAMP_HI", "W", "plumbing", "Upper clamp on body frame."),
    ("NAT_WC_MIDDLE_IDX_DEFAULT", "W", "plumbing",
     "Middle-of-grid index used when the weight-class lookup fails during natural-class assignment."),
    ("NAT_WC_MOVE_UP_BODYFRAME", "W", "dial",
     "Body-frame value at or above which a fighter's natural weight class is one up."),
    ("NAT_WC_MOVE_DOWN_BODYFRAME", "W", "dial",
     "Body-frame value at or below which a fighter's natural weight class is one down."),
    ("PERSONALITY_WEIGHT_COMPETITOR", "W", "dial",
     "Share of fighters born with the Competitor personality."),
    ("PERSONALITY_WEIGHT_CALCULATED", "W", "dial",
     "Share of fighters born with the Calculated personality."),
    ("PERSONALITY_WEIGHT_HUNGRY", "W", "dial", "Share of fighters born with the Hungry personality."),
    ("PERSONALITY_WEIGHT_WARRIOR", "W", "dial", "Share of fighters born with the Warrior personality."),
    ("PERSONALITY_WEIGHT_POLITICAL", "W", "dial", "Share of fighters born with the Political personality."),

    # 19. Name generation
    ("NAME_UNIQUENESS_ATTEMPTS", "WR", "dial",
     "How many times name generation re-tries before falling back to a numeric suffix."),
    ("NAME_FALLBACK_SUFFIX_LO", "WR", "plumbing", "Low end of the fallback suffix range."),
    ("NAME_FALLBACK_SUFFIX_HI", "WR", "plumbing", "High end of the fallback suffix range."),

    # 20. Body-frame persist default
    ("BODY_FRAME_PERSIST_DEFAULT", "WR", "plumbing",
     "Default body frame when the generated fighter object is missing the attribute at persist time."),

    # 21. D18 power model
    ("D18_STRENGTH_FALLBACK", "WR", "plumbing",
     "Fallback strength value when _fdata has none, used in the D18 power formula."),
    ("D18_POWER_NOISE_LO", "WR", "dial", "Lower bound of the uniform noise in the D18 power formula."),
    ("D18_POWER_NOISE_HI", "WR", "dial", "Upper bound of the uniform noise in the D18 power formula."),
    ("POWER_CLAMP_LO", "WR", "plumbing", "Lower clamp on the persisted power value."),
    ("POWER_CLAMP_HI", "WR", "plumbing", "Upper clamp on the persisted power value."),
    ("POWER_STYLE_OFFSET", "WR", "dial",
     "Per-style offset added to strength when deriving power. Re-exported from core.types; world_init reads it through creation_bands."),

    # 22. Clinch + TDD bonuses
    ("STYLE_CLINCH_BONUS_TABLE", "WR", "dial",
     "Style-based clinch_control bonuses (gated behind STYLE_CLINCH_BONUS_ENABLED; default off)."),
    ("STYLE_CLINCH_BONUS_CAP", "WR", "plumbing",
     "Cap on the clinch_control value after the style bonus is added."),
    ("STYLE_TDD_BONUS_TABLE", "WR", "dial",
     "Style-based takedown-defense bonuses (gated behind STYLE_TDD_BONUS_ENABLED; default off)."),
    ("STYLE_TDD_BONUS_CAP", "WR", "plumbing",
     "Cap on the takedown_defense value after the style bonus is added."),

    # 23. Potential persist
    ("POTENTIAL_PERSIST_FALLBACK_ABOVE_RATING", "WR", "plumbing",
     "If a fighter has no potential_ceiling attribute, _fdata['potential'] = skill_rating + this value."),

    # 24. Traits
    ("TRAIT_OVR_FALLBACK", "WR", "plumbing",
     "Fallback OVR when the fighter object has no skill_rating during trait assignment."),
    ("TRAIT_ELITE_OVR_THRESHOLD", "WR", "dial",
     "OVR at or above this picks the elite trait-count distribution."),
    ("TRAIT_MID_OVR_THRESHOLD", "WR", "dial",
     "OVR at or above this (but below elite) picks the mid trait-count distribution."),
    ("TRAIT_ELITE_CHOICES", "WR", "dial", "Trait-count choices for elite OVR fighters."),
    ("TRAIT_ELITE_WEIGHTS", "WR", "dial", "Weights for the elite trait-count choices."),
    ("TRAIT_MID_CHOICES", "WR", "dial", "Trait-count choices for mid OVR fighters."),
    ("TRAIT_MID_WEIGHTS", "WR", "dial", "Weights for the mid trait-count choices."),
    ("TRAIT_RAW_CHOICES", "WR", "dial", "Trait-count choices for raw (low OVR) fighters."),
    ("TRAIT_RAW_WEIGHTS", "WR", "dial", "Weights for the raw trait-count choices."),

    # 25. Final-lock
    ("FINAL_LOCK_K_EST_NONGEN_LO", "WR", "dial",
     "Lower bound of the established-star rating window inside the final-lock."),
    ("FINAL_LOCK_K_EST_NONGEN_HI", "WR", "dial",
     "Upper bound of the established-star rating window inside the final-lock."),
    ("FINAL_LOCK_K_EST_GEN_LO", "WR", "dial",
     "Lower bound of the generational established-star rating window inside the final-lock."),
    ("FINAL_LOCK_K_EST_GEN_HI", "WR", "dial",
     "Upper bound of the generational established-star rating window inside the final-lock."),
    ("FINAL_LOCK_NON_K_LO", "WR", "dial",
     "Lower bound of the ordinary rating window inside the final-lock."),
    ("FINAL_LOCK_NON_K_HI", "WR", "dial",
     "Upper bound of the ordinary rating window inside the final-lock."),
    ("FINAL_LOCK_OTHER_LO", "WR", "plumbing",
     "Lower bound of the fallback rating window inside the final-lock (role not K_EST and not NON_K)."),
    ("FINAL_LOCK_OTHER_HI", "WR", "plumbing",
     "Upper bound of the fallback rating window inside the final-lock."),
    ("FINAL_LOCK_MAX_PASSES", "WR", "dial", "Maximum passes of the final-lock shift loop."),
    ("FINAL_LOCK_STAT_CLAMP_LO", "WR", "plumbing",
     "Lower clamp on per-stat values inside the final-lock shift."),
    ("FINAL_LOCK_STAT_CLAMP_HI", "WR", "plumbing",
     "Upper clamp on per-stat values inside the final-lock shift."),
    ("FINAL_LOCK_POT_CAP_K_GEN", "WR", "dial",
     "Cap on potential for a generational K fighter after the final-lock."),
    ("FINAL_LOCK_POT_CAP_K_NONGEN", "WR", "dial",
     "Cap on potential for a non-generational K fighter after the final-lock."),
    ("FINAL_LOCK_POT_CAP_NON_K", "WR", "dial",
     "Cap on potential for an ordinary fighter after the final-lock."),
]

SITE_LABEL = {
    "W":  "world",
    "R":  "replacement",
    "WR": "world + replacement",
    "X":  "unread",
}


def _fmt_value(v) -> str:
    """Render a value as a short one-line string suitable for a markdown cell.
    Lambdas (predicate tables) are rendered as `<lambda>`.
    """
    import types as _types
    if isinstance(v, _types.FunctionType) or isinstance(v, _types.LambdaType):
        return "<callable>"
    if isinstance(v, dict):
        parts = []
        for k, vv in v.items():
            vv_s = "<lambda>" if isinstance(vv, (_types.FunctionType, _types.LambdaType)) else repr(vv)
            parts.append(f"{k!r}: {vv_s}")
        return "{" + ", ".join(parts) + "}"
    if isinstance(v, (list, tuple)):
        return repr(list(v)) if isinstance(v, list) else repr(tuple(v))
    return repr(v)


def main() -> int:
    missing = [n for n, _, _, _ in ROWS if not hasattr(_cb, n)]
    if missing:
        print("ERROR: register row names not in creation_bands:", missing, file=sys.stderr)
        return 2

    # Dials first, then plumbing; authoring order within each group.
    ordered = sorted(enumerate(ROWS), key=lambda ix: (0 if ix[1][2] == "dial" else 1, ix[0]))
    ordered = [r for _, r in ordered]

    lines = []
    lines.append("# Creation bands register")
    lines.append("")
    lines.append(
        "Mechanically produced from `cage_dynasty_web/creation_bands.py` by "
        "`tools/make_creation_register.py`. One row per named entry: the plain-English "
        "name, its current value, what it controls, which creation site it reaches, "
        "its kind (dial / plumbing), and an empty `Ruled?` column for later annotation. "
        "No values are changed by this filing."
    )
    lines.append("")
    lines.append(
        "Site codes: **world** (world creation only), **replacement** "
        "(replacement-prospect path only), **world + replacement** (both), "
        "**unread** (present but no in-scope reader finds it). Kind codes: "
        "**dial** (design choice — tuning it changes creation), **plumbing** "
        "(arithmetic / wiring that isn't a design choice — divisors that equal a "
        "count of stats, id slice length, midpoint denominators, fallback defaults). "
        "Dials are listed first."
    )
    lines.append("")
    lines.append("| Name | Value | What it controls | Site | Kind | Ruled? |")
    lines.append("|---|---|---|---|---|---|")
    for name, site, kind, desc in ordered:
        v = getattr(_cb, name)
        v_str = _fmt_value(v).replace("|", "\\|")
        desc_esc = desc.replace("|", "\\|")
        lines.append(f"| `{name}` | `{v_str}` | {desc_esc} | {SITE_LABEL[site]} | {kind} |  |")
    lines.append("")

    body = "\n".join(lines) + "\n"
    REG_MD.parent.mkdir(parents=True, exist_ok=True)
    REG_MD.write_text(body)
    h = hashlib.sha256(body.encode("utf-8")).hexdigest()
    print(f"wrote {REG_MD} rows={len(ordered)} sha256={h}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
