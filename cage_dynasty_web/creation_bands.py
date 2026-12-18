"""Creation-bands register (C2a + C2a Round 2).

Every tunable number that shapes fighter creation at world creation and
at replacement-prospect time, named, in one place. No value changes —
this module records what the generator already does. Values are copied
verbatim from world_init.py and core/types.py (power offset).

Reading model: world_init.py imports from here by name. The
POWER_STYLE_OFFSET table is imported from core.types inside this module
and re-exported — world_init reads it through creation_bands, never
from core.types directly.

See claude/creation_bands_register.md for the per-entry plain-English
descriptions, site (world / replacement), kind (dial / plumbing), and
read counts.

OUT OF SCOPE: amateurs, game_start.py setup prospects, any live-play
behaviour.
"""
from __future__ import annotations

try:
    from core.types import POWER_STYLE_OFFSET as _PSO  # type: ignore
except ImportError:  # pragma: no cover - CLI/stub shape
    _PSO = {}

# Re-export (do not copy).
POWER_STYLE_OFFSET = _PSO

# ============================================================================
# 1. DIVISION PLAN — how many fighters per weight class and the K/G lotteries
# ============================================================================

# FIGHTERS_PER_DIVISION — min/max roster per weight class (world creation).
FIGHTERS_PER_DIVISION = {
    "Strawweight": (25, 32),
    "Flyweight": (28, 35),
    "Bantamweight": (30, 38),
    "Featherweight": (30, 38),
    "Lightweight": (32, 42),
    "Welterweight": (32, 40),
    "Middleweight": (28, 36),
    "Light Heavyweight": (25, 32),
    "Heavyweight": (22, 28),
}

# F1: per-division K roll weights (K in {1..5}).
K_PER_DIVISION_WEIGHTS = (15, 30, 30, 17, 8)
K_PER_DIVISION_CHOICES = (1, 2, 3, 4, 5)

# F6: sport-wide generational-G roll weights (G in {1..6}).
GENERATIONAL_G_WEIGHTS = (12, 43, 32, 9, 3, 1)
GENERATIONAL_G_CHOICES = (1, 2, 3, 4, 5, 6)

# F6 cap: no more than 3 generational fighters in any one weight class.
GENERATIONAL_CAP_PER_DIVISION = 3

# F2: ceil(K / K_EST_HALF_DENOM) of the K slots are ESTABLISHED (50/50 split
# between established and rising inside the K count).
K_EST_HALF_DENOM = 2
# Final-lock midpoint denominator: _aim = (acc_lo + acc_hi) // FINAL_LOCK_MIDPOINT_DENOM.
FINAL_LOCK_MIDPOINT_DENOM = 2

# ============================================================================
# 2. NON_K AGE — world creation (ordinary fighters)
# ============================================================================
NON_K_AGE_MEAN = 30.0
NON_K_AGE_STDEV = 3.5
NON_K_AGE_MIN = 20
NON_K_AGE_MAX = 39
NON_K_AGE_DIV_SHIFT = {
    "Strawweight":        -1.0,
    "Flyweight":          -1.0,
    "Bantamweight":       -1.0,
    "Featherweight":      -0.5,
    "Lightweight":         0.0,
    "Welterweight":        0.0,
    "Middleweight":        0.5,
    "Light Heavyweight":   1.0,
    "Heavyweight":         1.5,
}
# When a weight class is absent from NON_K_AGE_DIV_SHIFT, this is the fallback.
NON_K_AGE_DIV_SHIFT_DEFAULT = 0.0

# ============================================================================
# 3. K-ROLE AGES and TARGET-RATING BANDS (generate_fighter)
# ============================================================================

# Age ranges.
K_EST_AGE_LO = 26
K_EST_AGE_HI = 31
K_RIS_AGE_LO = 20
K_RIS_AGE_HI = 25
# Legacy role=None age range (sign_amateur / CLI callers).
LEGACY_AGE_LO = 22
LEGACY_AGE_HI = 35

