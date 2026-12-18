# Creation bands register

Mechanically produced from `cage_dynasty_web/creation_bands.py` by `tools/make_creation_register.py`. One row per named entry: the plain-English name, its current value, what it controls, which creation site it reaches, its kind (dial / plumbing), and an empty `Ruled?` column for later annotation. No values are changed by this filing.

Site codes: **world** (world creation only), **replacement** (replacement-prospect path only), **world + replacement** (both), **unread** (present but no in-scope reader finds it). Kind codes: **dial** (design choice — tuning it changes creation), **plumbing** (arithmetic / wiring that isn't a design choice — divisors that equal a count of stats, id slice length, midpoint denominators, fallback defaults). Dials are listed first.

| Name | Value | What it controls | Site | Kind | Ruled? |
|---|---|---|---|---|---|
| `FIGHTERS_PER_DIVISION` | `{'Strawweight': (25, 32), 'Flyweight': (28, 35), 'Bantamweight': (30, 38), 'Featherweight': (30, 38), 'Lightweight': (32, 42), 'Welterweight': (32, 40), 'Middleweight': (28, 36), 'Light Heavyweight': (25, 32), 'Heavyweight': (22, 28)}` | How many fighters live in each weight class at world creation (min-max roster per class). | world | dial |  |
| `K_PER_DIVISION_WEIGHTS` | `(15, 30, 30, 17, 8)` | Weights for the K-count lottery per division (K selects how many star-tier fighters a division gets). | world | dial |  |
| `GENERATIONAL_G_WEIGHTS` | `(12, 43, 32, 9, 3, 1)` | Weights for the sport-wide generational G lottery (G selects how many generational talents exist in the whole world). | world | dial |  |
| `GENERATIONAL_CAP_PER_DIVISION` | `3` | No single weight class can host more than this many generational fighters. | world | dial |  |
| `NON_K_AGE_MEAN` | `30.0` | Centre age for ordinary (non-K) fighters at world creation, before the division shift. | world | dial |  |
| `NON_K_AGE_STDEV` | `3.5` | Age spread for ordinary fighters (gaussian standard deviation). | world | dial |  |
| `NON_K_AGE_MIN` | `20` | Lower rejection bound for the ordinary-fighter age draw. | world | dial |  |
| `NON_K_AGE_MAX` | `39` | Upper rejection bound for the ordinary-fighter age draw. | world | dial |  |
| `NON_K_AGE_DIV_SHIFT` | `{'Strawweight': -1.0, 'Flyweight': -1.0, 'Bantamweight': -1.0, 'Featherweight': -0.5, 'Lightweight': 0.0, 'Welterweight': 0.0, 'Middleweight': 0.5, 'Light Heavyweight': 1.0, 'Heavyweight': 1.5}` | Per-division shift applied to the ordinary-fighter age centre (lighter classes trend younger, heavier older). | world | dial |  |
| `K_EST_AGE_LO` | `26` | Youngest age picked for an established star. | world | dial |  |
| `K_EST_AGE_HI` | `31` | Oldest age picked for an established star. | world | dial |  |
| `K_RIS_AGE_LO` | `20` | Youngest age picked for a rising star. | world | dial |  |
| `K_RIS_AGE_HI` | `25` | Oldest age picked for a rising star. | world | dial |  |
| `LEGACY_AGE_LO` | `22` | Lower bound of the legacy role=None age range (sign_amateur / CLI callers). | world + replacement | dial |  |
| `LEGACY_AGE_HI` | `35` | Upper bound of the legacy role=None age range. | world + replacement | dial |  |
| `K_EST_GEN_HI_BAND_PROB` | `0.5` | Chance a generational established-star rolls the higher 86-89 target band (else 80-85). | world | dial |  |
| `K_EST_TARGET_GEN_LO` | `86` | Lower rating target for a generational established star. | world | dial |  |
| `K_EST_TARGET_GEN_HI` | `89` | Upper rating target for a generational established star. | world | dial |  |
| `K_EST_TARGET_NONGEN_LO` | `80` | Lower rating target for a non-generational established star. | world | dial |  |
| `K_EST_TARGET_NONGEN_HI` | `85` | Upper rating target for a non-generational established star. | world | dial |  |
| `K_RIS_TARGET_LO` | `58` | Lower rating target for a rising star. | world | dial |  |
| `K_RIS_TARGET_HI` | `72` | Upper rating target for a rising star. | world | dial |  |
| `REP_PROSPECT_TARGET_LO` | `48` | Lower rating target for a replacement prospect. | replacement | dial |  |
| `REP_PROSPECT_TARGET_HI` | `59` | Upper rating target for a replacement prospect. | replacement | dial |  |
| `NON_K_BAND1_PROB_CUM` | `0.45` | Cumulative probability boundary for the first ordinary-rating band (45 % share). | world | dial |  |
| `NON_K_BAND2_PROB_CUM` | `0.75` | Cumulative probability boundary for the second ordinary-rating band (total 75 %, so band 2 is 30 %). | world | dial |  |
| `NON_K_BAND1_LO` | `48` | Lower rating target for the first ordinary band. | world | dial |  |
| `NON_K_BAND1_HI` | `56` | Upper rating target for the first ordinary band. | world | dial |  |
| `NON_K_BAND2_LO` | `58` | Lower rating target for the second ordinary band. | world | dial |  |
| `NON_K_BAND2_HI` | `68` | Upper rating target for the second ordinary band. | world | dial |  |
| `NON_K_BAND3_LO` | `70` | Lower rating target for the third ordinary band (top 25 %). | world | dial |  |
| `NON_K_BAND3_HI` | `76` | Upper rating target for the third ordinary band. | world | dial |  |
| `HEIGHT_BASE_BY_CLASS` | `{'Strawweight': 160, 'Flyweight': 165, 'Bantamweight': 170, 'Featherweight': 175, 'Lightweight': 178, 'Welterweight': 183, 'Middleweight': 188, 'Light Heavyweight': 191, 'Heavyweight': 193}` | Base height (cm) per weight class before the random noise. | world + replacement | dial |  |
| `HEIGHT_NOISE_LO` | `-5` | Lower bound of the random height noise around the class baseline. | world + replacement | dial |  |
| `HEIGHT_NOISE_HI` | `8` | Upper bound of the random height noise. | world + replacement | dial |  |
| `REACH_NOISE_LO` | `-3` | Lower bound of the random reach noise above height. | world + replacement | dial |  |
| `REACH_NOISE_HI` | `10` | Upper bound of the random reach noise above height. | world + replacement | dial |  |
| `WEIGHT_CLASS_RANGES` | `{'Strawweight': (106, 115), 'Flyweight': (116, 125), 'Bantamweight': (126, 135), 'Featherweight': (136, 145), 'Lightweight': (146, 155), 'Welterweight': (156, 170), 'Middleweight': (171, 185), 'Light Heavyweight': (186, 205), 'Heavyweight': (206, 265)}` | Pound range per weight class used to draw a fighter's exact weight (random.uniform between lo and hi). | world + replacement | dial |  |
| `STANCE_WEIGHTS` | `(70, 25, 5)` | Pick weights for Orthodox / Southpaw / Switch stance. | world + replacement | dial |  |
| `F6_MAX_PASSES` | `6` | Maximum iterations of the target-rating shift loop. | world + replacement | dial |  |
| `F6_K_EST_FLOOR` | `80` | Hard floor an established star must land at by the time creation ends. | world | dial |  |
| `POP_MAPPING_ELITE_THRESHOLD` | `80` | Rating at or above this picks the elite popularity band. | world | dial |  |
| `POP_MAPPING_TOP_THRESHOLD` | `70` | Rating at or above this picks the top popularity band. | world | dial |  |
| `POP_MAPPING_GOOD_THRESHOLD` | `58` | Rating at or above this picks the good popularity band. | world | dial |  |
| `POP_MAPPING_AVERAGE_THRESHOLD` | `52` | Rating at or above this picks the average popularity band (below this falls to developing). | world | dial |  |
| `TIER_STARTING_POPULARITY` | `{'elite': (35, 50), 'top': (25, 40), 'good': (15, 30), 'average': (8, 18), 'developing': (5, 12), 'novice': (3, 10)}` | Starting-popularity (lo, hi) range per skill tier. The `novice` entry inside this table is UNREAD: no in-scope rating-based mapping ever picks `novice`. | world + replacement | dial |  |
| `AMATEUR_BONUS_CAP` | `15` | Cap on the amateur bonus added to starting popularity. | world + replacement | dial |  |
| `K_GEN_POT_LO` | `87` | Lower potential ceiling for a generational K fighter. | world | dial |  |
| `K_GEN_POT_HI` | `93` | Upper potential ceiling for a generational K fighter. | world | dial |  |
| `K_NONGEN_POT_LO` | `80` | Lower potential ceiling for a non-generational K fighter. | world | dial |  |
| `K_NONGEN_POT_HI` | `86` | Upper potential ceiling for a non-generational K fighter. | world | dial |  |
| `NON_K_AGE_YOUNG_BOUND` | `24` | An ordinary fighter at or below this age reads the young grade-weights. | world + replacement | dial |  |
| `NON_K_AGE_MID_BOUND` | `27` | An ordinary fighter between the young bound and this age reads the mid grade-weights. | world + replacement | dial |  |
| `NON_K_GRADE_WEIGHTS_YOUNG` | `[10, 20, 40, 30]` | Grade-pick weights for young ordinary fighters (elite / high / average / limited). | world + replacement | dial |  |
| `NON_K_GRADE_WEIGHTS_MID` | `[5, 20, 45, 30]` | Grade-pick weights for mid-age ordinary fighters. | world + replacement | dial |  |
| `NON_K_GRADE_WEIGHTS_OLD` | `[0, 10, 50, 40]` | Grade-pick weights for older ordinary fighters. | world + replacement | dial |  |
| `NON_K_GRADE_BANDS` | `[(74, 79), (74, 79), (68, 77), (55, 66)]` | Potential-ceiling bands by grade tier for ordinary fighters. | world + replacement | dial |  |
| `NON_K_POTENTIAL_CAP` | `79` | Hard cap on ordinary-fighter potential ceiling (and the ceiling they fit under). | world + replacement | dial |  |
| `LEGACY_GRADE_BANDS` | `[(90, 97), (79, 87), (68, 77), (55, 66)]` | Potential-ceiling bands for the legacy role=None path. | world + replacement | dial |  |
| `LEGACY_POT_FLOOR_ABOVE_RATING` | `3` | Minimum gap between potential and current rating for the legacy path. | world + replacement | dial |  |
| `LEGACY_POTENTIAL_CAP` | `99` | Hard cap on potential for the legacy path. | world + replacement | dial |  |
| `RECOVERY_TIER_WEIGHT` | `0.5` | Weight of the tier mean in the recovery centre. | world + replacement | dial |  |
| `RECOVERY_POOL_WEIGHT` | `0.5` | Weight of the pool mean in the recovery centre. | world + replacement | dial |  |
| `PHASE_B_POOL_MEAN` | `57.5` | Pool mean used for lottery (chin, heart) centering and recovery. | world + replacement | dial |  |
| `PHASE_B_SIGMA_TIER` | `8.5` | Gaussian sigma on the tier-centre layer of variance. | world + replacement | dial |  |
| `PHASE_B_SIGMA_FAM` | `7.5` | Gaussian sigma on the per-family layer of variance. | world + replacement | dial |  |
| `PHASE_B_SIGMA_STAT` | `10.0` | Gaussian sigma on the per-stat layer of variance. | world + replacement | dial |  |
| `PHASE_B_RECOVERY_COUPLING_K` | `0.25` | Recovery-cardio coupling coefficient. | world + replacement | dial |  |
| `PHASE_B_TIER_CENTERS` | `{'elite': 82.5, 'top': 72.5, 'good': 62.5, 'average': 52.5, 'developing': 42.5, 'novice': 32.5}` | Tier-centre values for elite / top / good / average / developing / novice (legacy reader; most world-creation callers now read target_rating instead). | world + replacement | dial |  |
| `PHASE_B_FAMILY_ASSIGN` | `{'strength': 'ATH', 'speed': 'ATH', 'cardio': 'ATH', 'boxing': 'STK', 'kicks': 'STK', 'clinch': 'STK', 'accuracy': 'STK', 'wrestling': 'GRP', 'bjj': 'GRP', 'takedown_defense': 'GRP', 'top_control': 'GRP', 'submissions': 'GRP', 'clinch_control': 'GRP', 'iq': 'BRN', 'composure': 'BRN'}` | Which of the four families (ATH, STK, GRP, BRN) each 15-stat generator key belongs to. | world + replacement | dial |  |
| `CLASS_OFFSET_SPEED_LIGHTEST` | `6` | Speed offset at the lightest weight class (linear interpolation anchor). | world + replacement | dial |  |
| `CLASS_OFFSET_SPEED_SPAN` | `12` | Total span of the speed offset from lightest to heaviest. | world + replacement | dial |  |
| `CLASS_OFFSET_CARDIO_LIGHTEST` | `6` | Cardio offset at the lightest weight class. | world + replacement | dial |  |
| `CLASS_OFFSET_CARDIO_SPAN` | `12` | Total span of the cardio offset from lightest to heaviest. | world + replacement | dial |  |
| `CLASS_OFFSET_STRENGTH_LIGHTEST` | `-6` | Strength offset at the lightest weight class. | world + replacement | dial |  |
| `CLASS_OFFSET_STRENGTH_SPAN` | `14` | Total span of the strength offset from lightest to heaviest (asymmetric). | world + replacement | dial |  |
| `TEMPLATE_PICK_PROB` | `0.12` | Chance a fighter becomes a specialist template. | world + replacement | dial |  |
| `TEMPLATE_HEAVY_IDX_THRESHOLD` | `6` | Weight-class index at or above this triggers heavy-class template flavor weighting. | world + replacement | dial |  |
| `TEMPLATE_LIGHT_IDX_THRESHOLD` | `2` | Weight-class index at or below this triggers light-class template flavor weighting. | world + replacement | dial |  |
| `TEMPLATE_FLAVOR_PICK_WEIGHT` | `2.0` | Pick-weight multiplier applied to class-flavored template names. | world + replacement | dial |  |
| `PHASE_B_TEMPLATES` | `{'Knockout Artist': {'stat_mods': {'strength': 8}, 'family_mods': {}, 'stat_dumps': {'cardio': -14}, 'family_dumps': {}, 'style': 'Striker'}, 'Glass Cannon': {'stat_mods': {'speed': 8, 'strength': 7}, 'stat_dumps': {'chin': -14}, 'family_mods': {}, 'family_dumps': {}, 'style': 'Striker'}, 'Cardio Machine': {'stat_mods': {'cardio': 15, 'heart': 8}, 'stat_dumps': {'strength': -14}, 'family_mods': {}, 'family_dumps': {}, 'style': 'Pressure Fighter'}, 'Grappling Savant': {'family_mods': {'GRP': 15}, 'stat_dumps': {}, 'family_dumps': {'STK': -8}, 'stat_mods': {}, 'style': 'Wrestler'}, 'Technician': {'family_mods': {'STK': 15}, 'stat_mods': {'iq': 8}, 'stat_dumps': {'strength': -8}, 'family_dumps': {}, 'style': 'Counter Striker'}, 'Granite Brawler': {'stat_mods': {'chin': 15, 'heart': 8}, 'stat_dumps': {'speed': -8}, 'family_mods': {}, 'family_dumps': {}, 'style': 'Pressure Fighter'}, 'Freak Athlete': {'family_mods': {'ATH': 15}, 'family_dumps': {'STK': -8, 'GRP': -8}, 'stat_mods': {}, 'stat_dumps': {}, 'style': 'Sprawl & Brawl'}, 'Submission Wizard': {'stat_mods': {'submissions': 15, 'bjj': 15}, 'stat_dumps': {'wrestling': -8, 'boxing': -8, 'kicks': -8, 'clinch': -8, 'accuracy': -8}, 'family_mods': {}, 'family_dumps': {}, 'style': 'BJJ Specialist'}}` | The 8 specialist templates — each one's spike / dump numeric values and the style it implies. | world + replacement | dial |  |
| `PHASE_B_TEMPLATE_INVARIANTS` | `{'Knockout Artist': <lambda>, 'Glass Cannon': <lambda>, 'Cardio Machine': <lambda>, 'Grappling Savant': <lambda>, 'Technician': <lambda>, 'Granite Brawler': <lambda>, 'Freak Athlete': <lambda>, 'Submission Wizard': <lambda>}` | The 8 specialist-template identity predicates (lambda per template, carrying the +12 / +8 / -8 / +13 spike and dump thresholds). | world | dial |  |
| `PHASE_B_SPIKE_ANCHOR_DELTA` | `19` | Tier-relative spike floor used when applying a specialist template. | world + replacement | dial |  |
| `PHASE_B_DUMP_ANCHOR_DELTA` | `11` | Tier-relative dump ceiling used when applying a specialist template. | world + replacement | dial |  |
| `STYLE_SCORING` | `{'Wrestler': [('wrestling', 3.0), ('takedown_defense', 0.5), ('top_control', 0.5)], 'BJJ Specialist': [('submissions', 2.7), ('bjj', 1.0), ('top_control', 0.3)], 'Striker': [('boxing', 3.0), ('accuracy', 0.5), ('kicks', 0.3)], 'Muay Thai': [('kicks', 3.0), ('clinch', 1.0)], 'Pressure Fighter': [('boxing', 2.5), ('strength', 0.8), ('cardio', 0.5)], 'Ground & Pound': [('top_control', 3.0), ('strength', 0.7), ('wrestling', 0.5)], 'Sprawl & Brawl': [('takedown_defense', 3.0), ('boxing', 0.5), ('kicks', 0.5)], 'Counter Striker': [('accuracy', 3.0), ('iq', 0.7), ('composure', 0.4)], 'Point Fighter': [('kicks', 2.7), ('speed', 0.8), ('accuracy', 0.4)], 'Clinch Fighter': [('clinch_control', 3.0), ('clinch', 1.0)]}` | Per-style scoring rows — each style names its own stats and weights. No coefficient shared between styles. | world + replacement | dial |  |
| `COUNTRY_STYLE_BIAS` | `{'Brazil': 'BJJ Specialist', 'Thailand': 'Muay Thai', 'Russia': 'Wrestler', 'United States': 'Wrestler', 'Mexico': 'Striker', 'Japan': 'Muay Thai', 'South Korea': 'Counter Striker'}` | Country → favored-style map applied as a small tiebreak flavor in the style scorer. | world + replacement | dial |  |
| `COUNTRY_BIAS_MULTIPLIER` | `1.05` | Multiplicative boost applied to a country-favored style's score. | world + replacement | dial |  |
| `BALANCED_GAP_PCT` | `0.08` | If the top style's score is within this percent of the second, Balanced becomes a candidate. | world + replacement | dial |  |
| `BALANCED_FAM_BAND` | `12` | If the four family means fall inside this band, Balanced is still a candidate. | world + replacement | dial |  |
| `BALANCED_SIG_CAP` | `72` | A fighter's top signature stat must be below this value for Balanced to be picked. | world + replacement | dial |  |
| `COUNTRY_WEIGHTS` | `{'United States': 25, 'Brazil': 20, 'Russia': 12, 'United Kingdom': 8, 'Canada': 6, 'Mexico': 5, 'Japan': 4, 'South Korea': 3, 'Australia': 4, 'Netherlands': 3, 'Poland': 3, 'Nigeria': 3, 'Thailand': 2, 'China': 2, 'Sweden': 2, 'France': 2, 'Ireland': 2, 'New Zealand': 1, 'Georgia': 2, 'Argentina': 1}` | Weighted distribution of fighter nationalities at world creation and at replacement time. | world + replacement | dial |  |
| `REP_PROSPECT_AGE_LO` | `21` | Youngest replacement-prospect age. | replacement | dial |  |
| `REP_PROSPECT_AGE_HI` | `25` | Oldest replacement-prospect age. | replacement | dial |  |
| `PROSPECT_MAX_PER_DIVISION_PER_CAMP` | `2` | Per-division cap on fighters inside one camp when placing a new prospect. | replacement | dial |  |
| `BODY_FRAME_MEAN` | `5` | Centre of the body-frame gaussian (1 = very small, 10 = very large). | world | dial |  |
| `BODY_FRAME_STDEV` | `1.8` | Spread of the body-frame gaussian. | world | dial |  |
| `NAT_WC_MOVE_UP_BODYFRAME` | `8` | Body-frame value at or above which a fighter's natural weight class is one up. | world | dial |  |
| `NAT_WC_MOVE_DOWN_BODYFRAME` | `3` | Body-frame value at or below which a fighter's natural weight class is one down. | world | dial |  |
| `PERSONALITY_WEIGHT_COMPETITOR` | `35` | Share of fighters born with the Competitor personality. | world | dial |  |
| `PERSONALITY_WEIGHT_CALCULATED` | `20` | Share of fighters born with the Calculated personality. | world | dial |  |
| `PERSONALITY_WEIGHT_HUNGRY` | `20` | Share of fighters born with the Hungry personality. | world | dial |  |
| `PERSONALITY_WEIGHT_WARRIOR` | `15` | Share of fighters born with the Warrior personality. | world | dial |  |
| `PERSONALITY_WEIGHT_POLITICAL` | `10` | Share of fighters born with the Political personality. | world | dial |  |
| `NAME_UNIQUENESS_ATTEMPTS` | `100` | How many times name generation re-tries before falling back to a numeric suffix. | world + replacement | dial |  |
| `D18_POWER_NOISE_LO` | `-8` | Lower bound of the uniform noise in the D18 power formula. | world + replacement | dial |  |
| `D18_POWER_NOISE_HI` | `8` | Upper bound of the uniform noise in the D18 power formula. | world + replacement | dial |  |
| `POWER_STYLE_OFFSET` | `{'Knockout Artist': 10, 'Power Puncher': 8, 'Sprawl & Brawl': 6, 'Pressure Fighter': 5, 'Boxing': 4, 'Ground and Pound': 3, 'Muay Thai': 2, 'Kickboxing': 2, 'Clinch Fighter': 2, 'Karate': 0, 'Balanced': 0, 'Counter Striker': -1, 'Point Fighter': -2, 'Judo': -4, 'Sambo': -4, 'Wrestler': -6, 'BJJ Specialist': -8, 'Ground & Pound': 3, 'Striker': 4, 'STRIKER': 4, 'COUNTER_STRIKER': -1, 'PRESSURE_FIGHTER': 5, 'POINT_FIGHTER': -2, 'MUAY_THAI': 2, 'WRESTLER': -6, 'GROUND_AND_POUND': 3, 'BJJ_SPECIALIST': -8, 'CLINCH_FIGHTER': 2, 'SPRAWL_AND_BRAWL': 6, 'BALANCED': 0}` | Per-style offset added to strength when deriving power. Re-exported from core.types; world_init reads it through creation_bands. | world + replacement | dial |  |
| `STYLE_CLINCH_BONUS_TABLE` | `{'Clinch Fighter': 8, 'Muay Thai': 6, 'Judo': 6, 'Sambo': 5, 'Wrestler': 4, 'Pressure Fighter': 4}` | Style-based clinch_control bonuses (gated behind STYLE_CLINCH_BONUS_ENABLED; default off). | world + replacement | dial |  |
| `STYLE_TDD_BONUS_TABLE` | `{'Muay Thai': 6, 'Sprawl & Brawl': 4, 'Karate': 3}` | Style-based takedown-defense bonuses (gated behind STYLE_TDD_BONUS_ENABLED; default off). | world + replacement | dial |  |
| `TRAIT_ELITE_OVR_THRESHOLD` | `80` | OVR at or above this picks the elite trait-count distribution. | world + replacement | dial |  |
| `TRAIT_MID_OVR_THRESHOLD` | `65` | OVR at or above this (but below elite) picks the mid trait-count distribution. | world + replacement | dial |  |
| `TRAIT_ELITE_CHOICES` | `[1, 2]` | Trait-count choices for elite OVR fighters. | world + replacement | dial |  |
| `TRAIT_ELITE_WEIGHTS` | `[0.45, 0.55]` | Weights for the elite trait-count choices. | world + replacement | dial |  |
| `TRAIT_MID_CHOICES` | `[0, 1, 2]` | Trait-count choices for mid OVR fighters. | world + replacement | dial |  |
| `TRAIT_MID_WEIGHTS` | `[0.2, 0.65, 0.15]` | Weights for the mid trait-count choices. | world + replacement | dial |  |
| `TRAIT_RAW_CHOICES` | `[0, 1]` | Trait-count choices for raw (low OVR) fighters. | world + replacement | dial |  |
| `TRAIT_RAW_WEIGHTS` | `[0.55, 0.45]` | Weights for the raw trait-count choices. | world + replacement | dial |  |
| `FINAL_LOCK_K_EST_NONGEN_LO` | `80` | Lower bound of the established-star rating window inside the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_K_EST_NONGEN_HI` | `85` | Upper bound of the established-star rating window inside the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_K_EST_GEN_LO` | `80` | Lower bound of the generational established-star rating window inside the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_K_EST_GEN_HI` | `92` | Upper bound of the generational established-star rating window inside the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_NON_K_LO` | `48` | Lower bound of the ordinary rating window inside the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_NON_K_HI` | `76` | Upper bound of the ordinary rating window inside the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_MAX_PASSES` | `6` | Maximum passes of the final-lock shift loop. | world + replacement | dial |  |
| `FINAL_LOCK_POT_CAP_K_GEN` | `93` | Cap on potential for a generational K fighter after the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_POT_CAP_K_NONGEN` | `86` | Cap on potential for a non-generational K fighter after the final-lock. | world + replacement | dial |  |
| `FINAL_LOCK_POT_CAP_NON_K` | `79` | Cap on potential for an ordinary fighter after the final-lock. | world + replacement | dial |  |
| `K_PER_DIVISION_CHOICES` | `(1, 2, 3, 4, 5)` | The possible K values the lottery draws from (1 through 5). | world | plumbing |  |
| `GENERATIONAL_G_CHOICES` | `(1, 2, 3, 4, 5, 6)` | The possible G values the lottery draws from (1 through 6). | world | plumbing |  |
| `K_EST_HALF_DENOM` | `2` | Half-denominator in the K-slot split: ceil(K / K_EST_HALF_DENOM) slots are established, the rest rising. | world | plumbing |  |
| `FINAL_LOCK_MIDPOINT_DENOM` | `2` | Denominator used to pick the midpoint target OVR inside the final-lock acceptable window. | world + replacement | plumbing |  |
| `NON_K_AGE_DIV_SHIFT_DEFAULT` | `0.0` | Fallback shift when the weight class isn't in the table. | world | plumbing |  |
| `FIGHTER_ID_SLICE_LEN` | `8` | Number of hex characters taken off the UUID to form a fighter ID. | world + replacement | plumbing |  |
| `TIER_POP_DEFAULT_BAND` | `(8, 18)` | Starting-popularity band used when the tier name isn't in the table. | world + replacement | plumbing |  |
| `POPULARITY_CLAMP_LO` | `0` | Lower clamp on the output popularity value. | world + replacement | plumbing |  |
| `POPULARITY_CLAMP_HI` | `100` | Upper clamp on the output popularity value. | world + replacement | plumbing |  |
| `STAT_CLAMP_LO` | `20` | Lower bound every stat value is clamped to during attribute generation. | world + replacement | plumbing |  |
| `STAT_CLAMP_HI` | `95` | Upper bound every stat value is clamped to during attribute generation. | world + replacement | plumbing |  |
| `TEMPLATE_ATTR_MISSING_DEFAULT` | `50` | Default stat value when a template-modded stat isn't yet in the attributes dict. | world + replacement | plumbing |  |
| `CLASS_OFFSET_MIDDLE_IDX_DEFAULT` | `4` | Middle-of-grid index used when a weight-class lookup fails inside class offsets. | world + replacement | plumbing |  |
| `DERIVE_STYLE_DEFAULT_STAT` | `50` | Default stat value when the style-derivation reader can't find a stat. | world + replacement | plumbing |  |
| `STYLE_TOP_SIGNATURE_MAP` | `{'Wrestler': 'wrestling', 'BJJ Specialist': 'submissions', 'Striker': 'boxing', 'Muay Thai': 'kicks', 'Pressure Fighter': 'boxing', 'Ground & Pound': 'top_control', 'Sprawl & Brawl': 'takedown_defense', 'Counter Striker': 'accuracy', 'Point Fighter': 'kicks', 'Clinch Fighter': 'clinch_control'}` | Per-style signature-stat accessor used to apply the 72-point spike cap for the Balanced determination. | world + replacement | plumbing |  |
| `STYLE_FAM_DIV_ATH` | `3` | Number of stats in the Athleticism family (used as a divisor for the family mean). | world + replacement | plumbing |  |
| `STYLE_FAM_DIV_STK` | `4` | Number of stats in the Striking family (divisor for the family mean). | world + replacement | plumbing |  |
| `STYLE_FAM_DIV_GRP` | `6` | Number of stats in the Grappling family (divisor for the family mean). | world + replacement | plumbing |  |
| `STYLE_FAM_DIV_BRN` | `2` | Number of stats in the Fight-Brain family (divisor for the family mean). | world + replacement | plumbing |  |
| `BODY_FRAME_CLAMP_LO` | `1` | Lower clamp on body frame. | world | plumbing |  |
| `BODY_FRAME_CLAMP_HI` | `10` | Upper clamp on body frame. | world | plumbing |  |
| `NAT_WC_MIDDLE_IDX_DEFAULT` | `4` | Middle-of-grid index used when the weight-class lookup fails during natural-class assignment. | world | plumbing |  |
| `NAME_FALLBACK_SUFFIX_LO` | `1` | Low end of the fallback suffix range. | world + replacement | plumbing |  |
| `NAME_FALLBACK_SUFFIX_HI` | `99` | High end of the fallback suffix range. | world + replacement | plumbing |  |
| `BODY_FRAME_PERSIST_DEFAULT` | `5` | Default body frame when the generated fighter object is missing the attribute at persist time. | world + replacement | plumbing |  |
| `D18_STRENGTH_FALLBACK` | `50` | Fallback strength value when _fdata has none, used in the D18 power formula. | world + replacement | plumbing |  |
| `POWER_CLAMP_LO` | `20` | Lower clamp on the persisted power value. | world + replacement | plumbing |  |
| `POWER_CLAMP_HI` | `95` | Upper clamp on the persisted power value. | world + replacement | plumbing |  |
| `STYLE_CLINCH_BONUS_CAP` | `95` | Cap on the clinch_control value after the style bonus is added. | world + replacement | plumbing |  |
| `STYLE_TDD_BONUS_CAP` | `95` | Cap on the takedown_defense value after the style bonus is added. | world + replacement | plumbing |  |
| `POTENTIAL_PERSIST_FALLBACK_ABOVE_RATING` | `8` | If a fighter has no potential_ceiling attribute, _fdata['potential'] = skill_rating + this value. | world + replacement | plumbing |  |
| `TRAIT_OVR_FALLBACK` | `50` | Fallback OVR when the fighter object has no skill_rating during trait assignment. | world + replacement | plumbing |  |
| `FINAL_LOCK_OTHER_LO` | `0` | Lower bound of the fallback rating window inside the final-lock (role not K_EST and not NON_K). | world + replacement | plumbing |  |
| `FINAL_LOCK_OTHER_HI` | `99` | Upper bound of the fallback rating window inside the final-lock. | world + replacement | plumbing |  |
| `FINAL_LOCK_STAT_CLAMP_LO` | `20` | Lower clamp on per-stat values inside the final-lock shift. | world + replacement | plumbing |  |
| `FINAL_LOCK_STAT_CLAMP_HI` | `95` | Upper clamp on per-stat values inside the final-lock shift. | world + replacement | plumbing |  |