# Generational K_EST roll: 50% chance of the higher band (86..89); else 80..85.
K_EST_GEN_HI_BAND_PROB = 0.5
K_EST_TARGET_GEN_LO = 86
K_EST_TARGET_GEN_HI = 89
K_EST_TARGET_NONGEN_LO = 80
K_EST_TARGET_NONGEN_HI = 85
K_RIS_TARGET_LO = 58
K_RIS_TARGET_HI = 72

# Replacement prospects: narrow uniform 48..59 (F5).
REP_PROSPECT_TARGET_LO = 48
REP_PROSPECT_TARGET_HI = 59

# NON_K world-creation split (F5 Pass 2 N3): 45% band1 / 30% band2 / 25% band3.
NON_K_BAND1_PROB_CUM = 0.45
NON_K_BAND2_PROB_CUM = 0.75
NON_K_BAND1_LO = 48
NON_K_BAND1_HI = 56
NON_K_BAND2_LO = 58
NON_K_BAND2_HI = 68
NON_K_BAND3_LO = 70
NON_K_BAND3_HI = 76

# ============================================================================
# 4. HEIGHT, REACH, WEIGHT (generate_fighter)
# ============================================================================
HEIGHT_BASE_BY_CLASS = {
    "Strawweight": 160, "Flyweight": 165, "Bantamweight": 170,
    "Featherweight": 175, "Lightweight": 178, "Welterweight": 183,
    "Middleweight": 188, "Light Heavyweight": 191, "Heavyweight": 193,
}
HEIGHT_NOISE_LO = -5
HEIGHT_NOISE_HI = 8
REACH_NOISE_LO = -3
REACH_NOISE_HI = 10

# Pound range per weight class (used by random.uniform for fighter weight).
WEIGHT_CLASS_RANGES = {
    "Strawweight": (106, 115),
    "Flyweight": (116, 125),
    "Bantamweight": (126, 135),
    "Featherweight": (136, 145),
    "Lightweight": (146, 155),
    "Welterweight": (156, 170),
    "Middleweight": (171, 185),
    "Light Heavyweight": (186, 205),
    "Heavyweight": (206, 265),
}

# ============================================================================
# 5. FIGHTER_ID SLICE (uuid4 → first 8 hex chars)
# ============================================================================
FIGHTER_ID_SLICE_LEN = 8

# ============================================================================
# 6. STANCE DISTRIBUTION (generate_fighter)
# ============================================================================
STANCE_WEIGHTS = (70, 25, 5)  # Orthodox / Southpaw / Switch

# ============================================================================
# 7. F6 TARGET-RATING SHIFT LOOP (generate_fighter)
# ============================================================================
F6_MAX_PASSES = 6
F6_K_EST_FLOOR = 80  # K_EST must land at rating >= 80 at creation.

# ============================================================================
# 8. POPULARITY-TIER MAPPING FROM RATING (generate_fighter, post-F6)
# ============================================================================
POP_MAPPING_ELITE_THRESHOLD = 80
POP_MAPPING_TOP_THRESHOLD = 70
POP_MAPPING_GOOD_THRESHOLD = 58
POP_MAPPING_AVERAGE_THRESHOLD = 52

# Starting-popularity bands by tier (calculate_starting_popularity).
# NOTE: the "novice" band is UNREAD — no in-scope rating mapping ever picks
# "novice". It is kept here for completeness.
TIER_STARTING_POPULARITY = {
    "elite": (35, 50),
    "top": (25, 40),
    "good": (15, 30),
    "average": (8, 18),
    "developing": (5, 12),
    "novice": (3, 10),
}
# Default band used by calculate_starting_popularity when tier is unknown.
TIER_POP_DEFAULT_BAND = (8, 18)
# Amateur bonus cap inside calculate_starting_popularity.
AMATEUR_BONUS_CAP = 15
# Output clamps.
POPULARITY_CLAMP_LO = 0
POPULARITY_CLAMP_HI = 100

# ============================================================================
# 9. POTENTIAL CEILING (generate_fighter — F4)
# ============================================================================
K_GEN_POT_LO = 87
K_GEN_POT_HI = 93
K_NONGEN_POT_LO = 80
K_NONGEN_POT_HI = 86
NON_K_AGE_YOUNG_BOUND = 24   # age <= 24
NON_K_AGE_MID_BOUND = 27     # age <= 27
NON_K_GRADE_WEIGHTS_YOUNG = [10, 20, 40, 30]
NON_K_GRADE_WEIGHTS_MID = [5, 20, 45, 30]
NON_K_GRADE_WEIGHTS_OLD = [0, 10, 50, 40]
NON_K_GRADE_BANDS = [(74, 79), (74, 79), (68, 77), (55, 66)]
NON_K_POTENTIAL_CAP = 79
# Legacy role=None potential bands.
LEGACY_GRADE_BANDS = [(90, 97), (79, 87), (68, 77), (55, 66)]
LEGACY_POT_FLOOR_ABOVE_RATING = 3
LEGACY_POTENTIAL_CAP = 99

# ============================================================================
# 10. PHASE-B GENERATE_ATTRIBUTES — stat clamps and recovery coupling
# ============================================================================
STAT_CLAMP_LO = 20
STAT_CLAMP_HI = 95
RECOVERY_TIER_WEIGHT = 0.5
RECOVERY_POOL_WEIGHT = 0.5
TEMPLATE_ATTR_MISSING_DEFAULT = 50

# Family/sigma/pool constants — carried here so world_init imports a single source.
PHASE_B_POOL_MEAN = 57.5
PHASE_B_SIGMA_TIER = 8.5
PHASE_B_SIGMA_FAM = 7.5
PHASE_B_SIGMA_STAT = 10.0
PHASE_B_RECOVERY_COUPLING_K = 0.25
PHASE_B_TIER_CENTERS = {
    "elite": 82.5, "top": 72.5, "good": 62.5,
    "average": 52.5, "developing": 42.5, "novice": 32.5,
}

# Which family each generator stat belongs to.
PHASE_B_FAMILY_ASSIGN = {
    'strength': 'ATH', 'speed': 'ATH', 'cardio': 'ATH',
    'boxing': 'STK', 'kicks': 'STK', 'clinch': 'STK',
    'accuracy': 'STK',
    'wrestling': 'GRP', 'bjj': 'GRP', 'takedown_defense': 'GRP',
    'top_control': 'GRP', 'submissions': 'GRP',
    'clinch_control': 'GRP',
    'iq': 'BRN', 'composure': 'BRN',
}

# ============================================================================
# 11. PHASE-B CLASS OFFSETS (inside generate_attributes)
# ============================================================================
CLASS_OFFSET_MIDDLE_IDX_DEFAULT = 4
CLASS_OFFSET_SPEED_LIGHTEST = 6
CLASS_OFFSET_SPEED_SPAN = 12
CLASS_OFFSET_CARDIO_LIGHTEST = 6
CLASS_OFFSET_CARDIO_SPAN = 12
CLASS_OFFSET_STRENGTH_LIGHTEST = -6
CLASS_OFFSET_STRENGTH_SPAN = 14

# ============================================================================
# 12. PHASE-B TEMPLATE PICK (generate_fighter)
# ============================================================================
TEMPLATE_PICK_PROB = 0.12
TEMPLATE_HEAVY_IDX_THRESHOLD = 6
TEMPLATE_LIGHT_IDX_THRESHOLD = 2
TEMPLATE_FLAVOR_PICK_WEIGHT = 2.0

# The 8 specialist templates — each one's spike / dump numeric values and
# the style the template implies. Values copied verbatim from world_init.py
# at ebfa8d4.
PHASE_B_TEMPLATES = {
    'Knockout Artist': {
        'stat_mods': {'strength': 8},
        'family_mods': {},
        'stat_dumps': {'cardio': -14},
        'family_dumps': {},
        'style': 'Striker',
    },
    'Glass Cannon': {
        'stat_mods': {'speed': 8, 'strength': 7},
        'stat_dumps': {'chin': -14},
        'family_mods': {},
        'family_dumps': {},
        'style': 'Striker',
    },
    'Cardio Machine': {
        'stat_mods': {'cardio': 15, 'heart': 8},
        'stat_dumps': {'strength': -14},
        'family_mods': {},
        'family_dumps': {},
        'style': 'Pressure Fighter',
    },
    'Grappling Savant': {
        'family_mods': {'GRP': 15},
        'stat_dumps': {},
        'family_dumps': {'STK': -8},
        'stat_mods': {},
        'style': 'Wrestler',
    },
    'Technician': {
        'family_mods': {'STK': 15},
        'stat_mods': {'iq': 8},
        'stat_dumps': {'strength': -8},
        'family_dumps': {},
        'style': 'Counter Striker',
    },
    'Granite Brawler': {
        'stat_mods': {'chin': 15, 'heart': 8},
        'stat_dumps': {'speed': -8},
        'family_mods': {}, 'family_dumps': {},
        'style': 'Pressure Fighter',
    },
    'Freak Athlete': {
        'family_mods': {'ATH': 15},
        'family_dumps': {'STK': -8, 'GRP': -8},
        'stat_mods': {}, 'stat_dumps': {},
        'style': 'Sprawl & Brawl',
    },
    'Submission Wizard': {
        'stat_mods': {'submissions': 15, 'bjj': 15},
        'stat_dumps': {'wrestling': -8, 'boxing': -8, 'kicks': -8,
                       'clinch': -8, 'accuracy': -8},
        'family_mods': {}, 'family_dumps': {},
        'style': 'BJJ Specialist',
    },
}

# The 8 specialist-template identity predicates. Each lambda consumes
# (attrs, tier_center) and returns True if the stored stats clear the
# template's spike / dump thresholds. The numeric literals inside each
# lambda body (12, 8, -8, 13, 95, 100, 0, 3) are the band values; any
# future tuning must edit this entry (not the lambda bodies inline
# somewhere else in the tree).
PHASE_B_TEMPLATE_INVARIANTS = {
    'Knockout Artist': lambda a, tc: (
        a.get('strength', 0) >= min(95, tc + 12)
        and a.get('cardio', 100) <= max(20, tc - 8)
    ),
    'Glass Cannon': lambda a, tc: (
        (a.get('speed', 0) >= min(95, tc + 12)
         or a.get('strength', 0) >= min(95, tc + 12))
        and a.get('chin', 100) <= max(20, tc - 8)
    ),
    'Cardio Machine': lambda a, tc: (
        a.get('cardio', 0) >= min(95, tc + 12)
        and a.get('strength', 100) <= max(20, tc - 8)
    ),
    'Grappling Savant': lambda a, tc: (
        (a.get('wrestling', 0)
         + a.get('bjj', 0)
         + a.get('takedown_defense', 0)) / 3 >= min(95, tc + 13)
    ),
    'Technician': lambda a, tc: (
        (a.get('boxing', 0)
         + a.get('kicks', 0)
         + a.get('accuracy', 0)) / 3 >= min(95, tc + 13)
        and a.get('iq', 0) >= min(95, tc + 8)
    ),
    'Granite Brawler': lambda a, tc: (
        a.get('chin', 0) >= min(95, tc + 12)
        and a.get('heart', 0) >= min(95, tc + 8)
    ),
    'Freak Athlete': lambda a, tc: (
        (a.get('strength', 0)
         + a.get('speed', 0)
         + a.get('cardio', 0)) / 3 >= min(95, tc + 13)
    ),
    'Submission Wizard': lambda a, tc: (
        a.get('submissions', 0) >= min(95, tc + 12)
        and a.get('bjj', 0) >= min(95, tc + 8)
    ),
}

# ============================================================================
# 13. PHASE-B APPLY — tier-relative anchor deltas
# ============================================================================
PHASE_B_SPIKE_ANCHOR_DELTA = 19
PHASE_B_DUMP_ANCHOR_DELTA = 11

# ============================================================================
# 14. PHASE-B DERIVE STYLE — scoring table, country bias, Balanced thresholds
# ============================================================================
DERIVE_STYLE_DEFAULT_STAT = 50

# Style scoring — one row per style. Each row names the stats it reads and
# the weight each stat carries. No coefficient is shared between styles.
# Values copied verbatim from world_init.py at ebfa8d4. (The signature
# stat is the first entry of each list.)
STYLE_SCORING = {
    'Wrestler':         [('wrestling', 3.0), ('takedown_defense', 0.5), ('top_control', 0.5)],
    'BJJ Specialist':   [('submissions', 2.7), ('bjj', 1.0), ('top_control', 0.3)],
    'Striker':          [('boxing', 3.0), ('accuracy', 0.5), ('kicks', 0.3)],
    'Muay Thai':        [('kicks', 3.0), ('clinch', 1.0)],
    'Pressure Fighter': [('boxing', 2.5), ('strength', 0.8), ('cardio', 0.5)],
    'Ground & Pound':   [('top_control', 3.0), ('strength', 0.7), ('wrestling', 0.5)],
    'Sprawl & Brawl':   [('takedown_defense', 3.0), ('boxing', 0.5), ('kicks', 0.5)],
    'Counter Striker':  [('accuracy', 3.0), ('iq', 0.7), ('composure', 0.4)],
    'Point Fighter':    [('kicks', 2.7), ('speed', 0.8), ('accuracy', 0.4)],
    'Clinch Fighter':   [('clinch_control', 3.0), ('clinch', 1.0)],
}

# Country → favored-style map for the +5 % tiebreak flavor.
COUNTRY_STYLE_BIAS = {
    'Brazil':         'BJJ Specialist',
    'Thailand':       'Muay Thai',
    'Russia':         'Wrestler',
    'United States':  'Wrestler',
    'Mexico':         'Striker',
    'Japan':          'Muay Thai',
    'South Korea':    'Counter Striker',
}
COUNTRY_BIAS_MULTIPLIER = 1.05

# Per-style signature-stat accessor used to apply the 72-point spike cap
# for the Balanced determination. Strings only.
STYLE_TOP_SIGNATURE_MAP = {
    'Wrestler':         'wrestling',
    'BJJ Specialist':   'submissions',
    'Striker':          'boxing',
    'Muay Thai':        'kicks',
    'Pressure Fighter': 'boxing',
    'Ground & Pound':   'top_control',
    'Sprawl & Brawl':   'takedown_defense',
    'Counter Striker':  'accuracy',
    'Point Fighter':    'kicks',
    'Clinch Fighter':   'clinch_control',
}

# Family-mean divisors (count of stats in each family — plumbing).
STYLE_FAM_DIV_ATH = 3
STYLE_FAM_DIV_STK = 4
STYLE_FAM_DIV_GRP = 6
STYLE_FAM_DIV_BRN = 2
# Balanced thresholds.
BALANCED_GAP_PCT = 0.08
BALANCED_FAM_BAND = 12
BALANCED_SIG_CAP = 72

# ============================================================================
# 15. COUNTRY POPULATION WEIGHTS (FighterGenerator.generate_country)
# ============================================================================
COUNTRY_WEIGHTS = {
    "United States": 25,
    "Brazil": 20,
    "Russia": 12,
    "United Kingdom": 8,
    "Canada": 6,
    "Mexico": 5,
    "Japan": 4,
    "South Korea": 3,
    "Australia": 4,
    "Netherlands": 3,
    "Poland": 3,
    "Nigeria": 3,
    "Thailand": 2,
    "China": 2,
    "Sweden": 2,
    "France": 2,
    "Ireland": 2,
    "New Zealand": 1,
    "Georgia": 2,
    "Argentina": 1,
}

# ============================================================================
# 16. REPLACEMENT PROSPECT (_spawn_replacement_prospect)
# ============================================================================
REP_PROSPECT_AGE_LO = 21
REP_PROSPECT_AGE_HI = 25

# ============================================================================
# 17. PROSPECT CAMP PLACEMENT (_place_prospect_in_camp)
# ============================================================================
PROSPECT_MAX_PER_DIVISION_PER_CAMP = 2

# ============================================================================
# 18. GENERATE_FIGHTERS — body_frame + natural_weight_class + personality
# ============================================================================
BODY_FRAME_MEAN = 5
BODY_FRAME_STDEV = 1.8
BODY_FRAME_CLAMP_LO = 1
BODY_FRAME_CLAMP_HI = 10
NAT_WC_MIDDLE_IDX_DEFAULT = 4
NAT_WC_MOVE_UP_BODYFRAME = 8
NAT_WC_MOVE_DOWN_BODYFRAME = 3
# Personality weights. Sum = 100. Competitor 35, Calculated 20, Hungry 20,
# Warrior 15, Political 10.
PERSONALITY_WEIGHT_COMPETITOR = 35
PERSONALITY_WEIGHT_CALCULATED = 20
PERSONALITY_WEIGHT_HUNGRY = 20
PERSONALITY_WEIGHT_WARRIOR = 15
PERSONALITY_WEIGHT_POLITICAL = 10

# ============================================================================
# 19. NAME GENERATION (FighterGenerator.generate_name) — uniqueness attempts
# ============================================================================
NAME_UNIQUENESS_ATTEMPTS = 100
NAME_FALLBACK_SUFFIX_LO = 1
NAME_FALLBACK_SUFFIX_HI = 99

# ============================================================================
# 20. _ADD_FIGHTER_TO_STATE — body-frame fallback on persist path
# ============================================================================
BODY_FRAME_PERSIST_DEFAULT = 5

# ============================================================================
# 21. _ADD_FIGHTER_TO_STATE — D18 POWER MODEL
# ============================================================================
D18_STRENGTH_FALLBACK = 50
D18_POWER_NOISE_LO = -8
D18_POWER_NOISE_HI = 8
POWER_CLAMP_LO = 20
POWER_CLAMP_HI = 95

# ============================================================================
# 22. _ADD_FIGHTER_TO_STATE — clinch_control + TDD style bonuses
# ============================================================================
STYLE_CLINCH_BONUS_TABLE = {
    "Clinch Fighter":   8,
    "Muay Thai":        6,
    "Judo":             6,
    "Sambo":            5,
    "Wrestler":         4,
    "Pressure Fighter": 4,
}
STYLE_CLINCH_BONUS_CAP = 95
STYLE_TDD_BONUS_TABLE = {
    "Muay Thai":      6,
    "Sprawl & Brawl": 4,
    "Karate":         3,
}
STYLE_TDD_BONUS_CAP = 95

# ============================================================================
# 23. _ADD_FIGHTER_TO_STATE — potential persist fallback
# ============================================================================
POTENTIAL_PERSIST_FALLBACK_ABOVE_RATING = 8

# ============================================================================
# 24. _ADD_FIGHTER_TO_STATE — trait assignment, OVR-gated count
# ============================================================================
TRAIT_OVR_FALLBACK = 50
TRAIT_ELITE_OVR_THRESHOLD = 80
TRAIT_MID_OVR_THRESHOLD = 65
TRAIT_ELITE_CHOICES = [1, 2]
TRAIT_ELITE_WEIGHTS = [0.45, 0.55]
TRAIT_MID_CHOICES = [0, 1, 2]
TRAIT_MID_WEIGHTS = [0.20, 0.65, 0.15]
TRAIT_RAW_CHOICES = [0, 1]
TRAIT_RAW_WEIGHTS = [0.55, 0.45]

# ============================================================================
# 25. _ADD_FIGHTER_TO_STATE — WORLDGEN-LADDER1 final-lock
# ============================================================================
FINAL_LOCK_K_EST_NONGEN_LO = 80
FINAL_LOCK_K_EST_NONGEN_HI = 85
FINAL_LOCK_K_EST_GEN_LO = 80
FINAL_LOCK_K_EST_GEN_HI = 92
FINAL_LOCK_NON_K_LO = 48
FINAL_LOCK_NON_K_HI = 76
FINAL_LOCK_OTHER_LO = 0
FINAL_LOCK_OTHER_HI = 99
FINAL_LOCK_MAX_PASSES = 6
FINAL_LOCK_STAT_CLAMP_LO = 20
FINAL_LOCK_STAT_CLAMP_HI = 95
FINAL_LOCK_POT_CAP_K_GEN = 93
FINAL_LOCK_POT_CAP_K_NONGEN = 86
FINAL_LOCK_POT_CAP_NON_K = 79
